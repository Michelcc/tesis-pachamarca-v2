# Agro Pachamarca · Aplicativo Web (Node.js + Express + Pug + IA local)

Versión web del sistema **Agro Pachamarca** implementada con **arquitectura MVC clásica**
para satisfacer los criterios académicos de una tesis de Ingeniería de Sistemas e
Informática (Universidad Continental – Huancayo, 2026).

Reemplaza el frontend Flutter / React Native (`mobile/`) por:

- **Modelo:** SQLite local (`better-sqlite3`) + cliente HTTP al API FastAPI (`backend/`).
- **Vista:** plantillas **Pug** + **Bootstrap 5** + **Leaflet** (mapa OpenStreetMap).
- **Controlador:** rutas Express (`routes/`).
- **IA / Machine Learning (motor local Node.js):**
  - `services/ia.js` — reglas heurísticas portadas desde `backend/app/services/crop_rules.py`.
  - Predicción **top-3 de cultivos** (Papa, Maíz amiláceo, Quinua, Cebada) basada en
    altitud, mes, precipitación y temperatura mínima.
  - Pronóstico climático mock 7 días (determinista por coordenadas).
  - Evaluación de riesgo (heladas, lluvias intensas, granizadas).

**Fallback automático:** la app intenta primero el backend FastAPI; si no responde
(timeout / 5xx / red caída) **conmuta automáticamente al motor de IA local**, mostrando
un badge "Motor IA local" en la interfaz. Esto permite que la aplicación funcione
**completamente offline** para defensas de tesis sin conexión.

---

## 1. Requisitos

- **Node.js 18+** ([descargar LTS](https://nodejs.org/))
- El backend FastAPI corriendo (local o desplegado).
  - Local: `cd ../backend && uvicorn app.main:app --reload`
  - Público (por defecto): `https://agro-pachamarca-api.onrender.com`

---

## 2. Cómo ejecutar

### Opción A – Doble clic (Windows)

```
iniciar_webapp.cmd
```

Instala dependencias la primera vez, crea `.env` si no existe y arranca el servidor.

### Opción B – Manual (multiplataforma)

```bash
cd webapp
cp .env.example .env        # en Windows: copy .env.example .env
npm install
npm start
```

Servidor en **http://localhost:3000**.

### Usuarios demo (funcionan offline gracias a la base local)

| Usuario       | Password   | Rol           |
|---------------|------------|---------------|
| `agricultor`  | `demo2026` | Usuario común |
| `admin`       | `admin2026`| Administrador |

Si el backend FastAPI está activo, se intenta primero el login remoto. Si no responde,
se valida contra la tabla `usuarios_local` de SQLite (puedes crear más usuarios desde
`/login` → "Crear cuenta" o desde el panel admin).

---

## 3. Estructura (MVC)

```
webapp/
├── app.js                  # Punto de entrada (Express + sesiones + Pug)
├── package.json
├── .env.example            # Configuración (PORT, API_BASE_URL, SESSION_SECRET)
├── iniciar_webapp.cmd      # Lanzador Windows
│
├── routes/                 # Controlador
│   ├── index.js            # Login, register, logout, home, configurar API
│   ├── parcelas.js         # CRUD local + sincronización outbox
│   ├── clima.js            # Pronóstico, evaluación y sugeridos
│   ├── recomendacion.js    # Predicción ML de cultivo
│   ├── productos.js        # Inventario local
│   └── admin.js            # Panel admin (usuarios, catálogo, config)
│
├── views/                  # Vista (plantillas Pug)
│   ├── layout.pug          # Layout base con Bootstrap 5 + Leaflet
│   ├── partials/
│   │   ├── navbar.pug
│   │   └── flash.pug
│   ├── login.pug
│   ├── home.pug
│   ├── parcelas.pug        # incluye mapa Leaflet/OSM con marcadores
│   ├── nueva-parcela.pug
│   ├── clima.pug
│   ├── recomendacion.pug
│   ├── productos.pug
│   ├── admin.pug
│   └── error.pug
│
├── services/               # Modelo (lógica de negocio reusable)
│   ├── api.js              # Cliente Axios al backend FastAPI + fallback a IA local
│   ├── ia.js               # **Motor de IA local** (recomendación, clima mock, riesgos)
│   └── productosCatalogo.js  # Reglas de sugeridos (puerto del móvil)
│
├── data/                   # Modelo (persistencia local)
│   └── localdb.js          # SQLite (parcelas, outbox, productos)
│
├── middleware/
│   └── auth.js             # requireAuth / requireAdmin
│
└── public/                 # Estáticos
    └── css/styles.css
```

---

## 4. Mapeo móvil → web

| Pantalla móvil (React Native / Flutter) | Ruta web | Vista Pug |
|---|---|---|
| `LoginScreen`           | `GET  /login`            | `login.pug` |
| `HomeScreen`            | `GET  /home`             | `home.pug` |
| `ParcelasScreen` + mapa | `GET  /parcelas`         | `parcelas.pug` (Leaflet) |
| `NuevaParcelaScreen`    | `GET  /parcelas/nueva`   | `nueva-parcela.pug` |
| `ClimaScreen`           | `GET  /clima`            | `clima.pug` |
| `RecomendacionScreen`   | `GET  /recomendacion`    | `recomendacion.pug` |
| `ProductosScreen`       | `GET  /productos`        | `productos.pug` |
| `AdminWebScreen`        | `GET  /admin`            | `admin.pug` |

Endpoints del API FastAPI que se consumen (sin cambios respecto al móvil):

- `POST /auth/login`, `POST /auth/register`
- `GET  /health`
- `GET  /clima/pronostico`
- `POST /alertas/evaluar`, `GET /alertas/recientes`
- `POST /predicciones/cultivo`
- `POST /parcelas` (vía outbox)
- `GET  /admin/api/stats`, `/users`, `/catalogo-productos`, `/config-clima`
  (+ POST/PUT/DELETE equivalentes)

---

## 5. Patrón outbox (offline-first)

Igual que el móvil: al crear una parcela se guarda en SQLite con
`pendiente_sincronizar = 1` y se encola en `outbox`. Al pulsar **Sincronizar**
en `/parcelas`, el servidor recorre la cola e invoca el API.

Si la red falla, el registro queda local. Los marcadores naranjas en el mapa
indican "pendiente".

---

## 6. ¿Por qué Pug y no Flutter? (justificación para la tesis)

| Criterio académico | Flutter (anterior) | **Pug + Express (este)** |
|---|---|---|
| Patrón arquitectónico | Reactivo / widgets | **MVC clásico explícito** |
| Manipulación del DOM | Oculta (engine propio) | **Directa y demostrable** |
| Protocolos web | Abstraídos | **HTTP, sesiones y cookies a la vista** |
| Renderizado | Cliente (canvas) | **Servidor (SSR)** |
| Curva para evaluadores | Caja negra | **Transparente y auditable** |
| Compatibilidad | Móvil nativo | **Cualquier navegador** |

---

## 7. Motor de IA local — detalle

Implementado en `services/ia.js` y conectado vía `services/api.js`. Tres componentes:

### 7.1 Recomendación de cultivos (`recomendarCultivos`)

Heurística agronómica para la sierra peruana:

```
peso_base = { Papa: 0.45, Maiz: 0.28, Quinua: 0.15, Cebada: 0.12 }

if altitud > 3800: ⇒ favorece Quinua y Cebada
if altitud < 2800: ⇒ favorece Maíz amiláceo
if temp_min < 2 C: ⇒ +0.08 Papa, +0.05 Cebada
if precipitacion > 25 mm/sem: ⇒ +0.06 Maíz, +0.04 Quinua
if mes in {12, 1, 2}: ⇒ +0.05 Cebada, +0.03 Papa
```

Se devuelven los 3 cultivos con mayor peso, normalizados a probabilidades que suman 1.

### 7.2 Pronóstico climático (`pronostico7Dias`)

Genera 7 días determinísticos a partir de `seed = (|lat|·1000 + |lng|·1000) mod 997`,
usando una onda senoidal para temperaturas y probabilidad de lluvia. Replica la fórmula
de `backend/app/services/clima_mock.py`.

### 7.3 Evaluación de riesgo (`evaluarRiesgo`)

| Condición                                  | Alerta              | Nivel  |
|--------------------------------------------|---------------------|--------|
| `temp_min <= 0 °C`                         | Helada              | Alto   |
| `prob_lluvia >= 0.7`                       | Precipitación       | Medio  |
| `temp_min <= 2 °C` **y** `prob_lluvia >= 0.85` | Granizada      | Alto   |

Los registros se persisten en SQLite (`alertas_historial`) cuando el backend no está
disponible y aparecen en el historial de la vista `/clima`.

---

## 8. Despliegue / Dominio público

### 8.1 Opción A — Dominio público INSTANTÁNEO (SSH / localhost.run) ⭐ RECOMENDADO

**Doble clic en Windows:** ejecuta `dominio_publico.cmd` (arranca la webapp y
abre el túnel SSH en una sola operación).

**Manual:** mientras el servidor corre en `localhost:3000`, en otra terminal:

```bash
ssh -o StrictHostKeyChecking=accept-new -R 80:localhost:3000 nokey@localhost.run
```

Aparece algo como:

```
XXXXXXXXXXXX.lhr.life tunneled with tls termination, https://XXXXXXXXXXXX.lhr.life
```

**Comparte ese URL** con tu asesor / jurado de tesis. Funciona desde cualquier
parte del mundo, HTTPS válido, **sin pantalla intermedia ni password**.

Ventajas vs. LocalTunnel:

- No requiere instalar nada (OpenSSH viene con Windows 10/11).
- No tiene "tunnel password" molesta.
- Más estable: no choca con firewalls de puertos altos.
- Subdominio aleatorio nuevo en cada sesión (más seguro para demos).

> **Tip:** crea una cuenta gratis en <https://localhost.run> y carga tu clave
> SSH pública para conservar el mismo subdominio personalizado entre sesiones.

### 8.2 Opción B — LocalTunnel (alternativa, a veces falla con firewall)

```bash
npm run publico
```

Te da `https://agro-pachamarca-2026.loca.lt`, **pero**:

- Pide "Tunnel Password" al primer visitante (la IP pública del PC host;
  consíguela en <https://loca.lt/mytunnelpassword>).
- En Windows con firewall corporativo a veces falla con
  `connection refused: localtunnel.me:34xxx`.

### 8.3 Opción C — Despliegue PERMANENTE en Render.com (gratis, sin tarjeta)

1. Sube este repositorio a GitHub.
2. Ve a <https://dashboard.render.com> → **New** → **Blueprint**.
3. Selecciona tu repositorio (Render detecta `webapp/render.yaml`).
4. Click **Apply**. En 3-4 minutos tendrás:

   ```
   https://agro-pachamarca-webapp.onrender.com
   ```

Variables ya configuradas en `render.yaml`:

- `API_BASE_URL` → backend FastAPI público.
- `SESSION_SECRET` → autogenerado por Render.
- `PORT` → 10000 (lo inyecta Render).

> El plan free se "duerme" tras 15 min de inactividad; el primer request tarda
> ~30 s en despertarlo. Para defensas formales sube de plan ($7/mes "Starter").

### 8.4 Opción D — Docker (cualquier nube)

```bash
cd webapp
docker build -t agro-pachamarca-webapp .
docker run -p 3000:3000 -e API_BASE_URL=https://agro-pachamarca-api.onrender.com agro-pachamarca-webapp
```

Compatible con: Fly.io, Railway, Azure Container Apps, Google Cloud Run, AWS ECS, VPS con Docker.

### 8.5 Opción E — Cloudflare Tunnel (subdominio estable)

```powershell
winget install --id Cloudflare.cloudflared
cloudflared tunnel --url http://localhost:3000
```

Te entrega una URL `https://*.trycloudflare.com` estable.

### Variables de entorno (todos los métodos)

- `PORT` — Puerto local (default `3000`; Render usa `10000`).
- `API_BASE_URL` — URL del backend FastAPI. Default: `https://agro-pachamarca-api.onrender.com`.
- `SESSION_SECRET` — Clave aleatoria para cookies de sesión.
- `REMOTE_TIMEOUT_MS` — Timeout en ms para llamadas al backend (default 8000).
  Pasado este tiempo, conmuta a IA local.

---

## 9. Licencia

Trabajo académico de pregrado. © 2026 — Ccente Quispe, Salazar Espinoza, Maglioni Arana.
