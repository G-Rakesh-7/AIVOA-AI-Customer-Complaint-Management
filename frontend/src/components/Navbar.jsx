/**
 * Persistent top bar: branding + the Log/List view toggle. Holds no state
 * of its own beyond the current view — that lives in Dashboard.jsx, which
 * owns page-level layout decisions.
 */
export default function Navbar({ view, onChangeView }) {
  return (
    <div className="navbar">
      <div className="navbar-brand">🧪 AIVOA — Complaint Management</div>
      <div className="navbar-tabs">
        <button className={view === "log" ? "active" : ""} onClick={() => onChangeView("log")}>
          Log Complaint
        </button>
        <button className={view === "list" ? "active" : ""} onClick={() => onChangeView("list")}>
          Complaint List
        </button>
      </div>
    </div>
  );
}
