import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/api/dio_client.dart';
import '../../core/auth/auth_notifier.dart';
import '../../core/config/api_config.dart';

final _healthCheckProvider = FutureProvider<String>((ref) async {
  final dio = ref.watch(dioProvider);
  try {
    final response = await dio.get<Map<String, dynamic>>('/health');
    final data = response.data;
    if (data != null && data.containsKey('status')) {
      return 'API: ${data['status']}';
    }
    return 'API: OK (${response.statusCode})';
  } on Exception catch (e) {
    return 'Sin conexión al backend ($e)\n'
        'URL: ${ref.read(apiBaseUrlProvider)}';
  }
});

class HomeScreen extends ConsumerWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final health = ref.watch(_healthCheckProvider);
    return Scaffold(
      appBar: AppBar(
        title: const Text('Agro Pachamarca'),
        actions: [
          IconButton(
            tooltip: 'Cerrar sesión',
            onPressed: () => ref.read(authNotifierProvider.notifier).logout(),
            icon: const Icon(Icons.logout),
          ),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(
            'Soporte a decisiones agrícolas',
            style: Theme.of(context).textTheme.headlineSmall,
          ),
          const SizedBox(height: 8),
          Text(
            'Distrito de Pachamarca, Huancavelica — recomendación de cultivos, '
            'clima y alertas (piloto 2026).',
            style: Theme.of(context).textTheme.bodyLarge,
          ),
          const SizedBox(height: 24),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text('Estado del servidor', style: Theme.of(context).textTheme.titleMedium),
                  const SizedBox(height: 8),
                  health.when(
                    data: (text) => SelectableText(text),
                    loading: () => const LinearProgressIndicator(),
                    error: (e, _) => SelectableText('Error: $e'),
                  ),
                  const SizedBox(height: 8),
                  Text(
                    'Define otra URL con:\n'
                    'flutter run --dart-define=API_BASE_URL=https://tu-api',
                    style: Theme.of(context).textTheme.bodySmall,
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}
