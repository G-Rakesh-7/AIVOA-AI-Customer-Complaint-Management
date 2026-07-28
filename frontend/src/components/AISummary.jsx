/**
 * Small, focused display card for the AI-generated structured defect
 * summary. Split out from the risk card because summary and risk are
 * conceptually different outputs, even though they're shown close together.
 */
import { useSelector } from "react-redux";

export default function AISummary() {
  const summary = useSelector((state) => state.complaint.form.structured_defect_summary);
  if (!summary) return null;

  return (
    <div className="card summary">
      <strong>AI Summary</strong>
      <p style={{ margin: "8px 0 0", fontSize: 14 }}>{summary}</p>
    </div>
  );
}
