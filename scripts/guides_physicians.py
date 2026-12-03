"""Physician guides from Safeer's "Financial Peace for Physicians" deck
(Halal Personal Finance Series). Imported by build-guides.py.

Source: [FPP] Safeer, Financial Peace for Physicians (Neeyah / muslim.finance).
Recommend only what that deck and existing Safeer / Sh. Umer writing already say.
"""

GUIDES_PHYSICIANS = [
# ------------------------------------------------------------------ hub
dict(
slug="financial-peace-for-physicians",
title="Financial peace for physicians: residency to attending",
h1="Financial peace for physicians",
desc="A values-driven money system for doctors: the residency-to-attending income jump, why a system beats tracking every dollar, how to split your paycheck, and where to put the rest.",
section="basics", section_name="Basics",
short="The jump from residency to attending is sudden. Build a simple automatic system before the raise hits: two-thirds for living expenses, and the last third split between giving, investing and saving. Keep it simple, automatic and long-term.",
related=["physician-money-mistakes","roth-ira-for-resident-physicians","retirement-accounts-for-physicians","split-your-paycheck"],
body="""
<p>You spent almost a decade getting here. Don't spend your 7-off working for your money. Let it work for you.</p>
<p>Physicians face a path almost no other career does: years of school and residency on a low flat income, then a sharp step up to attending pay. That cliff is a gift if you have a system ready, and a trap if you don't.</p>

<h2>Money is a responsibility, not an outcome</h2>
<p>Most conversations about money focus on tracking dollars. I'd rather you create a system. Managing money well is a lot like a good productivity system: you keep track of everything without making it your full-time job, you set goals, you automate the manual work, and you save your attention for the big picture.</p>

<h2>The golden mean</h2>
<p>The Quran describes people who, when they spend, are neither excessive nor stingy, but moderate between the two (25:67). That's the frame: not maximizing net worth, and not living below your means forever. A balance between stingy and lavish, so money works for you instead of the other way around. See <a href="/guides/budgeting-golden-mean">budgeting the Islamic way</a>.</p>

<h2>Starting out: how to split the paycheck</h2>
<div class="box">
  <h3>When you're getting started</h3>
  <div class="table-scroll"><table>
    <tr><th>Share</th><th>Goes to</th></tr>
    <tr><td class="num">⅔</td><td>Living expenses: needs and wants</td></tr>
    <tr><td class="num">11%</td><td>Giving: zakat and sadaqah</td></tr>
    <tr><td class="num">11%</td><td>Investing</td></tr>
    <tr><td class="num">11%</td><td>Saving</td></tr>
  </table></div>
</div>
<p>Automate it with two accounts: an expenses account that gets about two-thirds of take-home pay, and a future / purpose account that gets the rest for automatic giving, investing and saving. <a href="/guides/split-your-paycheck">How to split your paycheck</a> and <a href="/guides/two-checking-accounts">the two-account setup</a>.</p>

<h2>As you get stable</h2>
<p>When income is steady and the emergency fund is built, living expenses and short-term savings can shrink as a share of the pie, and giving and investing can rise. The order stays the same. The percentages move.</p>

<h2>Investing: simple, automatic, long-term</h2>
<p>The best investing strategy is one you can stick with. Active investors historically perform worse than passive ones, including many professional managers. Prefer a few <a href="/guides/halal-funds-we-recommend">halal funds</a>, automatic contributions, and a strategic mix by time horizon. <a href="/guides/halal-portfolio-in-10-minutes">Build the allocation in 10 minutes</a>.</p>
<div class="box">
  <h3>Growth → transition → income</h3>
  <div class="table-scroll"><table class="wide">
    <tr><th></th><th>Growth</th><th>Transition</th><th>Income &amp; stability</th></tr>
    <tr><td>Stocks</td><td class="num">90% ± 10%</td><td class="num">70% ± 10%</td><td class="num">20% ± 10%</td></tr>
    <tr><td>Real estate</td><td class="num">5% ± 5%</td><td class="num">20% ± 10%</td><td class="num">50% ± 10%</td></tr>
    <tr><td>Alternatives (gold, crypto)</td><td class="num">0% ± 5%</td><td class="num">0% ± 5%</td><td class="num">0% ± 5%</td></tr>
    <tr><td>Cash</td><td class="num">0% ± 5%</td><td class="num">5% ± 5%</td><td class="num">30% ± 5%</td></tr>
  </table></div>
  <p class="byline" style="margin:0">There's no good fixed-income option for Muslims yet, since bonds are interest. Stocks: SPUS or the Amana funds. Real estate: rentals or debt-free models like <a href="https://neeyah.com" target="_blank" rel="noopener">Neeyah</a>.</p>
</div>
<p>Don't invest in something you don't understand. Know what you know, and know what you don't.</p>

<h2>Physician-specific next steps</h2>
<ul>
  <li><a href="/guides/physician-money-mistakes">Common money mistakes I hear from doctors</a></li>
  <li><a href="/guides/roth-ira-for-resident-physicians">Roth IRA while you're still in residency</a></li>
  <li><a href="/guides/retirement-accounts-for-physicians">Retirement account optimizations for physicians</a></li>
</ul>
""",
),

# ------------------------------------------------------------------ mistakes
dict(
slug="physician-money-mistakes",
title="Physician money mistakes: what not to chase after attending",
h1="Money mistakes I hear from doctor friends and cousins",
desc="After the jump to attending pay, doctors often chase private stock, hand everything to an advisor, flip houses, or open an LLC for write-offs. What to do instead.",
section="basics", section_name="Basics",
short="The raise after residency makes a lot of shiny ideas look urgent: private stock, a full-service advisor, flipping houses, Airbnb losses, an LLC for write-offs. Build a boring automatic system first. Almost nothing else matters until that runs.",
related=["financial-peace-for-physicians","sticking-with-a-strategy","how-to-start-investing-muslim","split-your-paycheck"],
body="""
<p>When friends and cousins in medicine text me about money, the ideas tend to cluster. Here's what I keep hearing, and why I'd rather they wait.</p>

<ul>
  <li><b>"Should I buy SpaceX stock?"</b> / <b>"How do I invest in OpenAI?"</b> Private and hot names feel like the reward for finally earning attending pay. If you don't understand the business, the round, the liquidity, or how it fits a long-term allocation, it's entertainment with your savings. <a href="/guides/how-to-start-investing-muslim">Start with a few halal funds</a> you can hold for decades.</li>
  <li><b>"I hired a financial advisor and they take care of everything."</b> An advisor can help with taxes and planning. Handing over every decision often means you never build a system you understand, and you pay for it every year. A simple automatic split and a strategic allocation do most of the work. <a href="/guides/financial-peace-for-physicians">The framework</a>.</li>
  <li><b>Fix-and-flipping homes.</b> Flipping is a job, not a passive investment. It competes with the hours you already sold to medicine.</li>
  <li><b>Airbnb-ing homes to generate losses.</b> Designing rentals around tax losses is the wrong north star. Prefer cash flow with some appreciation, in a structure you understand.</li>
  <li><b>Opening an LLC and writing off expenses.</b> An entity can be useful later. It isn't a substitute for a budget, an emergency fund, or a monthly investing habit.</li>
</ul>

<h2>What to do instead</h2>
<ol>
  <li>Automate the <a href="/guides/split-your-paycheck">paycheck split</a> and the <a href="/guides/two-checking-accounts">two-account system</a>.</li>
  <li>While income is still lower in residency or fellowship, fill a <a href="/guides/roth-ira-for-resident-physicians">Roth IRA</a> if you can.</li>
  <li>Once you're attending, use the retirement options your job actually offers: <a href="/guides/retirement-accounts-for-physicians">mega backdoor Roth, 403(b)+457(b), Solo 401(k)</a>.</li>
  <li>Invest what you understand, in line with your values, so you'll stick with it. <a href="/guides/sticking-with-a-strategy">Why that matters more than optimizing</a>.</li>
</ol>
""",
),

# ------------------------------------------------------------------ residency Roth
dict(
slug="roth-ira-for-resident-physicians",
title="Roth IRA for resident physicians: use the low-income window",
h1="A Roth IRA while you're still in residency",
desc="Residency and fellowship are often the last years a physician can contribute directly to a Roth IRA. Why Roth fits that window, the 2027 income limits, and what to invest in.",
section="retirement", section_name="401(k) and IRA",
short="Residency pay is usually still under the Roth IRA income limit. Contribute now, pay tax at today's lower bracket, and let decades of growth come out tax-free. Once attending pay kicks in, you'll often need a backdoor Roth instead.",
related=["financial-peace-for-physicians","roth-ira-in-your-20s","backdoor-roth-ira","retirement-accounts-for-physicians"],
body="""
<p>The residency-to-attending jump is the reason this page exists. While you're still training, your income is often low enough to contribute to a Roth IRA directly. After the raise, many physicians are over the limit and have to use a backdoor.</p>

<h2>Why Roth in residency</h2>
<p>With a Roth, you pay tax on contributions now and qualified withdrawals in retirement are tax-free. In residency you're usually in a lower tax bracket than you will be as an attending, so paying tax now is often the better trade. Decades of compounding then sit in an account the IRS doesn't tax again on the way out.</p>
<p>Same logic as <a href="/guides/roth-ira-in-your-20s">a Roth in your 20s</a>, with a clearer deadline: the window can close when attending pay starts.</p>

<h2>Can you contribute directly?</h2>
<p>For 2027 you can put up to $7,500 into a Roth IRA (more if you're 50+). Direct contributions phase out by modified adjusted gross income: roughly $158,000–$173,000 if you're single, and $250,000–$260,000 if you're married filing jointly. Full numbers: <a href="/guides/retirement-contribution-limits">2027 limits</a>.</p>
<p>If your residency or fellowship pay is under those ranges, contribute directly. If you're already over, use the <a href="/guides/backdoor-roth-ira">backdoor Roth IRA</a>.</p>

<h2>What to invest in</h2>
<p>Open the Roth at a brokerage that lets you pick funds, then buy <a href="/guides/halal-funds-we-recommend">SPUS or the Amana funds</a>. Automate a monthly contribution from your <a href="/guides/two-checking-accounts">purpose account</a>.</p>

<h2>Order of operations in training</h2>
<ol>
  <li>If your program offers a 401(k) or 403(b) with a match, take the match first.</li>
  <li>Then fill the Roth IRA while you still can directly.</li>
  <li>Keep living expenses on the two-thirds side of the <a href="/guides/split-your-paycheck">paycheck split</a> so the raise later upgrades investing and giving, not lifestyle alone.</li>
</ol>
""",
),

# ------------------------------------------------------------------ physician retirement opts
dict(
slug="retirement-accounts-for-physicians",
title="Retirement accounts for physicians: Roth, 403(b), 457(b), Solo 401(k)",
h1="Retirement account optimizations for physicians",
desc="Physician-specific retirement moves from Safeer's Financial Peace for Physicians deck: mega backdoor Roth, stacking 403(b)+457(b), Solo 401(k) for 1099 income, and donating stock.",
section="retirement", section_name="401(k) and IRA",
short="Once you're a W-2 attending, check whether your plan allows a mega backdoor Roth, and whether you can stack a 403(b) with a 457(b). 1099 income can fund a Solo 401(k). When you reallocate, donating appreciated stock often beats selling.",
related=["financial-peace-for-physicians","roth-ira-for-resident-physicians","backdoor-roth-ira","donate-stock-instead-of-cash"],
body="""
<p>After residency, the useful moves are less about picking stocks and more about which accounts your job actually opens. These are the optimizations from the Financial Peace for Physicians framework.</p>

<div class="box">
  <h3>At a glance</h3>
  <div class="table-scroll"><table class="wide">
    <tr><th>Strategy</th><th>Who it's for</th><th>Why it matters</th></tr>
    <tr><td>Direct Roth IRA</td><td>Residency / fellowship</td><td>Tax-free growth; often still under the income limit</td></tr>
    <tr><td>Mega backdoor Roth</td><td>W-2 doctors</td><td>Large after-tax → Roth conversions; employer-dependent</td></tr>
    <tr><td>Stacking 403(b) + 457(b)</td><td>W-2 at nonprofits / schools / hospitals that offer both</td><td>Two separate employee deferral limits</td></tr>
    <tr><td>Solo 401(k)</td><td>Any 1099 income</td><td>High contribution room on side income</td></tr>
    <tr><td>Donating stock</td><td>When reallocating</td><td>Give more, reduce taxes; often via a DAF</td></tr>
  </table></div>
</div>

<h2>Direct Roth IRA (residency / fellowship)</h2>
<p>Use the low-income years while you can. Details: <a href="/guides/roth-ira-for-resident-physicians">Roth IRA for resident physicians</a>.</p>

<h2>Mega backdoor Roth (W-2)</h2>
<p>Some employer plans let you put in after-tax contributions above the usual employee deferral, then convert those to Roth inside the plan or to a Roth IRA. Done right, that can move a lot more than a normal Roth contribution into tax-free growth. It only works if your plan allows after-tax contributions and in-plan or in-service conversions. Ask HR or the plan administrator; many hospital plans don't.</p>
<p>This is different from the regular <a href="/guides/backdoor-roth-ira">backdoor Roth IRA</a>, which starts with a Traditional IRA contribution.</p>

<h2>Stacking a 403(b) and a 457(b)</h2>
<p>If you work at a nonprofit, school, or public hospital that offers both a 403(b) and a governmental 457(b), the employee deferral limits are often separate. In 2027 the employee deferral for a 403(b) is $25,500 (under 50). A matching 457(b) limit can roughly double what you can defer pre-tax, on the order of about $51,000 a year before catch-ups. Confirm both plans and the type of 457(b) with your employer. See <a href="/guides/retirement-contribution-limits">this year's limits</a>.</p>

<h2>Solo 401(k) for 1099 income</h2>
<p>Moonlighting, consulting, or other 1099 work can fund a Solo 401(k). Employee deferrals plus employer contributions can reach the overall defined-contribution limit (on the order of about $72,000 a year under age 50 in recent IRS notices, before catch-ups). You need earned self-employment income and the right plan setup. A tax professional who works with physicians is worth it here.</p>

<h2>Donating stock when you reallocate</h2>
<p>When you trim a position or rebalance, donating appreciated shares you've held more than a year often beats selling and giving cash: you can deduct the market value (if you itemize) and avoid capital gains tax. A donor-advised fund makes that easy when the masjid can't take stock. <a href="/guides/donate-stock-instead-of-cash">Donate stock instead of cash</a> and <a href="/guides/donor-advised-funds-muslims">donor-advised funds</a>.</p>

<h2>What to put inside the accounts</h2>
<p>Account type is only half the decision. Fill them with <a href="/guides/halal-funds-we-recommend">halal funds</a>, keep the mix matched to your time horizon, and automate contributions so the system runs on a busy service week. <a href="/guides/financial-peace-for-physicians">Back to the full physician framework</a>.</p>
""",
),
]
