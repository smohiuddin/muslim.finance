export type BusinessFlag =
  | "alcohol"
  | "gambling"
  | "finance"
  | "adult"
  | "pork"
  | "tobacco"
  | "weapons"
  | "cannabis";

export type BusinessDef = {
  id: BusinessFlag;
  label: string;
  hint: string;
};

export const businessDefs: BusinessDef[] = [
  { id: "alcohol", label: "Alcohol", hint: "Producers, distributors, major retailers" },
  { id: "gambling", label: "Gambling", hint: "Casinos, betting, lottery" },
  { id: "finance", label: "Conventional finance", hint: "Banks, interest lenders, most insurers" },
  { id: "adult", label: "Adult entertainment", hint: "Pornography and related" },
  { id: "pork", label: "Pork / non-halal food", hint: "Primary business in pork products" },
  { id: "tobacco", label: "Tobacco", hint: "Producers and major distributors" },
  { id: "weapons", label: "Weapons / defense", hint: "Defense contractors and weapons makers" },
  { id: "cannabis", label: "Cannabis", hint: "Recreational cannabis businesses" },
];

export type FinancialDef = {
  id: "debt" | "interestInc" | "interestSec";
  label: string;
  min: number;
  max: number;
  step: number;
  unit: string;
};

export const financialDefs: FinancialDef[] = [
  { id: "debt", label: "Debt / market cap", min: 10, max: 40, step: 1, unit: "%" },
  { id: "interestInc", label: "Interest income / revenue", min: 1, max: 10, step: 0.5, unit: "%" },
  { id: "interestSec", label: "Interest securities / assets", min: 10, max: 40, step: 1, unit: "%" },
];

export type EthicsRules = {
  business: Record<BusinessFlag, boolean>;
  financial: { debt: number; interestInc: number; interestSec: number };
};

export const ethicsPresets: Record<"zoya" | "strict", EthicsRules> = {
  zoya: {
    business: {
      alcohol: true,
      gambling: true,
      finance: true,
      adult: true,
      pork: true,
      tobacco: true,
      weapons: false,
      cannabis: true,
    },
    financial: { debt: 33, interestInc: 5, interestSec: 33 },
  },
  strict: {
    business: {
      alcohol: true,
      gambling: true,
      finance: true,
      adult: true,
      pork: true,
      tobacco: true,
      weapons: true,
      cannabis: true,
    },
    financial: { debt: 25, interestInc: 3, interestSec: 25 },
  },
};

export type EthicsHolding = {
  ticker: string;
  name: string;
  dollars: number;
  flags: BusinessFlag[];
  debt: number;
  interestInc: number;
  interestSec: number;
  purify: number;
};

/** Mock equity slice aligned to Assets totals (~$282,558 stocks). */
export const ethicsHoldings: EthicsHolding[] = [
  { ticker: "SPUS", name: "SP Funds S&P 500 Sharia", dollars: 95000, flags: [], debt: 14, interestInc: 0.4, interestSec: 9, purify: 0.002 },
  { ticker: "AMAGX", name: "Amana Growth", dollars: 40000, flags: [], debt: 16, interestInc: 0.6, interestSec: 11, purify: 0.003 },
  { ticker: "AAPL", name: "Apple", dollars: 45000, flags: [], debt: 28, interestInc: 1.1, interestSec: 18, purify: 0.004 },
  { ticker: "MSFT", name: "Microsoft", dollars: 38000, flags: [], debt: 18, interestInc: 0.9, interestSec: 14, purify: 0.003 },
  { ticker: "NVDA", name: "NVIDIA", dollars: 28000, flags: [], debt: 12, interestInc: 0.5, interestSec: 8, purify: 0.002 },
  { ticker: "META", name: "Meta", dollars: 18000, flags: [], debt: 10, interestInc: 0.7, interestSec: 12, purify: 0.003 },
  { ticker: "V", name: "Visa", dollars: 12000, flags: ["finance"], debt: 22, interestInc: 1.5, interestSec: 16, purify: 0.005 },
  { ticker: "BA", name: "Boeing", dollars: 6558, flags: ["weapons"], debt: 45, interestInc: 1.2, interestSec: 15, purify: 0.006 },
];

export const ethicsEquityTotal = ethicsHoldings.reduce((s, h) => s + h.dollars, 0);

export function evaluateHolding(h: EthicsHolding, rules: EthicsRules) {
  const reasons: string[] = [];
  for (const flag of h.flags) {
    if (rules.business[flag]) {
      const def = businessDefs.find((d) => d.id === flag);
      reasons.push(def ? def.label : flag);
    }
  }
  if (h.debt > rules.financial.debt) {
    reasons.push(`Debt ${h.debt}% > ${rules.financial.debt}%`);
  }
  if (h.interestInc > rules.financial.interestInc) {
    reasons.push(`Interest income ${h.interestInc}% > ${rules.financial.interestInc}%`);
  }
  if (h.interestSec > rules.financial.interestSec) {
    reasons.push(`Interest securities ${h.interestSec}% > ${rules.financial.interestSec}%`);
  }
  return { pass: reasons.length === 0, reasons };
}

export function cloneRules(rules: EthicsRules): EthicsRules {
  return {
    business: { ...rules.business },
    financial: { ...rules.financial },
  };
}
