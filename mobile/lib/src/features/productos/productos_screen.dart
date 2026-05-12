import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:intl/intl.dart';

import 'productos_provider.dart';

class ProductosScreen extends ConsumerWidget {
  const ProductosScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final productos = ref.watch(productosProvider);
    final money = NumberFormat.currency(locale: 'es_PE', symbol: 'S/ ');

    return Scaffold(
      appBar: AppBar(title: const Text('Productos')),
      body: productos.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (e, _) => Center(child: Text('Error: $e')),
        data: (list) {
          if (list.isEmpty) {
            return const Center(
              child: Padding(
                padding: EdgeInsets.all(24),
                child: Text('Aún no tienes productos. Agrega fertilizantes, semillas o insumos.'),
              ),
            );
          }
          return ListView.separated(
            itemCount: list.length,
            separatorBuilder: (_, __) => const Divider(height: 1),
            itemBuilder: (context, i) {
              final p = list[i];
              return SwitchListTile(
                value: p.disponible,
                onChanged: (v) => ref.read(productosProvider.notifier).cambiarDisponibilidad(
                      id: p.id,
                      disponible: v,
                    ),
                title: Text(p.nombre),
                subtitle: Text(
                  '${p.categoria} · Stock: ${p.stock.toStringAsFixed(1)} ${p.unidad} · ${money.format(p.precio)}',
                ),
                secondary: Icon(
                  p.disponible ? Icons.inventory_2_outlined : Icons.inventory_2,
                  color: p.disponible ? Colors.green : Colors.grey,
                ),
              );
            },
          );
        },
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => _openNuevoProducto(context, ref),
        icon: const Icon(Icons.add),
        label: const Text('Nuevo producto'),
      ),
    );
  }

  Future<void> _openNuevoProducto(BuildContext context, WidgetRef ref) async {
    final formKey = GlobalKey<FormState>();
    final nombre = TextEditingController();
    final categoria = TextEditingController(text: 'Insumo');
    final precio = TextEditingController();
    final unidad = TextEditingController(text: 'kg');
    final stock = TextEditingController(text: '0');

    final ok = await showModalBottomSheet<bool>(
      context: context,
      isScrollControlled: true,
      showDragHandle: true,
      builder: (context) {
        return Padding(
          padding: EdgeInsets.fromLTRB(
            16,
            12,
            16,
            16 + MediaQuery.of(context).viewInsets.bottom,
          ),
          child: Form(
            key: formKey,
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                TextFormField(
                  controller: nombre,
                  decoration: const InputDecoration(labelText: 'Nombre'),
                  validator: (v) => v == null || v.trim().isEmpty ? 'Ingresa nombre' : null,
                ),
                TextFormField(
                  controller: categoria,
                  decoration: const InputDecoration(labelText: 'Categoría'),
                  validator: (v) => v == null || v.trim().isEmpty ? 'Ingresa categoría' : null,
                ),
                Row(
                  children: [
                    Expanded(
                      child: TextFormField(
                        controller: precio,
                        keyboardType: const TextInputType.numberWithOptions(decimal: true),
                        decoration: const InputDecoration(labelText: 'Precio'),
                        validator: (v) {
                          final n = double.tryParse((v ?? '').replaceAll(',', '.'));
                          if (n == null || n < 0) return 'Precio inválido';
                          return null;
                        },
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: TextFormField(
                        controller: unidad,
                        decoration: const InputDecoration(labelText: 'Unidad'),
                        validator: (v) => v == null || v.trim().isEmpty ? 'Ingresa unidad' : null,
                      ),
                    ),
                  ],
                ),
                TextFormField(
                  controller: stock,
                  keyboardType: const TextInputType.numberWithOptions(decimal: true),
                  decoration: const InputDecoration(labelText: 'Stock'),
                  validator: (v) {
                    final n = double.tryParse((v ?? '').replaceAll(',', '.'));
                    if (n == null || n < 0) return 'Stock inválido';
                    return null;
                  },
                ),
                const SizedBox(height: 12),
                SizedBox(
                  width: double.infinity,
                  child: FilledButton(
                    onPressed: () {
                      if (!formKey.currentState!.validate()) return;
                      Navigator.of(context).pop(true);
                    },
                    child: const Text('Guardar'),
                  ),
                ),
              ],
            ),
          ),
        );
      },
    );

    if (ok != true) return;
    await ref.read(productosProvider.notifier).agregar(
          nombre: nombre.text.trim(),
          categoria: categoria.text.trim(),
          precio: double.parse(precio.text.replaceAll(',', '.')),
          unidad: unidad.text.trim(),
          stock: double.parse(stock.text.replaceAll(',', '.')),
        );
  }
}
