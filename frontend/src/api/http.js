import axios from "axios";

// No Docker Compose, o nginx serve o front, e o browser chama o backend via localhost:8000.
// No dev local, continua a mesma coisa.
const baseURL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export const http = axios.create({
  baseURL,
  timeout: 8000
});
