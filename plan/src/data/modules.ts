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
  href: string;
  /** Labels shown as progress bars on the plan card (map 1:1 to early checklist tasks). */
  barLabels: string[];
};

export const planModules: PlanModule[] = [
  {
    id: "foundations",
    title: "Foundations",
    desc: "Paycheck split, two checking accounts, emergency fund, and debt.",
    href: "/foundations",
    barLabels: ["Paycheck split", "Two checking accounts", "Emergency fund", "Clear debt"],
  },
  {
    id: "investing",
    title: "Investing",
    desc: "Pick Growth, Transition, or Income — then funds and guideline bands.",
    href: "/investing",
    barLabels: ["Purpose", "Start investing", "Core funds", "Compare guidelines"],
  },
  {
    id: "retirement",
    title: "Retirement accounts",
    desc: "Employer match first, then Roth / backdoor paths and halal fund choices.",
    href: "/retirement",
    barLabels: ["Employer match", "Halal 401(k)", "Roth path", "Backdoor Roth"],
  },
  {
    id: "estate",
    title: "Trust & estate",
    desc: "Will / wassiyah, healthcare directive, power of attorney, beneficiaries.",
    href: "/estate",
    barLabels: ["Will / wassiyah", "Healthcare directive", "Power of attorney", "Beneficiaries"],
  },
  {
    id: "education",
    title: "Education for kids",
    desc: "ESA vs custodial vs 529 — pick a vehicle, open it, automate a small amount.",
    href: "/education",
    barLabels: ["Pick a vehicle", "Open & fund", "Automate"],
  },
  {
    id: "home",
    title: "Home",
    desc: "When you’re ready: halal financing options and whether buying fits your plan.",
    href: "/home",
    barLabels: ["Ready vs waiting", "Halal financing", "Fit the payment"],
  },
  {
    id: "giving",
    title: "Giving & zakat",
    desc: "Zakat on accounts, a donor-advised fund, and giving appreciated stock.",
    href: "/giving",
    barLabels: ["Zakat on accounts", "Donor-advised fund", "Donate stock"],
  },
];

export const moduleOrder: ModuleId[] = planModules.map((m) => m.id);
