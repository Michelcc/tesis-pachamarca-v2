"""API Agro Pachamarca — FastAPI + SQLAlchemy (Postgres/PostGIS o SQLite)."""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from .activity import touch_user
from .database import init_db
from .routers import admin, alertas, auth, clima, devices, health, parcelas, predicciones
from .security import decode_token_subject_optional


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="Agro Pachamarca API",
    version="1.1.0",
    description="JWT, parcelas y alertas en PostgreSQL/PostGIS (o SQLite local).",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def activity_middleware(request: Request, call_next):
    auth = request.headers.get("authorization")
    if auth and auth.lower().startswith("bearer "):
        parts = auth.split()
        if len(parts) == 2:
            sub = decode_token_subject_optional(parts[1])
            if sub:
                touch_user(sub)
    return await call_next(request)


app.include_router(admin.router)
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(parcelas.router)
app.include_router(clima.router)
app.include_router(predicciones.router)
app.include_router(alertas.router)
app.include_router(devices.router)
