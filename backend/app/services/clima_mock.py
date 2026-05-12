"""Pronóstico sintético 7 días (reemplazar por NASA POWER / OpenWeather / SENAMHI)."""

from __future__ import annotations

import math
from datetime import date, timedelta
from typing import Any


def generar_pronostico_7dias(lat: float, lng: float) -> dict[str, Any]:
    """Genera serie plausible solo con lat/lng (sin APIs externas)."""
    hoy = date.today()
    dias: list[dict[str, Any]] = []
    # “Semilla” determinista por coordenadas (reproducible en demo).
    seed = int((abs(lat * 1000) + abs(lng * 1000)) % 997)
    for i in range(7):
        d = hoy + timedelta(days=i)
        wobble = 0.5 * math.sin((seed + i * 13) / 7.0)
        tmin = 4 + wobble * 3 + (0.15 if lat < -11 else -0.5)
        tmax = 18 + wobble * 4
        prob_lluvia = max(0.05, min(0.85, 0.25 + 0.08 * math.sin((seed + i) / 5.0)))
        dias.append(
            {
                "fecha": d.isoformat(),
                "temp_min_c": round(tmin, 1),
                "temp_max_c": round(tmax, 1),
                "prob_precipitacion": round(prob_lluvia, 2),
                "descripcion": "Sintético (demo API)",
            }
        )
    return {
        "fuente": "mock-local",
        "lat": lat,
        "lng": lng,
        "dias": dias,
    }
