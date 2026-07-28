/**
 * The editable complaint form — left column. Every field is bound to
 * complaintSlice's form state, so an AI auto-fill and a manual edit go
 * through the exact same updateField reducer. Composes AISummary and
 * RiskAssessment as sub-sections rather than duplicating their markup here.
 */
import { useDispatch, useSelector } from "react-redux";
import { updateField, commitComplaint } from "../redux/complaintSlice";
import { addAssistantMessage } from "../redux/copilotSlice";
import AISummary from "./AISummary";
import RiskAssessment from "./RiskAssessment";

function Field({ label, field, value, onChange }) {
  return (
    <div>
      <label>{label}</label>
      <input value={value} placeholder="Awaiting AI extraction..." onChange={(e) => onChange(field, e.target.value)} />
    </div>
  );
}

export default function ComplaintForm() {
  const dispatch = useDispatch();
  const form = useSelector((state) => state.complaint.form);
  const status = useSelector((state) => state.complaint.status);
  const isReady = status === "ready";

  const handleChange = (field, value) => dispatch(updateField({ field, value }));

  const handleCommit = async () => {
    await dispatch(commitComplaint());
    dispatch(addAssistantMessage("Saved to the QMS ledger."));
  };

  return (
    <div className="form-column">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div>
          <h2 style={{ margin: 0 }}>Log Customer Complaint</h2>
          <p style={{ color: "#888", margin: "4px 0 0" }}>API & FDF Quality Assurance Module</p>
        </div>
        <span className={`status-badge ${isReady ? "ready" : "pending"}`}>
          {isReady ? "Ready to Commit" : "Pending Triage"}
        </span>
      </div>

      <div className="section-label">1. Origin & Customer Details</div>
      <div className="field-row">
        <Field label="Complaint Source" field="complaint_source" value={form.complaint_source} onChange={handleChange} />
        <Field label="Customer Name" field="customer_name" value={form.customer_name} onChange={handleChange} />
      </div>

      <div className="section-label">2. Product & Batch Identification</div>
      <div className="field-row">
        <Field label="Product Name (API/FDF)" field="product_name" value={form.product_name} onChange={handleChange} />
        <Field label="Product Strength" field="product_strength" value={form.product_strength} onChange={handleChange} />
      </div>
      <div className="field-row">
        <Field label="Batch / Lot Number" field="batch_number" value={form.batch_number} onChange={handleChange} />
        <Field label="Affected Quantity" field="affected_quantity" value={form.affected_quantity} onChange={handleChange} />
      </div>
      <div className="field-row">
        <Field label="Manufacturing Date" field="manufacturing_date" value={form.manufacturing_date} onChange={handleChange} />
        <Field label="Expiry Date" field="expiry_date" value={form.expiry_date} onChange={handleChange} />
      </div>

      <div className="section-label">3. Facility & Material Impact</div>
      <div className="field-row">
        <Field label="Originating Site Block" field="originating_site_block" value={form.originating_site_block} onChange={handleChange} />
        <Field label="Impacted Non-Product Materials (NPM)" field="impacted_npm" value={form.impacted_npm} onChange={handleChange} />
      </div>

      <div className="section-label">4. Defect Analysis</div>
      <Field label="Complaint Category" field="complaint_category" value={form.complaint_category} onChange={handleChange} />

      <AISummary />
      <RiskAssessment />

      <button className="commit-button" disabled={!isReady} onClick={handleCommit}>
        Commit to QMS Ledger
      </button>
    </div>
  );
}
