/**
 * The "Complaint List" view — fetches saved complaints on mount and
 * displays them in a table. Fetch/display logic here is separate from
 * ComplaintForm so table-specific concerns (columns, sorting later)
 * never risk touching form-editing logic.
 */
import { useEffect } from "react";
import { useDispatch, useSelector } from "react-redux";
import { loadComplaints } from "../redux/complaintSlice";
import Loader from "./Loader";

export default function ComplaintTable() {
  const dispatch = useDispatch();
  const complaints = useSelector((state) => state.complaint.complaintsList);
  const status = useSelector((state) => state.complaint.status);

  useEffect(() => {
    dispatch(loadComplaints());
  }, [dispatch]);

  return (
    <div style={{ padding: "24px 40px" }}>
      <h2>Logged Complaints</h2>
      <table className="complaint-list-table">
        <thead>
          <tr>
            <th>ID</th><th>Product</th><th>Batch</th><th>Category</th>
            <th>Severity</th><th>CAPA</th><th>Status</th>
          </tr>
        </thead>
        <tbody>
          {complaints.map((c) => (
            <tr key={c.id}>
              <td>{c.id}</td>
              <td>{c.product_name}</td>
              <td>{c.batch_number}</td>
              <td>{c.complaint_category}</td>
              <td>{c.severity}</td>
              <td>{c.capa_recommendation?.slice(0, 40)}{c.capa_recommendation?.length > 40 ? "..." : ""}</td>
              <td>{c.status}</td>
            </tr>
          ))}
          {complaints.length === 0 && status !== "loading" && (
            <tr><td colSpan={7} style={{ color: "#888", padding: 16 }}>No complaints logged yet.</td></tr>
          )}
        </tbody>
      </table>
    </div>
  );
}
