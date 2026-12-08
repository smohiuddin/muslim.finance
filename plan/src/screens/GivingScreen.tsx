import { tasksForModule } from "../data/checklist";
import { ModuleFrame } from "../components/ModuleFrame";
import { Checklist } from "../components/Checklist";

export function GivingScreen() {
  return (
    <ModuleFrame
      moduleId="giving"
      subline="Zakat on accounts, a donor-advised fund, and giving appreciated stock when it fits."
    >
      <Checklist tasks={tasksForModule("giving")} defaultOpenId="giving:zakat" />
    </ModuleFrame>
  );
}
