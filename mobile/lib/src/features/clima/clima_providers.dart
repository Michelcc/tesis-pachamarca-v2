import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/api/dio_client.dart';
import '../../core/models/api_models.dart';

/// Coordenadas usadas para pronóstico y evaluación de alertas en esta pantalla.
final climaConsultaLatLngProvider = StateProvider<(double, double)>((ref) => (-12.35, -75.18));

final climaPronosticoProvider = FutureProvider.autoDispose<PronosticoResponse>((ref) async {
  final (lat, lng) = ref.watch(climaConsultaLatLngProvider);
  final dio = ref.watch(dioProvider);
  final res = await dio.get<Map<String, dynamic>>(
    '/clima/pronostico',
    queryParameters: <String, dynamic>{
      'lat': lat,
      'lng': lng,
    },
  );
  return PronosticoResponse.fromJson(res.data!);
});

final alertasRecientesProvider = FutureProvider.autoDispose<List<Map<String, dynamic>>>((ref) async {
  final dio = ref.watch(dioProvider);
  final res = await dio.get<Map<String, dynamic>>('/alertas/recientes');
  final items = res.data?['items'] as List<dynamic>? ?? <dynamic>[];
  return items.map((e) => Map<String, dynamic>.from(e as Map)).toList();
});
