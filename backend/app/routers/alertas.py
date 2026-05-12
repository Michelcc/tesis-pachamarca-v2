from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..database import get_db
from ..deps import current_user
from ..schemas import AlertaEvaluarRequest
from ..services import riesgo

router = APIRouter(tags=["alertas"])


@router.post("/alertas/evaluar")
def evaluar(
    body: AlertaEvaluarRequest,
    username: str = Depends(current_user),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    return riesgo.evaluar_riesgo(
        db=db,
        owner=username,
        lat=body.lat,
        lng=body.lng,
        temp_min_proximas_24h=body.temp_min_proximas_24h,
        prob_precipitacion=body.prob_precipitacion,
    )


@router.get("/alertas/recientes")
def recientes(
    username: str = Depends(current_user),
    db: Session = Depends(get_db),
    limite: int = Query(20, ge=1, le=100),
) -> dict[str, Any]:
    return {"items": riesgo.listar_recientes(db, username, limite)}
