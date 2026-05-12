import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'local_database.dart';
import 'models/producto_model.dart';

final productosRepositoryProvider = Provider<ProductosRepository>((ref) {
  return ProductosRepository(ref);
});

class ProductosRepository {
  ProductosRepository(this._ref);

  final Ref _ref;

  Future<List<ProductoModel>> listProductos() async {
    final db = await _ref.read(localDatabaseProvider.future);
    final rows = await db.query('productos', orderBy: 'created_at DESC');
    return rows.map(ProductoModel.fromMap).toList();
  }

  Future<int> insertProducto({
    required String nombre,
    required String categoria,
    required double precio,
    required String unidad,
    required double stock,
  }) async {
    final db = await _ref.read(localDatabaseProvider.future);
    return db.insert('productos', {
      'nombre': nombre,
      'categoria': categoria,
      'precio': precio,
      'unidad': unidad,
      'stock': stock,
      'disponible': 1,
      'created_at': DateTime.now().millisecondsSinceEpoch,
    });
  }

  Future<void> toggleDisponible(int id, bool disponible) async {
    final db = await _ref.read(localDatabaseProvider.future);
    await db.update(
      'productos',
      {'disponible': disponible ? 1 : 0},
      where: 'id = ?',
      whereArgs: [id],
    );
  }
}
