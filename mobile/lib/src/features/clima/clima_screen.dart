import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/api/dio_client.dart';
import '../../core/models/api_models.dart';
import '../productos/productos_catalog.dart';
import '../productos/productos_provider.dart';
import 'clima_providers.dart';

class ClimaScreen extends ConsumerStatefulWidget {
  const ClimaScreen({super.key});

  @override
  ConsumerState<ClimaScreen> createState() => _ClimaScreenState();
}

class _ClimaScreenState extends ConsumerState<ClimaScreen> {
  late final TextEditingController _lat;
  late final TextEditingController _lng;

  @override
  void initState() {
    super.initState();
    _lat = TextEditingController(text: '-12.3500');
    _lng = TextEditingController(text: '-75.1800');
  }

  @override
  void dispose() {
    _lat.dispose();
    _lng.dispose();
    super.dispose();
  }

  Future<void> _aplicarCoordenadas() async {
    final la = double.tryParse(_lat.text.replaceAll(',', '.'));
    final ln = double.tryParse(_lng.text.replaceAll(',', '.'));
    if (la == null || ln == null) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Latitud o longitud inválidas')),
      );
      return;
    }
    ref.read(climaConsultaLatLngProvider.notifier).state = (la, ln);
    ref.invalidate(climaPronosticoProvider);
    ref.invalidate(alertasRecientesProvider);
  }

  Future<void> _evaluarConPrimerDia(PronosticoResponse p) async {
    if (p.dias.isEmpty) return;
    final hoy = p.dias.first;
    final dio = ref.read(dioProvider);
    try {
      await dio.post<Map<String, dynamic>>(
        '/alertas/evaluar',
        data: <String, dynamic>{
          'lat': p.lat,
          'lng': p.lng,
          'temp_min_proximas_24h': hoy.tempMinC,
          'prob_precipitacion': hoy.probPrecipitacion,
        },
      );
      ref.invalidate(alertasRecientesProvider);
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Evaluación registrada. Revisa el historial abajo.')),
      );
    } on Exception catch (e) {
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Error: $e')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final clima = ref.watch(climaPronosticoProvider);
    final historial = ref.watch(alertasRecientesProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Clima y alertas')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text('Consulta pronóstico (mock 7 días)', style: Theme.of(context).textTheme.titleMedium),
          const SizedBox(height: 8),
          Row(
            children: [
              Expanded(
                child: TextField(
                  controller: _lat,
                  decoration: const InputDecoration(labelText: 'Latitud'),
                  keyboardType: const TextInputType.numberWithOptions(decimal: true, signed: true),
                ),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: TextField(
                  controller: _lng,
                  decoration: const InputDecoration(labelText: 'Longitud'),
                  keyboardType: const TextInputType.numberWithOptions(decimal: true, signed: true),
                ),
              ),
            ],
          ),
          const SizedBox(height: 8),
          FilledButton.tonalIcon(
            onPressed: _aplicarCoordenadas,
            icon: const Icon(Icons.refresh),
            label: const Text('Actualizar pronóstico'),
          ),
          const SizedBox(height: 16),
          clima.when(
            loading: () => const LinearProgressIndicator(),
            error: (e, _) => Text('Error al cargar clima: $e'),
            data: (p) => Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text('Fuente: ${p.fuente}', style: Theme.of(context).textTheme.bodySmall),
                const SizedBox(height: 8),
                ...p.dias.map((d) => _DiaCard(d: d)),
                const SizedBox(height: 12),
                FilledButton.icon(
                  onPressed: () => _evaluarConPrimerDia(p),
                  icon: const Icon(Icons.warning_amber_outlined),
                  label: const Text('Evaluar alertas (usa el primer día del pronóstico)'),
                ),
              ],
            ),
          ),
          const SizedBox(height: 24),
          Text('Historial de evaluaciones', style: Theme.of(context).textTheme.titleMedium),
          const SizedBox(height: 8),
          historial.when(
            loading: () => const Padding(
              padding: EdgeInsets.all(8),
              child: CircularProgressIndicator(),
            ),
            error: (e, _) => Text('Historial: $e'),
            data: (items) {
              if (items.isEmpty) {
                return const Text('Aún no hay evaluaciones. Pulsa el botón de arriba.');
              }
              return Column(
                children: [
                  for (final m in items)
                    _AlertaCard(m: m),
                ],
              );
            },
          ),
        ],
      ),
    );
  }
}

class _DiaCard extends StatelessWidget {
  const _DiaCard({required this.d});

  final DiaPronostico d;

  @override
  Widget build(BuildContext context) {
    return Card(
      child: ListTile(
        title: Text(d.fecha),
        subtitle: Text(
          'Mín ${d.tempMinC} °C · Máx ${d.tempMaxC} °C · Lluvia ${(d.probPrecipitacion * 100).toStringAsFixed(0)} %\n${d.descripcion}',
        ),
      ),
    );
  }
}

class _AlertaCard extends ConsumerWidget {
  const _AlertaCard({required this.m});

  final Map<String, dynamic> m;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final mensajes = (m['alertas'] as List<dynamic>? ?? [])
        .map((a) => (a as Map)['mensaje'])
        .whereType<String>()
        .toList();
    final sugeridos = ProductosCatalogo.sugeridosPorAlertas(mensajes);
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Nivel: ${m['nivel'] ?? '-'} · ${m['ts'] ?? ''}'),
            const SizedBox(height: 6),
            Text(mensajes.join(' · ')),
            if (sugeridos.isNotEmpty) ...[
              const SizedBox(height: 10),
              Text('Productos sugeridos', style: Theme.of(context).textTheme.titleSmall),
              const SizedBox(height: 6),
              Wrap(
                spacing: 6,
                runSpacing: 6,
                children: [
                  for (final p in sugeridos)
                    Chip(
                      avatar: const Icon(Icons.local_offer_outlined, size: 16),
                      label: Text(p.nombre),
                    ),
                ],
              ),
              const SizedBox(height: 8),
              FilledButton.tonalIcon(
                onPressed: () async {
                  await ref.read(productosProvider.notifier).agregarSugeridos(sugeridos);
                  if (!context.mounted) return;
                  ScaffoldMessenger.of(context).showSnackBar(
                    const SnackBar(content: Text('Sugeridos de alerta agregados a Productos.')),
                  );
                },
                icon: const Icon(Icons.add_shopping_cart),
                label: const Text('Agregar sugeridos'),
              ),
            ],
          ],
        ),
      ),
    );
  }
}
