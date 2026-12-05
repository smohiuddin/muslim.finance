import { Link } from "react-router-dom";
import { usePlan } from "../state/PlanStore";
import { Sidebar } from "../components/Sidebar";

export function EstateScreen() {
  const { openGuide } = usePlan();

  return (
    <section className="screen active" data-screen="module-estate" aria-label="Trust and estate">
      <Sidebar
        sub={[
          { label: "Foundations", to: "/foundations", ring: "done" },
          { label: "Investing", to: "/investing", ring: "mid" },
          { label: "Trust & estate", active: true, ring: "low" },
        ]}
      />
      <main className="main">
        <header className="main-head tight">
          <div>
            <p className="crumb">
              <Link to="/plan">My Plan</Link> · Trust &amp; estate
            </p>
            <h1>Trust &amp; estate</h1>
            <p className="sub">Checklist for will, directives, and beneficiaries.</p>
          </div>
          <p className="progress-label">1 of 7 done</p>
        </header>

        <ol className="check-list">
          <li className="check is-open">
            <div className="check-main">
              <button type="button" className="check-toggle" aria-pressed="false" title="Mark done" />
              <div className="check-copy">
                <strong>Get a will / wassiyah in place</strong>
                <p className="check-do">
                  US default inheritance isn’t Islamic inheritance — put a document in place.
                </p>
              </div>
            </div>
            <div className="check-teach">
              <div className="teach-tldr">
                <b>From the guide</b>A will / wassiyah is the practical fix. A specialist service
                drafts.
              </div>
              <div className="service-chips">
                <span>ShariaWiz</span>
                <span>MyWassiyah</span>
                <span>Islamic Inheritance templates</span>
              </div>
              <div className="teach-actions">
                <button
                  type="button"
                  className="btn btn-ghost btn-sm"
                  onClick={() => openGuide("will")}
                >
                  Read full guide
                </button>
                <a className="btn btn-primary btn-sm" href="#">
                  Open a service
                </a>
              </div>
            </div>
          </li>
          <li className="check">
            <div className="check-main">
              <button type="button" className="check-toggle" aria-pressed="false" title="Mark done" />
              <div className="check-copy">
                <strong>Advance healthcare directive</strong>
                <p className="check-do">Name who speaks for you — and tell them.</p>
              </div>
            </div>
          </li>
          <li className="check">
            <div className="check-main">
              <button type="button" className="check-toggle" aria-pressed="false" title="Mark done" />
              <div className="check-copy">
                <strong>Power of attorney</strong>
                <p className="check-do">Someone who can handle finances if you can’t.</p>
              </div>
            </div>
          </li>
          <li className="check">
            <div className="check-main">
              <button type="button" className="check-toggle" aria-pressed="false" title="Mark done" />
              <div className="check-copy">
                <strong>Update retirement beneficiaries</strong>
                <p className="check-do">401(k), IRA, brokerage — often overlooked after the will.</p>
              </div>
            </div>
          </li>
        </ol>
      </main>
    </section>
  );
}
