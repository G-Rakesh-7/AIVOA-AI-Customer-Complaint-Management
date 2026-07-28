/**
 * Wraps the /complaints CRUD endpoints. Components never call axios
 * directly — they go through here, so a URL/shape change touches one file.
 */
import axios from "axios";

const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export async function saveComplaint(complaintData) {
  const response = await axios.post(`${API_BASE}/complaints`, complaintData);
  return response.data;
}

export async function fetchComplaints() {
  const response = await axios.get(`${API_BASE}/complaints`);
  return response.data;
}

export async function fetchComplaintById(id) {
  const response = await axios.get(`${API_BASE}/complaints/${id}`);
  return response.data;
}
