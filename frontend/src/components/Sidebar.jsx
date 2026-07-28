/**
 * Thin icon rail on the left. Purely decorative/navigational chrome for
 * this assignment's scope — no routing logic lives here, kept separate
 * from Navbar so the top bar and side rail can be redesigned independently.
 */
export default function Sidebar() {
  return (
    <div className="sidebar">
      <span title="Dashboard">🏠</span>
      <span title="Complaints">📋</span>
      <span title="Settings">⚙️</span>
    </div>
  );
}
