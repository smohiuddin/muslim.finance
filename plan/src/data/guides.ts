export type GuideId =
  | "emergency"
  | "two-checking"
  | "paycheck"
  | "funds"
  | "portfolio"
  | "start-investing"
  | "will"
  | "esa"
  | "zakat";

export type Guide = {
  crumb: string;
  title: string;
  tldr: string;
  body: string;
  href: string;
};

export const guides: Record<GuideId, Guide> = {
    emergency: {
      crumb: "Basics",
      title: "Emergency fund without interest",
      tldr: "About three months of expenses, plus anything you’ll need in the next year, in a checking account that doesn’t pay interest. Cash well above that is better invested — idle cash loses 2.5% a year to zakat.",
      body: [
        "<p>An emergency fund stops a car repair or a lost job from turning into debt. For Muslims the question is where to keep it, since most high-yield savings pay interest.</p>",
        "<h2>How much</h2>",
        "<ul><li><b>About three months of expenses</b> to start. Three, six, or nine months are all common.</li><li><b>Plus anything you’ll need within 12 months</b> — tuition, a wedding, a down payment. Money you need this year shouldn’t be in the stock market.</li></ul>",
        "<h2>Where to keep it</h2>",
        "<p>A plain checking account that doesn’t pay interest. With two checking accounts, the emergency fund lives in the second account — borrow from it and pay it back when something comes up.</p>",
        "<h2>Don’t keep too much</h2>",
        "<p>Cash sitting unused isn’t working. What’s above roughly six to twelve months is usually better invested. Zakat is 2.5% on idle cash every year.</p>",
      ].join(""),
      href: "/guides/emergency-fund-without-interest.html",
    },
    "two-checking": {
      crumb: "Basics",
      title: "Two checking accounts",
      tldr: "Split your paycheck: about two-thirds to an account that pays every bill, the rest to a second account you don’t spend from. From the second you give, save, and invest.",
      body: [
        "<h2>How it works</h2>",
        "<ol><li><b>Work out your monthly budget.</b> Rent or home payment, car, utilities, groceries, other regular bills — then add about 10% buffer.</li><li><b>Open a second checking account.</b> Same bank is fine. It doesn’t need to earn anything.</li><li><b>Split your direct deposit.</b> Send the budget amount to the main account and the rest to the second.</li><li><b>Pay everything from the main account.</b></li><li><b>Big expense or emergency?</b> Borrow from the second account and pay it back.</li></ol>",
        "<h2>Example</h2>",
        '<div class="table-scroll"><table><tr><th>Account</th><th>Each month</th><th>Used for</th></tr><tr><td>Main</td><td>$3,000</td><td>Bills and day-to-day</td></tr><tr><td>Second</td><td>$1,000</td><td>Giving, savings, investing</td></tr></table></div>',
        "<p>Example assumes ~$4,000 take-home after taxes and 401(k).</p>",
        "<h2>What to do with the second account</h2>",
        "<ul><li><b>Giving</b> — about 11% of income.</li><li><b>Savings</b> — emergency fund of about three months first, plus near-term needs.</li><li><b>Investing</b> — a fixed amount every month into a halal fund.</li></ul>",
      ].join(""),
      href: "/guides/two-checking-accounts.html",
    },
    paycheck: {
      crumb: "Basics",
      title: "How to split your paycheck",
      tldr: "About two-thirds of take-home toward living expenses; the last third split evenly — about 11% giving, 11% investing, 11% savings. If you can’t afford that yet, keep the order and shrink the numbers.",
      body: [
        "<h2>The split (after taxes)</h2>",
        '<div class="table-scroll"><table><tr><th>Share</th><th>Goes to</th></tr><tr><td>⅔</td><td>Living expenses</td></tr><tr><td>11%</td><td>Giving (zakat and sadaqah)</td></tr><tr><td>11%</td><td>Investing</td></tr><tr><td>11%</td><td>Saving</td></tr></table></div>',
        "<h2>Giving first in the third</h2>",
        "<p>Giving is a pillar, not what’s left over. Automating it means you give every month without deciding to.</p>",
        "<h2>Saving vs investing</h2>",
        "<p>Savings are for short-term goals: emergency fund, a car, Hajj. Investing is for long-term ones: home down payment, retirement. Keep them separate so a market drop never touches money you need this year.</p>",
        "<h2>If the numbers don’t work yet</h2>",
        "<p>These are post-tax, and only if you can afford them. If living takes more than two-thirds, keep the same order (give, save, invest) and start smaller.</p>",
        "<h2>Make it automatic</h2>",
        "<p>Two checking accounts: expenses get two-thirds of each paycheck; the second account gets the rest. Giving, saving, and investing run from there.</p>",
      ].join(""),
      href: "/guides/split-your-paycheck.html",
    },
    funds: {
      crumb: "Investing",
      title: "Halal funds",
      tldr: "SPUS for a screened large-cap index. Amana Growth and Amana Income alongside it. Most money in funds, not individual stocks.",
      body: [
        "<p>A halal fund starts from a normal list of companies and removes ones that don’t qualify — prohibited industries and companies with too much debt.</p>",
        "<h2>SPUS</h2>",
        "<p>Shariah-screened fund of large US companies. Sh. Umer’s primary recommendation.</p>",
        "<h2>Amana Growth (AMAGX) and Amana Income (AMANX)</h2>",
        "<p>Amana Growth leans more aggressive (often tech). Amana Income holds more stable, dividend-paying companies. Also a common 50/50 split for a kids’ ESA.</p>",
        "<h2>How to start</h2>",
        "<ul><li>Open the funds at a broker you already use.</li><li>Set automatic monthly contributions.</li><li>In a limited 401(k), pick the most stock-heavy option; Fidelity may allow BrokerageLink for these funds.</li></ul>",
      ].join(""),
      href: "/guides/halal-funds-we-recommend.html",
    },
    portfolio: {
      crumb: "Investing",
      title: "Halal portfolio setup",
      tldr: "Decide your mix once based on when you’ll need the money: about 90% stocks if it’s 20+ years away, less as the date gets closer. Recalibrate two to four times a year.",
      body: [
        "<p>Keep a strategic allocation and recalibrate a few times a year. That’s most of the work.</p>",
        "<h2>1. Pick your mix by purpose</h2>",
        '<div class="table-scroll"><table>',
        "<tr><th></th><th>Growth</th><th>Transition</th><th>Income &amp; stability</th></tr>",
        "<tr><td>Stocks</td><td>90% ± 10%</td><td>70% ± 10%</td><td>20% ± 10%</td></tr>",
        '<tr><td>Fixed income</td><td colspan="3"><em>No good option available</em></td></tr>',
        "<tr><td>Real estate</td><td>5% ± 5%</td><td>20% ± 10%</td><td>50% ± 10%</td></tr>",
        "<tr><td>Alternatives</td><td>0% ± 5%</td><td>0% ± 5%</td><td>0% ± 5%</td></tr>",
        "<tr><td>Cash</td><td>0% ± 5%</td><td>5% ± 5%</td><td>30% ± 5%</td></tr>",
        "</table></div>",
        "<p>No fixed-income option that works for Muslims yet — bonds are interest.</p>",
        "<h2>2. List what you have</h2>",
        "<p>Add every account: 401(k), IRA, brokerage, cash, real estate. See your total, your mix, and how much sits outside retirement accounts.</p>",
        "<h2>3. Fix gaps with new money</h2>",
        "<p>If you’re short on stocks, point monthly contributions there until you’re back in range. Usually easier than selling.</p>",
        "<h2>4. Recalibrate two to four times a year</h2>",
        "<p>Not every day. The ± ranges exist so normal market moves don’t force you to act.</p>",
        "<h2>Funds</h2>",
        "<p>Stocks: SPUS or the Amana funds. Real estate: rentals or debt-free models. Keep most money in funds, not individual stocks.</p>",
      ].join(""),
      href: "/guides/halal-portfolio-in-10-minutes.html",
    },
    "start-investing": {
      crumb: "Investing",
      title: "How to start investing as a Muslim",
      tldr: "Pick a halal fund, invest a fixed amount every month, and hold it for decades. Avoid pure interest (savings accounts, CDs, bonds, treasuries). You can start with $10 to $100.",
      body: [
        "<h2>1. Decide your principles</h2>",
        "<p>Keep it simple, stick to what you know, think long term. Avoid investments that are entirely riba: savings accounts, CDs, bonds, T-bills, treasuries. Invest in businesses instead, after screening out ones that don’t qualify.</p>",
        "<h2>2. Get your basics in place</h2>",
        "<p>Budget, emergency fund, and no interest-based debt first. Don’t invest money you’ll need in the next year.</p>",
        "<h2>3. Pick a halal fund</h2>",
        "<p>Funds, not individual stocks. SPUS is Sh. Umer’s primary pick; Amana Growth (AMAGX) and Amana Income (AMANX) sit alongside it.</p>",
        "<h2>4. Automate it</h2>",
        "<p>Set an automatic monthly contribution — even $10 to $100 — and raise it as income grows.</p>",
        "<h2>5. Hold for decades</h2>",
        "<p>Simple, automatic, long term. Markets will drop at some point; that’s expected.</p>",
      ].join(""),
      href: "/guides/how-to-start-investing-muslim.html",
    },
    will: {
      crumb: "Family",
      title: "Will / wassiyah",
      tldr: "Without a will, state law decides who gets what — and it won’t follow Islamic inheritance. A will lets you follow Islamic shares, name guardians, and make a bequest to charity.",
      body: [
        "<h2>What happens without one</h2>",
        "<p>Intestacy laws decide who inherits. Those rules weren’t written for Islamic inheritance, so shares can differ a lot from what the Shariah sets out.</p>",
        "<h2>What a will lets you do</h2>",
        "<ul><li>Follow Islamic inheritance for how the estate is divided.</li><li>Name guardians for minor children.</li><li>Leave a bequest to charity or others who aren’t heirs.</li><li>Make probate easier on your family.</li></ul>",
        "<h2>Options in the US</h2>",
        "<ul><li>ShariaWiz — Islamic wills online</li><li>Islamic Inheritance — free will templates</li><li>MyWassiyah — Islamic wills and estate plans</li></ul>",
        "<h2>Beneficiary forms</h2>",
        "<p>Retirement accounts and some other accounts pass by the beneficiary named with the provider, not by the will. Align those when you write the will.</p>",
      ].join(""),
      href: "/guides/why-muslims-need-a-will.html",
    },
    esa: {
      crumb: "Family",
      title: "ESA vs 529 vs custodial",
      tldr: "If income is under the limit, open a Coverdell ESA and invest 50/50 in Amana Income and Amana Growth. Above the limit, use a custodial account. Most 529 plans don’t have good halal options.",
      body: [
        '<div class="table-scroll"><table>',
        "<tr><th></th><th>ESA</th><th>529</th><th>Custodial</th></tr>",
        "<tr><td>Tax</td><td>Tax-free for education</td><td>Tax-free; some state deductions</td><td>Little special benefit</td></tr>",
        "<tr><td>Yearly limit</td><td>$2,000 / child</td><td>Very high</td><td>None</td></tr>",
        "<tr><td>Income limit</td><td>Yes</td><td>No</td><td>No</td></tr>",
        "<tr><td>Halal options</td><td>Yes (e.g. Amana at Saturna)</td><td>Usually limited</td><td>Any investment</td></tr>",
        "<tr><td>Control</td><td>You</td><td>You</td><td>Child at 18 or 21</td></tr>",
        "</table></div>",
        "<h2>Coverdell ESA</h2>",
        "<p>Best first stop if you qualify. Open with Saturna, split 50/50 Amana Income / Amana Growth, automate monthly contributions. Eligibility phases out at higher incomes; funds generally used by age 30.</p>",
        "<h2>529</h2>",
        "<p>High limits and real tax breaks, but the investment menu is set by the state and few include a Shariah-compliant fund.</p>",
        "<h2>Custodial (UTMA/UGMA)</h2>",
        "<p>No income or contribution limit; money can be used for anything that benefits the child. Trade-offs: weaker tax treatment, heavier financial-aid impact, and the child takes control at majority.</p>",
        "<h2>What to do</h2>",
        "<ol><li>Under the income limit → ESA with Saturna, 50/50 Amana.</li><li>Over the limit → custodial account.</li></ol>",
        "<p>Either way, set automatic monthly contributions once open.</p>",
      ].join(""),
      href: "/guides/esa-vs-529-vs-custodial.html",
    },
    zakat: {
      crumb: "Giving",
      title: "Zakat on stocks and 401(k)s",
      tldr: "For long-term investors, zakat on a stock or fund isn’t 2.5% of full market value — you pay on your share of the company’s idle wealth (cash, receivables, inventory). A 401(k) is treated like other stocks. Use a calculator.",
      body: [
        "<h2>Basics</h2>",
        "<ul><li><b>Rate:</b> 2.5% a year.</li><li><b>On what:</b> idle wealth — not your home, car, furniture, or clothes.</li><li><b>When:</b> once a year on your zakat due date.</li><li><b>Debts:</b> subtract what’s due in the next 30 days, not the whole mortgage.</li></ul>",
        "<h2>Stocks, ETFs, mutual funds</h2>",
        "<p>As a long-term investor you pay on your share of each company’s cash, receivables, and inventory — not full market value. Rough portfolio-session estimate: ~0.3% of a stock fund’s value per year vs 2.5% on cash. Your number depends on holdings.</p>",
        "<p>If you trade (buying to sell soon), shares are more like merchandise — 2.5% on full value.</p>",
        "<h2>401(k), IRA, retirement</h2>",
        "<p>Treated like stocks. Due every year, not only at retirement. Unvested amounts owe nothing. You can pay from other money.</p>",
        "<h2>Calculate it</h2>",
        "<ul><li>Zoya’s free zakat calculator — enter holdings or upload a CSV; mark long-term vs short-term.</li><li>See My Zakat — for the rest of your wealth.</li></ul>",
      ].join(""),
      href: "/guides/zakat-on-stocks-and-401k.html",
    },
  } as Record<GuideId, Guide>;

export const guideGroups: { title: string; items: GuideId[] }[] = [
  { title: "Basics", items: ["paycheck", "two-checking", "emergency"] },
  { title: "Investing", items: ["start-investing", "funds", "portfolio"] },
  { title: "Family", items: ["will", "esa", "zakat"] },
];
