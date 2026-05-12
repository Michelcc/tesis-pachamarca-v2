"""
Entrena un RandomForest toy (3 cultivos) y exporta ONNX para la app móvil.

Salida: ml/artifacts/crop_model.onnx
Copia manual a: mobile/assets/models/crop_model.onnx (y declara el asset en pubspec.yaml).
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType
from sklearn.ensemble import RandomForestClassifier

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "ml" / "artifacts"
ART.mkdir(parents=True, exist_ok=True)

# Características: lat, lng, altitud_km, mes_norm (0-1), precip_mm, tmin, tmax
rng = np.random.default_rng(42)
n = 800
lat = rng.uniform(-12.6, -12.1, size=n)
lng = rng.uniform(-75.4, -74.9, size=n)
alt = rng.uniform(2600, 4200, size=n)
mes = rng.integers(1, 13, size=n)
precip = rng.uniform(0, 80, size=n)
tmin = rng.uniform(-4, 12, size=n)
tmax = rng.uniform(8, 26, size=n)

X = np.column_stack([lat, lng, alt / 1000.0, mes / 12.0, precip, tmin, tmax])

# Etiquetas 0=papa, 1=maiz, 2=quinua (simplificación)
y = np.zeros(n, dtype=np.int64)
y[(alt > 3600) | (tmin < 2)] = 2
y[(alt < 3000) & (precip > 30)] = 1

clf = RandomForestClassifier(
    n_estimators=80,
    max_depth=8,
    random_state=42,
    class_weight="balanced",
)
clf.fit(X, y)

onx = convert_sklearn(
    clf,
    initial_types=[("float_input", FloatTensorType([None, 7]))],
    target_opset=12,
)

out_path = ART / "crop_model.onnx"
out_path.write_bytes(onx.SerializeToString())

meta = {
    "features": ["lat", "lng", "altitud_km", "mes_norm", "precip_mm", "tmin_c", "tmax_c"],
    "classes": ["papa", "maiz", "quinua"],
    "samples": int(n),
}
(ART / "crop_model_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
print(f"OK: {out_path} ({out_path.stat().st_size} bytes)")
print("Meta:", meta)
