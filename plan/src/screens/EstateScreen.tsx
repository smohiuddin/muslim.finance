import { tasksForModule } from "../data/checklist";
import { ModuleFrame } from "../components/ModuleFrame";
import { Checklist } from "../components/Checklist";

export function EstateScreen() {
  return (
    <ModuleFrame
      moduleId="estate"
      subline="Will / wassiyah first, then directives, POA, and beneficiaries — with the guides we already publish."
    >
      <Checklist tasks={tasksForModule("estate")} defaultOpenId="estate:will" />
    </ModuleFrame>
  );
}
