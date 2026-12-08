import { tasksForModule } from "../data/checklist";
import { ModuleFrame } from "../components/ModuleFrame";
import { Checklist } from "../components/Checklist";

export function EducationScreen() {
  return (
    <ModuleFrame
      moduleId="education"
      subline="ESA when you qualify, custodial when you don’t — then automate a small amount."
    >
      <Checklist tasks={tasksForModule("education")} defaultOpenId="education:vehicle" />
    </ModuleFrame>
  );
}
