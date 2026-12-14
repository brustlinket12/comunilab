"""Pruebas unitarias de los esquemas Pydantic de entrada y salida."""

import pytest
from pydantic import ValidationError

from app.schemas import FormResponseIn, PlanIn, ProjectCreate


def test_project_create_valido():
    payload = ProjectCreate(
        name="Proyecto",
        description="Descripción",
        type_id="medio-ambiente-habitat",
    )

    assert payload.name == "Proyecto"
    assert payload.type_id == "medio-ambiente-habitat"


def test_project_create_requiere_nombre():
    with pytest.raises(ValidationError):
        ProjectCreate(name="")


def test_project_create_limita_longitud_del_nombre():
    with pytest.raises(ValidationError):
        ProjectCreate(name="x" * 201)


def test_plan_in_requiere_objeto():
    with pytest.raises(ValidationError):
        PlanIn(data=["no", "es", "un", "objeto"])


def test_form_response_acepta_json_arbitrario():
    payload = FormResponseIn(data={"respuestas": [1, 2, 3], "anidado": {"ok": True}})

    assert payload.data["anidado"]["ok"] is True
