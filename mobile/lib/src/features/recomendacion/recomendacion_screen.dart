import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/ml/crop_onnx_local.dart';
import '../productos/productos_catalog.dart';
import '../productos/productos_provider.dart';
import 'recomendacion_providers.dart';

class RecomendacionScreen extends ConsumerStatefulWidget {
  const RecomendacionScreen({super.key});

  @override
  ConsumerState<RecomendacionScreen> createState() => _RecomendacionScreenState();
}

class _RecomendacionScreenState extends ConsumerState<RecomendacionScreen> {
  late final TextEditingController _lat;
  late final TextEditingController _lng;
  late final TextEditingController _alt;
  late final TextEditingController _precip;
  late final TextEditingController _tmin;
  late final TextEditingController _tmax;
  String? _mensajeOnnx;

  @override
  void initState() {
    super.initState();
    _lat = TextEditingController(text: '-12.35000');
    _lng = TextEditingController(text: '-75.18000');
    _alt = TextEditingController(text: '3200');
    _precip = TextEditingController(text: '18');
    _tmin = TextEditingController(text: '3');
    _tmax = TextEditingController(text: '16');
  }

  @override
  void dispose() {
    _lat.dispose();
    _lng.dispose();
    _alt.dispose();
    _precip.dispose();
    _tmin.dispose();
    _tmax.dispose();
    super.dispose();
  }

  double? _optDouble(String t) {
    final s = t.trim();
    if (s.isEmpty) return null;
    return double.tryParse(s.replaceAll(',', '.'));
  }

  Future<void> _inferenciaOnnxLocal(CropOnnxLocal onnx) async {
    final la = double.tryParse(_lat.text.replaceAll(',', '.'));
    final ln = double.tryParse(_lng.text.replaceAll(',', '.'));
    final alt = _optDouble(_alt.text) ?? 3200;
    if (la == null || ln == null) {
      setState(() => _mensajeOnnx = 'Latitud/longitud inválidas.');
      return;
    }
    final r = await onnx.predictCrop(
      lat: la,
      lng: ln,
      altitudMsnm: alt,
      mes: DateTime.now().month,
      precipMm: _optDouble(_precip.text) ?? 18,
      tmin: _optDouble(_tmin.text) ?? 3,
      tmax: _optDouble(_tmax.text) ?? 16,
    );
    setState(() {
      _mensajeOnnx = r == null
          ? 'Sin resultado (revisa salida del modelo o coloca crop_model.onnx).'
          : 'Clase ONNX: ${r.label} (índice ${r.index}).';
    });
  }

  Future<void> _consultar() async {
    final la = double.tryParse(_lat.text.replaceAll(',', '.'));
    final ln = double.tryParse(_lng.text.replaceAll(',', '.'));
    if (la == null || ln == null) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Latitud o longitud inválidas')),
      );
      return;
    }
    final mes = DateTime.now().month;
    await ref.read(prediccionNotifierProvider.notifier).consultar(
          lat: la,
          lng: ln,
          altitudMsnm: _optDouble(_alt.text),
          mes: mes,
          precipitacionMmSemana: _optDouble(_precip.text),
          tempMinC: _optDouble(_tmin.text),
          tempMaxC: _optDouble(_tmax.text),
        );
  }

  @override
  Widget build(BuildContext context) {
    final pred = ref.watch(prediccionNotifierProvider);
    final onnxSt = ref.watch(cropOnnxProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Recomendación de cultivo')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(
            'Parámetros (se envían al servidor; mes = mes actual automático)',
            style: Theme.of(context).textTheme.titleSmall,
          ),
          const SizedBox(height: 12),
          TextField(
            controller: _lat,
            decoration: const InputDecoration(labelText: 'Latitud'),
            keyboardType: const TextInputType.numberWithOptions(decimal: true, signed: true),
          ),
          const SizedBox(height: 8),
          TextField(
            controller: _lng,
            decoration: const InputDecoration(labelText: 'Longitud'),
            keyboardType: const TextInputType.numberWithOptions(decimal: true, signed: true),
          ),
          const SizedBox(height: 8),
          TextField(
            controller: _alt,
            decoration: const InputDecoration(labelText: 'Altitud m s.n.m. (opcional)'),
            keyboardType: const TextInputType.numberWithOptions(decimal: true),
          ),
          const SizedBox(height: 8),
          TextField(
            controller: _precip,
            decoration: const InputDecoration(labelText: 'Precipitación mm/semana (opcional)'),
            keyboardType: const TextInputType.numberWithOptions(decimal: true),
          ),
          const SizedBox(height: 8),
          TextField(
            controller: _tmin,
            decoration: const InputDecoration(labelText: 'Temp. mín. °C (opcional)'),
            keyboardType: const TextInputType.numberWithOptions(decimal: true, signed: true),
          ),
          const SizedBox(height: 8),
          TextField(
            controller: _tmax,
            decoration: const InputDecoration(labelText: 'Temp. máx. °C (opcional)'),
            keyboardType: const TextInputType.numberWithOptions(decimal: true, signed: true),
          ),
          const SizedBox(height: 16),
          FilledButton(
            onPressed: pred.isLoading ? null : _consultar,
            child: pred.isLoading
                ? const Row(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      SizedBox(
                        width: 20,
                        height: 20,
                        child: CircularProgressIndicator(strokeWidth: 2),
                      ),
                      SizedBox(width: 12),
                      Text('Consultando…'),
                    ],
                  )
                : const Row(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Icon(Icons.psychology_outlined),
                      SizedBox(width: 8),
                      Text('Consultar recomendación'),
                    ],
                  ),
          ),
          const SizedBox(height: 20),
          pred.when(
            loading: () => const SizedBox.shrink(),
            error: (e, _) => Text('Error: $e', style: TextStyle(color: Theme.of(context).colorScheme.error)),
            data: (r) {
              if (r == null) {
                return Text(
                  'Pulsa «Consultar recomendación». El servidor aplica reglas heurísticas; '
                  'sustituye por modelo ONNX cuando integres el artefacto en `ml/artifacts`.',
                  style: Theme.of(context).textTheme.bodyMedium,
                );
              }
              return Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text('Modelo: ${r.modelo}', style: Theme.of(context).textTheme.bodySmall),
                  const SizedBox(height: 8),
                  Text('Top cultivos', style: Theme.of(context).textTheme.titleMedium),
                  const SizedBox(height: 8),
                  ...r.top3.map(
                    (c) => Card(
                      child: ListTile(
                        leading: CircleAvatar(child: Text('${c.rank}')),
                        title: Text(c.cultivo),
                        subtitle: Text('Probabilidad: ${(c.probabilidad * 100).toStringAsFixed(1)} %'),
                      ),
                    ),
                  ),
                  if (r.top3.isNotEmpty) ...[
                    const SizedBox(height: 12),
                    Text('Productos sugeridos para ${r.top3.first.cultivo}', style: Theme.of(context).textTheme.titleMedium),
                    const SizedBox(height: 8),
                    ..._productosSugeridos(r.top3.first.cultivo).map(
                      (p) => ListTile(
                        dense: true,
                        contentPadding: EdgeInsets.zero,
                        leading: const Icon(Icons.shopping_bag_outlined),
                        title: Text(p.nombre),
                        subtitle: Text('${p.categoria} · ${p.stockSugerido} ${p.unidad} · S/ ${p.precioReferencial.toStringAsFixed(2)}'),
                      ),
                    ),
                    const SizedBox(height: 8),
                    FilledButton.tonalIcon(
                      onPressed: () async {
                        await ref.read(productosProvider.notifier).agregarSugeridos(
                              _productosSugeridos(r.top3.first.cultivo),
                            );
                        if (!mounted) return;
                        ScaffoldMessenger.of(context).showSnackBar(
                          const SnackBar(content: Text('Productos sugeridos agregados al inventario.')),
                        );
                      },
                      icon: const Icon(Icons.playlist_add_check),
                      label: const Text('Agregar sugeridos a Productos'),
                    ),
                  ],
                ],
              );
            },
          ),
          const Divider(height: 36),
          Text('Inferencia ONNX en el dispositivo', style: Theme.of(context).textTheme.titleMedium),
          const SizedBox(height: 8),
          Text(
            'Coloca `crop_model.onnx` en assets/models/ (export desde ml/scripts). '
            'minSdk 24+ recomendado para onnxruntime.',
            style: Theme.of(context).textTheme.bodySmall,
          ),
          const SizedBox(height: 12),
          onnxSt.when(
            loading: () => const LinearProgressIndicator(),
            error: (e, _) => Text('ONNX: $e'),
            data: (onnx) {
              if (!onnx.isLoaded) {
                return Text(
                  'Modelo no cargado (archivo ausente o error).',
                  style: Theme.of(context).textTheme.bodyMedium,
                );
              }
              return Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  FilledButton.tonalIcon(
                    onPressed: () => _inferenciaOnnxLocal(onnx),
                    icon: const Icon(Icons.memory_outlined),
                    label: const Text('Ejecutar ONNX local'),
                  ),
                  if (_mensajeOnnx != null) ...[
                    const SizedBox(height: 8),
                    Text(_mensajeOnnx!, style: Theme.of(context).textTheme.bodyLarge),
                  ],
                ],
              );
            },
          ),
        ],
      ),
    );
  }

  List<ProductoSugerido> _productosSugeridos(String cultivo) {
    return ProductosCatalogo.sugeridosPorCultivo(cultivo);
  }
}
