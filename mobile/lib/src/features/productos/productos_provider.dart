import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../data/models/producto_model.dart';
import '../../data/productos_repository.dart';
import 'productos_catalog.dart';

final productosProvider =
    AsyncNotifierProvider<ProductosNotifier, List<ProductoModel>>(ProductosNotifier.new);

class ProductosNotifier extends AsyncNotifier<List<ProductoModel>> {
  @override
  Future<List<ProductoModel>> build() async {
    return ref.read(productosRepositoryProvider).listProductos();
  }

  Future<void> recargar() async {
    state = const AsyncLoading();
    state = await AsyncValue.guard(
      () => ref.read(productosRepositoryProvider).listProductos(),
    );
  }

  Future<void> agregar({
    required String nombre,
    required String categoria,
    required double precio,
    required String unidad,
    required double stock,
  }) async {
    await ref.read(productosRepositoryProvider).insertProducto(
          nombre: nombre,
          categoria: categoria,
          precio: precio,
          unidad: unidad,
          stock: stock,
        );
    await recargar();
  }

  Future<void> cambiarDisponibilidad({
    required int id,
    required bool disponible,
  }) async {
    await ref.read(productosRepositoryProvider).toggleDisponible(id, disponible);
    await recargar();
  }

  Future<void> agregarSugeridos(List<ProductoSugerido> items) async {
    final repo = ref.read(productosRepositoryProvider);
    for (final p in items) {
      await repo.insertProducto(
        nombre: p.nombre,
        categoria: p.categoria,
        precio: p.precioReferencial,
        unidad: p.unidad,
        stock: p.stockSugerido,
      );
    }
    await recargar();
  }
}
