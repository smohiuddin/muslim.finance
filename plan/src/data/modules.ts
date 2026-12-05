export type ModuleId =
  | "foundations"
  | "investing"
  | "retirement"
  | "estate"
  | "education"
  | "home"
  | "giving";

export type PlanModule = {
  id: ModuleId;
  title: string;
  desc: string;
  done: number;
  total: number;
  href?: string;
  cta: string;
  bars: { label: string; fill: "full" | "half" | "empty" }[];
};

export const planModules: PlanModule[] = [
  {
    id: "foundations",
    title: "Foundations",
    desc: "Paycheck split, emergency fund, two checking accounts.",
    done: 3,
    total: 3,
    href: "/foundations",
    cta: "Continue checklist",
    bars: [
      { label: "Paycheck split", fill: "full" },
      { label: "Emergency fund", fill: "full" },
      { label: "Two checking accounts", fill: "full" },
    ],
  },
  {
    id: "investing",
    title: "Investing",
    desc: "Pick Growth, Transition, or Income — then compare your allocation to the guidelines.",
    done: 2,
    total: 4,
    href: "/investing",
    cta: "Continue",
    bars: [
      { label: "Purpose: Growth", fill: "half" },
      { label: "Halal portfolio setup", fill: "half" },
      { label: "Compare to guidelines", fill: "empty" },
    ],
  },
  {
    id: "retirement",
    title: "Retirement accounts",
    desc: "Employer match first, then Roth / backdoor paths and halal fund choices.",
    done: 1,
    total: 3,
    cta: "Go to tasks",
    bars: [
      { label: "Employer match", fill: "full" },
      { label: "Roth / backdoor path", fill: "empty" },
      { label: "Halal fund choices", fill: "empty" },
    ],
  },
  {
    id: "estate",
    title: "Trust & estate",
    desc: "Will / wassiyah, healthcare directive, power of attorney.",
    done: 1,
    total: 7,
    href: "/estate",
    cta: "Start module",
    bars: [
      { label: "Will / wassiyah", fill: "empty" },
      { label: "Healthcare directive", fill: "empty" },
      { label: "Beneficiaries", fill: "empty" },
    ],
  },
  {
    id: "education",
    title: "Education for kids",
    desc: "ESA vs custodial vs 529 — pick a vehicle, open it, automate a small amount.",
    done: 0,
    total: 4,
    cta: "Start module",
    bars: [
      { label: "ESA vs custodial", fill: "empty" },
      { label: "Open & automate", fill: "empty" },
    ],
  },
  {
    id: "home",
    title: "Home",
    desc: "When you’re ready: halal financing options and whether buying fits your plan.",
    done: 0,
    total: 3,
    cta: "Start module",
    bars: [
      { label: "Halal financing", fill: "empty" },
      { label: "Ready vs waiting", fill: "empty" },
    ],
  },
  {
    id: "giving",
    title: "Giving & zakat",
    desc: "Zakat on accounts and ongoing charity.",
    done: 2,
    total: 3,
    cta: "Continue",
    bars: [
      { label: "Zakat on accounts", fill: "half" },
      { label: "Donor-advised fund", fill: "empty" },
    ],
  },
];
