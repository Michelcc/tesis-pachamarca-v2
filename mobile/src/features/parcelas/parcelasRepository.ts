import { apiClient } from "../../api/client";
import { getDb } from "../../data/database";
import { Parcela } from "../../types/models";

export async function listParcelas(): Promise<Parcela[]> {
  const db = await getDb();
  return db.getAllAsync<Parcela>("SELECT * FROM parcelas ORDER BY created_at DESC");
}

export async function insertLocalAndEnqueue(input: {
  nombre: string;
  lat: number;
  lng: number;
  altitudMsnm?: number;
  cultivoActual?: string;
}) {
  const db = await getDb();
  const createdAt = Date.now();
  const result = await db.runAsync(
    `INSERT INTO parcelas (nombre, lat, lng, altitud_msnm, cultivo_actual, pendiente_sincronizar, created_at)
     VALUES (?, ?, ?, ?, ?, 1, ?)`,
    input.nombre,
    input.lat,
    input.lng,
    input.altitudMsnm ?? null,
    input.cultivoActual ?? null,
    createdAt
  );

  const body = {
    local_id: Number(result.lastInsertRowId),
    nombre: input.nombre,
    lat: input.lat,
    lng: input.lng,
    ...(input.altitudMsnm != null ? { altitud_msnm: input.altitudMsnm } : {}),
    ...(input.cultivoActual ? { cultivo_actual: input.cultivoActual } : {})
  };

  await db.runAsync(
    "INSERT INTO outbox (method, path, body_json, enviado, created_at) VALUES (?, ?, ?, 0, ?)",
    "POST",
    "/parcelas",
    JSON.stringify(body),
    createdAt
  );
}

export async function sincronizarOutbox() {
  const db = await getDb();
  const rows = await db.getAllAsync<{
    id: number;
    method: string;
    path: string;
    body_json: string;
  }>("SELECT * FROM outbox WHERE enviado = 0 ORDER BY created_at ASC");

  let ok = 0;
  for (const row of rows) {
    const body = JSON.parse(row.body_json) as Record<string, unknown>;
    try {
      await apiClient.request({ method: row.method, url: row.path, data: body });
      await db.runAsync("UPDATE outbox SET enviado = 1 WHERE id = ?", row.id);
      if (typeof body.local_id === "number") {
        await db.runAsync(
          "UPDATE parcelas SET pendiente_sincronizar = 0 WHERE id = ?",
          body.local_id
        );
      }
      ok += 1;
    } catch {
      break;
    }
  }
  return ok;
}
