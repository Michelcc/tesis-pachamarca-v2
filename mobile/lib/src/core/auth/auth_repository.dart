import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../api/dio_client.dart';
import 'token_storage.dart';

final authRepositoryProvider = Provider<AuthRepository>((ref) {
  return AuthRepository(ref);
});

class AuthRepository {
  AuthRepository(this._ref);

  final Ref _ref;

  Future<void> login({required String username, required String password}) async {
    final dio = _ref.read(dioProvider);
    final res = await dio.post<Map<String, dynamic>>(
      '/auth/login',
      data: <String, dynamic>{
        'username': username,
        'password': password,
      },
    );
    final token = res.data?['access_token'] as String?;
    if (token == null || token.isEmpty) {
      throw StateError('Respuesta sin access_token');
    }
    await _ref.read(tokenStorageProvider).writeAccessToken(token);
  }

  Future<void> register({required String username, required String password}) async {
    final dio = _ref.read(dioProvider);
    await dio.post<void>(
      '/auth/register',
      data: <String, dynamic>{
        'username': username,
        'password': password,
      },
    );
  }
}
