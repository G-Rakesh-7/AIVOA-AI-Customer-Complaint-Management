/**
 * Wraps POST /analyze. Sends raw complaint text, gets back the structured
 * JSON (form fields + risk assessment + bonus features) from the LangGraph
 * pipeline.
 */
import axios from "axios";

const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export async function analyzeComplaint(rawText) {
  const response = await axios.post(`${API_BASE}/analyze`, { raw_text: rawText });
  return response.data;
}
