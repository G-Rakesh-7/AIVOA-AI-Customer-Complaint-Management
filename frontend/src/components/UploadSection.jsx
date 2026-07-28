/**
 * File drop/browse control. Reads the file, sends it to /upload for text
 * extraction, then immediately triggers /analyze on the returned text.
 * Kept separate from AICopilotPanel so upload-specific logic (drag state,
 * file validation) doesn't clutter the chat-rendering component.
 */
import { useState } from "react";
import { useDispatch } from "react-redux";
import { uploadComplaintFile } from "../api/uploadApi";
import { runAnalysis } from "../redux/complaintSlice";
import { addUserMessage, addAssistantMessage } from "../redux/copilotSlice";

export default function UploadSection() {
  const dispatch = useDispatch();
  const [dragging, setDragging] = useState(false);

  const handleFile = async (file) => {
    if (!file) return;
    dispatch(addUserMessage(`[Uploaded file: ${file.name}]`));
    try {
      const { raw_text } = await uploadComplaintFile(file);
      dispatch(runAnalysis(raw_text));
    } catch (err) {
      dispatch(addAssistantMessage(`Couldn't process that file: ${err.message}`));
    }
  };

  return (
    <div
      className={`upload-drop ${dragging ? "dragging" : ""}`}
      onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
      onDragLeave={() => setDragging(false)}
      onDrop={(e) => {
        e.preventDefault();
        setDragging(false);
        handleFile(e.dataTransfer.files[0]);
      }}
      onClick={() => document.getElementById("file-input").click()}
    >
      📎 Drag & drop a PDF/TXT complaint, or click to browse
      <input
        id="file-input"
        type="file"
        accept=".pdf,.txt"
        style={{ display: "none" }}
        onChange={(e) => handleFile(e.target.files[0])}
      />
    </div>
  );
}
