import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';

final tokenStorageProvider = Provider<TokenStorage>((ref) => TokenStorage());

class TokenStorage {
  static const _keyAccess = 'access_token';

  final FlutterSecureStorage _storage = const FlutterSecureStorage(
    aOptions: AndroidOptions(encryptedSharedPreferences: true),
  );

  Future<String?> readAccessToken() => _storage.read(key: _keyAccess);

  Future<void> writeAccessToken(String token) =>
      _storage.write(key: _keyAccess, value: token);

  Future<void> clear() async {
    await _storage.delete(key: _keyAccess);
  }
}
