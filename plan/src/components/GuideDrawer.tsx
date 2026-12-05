import { useEffect } from "react";
import { guides } from "../data/guides";
import { usePlan } from "../state/PlanStore";

export function GuideDrawer() {
  const { openGuideId, closeGuide } = usePlan();
  const guide = openGuideId ? guides[openGuideId] : null;

  useEffect(() => {
    if (!guide) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") closeGuide();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [guide, closeGuide]);

  if (!guide) return null;

  return (
    <div className="guide-drawer">
      <div className="guide-drawer-backdrop" onClick={closeGuide} />
      <aside
        className="guide-drawer-panel"
        role="dialog"
        aria-modal="true"
        aria-labelledby="guide-drawer-title"
      >
        <header className="guide-drawer-head">
          <p className="guide-drawer-kicker">Guide</p>
          <button type="button" className="btn btn-ghost btn-sm" onClick={closeGuide}>
            Close
          </button>
        </header>
        <article className="guide-drawer-body">
          <p className="crumb">{guide.crumb}</p>
          <h1 id="guide-drawer-title">{guide.title}</h1>
          <p className="byline">By Safeer Mohiuddin and Sh. Umer Khan</p>
          <div className="tldr">
            <b>Short answer</b>
            <span>{guide.tldr}</span>
          </div>
          <div dangerouslySetInnerHTML={{ __html: guide.body }} />
        </article>
        <footer className="guide-drawer-foot">
          <button type="button" className="btn btn-primary" onClick={closeGuide}>
            Back to plan
          </button>
          <a className="btn btn-ghost" href={guide.href} target="_blank" rel="noopener noreferrer">
            Open full guide ↗
          </a>
        </footer>
      </aside>
    </div>
  );
}
