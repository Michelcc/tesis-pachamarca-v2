import 'dart:typed_data';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart' show rootBundle;
import 'package:onnxruntime/onnxruntime.dart';

/// Inferencia local opcional con `assets/models/crop_model.onnx` (generado en `ml/scripts/`).
///
/// Entrada alineada al script Python: [lat, lng, alt_km, mes_norm, precip, tmin, tmax].
class CropOnnxLocal {
  OrtSession? _session;

  static const _labels = ['papa', 'maíz amiláceo', 'quinua'];

  Future<void> load() async {
    if (kIsWeb) return;
    try {
      OrtEnv.instance.init();
      final raw = await rootBundle.load('assets/models/crop_model.onnx');
      final bytes = raw.buffer.asUint8List();
      _session = OrtSession.fromBuffer(bytes, OrtSessionOptions());
    } catch (e) {
      debugPrint('CropOnnxLocal: sin modelo o error de carga: $e');
      _session = null;
    }
  }

  bool get isLoaded => _session != null;

  /// Devuelve índice de clase (0..2) y etiqueta, o `null` si no hay sesión o falla inferencia.
  Future<({int index, String label, List<double>? probs})?> predictCrop({
    required double lat,
    required double lng,
    required double altitudMsnm,
    required int mes,
    double precipMm = 18,
    double tmin = 3,
    double tmax = 16,
  }) async {
    final session = _session;
    if (session == null) return null;

    final feats = <double>[
      lat,
      lng,
      altitudMsnm / 1000.0,
      mes / 12.0,
      precipMm,
      tmin,
      tmax,
    ];

    OrtValueTensor? inputTensor;
    try {
      inputTensor = OrtValueTensor.createTensorWithDataList(
        Float32List.fromList(feats),
        [1, 7],
      );
      final outs = session.run(
        OrtRunOptions(),
        <String, OrtValue>{'float_input': inputTensor},
      );
      if (outs.isEmpty) return null;

      final first = outs.first;
      if (first == null) return null;

      final v = first.value;
      if (v is List<int>) {
        final idx = v.isNotEmpty ? v.first.clamp(0, _labels.length - 1) : 0;
        return (index: idx, label: _labels[idx], probs: null);
      }
      if (v is Int32List && v.isNotEmpty) {
        final idx = v[0].clamp(0, _labels.length - 1);
        return (index: idx, label: _labels[idx], probs: null);
      }
      if (v is List<double>) {
        var best = 0;
        var mx = double.negativeInfinity;
        for (var i = 0; i < v.length && i < _labels.length; i++) {
          if (v[i] > mx) {
            mx = v[i];
            best = i;
          }
        }
        return (index: best, label: _labels[best], probs: v);
      }
      debugPrint('CropOnnxLocal: tipo de salida no manejado: ${v.runtimeType}');
      return null;
    } catch (e, st) {
      debugPrint('CropOnnxLocal inferencia: $e\n$st');
      return null;
    } finally {
      inputTensor?.release();
    }
  }

  void dispose() {
    _session?.release();
    _session = null;
  }
}
