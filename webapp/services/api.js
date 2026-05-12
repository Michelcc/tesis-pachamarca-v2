"use strict";

const axios = require("axios");
const ia = require("./ia");
const localdb = require("../data/localdb");

const DEFAULT_API = process.env.API_BASE_URL || "https://agro-pachamarca-api.onrender.com";
const REMOTE_TIMEOUT = Number(process.env.REMOTE_TIMEOUT_MS) || 8000;

function apiClient(req) {
  const baseURL = req.session?.apiBaseUrl || DEFAULT_API;
  const headers = {};
  if (req.session?.token) {
    headers.Authorization = `Bearer ${req.session.token}`;
  }
  return axios.create({ baseURL, timeout: REMOTE_TIMEOUT, headers });
}

function defaultApiBaseUrl() {
  return DEFAULT_API;
}

async function tryRemote(req, fn) {
  try {
    const client = apiClient(req);
    return { ok: true, data: await fn(client), source: "remote" };
  } catch (err) {
    return { ok: false, error: err, source: "local" };
  }
}

async function health(req) {
  const res = await tryRemote(req, (c) => c.get("/health").then((r) => r.data));
  if (res.ok) return { status: res.data?.status || "ok", source: "remote", url: apiClient(req).defaults.baseURL };
  return { status: "ok (motor IA local)", source: "local", error: res.error.message, url: apiClient(req).defaults.baseURL };
}

async function login(req, username, password) {
  const remote = await tryRemote(req, (c) =>
    c.post("/auth/login", { username, password }).then((r) => r.data)
  );
  if (remote.ok && remote.data?.access_token) {
    return { token: remote.data.access_token, source: "remote" };
  }
  const u = localdb.getUsuarioLocal(username);
  if (!u || u.password !== password) {
    throw new Error("Credenciales invalidas (validado contra base local).");
  }
  return { token: `local:${Buffer.from(u.username).toString("base64")}`, source: "local" };
}

async function register(req, username, password) {
  const remote = await tryRemote(req, (c) =>
    c.post("/auth/register", { username, password }).then((r) => r.data)
  );
  if (remote.ok) return { source: "remote" };
  if (localdb.getUsuarioLocal(username)) {
    throw new Error("El usuario ya existe (en base local).");
  }
  localdb.crearUsuarioLocal(username, password);
  return { source: "local" };
}

// Estrategia: la IA local de la webapp (24 cultivos Sierra, scoring agroecologico)
// es MAS rica que la del backend (4 cultivos heuristicos). Por defecto preferimos
// la local para predicciones/clima/alertas. Para forzar el backend en su lugar,
// exporta PREFER_REMOTE_AI=true.
const PREFER_REMOTE_AI = String(process.env.PREFER_REMOTE_AI || "").toLowerCase() === "true";

async function climaPronostico(req, lat, lng) {
  if (PREFER_REMOTE_AI) {
    const remote = await tryRemote(req, (c) =>
      c.get("/clima/pronostico", { params: { lat, lng } }).then((r) => r.data)
    );
    if (remote.ok) return { data: remote.data, source: "remote" };
  }
  return { data: ia.pronostico7Dias(lat, lng), source: "local" };
}

async function evaluarAlertas(req, payload, owner) {
  if (PREFER_REMOTE_AI) {
    const remote = await tryRemote(req, (c) =>
      c.post("/alertas/evaluar", payload).then((r) => r.data)
    );
    if (remote.ok) return { data: remote.data, source: "remote" };
  }
  const registro = ia.evaluarRiesgo({
    lat: payload.lat,
    lng: payload.lng,
    temp_min_proximas_24h: payload.temp_min_proximas_24h,
    prob_precipitacion: payload.prob_precipitacion
  });
  registro.owner = owner;
  localdb.insertarAlerta(registro);
  return { data: registro, source: "local" };
}

async function alertasRecientes(req, owner) {
  return { items: localdb.listarAlertas(owner, 50), source: "local" };
}

async function prediccionCultivo(req, payload) {
  if (PREFER_REMOTE_AI) {
    const remote = await tryRemote(req, (c) =>
      c.post("/predicciones/cultivo", payload).then((r) => r.data)
    );
    if (remote.ok) return { data: remote.data, source: "remote" };
  }
  return { data: ia.recomendarCultivos(payload), source: "local" };
}

module.exports = {
  apiClient,
  defaultApiBaseUrl,
  health,
  login,
  register,
  climaPronostico,
  evaluarAlertas,
  alertasRecientes,
  prediccionCultivo
};
