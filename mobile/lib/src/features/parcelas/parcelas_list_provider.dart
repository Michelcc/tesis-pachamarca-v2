import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../data/local_database.dart';
import '../../data/models/parcela_model.dart';
import '../../data/parcelas_repository.dart';

final parcelasListProvider =
    AsyncNotifierProvider<ParcelasListNotifier, List<ParcelaModel>>(ParcelasListNotifier.new);

class ParcelasListNotifier extends AsyncNotifier<List<ParcelaModel>> {
  @override
  Future<List<ParcelaModel>> build() async {
    await ref.watch(localDatabaseProvider.future);
    return ref.read(parcelasRepositoryProvider).listParcelas();
  }

  Future<void> refresh() async {
    state = const AsyncLoading();
    state = await AsyncValue.guard(() async {
      await ref.read(localDatabaseProvider.future);
      return ref.read(parcelasRepositoryProvider).listParcelas();
    });
  }

  Future<void> addLocal({
    required String nombre,
    required double lat,
    required double lng,
    double? altitudMsnm,
    String? cultivoActual,
  }) async {
    await ref.read(parcelasRepositoryProvider).insertLocalAndEnqueue(
          nombre: nombre,
          lat: lat,
          lng: lng,
          altitudMsnm: altitudMsnm,
          cultivoActual: cultivoActual,
        );
    await refresh();
  }

  Future<int> sincronizar() async {
    final n = await ref.read(parcelasRepositoryProvider).sincronizarOutbox();
    await refresh();
    return n;
  }
}
