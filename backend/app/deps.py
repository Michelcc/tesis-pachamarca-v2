from __future__ import annotations

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials

from .security import decode_username, security


def current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
) -> str:
    return decode_username(credentials)
