import { HashRouter, Navigate, Route, Routes } from "react-router-dom";
import { AppShell } from "./components/AppShell";
import { PlanProvider } from "./state/PlanStore";
import { AssetsScreen } from "./screens/AssetsScreen";
import { EstateScreen } from "./screens/EstateScreen";
import { EthicsScreen } from "./screens/EthicsScreen";
import { FoundationsScreen } from "./screens/FoundationsScreen";
import { GuidesScreen } from "./screens/GuidesScreen";
import { IntroScreen } from "./screens/IntroScreen";
import { InvestingScreen } from "./screens/InvestingScreen";
import { PlanScreen } from "./screens/PlanScreen";

export default function App() {
  return (
    <PlanProvider>
      <HashRouter>
        <Routes>
          <Route index element={<IntroScreen />} />
          <Route element={<AppShell />}>
            <Route path="plan" element={<PlanScreen />} />
            <Route path="assets" element={<AssetsScreen />} />
            <Route path="ethics" element={<EthicsScreen />} />
            <Route path="guides" element={<GuidesScreen />} />
            <Route path="foundations" element={<FoundationsScreen />} />
            <Route path="investing" element={<InvestingScreen />} />
            <Route path="estate" element={<EstateScreen />} />
          </Route>
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </HashRouter>
    </PlanProvider>
  );
}
