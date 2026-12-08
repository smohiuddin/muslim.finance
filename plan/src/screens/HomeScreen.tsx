import { tasksForModule } from "../data/checklist";
import { ModuleFrame } from "../components/ModuleFrame";
import { Checklist } from "../components/Checklist";

export function HomeScreen() {
  return (
    <ModuleFrame
      moduleId="home"
      subline="Only when foundations are steady — compare halal financing and fit the payment into your split."
    >
      <Checklist tasks={tasksForModule("home")} defaultOpenId="home:ready" />
    </ModuleFrame>
  );
}
