import { useEffect, useState } from "react";
import { Alert, Pressable, StyleSheet, Text, TextInput, View } from "react-native";
import { useAuth } from "../auth/AuthContext";
import { register } from "../auth/authApi";
import { apiClient } from "../api/client";
import {
  clearStoredApiBaseUrl,
  defaultApiBaseUrl,
  loadApiBaseUrl,
  productionApiUrl,
  saveApiBaseUrl
} from "../api/config";

export function LoginScreen() {
  const { signIn } = useAuth();
  const [username, setUsername] = useState("agricultor");
  const [password, setPassword] = useState("demo2026");
  const [apiUrl, setApiUrl] = useState("");
  const [resolvedHint, setResolvedHint] = useState("");
  const [advanced, setAdvanced] = useState(false);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    void (async () => {
      const url = await loadApiBaseUrl();
      setApiUrl(url);
      setResolvedHint(url);
      apiClient.defaults.baseURL = url;
    })();
  }, []);

  const refreshResolvedUrl = async () => {
    const url = await loadApiBaseUrl();
    setResolvedHint(url);
    apiClient.defaults.baseURL = url;
  };

  const applyCustomApiUrl = async (url: string) => {
    const trimmed = url.trim();
    try {
      const parsed = new URL(trimmed);
      if (parsed.protocol !== "http:" && parsed.protocol !== "https:") throw new Error();
    } catch {
      Alert.alert("Validacion", "URL invalida (usa http:// o https://)");
      return false;
    }
    await saveApiBaseUrl(trimmed);
    apiClient.defaults.baseURL = trimmed;
    setResolvedHint(trimmed);
    return true;
  };

  const useOfficialServer = async () => {
    await clearStoredApiBaseUrl();
    const url = defaultApiBaseUrl();
    apiClient.defaults.baseURL = url;
    setApiUrl(url);
    setResolvedHint(url);
    Alert.alert("Listo", "Se uso la URL oficial / desarrollo por defecto.");
  };

  const prepareClient = async (): Promise<boolean> => {
    if (advanced) return applyCustomApiUrl(apiUrl);
    await refreshResolvedUrl();
    return true;
  };

  const onSubmit = async () => {
    try {
      setLoading(true);
      const ok = await prepareClient();
      if (!ok) return;
      await signIn(username.trim(), password);
    } catch (error) {
      const message =
        error instanceof Error ? error.message : "No se pudo iniciar sesion.";
      Alert.alert("Error", message);
    } finally {
      setLoading(false);
    }
  };

  const onRegister = async () => {
    try {
      setLoading(true);
      const ok = await prepareClient();
      if (!ok) return;
      await register(username.trim(), password);
      Alert.alert("Listo", "Cuenta creada. Ahora puedes iniciar sesion.");
    } catch (error) {
      const message = error instanceof Error ? error.message : "No se pudo registrar.";
      Alert.alert("Error", message);
    } finally {
      setLoading(false);
    }
  };

  const applyApiUrlUsb = async () => {
    await applyCustomApiUrl("http://127.0.0.1:8000");
  };

  const prod = productionApiUrl();

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Agro Pachamarca</Text>
      <Text style={styles.subtitle}>Usuario de prueba: agricultor / demo2026</Text>
      {!advanced ? (
        <Text style={styles.subtitle}>
          {prod
            ? `Conectando al servidor publico (compilacion).`
            : `Modo desarrollo: mismo Wi‑Fi o servidor desplegado en HTTPS.`}
        </Text>
      ) : null}
      <Text style={styles.urlHint} selectable>
        Servidor: {resolvedHint}
      </Text>
      <Pressable
        style={styles.toggle}
        onPress={() => {
          setAdvanced(!advanced);
          void (async () => {
            const u = await loadApiBaseUrl();
            setApiUrl(u);
          })();
        }}
      >
        <Text style={styles.toggleText}>
          {advanced ? "Ocultar configuracion del servidor" : "Servidor personalizado (opcional)"}
        </Text>
      </Pressable>
      {advanced ? (
        <>
          <TextInput
            style={styles.input}
            value={apiUrl}
            onChangeText={setApiUrl}
            placeholder="URL API (https://tu-api...)"
            autoCapitalize="none"
            autoCorrect={false}
          />
          <Pressable style={styles.linkBtn} onPress={() => void applyCustomApiUrl(apiUrl)}>
            <Text style={styles.linkText}>Guardar esta URL</Text>
          </Pressable>
          <Pressable style={styles.linkBtn} onPress={() => void applyApiUrlUsb()}>
            <Text style={styles.linkText}>USB Android (127.0.0.1 + adb reverse)</Text>
          </Pressable>
          <Pressable style={styles.linkBtn} onPress={() => void useOfficialServer()}>
            <Text style={styles.linkText}>Quitar URL guardada (oficial / defecto)</Text>
          </Pressable>
        </>
      ) : null}
      <TextInput
        style={styles.input}
        autoCapitalize="none"
        value={username}
        onChangeText={setUsername}
        placeholder="Usuario"
      />
      <TextInput
        style={styles.input}
        secureTextEntry
        value={password}
        onChangeText={setPassword}
        placeholder="Contrasena"
      />
      <Pressable
        style={[styles.button, loading && styles.buttonDisabled]}
        disabled={loading}
        onPress={() => void onSubmit()}
      >
        <Text style={styles.buttonText}>{loading ? "Procesando..." : "Entrar"}</Text>
      </Pressable>
      <Pressable
        style={[styles.outline, loading && styles.buttonDisabled]}
        disabled={loading}
        onPress={() => void onRegister()}
      >
        <Text style={styles.outlineText}>Crear cuenta</Text>
      </Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: "center",
    padding: 24,
    backgroundColor: "#f9fafb"
  },
  title: {
    fontSize: 28,
    fontWeight: "700",
    marginBottom: 8,
    textAlign: "center"
  },
  subtitle: {
    color: "#4b5563",
    marginBottom: 6,
    textAlign: "center",
    fontSize: 12
  },
  urlHint: {
    fontSize: 11,
    color: "#6b7280",
    textAlign: "center",
    marginBottom: 8
  },
  toggle: { marginBottom: 12 },
  toggleText: { color: "#2563eb", fontWeight: "600", textAlign: "center" },
  input: {
    borderWidth: 1,
    borderColor: "#d1d5db",
    borderRadius: 8,
    paddingHorizontal: 12,
    paddingVertical: 10,
    backgroundColor: "#ffffff",
    marginBottom: 12
  },
  linkBtn: { alignSelf: "center", marginBottom: 8 },
  linkText: { color: "#2563eb", fontWeight: "600", fontSize: 12 },
  button: {
    backgroundColor: "#2563eb",
    paddingVertical: 12,
    borderRadius: 8,
    alignItems: "center"
  },
  outline: {
    marginTop: 12,
    borderWidth: 1,
    borderColor: "#2563eb",
    paddingVertical: 12,
    borderRadius: 8,
    alignItems: "center"
  },
  outlineText: { color: "#2563eb", fontWeight: "600" },
  buttonDisabled: {
    opacity: 0.7
  },
  buttonText: {
    color: "#ffffff",
    fontWeight: "600"
  }
});
