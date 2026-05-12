"""Evaluación de riesgo (helada / precipitación) y persistencia en BD."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from sqlalchemy.orm import Session

from .. import crud


def evaluar_riesgo(
    *,
    db: Session,
    owner: str,
    lat: float,
    lng: float,
    temp_min_proximas_24h: float | None,
    prob_precipitacion: float | None,
) -> dict[str, Any]:
    alertas: list[dict[str, Any]] = []
    nivel = "bajo"

    if temp_min_proximas_24h is not None and temp_min_proximas_24h <= 0:
        alertas.append(
            {
                "tipo": "helada",
                "severidad": "alta",
                "mensaje": "Temperatura mínima ≤ 0 °C en las próximas 24 h. Proteger cultivos sensibles.",
            }
        )
        nivel = "alto"

    if prob_precipitacion is not None and prob_precipitacion >= 0.7:
        alertas.append(
            {
                "tipo": "precipitacion",
                "severidad": "media",
                "mensaje": "Alta probabilidad de lluvia. Verificar drenaje y labores de campo.",
            }
        )
        if nivel == "bajo":
            nivel = "medio"

    registro: dict[str, Any] = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "owner": owner,
        "lat": lat,
        "lng": lng,
        "nivel": nivel,
        "alertas": alertas,
    }
    crud.insert_alerta_payload(db, owner=owner, registro=registro)
    return registro


def listar_recientes(db: Session, owner: str, limite: int) -> list[dict[str, Any]]:
    return crud.list_alertas_recientes(db, owner, limite)
