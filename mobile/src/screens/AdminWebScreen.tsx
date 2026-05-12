import { useEffect, useMemo, useState } from "react";
import { Pressable, ScrollView, StyleSheet, Text, TextInput, View } from "react-native";
import { apiClient } from "../api/client";
import { useAuth } from "../auth/AuthContext";

type Stats = {
  usuarios_registrados: number;
  activos_estimados: number;
  ventana_activos_min: number;
  usuarios_recientes: string[];
};

type CatalogItem = {
  id: number;
  nombre: string;
  categoria: string;
  unidad: string;
  precio: number;
};

type ClimaConfig = {
  temp_min_critica: number;
  prob_lluvia_critica: number;
};

export function AdminWebScreen() {
  const { signOut } = useAuth();
  const [stats, setStats] = useState<Stats | null>(null);
  const [users, setUsers] = useState<string[]>([]);
  const [catalog, setCatalog] = useState<CatalogItem[]>([]);
  const [clima, setClima] = useState<ClimaConfig | null>(null);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [prodNombre, setProdNombre] = useState("");
  const [prodCat, setProdCat] = useState("Insumo");
  const [prodUnidad, setProdUnidad] = useState("kg");
  const [prodPrecio, setProdPrecio] = useState("0");
  const [msg, setMsg] = useState("");

  const refresh = async () => {
    const [s, u, c, cfg] = await Promise.all([
      apiClient.get<Stats>("/admin/api/stats"),
      apiClient.get<{ items: string[] }>("/admin/api/users"),
      apiClient.get<{ items: CatalogItem[] }>("/admin/api/catalogo-productos"),
      apiClient.get<ClimaConfig>("/admin/api/config-clima")
    ]);
    setStats(s.data);
    setUsers(u.data.items);
    setCatalog(c.data.items);
    setClima(cfg.data);
  };

  useEffect(() => {
    void refresh();
  }, []);

  const kpis = useMemo(
    () => [
      { label: "Usuarios", value: String(stats?.usuarios_registrados ?? "-") },
      { label: "Activos", value: String(stats?.activos_estimados ?? "-") },
      { label: "Catalogo", value: String(catalog.length) }
    ],
    [catalog.length, stats?.activos_estimados, stats?.usuarios_registrados]
  );

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Panel Administrador</Text>
        <Pressable style={styles.logout} onPress={() => void signOut()}>
          <Text style={styles.logoutText}>Salir</Text>
        </Pressable>
      </View>
      <View style={styles.kpiRow}>
        {kpis.map((k) => (
          <View key={k.label} style={styles.kpiCard}>
            <Text style={styles.kpiLabel}>{k.label}</Text>
            <Text style={styles.kpiValue}>{k.value}</Text>
          </View>
        ))}
      </View>

      <Text style={styles.sectionTitle}>Gestion de usuarios</Text>
      <View style={styles.row}>
        <TextInput style={styles.input} placeholder="Usuario" value={username} onChangeText={setUsername} />
        <TextInput style={styles.input} placeholder="Password" value={password} onChangeText={setPassword} />
      </View>
      <View style={styles.row}>
        <Pressable
          style={styles.btn}
          onPress={async () => {
            await apiClient.post("/admin/api/users", { username, password });
            setMsg(`Usuario ${username} creado`);
            await refresh();
          }}
        >
          <Text style={styles.btnText}>Crear</Text>
        </Pressable>
        <Pressable
          style={styles.btnDark}
          onPress={async () => {
            await apiClient.put(`/admin/api/users/${encodeURIComponent(username)}/password`, { password });
            setMsg(`Password actualizado: ${username}`);
            await refresh();
          }}
        >
          <Text style={styles.btnText}>Cambiar password</Text>
        </Pressable>
        <Pressable
          style={styles.btnDanger}
          onPress={async () => {
            await apiClient.delete(`/admin/api/users/${encodeURIComponent(username)}`);
            setMsg(`Usuario eliminado: ${username}`);
            await refresh();
          }}
        >
          <Text style={styles.btnText}>Eliminar</Text>
        </Pressable>
      </View>
      <Text style={styles.small}>Usuarios: {users.join(", ") || "(ninguno)"}</Text>

      <Text style={styles.sectionTitle}>Catalogo de productos de cultivo</Text>
      <View style={styles.row}>
        <TextInput style={styles.input} placeholder="Nombre" value={prodNombre} onChangeText={setProdNombre} />
        <TextInput style={styles.input} placeholder="Categoria" value={prodCat} onChangeText={setProdCat} />
        <TextInput style={styles.input} placeholder="Unidad" value={prodUnidad} onChangeText={setProdUnidad} />
        <TextInput style={styles.input} placeholder="Precio" value={prodPrecio} onChangeText={setProdPrecio} />
      </View>
      <Pressable
        style={styles.btn}
        onPress={async () => {
          await apiClient.post("/admin/api/catalogo-productos", {
            nombre: prodNombre,
            categoria: prodCat,
            unidad: prodUnidad,
            precio: Number(prodPrecio)
          });
          setMsg(`Producto agregado: ${prodNombre}`);
          setProdNombre("");
          await refresh();
        }}
      >
        <Text style={styles.btnText}>Agregar producto</Text>
      </Pressable>
      {catalog.map((p) => (
        <View key={p.id} style={styles.item}>
          <Text>{p.nombre} ({p.categoria}) - {p.precio} / {p.unidad}</Text>
        </View>
      ))}

      <Text style={styles.sectionTitle}>Config clima</Text>
      <Text style={styles.small}>
        Critico: Tmin {clima?.temp_min_critica ?? "-"} | Lluvia {clima?.prob_lluvia_critica ?? "-"}
      </Text>
      <Pressable
        style={styles.btnDark}
        onPress={async () => {
          await apiClient.put("/admin/api/config-clima", {
            temp_min_critica: -2,
            prob_lluvia_critica: 0.85
          });
          setMsg("Config clima actualizada");
          await refresh();
        }}
      >
        <Text style={styles.btnText}>Aplicar config recomendada</Text>
      </Pressable>

      <Pressable style={styles.btnDark} onPress={() => void refresh()}>
        <Text style={styles.btnText}>Refrescar</Text>
      </Pressable>
      <Text style={styles.msg}>{msg}</Text>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { padding: 20, gap: 10, backgroundColor: "#f1f5f9" },
  header: { flexDirection: "row", alignItems: "center", justifyContent: "space-between" },
  title: { fontSize: 28, fontWeight: "800", color: "#0f172a" },
  logout: { backgroundColor: "#0f172a", paddingVertical: 8, paddingHorizontal: 12, borderRadius: 8 },
  logoutText: { color: "white", fontWeight: "700" },
  kpiRow: { flexDirection: "row", gap: 10, flexWrap: "wrap" },
  kpiCard: { backgroundColor: "white", borderWidth: 1, borderColor: "#dbeafe", borderRadius: 10, padding: 12, minWidth: 140 },
  kpiLabel: { color: "#475569", fontSize: 12 },
  kpiValue: { fontSize: 24, fontWeight: "800", color: "#1e3a8a" },
  sectionTitle: { marginTop: 10, fontSize: 18, fontWeight: "700", color: "#0f172a" },
  row: { flexDirection: "row", gap: 8, flexWrap: "wrap" },
  input: { backgroundColor: "white", borderWidth: 1, borderColor: "#cbd5e1", borderRadius: 8, paddingHorizontal: 10, paddingVertical: 8, minWidth: 150 },
  btn: { alignSelf: "flex-start", backgroundColor: "#2563eb", paddingVertical: 10, paddingHorizontal: 14, borderRadius: 8 },
  btnDark: { alignSelf: "flex-start", backgroundColor: "#0f172a", paddingVertical: 10, paddingHorizontal: 14, borderRadius: 8 },
  btnDanger: { alignSelf: "flex-start", backgroundColor: "#b91c1c", paddingVertical: 10, paddingHorizontal: 14, borderRadius: 8 },
  btnText: { color: "white", fontWeight: "700" },
  item: { backgroundColor: "white", borderRadius: 8, borderWidth: 1, borderColor: "#e2e8f0", padding: 10 },
  small: { color: "#475569" },
  msg: { marginTop: 6, color: "#0f766e", fontWeight: "600" }
});
