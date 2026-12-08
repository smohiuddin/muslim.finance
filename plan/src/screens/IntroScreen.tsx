import { Link } from "react-router-dom";
import { usePlan } from "../state/PlanStore";

export function IntroScreen() {
  const { hasProgress, resumePath } = usePlan();

  return (
    <section className="intro" aria-label="Financial Peace">
      <div className="intro-top">
        <a className="brand" href="/">
          muslim.finance
        </a>
        <Link className="btn-text" to="/guides">
          Guides
        </Link>
      </div>

      <div className="intro-hero">
        <p className="eyebrow">Financial Peace</p>
        <h1>A system for your money</h1>
        <p className="intro-lede">
          Decide the mix once. Work the checklists. Use the guides when you need the steps.
          Recalibrate a few times a year.
        </p>

        <div className="intro-mix" aria-hidden="true">
          <div className="intro-mix-row">
            <span>Stocks</span>
            <div className="intro-track">
              <div className="intro-fill" style={{ width: "72%" }} />
            </div>
          </div>
          <div className="intro-mix-row">
            <span>Real estate</span>
            <div className="intro-track">
              <div className="intro-fill" style={{ width: "18%", animationDelay: "0.1s" }} />
            </div>
          </div>
          <div className="intro-mix-row">
            <span>Cash</span>
            <div className="intro-track">
              <div className="intro-fill" style={{ width: "7%", animationDelay: "0.2s" }} />
            </div>
          </div>
          <div className="intro-mix-row">
            <span>Other</span>
            <div className="intro-track">
              <div className="intro-fill" style={{ width: "3%", animationDelay: "0.3s" }} />
            </div>
          </div>
        </div>

        <div className="intro-cta">
          <Link className="btn btn-primary" to="/plan">
            Open your plan
          </Link>
          {hasProgress ? (
            <Link className="btn btn-soft" to={resumePath}>
              Continue where I left off
            </Link>
          ) : (
            <Link className="btn btn-soft" to="/foundations">
              Start with Foundations
            </Link>
          )}
        </div>
        <p className="intro-fine">Stays on this device. Nothing is uploaded.</p>
      </div>
    </section>
  );
}
