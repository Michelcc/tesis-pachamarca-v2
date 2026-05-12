// ignore_for_file: lines_longer_than_80_chars
//
// Valores DEMO para que compile el proyecto. Para producción ejecuta:
//   dart pub global activate flutterfire_cli
//   flutterfire configure
// y reemplaza este archivo por el generado.

import 'package:firebase_core/firebase_core.dart' show FirebaseOptions;
import 'package:flutter/foundation.dart'
    show defaultTargetPlatform, kIsWeb, TargetPlatform;

/// Opciones Firebase (demo). Sustituir tras `flutterfire configure`.
class DefaultFirebaseOptions {
  static FirebaseOptions get currentPlatform {
    if (kIsWeb) {
      return web;
    }
    switch (defaultTargetPlatform) {
      case TargetPlatform.android:
        return android;
      case TargetPlatform.iOS:
        return ios;
      default:
        return android;
    }
  }

  static const FirebaseOptions web = FirebaseOptions(
    apiKey: 'demo-web-key',
    appId: '1:000000000000:web:0000000000000000',
    messagingSenderId: '000000000000',
    projectId: 'demo-agro-pachamarca',
    authDomain: 'demo-agro-pachamarca.firebaseapp.com',
    storageBucket: 'demo-agro-pachamarca.appspot.com',
  );

  static const FirebaseOptions android = FirebaseOptions(
    apiKey: 'demo-android-key',
    appId: '1:000000000000:android:0000000000000000000000',
    messagingSenderId: '000000000000',
    projectId: 'demo-agro-pachamarca',
    storageBucket: 'demo-agro-pachamarca.appspot.com',
  );

  static const FirebaseOptions ios = FirebaseOptions(
    apiKey: 'demo-ios-key',
    appId: '1:000000000000:ios:0000000000000000000000',
    messagingSenderId: '000000000000',
    projectId: 'demo-agro-pachamarca',
    storageBucket: 'demo-agro-pachamarca.appspot.com',
    iosBundleId: 'pe.edu.continental.agroPachamarca',
  );
}
