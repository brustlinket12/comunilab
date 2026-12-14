import os
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session

from app import models
from app.auth import fetch_clerk_profile, get_current_user
from app.database import Base, engine, get_db
from app.ai.agents import MODEL_NAME, ModelResponseError, ModelUnavailableError
from app.ai.graph import comunilab_graph
from app.ai.rag import build_retrieval_query, retrieve_evidence
from app.ai.report import build_report
from app.schemas import (
    FormResponseIn,
    FormResponseOut,
    PlanIn,
    ProjectCreate,
    ProjectOut,
    ReportOut,
    UserOut,
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)

    # La tabla ya existía sin la columna; se agrega sin borrar datos.
    with engine.begin() as connection:
        connection.execute(
            text(
                "ALTER TABLE projects "
                "ADD COLUMN IF NOT EXISTS type_id VARCHAR(80)"
            )
        )

    yield


app = FastAPI(title="ComuniLab API", lifespan=lifespan)

cors_origins = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173",
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in cors_origins if origin.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_or_create_user(db: Session, clerk_id: str) -> models.User:
    user = db.query(models.User).filter(models.User.clerk_id == clerk_id).first()

    if user:
        return user

    profile = fetch_clerk_profile(clerk_id)
    user = models.User(
        clerk_id=clerk_id,
        email=profile.email,
        name=profile.name,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_owned_project(db: Session, clerk_id: str, project_id: int) -> models.Project:
    user = get_or_create_user(db, clerk_id)
    project = (
        db.query(models.Project)
        .filter(
            models.Project.id == project_id,
            models.Project.user_id == user.id,
        )
        .first()
    )

    if not project:
        raise HTTPException(status_code=404, detail="Proyecto no encontrado")

    return project


@app.get("/")
def home():
    return {"message": "ComuniLab", "status": "funcionando"}


@app.get("/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}


@app.get("/auth/me", response_model=UserOut)
def get_me(
    clerk_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return get_or_create_user(db, clerk_id)


@app.get("/projects", response_model=list[ProjectOut])
def list_projects(
    clerk_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    user = get_or_create_user(db, clerk_id)
    return (
        db.query(models.Project)
        .filter(models.Project.user_id == user.id)
        .order_by(models.Project.created_at.desc())
        .all()
    )


@app.post("/projects", response_model=ProjectOut, status_code=201)
def create_project(
    payload: ProjectCreate,
    clerk_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    user = get_or_create_user(db, clerk_id)
    project = models.Project(
        user_id=user.id,
        name=payload.name,
        description=payload.description,
        type_id=payload.type_id,
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


@app.delete("/projects/{project_id}", status_code=204)
def delete_project(
    project_id: int,
    clerk_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    project = get_owned_project(db, clerk_id, project_id)

    # Las tablas hijas no tienen borrado en cascada.
    db.query(models.FormResponse).filter(
        models.FormResponse.project_id == project.id
    ).delete()
    db.query(models.Report).filter(
        models.Report.project_id == project.id
    ).delete()

    db.delete(project)
    db.commit()
    return Response(status_code=204)


@app.get("/projects/{project_id}/forms", response_model=list[FormResponseOut])
def list_project_forms(
    project_id: int,
    clerk_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    project = get_owned_project(db, clerk_id, project_id)
    return (
        db.query(models.FormResponse)
        .filter(models.FormResponse.project_id == project.id)
        .order_by(models.FormResponse.form_type)
        .all()
    )


@app.put(
    "/projects/{project_id}/forms/{form_type}",
    response_model=FormResponseOut,
)
def save_project_form(
    project_id: int,
    form_type: str,
    payload: FormResponseIn,
    clerk_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    project = get_owned_project(db, clerk_id, project_id)
    form = (
        db.query(models.FormResponse)
        .filter(
            models.FormResponse.project_id == project.id,
            models.FormResponse.form_type == form_type,
        )
        .first()
    )

    if form:
        form.data = payload.data
    else:
        form = models.FormResponse(
            project_id=project.id,
            form_type=form_type,
            data=payload.data,
        )
        db.add(form)

    db.commit()
    db.refresh(form)
    return form


def get_project_report(db: Session, project_id: int) -> models.Report | None:
    return (
        db.query(models.Report)
        .filter(models.Report.project_id == project_id)
        .first()
    )


@app.get("/projects/{project_id}/plan", response_model=ReportOut | None)
def get_project_plan(
    project_id: int,
    clerk_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Devuelve el informe guardado (plan de trabajo y auditoría)."""
    project = get_owned_project(db, clerk_id, project_id)
    return get_project_report(db, project.id)


@app.put("/projects/{project_id}/plan", response_model=ReportOut)
def save_project_plan(
    project_id: int,
    payload: PlanIn,
    clerk_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Guarda los ajustes manuales del plan dentro del informe."""
    project = get_owned_project(db, clerk_id, project_id)
    report = get_project_report(db, project.id)

    if report:
        report.data = payload.data
    else:
        report = models.Report(project_id=project.id, data=payload.data)
        db.add(report)

    db.commit()
    db.refresh(report)
    return report


@app.post("/projects/{project_id}/generate", response_model=ReportOut)
def generate_project_report(
    project_id: int,
    clerk_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Ejecuta RAG + los tres agentes y guarda el informe completo."""
    project = get_owned_project(db, clerk_id, project_id)

    form = (
        db.query(models.FormResponse)
        .filter(
            models.FormResponse.project_id == project.id,
            models.FormResponse.form_type == project.type_id,
        )
        .first()
    )
    if not form:
        # Compatibilidad: proyectos antiguos sin type_id pero con un formulario.
        form = (
            db.query(models.FormResponse)
            .filter(models.FormResponse.project_id == project.id)
            .first()
        )

    if not form or not isinstance(form.data, dict) or not form.data:
        raise HTTPException(
            status_code=404,
            detail="El proyecto todavía no tiene respuestas guardadas.",
        )

    warnings: list[str] = []
    evidence: list[dict] = []

    try:
        query = build_retrieval_query(form.data)
        evidence = retrieve_evidence(query, limit=6)
    except Exception as exc:  # noqa: BLE001 - la generación sigue sin RAG
        warnings.append(
            "No se pudo recuperar evidencia documental: "
            f"{str(exc)[:200]}"
        )

    estado_inicial = {
        "context": form.data,
        "evidence": evidence,
        "diagnosis": {},
        "action_plan": {},
        "audit": {},
    }

    try:
        resultado = comunilab_graph.invoke(estado_inicial)
    except ModelUnavailableError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except ModelResponseError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except Exception as exc:  # noqa: BLE001 - error controlado para el cliente
        raise HTTPException(
            status_code=502,
            detail=f"No se pudo generar el informe: {str(exc)[:300]}",
        ) from exc

    report_data = build_report(
        project_name=project.name,
        diagnosis_raw=resultado.get("diagnosis", {}),
        plan_raw=resultado.get("action_plan", {}),
        audit_raw=resultado.get("audit", {}),
        evidence=evidence,
        warnings=warnings,
        model_name=MODEL_NAME,
    )

    report = get_project_report(db, project.id)
    if report:
        report.data = report_data
    else:
        report = models.Report(project_id=project.id, data=report_data)
        db.add(report)

    db.commit()
    db.refresh(report)
    return report
