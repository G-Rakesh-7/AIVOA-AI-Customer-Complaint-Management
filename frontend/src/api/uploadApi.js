/**
 * Wraps POST /upload. Sends a file as multipart/form-data, gets back the
 * extracted raw text.
 */
import axios from "axios";

const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export async function uploadComplaintFile(file) {
  const formData = new FormData();
  formData.append("file", file);
  const response = await axios.post(`${API_BASE}/upload`, formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return response.data; // { filename, raw_text }
}
