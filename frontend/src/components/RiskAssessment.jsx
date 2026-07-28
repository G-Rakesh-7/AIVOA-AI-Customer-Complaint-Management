/**
 * Displays the AI Copilot's risk output: severity, suggested next action,
 * plus the two bonus features (completeness check, CAPA recommendation).
 * Read-only — these are AI suggestions shown alongside the editable form,
 * not form fields the user directly edits.
 */
import { useSelector } from "react-redux";

export default function RiskAssessment() {
  const risk = useSelector((state) => state.complaint.risk);
  const status = useSelector((state) => state.complaint.status);
  if (status !== "ready") return null;

  return (
    <div className="card risk">
      <strong>AI Copilot Risk Assessment</strong>
      <div className="field-row" style={{ marginTop: 12 }}>
        <div>
          <label>Severity (Suggested)</label>
          <input value={risk.severity} readOnly />
        </div>
        <div>
          <label>Suggested Next Action</label>
          <input value={risk.suggested_next_action} readOnly />
        </div>
      </div>
      <label>Initial Risk Assessment</label>
      <textarea value={risk.initial_risk_assessment} readOnly />

      <label style={{ marginTop: 12 }}>Completeness Check</label>
      <input value={risk.completeness_check} readOnly />

      <label style={{ marginTop: 12 }}>CAPA Recommendation</label>
      <textarea value={risk.capa_recommendation} readOnly />
    </div>
  );
}
