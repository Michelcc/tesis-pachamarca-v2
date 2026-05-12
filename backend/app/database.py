"""Motor SQLAlchemy: PostgreSQL + PostGIS (Docker) o SQLite local (sin Docker)."""

from __future__ import annotations

import os

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Por defecto SQLite para desarrollo sin contenedor; en Docker usar DATABASE_URL con Postgres.
DEFAULT_SQLITE = "sqlite:///./agro_local.db"

DATABASE_URL = os.environ.get("DATABASE_URL", DEFAULT_SQLITE)

connect_args: dict = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    pool_pre_ping=not DATABASE_URL.startswith("sqlite"),
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def init_db() -> None:
    """Crea tablas y habilita PostGIS si la URL es PostgreSQL."""
    from . import models_db  # noqa: F401 — registra modelos en Base.metadata

    Base.metadata.create_all(bind=engine)
    if DATABASE_URL.startswith("postgresql"):
        with engine.begin() as conn:
            conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis"))


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def is_postgres() -> bool:
    return DATABASE_URL.startswith("postgresql")
