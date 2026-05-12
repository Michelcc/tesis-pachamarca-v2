import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../core/auth/auth_notifier.dart';
import '../features/auth/login_screen.dart';
import '../features/clima/clima_screen.dart';
import '../features/home/home_screen.dart';
import '../features/parcelas/nueva_parcela_screen.dart';
import '../features/parcelas/parcelas_screen.dart';
import '../features/productos/productos_screen.dart';
import '../features/recomendacion/recomendacion_screen.dart';

final _rootNavigatorKey = GlobalKey<NavigatorState>(debugLabel: 'root');

/// Notifica a [GoRouter] cuando cambia el estado de autenticación.
final goRouterRefresh = Provider<GoRouterRefresh>((ref) {
  final notifier = GoRouterRefresh();
  ref.listen<AsyncValue<bool>>(authNotifierProvider, (_, __) => notifier.notify());
  return notifier;
});

class GoRouterRefresh extends ChangeNotifier {
  void notify() => notifyListeners();
}

final goRouterProvider = Provider<GoRouter>((ref) {
  final refresh = ref.watch(goRouterRefresh);
  return GoRouter(
    navigatorKey: _rootNavigatorKey,
    initialLocation: '/splash',
    refreshListenable: refresh,
    redirect: (context, state) {
      final loc = state.matchedLocation;
      final auth = ref.read(authNotifierProvider);

      if (auth.isLoading || auth.isRefreshing) {
        return loc == '/splash' ? null : '/splash';
      }

      if (auth.hasError) {
        return loc == '/login' ? null : '/login';
      }

      final loggedIn = auth.requireValue;
      if (!loggedIn) {
        if (loc == '/login') return null;
        return '/login';
      }

      if (loggedIn && (loc == '/login' || loc == '/splash')) {
        return '/inicio';
      }
      return null;
    },
    routes: [
      GoRoute(
        path: '/splash',
        builder: (context, state) => const Scaffold(
          body: Center(child: CircularProgressIndicator()),
        ),
      ),
      GoRoute(
        path: '/login',
        builder: (context, state) => const LoginScreen(),
      ),
      GoRoute(
        path: '/parcelas/nueva',
        parentNavigatorKey: _rootNavigatorKey,
        builder: (context, state) => NuevaParcelaScreen(extra: state.extra),
      ),
      StatefulShellRoute.indexedStack(
        builder: (context, state, shell) => _AppShell(shell: shell),
        branches: [
          StatefulShellBranch(
            routes: [
              GoRoute(
                path: '/inicio',
                name: 'inicio',
                pageBuilder: (context, state) =>
                    const NoTransitionPage<void>(child: HomeScreen()),
              ),
            ],
          ),
          StatefulShellBranch(
            routes: [
              GoRoute(
                path: '/parcelas',
                name: 'parcelas',
                pageBuilder: (context, state) =>
                    const NoTransitionPage<void>(child: ParcelasScreen()),
              ),
            ],
          ),
          StatefulShellBranch(
            routes: [
              GoRoute(
                path: '/clima',
                name: 'clima',
                pageBuilder: (context, state) =>
                    const NoTransitionPage<void>(child: ClimaScreen()),
              ),
            ],
          ),
          StatefulShellBranch(
            routes: [
              GoRoute(
                path: '/recomendacion',
                name: 'recomendacion',
                pageBuilder: (context, state) =>
                    const NoTransitionPage<void>(child: RecomendacionScreen()),
              ),
            ],
          ),
          StatefulShellBranch(
            routes: [
              GoRoute(
                path: '/productos',
                name: 'productos',
                pageBuilder: (context, state) =>
                    const NoTransitionPage<void>(child: ProductosScreen()),
              ),
            ],
          ),
        ],
      ),
    ],
  );
});

class _AppShell extends StatelessWidget {
  const _AppShell({required this.shell});

  final StatefulNavigationShell shell;

  static const _destinations = [
    NavigationDestination(
      icon: Icon(Icons.home_outlined),
      selectedIcon: Icon(Icons.home),
      label: 'Inicio',
    ),
    NavigationDestination(
      icon: Icon(Icons.map_outlined),
      selectedIcon: Icon(Icons.map),
      label: 'Parcelas',
    ),
    NavigationDestination(
      icon: Icon(Icons.cloud_outlined),
      selectedIcon: Icon(Icons.cloud),
      label: 'Clima',
    ),
    NavigationDestination(
      icon: Icon(Icons.agriculture_outlined),
      selectedIcon: Icon(Icons.agriculture),
      label: 'Cultivo',
    ),
    NavigationDestination(
      icon: Icon(Icons.storefront_outlined),
      selectedIcon: Icon(Icons.storefront),
      label: 'Productos',
    ),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: shell,
      bottomNavigationBar: NavigationBar(
        selectedIndex: shell.currentIndex,
        destinations: _destinations,
        onDestinationSelected: (i) => shell.goBranch(i),
      ),
    );
  }
}
