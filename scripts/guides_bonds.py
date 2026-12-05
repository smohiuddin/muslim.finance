"""Bond-alternative guides: sukuk, interest-free fixed income, IRAs and
diversifying without bonds. Imported by build-guides.py; edit here, then rebuild.

Sources:
- [Safeer, Dec 2026] Safeer's notes for these pages: sukuk is "a horrible bond
  alternative", hard to see into, "questionable on compliance" and has "a lot of
  international exposure"; people looking for halal bonds are better served by
  real estate; lots of interest in diversifying with today's volatility.
- [MF] existing guides: allocation by time horizon, "no good fixed-income option
  for Muslims yet", Sh. Umer's list of riba investments, Amana Income for steadier
  stocks, 401(k) advice to avoid bond and target-date funds.
- Fund facts are from the fund companies' own pages, checked Dec 2026:
  sp-funds.com (SPSK, SPRE, data as of 11/30/2026) and saturna.com (Amana
  Participation). Refresh them when this guide is next touched.
- AAOIFI Feb 2008 sukuk guidance and Sh. Taqi Usmani's 2008 remark (~85% of
  sukuk not compliant), as reported by Arab News and the Washington Times.
- Dana Gas, June 2017: called its own $700M sukuk non-compliant and unlawful
  in the UAE; an English court later ruled for the sukuk holders.
- IRS Publication 598 (IRAs are subject to UBIT; Form 990-T at $1,000+; the
  rental-income exclusion doesn't apply to debt-financed income) and the IRS
  retirement plan investments FAQ (prohibited transactions).

The two sukuk guides judge compliance, so they are flagged review=True for Sh. Umer.
"""

SPSK = '<a href="https://www.sp-funds.com/spsk/" target="_blank" rel="noopener">SPSK</a>'
AMAPX = '<a href="https://www.saturna.com/amana/participation-fund" target="_blank" rel="noopener">Amana Participation (AMAPX)</a>'
SPRE = '<a href="https://www.sp-funds.com/spre/" target="_blank" rel="noopener">SPRE</a>'
NEEYAH = '<a href="https://neeyah.com" target="_blank" rel="noopener">Neeyah</a>'

GUIDES_BONDS = [
# ------------------------------------------------------------------ 1
dict(
slug="halal-bonds-sukuk-vs-real-estate",
title="Halal bonds: why I'd choose real estate over sukuk",
h1="Halal bonds: why I'd choose real estate over sukuk",
desc="Sukuk are sold as halal bonds. Why I think they're a poor bond alternative for most US Muslims (hard to see into, questions on compliance, heavy foreign exposure) and why real estate does the job better.",
section="investing", section_name="Investing",
short="If you're looking for a halal bond, you'll be pointed to sukuk. I think they're a poor alternative: it's hard to see what you own, many are built to behave like interest-paying bonds, and most of the market is Gulf and Asian governments and companies. For steady income, real estate you can see is the better fit.",
related=["interest-free-fixed-income","diversify-without-bonds","halal-portfolio-in-10-minutes","helping-parents-income-investments"],
review=True,
body="""
<p>A conventional portfolio usually has a slice of bonds: something steadier than stocks that pays income. Bonds are loans, and the income is interest, so they're out for us. Sh. Umer lists savings accounts, certificates of deposit, bonds, T-bills and treasuries as investments that are entirely riba.</p>
<p>So people go looking for a "halal bond," and the answer they're handed is sukuk. I don't think sukuk are a good answer for most families. Here's why, and what I'd do instead.</p>

<h2>What a sukuk is supposed to be</h2>
<p>A sukuk is a certificate that's meant to give you a share in a real asset, like a building or a lease, and the income it produces. In theory you're an owner, not a lender. In practice, most sukuk pay a fixed rate, return your money at face value on a set date, and trade like bonds. That's the problem.</p>

<h2>1. It's hard to see what you actually own</h2>
<p>With a stock, you own part of a business you can read about. With a sukuk, the structure sits in a special-purpose company, often offshore, with an asset you'll never see and documents most investors never read. Even the fund companies are plain about it: SP Funds' own page for its sukuk ETF says "no collateral backs sukuk." If it defaults, you may not have a claim on the asset at all.</p>

<h2>2. The compliance questions are real</h2>
<p>This isn't a fringe worry. In 2008, Sh. Taqi Usmani, one of the most respected scholars in Islamic finance, said about 85% of sukuk didn't meet Shariah requirements because they were structured too much like conventional bonds. The industry's standards body, AAOIFI, then said sukuk must represent real ownership of assets, and that the manager can't promise to buy the assets back at face value. Many structures still lean on promises that make the return look a lot like interest.</p>
<p>In 2017, Dana Gas in the UAE told the holders of its $700 million sukuk that the sukuk were no longer Shariah-compliant and so unlawful, and said it would stop paying. An English court later sided with the holders, but the lesson stuck with me: if the issuer itself can call your "halal bond" non-compliant, you're carrying a risk regular bond investors don't.</p>

<h2>3. Most of the market is overseas</h2>
<p>Most sukuk are issued by Gulf and Southeast Asian governments, their companies and Islamic banks. In SPSK, a US-listed sukuk ETF, the top holdings are mostly Saudi government sukuk, alongside Qatar, Oman, Indonesia, the Islamic Development Bank and companies like Saudi Aramco. That's a lot of exposure to a few countries, their politics and their oil prices, for the part of your portfolio that's supposed to be the boring part.</p>

<h2>4. It hasn't paid you much for the trouble</h2>
<p>Sukuk prices move with interest rates, just like bonds. From its launch at the end of 2019 to November 30, 2026, SPSK returned about 0.9% a year at its net asset value, according to SP Funds. That's after a fee of 0.50% a year. For something that carries the compliance and country risk above, that's thin.</p>

<h2>What I'd use instead: real estate</h2>
<p>What most people want from a bond is income and less volatility than stocks. Real estate gives you both, with something you can see: a building, a tenant, rent coming in. When evaluating rental properties and funds, prioritize cash flow with some appreciation rather than appreciation alone. Sh. Umer also notes there's no zakat on rental property itself.</p>
<ul>
  <li><b>A rental you own outright.</b> The most direct, but it takes work and a lot of money in one place.</li>
  <li><b>A debt-free real estate fund.</b> You own a share of many homes without being a landlord. I help run one, """ + NEEYAH + """, so weigh my view with that in mind.</li>
  <li><b>A Shariah-screened REIT fund,</b> for a small amount you can sell any day. It moves more like a stock than a building, though.</li>
</ul>

<h2>Be honest about the trade-offs</h2>
<p>Real estate isn't a bond. Private real estate takes longer to sell, its value can fall, and a single property puts a lot of eggs in one basket. That's why it belongs in a planned mix, not as a place for money you'll need next year. Keep that in cash. <a href="/guides/halal-portfolio-in-10-minutes">Here's how to set the mix by time horizon</a>.</p>
<p>If you still want some sukuk, keep it small, read what the fund holds, and know that you're making a bet on a handful of countries. For a side-by-side of the options, see <a href="/guides/interest-free-fixed-income">interest-free fixed income compared</a>.</p>
""",
),

# ------------------------------------------------------------------ 2
dict(
slug="interest-free-fixed-income",
title="Interest-free fixed income: sukuk, sukuk funds and real estate compared",
h1="Interest-free fixed income: what are the options?",
desc="The halal alternatives to bonds, side by side: individual sukuk, sukuk ETFs and mutual funds like SPSK and Amana Participation, and real estate. What you own, what it pays, what it costs and the risks.",
section="investing", section_name="Investing",
short="There's no true halal bond. Your choices are sukuk (bought one at a time, which is hard for most people), a sukuk fund like SPSK or Amana Participation, or real estate. Sukuk funds are the closest thing to a bond fund but are mostly Gulf and Asian issuers. For most families, real estate does the job better.",
related=["halal-bonds-sukuk-vs-real-estate","halal-bond-alternatives-ira","diversify-without-bonds","emergency-fund-without-interest"],
review=True,
body="""
<p>"Fixed income" is the part of a portfolio that's meant to be steady and pay you something along the way. For most people that means bonds. For us it doesn't, since bonds are interest. So what's left?</p>

<h2>The options side by side</h2>
<div class="table-scroll"><table class="wide">
  <tr><th></th><th>Individual sukuk</th><th>Sukuk funds</th><th>Real estate</th></tr>
  <tr><td>What you own</td><td>A certificate in an asset or lease, usually through an offshore company</td><td>A basket of sukuk</td><td>A building, or a share of many through a fund</td></tr>
  <tr><td>Where it comes from</td><td>Mostly Gulf and Southeast Asian governments, companies and banks</td><td>Same</td><td>Wherever you buy. Can be your own city</td></tr>
  <tr><td>Income</td><td>A set profit rate, much like a coupon</td><td>Monthly payouts</td><td>Rent</td></tr>
  <tr><td>When rates rise</td><td>Price falls, like a bond</td><td>Price falls, like a bond</td><td>Rents and values can move, but not on a daily screen</td></tr>
  <tr><td>Selling it</td><td>Hard for individuals; usually large minimums</td><td>Any trading day</td><td>Slow for a property or private fund; a REIT fund sells any day</td></tr>
  <tr><td>Compliance questions</td><td>Many structures questioned by scholars</td><td>Depends on what the fund holds</td><td>Clear if you own it without debt</td></tr>
</table></div>

<h2>Sukuk funds you can actually buy</h2>
<p>Buying individual sukuk is impractical for most people. The two common ways in for US investors are funds:</p>
<div class="box">
  <h3>""" + SPSK + """ (SP Funds Dow Jones Global Sukuk ETF)</h3>
  <p>An index ETF of sukuk. Fee 0.50% a year. The top holdings are mostly Saudi government sukuk, with Qatar, Oman, Indonesia, the Islamic Development Bank and Gulf companies. SP Funds reports a 30-day yield of 5.26% and a return of about 0.9% a year since it launched at the end of 2019 (both as of November 30, 2026).</p>
  <h3>""" + AMAPX + """</h3>
  <p style="margin:0">An actively managed mutual fund from Saturna, the same company behind the Amana stock funds we recommend. It holds short- and intermediate-term sukuk and similar Islamic income certificates, mostly from foreign governments and financial institutions. Fee 0.81% a year for investor shares. Saturna's own page notes that sukuk are largely created in developing economies and that holders may have limited legal recourse in a default.</p>
</div>
<p>Neither fund removes the problems I see with sukuk. They spread your money across many issuers, but the issuers are concentrated in a few countries, and you're trusting each structure's compliance. I've written more on that in <a href="/guides/halal-bonds-sukuk-vs-real-estate">why I'd choose real estate over sukuk</a>.</p>

<h2>Real estate</h2>
<p>Real estate rentals offer medium returns with medium volatility, and they pay income along the way. The ways in, from most hands-on to least:</p>
<ul>
  <li><b>Own a rental outright.</b> Full control, real work, and a lot of money in one property.</li>
  <li><b>A debt-free real estate fund.</b> A share of many properties, with someone else managing them. """ + NEEYAH + """ is one; I help run it, so I'm not neutral.</li>
  <li><b>A Shariah-screened REIT fund</b> such as """ + SPRE + """ (fee 0.50%). Easy to buy and sell, but it trades on the stock market and swings more like a stock.</li>
</ul>
<p>When comparing rentals and funds, prioritize cash flow with some appreciation rather than appreciation alone.</p>

<h2>And for money you need soon</h2>
<p>None of these belong in your emergency fund or money you'll need in the next 12 months. Sukuk funds can drop when rates rise, and real estate can take time to sell. Keep that money in a plain account. See <a href="/guides/emergency-fund-without-interest">where to keep your emergency fund</a>.</p>

<h2>How I'd decide</h2>
<ol>
  <li>Set your mix by time horizon first. <a href="/guides/halal-portfolio-in-10-minutes">Here's the framework</a>.</li>
  <li>Use real estate for the steady, income-paying part.</li>
  <li>If you add sukuk, keep it small and read the fund's holdings before you buy.</li>
</ol>
""",
),

# ------------------------------------------------------------------ 3
dict(
slug="halal-bond-alternatives-ira",
title="Halal bond alternatives in an IRA",
h1="What to hold instead of bonds in your IRA",
desc="Your IRA doesn't need a bond fund. The halal alternatives you can hold in an IRA (sukuk funds, Shariah-screened REITs, and real estate through a self-directed IRA) and the IRS rules to know first.",
section="retirement", section_name="401(k) and IRA",
short="Skip bond funds and target-date funds, which hold bonds. In a regular IRA you can buy sukuk funds or a Shariah-screened REIT fund like any other fund. To own real estate directly, you need a self-directed IRA, and the IRS has strict rules: you can't use or buy the property yourself, and borrowing inside the IRA can trigger tax.",
related=["interest-free-fixed-income","halal-401k-vanguard-fidelity","backdoor-roth-ira","halal-portfolio-in-10-minutes"],
body="""
<p>Most retirement advice says to add bonds as you get older. In a 401(k), I've said to avoid bond funds and target-date funds, which hold bonds. An IRA gives you more room, because you choose where it's held and what goes in it.</p>

<h2>First, how much should be "steady" at all?</h2>
<p>That depends on when you'll need the money, not on your age alone. If retirement is 20+ years away, I'd keep about 90% in stocks. Under 10 years, the mix shifts to more real estate and cash. <a href="/guides/halal-portfolio-in-10-minutes">Set your mix here</a>, and count your IRA, 401(k) and other accounts together.</p>

<h2>In a regular brokerage IRA</h2>
<ul>
  <li><b>Sukuk funds.</b> """ + SPSK + """ is an ETF you can buy at any brokerage. """ + AMAPX + """ is a mutual fund from Saturna, with no minimum for tax-sheltered accounts. Both hold mostly Gulf and Asian issuers; read <a href="/guides/halal-bonds-sukuk-vs-real-estate">why I'm wary of sukuk</a> before you buy.</li>
  <li><b>A Shariah-screened REIT fund,</b> such as """ + SPRE + """. It's real estate, but it trades like a stock, so don't expect it to be steady.</li>
  <li><b>Steadier stocks.</b> Amana Income (AMANX) invests in stable, dividend-paying companies. It's not fixed income, but it's a calmer stock fund for money you'll need sooner.</li>
  <li><b>Check your cash.</b> Uninvested cash in an IRA is often swept into an account that pays interest. Ask your brokerage what happens to idle cash and keep it small.</li>
</ul>

<h2>Real estate through a self-directed IRA</h2>
<p>To hold a rental property or a private real estate fund in an IRA, you need a self-directed IRA with a custodian that allows these investments. It works, but the rules are strict.</p>
<ul>
  <li><b>No personal use.</b> The IRS bars deals between your IRA and you or certain family members, like your spouse, parents and children: you can't live in the property, rent it to them, or sell your own property to the IRA.</li>
  <li><b>Debt inside the IRA means tax.</b> IRAs owe tax on unrelated business income, and rent from property bought with a loan is partly taxable. If that income is $1,000 or more in a year, the IRA files Form 990-T. Owning real estate without debt avoids this, which happens to line up with avoiding interest.</li>
  <li><b>Fees and paperwork.</b> Self-directed custodians charge more than a normal brokerage, and every expense has to be paid from the IRA, not your pocket.</li>
</ul>
<p>Talk to a tax professional before you move retirement money into real estate. A mistake can disqualify the whole IRA.</p>

<h2>What I'd do</h2>
<ol>
  <li>Keep most of a long-term IRA in <a href="/guides/halal-funds-we-recommend">halal stock funds</a>.</li>
  <li>As your date gets closer, add real estate for steadier income, inside or outside the IRA.</li>
  <li>If you use a sukuk fund, keep it a small slice and know what it holds.</li>
</ol>
""",
),

# ------------------------------------------------------------------ 4
dict(
slug="diversify-without-bonds",
title="How to diversify away from stocks without bonds",
h1="How to diversify away from stocks without interest-bearing bonds",
desc="Markets have been volatile and many Muslims want less riding on stocks. How to diversify without bonds: real estate, cash, steadier stock funds and a small slice of alternatives, set by your time horizon.",
section="portfolio", section_name="Track your portfolio",
short="Bonds are how most people calm a stock-heavy portfolio, and they're interest. Without them, diversify by time horizon: real estate for income and steadiness, cash for the next year, steadier stock funds like Amana Income, and a small slice of alternatives. Set the mix once and rebalance a few times a year.",
related=["halal-portfolio-in-10-minutes","interest-free-fixed-income","staying-calm-when-markets-drop","helping-parents-income-investments"],
body="""
<p>With markets swinging the way they have, a lot of people have asked me how to have less riding on the stock market. The usual answer is "add bonds." That's off the table for us, so here's what I do instead.</p>

<h2>First: are you diversifying for the right reason?</h2>
<p>If your money is 20+ years from being needed, volatility is the price of higher returns, and you can ride it out. The reason to diversify is that you'll need the money sooner, or that a big drop would make you sell. Both are good reasons. A headline isn't. See <a href="/guides/staying-calm-when-markets-drop">what to do when markets drop</a>.</p>

<h2>The building blocks without bonds</h2>
<ul>
  <li><b>Real estate.</b> The main alternative to stocks. Rentals offer medium returns with medium volatility and pay income along the way. You can own a rental, invest in a debt-free real estate fund, or hold a Shariah-screened REIT fund (which swings more like a stock).</li>
  <li><b>Cash.</b> For your emergency fund and anything you'll need in the next 12 months. A plain account, no interest.</li>
  <li><b>Steadier stocks.</b> Within your stocks, a dividend-focused fund like Amana Income (AMANX) is calmer than a tech-heavy one.</li>
  <li><b>Alternatives (gold, crypto).</b> A small slice at most, if any.</li>
  <li><b>Sukuk.</b> Sold as halal bonds. I'm wary of them: <a href="/guides/halal-bonds-sukuk-vs-real-estate">here's why</a>.</li>
</ul>

<h2>Set the mix by time horizon</h2>
<div class="table-scroll"><table class="wide">
  <tr><th>Time horizon</th><th>20+ years</th><th>10+ years</th><th>Under 10 years</th></tr>
  <tr><td>Stocks</td><td class="num">90% ± 10%</td><td class="num">70% ± 10%</td><td class="num">20% ± 10%</td></tr>
  <tr><td>Real estate</td><td class="num">5% ± 5%</td><td class="num">20% ± 10%</td><td class="num">50% ± 10%</td></tr>
  <tr><td>Alternatives (gold, crypto)</td><td class="num">0% ± 5%</td><td class="num">0% ± 5%</td><td class="num">0% ± 5%</td></tr>
  <tr><td>Cash</td><td class="num">0% ± 5%</td><td class="num">5% ± 5%</td><td class="num">30% ± 5%</td></tr>
</table></div>
<p>In a conventional plan, the bond slice would sit where real estate and cash sit here.</p>

<h2>Move toward it with new money</h2>
<p>You don't have to sell stocks in a down market to rebalance. Point new contributions at whatever is below its range until you're back in it. Then recalibrate two to four times a year, not every day.</p>

<h2>Diversify inside each bucket too</h2>
<p>One rental in one city isn't diversified real estate, and one tech stock isn't diversified stocks. Spread each bucket out: a fund over a single stock, several properties or a fund over a single house.</p>

<h2>Start with what you have</h2>
<p>List every account in the <a href="/#portfolio">portfolio tracker</a> to see your real mix today. Most people find they're more concentrated than they thought. <a href="/guides/halal-portfolio-in-10-minutes">The full framework is here</a>.</p>
""",
),
]
