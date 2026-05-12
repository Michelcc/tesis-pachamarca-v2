"use strict";

const path = require("path");
const fs = require("fs");
const Database = require("better-sqlite3");

const DB_DIR = path.join(__dirname);
const DB_PATH = path.join(DB_DIR, "local.db");

if (!fs.existsSync(DB_DIR)) fs.mkdirSync(DB_DIR, { recursive: true });

const db = new Database(DB_PATH);
db.pragma("journal_mode = WAL");

function ensureSchema() {
  db.exec(`
    CREATE TABLE IF NOT EXISTS parcelas (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      nombre TEXT NOT NULL,
      lat REAL NOT NULL,
      lng REAL NOT NULL,
      altitud_msnm REAL,
      cultivo_actual TEXT,
      pendiente_sincronizar INTEGER NOT NULL DEFAULT 1,
      created_at INTEGER NOT NULL
    );

    CREATE TABLE IF NOT EXISTS outbox (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      method TEXT NOT NULL,
      path TEXT NOT NULL,
      body_json TEXT NOT NULL,
      enviado INTEGER NOT NULL DEFAULT 0,
      created_at INTEGER NOT NULL
    );

    CREATE TABLE IF NOT EXISTS productos (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      nombre TEXT NOT NULL,
      categoria TEXT NOT NULL,
      precio REAL NOT NULL,
      unidad TEXT NOT NULL,
      stock REAL NOT NULL DEFAULT 0,
      disponible INTEGER NOT NULL DEFAULT 1,
      created_at INTEGER NOT NULL
    );

    CREATE TABLE IF NOT EXISTS alertas_historial (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      ts TEXT NOT NULL,
      owner TEXT NOT NULL,
      lat REAL NOT NULL,
      lng REAL NOT NULL,
      nivel TEXT NOT NULL,
      alertas_json TEXT NOT NULL,
      created_at INTEGER NOT NULL
    );

    CREATE TABLE IF NOT EXISTS usuarios_local (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      username TEXT NOT NULL UNIQUE,
      password TEXT NOT NULL,
      created_at INTEGER NOT NULL
    );
  `);

  const seed = db.prepare("SELECT COUNT(*) as n FROM usuarios_local").get();
  if (seed.n === 0) {
    const insert = db.prepare(
      "INSERT INTO usuarios_local (username, password, created_at) VALUES (?, ?, ?)"
    );
    const now = Date.now();
    insert.run("agricultor", "demo2026", now);
    insert.run("admin", "admin2026", now);
  }
}

function getUsuarioLocal(username) {
  return db
    .prepare("SELECT * FROM usuarios_local WHERE LOWER(username) = LOWER(?)")
    .get(username);
}

function crearUsuarioLocal(username, password) {
  db.prepare(
    "INSERT INTO usuarios_local (username, password, created_at) VALUES (?, ?, ?)"
  ).run(username, password, Date.now());
}

function listarUsuariosLocal() {
  return db.prepare("SELECT username FROM usuarios_local ORDER BY created_at ASC").all().map((r) => r.username);
}

function actualizarPasswordLocal(username, password) {
  db.prepare("UPDATE usuarios_local SET password = ? WHERE LOWER(username) = LOWER(?)")
    .run(password, username);
}

function eliminarUsuarioLocal(username) {
  db.prepare("DELETE FROM usuarios_local WHERE LOWER(username) = LOWER(?)").run(username);
}

function insertarAlerta(registro) {
  db.prepare(
    `INSERT INTO alertas_historial (ts, owner, lat, lng, nivel, alertas_json, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?)`
  ).run(
    registro.ts,
    registro.owner || "anonimo",
    registro.lat,
    registro.lng,
    registro.nivel,
    JSON.stringify(registro.alertas || []),
    Date.now()
  );
}

function listarAlertas(owner, limite = 50) {
  const rows = db
    .prepare(
      "SELECT ts, owner, lat, lng, nivel, alertas_json FROM alertas_historial WHERE owner = ? ORDER BY created_at DESC LIMIT ?"
    )
    .all(owner, limite);
  return rows.map((r) => ({
    ts: r.ts,
    owner: r.owner,
    lat: r.lat,
    lng: r.lng,
    nivel: r.nivel,
    alertas: JSON.parse(r.alertas_json)
  }));
}

function listParcelas() {
  return db.prepare("SELECT * FROM parcelas ORDER BY created_at DESC").all();
}

function insertLocalAndEnqueue({ nombre, lat, lng, altitudMsnm, cultivoActual }) {
  const createdAt = Date.now();
  const result = db
    .prepare(
      `INSERT INTO parcelas (nombre, lat, lng, altitud_msnm, cultivo_actual, pendiente_sincronizar, created_at)
       VALUES (?, ?, ?, ?, ?, 1, ?)`
    )
    .run(nombre, lat, lng, altitudMsnm ?? null, cultivoActual ?? null, createdAt);

  const body = {
    local_id: Number(result.lastInsertRowid),
    nombre,
    lat,
    lng,
    ...(altitudMsnm != null ? { altitud_msnm: altitudMsnm } : {}),
    ...(cultivoActual ? { cultivo_actual: cultivoActual } : {})
  };

  db.prepare(
    "INSERT INTO outbox (method, path, body_json, enviado, created_at) VALUES (?, ?, ?, 0, ?)"
  ).run("POST", "/parcelas", JSON.stringify(body), createdAt);

  return result.lastInsertRowid;
}

async function sincronizarOutbox(axiosInstance) {
  const rows = db
    .prepare("SELECT * FROM outbox WHERE enviado = 0 ORDER BY created_at ASC")
    .all();
  let ok = 0;
  for (const row of rows) {
    const body = JSON.parse(row.body_json);
    try {
      await axiosInstance.request({ method: row.method, url: row.path, data: body });
      db.prepare("UPDATE outbox SET enviado = 1 WHERE id = ?").run(row.id);
      if (typeof body.local_id === "number") {
        db.prepare("UPDATE parcelas SET pendiente_sincronizar = 0 WHERE id = ?").run(body.local_id);
      }
      ok += 1;
    } catch (e) {
      break;
    }
  }
  return ok;
}

function listProductos() {
  return db.prepare("SELECT * FROM productos ORDER BY created_at DESC").all();
}

function insertProducto({ nombre, categoria, precio, unidad, stock }) {
  db.prepare(
    `INSERT INTO productos (nombre, categoria, precio, unidad, stock, disponible, created_at)
     VALUES (?, ?, ?, ?, ?, 1, ?)`
  ).run(nombre, categoria, precio, unidad, stock, Date.now());
}

function toggleDisponible(id, disponible) {
  db.prepare("UPDATE productos SET disponible = ? WHERE id = ?").run(disponible ? 1 : 0, id);
}

module.exports = {
  ensureSchema,
  listParcelas,
  insertLocalAndEnqueue,
  sincronizarOutbox,
  listProductos,
  insertProducto,
  toggleDisponible,
  getUsuarioLocal,
  crearUsuarioLocal,
  listarUsuariosLocal,
  actualizarPasswordLocal,
  eliminarUsuarioLocal,
  insertarAlerta,
  listarAlertas
};
