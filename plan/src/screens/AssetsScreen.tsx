import { Link } from "react-router-dom";
import {
  accounts,
  classTotals,
  guidelines,
  portfolioTotal,
  statusFor,
  type PurposeKey,
} from "../data/guidelines";
import { money, pct } from "../lib/format";
import { usePlan } from "../state/PlanStore";
import { Sidebar } from "../components/Sidebar";

const ribbonOrder = ["Stocks", "Real Estate", "Cash", "Alternatives"] as const;

export function AssetsScreen() {
  const { purpose, setPurpose } = usePlan();
  const g = guidelines[purpose];
  const totals = classTotals();
  const nonRetTotal = accounts.filter((a) => !a.retirement).reduce((s, a) => s + a.balance, 0);

  let under = 0;
  let over = 0;
  const ribbonRows = ribbonOrder.map((name) => {
    const row = g.rows.find((r) => r.name === name)!;
    const dollars = totals[name] ?? 0;
    const actualPct = (dollars / portfolioTotal) * 100;
    const st = statusFor(row.mid, row.band, actualPct);
    if (st.key === "under") under += 1;
    if (st.key === "over") over += 1;
    return { name, dollars, actualPct, row, st };
  });

  const summaryParts = [];
  if (under) summaryParts.push(`${under} under`);
  if (over) summaryParts.push(`${over} over`);
  const summary = summaryParts.length
    ? `${g.label}: ${summaryParts.join(", ")} vs target bands`
    : `${g.label}: all classes in band`;

  return (
    <section className="screen active" data-screen="assets" aria-label="Assets">
      <Sidebar />
      <main className="main">
        <header className="main-head">
          <div>
            <p className="crumb">Assets</p>
            <h1 className="total">{money(portfolioTotal)}</h1>
            <p className="sub">Total portfolio</p>
          </div>
          <div className="head-actions">
            <button type="button" className="btn btn-ghost">
              Add account
            </button>
            <button type="button" className="btn btn-primary">
              Sync / import
            </button>
          </div>
        </header>

        <div className="bands-bar">
          <div className="bands-purpose">
            <label htmlFor="assets-purpose">Bands</label>
            <select
              id="assets-purpose"
              value={purpose}
              onChange={(e) => setPurpose(e.target.value as PurposeKey)}
            >
              <option value="growth">Growth</option>
              <option value="transition">Transition</option>
              <option value="income">Income &amp; stability</option>
            </select>
          </div>
          <p className="bands-summary">{summary}</p>
          <Link className="linkish" to="/investing">
            Edit in Investing
          </Link>
        </div>

        <div className="alloc-ribbon" aria-label="Allocation vs bands">
          {ribbonRows.map(({ name, dollars, actualPct, row, st }) => {
            const bandText =
              row.mid == null
                ? "No target"
                : `${row.mid}% ±${row.band}% · ${st.lo}–${st.hi}%`;
            return (
              <div key={name} className={`alloc-item is-${st.key}`}>
                <div className="alloc-top">
                  <span className="alloc-label">{name}</span>
                  <span className={`alloc-status status-${st.key}`}>{st.label}</span>
                </div>
                <strong>{money(dollars)}</strong>
                <span className="alloc-pct">
                  {pct(actualPct)} · target {bandText}
                </span>
                {row.mid != null && st.lo != null && st.hi != null ? (
                  <div className="alloc-meter" aria-hidden="true">
                    <i
                      className="alloc-band"
                      style={{
                        left: `${Math.max(0, st.lo)}%`,
                        width: `${Math.min(100, st.hi) - Math.max(0, st.lo)}%`,
                      }}
                    />
                    <i
                      className="alloc-mark"
                      style={{ left: `${Math.min(100, Math.max(0, actualPct))}%` }}
                    />
                  </div>
                ) : null}
              </div>
            );
          })}
        </div>

        <div className="sheet-panel">
          <div className="sheet-head">
            <h2>Accounts</h2>
            <p>Spreadsheet view — same shape as your Investment Portfolio Template.</p>
          </div>
          <div className="table-scroll">
            <table className="sheet">
              <thead>
                <tr>
                  <th>Account</th>
                  <th>Asset class</th>
                  <th>Type</th>
                  <th>Retirement?</th>
                  <th className="num">Balance</th>
                  <th className="num">Allocation</th>
                  <th className="num">Non-retirement</th>
                </tr>
              </thead>
              <tbody>
                {accounts.map((a) => (
                  <tr key={a.id}>
                    <td>{a.name}</td>
                    <td>{a.assetClass}</td>
                    <td>{a.type}</td>
                    <td>{a.retirement ? "Yes" : "No"}</td>
                    <td className="num">{money(a.balance)}</td>
                    <td className="num">{pct((a.balance / portfolioTotal) * 100)}</td>
                    <td className={`num${a.retirement ? " muted" : ""}`}>
                      {a.retirement ? "—" : pct((a.balance / nonRetTotal) * 100)}
                    </td>
                  </tr>
                ))}
              </tbody>
              <tfoot>
                <tr>
                  <td colSpan={4}>Total</td>
                  <td className="num">{money(portfolioTotal)}</td>
                  <td />
                  <td />
                </tr>
                <tr>
                  <td colSpan={4}>Non-retirement</td>
                  <td className="num">{money(nonRetTotal)}</td>
                  <td />
                  <td />
                </tr>
              </tfoot>
            </table>
          </div>
        </div>
      </main>
    </section>
  );
}
