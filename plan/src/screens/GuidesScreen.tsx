import { guideGroups, guides, type GuideId } from "../data/guides";
import { usePlan } from "../state/PlanStore";
import { Sidebar } from "../components/Sidebar";

const moduleHints: Partial<Record<GuideId, string>> = {
  paycheck: "In Foundations",
  "two-checking": "In Foundations",
  emergency: "In Foundations",
  "start-investing": "In Investing",
  funds: "In Investing",
  portfolio: "In Investing",
  will: "In Trust & estate",
  esa: "In Education",
  zakat: "In Giving & zakat",
};

export function GuidesScreen() {
  const { openGuide } = usePlan();

  return (
    <section className="screen active" data-screen="guides" aria-label="Guides library">
      <Sidebar />
      <main className="main">
        <header className="main-head">
          <div>
            <p className="crumb">Guides</p>
            <h1>Guides</h1>
          </div>
        </header>

        <div className="guide-groups">
          {guideGroups.map((group) => (
            <div className="guide-group" key={group.title}>
              <h2>{group.title}</h2>
              <ul className="guide-list">
                {group.items.map((id) => {
                  const g = guides[id];
                  return (
                    <li key={id}>
                      <button type="button" onClick={() => openGuide(id)}>
                        <strong>{g.title}</strong>
                        <span>{moduleHints[id] ?? g.crumb}</span>
                      </button>
                    </li>
                  );
                })}
              </ul>
            </div>
          ))}
        </div>
      </main>
    </section>
  );
}
