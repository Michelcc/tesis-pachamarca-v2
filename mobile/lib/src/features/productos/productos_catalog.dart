class ProductoSugerido {
  const ProductoSugerido({
    required this.nombre,
    required this.categoria,
    required this.unidad,
    required this.precioReferencial,
    required this.stockSugerido,
  });

  final String nombre;
  final String categoria;
  final String unidad;
  final double precioReferencial;
  final double stockSugerido;
}

class ProductosCatalogo {
  static const List<ProductoSugerido> _base = [
    ProductoSugerido(
      nombre: 'Abono orgánico',
      categoria: 'Fertilizante',
      unidad: 'kg',
      precioReferencial: 3.5,
      stockSugerido: 50,
    ),
    ProductoSugerido(
      nombre: 'Bioestimulante foliar',
      categoria: 'Bioinsumo',
      unidad: 'L',
      precioReferencial: 22,
      stockSugerido: 5,
    ),
  ];

  static final Map<String, List<ProductoSugerido>> _porCultivo = {
    'papa': const [
      ProductoSugerido(
        nombre: 'Semilla certificada de papa',
        categoria: 'Semilla',
        unidad: 'kg',
        precioReferencial: 4.8,
        stockSugerido: 80,
      ),
      ProductoSugerido(
        nombre: 'Fungicida para tizón',
        categoria: 'Protección',
        unidad: 'L',
        precioReferencial: 38,
        stockSugerido: 4,
      ),
    ],
    'quinua': const [
      ProductoSugerido(
        nombre: 'Semilla de quinua',
        categoria: 'Semilla',
        unidad: 'kg',
        precioReferencial: 18,
        stockSugerido: 20,
      ),
      ProductoSugerido(
        nombre: 'Trampa para aves',
        categoria: 'Protección',
        unidad: 'unidad',
        precioReferencial: 15,
        stockSugerido: 6,
      ),
    ],
    'maíz amiláceo': const [
      ProductoSugerido(
        nombre: 'Semilla de maíz amiláceo',
        categoria: 'Semilla',
        unidad: 'kg',
        precioReferencial: 9.5,
        stockSugerido: 40,
      ),
      ProductoSugerido(
        nombre: 'Fertilizante NPK',
        categoria: 'Fertilizante',
        unidad: 'kg',
        precioReferencial: 6.2,
        stockSugerido: 60,
      ),
    ],
    'maiz amilaceo': const [
      ProductoSugerido(
        nombre: 'Semilla de maíz amiláceo',
        categoria: 'Semilla',
        unidad: 'kg',
        precioReferencial: 9.5,
        stockSugerido: 40,
      ),
      ProductoSugerido(
        nombre: 'Fertilizante NPK',
        categoria: 'Fertilizante',
        unidad: 'kg',
        precioReferencial: 6.2,
        stockSugerido: 60,
      ),
    ],
    'cebada': const [
      ProductoSugerido(
        nombre: 'Semilla de cebada',
        categoria: 'Semilla',
        unidad: 'kg',
        precioReferencial: 6.8,
        stockSugerido: 35,
      ),
      ProductoSugerido(
        nombre: 'Herbicida selectivo para gramíneas',
        categoria: 'Protección',
        unidad: 'L',
        precioReferencial: 30,
        stockSugerido: 2,
      ),
    ],
    'trigo': const [
      ProductoSugerido(
        nombre: 'Semilla de trigo',
        categoria: 'Semilla',
        unidad: 'kg',
        precioReferencial: 7.2,
        stockSugerido: 40,
      ),
      ProductoSugerido(
        nombre: 'Fungicida para roya',
        categoria: 'Protección',
        unidad: 'L',
        precioReferencial: 35,
        stockSugerido: 3,
      ),
    ],
    'haba': const [
      ProductoSugerido(
        nombre: 'Semilla de haba',
        categoria: 'Semilla',
        unidad: 'kg',
        precioReferencial: 11.5,
        stockSugerido: 25,
      ),
      ProductoSugerido(
        nombre: 'Inoculante para leguminosas',
        categoria: 'Bioinsumo',
        unidad: 'kg',
        precioReferencial: 18,
        stockSugerido: 5,
      ),
    ],
    'arveja': const [
      ProductoSugerido(
        nombre: 'Semilla de arveja',
        categoria: 'Semilla',
        unidad: 'kg',
        precioReferencial: 12.5,
        stockSugerido: 25,
      ),
      ProductoSugerido(
        nombre: 'Tutorado y rafia agrícola',
        categoria: 'Herramienta',
        unidad: 'paquete',
        precioReferencial: 24,
        stockSugerido: 3,
      ),
    ],
    'palta': const [
      ProductoSugerido(
        nombre: 'Plantón de palta',
        categoria: 'Plantón',
        unidad: 'unidad',
        precioReferencial: 14,
        stockSugerido: 40,
      ),
      ProductoSugerido(
        nombre: 'Corrector de calcio y boro',
        categoria: 'Fertilizante',
        unidad: 'kg',
        precioReferencial: 19,
        stockSugerido: 10,
      ),
    ],
    'caf\u00e9': const [
      ProductoSugerido(
        nombre: 'Plantón de café',
        categoria: 'Plantón',
        unidad: 'unidad',
        precioReferencial: 3.2,
        stockSugerido: 120,
      ),
      ProductoSugerido(
        nombre: 'Fungicida para roya del café',
        categoria: 'Protección',
        unidad: 'L',
        precioReferencial: 42,
        stockSugerido: 3,
      ),
    ],
    'cafe': const [
      ProductoSugerido(
        nombre: 'Plantón de café',
        categoria: 'Plantón',
        unidad: 'unidad',
        precioReferencial: 3.2,
        stockSugerido: 120,
      ),
      ProductoSugerido(
        nombre: 'Fungicida para roya del café',
        categoria: 'Protección',
        unidad: 'L',
        precioReferencial: 42,
        stockSugerido: 3,
      ),
    ],
    'cacao': const [
      ProductoSugerido(
        nombre: 'Plantón de cacao',
        categoria: 'Plantón',
        unidad: 'unidad',
        precioReferencial: 3.5,
        stockSugerido: 120,
      ),
      ProductoSugerido(
        nombre: 'Biofungicida para moniliasis',
        categoria: 'Bioinsumo',
        unidad: 'L',
        precioReferencial: 36,
        stockSugerido: 3,
      ),
    ],
    'banano': const [
      ProductoSugerido(
        nombre: 'Hijuelos de banano',
        categoria: 'Plantón',
        unidad: 'unidad',
        precioReferencial: 4.8,
        stockSugerido: 80,
      ),
      ProductoSugerido(
        nombre: 'Fertilizante potásico',
        categoria: 'Fertilizante',
        unidad: 'kg',
        precioReferencial: 8.3,
        stockSugerido: 40,
      ),
    ],
    'yuca': const [
      ProductoSugerido(
        nombre: 'Estacas de yuca',
        categoria: 'Semilla',
        unidad: 'paquete',
        precioReferencial: 22,
        stockSugerido: 6,
      ),
      ProductoSugerido(
        nombre: 'Insecticida para mosca blanca',
        categoria: 'Protección',
        unidad: 'L',
        precioReferencial: 27,
        stockSugerido: 2,
      ),
    ],
    'frijol': const [
      ProductoSugerido(
        nombre: 'Semilla de frijol',
        categoria: 'Semilla',
        unidad: 'kg',
        precioReferencial: 10.2,
        stockSugerido: 28,
      ),
      ProductoSugerido(
        nombre: 'Inoculante rizobial',
        categoria: 'Bioinsumo',
        unidad: 'kg',
        precioReferencial: 16,
        stockSugerido: 4,
      ),
    ],
    'tomate': const [
      ProductoSugerido(
        nombre: 'Semilla híbrida de tomate',
        categoria: 'Semilla',
        unidad: 'sobre',
        precioReferencial: 18,
        stockSugerido: 4,
      ),
      ProductoSugerido(
        nombre: 'Controlador de polilla del tomate',
        categoria: 'Protección',
        unidad: 'L',
        precioReferencial: 44,
        stockSugerido: 2,
      ),
    ],
    'cebolla': const [
      ProductoSugerido(
        nombre: 'Semilla de cebolla',
        categoria: 'Semilla',
        unidad: 'sobre',
        precioReferencial: 14,
        stockSugerido: 5,
      ),
      ProductoSugerido(
        nombre: 'Fungicida para mildiu',
        categoria: 'Protección',
        unidad: 'L',
        precioReferencial: 31,
        stockSugerido: 2,
      ),
    ],
  };

  static final Map<String, List<ProductoSugerido>> _porAlertaKeyword = {
    'helad': const [
      ProductoSugerido(
        nombre: 'Manta térmica agrícola',
        categoria: 'Protección climática',
        unidad: 'rollo',
        precioReferencial: 75,
        stockSugerido: 2,
      ),
      ProductoSugerido(
        nombre: 'Bioestimulante anti-estrés',
        categoria: 'Bioinsumo',
        unidad: 'L',
        precioReferencial: 28,
        stockSugerido: 4,
      ),
    ],
    'lluv': const [
      ProductoSugerido(
        nombre: 'Fungicida preventivo',
        categoria: 'Protección',
        unidad: 'L',
        precioReferencial: 32,
        stockSugerido: 3,
      ),
      ProductoSugerido(
        nombre: 'Bomba de achique',
        categoria: 'Herramienta',
        unidad: 'unidad',
        precioReferencial: 180,
        stockSugerido: 1,
      ),
    ],
    'graniz': const [
      ProductoSugerido(
        nombre: 'Malla antigranizo',
        categoria: 'Protección climática',
        unidad: 'rollo',
        precioReferencial: 95,
        stockSugerido: 1,
      ),
    ],
    'sequ': const [
      ProductoSugerido(
        nombre: 'Cinta de riego por goteo',
        categoria: 'Riego',
        unidad: 'rollo',
        precioReferencial: 55,
        stockSugerido: 2,
      ),
      ProductoSugerido(
        nombre: 'Tanque de almacenamiento',
        categoria: 'Riego',
        unidad: 'unidad',
        precioReferencial: 240,
        stockSugerido: 1,
      ),
    ],
  };

  static List<ProductoSugerido> sugeridosPorCultivo(String cultivo) {
    final key = cultivo.trim().toLowerCase();
    final list = <ProductoSugerido>[..._base];
    final direct = _porCultivo[key];
    if (direct != null) {
      list.addAll(direct);
    } else {
      for (final entry in _porCultivo.entries) {
        if (key.contains(entry.key) || entry.key.contains(key)) {
          list.addAll(entry.value);
        }
      }
    }
    return _sinDuplicados(list);
  }

  static List<ProductoSugerido> sugeridosPorAlertas(Iterable<String> mensajes) {
    final out = <ProductoSugerido>[];
    for (final raw in mensajes) {
      final m = raw.toLowerCase();
      for (final entry in _porAlertaKeyword.entries) {
        if (m.contains(entry.key)) out.addAll(entry.value);
      }
    }
    return _sinDuplicados(out);
  }

  static List<ProductoSugerido> _sinDuplicados(List<ProductoSugerido> input) {
    final seen = <String>{};
    final out = <ProductoSugerido>[];
    for (final p in input) {
      final k = p.nombre.toLowerCase();
      if (seen.add(k)) out.add(p);
    }
    return out;
  }
}
