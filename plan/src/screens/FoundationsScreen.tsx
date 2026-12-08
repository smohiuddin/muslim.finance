import { useEffect, useMemo } from "react";
import { Link } from "react-router-dom";
import { money } from "../lib/format";
import { tasksForModule } from "../data/checklist";
import { usePlan } from "../state/PlanStore";
import { ModuleFrame } from "../components/ModuleFrame";
import { Checklist } from "../components/Checklist";

export function FoundationsScreen() {
  const { foundations, setFoundations, setTaskDone, openGuide } = usePlan();
  const { step, takehome, bankTodos, emergencyMonths, emergencyDone } = foundations;

  const living = takehome * (2 / 3);
  const rest = takehome - living;
  const third = rest / 3;
  const emergencyTarget = living * emergencyMonths;
  const bothDone = bankTodos.every(Boolean);

  const progress = useMemo(() => {
    if (step >= 5) return "Complete";
    return `Step ${step + 1} of 5`;
  }, [step]);

  // Keep checklist tasks in sync with the coach.
  useEffect(() => {
    if (step >= 2) setTaskDone("foundations:paycheck", true);
  }, [step, setTaskDone]);

  useEffect(() => {
    if (bothDone && step >= 3) setTaskDone("foundations:two-checking", true);
  }, [bothDone, step, setTaskDone]);

  useEffect(() => {
    if (emergencyDone) setTaskDone("foundations:emergency", true);
  }, [emergencyDone, setTaskDone]);

  return (
    <ModuleFrame moduleId="foundations" subline="Coach for the paycheck split, then the rest of the checklist.">
      <div className="coach" data-step={step}>
        <p className="coach-step-label">{progress}</p>
        <div className="coach-track" aria-hidden="true">
          {[0, 1, 2, 3, 4].map((i) => (
            <span
              key={i}
              className={`coach-dot${i === Math.min(step, 4) ? " is-on" : ""}${
                i < step ? " is-done" : ""
              }`}
            />
          ))}
        </div>

        {step === 0 && (
          <div className="coach-step is-active">
            <p className="coach-kicker">Start here</p>
            <h2 className="coach-title">Two checking accounts</h2>
            <p className="coach-body">Set up the split once with your numbers.</p>
            <div className="coach-insight">
              <b>The idea</b>
              One account for living expenses. A second for giving, saving, and investing.
            </div>
            <div className="coach-actions">
              <button
                type="button"
                className="btn btn-primary"
                onClick={() => setFoundations({ step: 1 })}
              >
                Build it with my paycheck
              </button>
              <button type="button" className="btn btn-ghost" onClick={() => openGuide("two-checking")}>
                Read guide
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
                  onChange={(e) =>
                    setFoundations({ takehome: Math.max(0, Number(e.target.value) || 0) })
                  }
                />
              </div>
            </label>
            <div className="coach-actions">
              <button type="button" className="btn btn-ghost" onClick={() => setFoundations({ step: 0 })}>
                Back
              </button>
              <button type="button" className="btn btn-primary" onClick={() => setFoundations({ step: 2 })}>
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
              About two-thirds for living. The rest to giving, saving, and investing from the second
              account.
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
            <p className="coach-note">
              You can adjust these later.{" "}
              <button type="button" className="linkish" onClick={() => openGuide("paycheck")}>
                How the split works
              </button>
            </p>
            <div className="coach-actions">
              <button type="button" className="btn btn-ghost" onClick={() => setFoundations({ step: 1 })}>
                Back
              </button>
              <button type="button" className="btn btn-primary" onClick={() => setFoundations({ step: 3 })}>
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
                    checked={bankTodos[0]}
                    onChange={(e) =>
                      setFoundations({ bankTodos: [e.target.checked, bankTodos[1]] })
                    }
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
                    checked={bankTodos[1]}
                    onChange={(e) =>
                      setFoundations({ bankTodos: [bankTodos[0], e.target.checked] })
                    }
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
              <button type="button" className="btn btn-ghost" onClick={() => setFoundations({ step: 2 })}>
                Back
              </button>
              <button
                type="button"
                className="btn btn-primary"
                disabled={!bothDone}
                onClick={() => setFoundations({ step: 4 })}
              >
                I’ve done both
              </button>
            </div>
          </div>
        )}

        {step === 4 && (
          <div className="coach-step is-active">
            <p className="coach-kicker">Emergency fund</p>
            <h2 className="coach-title">Size a no-interest buffer</h2>
            <p className="coach-body">
              Keep about three months of living expenses in the second account — not in a high-yield
              savings account that pays interest.
            </p>
            <label className="coach-field">
              <span>Months of expenses</span>
              <div className="coach-input-wrap">
                <input
                  type="number"
                  inputMode="numeric"
                  value={emergencyMonths}
                  min={1}
                  max={12}
                  step={1}
                  onChange={(e) =>
                    setFoundations({
                      emergencyMonths: Math.min(12, Math.max(1, Number(e.target.value) || 1)),
                    })
                  }
                />
              </div>
            </label>
            <div className="coach-insight">
              <b>Target</b>
              About {money(emergencyTarget)} based on your living amount ({money(living)} ×{" "}
              {emergencyMonths}).
            </div>
            <div className="coach-actions">
              <button type="button" className="btn btn-ghost" onClick={() => setFoundations({ step: 3 })}>
                Back
              </button>
              <button type="button" className="btn btn-ghost" onClick={() => openGuide("emergency")}>
                Read guide
              </button>
              <button
                type="button"
                className="btn btn-primary"
                onClick={() => setFoundations({ emergencyDone: true, step: 5 })}
              >
                I’ve set this target
              </button>
            </div>
          </div>
        )}

        {step >= 5 && (
          <div className="coach-step is-active">
            <p className="coach-kicker">Done</p>
            <h2 className="coach-title">Foundations coach complete</h2>
            <p className="coach-body">
              Pay living expenses from the main account. Use the second for giving, saving,
              investing, and your emergency buffer. Next: clear interest-bearing debt if you have
              any.
            </p>
            <div className="coach-actions">
              <Link className="btn btn-primary" to="/plan">
                Back to plan
              </Link>
              <button
                type="button"
                className="btn btn-ghost"
                onClick={() =>
                  setFoundations({
                    step: 0,
                    bankTodos: [false, false],
                    emergencyDone: false,
                  })
                }
              >
                Restart coach
              </button>
            </div>
          </div>
        )}
      </div>

      <div className="module-checklist-block">
        <h2 className="section-title">Foundations checklist</h2>
        <p className="sub" style={{ marginBottom: 14 }}>
          Coach progress syncs into these tasks. Debt is a separate check — use the guide.
        </p>
        <Checklist tasks={tasksForModule("foundations")} />
      </div>
    </ModuleFrame>
  );
}
