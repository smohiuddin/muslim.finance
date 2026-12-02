#!/usr/bin/env python3
"""Writes guides/*.html, sitemap.xml and robots.txt from the GUIDES list below.

Run from the repo root: python3 scripts/build-guides.py guides
Edit a guide here, then rebuild; do not hand-edit the generated HTML."""
import html, json, sys, pathlib

OUT = pathlib.Path(sys.argv[1])

POSTHOG = """<script>
  !function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister identify alias reset get_distinct_id opt_in_capturing opt_out_capturing has_opted_out_capturing".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
  posthog.init("phc_A6I7R9LMrQAJHZqSArGVSpp2jLl7mkF0aqcPvJyjpG8", { api_host: "https://us.i.posthog.com", person_profiles: "identified_only" });
  posthog.register({ site: "muslim.finance", page_type: "guide" });
</script>"""


def watch(vid, title, meta):
    return (f'<a class="watch" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">'
            f'<img src="https://i.ytimg.com/vi/{vid}/mqdefault.jpg" alt="" loading="lazy" width="320" height="180">'
            f'<span><b>Watch</b><span class="t">{title}</span><span class="m">{meta}</span></span></a>')


GUIDES = [
# ------------------------------------------------------------------ 1
dict(
slug="halal-high-yield-savings-account",
title="Halal alternatives to a high-yield savings account",
h1="Is there a halal high-yield savings account?",
desc="Why a high-yield savings account is really a loan to a bank, and the halal places Muslims can keep emergency funds and short-term cash instead.",
section="basics", section_name="Basics",
short="Not really. A high-yield savings account pays you interest for lending your money to the bank. Keep your emergency fund in a regular account that pays no interest, and keep money you won't need for a few years in halal investments instead.",
related=["two-checking-accounts","halal-etfs-compared","psychology-of-money-muslims","custodial-account-vs-savings-account"],
body="""
<p>Most people think of a high-yield savings account as cash sitting safely in a vault. It isn't. When you deposit money, you're lending it to the bank so it can lend it out again, and the "yield" is the interest the bank pays you for that loan. That's why the rate moves up and down with interest rates.</p>
<p>So the honest answer to "is a high-yield savings account halal?" is no. The return is interest on a loan, which is riba. A higher rate or a nicer app doesn't change what it is.</p>

<h2>What you actually need from a savings account</h2>
<p>Before looking at alternatives, it helps to be clear about what savings are for. For most families, it's three things:</p>
<ul>
  <li><b>An emergency fund.</b> About three months of expenses, available the same day.</li>
  <li><b>Money for the next 12 months or so:</b> a car, Hajj, a wedding, tuition due soon.</li>
  <li><b>Money for later:</b> a down payment in a few years, or long-term wealth.</li>
</ul>
<p>Each one has a different halal answer. The mistake is looking for one product that does all three.</p>

<h2>The emergency fund: a plain account</h2>
<p>Keep your emergency fund in a regular checking or savings account that pays no interest. Yes, inflation slowly eats at it. That's the price of having money you can reach the same day without taking any risk. Three months of expenses is enough for most people. If your income is irregular, build those three months before you invest anything.</p>
<p>If an account you already have pays a small amount of interest, the common guidance is not to keep it for yourself: give it away to charity, without counting it as sadaqah. Ask a scholar you trust how they handle this.</p>

<h2>Money for the next year: keep it out of the market</h2>
<p>Anything you'll need within about 12 months shouldn't be in the stock market, halal or not. Markets can drop 20% in a few months, and you don't want to be forced to sell at the bottom to pay for a car or Hajj. A plain account is fine here too.</p>

<h2>Money for a few years out: halal investments</h2>
<p>This is where a high-yield savings account tempts people most, and where halal options are better than most people think. In ethical finance, a return comes from sharing in risk, not from lending. So the halal version of "earning something on my savings" is a lower-risk investment:</p>
<ul>
  <li><b>Sukuk funds.</b> Sukuk give you a share in real assets or projects instead of a loan. Funds such as Amana Participation (AMAPX) and the SP Funds sukuk ETF (SPSK) hold baskets of them. Their prices move, so they're not a bank account, but they're far steadier than stocks.</li>
  <li><b>Income-focused halal funds.</b> Amana Income (AMANX) holds stable, dividend-paying companies. It moves more than a sukuk fund but less than a growth fund.</li>
  <li><b>For money you won't touch for 5+ years:</b> a halal stock fund. See <a href="/guides/halal-etfs-compared">halal ETFs and funds compared</a>.</li>
</ul>
<p>None of these is guaranteed, and that's the point. A guaranteed return on money you lend is what makes interest interest.</p>

<h2>Why there's no perfect product yet</h2>
<p>A real halal alternative would be low risk, steady, pay a modest return and let you get your money out easily. Today's options are either debt-based under the hood or not different enough from a stock fund. I think this is one of the most important gaps in Muslim finance, and I expect better products to show up over the next few years.</p>
<p>Until then, the simple system works: a plain account for the next 12 months, halal funds for anything longer.</p>
"""),

# ------------------------------------------------------------------ 2
dict(
slug="psychology-of-money-muslims",
title="The Psychology of Money: lessons for Muslims",
h1="The Psychology of Money: what to take from it as a Muslim",
desc="Why The Psychology of Money by Morgan Housel is the first money book we'd hand anyone, and how its lessons line up with Islamic teachings on wealth.",
section="investing", section_name="Investing",
short="If you read one book on money, make it The Psychology of Money by Morgan Housel. It's short, it isn't about spreadsheets, and its main ideas (behaviour beats knowledge, have enough, give compounding time) fit closely with how Islam treats wealth.",
related=["two-checking-accounts","halal-etfs-compared","halal-high-yield-savings-account","masjid-nonprofit-endowment"],
body="""
<p>If I could hand a 22-year-old one book on money, it would be <a href="https://www.amazon.com/Psychology-Money-Timeless-lessons-happiness/dp/0857197681" target="_blank" rel="noopener">The Psychology of Money</a> by Morgan Housel. It isn't about picking stocks or building a budget. It's about how you behave with money, which matters far more than how much you know about it.</p>
<p>Here are the ideas I keep coming back to, in my own words, and where I see them in our tradition.</p>

<h2>1. How you behave matters more than how smart you are</h2>
<p>Plenty of people who know a lot about finance end up broke, and plenty with no training end up comfortable. The difference is behaviour: spending less than you earn, staying patient, not panicking. That's encouraging, because behaviour is something anyone can work on.</p>

<h2>2. Know what "enough" is</h2>
<p>Housel's sharpest point is that the hardest financial skill is getting the goalpost to stop moving. People who already have plenty risk it all chasing more. Islam names this directly: contentment (qana'ah) and gratitude, and a warning against wealth becoming the goal instead of a tool.</p>

<h2>3. Time is the most powerful force in investing</h2>
<p>Most of the great investing results in history come from ordinary returns held for a very long time. Consistency and starting early beat finding the perfect stock. In practice: invest a fixed amount every month, and leave it alone.</p>

<h2>4. Leave room for error</h2>
<p>Plans fail. The book argues for a margin of safety: savings you don't touch, less debt than you could take on, and never betting everything on one outcome. Avoiding debt does a lot of this work for you. Debt is a psychological weight, not just a financial one, and it takes away the room you'd need when things go wrong.</p>

<h2>5. Money's best use is control over your time</h2>
<p>The real return on savings is freedom: to take a job you care about, to be with family, to say no. That's a healthier reason to save than a number on a screen.</p>

<h2>6. Respect other people's time horizons</h2>
<p>Prices move every day because of people with very different goals from yours. A trader's panic shouldn't change the plan of a family investing for 20 years. Know your own horizon and ignore the noise.</p>

<h2>Where it lines up with Islamic teaching</h2>
<ul>
  <li><b>Balance.</b> The Quran describes the believers as neither wasteful nor stingy, but in between. The book's idea of "reasonable, not perfectly rational" money decisions is close to this.</li>
  <li><b>Contentment.</b> Knowing what's enough is a spiritual discipline before it's a financial one.</li>
  <li><b>Giving.</b> Charity doesn't make wealth smaller in the way that matters. Build giving into your system from the start, not as an afterthought.</li>
</ul>

<h2>Where to go from here</h2>
<p>Read the book, then put the ideas into a simple system: a <a href="/guides/two-checking-accounts">two-account setup</a> so you don't track every dollar, a fixed monthly investment in a <a href="/guides/halal-etfs-compared">halal fund</a>, and a giving amount you decide once a year.</p>
"""),

# ------------------------------------------------------------------ 3
dict(
slug="custodial-account-vs-savings-account",
title="Custodial account vs savings account for kids",
h1="A custodial account vs a savings account for your kids",
desc="Why a kids' brokerage (custodial) account can grow to more than double a savings account over 18 years, how UTMA/UGMA accounts work, and how to invest one halal.",
section="kids", section_name="Saving for your kids",
short="$100 a month for 18 years is $21,600 in an account that earns nothing. The same $100 in a halal stock fund growing at 8% a year becomes roughly $48,000. A custodial brokerage account is how you do that in your child's name.",
related=["esa-vs-529-vs-custodial","halal-etfs-compared","two-checking-accounts","psychology-of-money-muslims"],
body="""
<p>My daughter's account is deliberately not a bank account. Here's the math that convinced me.</p>
<div class="box">
  <h3>$100 a month for 18 years</h3>
  <div class="table-scroll"><table>
    <tr><th>Where it sits</th><th>Put in</th><th>After 18 years</th></tr>
    <tr><td>Account earning 0%</td><td class="num">$21,600</td><td class="num">$21,600</td></tr>
    <tr><td>Halal stock fund at 8% a year</td><td class="num">$21,600</td><td class="num">about $48,000</td></tr>
  </table></div>
  <p class="byline" style="margin:0">8% is an assumption, not a promise. Stock returns vary a lot year to year, but over 18 years the gap is usually large.</p>
</div>
<p>Same money, same habit. The only difference is the type of account it sits in. A child has the longest runway anyone will ever have, so it's a waste to keep their savings somewhere that doesn't grow.</p>

<h2>What a custodial account is</h2>
<p>A custodial account (called UTMA or UGMA, depending on your state) is a regular brokerage account in your child's name, managed by you until they're an adult. Most brokerages offer them, free to open.</p>
<ul>
  <li><b>It belongs to your child.</b> Money you put in is a gift you can't take back. You manage it, but it has to be used for them.</li>
  <li><b>They get control as young adults,</b> usually at 18 or 21 depending on your state.</li>
  <li><b>You can invest in anything,</b> including halal funds. This is the big advantage over most 529 plans.</li>
  <li><b>Taxes are light at first.</b> A small amount of a child's investment income each year is tax-free or taxed at their low rate. Above that, it's taxed at your rate (the "kiddie tax"). For most families saving monthly, this doesn't bite for years.</li>
</ul>

<h2>What to invest in</h2>
<p>For money that won't be touched for 10+ years, a broad halal stock fund is the simplest choice. SPUS, HLAL or Amana Growth (AMAGX) all work. See <a href="/guides/halal-etfs-compared">halal ETFs and funds compared</a> for the differences. Set up an automatic monthly contribution and leave it alone.</p>

<h2>Custodial account, ESA or 529?</h2>
<p>If the money is for education and your income is under the limit, an ESA grows tax-free and is usually the better first stop. A custodial account is the flexible option: no income limit, no contribution limit, and the money can be used for anything that benefits your child. <a href="/guides/esa-vs-529-vs-custodial">ESA vs 529 vs custodial account</a> compares all three.</p>

<h2>Two things to know before you open one</h2>
<ul>
  <li><b>Financial aid.</b> A custodial account counts as your child's asset, which weighs more heavily on college aid than a parent's savings.</li>
  <li><b>It's theirs at 18 or 21.</b> That's the point, and also a reason to teach them about money well before then.</li>
</ul>
"""),

# ------------------------------------------------------------------ 4
dict(
slug="halal-etfs-compared",
title="Halal ETFs and funds compared: SPUS, HLAL, Amana",
h1="Halal ETFs and mutual funds compared",
desc="SPUS, HLAL, UMMA, SPRE, SPSK and the Amana funds side by side: what each holds, who it suits, and how to choose a halal fund for your portfolio.",
section="investing", section_name="Investing",
short="For most people, one broad halal stock fund is enough: SPUS or HLAL for US companies, Amana Growth (AMAGX) if you prefer a managed mutual fund. Add a sukuk or income fund only if you want a steadier part of your portfolio.",
related=["halal-high-yield-savings-account","custodial-account-vs-savings-account","psychology-of-money-muslims","zakat-on-stocks-and-401k"],
body="""
<p>For decades, halal investing in the US meant the Amana mutual funds. In the 2000s, Shariah-screened index funds and ETFs came along, and today there are enough choices that people get stuck choosing. Here's how I think about them.</p>

<h2>How halal funds work</h2>
<p>A halal fund starts from a normal list of companies and removes the ones that don't qualify: businesses in prohibited industries (conventional banking and insurance, alcohol, gambling, pork and similar), and companies with too much debt or interest income on their balance sheet. A Shariah board oversees the rules. What's left is still a diversified basket of real businesses, tilted toward companies with little debt, which often means more technology and healthcare.</p>

<h2>The main options</h2>
<div class="table-scroll"><table class="wide">
  <tr><th>Fund</th><th>Type</th><th>What it holds</th><th>Good for</th></tr>
  <tr><td><b>SPUS</b></td><td>ETF</td><td>Large US companies from the S&amp;P 500 that pass Shariah screens</td><td>A simple core US holding. Sh. Umer's pick</td></tr>
  <tr><td><b>HLAL</b></td><td>ETF</td><td>A broader set of US companies, large and mid-size, that pass screens</td><td>A core US holding with more companies</td></tr>
  <tr><td><b>UMMA</b></td><td>ETF</td><td>Screened companies outside the US</td><td>Adding international exposure</td></tr>
  <tr><td><b>SPRE</b></td><td>ETF</td><td>Real estate companies (REITs) that pass screens</td><td>A real estate slice</td></tr>
  <tr><td><b>SPSK</b></td><td>ETF</td><td>Sukuk (asset-backed Islamic certificates)</td><td>A steadier, lower-risk slice</td></tr>
  <tr><td><b>AMAGX</b></td><td>Mutual fund</td><td>Amana Growth: actively picked growth companies, heavy in tech</td><td>A managed core holding; available in ESAs</td></tr>
  <tr><td><b>AMANX</b></td><td>Mutual fund</td><td>Amana Income: stable, dividend-paying companies</td><td>A steadier stock holding</td></tr>
  <tr><td><b>AMAPX</b></td><td>Mutual fund</td><td>Amana Participation: sukuk and similar</td><td>Lower-risk savings for a few years out</td></tr>
</table></div>
<p>Fees differ, and they change. ETFs are generally cheaper than mutual funds. Check each fund's current expense ratio on its own site before you buy.</p>

<h2>How to choose</h2>
<ol>
  <li><b>Start with one broad stock fund.</b> SPUS or HLAL. Either is a fine core holding. The difference between them matters far less than investing every month.</li>
  <li><b>Prefer a mutual fund, or investing through an ESA?</b> Amana Growth does the same job with a manager picking the companies.</li>
  <li><b>Want it steadier?</b> Put part of your money in AMANX, a sukuk fund (SPSK, AMAPX) or both. The closer your goal, the bigger this part should be.</li>
  <li><b>Want more spread?</b> Add a little UMMA (international) or SPRE (real estate). Optional.</li>
</ol>

<h2>ETF or mutual fund?</h2>
<p>ETFs trade like stocks, usually have lower fees and need no minimum. Mutual funds are priced once a day, often have a minimum to start, and are what many 401(k) and ESA plans offer. Use whichever your account allows.</p>

<h2>What matters more than the fund</h2>
<p>Picking the "best" halal fund is worth a fraction of a percent. Sticking with your plan through ups and downs is worth far more. The extra return from optimizing is nothing next to the cost of selling in a panic. Pick one, automate a monthly amount, and check it a few times a year, not every day.</p>
"""),

# ------------------------------------------------------------------ 5
dict(
slug="two-checking-accounts",
title="How to save money automatically with two checking accounts",
h1="Two checking accounts: how to save without tracking every dollar",
desc="A simple system for saving and giving: split your paycheck between two checking accounts so you never have to track every dollar. With a worked example.",
section="basics", section_name="Basics",
short="Split your paycheck: about two-thirds goes to an account that pays every bill, and the rest goes to a second account you don't spend from. From the second account you give, save and invest. No daily tracking, no budgeting app.",
related=["halal-high-yield-savings-account","psychology-of-money-muslims","custodial-account-vs-savings-account","halal-etfs-compared"],
body="""
<p>I run two checking accounts so I don't have to track every dollar. Financial peace doesn't come from logging every coffee. It comes from building a system once, so the right thing happens automatically.</p>

<h2>How it works</h2>
<ol>
  <li><b>Work out your monthly budget.</b> Add up rent or your home payment, car, utilities, groceries and other regular bills, then add about 10% on top for everything else. The buffer means you won't need to adjust it every month.</li>
  <li><b>Open a second checking account.</b> A separate account at the same bank or a different one. It doesn't need to earn anything.</li>
  <li><b>Split your direct deposit.</b> Most employers let you send a fixed amount to one account and the rest to another. Send your budget to the main account and everything else to the second.</li>
  <li><b>Pay everything from the main account.</b> And forget about the second one.</li>
  <li><b>Big expense or emergency?</b> Borrow from your second account, and pay it back.</li>
</ol>

<div class="box">
  <h3>Example</h3>
  <p>Salary of $70,000. After taxes and 401(k), each monthly paycheck is about $4,000.</p>
  <div class="table-scroll"><table>
    <tr><th>Account</th><th>Each month</th><th>Used for</th></tr>
    <tr><td>Main</td><td class="num">$3,000</td><td>Every bill and day-to-day spending</td></tr>
    <tr><td>Second</td><td class="num">$1,000</td><td>Giving, savings and investing</td></tr>
  </table></div>
</div>

<h2>What to do with the second account</h2>
<p>I put about two-thirds of my income toward living expenses and split the rest roughly evenly three ways: about 11% to giving, 11% to investing and 11% to savings. You don't have to copy those numbers. The point is to decide once, then let it run.</p>
<ul>
  <li><b>Giving:</b> set an automatic monthly donation, or keep a running balance for zakat and sadaqah.</li>
  <li><b>Savings:</b> build an emergency fund of about three months of expenses first. See <a href="/guides/halal-high-yield-savings-account">where to keep it</a>.</li>
  <li><b>Investing:</b> an automatic monthly amount into a <a href="/guides/halal-etfs-compared">halal fund</a>.</li>
</ul>

<h2>Why it works</h2>
<ul>
  <li><b>You never decide to save.</b> It happens before you see the money.</li>
  <li><b>You can spend without guilt.</b> Whatever's in the main account is yours to spend.</li>
  <li><b>You check your bank balance less,</b> not more.</li>
</ul>

<h2>A note on cutting costs</h2>
<p>If you spend 30 minutes a day hunting coupons to save $10, you're trading about 182 hours a year for a few thousand dollars. There's a limit to how much you can cut, and no limit to how much you can grow your income. Get the system right, then put your energy into earning more.</p>
"""),

# ------------------------------------------------------------------ 6
dict(
slug="zakat-on-stocks-and-401k",
title="Zakat on stocks, 401(k)s and retirement accounts",
h1="How to calculate zakat on stocks, ETFs and your 401(k)",
desc="How Muslims calculate zakat on stocks, ETFs, mutual funds and retirement accounts like a 401(k) or IRA: the main scholarly approaches and the calculators that help.",
section="giving", section_name="Charity and zakat",
short="Zakat is 2.5% of zakatable wealth you've held for a lunar year above the nisab. For long-term stock and fund holdings, many scholars allow paying on the company assets your shares represent rather than the full market value. For a 401(k) or IRA, scholars differ on whether to pay now or when you can access the money. Pick a method from a scholar you trust and use it every year.",
related=["masjid-nonprofit-endowment","halal-etfs-compared","two-checking-accounts","custodial-account-vs-savings-account"],
review=True,
body="""
<p>Zakat on cash is simple. Zakat on investments is where most people get stuck, because a share of a fund isn't cash and a 401(k) isn't money you can spend today. Here's how the main approaches work. For a full walkthrough, watch Sh. Umer's session below.</p>
""" + watch("yxCv4vqX6Zc", "Zakat for Investors", "Sh. Umer") + """

<h2>The basics</h2>
<ul>
  <li><b>Rate:</b> 2.5% of your zakatable wealth.</li>
  <li><b>When:</b> once a lunar year (hawl), on a date you choose and keep.</li>
  <li><b>Threshold:</b> only if your total zakatable wealth is above the nisab, the value of a set amount of gold or silver. Many people use the silver nisab because it's lower and so more cautious.</li>
</ul>

<h2>Stocks, ETFs and mutual funds</h2>
<p>Scholars generally separate two kinds of investor.</p>
<h3>If you trade (buy to sell soon)</h3>
<p>Your shares are treated like trade goods: pay 2.5% on their full market value on your zakat date.</p>
<h3>If you hold for the long term</h3>
<p>This is most people investing in index funds. When you hold for growth, you aren't trading the shares. You own a slice of companies. Many contemporary scholars allow you to pay zakat only on the zakatable assets of those companies (their cash, receivables and inventory), in proportion to your shares, rather than on the full market value.</p>
<p>Since that's hard to work out yourself, a common shortcut is to pay on a fixed portion of the market value (often around 25 to 30%), or to use a calculator that estimates it for each fund. Others prefer to pay on the full value to be safe. Both are followed. Choose one method and stay consistent.</p>

<h2>401(k), IRA and other retirement accounts</h2>
<p>Here scholars differ more, because you can't freely use the money until retirement without taxes and penalties. The main views:</p>
<ol>
  <li><b>Pay each year on what you could access today:</b> the balance minus the early-withdrawal penalty and the taxes you'd owe. Then apply the same stock rule as above to what's left.</li>
  <li><b>Pay when you get access,</b> treating the money as not fully in your possession until then. Some say to pay once for the past years at that point; others say to pay from then on.</li>
</ol>
<p>A Roth account has an extra detail: contributions (not gains) can usually be withdrawn without penalty, so they're more clearly yours. A Roth account can also reduce your zakat burden over time compared with keeping the same money in a taxable account, since what you'd owe in tax is already paid.</p>

<h2>Calculators that help</h2>
<ul>
  <li><a href="https://www.seemyzakat.com" target="_blank" rel="noopener">See My Zakat</a>: a complete calculator for all kinds of wealth.</li>
  <li><a href="https://app.zoya.finance/zakat" target="_blank" rel="noopener">Zoya</a>: built for stocks, ETFs and mutual funds.</li>
</ul>

<h2>Paying it</h2>
<p>Donating appreciated stock instead of cash is often better for you: you can usually deduct the full market value and avoid capital gains tax. A donor-advised fund makes this easy. Ask whether the charity or fund you use is set up to distribute zakat to eligible recipients.</p>
"""),

# ------------------------------------------------------------------ 7
dict(
slug="masjid-nonprofit-endowment",
title="How a masjid or Muslim nonprofit should run an endowment",
h1="How a masjid or Muslim nonprofit should run an endowment",
desc="Endowments are central to Islamic tradition but most US masjids and nonprofits get little guidance. The basics: spending policy, an investment policy statement, halal investments and governance.",
section="giving", section_name="Charity and zakat",
short="An endowment keeps the money it's given, invests it, and spends only a small share each year so the gift lasts. Write down the rules in an investment policy statement before you invest a dollar: how much you spend each year, what you invest in, and who decides.",
related=["zakat-on-stocks-and-401k","halal-etfs-compared","psychology-of-money-muslims","two-checking-accounts"],
body="""
<p>Endowments (waqf) have been core to Muslim life for centuries. They funded schools, hospitals, wells and masjids that served communities for generations. Yet most Muslim nonprofits in the US get almost no education on how to run one. Many have a reserve fund sitting in a bank account, or a well-meaning board making investment decisions meeting by meeting.</p>
<p>Here's what a well-run endowment looks like. In 2024 I started a nonprofit that helps organizations do exactly this, so these are the questions we work through with every board.</p>

<h2>What an endowment is (and isn't)</h2>
<p>An endowment is money given to be kept, not spent. It's invested, and each year the organization spends a small, predictable share of it. Done well, it supports the mission forever and grows with time. A reserve fund for a rainy day or a building fund for next year's project are different: they're meant to be spent, so they should be invested much more cautiously, or not at all.</p>

<h2>1. Set a spending policy</h2>
<p>Decide what share of the endowment you'll spend each year. Many endowments spend around 4 to 5% of a multi-year average balance. Using an average keeps the budget steady when markets jump around. Spend too much and the endowment slowly shrinks; spend too little and today's community misses out.</p>

<h2>2. Write an investment policy statement (IPS)</h2>
<p>An IPS is a short document the board approves once and reviews every year. It turns investing from a debate at every meeting into a set of rules. It covers:</p>
<ul>
  <li><b>Purpose and time horizon</b> of the money.</li>
  <li><b>Spending policy:</b> what you take out each year and how it's calculated.</li>
  <li><b>Shariah guidelines:</b> which screens apply and who confirms compliance.</li>
  <li><b>Target mix of investments</b> and the ranges you'll rebalance within.</li>
  <li><b>Who decides:</b> an investment committee, how often it meets, and what it reports to the board.</li>
  <li><b>How you'll measure success,</b> and against what.</li>
</ul>

<h2>3. Invest for the long term, halal</h2>
<p>An endowment's time horizon is forever, so most of it can be in growth investments: broad halal stock funds (see <a href="/guides/halal-etfs-compared">halal ETFs and funds compared</a>), plus steadier holdings like sukuk, and real assets such as real estate. Keep enough in steady, liquid holdings to cover a couple of years of spending, so you never have to sell in a downturn.</p>

<h2>4. Governance matters as much as returns</h2>
<ul>
  <li>Keep the endowment in a separate account from operating money.</li>
  <li>Put investment decisions with a small committee, not the whole board.</li>
  <li>Report to donors once a year: value, what you spent and what it funded.</li>
  <li>Follow donors' restrictions on their gifts.</li>
</ul>

<h2>Why it matters</h2>
<p>A masjid that depends only on Ramadan fundraising is always one bad year away from cutting programs. An endowment, even a small one to start, turns generosity into something permanent. That's the idea behind waqf, and it works just as well today.</p>
<p>If your organization wants help writing its investment policy, <a href="mailto:info@muslim.finance">email us</a>.</p>
"""),

# ------------------------------------------------------------------ 8
dict(
slug="esa-vs-529-vs-custodial",
title="ESA vs 529 vs custodial account for Muslim families",
h1="ESA vs 529 vs custodial account: saving for your kids' education",
desc="Coverdell ESA, 529 plan or custodial account? How each works, their limits and tax benefits, and which gives Muslim families halal investment options.",
section="kids", section_name="Saving for your kids",
short="If your income is under the limit, start with a Coverdell ESA: it grows tax-free and you can hold halal funds like Amana's. Above the limit, or for more than $2,000 a year, add a custodial account. A 529 has big tax benefits but most state plans offer few or no halal funds.",
related=["custodial-account-vs-savings-account","halal-etfs-compared","two-checking-accounts","zakat-on-stocks-and-401k"],
body="""
<p>Most parents hear "open a 529" and stop there. For Muslim families the question is different, because the account only helps if you can invest it in something halal. Here's how the three main options compare.</p>

<div class="table-scroll"><table class="wide">
  <tr><th></th><th>Coverdell ESA</th><th>529 plan</th><th>Custodial (UTMA/UGMA)</th></tr>
  <tr><td>Tax benefit</td><td>Grows tax-free for education</td><td>Grows tax-free for education; many states also give a tax deduction</td><td>None, beyond a small amount taxed at the child's rate</td></tr>
  <tr><td>Yearly limit</td><td>$2,000 per child, total</td><td>Very high</td><td>None</td></tr>
  <tr><td>Income limit</td><td>Yes: phases out for higher earners</td><td>No</td><td>No</td></tr>
  <tr><td>Halal investments</td><td>Yes, at a provider that offers them (e.g. Amana funds)</td><td>Usually limited to the state's menu; few halal choices</td><td>Yes, anything</td></tr>
  <tr><td>What it can pay for</td><td>School costs, including K-12</td><td>College, some K-12 tuition and more</td><td>Anything for the child</td></tr>
  <tr><td>Who controls it</td><td>You</td><td>You</td><td>The child, at 18 or 21</td></tr>
</table></div>

<h2>Coverdell ESA: the best first stop, if you qualify</h2>
<p>An Education Savings Account lets you put in up to $2,000 a year per child, and the growth is tax-free when it's spent on education. The key advantage for us: you choose the investments. You can open one with <a href="https://www.saturna.com/individual/esa/education-savings-accounts" target="_blank" rel="noopener">Saturna</a> and split it between Amana Income (AMANX) and Amana Growth (AMAGX), then set up an automatic monthly contribution.</p>
<p>The catch is the income limit: eligibility phases out as household income rises (check the current IRS limits), and the money generally has to be used by age 30.</p>

<h2>529 plan: big benefits, few halal options</h2>
<p>529 plans have high limits and real tax breaks, and many states add a deduction. But each plan offers a fixed menu chosen by the state, and most have no Shariah-compliant fund. Before opening one, look at the plan's actual fund list. If there's nothing you're comfortable holding, the tax benefit doesn't help you. Unused 529 money can now also be rolled into the child's Roth IRA, up to a lifetime limit.</p>

<h2>Custodial account: the flexible option</h2>
<p>A custodial account is a brokerage account in your child's name. No income limit, no contribution limit, any investment, and the money can be used for anything that benefits your child, not just school. The trade-offs: no special tax benefit, it counts more heavily against financial aid, and your child takes control at 18 or 21. See <a href="/guides/custodial-account-vs-savings-account">custodial account vs savings account</a> for how much difference it makes.</p>

<h2>What I'd do</h2>
<ol>
  <li>Under the income limit: open an ESA and contribute up to $2,000 a year per child, in halal funds.</li>
  <li>Want to save more, or over the limit: add a custodial account with a halal stock fund.</li>
  <li>Only consider a 529 if your state's plan offers a fund you're comfortable with.</li>
</ol>
<p>Whichever you choose, the habit matters most: a fixed amount every month, starting as early as you can.</p>
"""),
]

SLUGS = {g["slug"]: g for g in GUIDES}


def page(g):
    url = f"https://muslim.finance/guides/{g['slug']}"
    related = "".join(f'<li><a href="/guides/{s}">{html.escape(SLUGS[s]["title"])}</a></li>' for s in g["related"])
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
          "url": url, "author": [{"@type": "Person", "name": "Safeer Mohiuddin"}, {"@type": "Person", "name": "Umer Khan"}],
          "publisher": {"@type": "Organization", "name": "muslim.finance", "url": "https://muslim.finance/"}}
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(g['title'])} | muslim.finance</title>
<meta name="description" content="{html.escape(g['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html.escape(g['h1'])}">
<meta property="og:description" content="{html.escape(g['desc'])}">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#0f5c57">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/guides/guide.css">
<script type="application/ld+json">{json.dumps(ld)}</script>
{POSTHOG}
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/">muslim.finance</a>
  <a class="back" href="/#{g['section']}">← The full guide</a>
</div></header>
<main class="wrap">
<article>
  <p class="crumb"><a href="/">muslim.finance</a> / <a href="/#{g['section']}">{g['section_name']}</a></p>
  <h1>{html.escape(g['h1'])}</h1>
  <p class="byline">By Safeer Mohiuddin and Sh. Umer Khan</p>
  <div class="tldr"><b>Short answer</b>{html.escape(g['short'])}</div>
{g['body'].strip()}
  <div class="cta">
    <p>New posts on halal personal finance and investing, a few times a month.</p>
    <a class="btn" href="https://101finance.substack.com" target="_blank" rel="noopener">Get our newsletter</a>
  </div>
  <section class="related">
    <h2>Keep reading</h2>
    <ul>{related}</ul>
  </section>
</article>
</main>
<footer><div class="wrap">
  <p>This guide is general information, not personal financial, tax or religious advice. Any investment can lose value.</p>
  <p><a href="/">muslim.finance</a> · <a href="mailto:info@muslim.finance">Questions or feedback?</a></p>
</div></footer>
</body>
</html>
"""


for g in GUIDES:
    (OUT / f"{g['slug']}.html").write_text(page(g))
    print(g["slug"], "review" if g.get("review") else "")

# Sitemap
urls = ["https://muslim.finance/"] + [f"https://muslim.finance/guides/{g['slug']}" for g in GUIDES]
(OUT.parent / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(OUT.parent / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: https://muslim.finance/sitemap.xml\n")
