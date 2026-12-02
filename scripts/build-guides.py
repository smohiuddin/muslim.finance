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
desc="Why a high-yield savings account is really a loan to a bank, where to keep your emergency fund and short-term cash instead, and why a real halal alternative doesn't exist yet.",
section="basics", section_name="Basics",
short="Not really. A high-yield savings account pays you interest for lending your money to the bank. Keep your emergency fund and anything you need in the next year in a regular account, and invest for long-term goals instead.",
related=["two-checking-accounts","halal-funds-we-recommend","psychology-of-money-muslims","custodial-account-vs-savings-account"],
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

<h2>Money for the next year: keep it out of the market</h2>
<p>Anything you'll need within about 12 months shouldn't be in the stock market, halal or not. Markets can drop 20% in a few months, and you don't want to be forced to sell at the bottom to pay for a car or Hajj. A plain account is fine here too.</p>

<h2>Money for long-term goals: invest it</h2>
<p>In an ethical finance system, to receive a reward you have to take part in the risk. So the halal way to grow money isn't a better savings rate. It's investing. For long-term goals like a down payment or retirement, I invest, and the easiest place to start is passively investing in halal funds. See <a href="/guides/halal-funds-we-recommend">the halal funds we recommend</a>.</p>

<h2>Why there's no perfect product yet</h2>
<p>One of the most critical pieces of a debt-free financial system is a savings account alternative: low risk, low volatility, a modest return and easy to get your money out. All of the options today are either debt-based or not different enough. I think it's one of the most important gaps in Muslim finance.</p>
<p>Until it's filled, keep it simple: a plain account for the next 12 months, and invest for anything longer.</p>
"""),

# ------------------------------------------------------------------ 2
dict(
slug="psychology-of-money-muslims",
title="The Psychology of Money: lessons for Muslims",
h1="The Psychology of Money: what to take from it as a Muslim",
desc="Why The Psychology of Money by Morgan Housel is the first money book we'd hand anyone, its main lessons, and how I put them into practice.",
section="investing", section_name="Investing",
short="If you read one book on money, make it The Psychology of Money by Morgan Housel. It's short, it isn't about spreadsheets, and it's critical to understanding the role your behaviour plays in money and investing.",
related=["two-checking-accounts","halal-funds-we-recommend","halal-high-yield-savings-account","masjid-nonprofit-endowment"],
body="""
<p>If I could hand a 22-year-old one book on money, it would be <a href="https://www.amazon.com/Psychology-Money-Timeless-lessons-happiness/dp/0857197681" target="_blank" rel="noopener">The Psychology of Money</a> by Morgan Housel. It isn't about picking stocks or building a budget. It's about how you behave with money, which matters far more than how much you know about it.</p>
<p>Here are the ideas I keep coming back to, in my own words, and where I see them in our tradition.</p>

<h2>1. How you behave matters more than how smart you are</h2>
<p>Plenty of people who know a lot about finance end up broke, and plenty with no training end up comfortable. The difference is behaviour: spending less than you earn, staying patient, not panicking. That's encouraging, because behaviour is something anyone can work on.</p>

<h2>2. Know what "enough" is</h2>
<p>Housel's sharpest point is that the hardest financial skill is getting the goalpost to stop moving. People who already have plenty risk it all chasing more.</p>

<h2>3. Time is the most powerful force in investing</h2>
<p>Most of the great investing results in history come from ordinary returns held for a very long time. Consistency and starting early beat finding the perfect stock. In practice: invest a fixed amount every month, and leave it alone.</p>

<h2>4. Leave room for error</h2>
<p>Plans fail. The book argues for a margin of safety: savings you don't touch, less debt than you could take on, and never betting everything on one outcome. Avoiding debt does a lot of this work for you. Debt is a psychological weight, not just a financial one, and it takes away the room you'd need when things go wrong.</p>

<h2>5. Money's best use is control over your time</h2>
<p>The real return on savings is freedom: to take a job you care about, to be with family, to say no. That's a healthier reason to save than a number on a screen.</p>

<h2>6. Respect other people's time horizons</h2>
<p>Prices move every day because of people with very different goals from yours. A trader's panic shouldn't change the plan of a family investing for 20 years. Know your own horizon and ignore the noise.</p>

<h2>My three takeaways</h2>
<ul>
  <li><b>Understand the psychology of money.</b> Your behaviour drives how you save, spend and invest.</li>
  <li><b>Financial peace comes from a system,</b> not from tracking every dollar. Mine is two separate bank accounts.</li>
  <li><b>Keep a balance between stingy and lavish,</b> so money works for you instead of the other way around.</li>
</ul>

<h2>Where to go from here</h2>
<p>Read the book, then put the ideas into a simple system: a <a href="/guides/two-checking-accounts">two-account setup</a> so you don't track every dollar, a fixed monthly investment in a <a href="/guides/halal-funds-we-recommend">halal fund</a>, and a set share of your income for giving.</p>
"""),

# ------------------------------------------------------------------ 3
dict(
slug="custodial-account-vs-savings-account",
title="Custodial account vs savings account for kids",
h1="A custodial account vs a savings account for your kids",
desc="Why a kids' brokerage (custodial) account can grow to more than double a savings account over 18 years, how UTMA/UGMA accounts work, and how to invest one halal.",
section="kids", section_name="Saving for your kids",
short="$100 a month for 18 years is $21,600 in an account that earns nothing. The same $100 in a halal stock fund growing at 8% a year becomes roughly $48,000. A custodial brokerage account is how you do that in your child's name.",
related=["esa-vs-529-vs-custodial","halal-funds-we-recommend","two-checking-accounts","psychology-of-money-muslims"],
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
<p>Use the same halal funds we recommend for any long-term investing: SPUS, or Amana Growth (AMAGX) and Amana Income (AMANX). See <a href="/guides/halal-funds-we-recommend">the halal funds we recommend</a>. Set up an automatic monthly contribution and leave it alone.</p>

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
slug="halal-funds-we-recommend",
title="The halal funds we recommend: SPUS and Amana",
h1="Which halal funds should I invest in?",
desc="The halal funds Sh. Umer and Safeer recommend (SPUS, Amana Growth and Amana Income), what's in Safeer's public portfolio, and how to start investing in them.",
section="investing", section_name="Investing",
short="Sh. Umer highly recommends SPUS. Safeer also recommends Amana Growth (AMAGX) and Amana Income (AMANX), and his own portfolio is public if you want to invest alongside him. Most of your money should be in funds, not individual stocks.",
related=["psychology-of-money-muslims","custodial-account-vs-savings-account","two-checking-accounts","zakat-on-stocks-and-401k"],
body="""
<p>For decades, halal investing in the US meant the Amana mutual funds. Then Shariah-filtered ETFs came along in the 2000s. Today there are more choices than most people need. Here are the ones we actually recommend.</p>

<h2>How a halal fund works</h2>
<p>A halal fund starts from a normal list of companies and removes the ones that don't qualify, such as businesses in prohibited industries and companies with too much debt. What's left is still a basket of many real businesses. An index fund also adjusts on its own: as a company like Apple grows, its share of the fund grows, so the index makes the buying decisions for you instead of you managing it.</p>

<h2>Our picks</h2>
<div class="box">
  <h3>SPUS</h3>
  <p>Shaykh Umer highly recommends SPUS, a Shariah-screened fund of large US companies.</p>
  <h3>Amana Growth (AMAGX) and Amana Income (AMANX)</h3>
  <p style="margin:0">Safeer recommends these alongside SPUS. Amana Growth invests more aggressively, mostly in tech companies. Amana Income invests in stable, dividend-paying companies. They're also what we suggest for a kids' ESA, split 50/50.</p>
</div>

<h2>What Safeer invests in</h2>
<p>My <a href="https://m1.finance/gaua-1u2MbQ7" target="_blank" rel="noopener">portfolio is public</a>, and you can invest alongside me. About 65% is the top of QQQ (the biggest Nasdaq companies, mostly tech) with non-compliant stocks filtered out using Zoya. The other 35% is a few handpicked tech stocks. If you do follow it, subscribe to the newsletter so you get updates when it changes.</p>

<h2>Funds over individual stocks</h2>
<p>Index and mutual funds have historically done better than a hand-picked basket of stocks, so put most of your money in funds. If you do want to check whether a stock is halal, <a href="https://zoya.finance" target="_blank" rel="noopener">Zoya</a> helps.</p>

<h2>How to start</h2>
<ul>
  <li><b>Start small.</b> I think the easiest place to start is passively investing in the stock market. You can start with $10 to $100.</li>
  <li><b>Invest every month, automatically.</b> Nobody can time the market. Set up automatic monthly contributions for most of your investing budget.</li>
  <li><b>Stay long term, and stick with it.</b> The extra fraction of a percent from optimizing is nothing next to the cost of abandoning your plan in a downturn.</li>
</ul>

<h2>In a 401(k)</h2>
<p>If your 401(k) only offers a handful of Vanguard funds, pick the most tech-heavy, stock-based fund. If it's with Fidelity, you may be able to open a BrokerageLink account and buy the funds above.</p>
"""),

# ------------------------------------------------------------------ 5
dict(
slug="two-checking-accounts",
title="How to save money automatically with two checking accounts",
h1="Two checking accounts: how to save without tracking every dollar",
desc="A simple system for saving and giving: split your paycheck between two checking accounts so you never have to track every dollar. With a worked example.",
section="basics", section_name="Basics",
short="Split your paycheck: about two-thirds goes to an account that pays every bill, and the rest goes to a second account you don't spend from. From the second account you give, save and invest. No daily tracking, no budgeting app.",
related=["halal-high-yield-savings-account","psychology-of-money-muslims","custodial-account-vs-savings-account","halal-funds-we-recommend"],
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
  <li><b>Giving:</b> about 11% of my income.</li>
  <li><b>Savings:</b> an emergency fund of about three months of expenses first, plus anything I'll need in the next year. See <a href="/guides/halal-high-yield-savings-account">where to keep it</a>.</li>
  <li><b>Investing:</b> a fixed amount every month into a <a href="/guides/halal-funds-we-recommend">halal fund</a>. Even $10 a month builds the habit.</li>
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
short="Zakat is 2.5% of zakatable wealth you've held for a lunar year above the nisab. How it applies to stocks, funds and retirement accounts depends on how you hold them, and scholars differ. Sh. Umer walks through it in his Zakat for Investors session, and the calculators below do the math.",
related=["masjid-nonprofit-endowment","halal-funds-we-recommend","two-checking-accounts","custodial-account-vs-savings-account"],
review=True,
body="""
<p>Zakat on cash is simple. Zakat on investments is where most people get stuck, because a share of a fund isn't cash and a 401(k) isn't money you can spend today. Here's how the main approaches work. For a full walkthrough, watch Sh. Umer's session below.</p>
""" + watch("yxCv4vqX6Zc", "Zakat for Investors", "Sh. Umer") + """

<h2>The basics</h2>
<ul>
  <li><b>Rate:</b> 2.5% of your zakatable wealth.</li>
  <li><b>When:</b> once a lunar year (hawl), on a date you choose and keep.</li>
  <li><b>Threshold:</b> only if your total zakatable wealth is above the nisab, the value of a set amount of gold or silver.</li>
</ul>

<h2>Stocks, ETFs and mutual funds</h2>
<p>Scholars generally separate two kinds of investor.</p>
<h3>If you trade (buy to sell soon)</h3>
<p>Your shares are treated like trade goods: pay 2.5% on their full market value on your zakat date.</p>
<h3>If you hold for the long term</h3>
<p>This is most people investing in index funds. When you hold for growth, you aren't trading the shares. You own a slice of companies. Many contemporary scholars allow you to pay zakat only on the zakatable assets of those companies (their cash, receivables and inventory), in proportion to your shares, rather than on the full market value.</p>
<p>That's hard to work out yourself. The calculators below estimate it for you, and Sh. Umer walks through how to apply it in his session above.</p>

<h2>401(k), IRA and other retirement accounts</h2>
<p>Here scholars differ more, because you can't freely use the money until retirement without taxes and penalties. The main views:</p>
<ol>
  <li><b>Pay each year on what you could access today:</b> the balance minus the early-withdrawal penalty and the taxes you'd owe. Then apply the same stock rule as above to what's left.</li>
  <li><b>Pay when you get access,</b> treating the money as not fully in your possession until then. Some say to pay once for the past years at that point; others say to pay from then on.</li>
</ol>
<p>A Roth account has an extra detail: contributions (not gains) can usually be withdrawn without penalty, so they're more clearly yours. A Roth account can also reduce your zakat burden over time.</p>

<h2>Calculators that help</h2>
<ul>
  <li><a href="https://www.seemyzakat.com" target="_blank" rel="noopener">See My Zakat</a>: a complete calculator for all kinds of wealth.</li>
  <li><a href="https://app.zoya.finance/zakat" target="_blank" rel="noopener">Zoya</a>: built for stocks, ETFs and mutual funds.</li>
</ul>

<h2>Paying it</h2>
<p>We recommend <a href="http://charityvest.org" target="_blank" rel="noopener">CharityVest</a> to streamline your giving through a donor-advised fund. It also makes it easy to donate stocks, which lets you deduct the full market value and avoid capital gains tax from selling the shares.</p>
"""),

# ------------------------------------------------------------------ 7
dict(
slug="masjid-nonprofit-endowment",
title="Endowments for masjids and Muslim nonprofits",
h1="Endowments for masjids and Muslim nonprofits",
desc="Endowments have been core to Muslim tradition for centuries, yet most US masjids and nonprofits get almost no guidance on running one. Why that matters, and where to start.",
section="giving", section_name="Charity and zakat",
short="An endowment keeps the money it's given, invests it, and spends from it over time so the gift lasts. Most Muslim nonprofits in the US get almost no education on running one. Start with a written investment policy statement.",
related=["zakat-on-stocks-and-401k","halal-funds-we-recommend","psychology-of-money-muslims","two-checking-accounts"],
body="""
<p>Muslim nonprofits in the US get almost no education on how to run an endowment, even though endowments have been core to our faith and traditions for centuries. Waqf funded schools, hospitals, wells and masjids that served communities for generations.</p>

<h2>What an endowment is</h2>
<p>An endowment is money given to be kept, not spent. It's invested, and the organization spends from it over time, so the gift keeps supporting the mission long after it was made. That's different from a building fund or a reserve that's meant to be spent.</p>

<h2>Where to start: an investment policy statement</h2>
<p>An investment policy statement (IPS) is a short document the board approves that sets out how the endowment is invested, how much is spent from it, and who makes the decisions. It turns investing from a debate at every board meeting into a set of agreed rules.</p>
<p>In 2024 I started a nonprofit that helps endowments with best practices and an IPS template, customized for each organization. If your masjid or nonprofit wants help, <a href="mailto:info@muslim.finance">email us</a>.</p>
"""),

# ------------------------------------------------------------------ 8
dict(
slug="esa-vs-529-vs-custodial",
title="ESA vs 529 vs custodial account for Muslim families",
h1="ESA vs 529 vs custodial account: saving for your kids' education",
desc="Coverdell ESA, 529 plan or custodial account? How each works, their limits and tax benefits, and which gives Muslim families halal investment options.",
section="kids", section_name="Saving for your kids",
short="If your income is under the limit, open a Coverdell ESA: it grows tax-free and you can invest it 50/50 in Amana Income and Amana Growth. Above the limit, create a custodial account. Most 529 plans don't have good investment options.",
related=["custodial-account-vs-savings-account","halal-funds-we-recommend","two-checking-accounts","zakat-on-stocks-and-401k"],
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
<p>529 plans have high limits and real tax breaks, and many states add a deduction. But I think most 529s don't have good investment options, because the menu is set by the state, and few include a Shariah-compliant fund.</p>

<h2>Custodial account: the flexible option</h2>
<p>A custodial account is a brokerage account in your child's name. No income limit, no contribution limit, any investment, and the money can be used for anything that benefits your child, not just school. The trade-offs: no special tax benefit, it counts more heavily against financial aid, and your child takes control at 18 or 21. See <a href="/guides/custodial-account-vs-savings-account">custodial account vs savings account</a> for how much difference it makes.</p>

<h2>What I'd do</h2>
<ol>
  <li>Under the income limit: open an ESA with Saturna and invest 50/50 in Amana Income and Amana Growth.</li>
  <li>Over the limit: create a custodial account.</li>
</ol>
<p>Either way, set up automatic monthly contributions once the account is open.</p>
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
