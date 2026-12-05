import { Link } from "react-router-dom";
import {
  classTotals,
  guidelines,
  portfolioTotal,
  statusFor,
  type PurposeKey,
} from "../data/guidelines";
import { pct } from "../lib/format";
import { usePlan } from "../state/PlanStore";
import { Sidebar } from "../components/Sidebar";

export function InvestingScreen() {
  const { purpose, setPurpose, openGuide } = usePlan();
  const g = guidelines[purpose];
  const totals = classTotals();

  return (
    <section className="screen active" data-screen="module-investing" aria-label="Investing module">
      <Sidebar
        sub={[
          { label: "Foundations", to: "/foundations", ring: "done" },
          { label: "Investing", active: true, ring: "mid" },
          { label: "Trust & estate", to: "/estate", ring: "low" },
        ]}
      />
      <main className="main">
        <header className="main-head tight">
          <div>
            <p className="crumb">
              <Link to="/plan">My Plan</Link> · Investing
            </p>
            <h1>Investing</h1>
            <p className="sub">Pick a purpose and compare allocation to the guidelines.</p>
          </div>
          <p className="progress-label">2 of 4 done</p>
        </header>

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

        <div className="guidelines-panel">
          <div className="guidelines-head">
            <h2>Investment guidelines</h2>
            <p>
              Target ranges for <strong>{g.label}</strong>. Fixed income has no good option in this
              framework.
            </p>
          </div>
          <div className="guidelines-table-wrap">
            <table className="guidelines">
              <thead>
                <tr>
                  <th>Asset class</th>
                  <th>Target</th>
                  <th>Your portfolio</th>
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
                      <td className={row.mid == null ? "gap-na" : "num"}>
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
          <p className="caption">
            Guidelines from your Investment Portfolio Template · balances from Assets.
          </p>
          <div className="guidelines-actions">
            <Link className="btn btn-primary" to="/assets">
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
        </div>

        <ol className="check-list">
          <li className="check done is-open">
            <div className="check-main">
              <button type="button" className="check-toggle" aria-pressed="true" title="Done" />
              <div className="check-copy">
                <strong>Build a simple halal portfolio</strong>
                <p className="check-do">Purpose chosen · funds picked · contributions automated.</p>
              </div>
            </div>
            <div className="check-teach">
              <div className="teach-tldr">
                <b>From the guide</b>
                Pick purpose, choose funds, turn on auto-invest.
              </div>
              <div className="teach-actions">
                <button
                  type="button"
                  className="linkish"
                  onClick={() => openGuide("portfolio")}
                >
                  Read full guide
                </button>
                <span className="meta">Done</span>
              </div>
            </div>
          </li>
          <li className="check is-open">
            <div className="check-main">
              <button type="button" className="check-toggle" aria-pressed="false" title="Mark done" />
              <div className="check-copy">
                <strong>Choose your core funds</strong>
                <p className="check-do">Open SPUS and/or Amana where you already invest.</p>
              </div>
            </div>
            <div className="check-teach">
              <div className="teach-tldr">
                <b>From the guide</b>
                SPUS and the Amana funds cover most needs.
              </div>
              <div className="teach-actions">
                <button
                  type="button"
                  className="btn btn-primary btn-sm"
                  onClick={() => openGuide("funds")}
                >
                  Read full guide
                </button>
              </div>
            </div>
          </li>
          <li className="check">
            <div className="check-main">
              <button type="button" className="check-toggle" aria-pressed="false" title="Mark done" />
              <div className="check-copy">
                <strong>Compare allocation to guidelines</strong>
                <p className="check-do">Use Assets — Growth / Transition / Income bands.</p>
              </div>
            </div>
          </li>
        </ol>
      </main>
    </section>
  );
}
