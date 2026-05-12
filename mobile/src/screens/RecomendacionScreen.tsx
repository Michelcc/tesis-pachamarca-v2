import { useState } from "react";
import { Alert, Pressable, ScrollView, StyleSheet, Text, TextInput, View } from "react-native";
import { apiClient } from "../api/client";
import { insertProducto } from "../features/productos/productosRepository";
import { sugeridosPorCultivo } from "../features/productos/productosCatalogo";
import { PrediccionCultivoResponse } from "../types/models";

export function RecomendacionScreen() {
  const [lat, setLat] = useState("-12.35");
  const [lng, setLng] = useState("-75.18");
  const [altitud, setAltitud] = useState("3200");
  const [mes, setMes] = useState("");
  const [precip, setPrecip] = useState("");
  const [tmin, setTmin] = useState("");
  const [tmax, setTmax] = useState("");
  const [resultado, setResultado] = useState<PrediccionCultivoResponse | null>(null);

  const consultar = async () => {
    const payload: Record<string, unknown> = {
      lat: Number(lat.replace(",", ".")),
      lng: Number(lng.replace(",", ".")),
      altitud_msnm: Number(altitud.replace(",", "."))
    };
    if (mes.trim()) payload.mes = Number(mes);
    if (precip.trim()) payload.precipitacion_mm_semana = Number(precip.replace(",", "."));
    if (tmin.trim()) payload.temp_min_c = Number(tmin.replace(",", "."));
    if (tmax.trim()) payload.temp_max_c = Number(tmax.replace(",", "."));
    const res = await apiClient.post<PrediccionCultivoResponse>("/predicciones/cultivo", payload);
    setResultado(res.data);
  };

  const cargarSugeridos = async () => {
    const cultivo = resultado?.top3?.[0]?.cultivo;
    if (!cultivo) return;
    const sugeridos = sugeridosPorCultivo(cultivo);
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
      <Text style={styles.title}>Recomendacion de cultivo</Text>
      <TextInput style={styles.input} value={lat} onChangeText={setLat} placeholder="Latitud" />
      <TextInput style={styles.input} value={lng} onChangeText={setLng} placeholder="Longitud" />
      <TextInput style={styles.input} value={altitud} onChangeText={setAltitud} placeholder="Altitud m s.n.m." />
      <TextInput style={styles.input} value={mes} onChangeText={setMes} placeholder="Mes 1-12 (opcional)" keyboardType="number-pad" />
      <TextInput style={styles.input} value={precip} onChangeText={setPrecip} placeholder="Precipitacion mm/semana (opcional)" keyboardType="decimal-pad" />
      <TextInput style={styles.input} value={tmin} onChangeText={setTmin} placeholder="Temp min C (opcional)" keyboardType="decimal-pad" />
      <TextInput style={styles.input} value={tmax} onChangeText={setTmax} placeholder="Temp max C (opcional)" keyboardType="decimal-pad" />
      <Pressable style={styles.button} onPress={() => void consultar()}>
        <Text style={styles.buttonText}>Consultar recomendacion</Text>
      </Pressable>
      {resultado ? <Text style={styles.small}>Modelo: {resultado.modelo}</Text> : null}
      {resultado?.top3?.map((t) => (
        <View key={`${t.rank}-${t.cultivo}`} style={styles.card}>
          <Text style={styles.bold}>#{t.rank} {t.cultivo}</Text>
          <Text>Probabilidad: {t.probabilidad}</Text>
        </View>
      ))}
      <Pressable style={styles.secondary} onPress={() => void cargarSugeridos()}>
        <Text style={styles.buttonText}>Agregar productos sugeridos</Text>
      </Pressable>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { padding: 16, gap: 10 },
  title: { fontSize: 22, fontWeight: "700" },
  input: { borderWidth: 1, borderColor: "#d1d5db", borderRadius: 8, paddingHorizontal: 12, paddingVertical: 10, backgroundColor: "white" },
  button: { backgroundColor: "#059669", padding: 12, borderRadius: 8, alignItems: "center" },
  secondary: { backgroundColor: "#7c3aed", padding: 12, borderRadius: 8, alignItems: "center" },
  buttonText: { color: "white", fontWeight: "700" },
  card: { borderWidth: 1, borderColor: "#e5e7eb", borderRadius: 8, padding: 10, backgroundColor: "white" },
  bold: { fontWeight: "700" },
  small: { fontSize: 12, color: "#6b7280" }
});
