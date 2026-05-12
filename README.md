# Tesis Pachamarca - Sistema Móvil Inteligente

## Proyecto de Investigación

**Sistema móvil inteligente basado en Machine Learning y geolocalización para la predicción de cultivos y generación de alertas tempranas ante riesgos climáticos como soporte a la toma de decisiones agrícolas en zonas rurales del distrito de Pachamarca, Huancavelica – 2026.**

## Equipo de investigación

- Ccente Quispe, Michel Frederik
- Salazar Espinoza, Gimena
- Maglioni Arana, Caparachin

## Universidad

Universidad Continental – Facultad de Ingeniería – Escuela Académico Profesional de Ingeniería de Sistemas e Informática (Huancayo, 2026).

## Guía operativa completa (Word + API + Flutter + ML + Docker)

Pasos unificados, credenciales, endpoints y notas FCM/ONNX: **[docs/GUIA_COMPLETA.md](docs/GUIA_COMPLETA.md)**.

## Cómo generar el anteproyecto en Word (.docx)

### Requisitos previos

- **Windows 10/11** (verificado).
- **Python 3.10 o superior**: descarga desde [python.org](https://www.python.org/downloads/) y marca la opción _Add Python to PATH_ durante la instalación.

### Opción A – Doble clic (recomendado)

1. Abre la carpeta del proyecto en el Explorador de Windows.
2. Haz doble clic en `run.bat`.
3. Espera mientras crea el entorno virtual, instala dependencias y genera el documento.
4. Al finalizar se abrirá la carpeta `docs/anteproyecto/output/` con el archivo `anteproyecto_completo.docx`.

### Opción B – PowerShell

```powershell
cd C:\Users\Michel\Documents\tesis-pachamarca
.\setup.ps1
```

> Si PowerShell bloquea la ejecución del script, ejecuta primero:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

### Opción C – Manual (Python directo)

```powershell
cd C:\Users\Michel\Documents\tesis-pachamarca
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python docs\anteproyecto\generate_docx.py
```

## Fase 2 — Código (Flutter + API + ML + Docker)

1. **Backend:** `cd backend` → venv → `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000` (ver `backend/README.md` y `/docs`).  
2. **Móvil:** `cd mobile` → `.\bootstrap.ps1` (primera vez) → `flutter run` (emulador usa `http://10.0.2.2:8000` por defecto).  
3. **ML:** `cd ml` → `pip install -r requirements.txt` → `python scripts/train_and_export_onnx.py`.  
4. **Docker:** `docker compose -f infra/docker-compose.yml up --build`.

Detalle, credenciales y checklist: **[docs/GUIA_COMPLETA.md](docs/GUIA_COMPLETA.md)**.

## Documentación Word (estado)

El generador en `docs/anteproyecto/` produce el anteproyecto/tesis en **Word** (`docs/anteproyecto/output/anteproyecto_completo.docx`). Tras abrirlo, actualiza campos (**F9**).

## Estructura del repositorio

```text
tesis-pachamarca/
├── README.md
├── run.bat, setup.ps1, requirements.txt
├── docs/
│   ├── anteproyecto/       # Generador .docx (Python)
│   └── GUIA_COMPLETA.md    # Operación integral del proyecto
├── backend/                # FastAPI 1.0 (JWT, parcelas, clima mock, predicción, alertas)
├── mobile/                 # Flutter (login, mapa+SQLite, clima, recomendación)
├── ml/                     # Export ONNX + meta JSON
└── infra/                  # docker-compose (API)
```

## Stack tecnológico (resumen ejecutable)

- **App móvil:** Flutter 3.x, Riverpod, go_router, Dio + JWT, sqflite (parcelas + outbox), flutter_map.  
- **Backend:** FastAPI (Python 3.12), JWT, routers modulares, datos en memoria (demo). Roadmap: PostGIS, Redis, workers.  
- **ML:** scikit-learn + `skl2onnx` (`ml/scripts/train_and_export_onnx.py`). El API usa **reglas** en `crop_rules.py` hasta integrar el ONNX en servidor.  
- **Notificaciones:** FCM documentado en guía (no forzado en `pubspec` para no romper build sin Firebase).  
- **Infra:** `infra/docker-compose.yml`.

## Metodología

ASITDD – AI-Symbiotic Integrity Test-Driven Development, integrando Test-Driven Development, Behavior-Driven Development y Security-Driven Development, alineado a OWASP Top 10, NIST SP 800-218 y ISO/IEC 25010.

## Licencia

Trabajo académico de pregrado. Todos los derechos reservados © 2026 a los autores.
