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

type EthicsPresetKey = "zoya" | "strict" | "custom";

type PlanState = {
  purpose: PurposeKey;
  notRelevant: ModuleId[];
  ethicsPreset: EthicsPresetKey;
  ethicsRules: EthicsRules;
  openGuideId: GuideId | null;
};

type PlanStore = PlanState & {
  setPurpose: (key: PurposeKey) => void;
  toggleNotRelevant: (id: ModuleId) => void;
  applyEthicsPreset: (key: EthicsPresetKey) => void;
  setBusinessRule: (id: BusinessFlag, on: boolean) => void;
  setFinancialRule: (id: keyof EthicsRules["financial"], value: number) => void;
  openGuide: (id: GuideId) => void;
  closeGuide: () => void;
};

const STORAGE_KEY = "muslim-finance-plan-v1";

const defaults: PlanState = {
  purpose: "growth",
  notRelevant: [],
  ethicsPreset: "zoya",
  ethicsRules: cloneRules(ethicsPresets.zoya),
  openGuideId: null,
};

function load(): PlanState {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return defaults;
    const parsed = JSON.parse(raw) as Partial<PlanState>;
    return {
      ...defaults,
      ...parsed,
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
    setState((s) => ({ ...s, purpose }));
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

  const value = useMemo(
    () => ({
      ...state,
      setPurpose,
      toggleNotRelevant,
      applyEthicsPreset,
      setBusinessRule,
      setFinancialRule,
      openGuide,
      closeGuide,
    }),
    [
      state,
      setPurpose,
      toggleNotRelevant,
      applyEthicsPreset,
      setBusinessRule,
      setFinancialRule,
      openGuide,
      closeGuide,
    ]
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function usePlan() {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("usePlan must be used within PlanProvider");
  return ctx;
}
