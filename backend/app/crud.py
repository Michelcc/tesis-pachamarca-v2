"""Operaciones de persistencia."""

from __future__ import annotations

from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models_db import AlertaHistorialORM, FcmTokenORM, ParcelaORM


def list_parcelas_for_user(db: Session, owner: str) -> list[dict[str, Any]]:
    rows = db.scalars(
        select(ParcelaORM).where(ParcelaORM.owner_username == owner).order_by(ParcelaORM.id.asc())
    ).all()
    out: list[dict[str, Any]] = []
    for r in rows:
        out.append(
            {
                "server_id": r.id,
                "owner": r.owner_username,
                "local_id": r.local_id,
                "nombre": r.nombre,
                "lat": r.lat,
                "lng": r.lng,
                "altitud_msnm": r.altitud_msnm,
                "cultivo_actual": r.cultivo_actual,
            }
        )
    return out


def create_parcela(
    db: Session,
    *,
    owner: str,
    local_id: int | None,
    nombre: str,
    lat: float,
    lng: float,
    altitud_msnm: float | None,
    cultivo_actual: str | None,
) -> tuple[int, int | None]:
    row = ParcelaORM(
        owner_username=owner,
        local_id=local_id,
        nombre=nombre,
        lat=lat,
        lng=lng,
        altitud_msnm=altitud_msnm,
        cultivo_actual=cultivo_actual,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row.id, local_id


def insert_alerta_payload(db: Session, *, owner: str, registro: dict[str, Any]) -> None:
    row = AlertaHistorialORM(owner_username=owner, payload=registro)
    db.add(row)
    db.commit()


def list_alertas_recientes(db: Session, owner: str, limite: int) -> list[dict[str, Any]]:
    rows = db.scalars(
        select(AlertaHistorialORM)
        .where(AlertaHistorialORM.owner_username == owner)
        .order_by(AlertaHistorialORM.id.desc())
        .limit(limite)
    ).all()
    return [dict(r.payload) for r in rows]


def upsert_fcm_token(
    db: Session,
    *,
    owner: str,
    token: str,
    plataforma: str,
) -> None:
    row = db.scalar(select(FcmTokenORM).where(FcmTokenORM.owner_username == owner))
    if row is None:
        db.add(
            FcmTokenORM(
                owner_username=owner,
                token=token,
                plataforma=plataforma,
            )
        )
    else:
        row.token = token
        row.plataforma = plataforma
    db.commit()
