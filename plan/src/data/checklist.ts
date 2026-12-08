import type { GuideId } from "./guides";
import type { ModuleId } from "./modules";

export type TaskId = string;

export type CheckTask = {
  id: TaskId;
  moduleId: ModuleId;
  title: string;
  do: string;
  /** Guide opened in the drawer */
  guideId?: GuideId;
  /** Optional external action */
  serviceHref?: string;
  serviceLabel?: string;
  /** Extra chip labels (non-links) */
  chips?: string[];
};

/** Checklist items for each plan module — progress is derived from completed IDs in PlanStore. */
export const checklistTasks: CheckTask[] = [
  // Foundations
  {
    id: "foundations:paycheck",
    moduleId: "foundations",
    title: "Decide your paycheck split",
    do: "About two-thirds for living; the rest for giving, saving, and investing.",
    guideId: "paycheck",
  },
  {
    id: "foundations:two-checking",
    moduleId: "foundations",
    title: "Set up two checking accounts",
    do: "Main for bills. Second for give / save / invest — split direct deposit once.",
    guideId: "two-checking",
  },
  {
    id: "foundations:emergency",
    moduleId: "foundations",
    title: "Size an emergency fund (no interest)",
    do: "About three months of expenses in a non-interest checking account.",
    guideId: "emergency",
  },
  {
    id: "foundations:debt",
    moduleId: "foundations",
    title: "Clear interest-bearing debt",
    do: "Pay debt down before heavy investing — keep a tiny auto-invest habit while you do.",
    guideId: "debt",
  },

  // Investing
  {
    id: "investing:purpose",
    moduleId: "investing",
    title: "Pick Growth, Transition, or Income",
    do: "Choose the mix by when you’ll need the money.",
    guideId: "portfolio",
  },
  {
    id: "investing:start",
    moduleId: "investing",
    title: "Start investing the Muslim way",
    do: "Principles first, then a halal fund and automatic monthly contributions.",
    guideId: "start-investing",
  },
  {
    id: "investing:funds",
    moduleId: "investing",
    title: "Choose your core funds",
    do: "Open SPUS and/or Amana where you already invest.",
    guideId: "funds",
  },
  {
    id: "investing:compare",
    moduleId: "investing",
    title: "Compare allocation to guidelines",
    do: "List accounts in Assets and check Growth / Transition / Income bands.",
    guideId: "portfolio",
  },

  // Retirement
  {
    id: "retirement:match",
    moduleId: "retirement",
    title: "Get the full employer match",
    do: "Contribute at least enough for the match — it’s free money.",
    guideId: "halal-401k",
  },
  {
    id: "retirement:halal-funds",
    moduleId: "retirement",
    title: "Pick halal options in your 401(k)",
    do: "Equity-heavy when choices are limited; BrokerageLink at Fidelity when available.",
    guideId: "halal-401k",
  },
  {
    id: "retirement:roth",
    moduleId: "retirement",
    title: "Open a Roth path",
    do: "Roth IRA or Roth 401(k) if you’re earlier in your career; backdoor if over the limit.",
    guideId: "roth",
  },
  {
    id: "retirement:backdoor",
    moduleId: "retirement",
    title: "Know the backdoor Roth steps",
    do: "Traditional IRA → convert to Roth → invest in halal funds.",
    guideId: "backdoor-roth",
  },

  // Estate
  {
    id: "estate:will",
    moduleId: "estate",
    title: "Get a will / wassiyah in place",
    do: "US default inheritance isn’t Islamic inheritance — put a document in place.",
    guideId: "will",
    serviceHref: "https://shariawiz.sjv.io/gOjBaA",
    serviceLabel: "Open ShariaWiz",
    chips: ["ShariaWiz", "MyWassiyah", "Islamic Inheritance templates"],
  },
  {
    id: "estate:healthcare",
    moduleId: "estate",
    title: "Advance healthcare directive",
    do: "Name who speaks for you — and tell them.",
  },
  {
    id: "estate:poa",
    moduleId: "estate",
    title: "Power of attorney",
    do: "Someone who can handle finances if you can’t.",
  },
  {
    id: "estate:beneficiaries",
    moduleId: "estate",
    title: "Update retirement beneficiaries",
    do: "401(k), IRA, brokerage — often overlooked after the will.",
    guideId: "will",
  },

  // Education
  {
    id: "education:vehicle",
    moduleId: "education",
    title: "Pick ESA vs custodial vs 529",
    do: "ESA if you qualify; custodial if over the income limit; most 529s lack halal funds.",
    guideId: "esa",
  },
  {
    id: "education:open",
    moduleId: "education",
    title: "Open the account and pick funds",
    do: "ESA at Saturna with 50/50 Amana Income / Growth, or a custodial brokerage.",
    guideId: "esa-open",
    serviceHref: "https://www.saturna.com/individual/esa/education-savings-accounts",
    serviceLabel: "Open ESA at Saturna",
  },
  {
    id: "education:automate",
    moduleId: "education",
    title: "Automate a small monthly amount",
    do: "Even a small automatic deposit beats waiting for a perfect number.",
    guideId: "custodial",
  },

  // Home
  {
    id: "home:ready",
    moduleId: "home",
    title: "Decide ready vs waiting",
    do: "Emergency fund and debt first. Buying should fit the rest of the plan.",
    guideId: "emergency",
  },
  {
    id: "home:financing",
    moduleId: "home",
    title: "Compare halal financing options",
    do: "Preferred: Neeyah, Ameen Housing. Also UIF, Guidance, Devon.",
    serviceHref: "https://neeyah.com",
    serviceLabel: "Explore Neeyah",
    chips: ["Neeyah", "Ameen Housing", "UIF", "Guidance", "Devon"],
  },
  {
    id: "home:budget",
    moduleId: "home",
    title: "Fit the payment into your split",
    do: "Keep living expenses near two-thirds of take-home after the home payment.",
    guideId: "paycheck",
  },

  // Giving
  {
    id: "giving:zakat",
    moduleId: "giving",
    title: "Calculate zakat on accounts",
    do: "Stocks and 401(k)s aren’t always 2.5% of market value — use a calculator.",
    guideId: "zakat",
    serviceHref: "https://app.zoya.finance/zakat",
    serviceLabel: "Open Zoya zakat",
  },
  {
    id: "giving:daf",
    moduleId: "giving",
    title: "Set up a donor-advised fund",
    do: "Give once, deduct once, grant over time — CharityVest makes stock gifts easy.",
    guideId: "daf",
    serviceHref: "https://charityvest.org",
    serviceLabel: "Open CharityVest",
  },
  {
    id: "giving:stock",
    moduleId: "giving",
    title: "Donate appreciated stock when it fits",
    do: "Deduct full market value and skip capital gains — useful when trimming a winner.",
    guideId: "donate-stock",
  },
];

export function tasksForModule(moduleId: ModuleId): CheckTask[] {
  return checklistTasks.filter((t) => t.moduleId === moduleId);
}

export function progressForModule(moduleId: ModuleId, completed: string[]) {
  const tasks = tasksForModule(moduleId);
  const done = tasks.filter((t) => completed.includes(t.id)).length;
  return { done, total: tasks.length, tasks };
}

export function barFill(done: boolean, partial = false): "full" | "half" | "empty" {
  if (done) return "full";
  if (partial) return "half";
  return "empty";
}
