import { guideGroups, guides, type GuideId } from "../data/guides";
import { checklistTasks } from "../data/checklist";
import { usePlan } from "../state/PlanStore";
import { Sidebar } from "../components/Sidebar";

function moduleHint(id: GuideId): string {
  const task = checklistTasks.find((t) => t.guideId === id);
  if (!task) return guides[id].crumb;
  const titles: Record<string, string> = {
    foundations: "In Foundations",
    investing: "In Investing",
    retirement: "In Retirement",
    estate: "In Trust & estate",
    education: "In Education",
    home: "In Home",
    giving: "In Giving & zakat",
  };
  return titles[task.moduleId] ?? guides[id].crumb;
}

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
            <p className="sub">Short answers here — full articles on muslim.finance.</p>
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
                        <span>{moduleHint(id)}</span>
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
