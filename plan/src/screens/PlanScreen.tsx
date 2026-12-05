import { Link } from "react-router-dom";
import { planModules } from "../data/modules";
import { usePlan } from "../state/PlanStore";
import { Sidebar } from "../components/Sidebar";

export function PlanScreen() {
  const { notRelevant, toggleNotRelevant } = usePlan();

  return (
    <section className="screen active" data-screen="plan" aria-label="My plan">
      <Sidebar />
      <main className="main">
        <header className="main-head">
          <div>
            <p className="crumb">My Plan</p>
            <h1>Your plan</h1>
          </div>
        </header>

        <div className="module-grid">
          {planModules.map((mod) => {
            const na = notRelevant.includes(mod.id);
            const p = mod.total ? mod.done / mod.total : 0;
            return (
              <article
                key={mod.id}
                className={`module${na ? " is-na" : ""}`}
                data-module={mod.id}
              >
                <div className="module-top">
                  <span
                    className={`badge status-badge ${
                      na ? "badge-na" : mod.done === mod.total ? "badge-done" : "badge-todo"
                    }`}
                  >
                    {na ? "Not relevant" : "Open"}
                  </span>
                  <span className="ring" style={{ ["--p" as string]: p }}>
                    <span>
                      {mod.done}/{mod.total}
                    </span>
                  </span>
                </div>
                <h2>{mod.title}</h2>
                <p className="module-desc">{mod.desc}</p>
                <ul className="bars">
                  {mod.bars.map((b) => (
                    <li key={b.label}>
                      <span>{b.label}</span>
                      <i className={`bar ${b.fill}`} />
                    </li>
                  ))}
                </ul>
                <div className="module-actions">
                  {mod.href && !na ? (
                    <Link className="btn btn-soft" to={mod.href}>
                      {mod.cta}
                    </Link>
                  ) : (
                    <button type="button" className="btn btn-soft" disabled={na}>
                      {mod.cta}
                    </button>
                  )}
                  <button
                    type="button"
                    className="btn-text"
                    onClick={() => toggleNotRelevant(mod.id)}
                  >
                    {na ? "Bring back" : "Not relevant"}
                  </button>
                </div>
              </article>
            );
          })}
        </div>
      </main>
    </section>
  );
}
