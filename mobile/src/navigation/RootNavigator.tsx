import { ActivityIndicator, Platform, Pressable, Text, View } from "react-native";
import { createNativeStackNavigator } from "@react-navigation/native-stack";
import { useAuth } from "../auth/AuthContext";
import { AdminWebScreen } from "../screens/AdminWebScreen";
import { LoginScreen } from "../screens/LoginScreen";
import { NuevaParcelaScreen } from "../screens/NuevaParcelaScreen";
import { MainTabs } from "./MainTabs";
import { RootStackParamList } from "./types";

const Stack = createNativeStackNavigator<RootStackParamList>();

function WebAdminOnlyFallback() {
  const { signOut } = useAuth();
  return (
    <View style={{ flex: 1, alignItems: "center", justifyContent: "center", gap: 10 }}>
      <Text style={{ fontSize: 20, fontWeight: "700" }}>Panel web solo para admin</Text>
      <Text>Ingresa con usuario admin en la aplicacion web.</Text>
      <View>
        <Pressable onPress={() => void signOut()} style={{ padding: 10, backgroundColor: "#0f172a", borderRadius: 8 }}>
          <Text style={{ color: "white" }}>Salir</Text>
        </Pressable>
      </View>
    </View>
  );
}

export function RootNavigator() {
  const { loading, isAuthenticated, isAdmin } = useAuth();

  if (loading) {
    return (
      <View style={{ flex: 1, alignItems: "center", justifyContent: "center" }}>
        <ActivityIndicator />
      </View>
    );
  }

  return (
    <Stack.Navigator screenOptions={{ headerShown: false }}>
      {!isAuthenticated ? (
        <Stack.Screen name="Login" component={LoginScreen} />
      ) : Platform.OS === "web" ? (
        isAdmin ? (
          <Stack.Screen name="Main" component={AdminWebScreen} />
        ) : (
          <Stack.Screen name="Main" component={WebAdminOnlyFallback} />
        )
      ) : (
        <Stack.Group>
          <Stack.Screen name="Main" component={MainTabs} />
          <Stack.Screen
            name="NuevaParcela"
            component={NuevaParcelaScreen}
            options={{ headerShown: true, title: "Nueva parcela", presentation: "modal" }}
          />
        </Stack.Group>
      )}
    </Stack.Navigator>
  );
}
