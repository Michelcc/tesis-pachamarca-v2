import { useCallback, useEffect, useState } from "react";
import { useNavigation } from "@react-navigation/native";
import {
  FlatList,
  Modal,
  Pressable,
  StyleSheet,
  Switch,
  Text,
  TextInput,
  View
} from "react-native";
import { listProductos, insertProducto, toggleDisponible } from "../features/productos/productosRepository";
import { Producto } from "../types/models";

export function ProductosScreen() {
  const navigation = useNavigation();
  const [items, setItems] = useState<Producto[]>([]);
  const [modal, setModal] = useState(false);
  const [nombre, setNombre] = useState("");
  const [categoria, setCategoria] = useState("Insumo");
  const [precio, setPrecio] = useState("");
  const [unidad, setUnidad] = useState("kg");
  const [stock, setStock] = useState("0");

  const reload = useCallback(async () => {
    setItems(await listProductos());
  }, []);

  useEffect(() => {
    void reload();
  }, [reload]);

  useEffect(() => {
    const unsub = navigation.addListener("focus", () => void reload());
    return unsub;
  }, [navigation, reload]);

  const openModal = () => {
    setNombre("");
    setCategoria("Insumo");
    setPrecio("");
    setUnidad("kg");
    setStock("0");
    setModal(true);
  };

  const guardarNuevo = async () => {
    const p = parseFloat(precio.replace(",", "."));
    const s = parseFloat(stock.replace(",", "."));
    if (!nombre.trim()) return;
    if (Number.isNaN(p) || p < 0 || Number.isNaN(s) || s < 0) return;
    await insertProducto({
      nombre: nombre.trim(),
      categoria: categoria.trim(),
      precio: p,
      unidad: unidad.trim(),
      stock: s
    });
    setModal(false);
    await reload();
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Productos</Text>
      <FlatList
        data={items}
        ListEmptyComponent={<Text style={styles.empty}>Aun no tienes productos.</Text>}
        keyExtractor={(item) => String(item.id)}
        renderItem={({ item }) => (
          <View style={styles.row}>
            <Switch
              value={item.disponible === 1}
              onValueChange={async (v) => {
                await toggleDisponible(item.id, v);
                await reload();
              }}
            />
            <View style={styles.rowText}>
              <Text style={styles.bold}>{item.nombre}</Text>
              <Text style={styles.sub}>
                {item.categoria} | Stock: {item.stock} {item.unidad} | S/ {item.precio.toFixed(2)}
              </Text>
            </View>
          </View>
        )}
      />
      <Pressable style={styles.fab} onPress={openModal}>
        <Text style={styles.fabText}>Nuevo producto</Text>
      </Pressable>
      <Modal visible={modal} animationType="slide" transparent>
        <View style={styles.modalBackdrop}>
          <View style={styles.modalCard}>
            <Text style={styles.modalTitle}>Nuevo producto</Text>
            <TextInput style={styles.input} placeholder="Nombre" value={nombre} onChangeText={setNombre} />
            <TextInput style={styles.input} placeholder="Categoria" value={categoria} onChangeText={setCategoria} />
            <View style={styles.row2}>
              <TextInput style={[styles.input, styles.flex]} placeholder="Precio" value={precio} onChangeText={setPrecio} keyboardType="decimal-pad" />
              <TextInput style={[styles.input, styles.flex]} placeholder="Unidad" value={unidad} onChangeText={setUnidad} />
            </View>
            <TextInput style={styles.input} placeholder="Stock" value={stock} onChangeText={setStock} keyboardType="decimal-pad" />
            <Pressable style={styles.button} onPress={() => void guardarNuevo()}>
              <Text style={styles.buttonText}>Guardar</Text>
            </Pressable>
            <Pressable style={styles.cancel} onPress={() => setModal(false)}>
              <Text>Cancelar</Text>
            </Pressable>
          </View>
        </View>
      </Modal>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16 },
  title: { fontSize: 22, fontWeight: "700", marginBottom: 12 },
  empty: { textAlign: "center", marginTop: 24, color: "#6b7280" },
  row: { flexDirection: "row", alignItems: "center", gap: 12, paddingVertical: 10, borderBottomWidth: 1, borderBottomColor: "#e5e7eb" },
  rowText: { flex: 1 },
  bold: { fontWeight: "700" },
  sub: { color: "#6b7280", fontSize: 12 },
  fab: { backgroundColor: "#2563eb", padding: 14, borderRadius: 24, alignItems: "center", marginTop: 8 },
  fabText: { color: "white", fontWeight: "700" },
  modalBackdrop: { flex: 1, backgroundColor: "#0008", justifyContent: "flex-end" },
  modalCard: { backgroundColor: "white", padding: 16, borderTopLeftRadius: 16, borderTopRightRadius: 16, gap: 10 },
  modalTitle: { fontSize: 18, fontWeight: "700" },
  input: { borderWidth: 1, borderColor: "#d1d5db", borderRadius: 8, padding: 10 },
  row2: { flexDirection: "row", gap: 8 },
  flex: { flex: 1 },
  button: { backgroundColor: "#111827", padding: 12, borderRadius: 8, alignItems: "center" },
  buttonText: { color: "white", fontWeight: "700" },
  cancel: { alignItems: "center", padding: 8 }
});
