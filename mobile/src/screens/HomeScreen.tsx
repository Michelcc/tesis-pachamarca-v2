import { useEffect, useState } from "react";
import { Pressable, ScrollView, StyleSheet, Text, View } from "react-native";
import { apiClient } from "../api/client";
import { useAuth } from "../auth/AuthContext";

export function HomeScreen() {
  const { signOut } = useAuth();
  const [health, setHealth] = useState("Cargando...");

  useEffect(() => {
    void (async () => {
      try {
        const res = await apiClient.get<{ status?: string }>("/health");
        setHealth(res.data?.status ? `API: ${res.data.status}` : `API: OK (${res.status})`);
      } catch (error) {
        const message = error instanceof Error ? error.message : "Sin conexion";
        setHealth(`Sin conexion al backend (${message})\nURL: ${String(apiClient.defaults.baseURL)}`);
      }
    })();
  }, []);

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <Text style={styles.title}>Agro Pachamarca</Text>
      <Text style={styles.body}>Soporte a decisiones agricolas para Pachamarca.</Text>
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Estado del servidor</Text>
        <Text>{health}</Text>
      </View>
      <Pressable style={styles.button} onPress={() => void signOut()}>
        <Text style={styles.buttonText}>Cerrar sesion</Text>
      </Pressable>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { padding: 16, gap: 12 },
  title: { fontSize: 26, fontWeight: "700" },
  body: { color: "#4b5563" },
  card: { backgroundColor: "#fff", borderRadius: 10, padding: 12, borderWidth: 1, borderColor: "#e5e7eb", gap: 8 },
  cardTitle: { fontWeight: "700" },
  button: { marginTop: 8, backgroundColor: "#111827", borderRadius: 8, padding: 12, alignItems: "center" },
  buttonText: { color: "white", fontWeight: "600" }
});
