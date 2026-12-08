import { tasksForModule } from "../data/checklist";
import { ModuleFrame } from "../components/ModuleFrame";
import { Checklist } from "../components/Checklist";
import { usePlan } from "../state/PlanStore";

export function RetirementScreen() {
  const { openGuide } = usePlan();

  return (
    <ModuleFrame
      moduleId="retirement"
      subline="Match first, then make the account halal, then Roth / backdoor paths."
    >
      <div className="coach-insight" style={{ marginBottom: 16 }}>
        <b>Related guide</b>
        Contribution limits change most years —{" "}
        <button type="button" className="linkish" onClick={() => openGuide("contribution-limits")}>
          check the current caps
        </button>{" "}
        before you plan.
      </div>
      <Checklist tasks={tasksForModule("retirement")} defaultOpenId="retirement:match" />
    </ModuleFrame>
  );
}
