from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends

from ..deps import current_user
from ..schemas import PrediccionCultivoRequest
from ..services.crop_rules import recomendar_cultivos

router = APIRouter(tags=["predicciones"])


@router.post("/predicciones/cultivo")
def prediccion_cultivo(
    body: PrediccionCultivoRequest,
    _user: str = Depends(current_user),
) -> dict[str, Any]:
    """Top-3 cultivos (reglas). Sustituir por modelo ONNX/sklearn."""
    return recomendar_cultivos(
        lat=body.lat,
        lng=body.lng,
        altitud_msnm=body.altitud_msnm,
        mes=body.mes,
        precipitacion_mm_semana=body.precipitacion_mm_semana,
        temp_min_c=body.temp_min_c,
        temp_max_c=body.temp_max_c,
    )
