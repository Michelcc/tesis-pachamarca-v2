import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import 'package:latlong2/latlong.dart';

import 'parcelas_list_provider.dart';

class NuevaParcelaScreen extends ConsumerStatefulWidget {
  const NuevaParcelaScreen({super.key, this.extra});

  /// [LatLng] sugerido desde el mapa de parcelas, si existe.
  final Object? extra;

  @override
  ConsumerState<NuevaParcelaScreen> createState() => _NuevaParcelaScreenState();
}

class _NuevaParcelaScreenState extends ConsumerState<NuevaParcelaScreen> {
  final _formKey = GlobalKey<FormState>();
  late final TextEditingController _nombre;
  late final TextEditingController _lat;
  late final TextEditingController _lng;
  late final TextEditingController _altitud;
  late final TextEditingController _cultivo;

  @override
  void initState() {
    super.initState();
    final seed = widget.extra is LatLng ? widget.extra! as LatLng : LatLng(-12.35, -75.18);
    _nombre = TextEditingController();
    _lat = TextEditingController(text: seed.latitude.toStringAsFixed(5));
    _lng = TextEditingController(text: seed.longitude.toStringAsFixed(5));
    _altitud = TextEditingController();
    _cultivo = TextEditingController();
  }

  @override
  void dispose() {
    _nombre.dispose();
    _lat.dispose();
    _lng.dispose();
    _altitud.dispose();
    _cultivo.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Nueva parcela'),
        leading: IconButton(
          icon: const Icon(Icons.close),
          onPressed: () => context.pop(),
        ),
      ),
      body: SafeArea(
        child: Form(
          key: _formKey,
          child: ListView(
            padding: const EdgeInsets.all(16),
            children: [
              TextFormField(
                controller: _nombre,
                decoration: const InputDecoration(labelText: 'Nombre o código de parcela'),
                validator: (v) =>
                    v == null || v.trim().isEmpty ? 'Campo obligatorio' : null,
              ),
              const SizedBox(height: 12),
              TextFormField(
                controller: _lat,
                decoration: const InputDecoration(labelText: 'Latitud (WGS84)'),
                keyboardType: const TextInputType.numberWithOptions(decimal: true, signed: true),
                validator: _validateDouble,
              ),
              const SizedBox(height: 12),
              TextFormField(
                controller: _lng,
                decoration: const InputDecoration(labelText: 'Longitud (WGS84)'),
                keyboardType: const TextInputType.numberWithOptions(decimal: true, signed: true),
                validator: _validateDouble,
              ),
              const SizedBox(height: 12),
              TextFormField(
                controller: _altitud,
                decoration: const InputDecoration(labelText: 'Altitud m s.n.m. (opcional)'),
                keyboardType: const TextInputType.numberWithOptions(decimal: true),
              ),
              const SizedBox(height: 12),
              TextFormField(
                controller: _cultivo,
                decoration: const InputDecoration(labelText: 'Cultivo actual (opcional)'),
              ),
              const SizedBox(height: 24),
              FilledButton(
                onPressed: _guardar,
                child: const Text('Guardar local y encolar sincronización'),
              ),
            ],
          ),
        ),
      ),
    );
  }

  String? _validateDouble(String? v) {
    if (v == null || v.trim().isEmpty) return 'Campo obligatorio';
    if (double.tryParse(v.replaceAll(',', '.')) == null) return 'Número inválido';
    return null;
  }

  Future<void> _guardar() async {
    if (!_formKey.currentState!.validate()) return;
    final lat = double.parse(_lat.text.replaceAll(',', '.'));
    final lng = double.parse(_lng.text.replaceAll(',', '.'));
    final alt = _altitud.text.trim().isEmpty
        ? null
        : double.tryParse(_altitud.text.replaceAll(',', '.'));
    final cultivo = _cultivo.text.trim().isEmpty ? null : _cultivo.text.trim();

    await ref.read(parcelasListProvider.notifier).addLocal(
          nombre: _nombre.text.trim(),
          lat: lat,
          lng: lng,
          altitudMsnm: alt,
          cultivoActual: cultivo,
        );
    if (mounted) context.pop();
  }
}
