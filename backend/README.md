# Backend — Agro Pachamarca (FastAPI)

API REST: autenticación JWT, parcelas y alertas persistidas con **SQLAlchemy** (SQLite por defecto o **PostgreSQL + PostGIS** con `DATABASE_URL`), pronóstico mock 7 días, recomendación de cultivos, evaluación de alertas e historial, registro de tokens FCM.

## Arranque local

```powershell
cd C:\Users\Michel\Documents\tesis-pachamarca\backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- **OpenAPI / Swagger:** http://127.0.0.1:8000/docs  
- Variables de entorno opcionales: `JWT_SECRET`, `ACCESS_TOKEN_HOURS`, `DATABASE_URL` (si no se define, usa `sqlite:///./agro_local.db` en el directorio de trabajo), `ADMIN_DASHBOARD_TOKEN` (token para el panel web; por defecto de desarrollo: `cambiar-en-produccion-pachamarca` — **cámbialo en internet público**).

## Docker

Desde la raíz del repositorio:

```bash
docker compose -f infra/docker-compose.yml up --build
```

## Credenciales demo

| Usuario | Contraseña |
|---------|------------|
| agricultor | demo2026 |
| admin | admin2026 |

## Rutas

| Método | Ruta | Auth |
|--------|------|------|
| GET | `/health` | No |
| POST | `/auth/login` | No |
| GET | `/parcelas` | Bearer |
| POST | `/parcelas` | Bearer |
| GET | `/clima/pronostico` | Bearer |
| POST | `/predicciones/cultivo` | Bearer |
| POST | `/alertas/evaluar` | Bearer |
| GET | `/alertas/recientes` | Bearer |
| POST | `/dispositivos/fcm-token` | Bearer |
| GET | `/admin/panel?token=...` | Token admin (query o header `X-Admin-Token`) |
| GET | `/admin/api/stats` | Igual (JSON: usuarios, activos ~15 min) |
| GET/POST/DELETE | `/admin/api/catalogo-productos` | Admin (Bearer admin o token) |
| GET/PUT | `/admin/api/config-clima` | Admin (Bearer admin o token) |

### Panel web (admin ligero)

- Abre en el navegador: `http://127.0.0.1:8000/admin/panel?token=TU_ADMIN_DASHBOARD_TOKEN`
- Muestra **cuántos usuarios hay registrados** (tabla demo en memoria `DEV_USERS`) y una **estimación de activos** (login o petición autenticada en los últimos 15 minutos; datos en RAM del proceso uvicorn).
- Para exponerlo en internet necesitas HTTPS + firewall + token secreto fuerte en `ADMIN_DASHBOARD_TOKEN`. Es un panel **demo de tesis**, no sustituye a un panel empresarial completo.

### Dominio propio (administradores)

- Si desplegas en Render, puedes añadir un dominio propio en **Settings > Custom Domains**.
- Luego apunta DNS (CNAME/A) según Render y usa HTTPS.
- Configura `ADMIN_DASHBOARD_TOKEN` en Render y entra con:
  `https://tu-dominio.com/admin/panel?token=TU_TOKEN`.

## Estructura del código

```text
backend/app/
├── main.py              # FastAPI + CORS + routers + lifespan (init_db)
├── database.py          # motor SQLAlchemy, sesión, init_db (PostGIS si Postgres)
├── models_db.py         # ORM parcelas, alertas, tokens FCM
├── crud.py              # operaciones de persistencia
├── config.py            # JWT_SECRET, usuarios demo
├── schemas.py           # Pydantic
├── security.py          # JWT encode/decode
├── deps.py              # Depends(current_user, get_db)
├── routers/           # admin, health, auth, parcelas, clima, predicciones, alertas, devices
└── services/            # clima_mock, crop_rules, riesgo
```
