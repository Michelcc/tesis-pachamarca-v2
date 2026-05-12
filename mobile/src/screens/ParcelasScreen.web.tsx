import { useCallback, useEffect, useState } from "react";
import { Alert, FlatList, Pressable, StyleSheet, Text, View } from "react-native";
import { useNavigation } from "@react-navigation/native";
import { listParcelas, sincronizarOutbox } from "../features/parcelas/parcelasRepository";
import { Parcela } from "../types/models";

export function ParcelasScreen() {
  const navigation = useNavigation<any>();
  const [items, setItems] = useState<Parcela[]>([]);

  const reload = useCallback(async () => {
    const list = await listParcelas();
    setItems(list);
  }, []);

  useEffect(() => {
    const unsub = navigation.addListener("focus", () => void reload());
    void reload();
    return unsub;
  }, [navigation, reload]);

  return (
    <View style={styles.container}>
      <View style={styles.row}>
        <Text style={styles.title}>{items.length} parcela(s) local</Text>
        <Pressable
          style={styles.syncBtn}
          onPress={async () => {
            const n = await sincronizarOutbox();
            Alert.alert("Sincronizacion", `Sincronizados: ${n} registro(s).`);
            await reload();
          }}
        >
          <Text style={styles.syncText}>Sincronizar</Text>
        </Pressable>
      </View>
      <View style={styles.banner}>
        <Text style={styles.bannerText}>
          Vista web: mapa nativo deshabilitado. En Android/iOS se muestra mapa interactivo.
        </Text>
      </View>
      <FlatList
        data={items}
        keyExtractor={(item) => String(item.id)}
        renderItem={({ item }) => (
          <View style={styles.card}>
            <Text style={styles.name}>{item.nombre}</Text>
            <Text>
              {item.lat.toFixed(5)}, {item.lng.toFixed(5)}
            </Text>
            <Text>{item.pendiente_sincronizar ? "Pendiente" : "Sincronizado"}</Text>
          </View>
        )}
      />
      <Pressable
        style={styles.add}
        onPress={() => navigation.getParent()?.navigate("NuevaParcela", { lat: -12.35, lng: -75.18 })}
      >
        <Text style={styles.addText}>Nueva parcela</Text>
      </Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, padding: 12, gap: 8 },
  row: { flexDirection: "row", justifyContent: "space-between", alignItems: "center" },
  title: { fontSize: 18, fontWeight: "700" },
  syncBtn: { backgroundColor: "#0ea5e9", paddingHorizontal: 10, paddingVertical: 8, borderRadius: 8 },
  syncText: { color: "white", fontWeight: "600" },
  banner: { backgroundColor: "#eff6ff", borderWidth: 1, borderColor: "#bfdbfe", borderRadius: 8, padding: 10 },
  bannerText: { color: "#1e3a8a", fontSize: 12 },
  card: { padding: 10, borderWidth: 1, borderColor: "#e5e7eb", borderRadius: 8, marginBottom: 8, backgroundColor: "white" },
  name: { fontWeight: "700" },
  add: { backgroundColor: "#2563eb", padding: 12, borderRadius: 8, alignItems: "center" },
  addText: { color: "white", fontWeight: "700" }
});
