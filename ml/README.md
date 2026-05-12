# ML — Agro Pachamarca

## Entorno

```powershell
cd ml
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## Generar `crop_model.onnx`

```powershell
python scripts/train_and_export_onnx.py
```

Archivos en `ml/artifacts/`:

- `crop_model.onnx` — modelo para **ONNX Runtime** (móvil o servidor).
- `crop_model_meta.json` — orden de características y clases.

## Integración

1. Copia `crop_model.onnx` a `mobile/assets/models/` (crea la carpeta).
2. En `mobile/pubspec.yaml` añade bajo `flutter: > assets:` la ruta `assets/models/crop_model.onnx`.
3. Añade la dependencia `onnxruntime` y carga el modelo en un `Isolate` o en el hilo principal según tamaño.

El backend actual usa **reglas heurísticas** en `app/services/crop_rules.py`; puedes reemplazar `predicciones.py` por inferencia `onnxruntime` en Python si lo necesitas.
