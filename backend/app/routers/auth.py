from __future__ import annotations

from fastapi import APIRouter, HTTPException

from ..activity import touch_user
from ..config import DEV_USERS
from ..schemas import LoginBody, RegisterBody
from ..security import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login(body: LoginBody) -> dict[str, str]:
    if DEV_USERS.get(body.username) != body.password:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    touch_user(body.username)
    return {
        "access_token": create_access_token(body.username),
        "token_type": "bearer",
    }


@router.post("/register")
def register(body: RegisterBody) -> dict[str, str]:
    username = body.username.strip().lower()
    if username in DEV_USERS:
        raise HTTPException(status_code=409, detail="El usuario ya existe")
    DEV_USERS[username] = body.password
    touch_user(username)
    return {"message": "Cuenta creada correctamente"}
