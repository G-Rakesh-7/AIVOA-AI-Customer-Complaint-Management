/**
 * Holds ONLY the AI Copilot chat panel state (message history). Split from
 * complaintSlice because chat messages and form data change for different
 * reasons — a manual field edit shouldn't add a chat bubble, and a new
 * chat message doesn't necessarily change form data.
 */
import { createSlice } from "@reduxjs/toolkit";

const copilotSlice = createSlice({
  name: "copilot",
  initialState: {
    messages: [
      {
        role: "assistant",
        text: "Ready to process new complaints. Paste text or upload a PDF/TXT file and I'll extract the data and run the initial risk assessment.",
      },
    ],
  },
  reducers: {
    addUserMessage: (state, action) => {
      state.messages.push({ role: "user", text: action.payload });
    },
    addAssistantMessage: (state, action) => {
      state.messages.push({ role: "assistant", text: action.payload });
    },
  },
});

export const { addUserMessage, addAssistantMessage } = copilotSlice.actions;
export default copilotSlice.reducer;
