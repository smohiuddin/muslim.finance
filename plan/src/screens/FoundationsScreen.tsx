import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { money } from "../lib/format";
import { Sidebar } from "../components/Sidebar";

export function FoundationsScreen() {
  const [step, setStep] = useState(0);
  const [takehome, setTakehome] = useState(4000);
  const [todos, setTodos] = useState([false, false]);

  const living = takehome * (2 / 3);
  const rest = takehome - living;
  const third = rest / 3;
  const bothDone = todos.every(Boolean);

  const progress = useMemo(() => {
    if (step >= 4) return "Complete";
    return `Step ${step + 1} of 4`;
  }, [step]);

  return (
    <section
      className="screen active"
      data-screen="module-foundations"
      aria-label="Foundations module"
    >
      <Sidebar
        sub={[
          { label: "Foundations", active: true, ring: "done" },
          { label: "Investing", to: "/investing", ring: "mid" },
          { label: "Trust & estate", to: "/estate", ring: "low" },
        ]}
      />
      <main className="main">
        <header className="main-head tight">
          <div>
            <p className="crumb">
              <Link to="/plan">My Plan</Link> · Foundations
            </p>
            <h1>Foundations</h1>
            <p className="sub">Checklist for paycheck split and two checking accounts.</p>
          </div>
          <p className="progress-label">{progress}</p>
        </header>

        <div className="coach" data-step={step}>
          <div className="coach-track" aria-hidden="true">
            {[0, 1, 2, 3].map((i) => (
              <span
                key={i}
                className={`coach-dot${i === Math.min(step, 3) ? " is-on" : ""}${
                  i < step ? " is-done" : ""
                }`}
              />
            ))}
          </div>

          {step === 0 && (
            <div className="coach-step is-active">
              <p className="coach-kicker">Two checking accounts</p>
              <h2 className="coach-title">Two checking accounts</h2>
              <p className="coach-body">Set up the split once with your numbers.</p>
              <div className="coach-insight">
                <b>The idea</b>
                One account for living expenses. A second for giving, saving, and investing.
              </div>
              <div className="coach-actions">
                <button type="button" className="btn btn-primary" onClick={() => setStep(1)}>
                  Build it with my paycheck
                </button>
              </div>
            </div>
          )}

          {step === 1 && (
            <div className="coach-step is-active">
              <p className="coach-kicker">Your paycheck</p>
              <h2 className="coach-title">What’s your take-home in a typical month?</h2>
              <p className="coach-body">After taxes and any 401(k) already pulled out.</p>
              <label className="coach-field">
                <span>Monthly take-home</span>
                <div className="coach-input-wrap">
                  <span className="coach-prefix">$</span>
                  <input
                    type="number"
                    inputMode="decimal"
                    value={takehome}
                    min={0}
                    step={100}
                    onChange={(e) => setTakehome(Math.max(0, Number(e.target.value) || 0))}
                  />
                </div>
              </label>
              <div className="coach-actions">
                <button type="button" className="btn btn-ghost" onClick={() => setStep(0)}>
                  Back
                </button>
                <button type="button" className="btn btn-primary" onClick={() => setStep(2)}>
                  Show my split
                </button>
              </div>
            </div>
          )}

          {step === 2 && (
            <div className="coach-step is-active">
              <p className="coach-kicker">Your split</p>
              <h2 className="coach-title">Suggested split</h2>
              <p className="coach-body">
                About two-thirds for living. The rest to giving, saving, and investing from the
                second account.
              </p>
              <div className="coach-split">
                <div className="split-row is-main">
                  <div>
                    <strong>Main account</strong>
                    <span>Living expenses (~⅔)</span>
                  </div>
                  <div className="split-amt">{money(living)}</div>
                </div>
                <div className="split-row">
                  <div>
                    <strong>Second account</strong>
                    <span>Giving · saving · investing</span>
                  </div>
                  <div className="split-amt">{money(rest)}</div>
                </div>
                <div className="split-row">
                  <div>
                    <strong>Inside the second</strong>
                    <span>~11% each way</span>
                  </div>
                  <div
                    className="split-amt"
                    style={{ fontSize: 14, fontWeight: 600, color: "var(--muted)" }}
                  >
                    {money(third)} · {money(third)} · {money(third)}
                  </div>
                </div>
              </div>
              <p className="coach-note">You can adjust these later.</p>
              <div className="coach-actions">
                <button type="button" className="btn btn-ghost" onClick={() => setStep(1)}>
                  Back
                </button>
                <button type="button" className="btn btn-primary" onClick={() => setStep(3)}>
                  Next · open the second account
                </button>
              </div>
            </div>
          )}

          {step === 3 && (
            <div className="coach-step is-active">
              <p className="coach-kicker">Do this at your bank</p>
              <h2 className="coach-title">Two moves. Check them off as you go.</h2>
              <p className="coach-body">Same bank is fine. No interest needed on either account.</p>
              <ul className="coach-todos">
                <li>
                  <label>
                    <input
                      type="checkbox"
                      checked={todos[0]}
                      onChange={(e) => setTodos([e.target.checked, todos[1]])}
                    />
                    <span>
                      <strong>Open a second checking account</strong>
                      <em>Nickname it “Give / Save / Invest” so you don’t spend from it by habit.</em>
                    </span>
                  </label>
                </li>
                <li>
                  <label>
                    <input
                      type="checkbox"
                      checked={todos[1]}
                      onChange={(e) => setTodos([todos[0], e.target.checked])}
                    />
                    <span>
                      <strong>Split direct deposit</strong>
                      <em>
                        Send about {money(living)} to main each month; about {money(rest)} to the
                        second account.
                      </em>
                    </span>
                  </label>
                </li>
              </ul>
              <div className="coach-actions">
                <button type="button" className="btn btn-ghost" onClick={() => setStep(2)}>
                  Back
                </button>
                <button
                  type="button"
                  className="btn btn-primary"
                  disabled={!bothDone}
                  onClick={() => setStep(4)}
                >
                  I’ve done both
                </button>
              </div>
            </div>
          )}

          {step === 4 && (
            <div className="coach-step is-active">
              <p className="coach-kicker">Done</p>
              <h2 className="coach-title">Done</h2>
              <p className="coach-body">
                Pay living expenses from the main account. Use the second for giving, saving,
                investing, or emergencies.
              </p>
              <div className="coach-insight">
                <b>Next</b>
                Size an emergency buffer (no interest) from the living amount above.
              </div>
              <div className="coach-actions">
                <Link className="btn btn-primary" to="/plan">
                  Back to plan
                </Link>
                <button
                  type="button"
                  className="btn btn-ghost"
                  onClick={() => {
                    setTodos([false, false]);
                    setStep(0);
                  }}
                >
                  Restart checklist
                </button>
              </div>
            </div>
          )}
        </div>
      </main>
    </section>
  );
}
