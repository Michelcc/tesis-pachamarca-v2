import 'dart:convert';

import 'package:dio/dio.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:sqflite/sqflite.dart';

import 'local_database.dart';
import 'models/parcela_model.dart';
import '../core/api/dio_client.dart';

final parcelasRepositoryProvider = Provider<ParcelasRepository>((ref) {
  return ParcelasRepository(ref);
});

class ParcelasRepository {
  ParcelasRepository(this._ref);

  final Ref _ref;

  Future<List<ParcelaModel>> listParcelas() async {
    final db = await _ref.read(localDatabaseProvider.future);
    final rows = await db.query('parcelas', orderBy: 'created_at DESC');
    return rows.map(ParcelaModel.fromMap).toList();
  }

  /// Inserta parcela local y encola POST /parcelas.
  Future<int> insertLocalAndEnqueue({
    required String nombre,
    required double lat,
    required double lng,
    double? altitudMsnm,
    String? cultivoActual,
  }) async {
    final db = await _ref.read(localDatabaseProvider.future);
    final id = await db.insert(
      'parcelas',
      {
        'nombre': nombre,
        'lat': lat,
        'lng': lng,
        'altitud_msnm': altitudMsnm,
        'cultivo_actual': cultivoActual,
        'pendiente_sincronizar': 1,
        'created_at': DateTime.now().millisecondsSinceEpoch,
      },
    );
    final body = <String, dynamic>{
      'local_id': id,
      'nombre': nombre,
      'lat': lat,
      'lng': lng,
      if (altitudMsnm != null) 'altitud_msnm': altitudMsnm,
      if (cultivoActual != null && cultivoActual.isNotEmpty) 'cultivo_actual': cultivoActual,
    };
    await db.insert('outbox', {
      'method': 'POST',
      'path': '/parcelas',
      'body_json': jsonEncode(body),
      'enviado': 0,
      'created_at': DateTime.now().millisecondsSinceEpoch,
    });
    return id;
  }

  /// Envía filas pendientes del outbox (orden FIFO). Se detiene ante error de red o 401.
  Future<int> sincronizarOutbox() async {
    final db = await _ref.read(localDatabaseProvider.future);
    final dio = _ref.read(dioProvider);
    final rows = await db.query(
      'outbox',
      where: 'enviado = ?',
      whereArgs: [0],
      orderBy: 'created_at ASC',
    );
    var ok = 0;
    for (final row in rows) {
      final id = row['id']! as int;
      final method = row['method']! as String;
      final path = row['path']! as String;
      final body = jsonDecode(row['body_json']! as String) as Map<String, dynamic>;
      try {
        await dio.request<dynamic>(
          path,
          data: body,
          options: Options(method: method, contentType: Headers.jsonContentType),
        );
        await db.update('outbox', {'enviado': 1}, where: 'id = ?', whereArgs: [id]);
        final localId = body['local_id'];
        if (localId is int) {
          await db.update(
            'parcelas',
            {'pendiente_sincronizar': 0},
            where: 'id = ?',
            whereArgs: [localId],
          );
        }
        ok++;
      } on DioException {
        break;
      }
    }
    return ok;
  }
}
