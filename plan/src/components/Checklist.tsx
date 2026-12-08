import type { CheckTask } from "../data/checklist";
import { usePlan } from "../state/PlanStore";

export function Checklist({
  tasks,
  defaultOpenId,
}: {
  tasks: CheckTask[];
  defaultOpenId?: string;
}) {
  const { completedTasks, toggleTask, openGuide } = usePlan();

  return (
    <ol className="check-list">
      {tasks.map((task) => {
        const done = completedTasks.includes(task.id);
        const isOpen = defaultOpenId ? task.id === defaultOpenId : !done;
        return (
          <li
            key={task.id}
            className={`check${done ? " done" : ""}${isOpen || done ? " is-open" : ""}`}
          >
            <div className="check-main">
              <button
                type="button"
                className="check-toggle"
                aria-pressed={done}
                title={done ? "Mark not done" : "Mark done"}
                onClick={() => toggleTask(task.id)}
              />
              <div className="check-copy">
                <strong>{task.title}</strong>
                <p className="check-do">{task.do}</p>
              </div>
            </div>
            {(isOpen || done) && (task.guideId || task.serviceHref || task.chips) ? (
              <div className="check-teach">
                {task.guideId ? (
                  <div className="teach-tldr">
                    <b>From the guide</b>
                    Open the short answer, then the full article when you need the steps.
                  </div>
                ) : null}
                {task.chips?.length ? (
                  <div className="service-chips">
                    {task.chips.map((c) => (
                      <span key={c}>{c}</span>
                    ))}
                  </div>
                ) : null}
                <div className="teach-actions">
                  {task.guideId ? (
                    <button
                      type="button"
                      className={task.serviceHref ? "btn btn-ghost btn-sm" : "btn btn-primary btn-sm"}
                      onClick={() => openGuide(task.guideId!)}
                    >
                      Read guide
                    </button>
                  ) : null}
                  {task.serviceHref ? (
                    <a
                      className="btn btn-primary btn-sm"
                      href={task.serviceHref}
                      target="_blank"
                      rel="noopener noreferrer"
                    >
                      {task.serviceLabel ?? "Open"}
                    </a>
                  ) : null}
                  {done ? <span className="meta">Done</span> : null}
                </div>
              </div>
            ) : null}
          </li>
        );
      })}
    </ol>
  );
}
