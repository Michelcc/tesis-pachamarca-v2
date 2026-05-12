import { apiClient } from "../api/client";

type LoginResponse = {
  access_token?: string;
};

export async function login(username: string, password: string): Promise<string> {
  const { data } = await apiClient.post<LoginResponse>("/auth/login", {
    username,
    password
  });

  const token = data.access_token;
  if (!token) {
    throw new Error("Respuesta sin access_token");
  }

  return token;
}

export async function register(username: string, password: string): Promise<void> {
  await apiClient.post("/auth/register", { username, password });
}
