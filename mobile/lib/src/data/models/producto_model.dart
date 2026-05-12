class ProductoModel {
  const ProductoModel({
    required this.id,
    required this.nombre,
    required this.categoria,
    required this.precio,
    required this.unidad,
    required this.stock,
    required this.disponible,
    required this.createdAtMs,
  });

  final int id;
  final String nombre;
  final String categoria;
  final double precio;
  final String unidad;
  final double stock;
  final bool disponible;
  final int createdAtMs;

  factory ProductoModel.fromMap(Map<String, Object?> map) {
    return ProductoModel(
      id: map['id']! as int,
      nombre: map['nombre']! as String,
      categoria: map['categoria']! as String,
      precio: (map['precio'] as num).toDouble(),
      unidad: map['unidad']! as String,
      stock: (map['stock'] as num).toDouble(),
      disponible: (map['disponible'] as int) == 1,
      createdAtMs: map['created_at']! as int,
    );
  }
}
