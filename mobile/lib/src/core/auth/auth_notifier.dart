import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'auth_repository.dart';
import 'token_storage.dart';

/// `true` si hay token guardado o sesión iniciada correctamente.
final authNotifierProvider = AsyncNotifierProvider<AuthNotifier, bool>(AuthNotifier.new);

class AuthNotifier extends AsyncNotifier<bool> {
  @override
  Future<bool> build() async {
    final token = await ref.read(tokenStorageProvider).readAccessToken();
    return token != null && token.isNotEmpty;
  }

  Future<void> login(String username, String password) async {
    state = const AsyncLoading();
    state = await AsyncValue.guard(() async {
      await ref.read(authRepositoryProvider).login(username: username, password: password);
      return true;
    });
  }

  Future<void> register(String username, String password) async {
    await ref.read(authRepositoryProvider).register(
          username: username,
          password: password,
        );
  }

  Future<void> logout() async {
    await ref.read(tokenStorageProvider).clear();
    state = const AsyncData(false);
  }
}
