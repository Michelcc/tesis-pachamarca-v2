"""Esquemas Pydantic alineados al contrato app ↔ API (Cap. V)."""

from __future__ import annotations

from pydantic import BaseModel, Field


class LoginBody(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=128)


class RegisterBody(BaseModel):
    username: str = Field(min_length=3, max_length=64)
    password: str = Field(min_length=6, max_length=128)


class ParcelaCreate(BaseModel):
    local_id: int | None = None
    nombre: str
    lat: float
    lng: float
    altitud_msnm: float | None = None
    cultivo_actual: str | None = None


class PrediccionCultivoRequest(BaseModel):
    lat: float
    lng: float
    altitud_msnm: float | None = None
    mes: int | None = Field(default=None, ge=1, le=12)
    precipitacion_mm_semana: float | None = None
    temp_min_c: float | None = None
    temp_max_c: float | None = None


class AlertaEvaluarRequest(BaseModel):
    lat: float
    lng: float
    temp_min_proximas_24h: float | None = None
    prob_precipitacion: float | None = Field(default=None, ge=0, le=1)


class FcmTokenBody(BaseModel):
    token: str = Field(min_length=10, max_length=512)
    plataforma: str = Field(default="android", max_length=32)
