# Guía completa — Proyecto Tesis Agro Pachamarca (2026)

Este repositorio incluye **documentación Word** (generador Python), **backend FastAPI**, **app Flutter**, **pipeline ML** (export ONNX) e **infra Docker** de desarrollo.

---

## 1. Requisitos generales

| Componente | Versión sugerida |
|------------|------------------|
| Windows | 10/11 |
| Python | 3.10+ (documentación + backend + ML) |
| Flutter | 3.24+ stable (canal stable) |
| Docker Desktop | Opcional (para `docker compose`) |
| Android Studio | Para SDK Android y emulador |

---

## 2. Documentación Word (.docx)

```powershell
cd C:\Users\Michel\Documents\tesis-pachamarca
.\run.bat
```

Salida: `docs\anteproyecto\output\anteproyecto_completo.docx`  
En Word: actualizar campos (**F9**) para índices.

---

## 3. Backend API (FastAPI)

### 3.1 Local (sin Docker, recomendado para Windows)

> Nota: usar **Python 3.11** para evitar incompatibilidades recientes de ORM con 3.14.

```powershell
cd C:\Users\Michel\Documents\tesis-pachamarca\backend
.\start_backend_311.ps1
```

- Documentación OpenAPI: `http://127.0.0.1:8000/docs`
- Variables opcionales: `JWT_SECRET`, `ACCESS_TOKEN_HOURS`

### 3.2 Docker

Desde la raíz del repo:

```bash
docker compose -f infra/docker-compose.yml up --build
```

### 3.3 Credenciales demo

| Usuario | Contraseña |
|---------|------------|
| agricultor | demo2026 |
| admin | admin2026 |

### 3.4 Endpoints principales

| Método | Ruta | Auth | Descripción |
|--------|------|------|----------------|
| GET | `/health` | No | Estado del servicio |
| POST | `/auth/login` | No | JWT de acceso |
| POST | `/auth/register` | No | Crea usuario para pruebas/demo |
| GET | `/parcelas` | Bearer | Lista parcelas del usuario (memoria) |
| POST | `/parcelas` | Bearer | Crea parcela (memoria) |
| GET | `/clima/pronostico` | Bearer | Pronóstico 7 días **mock** |
| POST | `/predicciones/cultivo` | Bearer | Top-3 cultivos (reglas heurísticas) |
| POST | `/alertas/evaluar` | Bearer | Evalúa riesgo y guarda historial |
| GET | `/alertas/recientes` | Bearer | Historial de evaluaciones |

---

## 4. App móvil (Flutter)

### 4.1 Primera configuración

```powershell
cd C:\Users\Michel\Documents\tesis-pachamarca\mobile
.\bootstrap.ps1
flutter pub get
flutter run
```

`bootstrap.ps1` crea `android/` / `ios/` si faltan, sin borrar `lib/`.

### 4.2 URL del API

- **Android USB (recomendado para desarrollo):** por defecto `http://127.0.0.1:8000` con `adb reverse`.
- **Dispositivo físico sin USB:** usar URL pública HTTPS (sección 9).
- **Otra URL:**

```powershell
flutter run --dart-define=API_BASE_URL=http://192.168.1.10:8000
```

### 4.3 Flujo recomendado de prueba

1. Levanta el backend (§3).  
2. Ejecuta la app, inicia sesión (`agricultor` / `demo2026`).  
3. **Inicio:** comprueba `/health`.  
4. **Parcelas:** crea parcela local → sincroniza (icono nube).  
5. **Clima:** carga pronóstico mock → evalúa alertas → revisa historial.  
6. **Cultivo:** consulta recomendación con parámetros editables.

### 4.4 Ejecución rápida Android + USB

```powershell
cd C:\Users\Michel\Documents\tesis-pachamarca\mobile
.\run_android_usb.ps1
```

Esto aplica `adb reverse tcp:8000 tcp:8000` y ejecuta `flutter run`.

---

## 5. Machine Learning y ONNX

```powershell
cd C:\Users\Michel\Documents\tesis-pachamarca\ml
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python scripts/train_and_export_onnx.py
```

Genera `ml/artifacts/crop_model.onnx` y `crop_model_meta.json`.  
Instrucciones para copiar a Flutter: `mobile/assets/models/README.txt`.

---

## 6. Notificaciones FCM (opcional)

La app **no incluye** `firebase_messaging` por defecto (evita romper el build sin `google-services.json`). Pasos resumidos:

1. Crea proyecto en Firebase Console.  
2. Añade app Android con el `applicationId` de `android/app/build.gradle` (tras `flutter create`).  
3. Descarga `google-services.json` a `android/app/`.  
4. Ejecuta `flutterfire configure` o aplica manualmente los plugins Gradle según la documentación oficial.  
5. Añade dependencias `firebase_core` y `firebase_messaging` y registra el token en tu backend para enviar alertas.

---

## 7. Próximos hitos técnicos (tesis)

- PostgreSQL + PostGIS y reemplazo del almacén en memoria.  
- Integración real NASA POWER / OpenWeather / SENAMHI.  
- Inferencia ONNX en servidor y/o `onnxruntime` en Flutter.  
- CI (GitHub Actions): `pytest`, `flutter test`, análisis estático.

---

## 8. Estructura del repositorio (resumen)

```text
tesis-pachamarca/
├── README.md
├── run.bat, setup.ps1, requirements.txt
├── docs/
│   ├── anteproyecto/          # Generador Word
│   └── GUIA_COMPLETA.md       # Este flujo operativo
├── backend/                   # FastAPI v1
├── mobile/                    # Flutter
├── ml/                        # Scripts + artifacts ONNX
└── infra/                     # docker-compose
```

---

## 9. Modo tesis (sin USB, cualquier internet)

Para que la app funcione fuera de tu red local y sin cable:

1. Despliega backend en un hosting público (Render / Railway / Fly.io).
2. Obtén URL fija HTTPS, por ejemplo: `https://api-agro-pachamarca.onrender.com`.
3. En login de la app define esa URL en "URL API" (o compila con `--dart-define=API_BASE_URL=...`).
4. Verifica endpoints:
   - `GET /health`
   - `POST /auth/register`
   - `POST /auth/login`

Checklist de defensa/demo:
- Backend público activo.
- Usuario de demo creado.
- Login funcionando con datos móviles.
- Flujo completo: inicio -> parcelas -> clima -> recomendación.
