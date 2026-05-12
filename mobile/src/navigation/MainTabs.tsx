import { createBottomTabNavigator } from "@react-navigation/bottom-tabs";
import { ClimaScreen } from "../screens/ClimaScreen";
import { HomeScreen } from "../screens/HomeScreen";
import { ParcelasScreen } from "../screens/ParcelasScreen";
import { ProductosScreen } from "../screens/ProductosScreen";
import { RecomendacionScreen } from "../screens/RecomendacionScreen";
import { MainTabParamList } from "./types";

const Tab = createBottomTabNavigator<MainTabParamList>();

export function MainTabs() {
  return (
    <Tab.Navigator
      screenOptions={{
        tabBarShowIcon: false,
        tabBarLabelStyle: { fontSize: 12, fontWeight: "600" },
        headerTitleStyle: { fontWeight: "700" }
      }}
    >
      <Tab.Screen name="Inicio" component={HomeScreen} />
      <Tab.Screen name="Parcelas" component={ParcelasScreen} />
      <Tab.Screen name="Clima" component={ClimaScreen} />
      <Tab.Screen name="Cultivo" component={RecomendacionScreen} />
      <Tab.Screen name="Productos" component={ProductosScreen} />
    </Tab.Navigator>
  );
}
