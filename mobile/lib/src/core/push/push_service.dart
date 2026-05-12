import 'package:dio/dio.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:firebase_messaging/firebase_messaging.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../firebase_options.dart';
import '../api/dio_client.dart';

/// Handler en isolate separado (requerido por FCM en segundo plano).
@pragma('vm:entry-point')
Future<void> firebaseMessagingBackgroundHandler(RemoteMessage message) async {
  await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
  debugPrint('FCM background: ${message.messageId}');
}

class PushService {
  PushService._();
  static bool _ready = false;

  static bool get isReady => _ready;

  /// Inicializa Firebase y permisos (no bloquea la app si falla en entorno sin config).
  static Future<void> init() async {
    if (kIsWeb) {
      return;
    }
    try {
      await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
      FirebaseMessaging.onBackgroundMessage(firebaseMessagingBackgroundHandler);
      final messaging = FirebaseMessaging.instance;
      await messaging.setAutoInitEnabled(true);
      await messaging.requestPermission(
        alert: true,
        badge: true,
        sound: true,
      );
      FirebaseMessaging.onMessage.listen((RemoteMessage m) {
        debugPrint('FCM foreground: ${m.notification?.title}');
      });
      _ready = true;
    } catch (e, st) {
      debugPrint('PushService init omitido: $e\n$st');
      _ready = false;
    }
  }

  /// Envía el token FCM al backend (`POST /dispositivos/fcm-token`).
  static Future<void> syncTokenToBackend(WidgetRef ref) async {
    if (!_ready) return;
    try {
      final token = await FirebaseMessaging.instance.getToken();
      if (token == null || token.isEmpty) return;
      final dio = ref.read(dioProvider);
      await dio.post<void>(
        '/dispositivos/fcm-token',
        data: <String, dynamic>{
          'token': token,
          'plataforma': defaultTargetPlatform.name,
        },
      );
    } on DioException catch (e) {
      debugPrint('FCM sync backend: $e');
    } catch (e) {
      debugPrint('FCM sync: $e');
    }
  }
}
