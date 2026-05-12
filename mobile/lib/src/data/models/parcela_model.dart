class ParcelaModel {
  const ParcelaModel({
    required this.id,
    required this.nombre,
    required this.lat,
    required this.lng,
    this.altitudMsnm,
    this.cultivoActual,
    required this.pendienteSincronizar,
    required this.createdAtMs,
  });

  final int id;
  final String nombre;
  final double lat;
  final double lng;
  final double? altitudMsnm;
  final String? cultivoActual;
  final bool pendienteSincronizar;
  final int createdAtMs;

  factory ParcelaModel.fromMap(Map<String, Object?> map) {
    return ParcelaModel(
      id: map['id']! as int,
      nombre: map['nombre']! as String,
      lat: (map['lat'] as num).toDouble(),
      lng: (map['lng'] as num).toDouble(),
      altitudMsnm: map['altitud_msnm'] != null ? (map['altitud_msnm'] as num).toDouble() : null,
      cultivoActual: map['cultivo_actual'] as String?,
      pendienteSincronizar: (map['pendiente_sincronizar'] as int) == 1,
      createdAtMs: map['created_at']! as int,
    );
  }

  Map<String, Object?> toInsertMap() {
    return {
      'nombre': nombre,
      'lat': lat,
      'lng': lng,
      'altitud_msnm': altitudMsnm,
      'cultivo_actual': cultivoActual,
      'pendiente_sincronizar': pendienteSincronizar ? 1 : 0,
      'created_at': DateTime.now().millisecondsSinceEpoch,
    };
  }
}
