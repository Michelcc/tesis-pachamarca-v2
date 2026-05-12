from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends, Query

from ..deps import current_user
from ..services.clima_mock import generar_pronostico_7dias

router = APIRouter(tags=["clima"])


@router.get("/clima/pronostico")
def pronostico(
    lat: float = Query(..., ge=-90, le=90),
    lng: float = Query(..., ge=-180, le=180),
    _user: str = Depends(current_user),
) -> dict[str, Any]:
    """Pronóstico 7 días (mock). Sustituir por NASA POWER / OpenWeather / SENAMHI."""
    return generar_pronostico_7dias(lat, lng)
