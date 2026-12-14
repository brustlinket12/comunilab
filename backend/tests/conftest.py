import os

# El entorno de pruebas debe definirse antes de importar la aplicación:
# app.database construye el engine al cargar el módulo.
os.environ.setdefault("DATABASE_URL", "sqlite+pysqlite:///:memory:")
os.environ.setdefault("CLERK_SECRET_KEY", "sk_test_comunilab")
os.environ.setdefault("GROQ_API_KEY", "gsk_test_comunilab")
os.environ.setdefault("APP_ENV", "test")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import models
from app.auth import get_current_user
from app.database import Base, get_db
from app.main import app

TEST_CLERK_ID = "clerk_test_user"


@pytest.fixture()
def db_session():
    """Sesión SQLAlchemy sobre SQLite en memoria, aislada por prueba."""
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    TestingSession = sessionmaker(bind=engine, autocommit=False, autoflush=False)
    session = TestingSession()

    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


@pytest.fixture()
def user(db_session):
    """Usuario ya registrado: evita llamar a Clerk durante los endpoints."""
    record = models.User(
        clerk_id=TEST_CLERK_ID,
        email="pruebas@comunilab.test",
        name="Usuario de pruebas",
    )
    db_session.add(record)
    db_session.commit()
    db_session.refresh(record)
    return record


@pytest.fixture()
def client(db_session, user):
    """Cliente HTTP con base de datos y autenticación sustituidas."""

    def override_db():
        yield db_session

    app.dependency_overrides[get_db] = override_db
    app.dependency_overrides[get_current_user] = lambda: TEST_CLERK_ID

    # Sin context manager: no se ejecuta el lifespan, que contiene DDL de
    # PostgreSQL (ALTER TABLE ... ADD COLUMN IF NOT EXISTS).
    test_client = TestClient(app)
    try:
        yield test_client
    finally:
        app.dependency_overrides.clear()
