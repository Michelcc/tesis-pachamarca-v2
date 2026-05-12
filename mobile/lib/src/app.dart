import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'core/auth/auth_notifier.dart';
import 'core/push/push_service.dart';
import 'router/app_router.dart';
import 'theme/app_theme.dart';

class AgroPachamarcaApp extends ConsumerWidget {
  const AgroPachamarcaApp({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    ref.listen<AsyncValue<bool>>(authNotifierProvider, (prev, next) {
      next.when(
        data: (loggedIn) {
          if (!loggedIn) return;
          final prevOk = prev?.whenOrNull(data: (v) => v) ?? false;
          if (!prevOk) {
            Future<void>.microtask(() => PushService.syncTokenToBackend(ref));
          }
        },
        loading: () {},
        error: (_, __) {},
      );
    });

    final router = ref.watch(goRouterProvider);
    return MaterialApp.router(
      title: 'Agro Pachamarca',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.light,
      routerConfig: router,
    );
  }
}
