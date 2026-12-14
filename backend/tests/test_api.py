"""Pruebas de integración de la API con SQLite y autenticación simulada."""

from app import models


PROJECT_PAYLOAD = {
    "name": "Proyecto de prueba",
    "description": "Levantamiento comunitario de prueba",
    "type_id": "desarrollo-humano",
}


def test_health_reporta_base_de_datos(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}


def test_auth_me_devuelve_el_usuario_registrado(client, user):
    response = client.get("/auth/me")

    assert response.status_code == 200
    body = response.json()
    assert body["clerk_id"] == user.clerk_id
    assert body["email"] == user.email
    assert body["name"] == user.name


def test_lista_de_proyectos_empieza_vacia(client):
    response = client.get("/projects")

    assert response.status_code == 200
    assert response.json() == []


def test_crear_y_listar_proyecto(client):
    created = client.post("/projects", json=PROJECT_PAYLOAD)

    assert created.status_code == 201
    project = created.json()
    assert project["id"] > 0
    assert project["name"] == PROJECT_PAYLOAD["name"]
    assert project["type_id"] == "desarrollo-humano"
    assert project["created_at"]

    listed = client.get("/projects")
    assert listed.status_code == 200
    assert [item["id"] for item in listed.json()] == [project["id"]]


def test_nombre_de_proyecto_vacio_es_rechazado(client):
    response = client.post("/projects", json={"name": ""})

    assert response.status_code == 422


def test_guardar_formulario_es_idempotente(client):
    project = client.post("/projects", json=PROJECT_PAYLOAD).json()
    url = f"/projects/{project['id']}/forms/desarrollo-humano"

    first = client.put(url, json={"data": {"population_total": 1200}})
    assert first.status_code == 200
    form_id = first.json()["id"]

    second = client.put(url, json={"data": {"population_total": 1500}})
    assert second.status_code == 200
    assert second.json()["id"] == form_id
    assert second.json()["data"] == {"population_total": 1500}

    forms = client.get(f"/projects/{project['id']}/forms")
    assert forms.status_code == 200
    assert len(forms.json()) == 1
    assert forms.json()[0]["form_type"] == "desarrollo-humano"


def test_plan_se_guarda_y_se_recupera(client):
    project = client.post("/projects", json=PROJECT_PAYLOAD).json()
    plan_url = f"/projects/{project['id']}/plan"

    assert client.get(plan_url).json() is None

    saved = client.put(plan_url, json={"data": {"title": "Plan ajustado"}})
    assert saved.status_code == 200
    assert saved.json()["data"] == {"title": "Plan ajustado"}

    fetched = client.get(plan_url)
    assert fetched.status_code == 200
    assert fetched.json()["data"] == {"title": "Plan ajustado"}


def test_generar_sin_levantamiento_devuelve_404(client):
    project = client.post("/projects", json=PROJECT_PAYLOAD).json()

    response = client.post(f"/projects/{project['id']}/generate")

    assert response.status_code == 404
    assert "respuestas guardadas" in response.json()["detail"].lower()


def test_eliminar_proyecto_borra_datos_hijos(client, db_session):
    project = client.post("/projects", json=PROJECT_PAYLOAD).json()
    project_id = project["id"]

    client.put(
        f"/projects/{project_id}/forms/desarrollo-humano",
        json={"data": {"campo": "valor"}},
    )
    client.put(
        f"/projects/{project_id}/plan",
        json={"data": {"title": "Plan"}},
    )

    deleted = client.delete(f"/projects/{project_id}")

    assert deleted.status_code == 204
    assert db_session.query(models.FormResponse).count() == 0
    assert db_session.query(models.Report).count() == 0
    assert client.get(f"/projects/{project_id}/forms").status_code == 404


def test_cada_usuario_solo_ve_sus_proyectos(client, db_session):
    other = models.User(
        clerk_id="clerk_otro_usuario",
        email="otro@comunilab.test",
        name="Otro usuario",
    )
    db_session.add(other)
    db_session.commit()
    db_session.refresh(other)

    foreign_project = models.Project(
        user_id=other.id,
        name="Proyecto ajeno",
        type_id="desarrollo-humano",
    )
    db_session.add(foreign_project)
    db_session.commit()
    db_session.refresh(foreign_project)

    own_project = client.post("/projects", json=PROJECT_PAYLOAD).json()
    listed = client.get("/projects").json()

    assert [item["id"] for item in listed] == [own_project["id"]]
    assert client.get(f"/projects/{foreign_project.id}/forms").status_code == 404
    assert client.delete(f"/projects/{foreign_project.id}").status_code == 404
    assert client.put(
        f"/projects/{foreign_project.id}/plan",
        json={"data": {"title": "Intento"}},
    ).status_code == 404
