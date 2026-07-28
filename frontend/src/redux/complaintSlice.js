/**
 * Holds the complaint form fields, the AI risk assessment + bonus feature
 * output, and the saved complaints list. Deliberately does NOT hold chat
 * messages — that's copilotSlice's job (see that file for why they're split).
 */
import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import { analyzeComplaint } from "../api/aiApi";
import { saveComplaint, fetchComplaints } from "../api/complaintApi";

const emptyForm = {
  complaint_source: "",
  customer_name: "",
  product_name: "",
  product_strength: "",
  batch_number: "",
  affected_quantity: "",
  manufacturing_date: "",
  expiry_date: "",
  originating_site_block: "",
  impacted_npm: "",
  complaint_category: "",
  structured_defect_summary: "",
};

const emptyRisk = {
  severity: "",
  suggested_next_action: "",
  initial_risk_assessment: "",
  completeness_check: "",
  capa_recommendation: "",
};

export const runAnalysis = createAsyncThunk(
  "complaint/runAnalysis",
  async (rawText) => await analyzeComplaint(rawText)
);

export const commitComplaint = createAsyncThunk(
  "complaint/commitComplaint",
  async (_, { getState }) => {
    const { form, risk } = getState().complaint;
    return await saveComplaint({ ...form, ...risk, status: "Logged" });
  }
);

export const loadComplaints = createAsyncThunk(
  "complaint/loadComplaints",
  async () => await fetchComplaints()
);

const complaintSlice = createSlice({
  name: "complaint",
  initialState: {
    form: emptyForm,
    risk: emptyRisk,
    complaintsList: [],
    status: "idle", // idle | loading | ready | error
    error: null,
  },
  reducers: {
    updateField: (state, action) => {
      const { field, value } = action.payload;
      state.form[field] = value;
    },
    resetForm: (state) => {
      state.form = emptyForm;
      state.risk = emptyRisk;
      state.status = "idle";
      state.error = null;
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(runAnalysis.pending, (state) => {
        state.status = "loading";
        state.error = null;
      })
      .addCase(runAnalysis.fulfilled, (state, action) => {
        const r = action.payload;
        state.form = {
          complaint_source: r.complaint_source ?? "",
          customer_name: r.customer_name ?? "",
          product_name: r.product_name ?? "",
          product_strength: r.product_strength ?? "",
          batch_number: r.batch_number ?? "",
          affected_quantity: r.affected_quantity ?? "",
          manufacturing_date: r.manufacturing_date ?? "",
          expiry_date: r.expiry_date ?? "",
          originating_site_block: r.originating_site_block ?? "",
          impacted_npm: r.impacted_npm ?? "",
          complaint_category: r.complaint_category ?? "",
          structured_defect_summary: r.structured_defect_summary ?? "",
        };
        state.risk = {
          severity: r.severity ?? "",
          suggested_next_action: r.suggested_next_action ?? "",
          initial_risk_assessment: r.initial_risk_assessment ?? "",
          completeness_check: r.completeness_check ?? "",
          capa_recommendation: r.capa_recommendation ?? "",
        };
        state.status = "ready";
      })
      .addCase(runAnalysis.rejected, (state, action) => {
        state.status = "error";
        state.error = action.error.message;
      })
      .addCase(loadComplaints.fulfilled, (state, action) => {
        state.complaintsList = action.payload;
      });
  },
});

export const { updateField, resetForm } = complaintSlice.actions;
export default complaintSlice.reducer;
