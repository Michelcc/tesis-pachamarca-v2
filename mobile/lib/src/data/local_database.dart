import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:path/path.dart' as p;
import 'package:path_provider/path_provider.dart';
import 'package:sqflite/sqflite.dart';

/// Base SQLite local (parcelas + cola outbox).
///
/// Nota: la tesis menciona Drift; aquí se usa **sqflite** para no depender de
/// `build_runner` en el repo. Se puede migrar a Drift manteniendo el mismo contrato.
class LocalDatabase {
  LocalDatabase._();
  static final LocalDatabase instance = LocalDatabase._();

  Database? _db;

  Future<Database> get database async {
    if (_db != null) return _db!;
    final dir = await getApplicationDocumentsDirectory();
    final path = p.join(dir.path, 'agro_pachamarca.db');
    _db = await openDatabase(
      path,
      version: 2,
      onCreate: (db, version) async {
        await db.execute('''
          CREATE TABLE parcelas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            lat REAL NOT NULL,
            lng REAL NOT NULL,
            altitud_msnm REAL,
            cultivo_actual TEXT,
            pendiente_sincronizar INTEGER NOT NULL DEFAULT 1,
            created_at INTEGER NOT NULL
          )
        ''');
        await db.execute('''
          CREATE TABLE outbox (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            method TEXT NOT NULL,
            path TEXT NOT NULL,
            body_json TEXT NOT NULL,
            enviado INTEGER NOT NULL DEFAULT 0,
            created_at INTEGER NOT NULL
          )
        ''');
        await db.execute('''
          CREATE TABLE productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            precio REAL NOT NULL,
            unidad TEXT NOT NULL,
            stock REAL NOT NULL DEFAULT 0,
            disponible INTEGER NOT NULL DEFAULT 1,
            created_at INTEGER NOT NULL
          )
        ''');
      },
      onUpgrade: (db, oldVersion, newVersion) async {
        if (oldVersion < 2) {
          await db.execute('''
            CREATE TABLE productos (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              nombre TEXT NOT NULL,
              categoria TEXT NOT NULL,
              precio REAL NOT NULL,
              unidad TEXT NOT NULL,
              stock REAL NOT NULL DEFAULT 0,
              disponible INTEGER NOT NULL DEFAULT 1,
              created_at INTEGER NOT NULL
            )
          ''');
        }
      },
    );
    return _db!;
  }
}

final localDatabaseProvider = FutureProvider<Database>((ref) async {
  return LocalDatabase.instance.database;
});
