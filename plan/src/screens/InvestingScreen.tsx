import { Link } from "react-router-dom";
import {
  classTotals,
  guidelines,
  portfolioTotal,
  statusFor,
  type PurposeKey,
} from "../data/guidelines";
import { pct } from "../lib/format";
import { tasksForModule } from "../data/checklist";
import { usePlan } from "../state/PlanStore";
import { ModuleFrame } from "../components/ModuleFrame";
import { Checklist } from "../components/Checklist";

export function InvestingScreen() {
  const { purpose, setPurpose, useSampleAssets, setTaskDone } = usePlan();
  const g = guidelines[purpose];
  const totals = classTotals();
  const showSample = useSampleAssets;

  return (
    <ModuleFrame
      moduleId="investing"
      subline="Pick a purpose, work the checklist, then compare allocation to the guidelines."
    >
      <div className="purpose-row">
        <p className="label">Your investing purpose</p>
        <div className="purposes">
          {(
            [
              { key: "growth" as PurposeKey, title: "Growth", desc: "Long runway. Equity-heavy." },
              {
                key: "transition" as PurposeKey,
                title: "Transition",
                desc: "Near a big change.",
              },
              {
                key: "income" as PurposeKey,
                title: "Income & stability",
                desc: "Preserve and draw.",
              },
            ] as const
          ).map((p) => (
            <button
              key={p.key}
              type="button"
              className={`purpose${purpose === p.key ? " is-selected" : ""}`}
              onClick={() => setPurpose(p.key)}
            >
              <strong>{p.title}</strong>
              <span>{p.desc}</span>
            </button>
          ))}
        </div>
      </div>

      <Checklist tasks={tasksForModule("investing")} defaultOpenId="investing:funds" />

      <div className="guidelines-panel">
        <div className="guidelines-head">
          <h2>Investment guidelines</h2>
          <p>
            Target ranges for <strong>{g.label}</strong>. Fixed income has no good option in this
            framework.
          </p>
        </div>
        {!showSample ? (
          <div className="empty-panel">
            <p>
              Guidelines compare against your accounts. Add your own later — or preview with sample
              balances to learn the bands.
            </p>
            <div className="coach-actions">
              <Link
                className="btn btn-primary"
                to="/assets"
                onClick={() => setTaskDone("investing:compare", true)}
              >
                Open Assets
              </Link>
              <a
                className="btn btn-ghost"
                href="https://docs.google.com/spreadsheets/d/1y9zoInwUcup3vvZ9SqTnWdiNiY3KTtrsc2E_G9YS9W8/edit?gid=285200142"
                target="_blank"
                rel="noopener noreferrer"
              >
                View spreadsheet
              </a>
            </div>
          </div>
        ) : (
          <>
            <div className="guidelines-table-wrap">
              <table className="guidelines">
                <thead>
                  <tr>
                    <th>Asset class</th>
                    <th>Target</th>
                    <th>Sample portfolio</th>
                    <th>Gap</th>
                  </tr>
                </thead>
                <tbody>
                  {g.rows.map((row) => {
                    const dollars = totals[row.name];
                    const yours =
                      dollars == null || row.mid == null
                        ? null
                        : (dollars / portfolioTotal) * 100;
                    const st = statusFor(row.mid, row.band, yours);
                    const gapCls =
                      st.key === "ok"
                        ? "gap-ok"
                        : st.key === "under"
                          ? "gap-under"
                          : st.key === "over"
                            ? "gap-over"
                            : "gap-na";
                    return (
                      <tr key={row.name}>
                        <td>{row.name}</td>
                        <td>{row.target}</td>
                        <td className={row.mid == null ? "gap-na num" : "num"}>
                          {row.mid == null ? "n/a" : yours == null ? "—" : pct(yours)}
                        </td>
                        <td className={`num ${gapCls}`}>
                          {st.key === "na" || st.delta == null ? (
                            "—"
                          ) : (
                            <>
                              {st.delta > 0 ? "+" : ""}
                              {pct(st.delta)}{" "}
                              <span className="gap-note">{st.label.toLowerCase()}</span>
                            </>
                          )}
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
            <p className="caption">Sample balances for learning the bands — not your accounts.</p>
            <div className="guidelines-actions">
              <Link
                className="btn btn-primary"
                to="/assets"
                onClick={() => setTaskDone("investing:compare", true)}
              >
                Open assets &amp; allocation
              </Link>
              <a
                className="btn btn-ghost"
                href="https://docs.google.com/spreadsheets/d/1y9zoInwUcup3vvZ9SqTnWdiNiY3KTtrsc2E_G9YS9W8/edit?gid=285200142"
                target="_blank"
                rel="noopener noreferrer"
              >
                View spreadsheet
              </a>
            </div>
          </>
        )}
      </div>
    </ModuleFrame>
  );
}
