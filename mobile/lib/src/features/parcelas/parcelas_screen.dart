import 'package:flutter/material.dart';
import 'package:flutter_map/flutter_map.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import 'package:latlong2/latlong.dart';

import 'parcelas_list_provider.dart';

/// Mapa + listado local; sincronización con backend vía outbox.
class ParcelasScreen extends ConsumerStatefulWidget {
  const ParcelasScreen({super.key});

  @override
  ConsumerState<ParcelasScreen> createState() => _ParcelasScreenState();
}

class _ParcelasScreenState extends ConsumerState<ParcelasScreen> {
  static final _centroPachamarca = LatLng(-12.35, -75.18);
  final MapController _mapController = MapController();

  @override
  Widget build(BuildContext context) {
    final parcelas = ref.watch(parcelasListProvider);

    return Scaffold(
      appBar: AppBar(
        title: const Text('Parcelas'),
        actions: [
          IconButton(
            tooltip: 'Sincronizar con servidor',
            onPressed: () async {
              try {
                final n = await ref.read(parcelasListProvider.notifier).sincronizar();
                if (!context.mounted) return;
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(content: Text('Sincronizados: $n registro(s) del outbox')),
                );
              } on Exception catch (e) {
                if (!context.mounted) return;
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(content: Text('Error de sincronización: $e')),
                );
              }
            },
            icon: const Icon(Icons.cloud_upload_outlined),
          ),
        ],
      ),
      body: parcelas.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (e, _) => Center(child: Text('Error: $e')),
        data: (list) {
          final markers = <Marker>[
            for (final p in list)
              Marker(
                point: LatLng(p.lat, p.lng),
                width: 40,
                height: 40,
                child: Icon(
                  Icons.place,
                  color: p.pendienteSincronizar ? Colors.orange : Colors.green,
                  size: 36,
                ),
              ),
          ];
          return Column(
            children: [
              Padding(
                padding: const EdgeInsets.fromLTRB(16, 8, 16, 4),
                child: Row(
                  children: [
                    Expanded(
                      child: Text(
                        '${list.length} parcela(s) local · naranja = pendiente de subir',
                        style: Theme.of(context).textTheme.bodySmall,
                      ),
                    ),
                  ],
                ),
              ),
              SizedBox(
                height: 220,
                child: FlutterMap(
                  mapController: _mapController,
                  options: MapOptions(
                    initialCenter: list.isNotEmpty ? LatLng(list.first.lat, list.first.lng) : _centroPachamarca,
                    initialZoom: list.isNotEmpty ? 13 : 12,
                  ),
                  children: [
                    TileLayer(
                      urlTemplate: 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',
                      userAgentPackageName: 'pe.edu.continental.agro_pachamarca',
                    ),
                    MarkerLayer(markers: markers),
                  ],
                ),
              ),
              const Divider(height: 1),
              Expanded(
                child: ListView.separated(
                  itemCount: list.length,
                  separatorBuilder: (_, __) => const Divider(height: 1),
                  itemBuilder: (context, i) {
                    final p = list[i];
                    return ListTile(
                      title: Text(p.nombre),
                      subtitle: Text(
                        '${p.lat.toStringAsFixed(5)}, ${p.lng.toStringAsFixed(5)}'
                        '${p.pendienteSincronizar ? ' · pendiente' : ' · sincronizado'}',
                      ),
                      trailing: p.cultivoActual != null ? Text(p.cultivoActual!) : null,
                    );
                  },
                ),
              ),
            ],
          );
        },
      ),
      floatingActionButton: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.end,
        children: [
          FloatingActionButton.small(
            heroTag: 'center',
            onPressed: () => _mapController.move(_centroPachamarca, 13),
            child: const Icon(Icons.my_location),
          ),
          const SizedBox(height: 8),
          FloatingActionButton.extended(
            heroTag: 'add',
            onPressed: () {
              final c = _mapController.camera.center;
              context.push('/parcelas/nueva', extra: c);
            },
            icon: const Icon(Icons.add_location_alt_outlined),
            label: const Text('Nueva parcela'),
          ),
        ],
      ),
    );
  }
}
