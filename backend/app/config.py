"""Configuración central (variables de entorno opcionales)."""

from __future__ import annotations

import os

JWT_SECRET = os.environ.get("JWT_SECRET", "dev-secret-cambiar-en-produccion-agro-pachamarca")
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_HOURS = int(os.environ.get("ACCESS_TOKEN_HOURS", "72"))

# Usuarios demo: usuario=contraseña
DEV_USERS: dict[str, str] = {
    "agricultor": "demo2026",
    "admin": "admin2026",
}

# Panel web JSON/HTML: envía header X-Admin-Token o query ?token=
ADMIN_DASHBOARD_TOKEN = os.environ.get(
    "ADMIN_DASHBOARD_TOKEN", "cambiar-en-produccion-pachamarca"
)
