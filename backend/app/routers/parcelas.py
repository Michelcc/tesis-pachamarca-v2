from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..crud import create_parcela, list_parcelas_for_user
from ..database import get_db
from ..deps import current_user
from ..schemas import ParcelaCreate

router = APIRouter(tags=["parcelas"])


@router.get("/parcelas")
def list_parcelas(
    username: str = Depends(current_user),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    return {"items": list_parcelas_for_user(db, username)}


@router.post("/parcelas")
def create_parcela_endpoint(
    body: ParcelaCreate,
    username: str = Depends(current_user),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    server_id, lid = create_parcela(
        db,
        owner=username,
        local_id=body.local_id,
        nombre=body.nombre,
        lat=body.lat,
        lng=body.lng,
        altitud_msnm=body.altitud_msnm,
        cultivo_actual=body.cultivo_actual,
    )
    return {"ok": True, "server_id": server_id, "local_id": lid}
