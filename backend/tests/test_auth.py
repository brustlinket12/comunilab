"""Pruebas unitarias de la configuración de autenticación con Clerk."""

import pytest
from fastapi import HTTPException

from app.auth import get_authorized_parties, get_secret_key


def test_secret_key_es_obligatoria(monkeypatch):
    monkeypatch.delenv("CLERK_SECRET_KEY", raising=False)

    with pytest.raises(HTTPException) as error:
        get_secret_key()

    assert error.value.status_code == 500
    assert "Clerk" in error.value.detail


def test_secret_key_se_lee_del_entorno(monkeypatch):
    monkeypatch.setenv("CLERK_SECRET_KEY", "sk_test_123")

    assert get_secret_key() == "sk_test_123"


def test_authorized_parties_tiene_valores_por_defecto(monkeypatch):
    monkeypatch.delenv("CLERK_AUTHORIZED_PARTIES", raising=False)

    assert get_authorized_parties() == [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]


def test_authorized_parties_limpia_espacios_y_vacios(monkeypatch):
    monkeypatch.setenv(
        "CLERK_AUTHORIZED_PARTIES",
        " https://app.comunilab.test , ,http://localhost:5173 ",
    )

    assert get_authorized_parties() == [
        "https://app.comunilab.test",
        "http://localhost:5173",
    ]
