from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..crud import upsert_fcm_token
from ..database import get_db
from ..deps import current_user
from ..schemas import FcmTokenBody

router = APIRouter(tags=["dispositivos"])


@router.post("/dispositivos/fcm-token")
def registrar_fcm_token(
    body: FcmTokenBody,
    username: str = Depends(current_user),
    db: Session = Depends(get_db),
) -> dict[str, bool]:
    """Registra o actualiza el token FCM para enviar alertas push (Firebase Admin en servidor, fase siguiente)."""
    upsert_fcm_token(
        db,
        owner=username,
        token=body.token,
        plataforma=body.plataforma,
    )
    return {"ok": True}
