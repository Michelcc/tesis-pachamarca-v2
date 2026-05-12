import * as SQLite from "expo-sqlite";

let dbPromise: Promise<SQLite.SQLiteDatabase> | null = null;

async function openDb() {
  const db = await SQLite.openDatabaseAsync("agro_pachamarca.db");
  await db.execAsync(`
    PRAGMA journal_mode = WAL;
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
  `);
  return db;
}

export function getDb() {
  if (!dbPromise) dbPromise = openDb();
  return dbPromise;
}
