/**
 * Page-level layout: owns which view is active (log vs. list) and composes
 * Navbar + Sidebar + the two main views. Layout decisions live here so
 * individual components don't need to know about each other.
 */
import { useState } from "react";
import Navbar from "../components/Navbar";
import Sidebar from "../components/Sidebar";
import ComplaintForm from "../components/ComplaintForm";
import AICopilotPanel from "../components/AICopilotPanel";
import ComplaintTable from "../components/ComplaintTable";

export default function Dashboard() {
  const [view, setView] = useState("log");

  return (
    <div>
      <Navbar view={view} onChangeView={setView} />
      <div style={{ display: "flex" }}>
        <Sidebar />
        <div style={{ flex: 1 }}>
          {view === "log" ? (
            <div className="app-shell">
              <ComplaintForm />
              <AICopilotPanel />
            </div>
          ) : (
            <ComplaintTable />
          )}
        </div>
      </div>
    </div>
  );
}
