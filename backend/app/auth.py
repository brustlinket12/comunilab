import os
from dataclasses import dataclass

from clerk_backend_api import (
    AuthenticateRequestOptions,
    Clerk,
    authenticate_request,
)
from fastapi import HTTPException, Request


@dataclass
class ClerkProfile:
    email: str
    name: str | None


def get_secret_key() -> str:
    secret_key = os.getenv("CLERK_SECRET_KEY")

    if not secret_key:
        raise HTTPException(
            status_code=500,
            detail="Clerk no está configurado en el servidor",
        )

    return secret_key


def get_authorized_parties() -> list[str]:
    raw = os.getenv(
        "CLERK_AUTHORIZED_PARTIES",
        "http://localhost:5173,http://127.0.0.1:5173",
    )
    return [party.strip() for party in raw.split(",") if party.strip()]


def get_current_user(request: Request) -> str:
    """Valida el token de sesión de Clerk y devuelve el id del usuario."""
    state = authenticate_request(
        request,
        AuthenticateRequestOptions(
            secret_key=get_secret_key(),
            authorized_parties=get_authorized_parties(),
            accepts_token=["session_token"],
        ),
    )

    if not state.is_signed_in or not state.payload:
        raise HTTPException(
            status_code=401,
            detail="No estás autenticado",
        )

    clerk_id = state.payload.get("sub")

    if not clerk_id:
        raise HTTPException(
            status_code=401,
            detail="El token de Clerk no contiene un usuario válido",
        )

    return clerk_id


def fetch_clerk_profile(clerk_id: str) -> ClerkProfile:
    """Obtiene correo y nombre del usuario desde Clerk (solo al registrarlo)."""
    try:
        user = Clerk(bearer_auth=get_secret_key()).users.get(user_id=clerk_id)
    except Exception as exc:  # pragma: no cover - depende del servicio externo
        raise HTTPException(
            status_code=502,
            detail="No se pudo consultar el perfil del usuario en Clerk",
        ) from exc

    emails = user.email_addresses or []
    primary = next(
        (item for item in emails if item.id == user.primary_email_address_id),
        emails[0] if emails else None,
    )
    email = primary.email_address if primary else None

    if not email:
        raise HTTPException(
            status_code=502,
            detail="La cuenta de Clerk no tiene un correo electrónico",
        )

    name = " ".join(
        part for part in [user.first_name, user.last_name] if part
    ).strip()

    return ClerkProfile(email=email, name=name or user.username or None)
