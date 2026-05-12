"""Panel administrativo interactivo (demo, memoria local)."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, Path, Query, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from ..activity import USER_LAST_SEEN, active_within_minutes, touch_user
from ..config import ADMIN_DASHBOARD_TOKEN, DEV_USERS
from ..security import decode_token_subject_optional

router = APIRouter(tags=["admin"], prefix="/admin")
ACTIVE_WINDOW_MINUTES = 15
CATALOGO_PRODUCTOS: list[dict] = []
NEXT_PRODUCTO_ID = 1
CLIMA_CONFIG = {"temp_min_critica": -2.0, "prob_lluvia_critica": 0.85}


class UserCreateBody(BaseModel):
    username: str = Field(min_length=3, max_length=60)
    password: str = Field(min_length=4, max_length=120)


class PasswordUpdateBody(BaseModel):
    password: str = Field(min_length=4, max_length=120)


class CatalogoProductoBody(BaseModel):
    nombre: str = Field(min_length=2, max_length=120)
    categoria: str = Field(min_length=2, max_length=80)
    unidad: str = Field(min_length=1, max_length=20)
    precio: float = Field(ge=0)


class ClimaConfigBody(BaseModel):
    temp_min_critica: float
    prob_lluvia_critica: float = Field(ge=0, le=1)


def _normalize_username(raw: str) -> str:
    return raw.strip().lower()


def verify_admin_access(
    request: Request,
    x_admin_token: Annotated[str | None, Header(alias="X-Admin-Token")] = None,
    token: Annotated[str | None, Query()] = None,
) -> bool:
    got = x_admin_token or token or ""
    if got and got == ADMIN_DASHBOARD_TOKEN:
        return True
    auth = request.headers.get("authorization", "")
    if auth.lower().startswith("bearer "):
        parts = auth.split()
        if len(parts) == 2:
            subject = decode_token_subject_optional(parts[1])
            if subject == "admin":
                return True
    raise HTTPException(status_code=403, detail="Acceso admin requerido")


def _stats_dict() -> dict:
    n_active, users_recent = active_within_minutes(ACTIVE_WINDOW_MINUTES)
    return {
        "usuarios_registrados": len(DEV_USERS),
        "activos_estimados": n_active,
        "ventana_activos_min": ACTIVE_WINDOW_MINUTES,
        "usuarios_recientes": users_recent,
        "usuarios_con_presencia_registrada": sorted(USER_LAST_SEEN.keys()),
    }


@router.get("/api/stats", dependencies=[Depends(verify_admin_access)])
def stats_json() -> dict:
    return _stats_dict()


@router.get("/api/users", dependencies=[Depends(verify_admin_access)])
def users_list() -> dict:
    return {"items": sorted(DEV_USERS.keys())}


@router.post("/api/users", dependencies=[Depends(verify_admin_access)])
def users_create(body: UserCreateBody) -> dict:
    username = _normalize_username(body.username)
    if username in DEV_USERS:
        raise HTTPException(status_code=409, detail="El usuario ya existe")
    DEV_USERS[username] = body.password
    touch_user(username)
    return {"ok": True, "username": username}


@router.put("/api/users/{username}/password", dependencies=[Depends(verify_admin_access)])
def users_change_password(
    username: Annotated[str, Path(min_length=1)],
    body: PasswordUpdateBody,
) -> dict:
    key = _normalize_username(username)
    if key not in DEV_USERS:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    DEV_USERS[key] = body.password
    return {"ok": True, "username": key}


@router.delete("/api/users/{username}", dependencies=[Depends(verify_admin_access)])
def users_delete(username: Annotated[str, Path(min_length=1)]) -> dict:
    key = _normalize_username(username)
    if key == "admin":
        raise HTTPException(status_code=400, detail="No puedes eliminar el usuario admin demo")
    if key not in DEV_USERS:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    DEV_USERS.pop(key, None)
    USER_LAST_SEEN.pop(key, None)
    return {"ok": True, "username": key}


@router.post("/api/activity/{username}", dependencies=[Depends(verify_admin_access)])
def activity_touch(username: Annotated[str, Path(min_length=1)]) -> dict:
    key = _normalize_username(username)
    if key not in DEV_USERS:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    touch_user(key)
    return {"ok": True, "username": key}


@router.post("/api/settings/active-window/{minutes}", dependencies=[Depends(verify_admin_access)])
def settings_active_window(minutes: Annotated[int, Path(ge=1, le=240)]) -> dict:
    global ACTIVE_WINDOW_MINUTES
    ACTIVE_WINDOW_MINUTES = minutes
    return {"ok": True, "active_window_minutes": ACTIVE_WINDOW_MINUTES}


@router.get("/api/catalogo-productos", dependencies=[Depends(verify_admin_access)])
def catalogo_list() -> dict:
    return {"items": CATALOGO_PRODUCTOS}


@router.post("/api/catalogo-productos", dependencies=[Depends(verify_admin_access)])
def catalogo_create(body: CatalogoProductoBody) -> dict:
    global NEXT_PRODUCTO_ID
    item = {
        "id": NEXT_PRODUCTO_ID,
        "nombre": body.nombre,
        "categoria": body.categoria,
        "unidad": body.unidad,
        "precio": body.precio,
    }
    NEXT_PRODUCTO_ID += 1
    CATALOGO_PRODUCTOS.append(item)
    return {"ok": True, "item": item}


@router.delete("/api/catalogo-productos/{item_id}", dependencies=[Depends(verify_admin_access)])
def catalogo_delete(item_id: Annotated[int, Path(ge=1)]) -> dict:
    for i, item in enumerate(CATALOGO_PRODUCTOS):
        if item["id"] == item_id:
            CATALOGO_PRODUCTOS.pop(i)
            return {"ok": True, "item_id": item_id}
    raise HTTPException(status_code=404, detail="Producto no encontrado")


@router.get("/api/config-clima", dependencies=[Depends(verify_admin_access)])
def clima_get() -> dict:
    return CLIMA_CONFIG


@router.put("/api/config-clima", dependencies=[Depends(verify_admin_access)])
def clima_put(body: ClimaConfigBody) -> dict:
    CLIMA_CONFIG["temp_min_critica"] = body.temp_min_critica
    CLIMA_CONFIG["prob_lluvia_critica"] = body.prob_lluvia_critica
    return {"ok": True, "config": CLIMA_CONFIG}


@router.get("/panel", response_class=HTMLResponse)
def admin_panel(_: bool = Depends(verify_admin_access)) -> str:
    return """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>Agro Pachamarca - Admin</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 980px; margin: 1.5rem auto; padding: 0 1rem; background: #f8fafc; color: #0f172a; }
    h1,h2 { margin: 0.4rem 0 0.8rem; }
    .cards { display:grid; grid-template-columns: repeat(auto-fit,minmax(180px,1fr)); gap:0.8rem; margin: 0.8rem 0 1rem; }
    .card { background:white; border:1px solid #dbe3ef; border-radius:10px; padding:0.9rem; }
    .big { font-size:1.8rem; font-weight:700; }
    .grid { display:grid; grid-template-columns: 1fr 1fr; gap: 0.8rem; }
    .section { background:white; border:1px solid #dbe3ef; border-radius:10px; padding:0.9rem; }
    .row { display:flex; gap:0.45rem; margin: 0.45rem 0; flex-wrap:wrap; }
    input, button { padding:0.45rem 0.6rem; border-radius:8px; border:1px solid #cbd5e1; font-size:0.92rem; }
    button { cursor:pointer; background:#2563eb; color:white; border-color:#2563eb; }
    button.secondary { background:#0f172a; border-color:#0f172a; }
    button.warn { background:#b91c1c; border-color:#b91c1c; }
    ul { padding-left: 1.1rem; }
    small { color:#475569; }
    pre { white-space:pre-wrap; background:#0b1020; color:#d1f1ff; border-radius:8px; padding:0.7rem; max-height:220px; overflow:auto; }
  </style>
</head>
<body>
  <h1>Panel Admin Agro Pachamarca</h1>
  <small>Demo en memoria (reiniciar backend resetea datos). Protegido por token de admin.</small>
  <div class="cards">
    <div class="card"><div>Usuarios registrados</div><div class="big" id="kUsers">-</div></div>
    <div class="card"><div>Activos (ventana)</div><div class="big" id="kActive">-</div></div>
    <div class="card"><div>Ventana activa (min)</div><div class="big" id="kWindow">-</div></div>
  </div>

  <div class="grid">
    <div class="section">
      <h2>Usuarios</h2>
      <div class="row">
        <input id="newUser" placeholder="usuario"/>
        <input id="newPass" placeholder="password"/>
        <button onclick="createUser()">Crear</button>
      </div>
      <div class="row">
        <input id="chgUser" placeholder="usuario"/>
        <input id="chgPass" placeholder="nuevo password"/>
        <button class="secondary" onclick="changePass()">Cambiar password</button>
      </div>
      <div class="row">
        <input id="actUser" placeholder="usuario"/>
        <button class="secondary" onclick="touchUser()">Marcar activo</button>
      </div>
      <div class="row">
        <input id="delUser" placeholder="usuario"/>
        <button class="warn" onclick="deleteUser()">Eliminar</button>
      </div>
      <ul id="usersList"></ul>
    </div>

    <div class="section">
      <h2>Configuracion</h2>
      <div class="row">
        <input id="winMin" type="number" min="1" max="240" placeholder="minutos activos"/>
        <button onclick="setWindow()">Guardar ventana</button>
      </div>
      <h2>Recientes</h2>
      <ul id="recentList"></ul>
      <h2>JSON / Logs</h2>
      <pre id="logBox">{}</pre>
    </div>
  </div>

  <p><small><a href="/docs">API docs</a></small></p>

  <script>
    const q = new URLSearchParams(window.location.search);
    const token = q.get("token") || "";
    const logBox = document.getElementById("logBox");

    async function api(path, options = {}) {
      const url = `/admin${path}${path.includes("?") ? "&" : "?"}token=${encodeURIComponent(token)}`;
      const res = await fetch(url, { ...options, headers: { "Content-Type": "application/json", ...(options.headers || {}) } });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.detail || `HTTP ${res.status}`);
      logBox.textContent = JSON.stringify(data, null, 2);
      return data;
    }

    function val(id) { return document.getElementById(id).value.trim(); }
    function setText(id, text) { document.getElementById(id).textContent = text; }

    async function refresh() {
      try {
        const stats = await api("/api/stats");
        const users = await api("/api/users");
        setText("kUsers", stats.usuarios_registrados);
        setText("kActive", stats.activos_estimados);
        setText("kWindow", stats.ventana_activos_min);
        document.getElementById("usersList").innerHTML =
          users.items.map(u => `<li>${u}</li>`).join("") || "<li>(sin usuarios)</li>";
        document.getElementById("recentList").innerHTML =
          (stats.usuarios_recientes || []).map(u => `<li>${u}</li>`).join("") || "<li>(ninguno)</li>";
      } catch (e) {
        logBox.textContent = String(e);
      }
    }

    async function createUser() {
      await api("/api/users", { method: "POST", body: JSON.stringify({ username: val("newUser"), password: val("newPass") }) });
      await refresh();
    }
    async function changePass() {
      const u = val("chgUser");
      await api(`/api/users/${encodeURIComponent(u)}/password`, { method: "PUT", body: JSON.stringify({ password: val("chgPass") }) });
      await refresh();
    }
    async function touchUser() {
      const u = val("actUser");
      await api(`/api/activity/${encodeURIComponent(u)}`, { method: "POST" });
      await refresh();
    }
    async function deleteUser() {
      const u = val("delUser");
      await api(`/api/users/${encodeURIComponent(u)}`, { method: "DELETE" });
      await refresh();
    }
    async function setWindow() {
      const n = Number(val("winMin") || "15");
      await api(`/api/settings/active-window/${n}`, { method: "POST" });
      await refresh();
    }

    refresh();
    setInterval(refresh, 7000);
  </script>
</body>
</html>"""
