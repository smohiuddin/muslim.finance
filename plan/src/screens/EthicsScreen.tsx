import {
  businessDefs,
  ethicsEquityTotal,
  ethicsHoldings,
  evaluateHolding,
  financialDefs,
} from "../data/ethics";
import { money, pct } from "../lib/format";
import { usePlan } from "../state/PlanStore";
import { Sidebar } from "../components/Sidebar";

export function EthicsScreen() {
  const {
    ethicsPreset,
    ethicsRules,
    applyEthicsPreset,
    setBusinessRule,
    setFinancialRule,
  } = usePlan();

  let passDollars = 0;
  let failCount = 0;
  let purify = 0;
  const rows = ethicsHoldings.map((h) => {
    const result = evaluateHolding(h, ethicsRules);
    const weight = (h.dollars / ethicsEquityTotal) * 100;
    if (result.pass) {
      passDollars += h.dollars;
      purify += h.dollars * h.purify;
    } else failCount += 1;
    return { h, result, weight };
  });
  const passPct = (passDollars / ethicsEquityTotal) * 100;

  return (
    <section className="screen active" data-screen="ethics" aria-label="Ethics screening">
      <Sidebar />
      <main className="main">
        <header className="main-head">
          <div>
            <p className="crumb">Ethics</p>
            <h1>Ethics</h1>
            <p className="sub">
              Start from a Zoya-style AAOIFI baseline (business + financial screens), then
              customize. Scores sample equity holdings against your rules — not live brokerage data
              yet.
            </p>
          </div>
        </header>
        <div className="sample-banner" role="status">
          <span>
            <strong>Sample holdings</strong> — pass/fail and purification estimates are demos until
            accounts sync.
          </span>
        </div>

        <div className="ethics-score">
          <div className={`ethics-metric ${passPct >= 90 ? "is-good" : "is-warn"}`}>
            <span className="label">Compliant</span>
            <strong>{pct(passPct)}</strong>
            <span className="hint">of equity AUM passes your rules</span>
          </div>
          <div className={`ethics-metric ${failCount ? "is-warn" : "is-good"}`}>
            <span className="label">Fails</span>
            <strong>{failCount}</strong>
            <span className="hint">
              {failCount === 1 ? "holding" : "holdings"} outside your screen
            </span>
          </div>
          <div className="ethics-metric">
            <span className="label">Purification</span>
            <strong>{money(purify)}</strong>
            <span className="hint">est. impure income on passing holdings</span>
          </div>
        </div>

        <div className="ethics-presets" role="group" aria-label="Screening baseline">
          {(
            [
              {
                key: "zoya" as const,
                title: "Zoya baseline",
                desc: "Business + financial screens used by Zoya-style AAOIFI screening.",
              },
              {
                key: "strict" as const,
                title: "Stricter",
                desc: "Weapons on, lower debt and interest caps.",
              },
              {
                key: "custom" as const,
                title: "Custom",
                desc: "Your last edits. Change any rule below.",
              },
            ] as const
          ).map((p) => (
            <button
              key={p.key}
              type="button"
              className={`ethics-preset${ethicsPreset === p.key ? " is-selected" : ""}`}
              onClick={() => applyEthicsPreset(p.key)}
            >
              <strong>{p.title}</strong>
              <span>{p.desc}</span>
            </button>
          ))}
        </div>

        <div className="ethics-layout">
          <div className="ethics-rules">
            <div className="ethics-card">
              <h2>Business screens</h2>
              <p className="ethics-card-sub">
                Exclude companies whose primary business is in these areas.
              </p>
              <ul className="ethics-toggles">
                {businessDefs.map((d) => (
                  <li key={d.id}>
                    <label>
                      <input
                        type="checkbox"
                        checked={ethicsRules.business[d.id]}
                        onChange={(e) => setBusinessRule(d.id, e.target.checked)}
                      />
                      <span>
                        <strong>{d.label}</strong>
                        <em>{d.hint}</em>
                      </span>
                    </label>
                  </li>
                ))}
              </ul>
            </div>

            <div className="ethics-card">
              <h2>Financial screens</h2>
              <p className="ethics-card-sub">Caps on leverage and interest-related income.</p>
              <div className="ethics-sliders">
                {financialDefs.map((d) => (
                  <div className="ethics-slider" key={d.id}>
                    <label>
                      {d.label}
                      <span>
                        {ethicsRules.financial[d.id]}
                        {d.unit} max
                      </span>
                    </label>
                    <input
                      type="range"
                      min={d.min}
                      max={d.max}
                      step={d.step}
                      value={ethicsRules.financial[d.id]}
                      onChange={(e) => setFinancialRule(d.id, Number(e.target.value))}
                    />
                    <div className="range-meta">
                      <span>
                        {d.min}
                        {d.unit}
                      </span>
                      <span>
                        {d.max}
                        {d.unit}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
              <button
                type="button"
                className="btn btn-ghost btn-sm"
                onClick={() => applyEthicsPreset("zoya")}
              >
                Reset to Zoya baseline
              </button>
            </div>
          </div>

          <div className="ethics-holdings-panel">
            <div className="ethics-card">
              <div className="ethics-holdings-head">
                <h2>Your equities</h2>
                <p className="ethics-card-sub">
                  Holdings from Assets · scored against your current rules.
                </p>
              </div>
              <div className="table-scroll">
                <table className="ethics-table">
                  <thead>
                    <tr>
                      <th>Holding</th>
                      <th className="num">Weight</th>
                      <th>Status</th>
                      <th>Why</th>
                    </tr>
                  </thead>
                  <tbody>
                    {rows.map(({ h, result, weight }) => (
                      <tr key={h.ticker}>
                        <td>
                          <strong>{h.ticker}</strong>
                          <span className="holding-name">{h.name}</span>
                        </td>
                        <td className="num">{pct(weight)}</td>
                        <td>
                          <span className={`ethics-pill ${result.pass ? "pass" : "fail"}`}>
                            {result.pass ? "Pass" : "Fail"}
                          </span>
                        </td>
                        <td className="ethics-why">
                          {result.pass ? "Within your screens" : result.reasons.join(" · ")}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>
      </main>
    </section>
  );
}
