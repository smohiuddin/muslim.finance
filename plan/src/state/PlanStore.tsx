import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";
import {
  cloneRules,
  ethicsPresets,
  type BusinessFlag,
  type EthicsRules,
} from "../data/ethics";
import type { GuideId } from "../data/guides";
import type { ModuleId } from "../data/modules";
import type { PurposeKey } from "../data/guidelines";
import { progressForModule, tasksForModule } from "../data/checklist";

type EthicsPresetKey = "zoya" | "strict" | "custom";

export type FoundationsState = {
  step: number;
  takehome: number;
  bankTodos: [boolean, boolean];
  emergencyMonths: number;
  emergencyDone: boolean;
};

type PlanState = {
  purpose: PurposeKey;
  notRelevant: ModuleId[];
  completedTasks: string[];
  foundations: FoundationsState;
  useSampleAssets: boolean;
  lastPath: string;
  ethicsPreset: EthicsPresetKey;
  ethicsRules: EthicsRules;
  openGuideId: GuideId | null;
};

type PlanStore = PlanState & {
  setPurpose: (key: PurposeKey) => void;
  toggleNotRelevant: (id: ModuleId) => void;
  toggleTask: (id: string) => void;
  setTaskDone: (id: string, done: boolean) => void;
  setFoundations: (patch: Partial<FoundationsState>) => void;
  setUseSampleAssets: (on: boolean) => void;
  setLastPath: (path: string) => void;
  applyEthicsPreset: (key: EthicsPresetKey) => void;
  setBusinessRule: (id: BusinessFlag, on: boolean) => void;
  setFinancialRule: (id: keyof EthicsRules["financial"], value: number) => void;
  openGuide: (id: GuideId) => void;
  closeGuide: () => void;
  moduleProgress: (id: ModuleId) => { done: number; total: number };
  hasProgress: boolean;
  resumePath: string;
};

const STORAGE_KEY = "muslim-finance-plan-v2";

const defaultFoundations: FoundationsState = {
  step: 0,
  takehome: 4000,
  bankTodos: [false, false],
  emergencyMonths: 3,
  emergencyDone: false,
};

const defaults: PlanState = {
  purpose: "growth",
  notRelevant: [],
  completedTasks: [],
  foundations: defaultFoundations,
  useSampleAssets: false,
  lastPath: "/plan",
  ethicsPreset: "zoya",
  ethicsRules: cloneRules(ethicsPresets.zoya),
  openGuideId: null,
};

function load(): PlanState {
  try {
    const raw = localStorage.getItem(STORAGE_KEY) ?? localStorage.getItem("muslim-finance-plan-v1");
    if (!raw) return defaults;
    const parsed = JSON.parse(raw) as Partial<PlanState>;
    return {
      ...defaults,
      ...parsed,
      foundations: { ...defaultFoundations, ...parsed.foundations },
      completedTasks: Array.isArray(parsed.completedTasks) ? parsed.completedTasks : [],
      notRelevant: Array.isArray(parsed.notRelevant) ? parsed.notRelevant : [],
      ethicsRules: parsed.ethicsRules
        ? {
            business: { ...ethicsPresets.zoya.business, ...parsed.ethicsRules.business },
            financial: { ...ethicsPresets.zoya.financial, ...parsed.ethicsRules.financial },
          }
        : cloneRules(ethicsPresets.zoya),
      openGuideId: null,
    };
  } catch {
    return defaults;
  }
}

const Ctx = createContext<PlanStore | null>(null);

export function PlanProvider({ children }: { children: ReactNode }) {
  const [state, setState] = useState<PlanState>(() =>
    typeof window === "undefined" ? defaults : load()
  );

  useEffect(() => {
    const { openGuideId: _, ...persist } = state;
    localStorage.setItem(STORAGE_KEY, JSON.stringify(persist));
  }, [state]);

  const setPurpose = useCallback((purpose: PurposeKey) => {
    setState((s) => {
      const completed = s.completedTasks.includes("investing:purpose")
        ? s.completedTasks
        : [...s.completedTasks, "investing:purpose"];
      return { ...s, purpose, completedTasks: completed };
    });
  }, []);

  const toggleNotRelevant = useCallback((id: ModuleId) => {
    setState((s) => {
      const has = s.notRelevant.includes(id);
      return {
        ...s,
        notRelevant: has ? s.notRelevant.filter((x) => x !== id) : [...s.notRelevant, id],
      };
    });
  }, []);

  const toggleTask = useCallback((id: string) => {
    setState((s) => {
      const has = s.completedTasks.includes(id);
      return {
        ...s,
        completedTasks: has
          ? s.completedTasks.filter((x) => x !== id)
          : [...s.completedTasks, id],
      };
    });
  }, []);

  const setTaskDone = useCallback((id: string, done: boolean) => {
    setState((s) => {
      const has = s.completedTasks.includes(id);
      if (done && !has) return { ...s, completedTasks: [...s.completedTasks, id] };
      if (!done && has) {
        return { ...s, completedTasks: s.completedTasks.filter((x) => x !== id) };
      }
      return s;
    });
  }, []);

  const setFoundations = useCallback((patch: Partial<FoundationsState>) => {
    setState((s) => ({ ...s, foundations: { ...s.foundations, ...patch } }));
  }, []);

  const setUseSampleAssets = useCallback((useSampleAssets: boolean) => {
    setState((s) => ({ ...s, useSampleAssets }));
  }, []);

  const setLastPath = useCallback((lastPath: string) => {
    setState((s) => (s.lastPath === lastPath ? s : { ...s, lastPath }));
  }, []);

  const applyEthicsPreset = useCallback((key: EthicsPresetKey) => {
    setState((s) => {
      if (key === "custom") return { ...s, ethicsPreset: "custom" };
      return {
        ...s,
        ethicsPreset: key,
        ethicsRules: cloneRules(ethicsPresets[key]),
      };
    });
  }, []);

  const setBusinessRule = useCallback((id: BusinessFlag, on: boolean) => {
    setState((s) => ({
      ...s,
      ethicsPreset: "custom",
      ethicsRules: {
        ...s.ethicsRules,
        business: { ...s.ethicsRules.business, [id]: on },
      },
    }));
  }, []);

  const setFinancialRule = useCallback((id: keyof EthicsRules["financial"], value: number) => {
    setState((s) => ({
      ...s,
      ethicsPreset: "custom",
      ethicsRules: {
        ...s.ethicsRules,
        financial: { ...s.ethicsRules.financial, [id]: value },
      },
    }));
  }, []);

  const openGuide = useCallback((id: GuideId) => {
    setState((s) => ({ ...s, openGuideId: id }));
  }, []);

  const closeGuide = useCallback(() => {
    setState((s) => ({ ...s, openGuideId: null }));
  }, []);

  const moduleProgress = useCallback(
    (id: ModuleId) => {
      const { done, total } = progressForModule(id, state.completedTasks);
      return { done, total };
    },
    [state.completedTasks]
  );

  const hasProgress = useMemo(() => {
    return (
      state.completedTasks.length > 0 ||
      state.foundations.step > 0 ||
      state.foundations.bankTodos.some(Boolean) ||
      state.foundations.emergencyDone ||
      state.useSampleAssets ||
      state.notRelevant.length > 0
    );
  }, [state]);

  const resumePath = state.lastPath && state.lastPath !== "/" ? state.lastPath : "/plan";

  const value = useMemo(
    () => ({
      ...state,
      setPurpose,
      toggleNotRelevant,
      toggleTask,
      setTaskDone,
      setFoundations,
      setUseSampleAssets,
      setLastPath,
      applyEthicsPreset,
      setBusinessRule,
      setFinancialRule,
      openGuide,
      closeGuide,
      moduleProgress,
      hasProgress,
      resumePath,
    }),
    [
      state,
      setPurpose,
      toggleNotRelevant,
      toggleTask,
      setTaskDone,
      setFoundations,
      setUseSampleAssets,
      setLastPath,
      applyEthicsPreset,
      setBusinessRule,
      setFinancialRule,
      openGuide,
      closeGuide,
      moduleProgress,
      hasProgress,
      resumePath,
    ]
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function usePlan() {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("usePlan must be used within PlanProvider");
  return ctx;
}

export function useModuleTasks(moduleId: ModuleId) {
  const { completedTasks, toggleTask, openGuide } = usePlan();
  const tasks = tasksForModule(moduleId);
  const { done, total } = progressForModule(moduleId, completedTasks);
  return { tasks, done, total, completedTasks, toggleTask, openGuide };
}
