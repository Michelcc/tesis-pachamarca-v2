class DiaPronostico {
  const DiaPronostico({
    required this.fecha,
    required this.tempMinC,
    required this.tempMaxC,
    required this.probPrecipitacion,
    required this.descripcion,
  });

  final String fecha;
  final double tempMinC;
  final double tempMaxC;
  final double probPrecipitacion;
  final String descripcion;

  factory DiaPronostico.fromJson(Map<String, dynamic> j) {
    return DiaPronostico(
      fecha: j['fecha'] as String,
      tempMinC: (j['temp_min_c'] as num).toDouble(),
      tempMaxC: (j['temp_max_c'] as num).toDouble(),
      probPrecipitacion: (j['prob_precipitacion'] as num).toDouble(),
      descripcion: j['descripcion'] as String? ?? '',
    );
  }
}

class PronosticoResponse {
  const PronosticoResponse({
    required this.fuente,
    required this.lat,
    required this.lng,
    required this.dias,
  });

  final String fuente;
  final double lat;
  final double lng;
  final List<DiaPronostico> dias;

  factory PronosticoResponse.fromJson(Map<String, dynamic> j) {
    final raw = j['dias'] as List<dynamic>? ?? [];
    return PronosticoResponse(
      fuente: j['fuente'] as String? ?? 'unknown',
      lat: (j['lat'] as num).toDouble(),
      lng: (j['lng'] as num).toDouble(),
      dias: raw.map((e) => DiaPronostico.fromJson(e as Map<String, dynamic>)).toList(),
    );
  }
}

class TopCultivo {
  const TopCultivo({required this.rank, required this.cultivo, required this.probabilidad});

  final int rank;
  final String cultivo;
  final double probabilidad;

  factory TopCultivo.fromJson(Map<String, dynamic> j) {
    return TopCultivo(
      rank: (j['rank'] as num).toInt(),
      cultivo: j['cultivo'] as String,
      probabilidad: (j['probabilidad'] as num).toDouble(),
    );
  }
}

class PrediccionCultivoResponse {
  const PrediccionCultivoResponse({required this.modelo, required this.top3});

  final String modelo;
  final List<TopCultivo> top3;

  factory PrediccionCultivoResponse.fromJson(Map<String, dynamic> j) {
    final raw = j['top3'] as List<dynamic>? ?? [];
    return PrediccionCultivoResponse(
      modelo: j['modelo'] as String? ?? 'unknown',
      top3: raw.map((e) => TopCultivo.fromJson(e as Map<String, dynamic>)).toList(),
    );
  }
}

class EvaluacionAlerta {
  const EvaluacionAlerta({
    required this.ts,
    required this.nivel,
    required this.alertas,
  });

  final String ts;
  final String nivel;
  final List<Map<String, dynamic>> alertas;

  factory EvaluacionAlerta.fromJson(Map<String, dynamic> j) {
    final raw = j['alertas'] as List<dynamic>? ?? [];
    return EvaluacionAlerta(
      ts: j['ts'] as String? ?? '',
      nivel: j['nivel'] as String? ?? 'bajo',
      alertas: raw.map((e) => Map<String, dynamic>.from(e as Map)).toList(),
    );
  }
}
