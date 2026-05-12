"""Reglas simples de recomendación (si no hay modelo ML desplegado)."""

from __future__ import annotations

from typing import Any


def recomendar_cultivos(
    *,
    lat: float,
    lng: float,
    altitud_msnm: float | None,
    mes: int | None,
    precipitacion_mm_semana: float | None,
    temp_min_c: float | None,
    temp_max_c: float | None,
) -> dict[str, Any]:
    """Devuelve top-3 con probabilidades heurísticas (suma ≈ 1)."""
    alt = altitud_msnm if altitud_msnm is not None else 3200.0
    m = mes or 5

    # Heurística sierra: mayor peso a papa en frío/altura; maíz en valles más bajos.
    papa = 0.45
    maiz = 0.28
    quinua = 0.15
    cebada = 0.12

    if alt > 3800:
        papa, maiz, quinua, cebada = 0.35, 0.12, 0.38, 0.15
    elif alt < 2800:
        papa, maiz, quinua, cebada = 0.25, 0.45, 0.18, 0.12

    if temp_min_c is not None and temp_min_c < 2:
        papa += 0.08
        cebada += 0.05
    if precipitacion_mm_semana is not None and precipitacion_mm_semana > 25:
        maiz += 0.06
        quinua += 0.04

    if m in (12, 1, 2):
        cebada += 0.05
        papa += 0.03

    raw = [
        ("Papa", papa),
        ("Maíz amiláceo", maiz),
        ("Quinua", quinua),
        ("Cebada", cebada),
    ]
    raw.sort(key=lambda x: x[1], reverse=True)
    top3 = raw[:3]
    s = sum(p for _, p in top3) or 1.0
    top3n = [(n, round(p / s, 4)) for n, p in top3]

    return {
        "modelo": "reglas-heuristicas-v1",
        "entrada": {
            "lat": lat,
            "lng": lng,
            "altitud_msnm": altitud_msnm,
            "mes": mes,
            "precipitacion_mm_semana": precipitacion_mm_semana,
            "temp_min_c": temp_min_c,
            "temp_max_c": temp_max_c,
        },
        "top3": [
            {"rank": i + 1, "cultivo": nombre, "probabilidad": prob}
            for i, (nombre, prob) in enumerate(top3n)
        ],
    }
