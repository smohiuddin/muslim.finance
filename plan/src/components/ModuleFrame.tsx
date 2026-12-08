import type { ReactNode } from "react";
import { Link } from "react-router-dom";
import type { ModuleId } from "../data/modules";
import { planModules } from "../data/modules";
import { progressForModule } from "../data/checklist";
import { usePlan } from "../state/PlanStore";
import { Sidebar } from "./Sidebar";

const navModules: { id: ModuleId; label: string }[] = [
  { id: "foundations", label: "Foundations" },
  { id: "investing", label: "Investing" },
  { id: "retirement", label: "Retirement" },
  { id: "estate", label: "Trust & estate" },
  { id: "education", label: "Education" },
  { id: "home", label: "Home" },
  { id: "giving", label: "Giving" },
];

function ringFor(done: number, total: number): "done" | "mid" | "low" | "" {
  if (total === 0) return "";
  if (done >= total) return "done";
  if (done > 0) return "mid";
  return "low";
}

export function ModuleFrame({
  moduleId,
  children,
  subline,
}: {
  moduleId: ModuleId;
  children: ReactNode;
  subline: string;
}) {
  const { completedTasks } = usePlan();
  const mod = planModules.find((m) => m.id === moduleId)!;
  const { done, total } = progressForModule(moduleId, completedTasks);

  const sub = navModules.map(({ id, label }) => {
    const m = planModules.find((x) => x.id === id)!;
    const p = progressForModule(id, completedTasks);
    return {
      label,
      to: m.href,
      active: id === moduleId,
      ring: ringFor(p.done, p.total),
    };
  });

  return (
    <section className="screen active" aria-label={mod.title}>
      <Sidebar sub={sub} />
      <main className="main">
        <header className="main-head tight">
          <div>
            <p className="crumb">
              <Link to="/plan">My Plan</Link> · {mod.title}
            </p>
            <h1>{mod.title}</h1>
            <p className="sub">{subline}</p>
          </div>
          <p className="progress-label">
            {done} of {total} done
          </p>
        </header>
        {children}
      </main>
    </section>
  );
}
