export type PurposeKey = "growth" | "transition" | "income";

export type GuidelineRow = {
  name: string;
  target: string;
  mid: number | null;
  band: number;
};

export type PurposeGuideline = {
  label: string;
  rows: GuidelineRow[];
};

export const guidelines: Record<PurposeKey, PurposeGuideline> = {
  growth: {
    label: "Growth",
    rows: [
      { name: "Stocks", target: "90% ±10%", mid: 90, band: 10 },
      { name: "Fixed Income", target: "No good option", mid: null, band: 0 },
      { name: "Real Estate", target: "5% ±5%", mid: 5, band: 5 },
      { name: "Alternatives", target: "0% ±5%", mid: 0, band: 5 },
      { name: "Cash", target: "0% ±5%", mid: 0, band: 5 },
    ],
  },
  transition: {
    label: "Transition",
    rows: [
      { name: "Stocks", target: "70% ±10%", mid: 70, band: 10 },
      { name: "Fixed Income", target: "No good option", mid: null, band: 0 },
      { name: "Real Estate", target: "20% ±10%", mid: 20, band: 10 },
      { name: "Alternatives", target: "0% ±5%", mid: 0, band: 5 },
      { name: "Cash", target: "5% ±5%", mid: 5, band: 5 },
    ],
  },
  income: {
    label: "Income & stability",
    rows: [
      { name: "Stocks", target: "20% ±10%", mid: 20, band: 10 },
      { name: "Fixed Income", target: "No good option", mid: null, band: 0 },
      { name: "Real Estate", target: "50% ±10%", mid: 50, band: 10 },
      { name: "Alternatives", target: "0% ±5%", mid: 0, band: 5 },
      { name: "Cash", target: "30% ±5%", mid: 30, band: 5 },
    ],
  },
};

export type HoldingClass =
  | "Stocks"
  | "Real Estate"
  | "Cash"
  | "Alternatives"
  | "Fixed Income";

export type Account = {
  id: string;
  name: string;
  assetClass: HoldingClass;
  type: string;
  retirement: boolean;
  balance: number;
};

export const accounts: Account[] = [
  {
    id: "schwab-roth",
    name: "Schwab — Roth IRA",
    assetClass: "Stocks",
    type: "Roth IRA",
    retirement: true,
    balance: 52342,
  },
  {
    id: "fidelity-401k",
    name: "Fidelity",
    assetClass: "Stocks",
    type: "401(k)",
    retirement: true,
    balance: 79235,
  },
  {
    id: "chase",
    name: "Chase Brokerage",
    assetClass: "Stocks",
    type: "Regular",
    retirement: false,
    balance: 109000,
  },
  {
    id: "m1",
    name: "M1",
    assetClass: "Stocks",
    type: "Regular",
    retirement: false,
    balance: 41981,
  },
  {
    id: "cash",
    name: "Cash",
    assetClass: "Cash",
    type: "Regular",
    retirement: false,
    balance: 20000,
  },
  {
    id: "re",
    name: "Real Estate Funds",
    assetClass: "Real Estate",
    type: "Regular",
    retirement: false,
    balance: 35000,
  },
  {
    id: "btc",
    name: "Bitcoin",
    assetClass: "Alternatives",
    type: "Regular",
    retirement: false,
    balance: 5000,
  },
];

export const portfolioTotal = accounts.reduce((s, a) => s + a.balance, 0);

export function classTotals() {
  const map: Record<string, number> = {};
  for (const a of accounts) {
    map[a.assetClass] = (map[a.assetClass] ?? 0) + a.balance;
  }
  return map;
}

export type BandStatus = "ok" | "under" | "over" | "na";

export function statusFor(
  mid: number | null,
  band: number,
  actualPct: number | null
): { key: BandStatus; label: string; lo: number | null; hi: number | null; delta: number | null } {
  if (mid == null || actualPct == null) {
    return { key: "na", label: "n/a", lo: null, hi: null, delta: null };
  }
  const lo = mid - band;
  const hi = mid + band;
  const delta = actualPct - mid;
  if (actualPct < lo) return { key: "under", label: "Under", lo, hi, delta };
  if (actualPct > hi) return { key: "over", label: "Over", lo, hi, delta };
  return { key: "ok", label: "In band", lo, hi, delta };
}
