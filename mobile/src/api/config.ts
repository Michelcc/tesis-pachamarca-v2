import * as SecureStore from "expo-secure-store";
import type { AxiosInstance } from "axios";

const STORE_KEY = "api_base_url";
const DEFAULT_PUBLIC_API_URL = "https://agro-pachamarca-api.onrender.com";

/** Si defines esto al compilar (EAS / release), todos los usuarios usan ese servidor sin configurar nada. */
const fromEnv = process.env.EXPO_PUBLIC_API_BASE_URL?.trim();

export function productionApiUrl(): string | undefined {
  return fromEnv && fromEnv.length > 0 ? fromEnv : undefined;
}

export function defaultApiBaseUrl(): string {
  const prod = productionApiUrl();
  if (prod) return prod;
  return DEFAULT_PUBLIC_API_URL;
}

export async function loadApiBaseUrl(): Promise<string> {
  try {
    const stored = await SecureStore.getItemAsync(STORE_KEY);
    if (stored?.trim()) return stored.trim();
  } catch {
    // Fallback cuando SecureStore no está disponible en web.
  }
  return defaultApiBaseUrl();
}

export async function saveApiBaseUrl(url: string): Promise<void> {
  try {
    await SecureStore.setItemAsync(STORE_KEY, url.trim());
  } catch {
    // En web sin storage seguro, no bloqueamos flujo.
  }
}

export async function clearStoredApiBaseUrl(): Promise<void> {
  try {
    await SecureStore.deleteItemAsync(STORE_KEY);
  } catch {
    // Ignorar si no está soportado.
  }
}

export async function hydrateApiClient(client: AxiosInstance): Promise<void> {
  client.defaults.baseURL = await loadApiBaseUrl();
}
