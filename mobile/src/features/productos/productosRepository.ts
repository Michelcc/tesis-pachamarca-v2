import { getDb } from "../../data/database";
import { Producto } from "../../types/models";

export async function listProductos(): Promise<Producto[]> {
  const db = await getDb();
  return db.getAllAsync<Producto>("SELECT * FROM productos ORDER BY created_at DESC");
}

export async function insertProducto(input: {
  nombre: string;
  categoria: string;
  precio: number;
  unidad: string;
  stock: number;
}) {
  const db = await getDb();
  await db.runAsync(
    `INSERT INTO productos (nombre, categoria, precio, unidad, stock, disponible, created_at)
     VALUES (?, ?, ?, ?, ?, 1, ?)`,
    input.nombre,
    input.categoria,
    input.precio,
    input.unidad,
    input.stock,
    Date.now()
  );
}

export async function toggleDisponible(id: number, disponible: boolean) {
  const db = await getDb();
  await db.runAsync("UPDATE productos SET disponible = ? WHERE id = ?", disponible ? 1 : 0, id);
}
