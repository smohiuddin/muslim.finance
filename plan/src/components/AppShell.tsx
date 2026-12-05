import { Outlet } from "react-router-dom";
import { GuideDrawer } from "./GuideDrawer";

export function AppShell() {
  return (
    <div className="app">
      <Outlet />
      <GuideDrawer />
    </div>
  );
}
