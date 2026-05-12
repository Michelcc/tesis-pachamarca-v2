import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/api/dio_client.dart';
import '../../core/ml/crop_onnx_local.dart';
import '../../core/models/api_models.dart';

final cropOnnxProvider = FutureProvider<CropOnnxLocal>((ref) async {
  final m = CropOnnxLocal();
  await m.load();
  ref.onDispose(m.dispose);
  return m;
});

final prediccionNotifierProvider =
    AsyncNotifierProvider<PrediccionNotifier, PrediccionCultivoResponse?>(PrediccionNotifier.new);

class PrediccionNotifier extends AsyncNotifier<PrediccionCultivoResponse?> {
  @override
  Future<PrediccionCultivoResponse?> build() async => null;

  Future<void> consultar({
    required double lat,
    required double lng,
    double? altitudMsnm,
    int? mes,
    double? precipitacionMmSemana,
    double? tempMinC,
    double? tempMaxC,
  }) async {
    state = const AsyncLoading();
    state = await AsyncValue.guard(() async {
      final dio = ref.read(dioProvider);
      final res = await dio.post<Map<String, dynamic>>(
        '/predicciones/cultivo',
        data: <String, dynamic>{
          'lat': lat,
          'lng': lng,
          if (altitudMsnm != null) 'altitud_msnm': altitudMsnm,
          if (mes != null) 'mes': mes,
          if (precipitacionMmSemana != null) 'precipitacion_mm_semana': precipitacionMmSemana,
          if (tempMinC != null) 'temp_min_c': tempMinC,
          if (tempMaxC != null) 'temp_max_c': tempMaxC,
        },
      );
      return PrediccionCultivoResponse.fromJson(res.data!);
    });
  }
}
