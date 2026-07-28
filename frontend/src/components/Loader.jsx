/**
 * Generic small spinner, reused anywhere something is loading (Copilot
 * panel while analyzing, complaint table while fetching). Writing this
 * once beats copy-pasting the same markup into every async component.
 */
export default function Loader() {
  return <span className="loader" role="status" aria-label="Loading" />;
}
