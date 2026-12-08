import { Link } from "react-router-dom";
import { planModules } from "../data/modules";
import { progressForModule, tasksForModule } from "../data/checklist";
import { usePlan } from "../state/PlanStore";
import { Sidebar } from "../components/Sidebar";

export function PlanScreen() {
  const { notRelevant, toggleNotRelevant, completedTasks } = usePlan();

  return (
    <section className="screen active" data-screen="plan" aria-label="My plan">
      <Sidebar />
      <main className="main">
        <header className="main-head">
          <div>
            <p className="crumb">My Plan</p>
            <h1>Your plan</h1>
            <p className="sub">Work the checklists. Guides stay one click away. Progress stays on this device.</p>
          </div>
        </header>

        <div className="module-grid">
          {planModules.map((mod) => {
            const na = notRelevant.includes(mod.id);
            const tasks = tasksForModule(mod.id);
            const { done, total } = progressForModule(mod.id, completedTasks);
            const p = total ? done / total : 0;
            const complete = total > 0 && done >= total;
            const started = done > 0;

            const bars = mod.barLabels.map((label, i) => {
              const task = tasks[i];
              return {
                label,
                fill: (task && completedTasks.includes(task.id) ? "full" : "empty") as
                  | "full"
                  | "half"
                  | "empty",
              };
            });

            return (
              <article
                key={mod.id}
                className={`module${na ? " is-na" : ""}`}
                data-module={mod.id}
              >
                <div className="module-top">
                  <span
                    className={`badge status-badge ${
                      na ? "badge-na" : complete ? "badge-done" : started ? "badge-todo" : "badge-todo"
                    }`}
                  >
                    {na ? "Not relevant" : complete ? "Done" : started ? "In progress" : "Open"}
                  </span>
                  <span className="ring" style={{ ["--p" as string]: p }}>
                    <span>
                      {done}/{total}
                    </span>
                  </span>
                </div>
                <h2>{mod.title}</h2>
                <p className="module-desc">{mod.desc}</p>
                <ul className="bars">
                  {bars.map((b) => (
                    <li key={b.label}>
                      <span>{b.label}</span>
                      <i className={`bar ${b.fill}`} />
                    </li>
                  ))}
                </ul>
                <div className="module-actions">
                  {!na ? (
                    <Link className="btn btn-soft" to={mod.href}>
                      {complete ? "Review" : started ? "Continue" : "Start module"}
                    </Link>
                  ) : (
                    <button type="button" className="btn btn-soft" disabled>
                      Start module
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
