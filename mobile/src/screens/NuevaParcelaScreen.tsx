import { useState } from "react";
import { Alert, Pressable, StyleSheet, Text, TextInput, View } from "react-native";
import { NativeStackScreenProps } from "@react-navigation/native-stack";
import { insertLocalAndEnqueue } from "../features/parcelas/parcelasRepository";
import { RootStackParamList } from "../navigation/types";

type Props = NativeStackScreenProps<RootStackParamList, "NuevaParcela">;

export function NuevaParcelaScreen({ navigation, route }: Props) {
  const seedLat = route.params?.lat ?? -12.35;
  const seedLng = route.params?.lng ?? -75.18;
  const [nombre, setNombre] = useState("");
  const [lat, setLat] = useState(seedLat.toFixed(5));
  const [lng, setLng] = useState(seedLng.toFixed(5));
  const [altitud, setAltitud] = useState("");
  const [cultivo, setCultivo] = useState("");

  const save = async () => {
    if (!nombre.trim()) return Alert.alert("Validacion", "Nombre obligatorio");
    const latNum = Number(lat.replace(",", "."));
    const lngNum = Number(lng.replace(",", "."));
    if (Number.isNaN(latNum) || Number.isNaN(lngNum)) {
      return Alert.alert("Validacion", "Lat/lng invalidos");
    }
    await insertLocalAndEnqueue({
      nombre: nombre.trim(),
      lat: latNum,
      lng: lngNum,
      altitudMsnm: altitud ? Number(altitud.replace(",", ".")) : undefined,
      cultivoActual: cultivo.trim() || undefined
    });
    navigation.goBack();
  };

  return (
    <View style={styles.container}>
      <TextInput style={styles.input} placeholder="Nombre" value={nombre} onChangeText={setNombre} />
      <TextInput style={styles.input} placeholder="Latitud" value={lat} onChangeText={setLat} />
      <TextInput style={styles.input} placeholder="Longitud" value={lng} onChangeText={setLng} />
      <TextInput style={styles.input} placeholder="Altitud (opcional)" value={altitud} onChangeText={setAltitud} />
      <TextInput style={styles.input} placeholder="Cultivo actual (opcional)" value={cultivo} onChangeText={setCultivo} />
      <Pressable style={styles.button} onPress={() => void save()}>
        <Text style={styles.buttonText}>Guardar local y encolar</Text>
      </Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16, gap: 12 },
  input: { borderWidth: 1, borderColor: "#d1d5db", borderRadius: 8, paddingHorizontal: 12, paddingVertical: 10, backgroundColor: "white" },
  button: { backgroundColor: "#2563eb", padding: 12, borderRadius: 8, alignItems: "center" },
  buttonText: { color: "white", fontWeight: "700" }
});
