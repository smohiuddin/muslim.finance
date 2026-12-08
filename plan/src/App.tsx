import { HashRouter, Navigate, Route, Routes } from "react-router-dom";
import { AppShell } from "./components/AppShell";
import { PathTracker } from "./components/PathTracker";
import { PlanProvider } from "./state/PlanStore";
import { AssetsScreen } from "./screens/AssetsScreen";
import { EducationScreen } from "./screens/EducationScreen";
import { EstateScreen } from "./screens/EstateScreen";
import { EthicsScreen } from "./screens/EthicsScreen";
import { FoundationsScreen } from "./screens/FoundationsScreen";
import { GivingScreen } from "./screens/GivingScreen";
import { GuidesScreen } from "./screens/GuidesScreen";
import { HomeScreen } from "./screens/HomeScreen";
import { IntroScreen } from "./screens/IntroScreen";
import { InvestingScreen } from "./screens/InvestingScreen";
import { PlanScreen } from "./screens/PlanScreen";
import { RetirementScreen } from "./screens/RetirementScreen";

export default function App() {
  return (
    <PlanProvider>
      <HashRouter>
        <PathTracker />
        <Routes>
          <Route index element={<IntroScreen />} />
          <Route element={<AppShell />}>
            <Route path="plan" element={<PlanScreen />} />
            <Route path="assets" element={<AssetsScreen />} />
            <Route path="ethics" element={<EthicsScreen />} />
            <Route path="guides" element={<GuidesScreen />} />
            <Route path="foundations" element={<FoundationsScreen />} />
            <Route path="investing" element={<InvestingScreen />} />
            <Route path="retirement" element={<RetirementScreen />} />
            <Route path="estate" element={<EstateScreen />} />
            <Route path="education" element={<EducationScreen />} />
            <Route path="home" element={<HomeScreen />} />
            <Route path="giving" element={<GivingScreen />} />
          </Route>
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </HashRouter>
    </PlanProvider>
  );
}
