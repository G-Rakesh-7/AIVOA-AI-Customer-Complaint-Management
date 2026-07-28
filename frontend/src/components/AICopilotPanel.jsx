/**
 * The right-column chat interface: renders message history, includes the
 * upload control, and lets the user paste text directly. Reads chat state
 * from copilotSlice, triggers analysis via complaintSlice.
 */
import { useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import { runAnalysis } from "../redux/complaintSlice";
import { addUserMessage } from "../redux/copilotSlice";
import UploadSection from "./UploadSection";
import Loader from "./Loader";

export default function AICopilotPanel() {
  const dispatch = useDispatch();
  const messages = useSelector((state) => state.copilot.messages);
  const status = useSelector((state) => state.complaint.status);
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (!input.trim()) return;
    dispatch(addUserMessage(input));
    dispatch(runAnalysis(input));
    setInput("");
  };

  return (
    <div className="copilot-column">
      <h3 style={{ marginTop: 0 }}>🧪 AIVOA Copilot</h3>
      <p style={{ color: "#888", fontSize: 13, marginTop: -8 }}>
        Drop complaint files or paste text below.
      </p>

      <UploadSection />

      <div style={{ flex: 1, overflowY: "auto" }}>
        {messages.map((m, i) => (
          <div key={i} className={`chat-message ${m.role}`}>{m.text}</div>
        ))}
        {status === "loading" && (
          <div className="chat-message assistant"><Loader /> Analyzing complaint...</div>
        )}
      </div>

      <div className="chat-input-row">
        <input
          value={input}
          placeholder="Type a message or paste a complaint..."
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
        />
        <button onClick={handleSend}>Send</button>
      </div>
      <p style={{ textAlign: "center", fontSize: 11, color: "#aaa", marginTop: 8 }}>
        POWERED BY LANGGRAPH
      </p>
    </div>
  );
}
