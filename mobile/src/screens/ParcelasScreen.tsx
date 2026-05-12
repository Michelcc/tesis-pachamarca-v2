import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Alert, FlatList, Platform, Pressable, StyleSheet, Text, View } from "react-native";
import MapView, { Marker, Region } from "react-native-maps";
import { useNavigation } from "@react-navigation/native";
import { listParcelas, sincronizarOutbox } from "../features/parcelas/parcelasRepository";
import { Parcela } from "../types/models";

const CENTRO: Region = {
  latitude: -12.35,
  longitude: -75.18,
  latitudeDelta: 0.08,
  longitudeDelta: 0.08
};

export function ParcelasScreen() {
  const navigation = useNavigation<any>();
  const mapRef = useRef<MapView>(null);
  const regionRef = useRef<Region>(CENTRO);
  const [items, setItems] = useState<Parcela[]>([]);

  const reload = useCallback(async () => {
    const list = await listParcelas();
    setItems(list);
    if (list.length > 0) {
      const r: Region = {
        latitude: list[0].lat,
        longitude: list[0].lng,
        latitudeDelta: 0.05,
        longitudeDelta: 0.05
      };
      regionRef.current = r;
      mapRef.current?.animateToRegion(r, 400);
    }
  }, []);

  useEffect(() => {
    const unsub = navigation.addListener("focus", () => void reload());
    void reload();
    return unsub;
  }, [navigation, reload]);

  const openNueva = () => {
    const r = regionRef.current;
    navigation.getParent()?.navigate("NuevaParcela", { lat: r.latitude, lng: r.longitude });
  };

  const mapSupported = Platform.OS !== "web";

  const markers = useMemo(
    () =>
      items.map((p) => (
        <Marker
          key={p.id}
          coordinate={{ latitude: p.lat, longitude: p.lng }}
          pinColor={p.pendiente_sincronizar ? "#f97316" : "#22c55e"}
        />
      )),
    [items]
  );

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
      <Text style={styles.hint}>Naranja = pendiente de subir</Text>
      {mapSupported ? (
        <MapView
          ref={mapRef}
          style={styles.map}
          initialRegion={CENTRO}
          onRegionChangeComplete={(r) => {
            regionRef.current = r;
          }}
        >
          {markers}
        </MapView>
      ) : (
        <View style={styles.mapFallback}>
          <Text>Mapa: usa Android/iOS para ver OpenStreetMap.</Text>
        </View>
      )}
      <Pressable
        style={styles.centerBtn}
        onPress={() => {
          regionRef.current = CENTRO;
          mapRef.current?.animateToRegion(CENTRO, 400);
        }}
      >
        <Text style={styles.centerText}>Centrar Pachamarca</Text>
      </Pressable>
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
      <Pressable style={styles.add} onPress={openNueva}>
        <Text style={styles.addText}>Nueva parcela (centro del mapa)</Text>
      </Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, padding: 12, gap: 8 },
  row: { flexDirection: "row", justifyContent: "space-between", alignItems: "center" },
  title: { fontSize: 18, fontWeight: "700" },
  hint: { fontSize: 12, color: "#6b7280" },
  map: { height: 220, borderRadius: 8 },
  mapFallback: {
    height: 80,
    borderRadius: 8,
    borderWidth: 1,
    borderColor: "#e5e7eb",
    justifyContent: "center",
    padding: 8
  },
  centerBtn: { alignSelf: "flex-end", padding: 8 },
  centerText: { color: "#2563eb", fontWeight: "600" },
  syncBtn: { backgroundColor: "#0ea5e9", paddingHorizontal: 10, paddingVertical: 8, borderRadius: 8 },
  syncText: { color: "white", fontWeight: "600" },
  card: { padding: 10, borderWidth: 1, borderColor: "#e5e7eb", borderRadius: 8, marginBottom: 8, backgroundColor: "white" },
  name: { fontWeight: "700" },
  add: { backgroundColor: "#2563eb", padding: 12, borderRadius: 8, alignItems: "center" },
  addText: { color: "white", fontWeight: "700" }
});
