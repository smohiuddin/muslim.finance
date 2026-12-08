export type GuideId =
  | "emergency"
  | "two-checking"
  | "paycheck"
  | "debt"
  | "funds"
  | "portfolio"
  | "start-investing"
  | "spus-amana"
  | "will"
  | "esa"
  | "esa-open"
  | "custodial"
  | "zakat"
  | "daf"
  | "donate-stock"
  | "halal-401k"
  | "roth"
  | "backdoor-roth"
  | "contribution-limits"
  | "budget"
  | "hy-savings";

export type Guide = {
  crumb: string;
  title: string;
  tldr: string;
  body: string;
  href: string;
};

/** Drawer copy + link out to the full muslim.finance guide pages. */
export const guides: Record<GuideId, Guide> = {
  emergency: {
    crumb: "Basics",
    title: "Emergency fund without interest",
    tldr:
      "About three months of expenses, plus anything you’ll need in the next year, in a checking account that doesn’t pay interest. Cash well above that is better invested — idle cash loses 2.5% a year to zakat.",
    body: [
      "<p>An emergency fund stops a car repair or a lost job from turning into debt. For Muslims the question is where to keep it, since most high-yield savings pay interest.</p>",
      "<h2>How much</h2>",
      "<ul><li><b>About three months of expenses</b> to start.</li><li><b>Plus anything you’ll need within 12 months</b> — tuition, a wedding, a down payment.</li></ul>",
      "<h2>Where to keep it</h2>",
      "<p>A plain checking account that doesn’t pay interest. With two checking accounts, the emergency fund lives in the second account.</p>",
    ].join(""),
    href: "/guides/emergency-fund-without-interest.html",
  },
  "two-checking": {
    crumb: "Basics",
    title: "Two checking accounts",
    tldr:
      "Split your paycheck: about two-thirds to an account that pays every bill, the rest to a second account you don’t spend from. From the second you give, save, and invest.",
    body: [
      "<h2>How it works</h2>",
      "<ol><li><b>Work out your monthly budget.</b></li><li><b>Open a second checking account.</b> Same bank is fine.</li><li><b>Split your direct deposit.</b></li><li><b>Pay everything from the main account.</b></li></ol>",
    ].join(""),
    href: "/guides/two-checking-accounts.html",
  },
  paycheck: {
    crumb: "Basics",
    title: "How to split your paycheck",
    tldr:
      "About two-thirds of take-home toward living expenses; the last third split evenly — about 11% giving, 11% investing, 11% savings. If you can’t afford that yet, keep the order and shrink the numbers.",
    body: [
      "<h2>The split (after taxes)</h2>",
      '<div class="table-scroll"><table><tr><th>Share</th><th>Goes to</th></tr><tr><td>⅔</td><td>Living expenses</td></tr><tr><td>11%</td><td>Giving</td></tr><tr><td>11%</td><td>Investing</td></tr><tr><td>11%</td><td>Saving</td></tr></table></div>',
      "<p>Giving first in the third. Automating it means you give every month without deciding to.</p>",
    ].join(""),
    href: "/guides/split-your-paycheck.html",
  },
  debt: {
    crumb: "Basics",
    title: "Pay off debt before investing",
    tldr:
      "Pay off debt before you invest: that’s step three of the six. While you’re paying it down, keep a tiny automatic investment, even $10 a month, so the habit is there when the debt is gone.",
    body: [
      "<p>Interest-based debt works against you every month, and the riba you’re paying is something we want out of your life. Get rid of it first.</p>",
      "<h2>Keep the habit alive</h2>",
      "<p>While you pay debt down, keep a small automatic investment so the muscle is there when you’re free to invest more.</p>",
    ].join(""),
    href: "/guides/pay-off-debt-before-investing.html",
  },
  budget: {
    crumb: "Basics",
    title: "Budgeting the Islamic way",
    tldr:
      "Believers spend neither extravagantly nor stingily (Quran 25:67). Automate giving, saving, and investing first, then spend what’s left without guilt.",
    body: "<p>Automate the important thirds first. What’s left is for living — with room to be ambitious and content at the same time.</p>",
    href: "/guides/budgeting-golden-mean.html",
  },
  "hy-savings": {
    crumb: "Basics",
    title: "Halal alternatives to high-yield savings",
    tldr:
      "A high-yield savings account pays interest for lending to a bank. Keep emergency and near-term cash in a regular account; invest for long-term goals.",
    body: "<p>There isn’t a true halal high-yield savings product yet. Checking for the buffer; investing for the rest.</p>",
    href: "/guides/halal-high-yield-savings-account.html",
  },
  funds: {
    crumb: "Investing",
    title: "Halal funds",
    tldr:
      "SPUS for a screened large-cap index. Amana Growth and Amana Income alongside it. Most money in funds, not individual stocks.",
    body: [
      "<h2>SPUS</h2><p>Shariah-screened fund of large US companies. Sh. Umer’s primary recommendation.</p>",
      "<h2>Amana Growth &amp; Income</h2><p>AMAGX leans aggressive (often tech). AMANX holds more stable, dividend-paying companies.</p>",
    ].join(""),
    href: "/guides/halal-funds-we-recommend.html",
  },
  "spus-amana": {
    crumb: "Investing",
    title: "SPUS vs the Amana funds",
    tldr:
      "SPUS is a screened index of large US companies. Amana Growth is managed and tech-leaning; Amana Income holds stable dividend payers. You don’t have to pick only one.",
    body: "<p>Use SPUS as a core index sleeve. Add Amana when you want active management or a growth/income tilt.</p>",
    href: "/guides/spus-vs-amana.html",
  },
  portfolio: {
    crumb: "Investing",
    title: "Halal portfolio setup",
    tldr:
      "Decide your mix once based on when you’ll need the money: about 90% stocks if it’s 20+ years away, less as the date gets closer. Recalibrate two to four times a year.",
    body: [
      "<h2>Pick your mix by purpose</h2>",
      '<div class="table-scroll"><table>',
      "<tr><th></th><th>Growth</th><th>Transition</th><th>Income</th></tr>",
      "<tr><td>Stocks</td><td>90% ± 10%</td><td>70% ± 10%</td><td>20% ± 10%</td></tr>",
      "<tr><td>Real estate</td><td>5% ± 5%</td><td>20% ± 10%</td><td>50% ± 10%</td></tr>",
      "<tr><td>Cash</td><td>0% ± 5%</td><td>5% ± 5%</td><td>30% ± 5%</td></tr>",
      "</table></div>",
      "<p>No fixed-income option that works for Muslims yet — bonds are interest.</p>",
    ].join(""),
    href: "/guides/halal-portfolio-in-10-minutes.html",
  },
  "start-investing": {
    crumb: "Investing",
    title: "How to start investing as a Muslim",
    tldr:
      "Pick a halal fund, invest a fixed amount every month, and hold it for decades. Avoid pure interest. You can start with $10 to $100.",
    body: [
      "<ol><li>Decide your principles.</li><li>Get basics in place (budget, emergency fund, debt).</li>",
      "<li>Pick a halal fund (SPUS / Amana).</li><li>Automate monthly contributions.</li><li>Hold for decades.</li></ol>",
    ].join(""),
    href: "/guides/how-to-start-investing-muslim.html",
  },
  will: {
    crumb: "Family",
    title: "Will / wassiyah",
    tldr:
      "Without a will, state law decides who gets what — and it won’t follow Islamic inheritance. A will lets you follow Islamic shares, name guardians, and make a bequest to charity.",
    body: [
      "<h2>Options in the US</h2>",
      "<ul><li>ShariaWiz — Islamic wills online</li><li>Islamic Inheritance — free will templates</li><li>MyWassiyah — Islamic wills and estate plans</li></ul>",
      "<p>Also align beneficiary forms on retirement accounts — those pass outside the will.</p>",
    ].join(""),
    href: "/guides/why-muslims-need-a-will.html",
  },
  esa: {
    crumb: "Family",
    title: "ESA vs 529 vs custodial",
    tldr:
      "If income is under the limit, open a Coverdell ESA and invest 50/50 in Amana Income and Amana Growth. Above the limit, use a custodial account. Most 529 plans don’t have good halal options.",
    body: [
      "<ol><li>Under the income limit → ESA with Saturna, 50/50 Amana.</li>",
      "<li>Over the limit → custodial account.</li></ol>",
      "<p>Either way, set automatic monthly contributions once open.</p>",
    ].join(""),
    href: "/guides/esa-vs-529-vs-custodial.html",
  },
  "esa-open": {
    crumb: "Family",
    title: "Open an ESA with Saturna",
    tldr:
      "Open a Coverdell ESA at Saturna, split it 50/50 between Amana Income (AMANX) and Amana Growth (AMAGX), and set up an automatic monthly deposit.",
    body: "<p>Eligibility phases out at higher incomes. Contributions are limited to $2,000 a year per child. Automate once the account is open.</p>",
    href: "/guides/open-esa-saturna.html",
  },
  custodial: {
    crumb: "Family",
    title: "Custodial account vs savings",
    tldr:
      "$100 a month for 18 years is $21,600 earning nothing. The same $100 in a halal stock fund at ~8% becomes roughly $48,000. A custodial brokerage is how you do that in your child’s name.",
    body: "<p>Use a custodial (UTMA/UGMA) when an ESA isn’t available. Invest in the same halal funds you use elsewhere and automate.</p>",
    href: "/guides/custodial-account-vs-savings-account.html",
  },
  zakat: {
    crumb: "Giving",
    title: "Zakat on stocks and 401(k)s",
    tldr:
      "For long-term investors, zakat on a stock or fund isn’t 2.5% of full market value — you pay on your share of the company’s idle wealth. A 401(k) is treated like other stocks. Use a calculator.",
    body: [
      "<p>Rough portfolio-session estimate: ~0.3% of a stock fund’s value per year vs 2.5% on cash. Your number depends on holdings.</p>",
      "<ul><li>Zoya’s free zakat calculator</li><li>See My Zakat for the rest of your wealth</li></ul>",
    ].join(""),
    href: "/guides/zakat-on-stocks-and-401k.html",
  },
  daf: {
    crumb: "Giving",
    title: "Donor-advised funds for Muslims",
    tldr:
      "A donor-advised fund lets you give once, take the tax deduction, and send grants to charities over time. It makes giving consistent and makes donating stock easy. We recommend CharityVest.",
    body: "<ol><li>Give cash or stock to the fund (deduction that year).</li><li>Recommend grants to charities over time.</li></ol>",
    href: "/guides/donor-advised-funds-muslims.html",
  },
  "donate-stock": {
    crumb: "Giving",
    title: "Donate stock instead of cash",
    tldr:
      "If you give shares you’ve held more than a year instead of selling and giving cash, you can deduct full market value and skip capital gains tax.",
    body: "<p>Also a clean way to trim a position that’s grown too large relative to your target mix.</p>",
    href: "/guides/donate-stock-instead-of-cash.html",
  },
  "halal-401k": {
    crumb: "Retirement",
    title: "How to make your 401(k) halal",
    tldr:
      "Always contribute enough to get your employer’s full match. If the plan only offers a handful of Vanguard funds, pick the most tech-heavy, stock-based one. At Fidelity, BrokerageLink may let you buy halal funds directly.",
    body: [
      "<h2>First: get the match</h2>",
      "<p>Typically 2–5% of pay. Contribute at least enough to get all of it.</p>",
      "<h2>Limited menu</h2>",
      "<p>Prefer equity-heavy funds. Avoid bond and target-date funds that hold bonds.</p>",
    ].join(""),
    href: "/guides/halal-401k-vanguard-fidelity.html",
  },
  roth: {
    crumb: "Retirement",
    title: "A Roth IRA in your 20s",
    tldr:
      "With a Roth, you pay tax now and withdrawals in retirement are tax-free. That suits young professionals who will likely earn more later. Fill it with halal funds and automate.",
    body: "<p>Prefer Roth early in your career when your bracket is lower. Invest the account in the same core halal funds.</p>",
    href: "/guides/roth-ira-in-your-20s.html",
  },
  "backdoor-roth": {
    crumb: "Retirement",
    title: "Backdoor Roth IRA",
    tldr:
      "If income is above the Roth IRA limit, contribute to a Traditional IRA and convert to a Roth right away. Then invest in halal funds. If you already have pre-tax IRA money, talk to a tax professional first.",
    body: "<ol><li>Contribute to a Traditional IRA.</li><li>Convert to Roth promptly.</li><li>Invest in SPUS / Amana.</li></ol>",
    href: "/guides/backdoor-roth-ira.html",
  },
  "contribution-limits": {
    crumb: "Retirement",
    title: "401(k) and IRA contribution limits",
    tldr:
      "Know this year’s 401(k) and IRA caps, catch-up amounts if you’re 50+, and Roth income phase-outs.",
    body: "<p>Limits change most years. Check the full guide for the current numbers before you plan contributions.</p>",
    href: "/guides/retirement-contribution-limits.html",
  },
};

export const guideGroups: { title: string; items: GuideId[] }[] = [
  {
    title: "Basics",
    items: ["paycheck", "two-checking", "emergency", "debt", "budget", "hy-savings"],
  },
  {
    title: "Investing",
    items: ["start-investing", "funds", "spus-amana", "portfolio"],
  },
  {
    title: "Retirement",
    items: ["halal-401k", "roth", "backdoor-roth", "contribution-limits"],
  },
  {
    title: "Family",
    items: ["will", "esa", "esa-open", "custodial"],
  },
  {
    title: "Giving",
    items: ["zakat", "daf", "donate-stock"],
  },
];
