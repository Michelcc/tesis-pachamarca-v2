import axios from "axios";
import { defaultApiBaseUrl } from "./config";

export const apiClient = axios.create({
  baseURL: defaultApiBaseUrl(),
  timeout: 12000
});
