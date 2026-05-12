import 'dart:io' show Platform;

import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

/// URL base del backend FastAPI.
///
/// - Android (emulador/dispositivo) + USB con `adb reverse` → `127.0.0.1`.
/// - Si no usas USB reverse, define `API_BASE_URL` o cambia desde login.
const String kDefaultApiBaseUrl = String.fromEnvironment(
  'API_BASE_URL',
  defaultValue: 'http://10.0.2.2:8000',
);

String _runtimeDefaultApiBaseUrl() {
  if (!kIsWeb && Platform.isAndroid) {
    // Modo estable para celular físico: funciona aunque cambies de red
    // siempre que `adb reverse tcp:8000 tcp:8000` esté activo por USB.
    return 'http://127.0.0.1:8000';
  }
  return kDefaultApiBaseUrl;
}

final apiBaseUrlProvider = StateProvider<String>((_) => _runtimeDefaultApiBaseUrl());
