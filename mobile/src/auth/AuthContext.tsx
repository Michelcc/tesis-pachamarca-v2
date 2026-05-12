import { createContext, useContext, useEffect, useMemo, useState } from "react";
import { hydrateApiClient } from "../api/config";
import { apiClient } from "../api/client";
import { login } from "./authApi";
import { clearToken, getToken, setToken } from "./tokenStore";

type AuthContextType = {
  loading: boolean;
  isAuthenticated: boolean;
  currentUser: string | null;
  isAdmin: boolean;
  signIn: (username: string, password: string) => Promise<void>;
  signOut: () => Promise<void>;
};

const AuthContext = createContext<AuthContextType | null>(null);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [loading, setLoading] = useState(true);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [currentUser, setCurrentUser] = useState<string | null>(null);

  useEffect(() => {
    void (async () => {
      try {
        await hydrateApiClient(apiClient);
        const token = await getToken();
        if (token) {
          apiClient.defaults.headers.common.Authorization = `Bearer ${token}`;
          setIsAuthenticated(true);
          setCurrentUser("sesion");
        }
      } catch {
        // Si falla almacenamiento web, no bloqueamos la UI.
        setIsAuthenticated(false);
        setCurrentUser(null);
      } finally {
        setLoading(false);
      }
    })();
  }, []);

  const value = useMemo<AuthContextType>(
    () => ({
      loading,
      isAuthenticated,
      currentUser,
      isAdmin: currentUser === "admin",
      signIn: async (username: string, password: string) => {
        const token = await login(username, password);
        await setToken(token);
        apiClient.defaults.headers.common.Authorization = `Bearer ${token}`;
        setIsAuthenticated(true);
        setCurrentUser(username.trim().toLowerCase());
      },
      signOut: async () => {
        await clearToken();
        delete apiClient.defaults.headers.common.Authorization;
        setIsAuthenticated(false);
        setCurrentUser(null);
      }
    }),
    [currentUser, isAuthenticated, loading]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth debe usarse dentro de AuthProvider");
  return ctx;
}
