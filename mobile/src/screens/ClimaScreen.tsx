import { useCallback, useState } from "react";
import {
  ActivityIndicator,
  Alert,
  Pressable,
  ScrollView,
  StyleSheet,
  Text,
  TextInput,
  View
} from "react-native";
import { apiClient } from "../api/client";
import { insertProducto } from "../features/productos/productosRepository";
import { sugeridosPorAlertas } from "../features/productos/productosCatalogo";
import { PronosticoResponse } from "../types/models";

export function ClimaScreen() {
  const [lat, setLat] = useState("-12.3500");
  const [lng, setLng] = useState("-75.1800");
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState<PronosticoResponse | null>(null);
  const [alertas, setAlertas] = useState<Array<Record<string, unknown>>>([]);

  const fetchAlertas = useCallback(async () => {
    const rec = await apiClient.get<{ items?: Array<Record<string, unknown>> }>("/alertas/recientes");
    setAlertas(rec.data.items ?? []);
  }, []);

  const aplicarCoordenadas = async () => {
    const la = parseFloat(lat.replace(",", "."));
    const ln = parseFloat(lng.replace(",", "."));
    if (Number.isNaN(la) || Number.isNaN(ln)) {
      Alert.alert("Validacion", "Latitud o longitud invalidas");
      return;
    }
    try {
      setLoading(true);
      const res = await apiClient.get<PronosticoResponse>("/clima/pronostico", {
        params: { lat: la, lng: ln }
      });
      setData(res.data);
      await fetchAlertas();
    } finally {
      setLoading(false);
    }
  };

  const evaluarConPrimerDia = async () => {
    if (!data?.dias?.length) return;
    const hoy = data.dias[0];
    await apiClient.post("/alertas/evaluar", {
      lat: data.lat,
      lng: data.lng,
      temp_min_proximas_24h: hoy.temp_min_c,
      prob_precipitacion: hoy.prob_precipitacion
    });
    await fetchAlertas();
    Alert.alert("Listo", "Evaluacion registrada. Revisa el historial abajo.");
  };

  const agregarSugeridosDesdeAlerta = async (mensajes: string[]) => {
    const sugeridos = sugeridosPorAlertas(mensajes);
    for (const p of sugeridos) {
      await insertProducto({
        nombre: p.nombre,
        categoria: p.categoria,
        precio: p.precioReferencial,
        unidad: p.unidad,
        stock: p.stockSugerido
      });
    }
    Alert.alert("Productos", `Se agregaron ${sugeridos.length} sugeridos.`);
  };

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <Text style={styles.title}>Clima y alertas</Text>
      <Text style={styles.hint}>Consulta pronostico (mock 7 dias)</Text>
      <View style={styles.row}>
        <TextInput style={[styles.input, styles.flex]} value={lat} onChangeText={setLat} placeholder="Latitud" />
        <TextInput style={[styles.input, styles.flex]} value={lng} onChangeText={setLng} placeholder="Longitud" />
      </View>
      <Pressable style={styles.button} onPress={() => void aplicarCoordenadas()}>
        <Text style={styles.buttonText}>Actualizar pronostico</Text>
      </Pressable>
      {loading ? <ActivityIndicator /> : null}
      {data ? (
        <>
          <Text style={styles.small}>Fuente: {data.fuente}</Text>
          {data.dias.map((d) => (
            <View key={d.fecha} style={styles.card}>
              <Text style={styles.bold}>{d.fecha}</Text>
              <Text>
                Min {d.temp_min_c} C | Max {d.temp_max_c} C | Lluvia{" "}
                {(d.prob_precipitacion <= 1 ? d.prob_precipitacion * 100 : d.prob_precipitacion).toFixed(0)} %
              </Text>
              <Text>{d.descripcion}</Text>
            </View>
          ))}
          <Pressable style={styles.warnBtn} onPress={() => void evaluarConPrimerDia()}>
            <Text style={styles.buttonText}>Evaluar alertas (primer dia del pronostico)</Text>
          </Pressable>
        </>
      ) : null}
      <Text style={styles.subtitle}>Historial de evaluaciones</Text>
      {alertas.length === 0 ? (
        <Text>Aun no hay evaluaciones. Pulsa el boton de arriba.</Text>
      ) : (
        alertas.map((m, idx) => {
          const raw = (m.alertas as Array<Record<string, unknown>> | undefined) ?? [];
          const mensajes = raw.map((a) => a.mensaje).filter((x): x is string => typeof x === "string");
          const sugeridos = sugeridosPorAlertas(mensajes);
          return (
            <View key={`${String(m.ts)}-${idx}`} style={styles.card}>
              <Text style={styles.bold}>
                Nivel: {String(m.nivel ?? "-")} | {String(m.ts ?? "")}
              </Text>
              <Text>{mensajes.join(" | ")}</Text>
              {sugeridos.length > 0 ? (
                <Pressable
                  style={styles.secondary}
                  onPress={() => void agregarSugeridosDesdeAlerta(mensajes)}
                >
                  <Text style={styles.buttonText}>Agregar sugeridos</Text>
                </Pressable>
              ) : null}
            </View>
          );
        })
      )}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { padding: 16, gap: 10, paddingBottom: 32 },
  title: { fontSize: 22, fontWeight: "700" },
  hint: { color: "#6b7280" },
  row: { flexDirection: "row", gap: 8 },
  flex: { flex: 1 },
  subtitle: { marginTop: 8, fontWeight: "700" },
  small: { fontSize: 12, color: "#6b7280" },
  input: { borderWidth: 1, borderColor: "#d1d5db", borderRadius: 8, paddingHorizontal: 12, paddingVertical: 10, backgroundColor: "white" },
  button: { backgroundColor: "#0284c7", padding: 12, borderRadius: 8, alignItems: "center" },
  warnBtn: { backgroundColor: "#d97706", padding: 12, borderRadius: 8, alignItems: "center" },
  secondary: { marginTop: 8, backgroundColor: "#7c3aed", padding: 10, borderRadius: 8, alignItems: "center" },
  buttonText: { color: "white", fontWeight: "700" },
  card: { borderWidth: 1, borderColor: "#e5e7eb", borderRadius: 8, padding: 10, backgroundColor: "white", gap: 6 },
  bold: { fontWeight: "700" }
});
