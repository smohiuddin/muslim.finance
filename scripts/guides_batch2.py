"""Second batch of hidden guides (topics 9-40 of docs/guide-ideas.md), plus the
rewritten zakat guide. Imported by build-guides.py; edit here, then rebuild.

Every recommendation traces to something Safeer or Sh. Umer said. Sources:
- [IPW] Sh. Umer, "Islamic Principles of Wealth" session and slides, Dec 2025
- [IPF] Safeer, "Intro to Personal Finance for Muslims" deck
- [HPIP] "Building a High Performance Investment Portfolio" session, Sh. Umer and Safeer
- [ZEI] "Zakat Essentials for Investors" session, Feb 2025
- [MF] the muslim.finance main page (Safeer's original guide)
- [Oscar] Safeer's posts and notes
"""


def watch(vid, title, meta):
    return (f'<a class="watch" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">'
            f'<img src="https://i.ytimg.com/vi/{vid}/mqdefault.jpg" alt="" loading="lazy" width="320" height="180">'
            f'<span><b>Watch</b><span class="t">{title}</span><span class="m">{meta}</span></span></a>')


W_WEALTH = watch("O2xybIR9jzA", "Islamic Principles of Wealth", "Sh. Umer · 1 hr 16 min")
W_MONEY = watch("XoDydlcs2XQ", "Practical Guide to Essentials of Money Management", "Safeer · 44 min")
W_PORTFOLIO = watch("06yuCTuoavA", "Building a High Performance Portfolio", "Sh. Umer and Safeer · 1 hr 58 min")
W_ZAKAT = watch("yxCv4vqX6Zc", "Zakat for Investors", "Sh. Umer")

ZOYA_ZAKAT = '<a href="https://zakat.zoya.finance" target="_blank" rel="noopener">Zoya\'s free zakat calculator</a>'
CHARITYVEST = '<a href="http://charityvest.org" target="_blank" rel="noopener">CharityVest</a>'
SHEET = '<a href="https://docs.google.com/spreadsheets/d/1y9zoInwUcup3vvZ9SqTnWdiNiY3KTtrsc2E_G9YS9W8/copy" target="_blank" rel="noopener">Google Sheet template</a>'

# ---------------------------------------------------------------- zakat (rewrite of guide 6)
ZAKAT_STOCKS = dict(
slug="zakat-on-stocks-and-401k",
title="Zakat on stocks, 401(k)s and retirement accounts",
h1="How to calculate zakat on stocks, ETFs and your 401(k)",
desc="Sh. Umer's guidance on zakat for investors: you pay on a company's idle wealth, not the full value of your shares, and a 401(k) is treated like stocks. With a free calculator.",
section="giving", section_name="Charity and zakat",
short="For long-term investors, zakat on a stock or fund isn't 2.5% of its full value. You pay on your share of the company's idle wealth: its cash, receivables and inventory. Sh. Umer treats a 401(k) like any other stocks. Zoya's free web calculator does the math.",
related=["zakat-productive-wealth","growth-vs-income-and-zakat","is-bitcoin-halal","donor-advised-funds-muslims"],
review=True,
body="""
<p>Zakat on cash is simple. Zakat on investments is where most people get stuck, because a share of a fund isn't cash and a 401(k) isn't money you can spend today. This is how Sh. Umer explains it, from his talks and his answers to investors' questions.</p>
""" + W_ZAKAT + """

<h2>The basics</h2>
<ul>
  <li><b>Rate:</b> 2.5% a year.</li>
  <li><b>On what:</b> your idle wealth, the money that isn't being put to use. Your home, car, furniture and clothes don't count. (Why? See <a href="/guides/zakat-productive-wealth">zakat and productive wealth</a>.)</li>
  <li><b>When:</b> once a year, on your zakat due date. Whatever is in your bank account that day is zakatable, including any dividends and income that came in during the year.</li>
  <li><b>Threshold (nisab):</b> scholars differ on whether to use the gold or silver nisab. Sh. Umer uses the gold nisab, the value of 85 grams of gold, as many do following Sh. Yusuf al-Qaradawi. It changes with the gold price, and the calculators below show today's value.</li>
  <li><b>Debts:</b> subtract what you owe that's due in the next 30 days, not your whole mortgage or long-term loan. Money you've lent and expect to get back is added.</li>
</ul>

<h2>Stocks, ETFs and mutual funds</h2>
<p>A share is part ownership of a business. Sh. Umer's example is an ice cream shop: the building, the freezers and the ice cream machines are being used to earn income, so there's no zakat on them. The cash in the register, the ice cream about to be sold and the money customers owe the shop are zakatable.</p>
<p>So as a long-term investor you pay zakat on your share of each company's cash, receivables and inventory, not on the full market value of your shares. The Fiqh Council of North America has a <a href="https://fiqhcouncil.org" target="_blank" rel="noopener">fatwa on zakat on stocks</a> that explains the reasoning.</p>
<div class="box">
  <h3>What that means in practice</h3>
  <p style="margin:0">In our portfolio session we estimated zakat on a stock fund at roughly 0.3% of its value a year, compared with 2.5% on cash. Your number depends on what you own, so use a calculator.</p>
</div>
<p><b>If you trade</b> (buying to sell soon), your shares are more like merchandise, and you pay 2.5% on their full value. Calculators ask whether each holding is long-term or short-term for this reason.</p>

<h2>401(k), IRA and other retirement accounts</h2>
<p>Asked about a 401(k), Sh. Umer said it's treated just like stocks, generally speaking. Use the same calculator on the funds inside it. It's due every year, not only when you retire, and amounts that haven't vested yet owe nothing. You can pay it from other money. The nisab and which debts to subtract are in <a href="/guides/zakat-nisab-debts-and-401k">zakat: nisab, debts and your 401(k)</a>.</p>

<h2>Calculate it</h2>
<ul>
  <li>""" + ZOYA_ZAKAT + """: Sh. Umer's recommendation. Enter your holdings, or upload a CSV, and mark each as long-term or short-term. It's the only free zakat calculator for stocks he knows of. (Connecting your brokerage automatically is a paid feature of the Zoya app.)</li>
  <li><a href="https://www.seemyzakat.com" target="_blank" rel="noopener">See My Zakat</a>: a complete calculator for the rest of your wealth.</li>
</ul>

<h2>Paying it</h2>
<p>We recommend """ + CHARITYVEST + """ to streamline your giving. See <a href="/guides/donor-advised-funds-muslims">donor-advised funds</a> and <a href="/guides/donate-stock-instead-of-cash">donating stock instead of cash</a>.</p>
""")


GUIDES2 = [
# ================================================================ BASICS
dict(
slug="split-your-paycheck",
title="How to split your paycheck: living, giving, saving, investing",
h1="How to split your paycheck as a Muslim",
desc="A simple way to divide each paycheck: two-thirds to living expenses, and the last third split between giving, saving and investing. Set it up once and let it run.",
section="basics", section_name="Basics",
short="I put about two-thirds of my take-home pay toward living expenses and split the last third evenly: about 11% to giving (zakat and sadaqah), 11% to investing and 11% to savings. If you can't afford that yet, keep the order and shrink the numbers.",
related=["two-checking-accounts","budgeting-golden-mean","emergency-fund-without-interest","how-to-start-investing-muslim"],
body="""
<p>Most money advice starts with tracking every dollar. I'd rather you decide the big split once and automate it. Here's mine.</p>

<div class="box">
  <h3>My split (after taxes)</h3>
  <div class="table-scroll"><table>
    <tr><th>Share</th><th>Goes to</th></tr>
    <tr><td class="num">⅔</td><td>Living expenses: needs and wants</td></tr>
    <tr><td class="num">11%</td><td>Giving: zakat and sadaqah</td></tr>
    <tr><td class="num">11%</td><td>Investing</td></tr>
    <tr><td class="num">11%</td><td>Saving</td></tr>
  </table></div>
</div>

<h2>Why giving comes first in the third</h2>
<p>Giving is a pillar, not what's left over. Zakat is obligatory and sadaqah is voluntary, and the best deeds are the consistent ones. Automating it means you give every month without deciding to.</p>

<h2>Saving vs investing</h2>
<p>Savings are for short-term goals: an emergency fund, a car, Hajj. Investing is for long-term ones: a home down payment, retirement. Keep them separate so a market drop never touches money you need this year.</p>

<h2>If the numbers don't work yet</h2>
<p>These are post-tax numbers, and only if you can afford them. If living expenses take more than two-thirds, keep the same order (give, save, invest) and start with smaller amounts. And remember there's a limit to how much you can cut costs, but no limit to how much you can grow your income.</p>

<h2>Make it automatic</h2>
<p>Use <a href="/guides/two-checking-accounts">two checking accounts</a>: your expenses account gets two-thirds of each paycheck, and a second "future" account gets the rest. Giving, saving and investing all run from the second account on autopilot.</p>
""" + W_MONEY,
),

dict(
slug="start-with-100-dollars",
title="Only have $100 saved? Here's where to start",
h1="Only have $100 saved? That's where to start",
desc="You don't need a lot of money to start. The six steps to financial peace, in order, and what to do with your first $100.",
section="basics", section_name="Basics",
short="Start with a budget and a habit, not a big number. Follow the six steps in order: budget, save, clear debt, get your 401(k) match, set goals, invest. You can start investing with $10 to $100.",
related=["split-your-paycheck","emergency-fund-without-interest","pay-off-debt-before-investing","how-to-start-investing-muslim"],
body="""
<p>Plenty of people put off "getting their finances in order" until they have more money. The order matters more than the amount. These are the six steps from the main guide, and you start at the first one you haven't done yet.</p>

<ol>
  <li><b>Budget.</b> Know where your money goes. Budget and save first, then invest.</li>
  <li><b>Save.</b> Aim to save part of every paycheck, automatically. <a href="/guides/two-checking-accounts">Here's how</a>.</li>
  <li><b>Clear debt.</b> <a href="/guides/pay-off-debt-before-investing">Pay off debt before you invest</a>.</li>
  <li><b>Get the 401(k) match.</b> If your employer matches contributions, that's free money.</li>
  <li><b>Set goals.</b> A house, tuition, Hajj. Know what you're saving for.</li>
  <li><b>Invest.</b> Simple, halal and long term.</li>
</ol>

<h2>What to do with $100</h2>
<ul>
  <li><b>If you don't have a budget yet,</b> make one this week. The $100 waits.</li>
  <li><b>If you have no savings,</b> the $100 is the start of your <a href="/guides/emergency-fund-without-interest">emergency fund</a>.</li>
  <li><b>If you're through the first steps,</b> invest it. I think the easiest place to start is passively investing in the stock market, and you can start with $10 to $100 in a <a href="/guides/halal-funds-we-recommend">halal fund</a>.</li>
</ul>

<h2>The habit is the point</h2>
<p>A small automatic amount every month beats a big one-time decision you keep putting off. Set it up once, then grow it as your income grows.</p>
""" + W_MONEY,
),

dict(
slug="emergency-fund-without-interest",
title="Emergency fund: how much, and where to keep it without interest",
h1="Emergency fund: how much, and where to keep it without interest",
desc="How big a Muslim's emergency fund should be, where to keep it without earning interest, and what to do with cash beyond it.",
section="basics", section_name="Basics",
short="Keep about three months of expenses as an emergency fund, plus anything you'll need in the next year, in a checking account that doesn't pay interest. Cash above that is better invested: Sh. Umer points out idle cash loses 2.5% a year to zakat.",
related=["halal-high-yield-savings-account","two-checking-accounts","start-with-100-dollars","zakat-productive-wealth"],
body="""
<p>An emergency fund is what stops a car repair or a lost job from turning into debt. The question for Muslims is where to keep it, since most "high-yield" savings accounts pay interest.</p>

<h2>How much</h2>
<ul>
  <li><b>About three months of expenses</b> to start. Sh. Umer notes people generally keep three, six or nine months, and that it's perfectly fine to protect your hard-earned money this way.</li>
  <li><b>Plus anything you'll need within 12 months:</b> tuition, a wedding, a down payment. Money you need this year shouldn't be in the stock market.</li>
</ul>

<h2>Where to keep it</h2>
<p>A plain checking account that doesn't pay interest. If you use the <a href="/guides/two-checking-accounts">two-account system</a>, your emergency fund lives in the second account, and you borrow from it and pay it back when something comes up. For why we don't use interest-bearing savings accounts and what the alternatives are, see <a href="/guides/halal-high-yield-savings-account">halal alternatives to a high-yield savings account</a>.</p>

<h2>Don't keep too much</h2>
<p>Cash sitting in a bank isn't doing anything. Sh. Umer's advice is to take what's above roughly six to twelve months and invest it so it provides some benefit. Zakat pushes the same way: you pay 2.5% on idle cash every year, so $100 left alone becomes $97.50, then about $95, and keeps shrinking.</p>
""" + W_WEALTH,
),

dict(
slug="pay-off-debt-before-investing",
title="Pay off debt before investing (but still invest $10 a month)",
h1="Should I pay off debt or invest first?",
desc="Why to clear debt before you invest, how to keep the investing habit alive while you do, and the order of steps that gets you there.",
section="basics", section_name="Basics",
short="Pay off debt before you invest: that's step three of the six. While you're paying it down, keep a tiny automatic investment, even $10 a month, so the habit is there when the debt is gone.",
related=["why-debt-weighs-on-you","start-with-100-dollars","split-your-paycheck","how-to-start-investing-muslim"],
body="""
<p>In the six steps to financial peace, clearing debt comes before investing. Interest-based debt works against you every month, and the riba you're paying is something we want out of your life anyway. Get rid of it first.</p>

<h2>The order</h2>
<ol>
  <li>Budget.</li>
  <li>Build a small <a href="/guides/emergency-fund-without-interest">emergency fund</a>, so the next surprise doesn't go on a card.</li>
  <li>Put every extra dollar toward debt.</li>
  <li>Get your employer's 401(k) match. It's free money.</li>
  <li>Then invest.</li>
</ol>

<h2>Why still invest $10 a month</h2>
<p>Paying off debt can take years. If you wait to start investing until it's all gone, you'll be starting from zero, with no habit. Even $10 a month builds the habit: the account exists, the transfer is automatic, and when the debt is paid you just raise the number.</p>

<h2>Student loans</h2>
<p>If you have student loans, the main guide lists <a href="http://acceducate.org" target="_blank" rel="noopener">A Continuous Charity</a> as a resource.</p>

<h2>Once it's gone</h2>
<p>Send what you were paying on debt into your <a href="/guides/split-your-paycheck">giving, saving and investing</a>. You were already living without that money, so you won't miss it.</p>
""",
),

dict(
slug="why-debt-weighs-on-you",
title="Why Islam forbids riba: debt vs partnership",
h1="Why is riba forbidden? Debt vs partnership, in plain numbers",
desc="Sh. Umer's simple case studies on why riba is about more than a rule: interest-based debt is unjust to the borrower, creates conflicts of interest, and does the same thing in a mortgage.",
section="basics", section_name="Basics",
short="Riba isn't forbidden only because Allah said so. Sh. Umer shows why it's unjust: a lender gets back $110 whether the borrower's business doubles or goes to zero. A partner shares in both the profit and the loss.",
related=["pay-off-debt-before-investing","how-to-start-investing-muslim","is-this-stock-halal","psychology-of-money-muslims"],
review=True,
body="""
<p>Riba is usually translated as interest, or usury: lending money and requiring it back, guaranteed, plus something extra. It's one of the gravest sins in Islam. A lot of people think that's the whole story. In his talks on wealth and on Islamic mortgages, Sh. Umer walks through simple examples of why it's more than that.</p>
""" + W_WEALTH + """

<h2>What the prohibition protects against</h2>
<p>Sh. Umer sums it up in three words:</p>
<ul>
  <li><b>Injustice:</b> one side is guaranteed a gain.</li>
  <li><b>Oppression:</b> the risk is pushed onto the weaker side.</li>
  <li><b>Unfairness:</b> a reward without any exposure.</li>
</ul>

<h2>Debt is unfair to one side</h2>
<p>Say you lend someone $100 at 10% to start a business.</p>
<ul>
  <li>If the business does well and the $100 becomes $200, you get $110. They keep $90.</li>
  <li>If the business fails and the $100 becomes $0, you still get $110. They lose everything and owe you more.</li>
</ul>
<p>The lender's return is guaranteed no matter what happens to the person doing the work. That's the injustice.</p>

<h2>Partnership shares the outcome</h2>
<p>Now say you invest $100 as a partner instead. If the business doubles, you both share the gain. If it fails, you both share the loss. Your interests are aligned: you both want the business to do well. In Islamic finance, profits and losses should be shared. That's why ethical finance means equity and partnership, not lending at interest.</p>

<h2>Debt creates conflicts of interest</h2>
<p>When a company is financed with debt, the lenders and the owners want different things. Sh. Umer's example is a drug company worth $40 billion, funded with $20 billion from equity investors and $20 billion from lenders. It has one risky research bet: if it works, the company is worth $400 billion; if it fails, it's worth nothing.</p>
<ul>
  <li>The <b>equity investors</b> want to go for it. They share in the upside.</li>
  <li>The <b>lenders</b> just want to get repaid. The most they can ever get is their money back plus interest, so all the bet offers them is the chance to lose.</li>
</ul>
<p>Same company, same decision, opposite interests. In a partnership, everyone who puts money in wants the same thing.</p>

<h2>The same problem in a mortgage</h2>
<p>A mortgage is the same debt, secured against your home. Say you borrow $500,000 to buy a $600,000 home. If you sell it for $700,000, the bank gets back its $500,000 plus interest, say $550,000. If you miss payments and the home is foreclosed and sold for $550,000, the bank still gets its $550,000, and you lose the $100,000 you put in. Either way, the bank's return doesn't depend on how things go for you.</p>
<p>Islamic home financing, and how close each model comes to a real partnership, is covered on neeyah.com: <a href="https://neeyah.com/learn/halal-mortgages-us" target="_blank" rel="noopener">how halal mortgages work in the US</a>. The options we list are in <a href="/guides/buying-a-home">buying a home</a>.</p>
""" + watch("jGUdGaMrZtI", "How Halal Are Islamic Mortgages?", "Sh. Umer") + """

<h2>What this means for your money</h2>
<ul>
  <li>Avoid investments that are entirely riba: savings accounts, certificates of deposit, bonds, T-bills and treasuries.</li>
  <li>Invest as an owner, in <a href="/guides/is-this-stock-halal">screened stocks</a> and <a href="/guides/halal-funds-we-recommend">halal funds</a>.</li>
  <li>Get out of interest-based debt: <a href="/guides/pay-off-debt-before-investing">pay it off before you invest</a>.</li>
</ul>
""",
),

dict(
slug="cost-of-coupons",
title="The real cost of coupons: grow your income instead",
h1="The real cost of coupons: grow your income instead of cutting costs",
desc="Hunting for deals on every purchase costs more time than most people realize. The math, the questions I ask before I spend, and where to put the energy instead.",
section="basics", section_name="Basics",
short="If you hunt for a $10 deal on one purchase every day, you've traded about 182 hours a year for $3,650. There's a limit to how much you can cut costs, and no limit to how much you can grow your income.",
related=["split-your-paycheck","budgeting-golden-mean","two-checking-accounts","psychology-of-money-muslims"],
body="""
<p>Frugality feels responsible. But time is the one resource you can't earn back, and deal-hunting quietly eats a lot of it.</p>

<h2>The math</h2>
<p>Say you make one purchasing decision every day and spend 30 minutes hunting for a deal that saves $10.</p>
<ul>
  <li>365 days × 30 minutes = 10,950 minutes, or about 182 hours, or more than seven full days.</li>
  <li>365 days × $10 = $3,650.</li>
</ul>
<p>That's about $20 an hour, for work that never compounds. Spending 30 minutes to save $10 is not a winning strategy.</p>

<h2>My principles of spending</h2>
<p>Before I spend, I ask:</p>
<ul>
  <li>Would I still buy this if no one else knew?</li>
  <li>What's the tradeoff between time and money?</li>
  <li>How does this balance now against later?</li>
</ul>

<h2>Where to put the energy instead</h2>
<p>Get your <a href="/guides/two-checking-accounts">system</a> right once, so your saving, giving and investing happen without you. Then put your energy into earning more: a new skill, a better role, a side business. There's a limit to how much you can cut costs. There is no limit to how much you can grow your income.</p>
""" + W_MONEY,
),

dict(
slug="budgeting-golden-mean",
title="Budgeting the Islamic way: between stingy and lavish",
h1="Budgeting the Islamic way: the golden mean",
desc="The Quran describes believers who spend neither excessively nor stingily. What that balance looks like in a real budget, and how to be ambitious and content at the same time.",
section="basics", section_name="Basics",
short="Allah describes the believers as those who, when they spend, are neither extravagant nor stingy but moderate between the two (Quran 25:67). In practice: automate your giving, saving and investing first, then spend what's left without guilt.",
related=["split-your-paycheck","cost-of-coupons","psychology-of-money-muslims","two-checking-accounts"],
body="""
<p>Allah says: "And [they are] those who, when they spend, do not do so excessively or stingily but are ever, between that, [justly] moderate." (Quran 25:67). That verse is the heart of how I think about a budget.</p>

<h2>Wealth isn't the problem</h2>
<p>Sh. Umer makes the point that gathering wealth isn't the problem. The problem is gathering it for no purpose, or letting it distract you ("You are distracted by striving for more and more," 102:1) until you neglect your family, your health or your obligations. Saving for Hajj, a home, your kids' college or retirement is a good intention. And the upper hand, the one that gives, is better than the lower hand.</p>
""" + W_WEALTH + """

<h2>What the middle looks like in a budget</h2>
<ul>
  <li><b>Not stingy:</b> giving is built in, not leftover. I put about 11% of my income toward zakat and sadaqah.</li>
  <li><b>Not lavish:</b> living expenses stay around two-thirds of take-home pay, so the future is funded too.</li>
  <li><b>Then spend freely:</b> whatever is in your expenses account is yours to spend, without tracking every dollar.</li>
</ul>
<p>See <a href="/guides/split-your-paycheck">how to split your paycheck</a> for the full system.</p>

<h2>Ambitious and content</h2>
<p>Sh. Umer's answer to "how do I balance working hard with being content?" is to be content with what's outside your control and still work for more of what's within it. You can be ambitious and content at the same time.</p>
""",
),

# ================================================================ INVESTING
dict(
slug="how-to-start-investing-muslim",
title="How to start investing as a Muslim",
h1="How to start investing as a Muslim",
desc="A beginner's path to halal investing: what to avoid, what to buy, how much to start with, and how to make it automatic.",
section="investing", section_name="Investing",
short="Pick a halal fund, invest a fixed amount every month, and hold it for decades. Avoid anything that's pure interest (savings accounts, CDs, bonds, treasuries). You can start with $10 to $100.",
related=["halal-funds-we-recommend","how-an-index-fund-works","is-this-stock-halal","halal-portfolio-in-10-minutes"],
body="""
<p>Investing as a Muslim isn't complicated. It comes down to a few principles you decide once and stick with.</p>

<h2>1. Decide your principles</h2>
<p>Keep it simple, stick to what you know, and think long term rather than short term. And avoid investments that are entirely riba: Sh. Umer lists savings accounts, certificates of deposit, bonds, T-bills and treasuries. Invest in businesses instead, where you're an owner, after screening out the ones that don't qualify.</p>

<h2>2. Get your basics in place</h2>
<p>Have a budget, an <a href="/guides/emergency-fund-without-interest">emergency fund</a>, and <a href="/guides/pay-off-debt-before-investing">no interest-based debt</a> first. And don't invest money you'll need in the next year.</p>

<h2>3. Pick a halal fund</h2>
<p>Funds, not individual stocks: index and mutual funds have historically done better than a hand-picked basket. Sh. Umer highly recommends SPUS. I also recommend Amana Growth (AMAGX) and Amana Income (AMANX). <a href="/guides/halal-funds-we-recommend">More on our picks</a>.</p>

<h2>4. Automate it</h2>
<p>Nobody can time the market. Set up an automatic monthly contribution, even $10 to $100 to start, and raise it as your income grows.</p>

<h2>5. Hold for decades</h2>
<p>The best investing strategy is one you can stick with: simple, automatic and long term. The market will drop at some point. <a href="/guides/staying-calm-when-markets-drop">That's expected</a>.</p>
""" + W_PORTFOLIO,
),

dict(
slug="how-an-index-fund-works",
title="How an index fund works (explained simply)",
h1="How does an index fund work?",
desc="What an index fund or ETF is, how a halal index fund is built, and why it does the buying and selling for you.",
section="investing", section_name="Investing",
short="An index fund is one purchase that holds many companies at once. It follows a list (the index), and as a company grows, its share of the fund grows too. A halal index fund starts from a normal list and screens out the companies that don't qualify.",
related=["active-vs-passive-investing","spus-vs-amana","halal-funds-we-recommend","consistency-and-compounding"],
body="""
<p>If you've ever wondered what you're actually buying when you buy an "ETF", here's the short version.</p>

<h2>One purchase, many companies</h2>
<p>An index is a list of companies chosen by a rule, like "the largest US companies." An index fund (often an ETF) buys everything on that list for you. So instead of betting on one stock, you own a small slice of many.</p>

<h2>It adjusts on its own</h2>
<p>Most indexes weight each company by its size. Take Apple: as Apple grows, its share of the index grows, so the fund holds more of it automatically. When a company shrinks or drops off the list, the fund holds less or sells it. The index makes the buying and selling decisions instead of you.</p>

<h2>What makes it halal</h2>
<p>A Shariah-screened index starts from a normal list and removes the companies that don't qualify: businesses in prohibited industries, and companies with too much debt. What's left is still a broad basket of real businesses. SPUS, which Sh. Umer highly recommends, works this way. See <a href="/guides/is-this-stock-halal">how screening works</a>.</p>

<h2>Why it's a good place to start</h2>
<ul>
  <li><b>Simple:</b> one fund can be your whole stock portfolio.</li>
  <li><b>Diversified:</b> one company's bad year doesn't sink you.</li>
  <li><b>Automatic:</b> it pairs well with a fixed monthly contribution.</li>
</ul>
""",
),

dict(
slug="active-vs-passive-investing",
title="Active vs passive investing for Muslims",
h1="Active vs passive investing: which is better?",
desc="The difference between an index fund and a managed mutual fund, how halal options fit in each, and how Safeer uses both.",
section="investing", section_name="Investing",
short="Passive funds follow an index; active funds have managers who pick the companies. Both have halal options: SPUS is an index fund, and Amana's funds are managed mutual funds. Either way, funds beat a hand-picked basket of stocks for most people.",
related=["how-an-index-fund-works","spus-vs-amana","halal-funds-we-recommend","sticking-with-a-strategy"],
body="""
<h2>Passive: follow the list</h2>
<p>A passive fund, usually an index fund or ETF, buys whatever is on its index. Nobody decides which companies look promising this year. <a href="/guides/how-an-index-fund-works">How index funds work</a>.</p>

<h2>Active: managers pick</h2>
<p>An active fund, usually a mutual fund, has managers who choose the companies. Amana's funds are halal mutual funds run this way: Amana Growth (AMAGX) invests more aggressively, mostly in tech companies, and Amana Income (AMANX) in stable, dividend-paying companies.</p>

<h2>What we do</h2>
<p>We use both. Sh. Umer highly recommends SPUS, an index fund. I also recommend the two Amana funds, and they're what we suggest for a kids' ESA. My own <a href="/guides/safeers-stock-portfolio">stock portfolio</a> is about 75% the top of QQQ, filtered for compliance with Zoya, and 25% a few handpicked tech stocks.</p>

<h2>What matters more</h2>
<p>The bigger decision isn't active vs passive. It's funds vs picking stocks yourself: index and mutual funds have historically done better than a selected basket of stocks, so put most of your money in funds. And whichever you choose, the best strategy is the one you'll <a href="/guides/sticking-with-a-strategy">stick with</a>.</p>
""",
),

dict(
slug="safeers-stock-portfolio",
title="Safeer's halal stock portfolio, explained",
h1="How I build my own stock portfolio",
desc="What's in Safeer's public stock portfolio (the top of QQQ, filtered, plus a few tech picks), why it's built that way, how it has changed since 2021, and how to copy it.",
section="investing", section_name="Investing",
short="About 75% is the top of QQQ, Nasdaq's 100 biggest companies, with a few filtered out for things like too much debt. The other 25% is a few tech stocks I pick myself. I buy every week. You can copy it, but it won't update itself when I change it.",
related=["active-vs-passive-investing","how-an-index-fund-works","consistency-and-compounding","halal-portfolio-in-10-minutes"],
body="""
<p>I've shared my stock portfolio every year since 2021, first with friends and now in our newsletter. Here's what's in it, why, and how it has changed.</p>

<h2>What's in it</h2>
<ul>
  <li><b>About 75%: the top of QQQ.</b> QQQ is an index of the 100 largest companies on Nasdaq, including the biggest tech companies. I hold the top 75% of it, with a few companies filtered out (too much debt, etc.). I use <a href="https://zoya.finance" target="_blank" rel="noopener">Zoya</a> to check them.</li>
  <li><b>About 25%: a few handpicked stocks</b> across the technology sector.</li>
</ul>
<p>Here's <a href="https://m1.finance/HHzBmLDxgpLE" target="_blank" rel="noopener">my 2025 portfolio</a> on M1.</p>

<h2>Why most of it follows an index</h2>
<p>Active investors statistically do worse than passive investors, and no one can time the market. So most of my portfolio follows the index instead of my guesses. Because QQQ is weighted by size, companies that do well become a bigger share of it, and companies that decline fall out. The index does that pruning for me. <a href="/guides/how-an-index-fund-works">How an index fund works</a>.</p>

<h2>Why so much tech</h2>
<p>I think technology companies will keep performing well over the next few decades. They're growing fast because of the digital landscape, and they have much better profit margins than most businesses.</p>
<p>I care about fundamentals more than hype. In 2023 we saw a big difference between companies with strong fundamentals and those without, and I expect that to continue: the ones with good fundamentals keep growing, and the ones with lofty valuations and little underneath get crushed. As Charlie Munger put it, "A great business at a fair price is superior to a fair business at a great price."</p>

<h2>My one rule: I buy every week</h2>
<p>My secret is simple. I buy every week, whatever the market is doing. Consistency hedges against timing the market. <a href="/guides/consistency-and-compounding">Why consistency beats stock picking</a>.</p>

<h2>How it has changed</h2>
<div class="table-scroll"><table>
  <tr><th>Year</th><th>Top of QQQ, filtered</th><th>Handpicked tech</th></tr>
  <tr><td>2021</td><td class="num">65%</td><td class="num">35%</td></tr>
  <tr><td>2022</td><td class="num">65%</td><td class="num">35%</td></tr>
  <tr><td>2023</td><td class="num">70%</td><td class="num">30%</td></tr>
  <tr><td>2024</td><td class="num">75%</td><td class="num">25%</td></tr>
  <tr><td>2025</td><td class="num">75%</td><td class="num">25%</td></tr>
</table></div>
<p>The approach hasn't changed: mostly the index, a smaller set of picks, and buying every week. Over the years, the index part has grown.</p>

<h2>Copying it</h2>
<p>You can invest alongside me by copying my public portfolio on M1:</p>
<ol>
  <li>Open <a href="https://m1.finance/HHzBmLDxgpLE" target="_blank" rel="noopener">the portfolio link</a>, log in to M1 and click "Save to my account".</li>
  <li>In the M1 app, go to Manage pie, then Edit pie, then the + button.</li>
  <li>Under My Pies, select "Safeer's 2025 Portfolio" and click Done.</li>
</ol>
<p>Two things to know. Your copy won't update itself when I change mine, so you'll need to switch to each new year's version yourself. And switching pies in M1 may create a taxable event, so I list each year's changes in the newsletter if you'd rather update by hand. If you copy it, <a href="https://101finance.substack.com" target="_blank" rel="noopener">subscribe to the newsletter</a> so you get those updates.</p>

<h2>This is only the stock part</h2>
<p>This portfolio is just how I invest in stocks. How much of your money goes into stocks at all, versus real estate and cash, depends on when you'll need it. <a href="/guides/halal-portfolio-in-10-minutes">Set that first</a>. And if you'd rather hold one simple fund, Sh. Umer highly recommends SPUS. See <a href="/guides/halal-funds-we-recommend">the halal funds we recommend</a>.</p>
""" + W_PORTFOLIO,
),

dict(
slug="spus-vs-amana",
title="SPUS vs Amana funds: which halal fund should you buy?",
h1="SPUS vs the Amana funds",
desc="How SPUS, Amana Growth (AMAGX) and Amana Income (AMANX) differ, and how to choose between them or combine them.",
section="investing", section_name="Investing",
short="SPUS is a Shariah-screened index fund of large US companies, and Sh. Umer highly recommends it. Amana Growth (AMAGX) is managed and leans into tech; Amana Income (AMANX) holds stable, dividend-paying companies. You don't have to choose just one.",
related=["halal-funds-we-recommend","active-vs-passive-investing","how-an-index-fund-works","open-esa-saturna"],
body="""
<div class="table-scroll"><table class="wide">
  <tr><th></th><th>SPUS</th><th>Amana Growth (AMAGX)</th><th>Amana Income (AMANX)</th></tr>
  <tr><td>Type</td><td>Index ETF</td><td>Managed mutual fund</td><td>Managed mutual fund</td></tr>
  <tr><td>What's in it</td><td>Large US companies, Shariah-screened</td><td>More aggressive, mostly tech</td><td>Stable, dividend-paying companies</td></tr>
  <tr><td>Who recommends it</td><td>Sh. Umer, highly</td><td>Safeer</td><td>Safeer</td></tr>
  <tr><td>Good for</td><td>A simple core holding</td><td>Long-term growth</td><td>Steadier returns, nearer-term goals</td></tr>
</table></div>

<h2>How I'd think about it</h2>
<ul>
  <li><b>Just starting and want one fund?</b> SPUS is the simplest core.</li>
  <li><b>Saving for kids' education?</b> We suggest an ESA at Saturna split 50/50 between AMANX and AMAGX. <a href="/guides/open-esa-saturna">Here's how</a>.</li>
  <li><b>Closer to needing the money?</b> More of it in income-oriented holdings like AMANX. See <a href="/guides/helping-parents-income-investments">investing for parents</a>.</li>
</ul>

<h2>Why so much tech?</h2>
<p>Both SPUS and Amana Growth lean toward technology. Tech companies are fast growing, with much better profit margins, and I think they'll keep performing well in the coming decades.</p>

<h2>Whichever you pick</h2>
<p>Invest automatically every month and hold for the long term. The difference between these funds matters much less than staying invested.</p>
""",
),

dict(
slug="is-this-stock-halal",
title="How to check if a stock is halal",
h1="How do I check if a stock is halal?",
desc="How Shariah stock screening works, the trading strategies Sh. Umer says are allowed, and how to purify dividends and gains.",
section="investing", section_name="Investing",
short="Screen it with an app like Zoya, which checks both the business and how much debt the company carries. Only buy and hold (go long): Sh. Umer says no shorting, no options, no margin. Then purify any impermissible income.",
related=["how-to-start-investing-muslim","halal-funds-we-recommend","why-debt-weighs-on-you","zakat-on-stocks-and-401k"],
review=True,
body="""
<h2>What screening checks</h2>
<ul>
  <li><b>The business.</b> If something is haram, doing business in it is haram: alcohol, gambling, pornography, conventional lending and so on.</li>
  <li><b>The debt.</b> A company that borrows heavily can earn its shareholders higher returns through leverage. Sh. Umer says whether that's permissible depends on the level of leverage, which is why screens set limits.</li>
</ul>
<p>Most companies have a small amount of interest somewhere in their finances. Scholars have allowed investing where that amount is very small. You don't need to work this out by hand: <a href="https://zoya.finance" target="_blank" rel="noopener">Zoya</a> screens individual stocks, and Sh. Umer recommends using an app like it.</p>

<h2>How you hold it matters too</h2>
<p>Asked what trading strategies are Shariah-approved, Sh. Umer's answer: only going long on halal stocks. No short selling, no derivatives (call or put options, CFDs), and no margin accounts. <a href="/guides/no-shorting-options-or-margin">That limit, on its own</a>.</p>

<h2>Purify what's left</h2>
<p>Even a compliant company may earn a small slice of impermissible income. You purify it by giving that share of your dividends and gains to charity. Sh. Umer points people to Zoya's step-by-step guide, <a href="https://blog.zoya.finance/stock-purification-guide/" target="_blank" rel="noopener">How to Purify Stocks</a>.</p>

<h2>Or skip the stock picking</h2>
<p>For most of your money, a screened fund does this work for you. See <a href="/guides/halal-funds-we-recommend">the halal funds we recommend</a>.</p>
""" + W_WEALTH,
),

dict(
slug="halal-portfolio-in-10-minutes",
title="Build a halal portfolio in 10 minutes",
h1="Build a halal portfolio in 10 minutes",
desc="A simple strategic allocation by time horizon (stocks, real estate, alternatives, cash), how to track it, and how often to rebalance.",
section="portfolio", section_name="Track your portfolio",
short="Decide your mix once based on when you'll need the money: about 90% stocks if it's 20+ years away, less as the date gets closer. List your accounts in our tracker, see where you stand, and recalibrate two to four times a year.",
related=["sticking-with-a-strategy","helping-parents-income-investments","is-bitcoin-halal","halal-funds-we-recommend"],
body="""
<p>I keep my strategic allocation in a spreadsheet and recalibrate it a few times a year. That's most of the work. Here's the framework.</p>

<h2>1. Pick your mix by time horizon</h2>
<div class="table-scroll"><table class="wide">
  <tr><th>Time horizon</th><th>20+ years</th><th>10+ years</th><th>Under 10 years</th></tr>
  <tr><td>Stocks</td><td class="num">90% ± 10%</td><td class="num">70% ± 10%</td><td class="num">20% ± 10%</td></tr>
  <tr><td>Real estate</td><td class="num">5% ± 5%</td><td class="num">20% ± 10%</td><td class="num">50% ± 10%</td></tr>
  <tr><td>Alternatives (gold, crypto)</td><td class="num">0% ± 5%</td><td class="num">0% ± 5%</td><td class="num">0% ± 5%</td></tr>
  <tr><td>Cash</td><td class="num">0% ± 5%</td><td class="num">5% ± 5%</td><td class="num">30% ± 5%</td></tr>
</table></div>
<p>There's no fixed income row: for Muslims there's no good option available, since bonds are interest.</p>

<h2>2. List what you have</h2>
<p>Add every account to the <a href="/#portfolio">portfolio tracker</a>: 401(k), IRA, brokerage, cash, real estate. It shows your total, your mix, and how much sits outside retirement accounts. It stays in your browser. Prefer a spreadsheet? Copy our """ + SHEET + """.</p>

<h2>3. Fix the gaps with new money</h2>
<p>If you're short on stocks, point your monthly contributions there until you're back in range. That's usually easier than selling.</p>

<h2>4. Recalibrate two to four times a year</h2>
<p>Not every day. The ranges (± 10%) exist so normal market moves don't force you to act.</p>

<h2>Why bother</h2>
<p>A strategic allocation is one of the two best ways I know to <a href="/guides/sticking-with-a-strategy">stick with a strategy</a>. The other is investing in line with your values.</p>
""" + W_PORTFOLIO,
),

dict(
slug="sticking-with-a-strategy",
title="Sticking with an investing strategy: values don't cost returns",
h1="Sticking with a strategy: why your values help your returns",
desc="Many people assume halal investing costs them returns. The bigger risk is abandoning a plan. Why investing in line with your values helps you stick with it.",
section="investing", section_name="Investing",
short="The best investing strategy is the one you can stick with. Investing in line with your values, and having a set allocation, are the two best ways I know to do that. The fraction of a percent you might gain elsewhere is nothing next to the cost of quitting in a downturn.",
related=["staying-calm-when-markets-drop","halal-portfolio-in-10-minutes","psychology-of-money-muslims","consistency-and-compounding"],
body="""
<p>People often ask whether investing in line with their values costs them financially. I think it's the opposite.</p>

<h2>Sticking with it is what matters most</h2>
<p>Like Morgan Housel, I think the most important thing about a strategy is whether you'll stay with it, through good years and bad. The extra fraction of a percent from optimizing is nothing next to the cost of abandoning your plan in a downturn.</p>

<h2>Values make you stick</h2>
<p>When your portfolio reflects what you believe, you're less tempted to chase whatever is hot, and less likely to bail when it drops. It's like wearing ten versions of the same polo: fewer decisions, less second-guessing. Turns out it's not just what I want, it's the better strategy.</p>

<h2>My two rules for sticking with it</h2>
<ol>
  <li><b>Invest in line with your values.</b> Decide your Islamic principles and stick with them.</li>
  <li><b>Use a strategic allocation:</b> x% stocks, y% real estate, z% alternatives, set by your time horizon. <a href="/guides/halal-portfolio-in-10-minutes">Here's how to set one</a>.</li>
</ol>

<h2>Then make it automatic</h2>
<p>Simple, automatic and long term. A monthly contribution you never touch is the easiest strategy in the world to stick with.</p>
""",
),

dict(
slug="staying-calm-when-markets-drop",
title="Staying calm when the stock market drops",
h1="What to do when the stock market drops",
desc="Market drops are normal. How to prepare before one, what to do during one, and why your time horizon matters more than the headlines.",
section="investing", section_name="Investing",
short="Expect drops: stocks are high-return and high-volatility. Keep money you need within a year out of the market, keep your automatic contributions going, and judge by your own time horizon, not by what traders with different goals are doing.",
related=["sticking-with-a-strategy","consistency-and-compounding","emergency-fund-without-interest","psychology-of-money-muslims"],
body="""
<p>Every few years the market falls hard, and every time it feels like this time is different. The plan you make before the drop is what gets you through it.</p>

<h2>Before: can you handle volatility?</h2>
<p>Stocks have high return potential and high volatility. You get the first by accepting the second. So be honest about it before you invest:</p>
<ul>
  <li>Keep an <a href="/guides/emergency-fund-without-interest">emergency fund</a> and anything you'll need within 12 months out of the market.</li>
  <li>Set your mix by <a href="/guides/halal-portfolio-in-10-minutes">time horizon</a>. Money you need in under 10 years shouldn't be mostly stocks.</li>
</ul>

<h2>During: keep the system running</h2>
<ul>
  <li><b>Don't stop your automatic contributions.</b> Nobody can time the market, and a drop means your monthly amount buys more.</li>
  <li><b>Check less, not more.</b></li>
  <li><b>Remember your time horizon.</b> As Morgan Housel puts it, few things matter more in investing than understanding your own time horizon and not being persuaded by the price moves of people with different ones.</li>
</ul>

<h2>After: what to learn</h2>
<p>If a drop kept you up at night, your mix was probably too aggressive for you. Adjust it calmly once things settle, not in the middle of the fall.</p>
""" + W_PORTFOLIO,
),

dict(
slug="consistency-and-compounding",
title="Consistency beats stock picking: the power of compounding",
h1="Consistency over stock picking: how compounding does the work",
desc="Why investing a fixed amount every month for decades matters more than picking the right stock, with a worked compounding example.",
section="investing", section_name="Investing",
short="Quiet compounding with consistency does more than clever picks. $3,000 a year for 40 years at a 6% return grows to about $464,000, from $120,000 of your own money. The key is starting early and never stopping.",
related=["sticking-with-a-strategy","how-to-start-investing-muslim","staying-calm-when-markets-drop","roth-ira-in-your-20s"],
body="""
<p>The most powerful thing in investing is boring: putting in a fixed amount, every month, for a very long time.</p>

<div class="box">
  <h3>Example</h3>
  <p>$3,000 a year (about $250 a month) for 40 years, at an average 6% return.</p>
  <div class="table-scroll"><table>
    <tr><th></th><th>Amount</th></tr>
    <tr><td>Your contributions</td><td class="num">$120,000</td></tr>
    <tr><td>Value after 40 years</td><td class="num">about $464,000</td></tr>
  </table></div>
  <p style="margin:0">More than two-thirds of the ending value is growth you never had to earn. Returns aren't guaranteed and any investment can lose value; this is an illustration, not a promise.</p>
</div>

<h2>Why time beats timing</h2>
<p>Most of that growth comes in the later years, as returns build on returns. That's why the two things that matter most are starting early and not stopping. Nobody can time the market, so automate a monthly contribution and leave it alone.</p>

<h2>Why not just pick great stocks?</h2>
<p>Index and mutual funds have historically done better than a hand-picked basket of stocks. Picking also tempts you to trade, which interrupts the compounding. Put most of your money in <a href="/guides/halal-funds-we-recommend">funds</a> and let time do the work.</p>
""" + W_PORTFOLIO,
),

dict(
slug="is-bitcoin-halal",
title="Is Bitcoin halal? And how zakat works on crypto",
h1="Is Bitcoin halal to own?",
desc="What Sh. Umer says about owning Bitcoin, how zakat applies to crypto, and how much of a portfolio Safeer thinks it should be.",
section="investing", section_name="Investing",
short="Sh. Umer: it's not haram to have Bitcoin. But it's idle wealth, like cash or gold, so you pay 2.5% zakat on its full value every year. I think it can play a small role as a hedge against currency devaluation, in the 0–5% alternatives slice of a portfolio.",
related=["zakat-productive-wealth","halal-portfolio-in-10-minutes","zakat-on-stocks-and-401k","is-this-stock-halal"],
review=True,
body="""
<h2>Can I own it?</h2>
<p>Sh. Umer was asked about holding Bitcoin in self-custody to protect a family's wealth. His answer: it's not haram to have Bitcoin, just as it's not haram to have cash, and it's fine to protect your money and wealth.</p>
<p>What he does say is that Bitcoin sitting in a wallet isn't providing any value beyond sitting there. That's what decides its zakat.</p>

<h2>Zakat on crypto</h2>
<p>In Sh. Umer's zakat grid, cryptocurrency sits with cash, gold and silver as unproductive wealth. So you pay 2.5% on its full value every year, whether it's on Coinbase or in an offline wallet. That's very different from a stock fund, where you only pay on the companies' idle assets. See <a href="/guides/zakat-productive-wealth">zakat and productive wealth</a>.</p>

<h2>How you hold it</h2>
<p>The same rules as stocks apply: own it outright. Sh. Umer says no derivatives and no margin.</p>

<h2>Does it belong in a portfolio?</h2>
<p>The world is struggling with currency devaluation, and for those in the US, buying Bitcoin may serve as a hedge against inflation. How it becomes an actively used currency is still to be determined, but it could play a role in your portfolio. In my allocation framework it falls under alternatives (gold and crypto), at 0% ± 5%. <a href="/guides/halal-portfolio-in-10-minutes">See the full framework</a>.</p>
""" + W_WEALTH,
),

dict(
slug="growth-vs-income-and-zakat",
title="Growth vs income investments, and what zakat and taxes do to returns",
h1="Growth vs income: look at net returns, not gross",
desc="How zakat and taxes change the real return of stock funds, retirement accounts and real estate, from our High Performance Portfolio session.",
section="investing", section_name="Investing",
short="Don't compare investments by their headline returns. Sh. Umer's advice is to look at the net return after taxes and zakat. Growth investments like stock funds carry little zakat; income that sits as cash, or property bought to flip, carries the full 2.5%.",
related=["zakat-on-stocks-and-401k","zakat-productive-wealth","halal-portfolio-in-10-minutes","investing-without-a-retirement-account"],
body="""
<p>Two investments can show the same return and leave you with very different amounts. Sh. Umer's advice: don't look at the gross return, look at the net return, because each investment has different tax and zakat implications.</p>
""" + W_PORTFOLIO + """

<h2>Where the return comes from</h2>
<ul>
  <li><b>Growth</b>: the investment itself becomes worth more. You're taxed when you sell, and for long-term stock investors zakat is only on the companies' idle assets.</li>
  <li><b>Income</b>: it pays you cash along the way (dividends, rent, profit). That's taxed as you receive it, and once it's sitting in your bank account on your zakat date, it's zakatable cash.</li>
</ul>

<h2>Zakat by type of investment</h2>
<div class="table-scroll"><table class="wide">
  <tr><th>Investment</th><th>Zakat</th></tr>
  <tr><td>Cash</td><td>On full value</td></tr>
  <tr><td>Commodities (e.g. gold)</td><td>On full value</td></tr>
  <tr><td>Stock funds, including in a retirement plan</td><td>On the companies' balance sheets</td></tr>
  <tr><td>Rental real estate</td><td>None on the property</td></tr>
  <tr><td>Real estate bought to flip</td><td>On full value</td></tr>
  <tr><td>Private equity</td><td>On the companies' balance sheets</td></tr>
</table></div>

<h2>An illustration</h2>
<p>In our session we ran rough numbers for a stock fund earning about 8% in growth and 0.4% in dividends. Zakat came to about 0.3% a year. In a regular account, taxes brought the net return to about 4.8%. In a retirement plan, with taxes deferred, it was about 8.2%. Your numbers will differ, but the lesson holds: tax treatment and zakat can matter as much as the headline return.</p>

<h2>What to do with this</h2>
<ul>
  <li>Use tax-advantaged accounts first: your 401(k) match, then a <a href="/guides/roth-ira-in-your-20s">Roth</a>.</li>
  <li>Favor productive investments over idle ones. See <a href="/guides/zakat-productive-wealth">why zakat encourages that</a>.</li>
</ul>
""",
),

# ================================================================ RETIREMENT
dict(
slug="roth-ira-in-your-20s",
title="Why a Roth IRA or Roth 401(k) makes sense in your 20s",
h1="A Roth IRA in your 20s",
desc="Traditional vs Roth explained, why Roth accounts suit young professionals, the 2027 income limits, and what to invest in once it's open.",
section="retirement", section_name="401(k) and IRA",
short="With a Roth, you pay tax now and withdrawals in retirement are tax-free. That's great for young professionals, who will probably earn more and be in a higher tax bracket later. Fill it with halal funds and automate it.",
related=["backdoor-roth-ira","retirement-contribution-limits","halal-401k-vanguard-fidelity","consistency-and-compounding"],
body="""
<h2>Traditional vs Roth</h2>
<div class="table-scroll"><table>
  <tr><th></th><th>Traditional</th><th>Roth</th></tr>
  <tr><td>Tax on what you put in</td><td>Deducted now</td><td>Paid now</td></tr>
  <tr><td>Tax when you withdraw</td><td>Yes</td><td>No (qualified withdrawals)</td></tr>
</table></div>
<p>Both exist as 401(k)s through work and as IRAs you open yourself.</p>

<h2>Why Roth when you're young</h2>
<p>Early in your career you're likely in a lower tax bracket than you will be later. Paying tax now, at the lower rate, and never paying it on decades of growth, is usually the better trade. You'll also end up with a reduced zakat burden over time.</p>

<h2>Can you open a Roth IRA?</h2>
<p>You can contribute up to $7,500 a year (2027). The ability to contribute phases out at higher incomes: from $158,000 to $173,000 if you're single, and $250,000 to $260,000 if you're married filing jointly (2027, modified adjusted gross income). Above that, use the <a href="/guides/backdoor-roth-ira">backdoor Roth IRA</a>.</p>

<h2>What to invest in</h2>
<p>A Roth IRA at a regular brokerage lets you choose your own investments: <a href="/guides/halal-funds-we-recommend">the halal funds we recommend</a>. Set up an automatic monthly contribution.</p>

<h2>The order</h2>
<ol>
  <li>Contribute enough to your 401(k) to get the full employer match.</li>
  <li>Then a Roth, in a Roth 401(k) or a Roth IRA.</li>
</ol>
""",
),

dict(
slug="investing-without-a-retirement-account",
title="Can't use a retirement account? Invest anyway",
h1="No 401(k) or IRA? How to invest anyway",
desc="If you don't have a 401(k), can't use an IRA, or have already filled them, here's how to keep investing in a regular brokerage account.",
section="retirement", section_name="401(k) and IRA",
short="Retirement accounts give you a tax advantage, so use them when you can. If you can't, don't wait: open a regular brokerage account, buy a halal fund, and automate a monthly contribution. You give up some tax benefit, not the compounding.",
related=["roth-ira-in-your-20s","growth-vs-income-and-zakat","how-to-start-investing-muslim","halal-funds-we-recommend"],
body="""
<p>Maybe your job doesn't offer a 401(k), you've maxed out what you can put in, or your 401(k) only offers funds you won't invest in. None of those are a reason to stop investing.</p>

<h2>What you give up</h2>
<p>Taxes. In our portfolio session, rough numbers for a stock fund showed a net return of about 8.2% in a retirement plan against about 4.8% in a regular account, mostly because of taxes. That's a real difference, which is why you use retirement accounts first when you can. But 4.8% compounding for decades still beats cash that loses value every year. See <a href="/guides/growth-vs-income-and-zakat">net returns</a>.</p>

<h2>Check these first</h2>
<ul>
  <li><b>No 401(k) at work?</b> You can still open an IRA yourself, Traditional or <a href="/guides/roth-ira-in-your-20s">Roth</a>.</li>
  <li><b>Earn too much for a Roth IRA?</b> Use the <a href="/guides/backdoor-roth-ira">backdoor Roth</a>.</li>
  <li><b>Your 401(k) has no halal options?</b> See <a href="/guides/halal-401k-vanguard-fidelity">what to do</a>.</li>
</ul>

<h2>Then invest in a regular account</h2>
<ol>
  <li>Open a brokerage account.</li>
  <li>Pick a <a href="/guides/halal-funds-we-recommend">halal fund</a>.</li>
  <li>Automate a monthly contribution. You can start with $10 to $100.</li>
  <li>Hold for the long term. Selling less also means paying less tax.</li>
</ol>
<p>A regular account has one advantage: no penalties or rules on when you can take money out. That makes it useful for goals before retirement, like a home down payment.</p>
""",
),

dict(
slug="halal-401k-vanguard-fidelity",
title="A halal 401(k): what to pick when your plan only has Vanguard funds",
h1="How to make your 401(k) halal",
desc="What to pick when your 401(k) only offers a handful of conventional funds, how Fidelity's BrokerageLink opens up halal options, and why you should still get the match.",
section="retirement", section_name="401(k) and IRA",
short="Always contribute enough to get your employer's full match. If your plan only offers a handful of Vanguard funds, pick the most tech-heavy, stock-based one. If it's with Fidelity, you may be able to open a BrokerageLink account and buy halal funds directly.",
related=["roth-ira-in-your-20s","retirement-contribution-limits","halal-funds-we-recommend","zakat-on-stocks-and-401k"],
body="""
<h2>First: get the match</h2>
<p>Many employers match what you put into your 401(k), typically 2–5% of your pay. That's free money, plus tax advantages. Contribute at least enough to get all of it.</p>

<h2>If you only have a few Vanguard funds</h2>
<p>Many 401(k)s only let you choose from a handful of Vanguard funds, usually including bond and target-date funds. Pick the most tech-heavy, equity-based fund on offer. It will be the most Shariah-compliant of the choices and the best long-term performer. Avoid bond funds and target-date funds, which hold bonds.</p>

<h2>If your 401(k) is with Fidelity</h2>
<p>Fidelity 401(k)s are often more flexible, depending on your employer's plan. Fidelity lets you open a <b>BrokerageLink</b> account tied to your 401(k), so you can invest in mutual funds and stocks beyond the basic funds offered. That's where you can buy <a href="/guides/halal-funds-we-recommend">SPUS or the Amana funds</a>. Ask your HR or plan administrator whether your plan allows it.</p>

<h2>Other plans</h2>
<p>Some other providers offer a similar self-directed brokerage window. It's worth asking.</p>

<h2>Zakat on your 401(k)</h2>
<p>Sh. Umer treats a 401(k) like any other stocks for zakat. <a href="/guides/zakat-on-stocks-and-401k">Here's how to calculate it</a>.</p>
""",
),

dict(
slug="backdoor-roth-ira",
title="How to do a backdoor Roth IRA with halal funds",
h1="The backdoor Roth IRA, step by step",
desc="If you earn too much to contribute to a Roth IRA directly, the backdoor Roth lets you get there anyway. How it works, the 2027 limits, and what to invest in.",
section="retirement", section_name="401(k) and IRA",
short="If your income is above the Roth IRA limit, contribute to a Traditional IRA and then convert it to a Roth right away. Then invest it in halal funds. If you already have pre-tax money in other IRAs, talk to a tax professional first.",
related=["roth-ira-in-your-20s","retirement-contribution-limits","halal-401k-vanguard-fidelity","halal-funds-we-recommend"],
body="""
<h2>Who it's for</h2>
<p>For 2027, the ability to contribute to a Roth IRA directly phases out between $158,000 and $173,000 of modified adjusted gross income if you're single, and between $250,000 and $260,000 if you're married filing jointly. Above that, use the backdoor.</p>

<h2>How it works</h2>
<ol>
  <li><b>Contribute to a Traditional IRA,</b> up to $7,500 for 2027. Since you earn above the limit, this contribution generally isn't deductible.</li>
  <li><b>Convert it to a Roth IRA right away.</b> Because you already paid tax on it and it hasn't grown, there's usually little or no tax on the conversion.</li>
  <li><b>Invest it</b> in <a href="/guides/halal-funds-we-recommend">halal funds</a>. Leave the money uninvested only as long as the conversion takes.</li>
  <li><b>Report it at tax time.</b> Your tax software or preparer will file a Form 8606.</li>
</ol>

<div class="box">
  <h3>Watch out for other IRA money</h3>
  <p style="margin:0">If you already have pre-tax money in any Traditional, SEP or SIMPLE IRA, the IRS's pro-rata rule can make part of your conversion taxable. Talk to a tax professional before you start.</p>
</div>

<h2>Do it every year</h2>
<p>You can repeat it each year. Many people do it every January.</p>
""",
),

dict(
slug="retirement-contribution-limits",
title="401(k) and IRA contribution limits for 2027",
h1="401(k) and IRA limits for 2027",
desc="The 2027 contribution limits for 401(k)s and IRAs, catch-up amounts, and Roth IRA income limits, with what changed from 2026.",
section="retirement", section_name="401(k) and IRA",
short="For 2027: up to $25,500 in a 401(k) and $7,500 in an IRA. If you're 50 or older you can add more. Roth IRA eligibility phases out from $158,000 (single) and $250,000 (married filing jointly).",
related=["roth-ira-in-your-20s","backdoor-roth-ira","halal-401k-vanguard-fidelity","investing-without-a-retirement-account"],
body="""
<p>These are the IRS limits for 2027, announced in November 2026. We update this page each year.</p>

<div class="table-scroll"><table class="wide">
  <tr><th>Limit</th><th>2027</th><th>2026</th></tr>
  <tr><td>401(k), 403(b) employee contributions</td><td class="num">$25,500</td><td class="num">$24,500</td></tr>
  <tr><td>401(k) catch-up, age 50+</td><td class="num">$8,500</td><td class="num">$8,000</td></tr>
  <tr><td>401(k) catch-up, age 60–63</td><td class="num">$11,750</td><td></td></tr>
  <tr><td>IRA (Traditional and Roth combined)</td><td class="num">$7,500</td><td class="num">$7,500</td></tr>
  <tr><td>IRA catch-up, age 50+</td><td class="num">$1,100</td><td class="num">$1,100</td></tr>
  <tr><td>Roth IRA phase-out, single</td><td class="num">$158,000–$173,000</td><td class="num">$153,000–$168,000</td></tr>
  <tr><td>Roth IRA phase-out, married filing jointly</td><td class="num">$250,000–$260,000</td><td class="num">$242,000–$252,000</td></tr>
</table></div>
<p>Source: <a href="https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500" target="_blank" rel="noopener">IRS</a>. The Roth limits are based on modified adjusted gross income.</p>

<h2>What to do with them</h2>
<ul>
  <li>At minimum, contribute enough to your 401(k) to get the full employer match.</li>
  <li>Young and early in your career? Consider <a href="/guides/roth-ira-in-your-20s">Roth</a>.</li>
  <li>Above the Roth income limit? Use the <a href="/guides/backdoor-roth-ira">backdoor Roth IRA</a>.</li>
  <li>Only conventional funds in your plan? <a href="/guides/halal-401k-vanguard-fidelity">Here's what to pick</a>.</li>
</ul>
""",
),

# ================================================================ KIDS AND FAMILY
dict(
slug="open-esa-saturna",
title="How to open an ESA with Saturna and invest in Amana funds",
h1="How to open an ESA with Saturna, step by step",
desc="Open a Coverdell Education Savings Account at Saturna, invest it 50/50 in Amana Income and Amana Growth, and automate monthly deposits.",
section="kids", section_name="Saving for your kids",
short="Open a Coverdell ESA at Saturna, split it 50/50 between Amana Income (AMANX) and Amana Growth (AMAGX), and set up an automatic monthly deposit. You can put in up to $2,000 a year per child, and the growth isn't taxed when it's used for education.",
related=["esa-vs-529-vs-custodial","custodial-account-vs-savings-account","spus-vs-amana","consistency-and-compounding"],
body="""
<p>An Education Savings Account (Coverdell ESA) lets your child's education savings grow tax-free. Saturna, the firm behind the Amana funds, offers them, which makes it simple to invest the account in halal funds.</p>

<h2>Check you're eligible</h2>
<ul>
  <li>Contributions are limited to $2,000 a year per child.</li>
  <li>You're eligible if your adjusted gross income is under $110K (single) or $220K (joint). Above that, see <a href="/guides/esa-vs-529-vs-custodial">your other options</a>.</li>
</ul>

<h2>Steps</h2>
<ol>
  <li><b>Go to <a href="https://www.saturna.com/individual/esa/education-savings-accounts" target="_blank" rel="noopener">Saturna's ESA page</a></b> and start a new Coverdell Education Savings Account.</li>
  <li><b>Set it up with you as the responsible adult and your child as the beneficiary.</b> Have both your Social Security numbers ready.</li>
  <li><b>Fund it</b> from your bank account.</li>
  <li><b>Invest it 50/50</b> in Amana Income (AMANX) and Amana Growth (AMAGX).</li>
  <li><b>Set up an automatic monthly contribution.</b> We highly recommend this. About $166 a month reaches the $2,000 yearly limit.</li>
</ol>

<h2>Why these two funds</h2>
<p>Amana Growth invests more aggressively, mostly in tech companies. Amana Income holds stable, dividend-paying companies. Half and half balances growth with steadiness. See <a href="/guides/spus-vs-amana">SPUS vs the Amana funds</a>.</p>
""",
),

dict(
slug="helping-parents-income-investments",
title="Helping your parents move to income-based investments",
h1="Helping your parents invest as they near retirement",
desc="As parents get closer to needing their money, their portfolio should change. A simple framework by time horizon, and the halal options for steadier income.",
section="portfolio", section_name="Track your portfolio",
short="When the money will be needed in under ten years, the mix should shift from mostly stocks to more real estate, income-producing holdings and cash. A rough guide: about 20% stocks, 50% real estate and 30% cash, with stocks in steadier funds like Amana Income.",
related=["halal-portfolio-in-10-minutes","spus-vs-amana","growth-vs-income-and-zakat","emergency-fund-without-interest"],
body="""
<p>Many of us end up helping our parents with their money. Often they're still invested the way they were at 40, or sitting on a lot of idle cash. The right mix depends on one question: when will they need it?</p>

<h2>A framework by time horizon</h2>
<div class="table-scroll"><table>
  <tr><th></th><th>Under 10 years</th></tr>
  <tr><td>Stocks</td><td class="num">20% ± 10%</td></tr>
  <tr><td>Real estate</td><td class="num">50% ± 10%</td></tr>
  <tr><td>Alternatives (gold, crypto)</td><td class="num">0% ± 5%</td></tr>
  <tr><td>Cash</td><td class="num">30% ± 5%</td></tr>
</table></div>
<p>Compare that with about 90% stocks for someone 20+ years away. See <a href="/guides/halal-portfolio-in-10-minutes">the full framework</a>.</p>

<h2>Within stocks, lean toward income</h2>
<p>Amana Income (AMANX) invests in stable, dividend-paying companies. It's steadier than a growth or tech-heavy fund, which suits money that will be needed sooner.</p>

<h2>Real estate for income</h2>
<p>Real estate rentals offer medium returns with medium volatility, and they pay income along the way. When evaluating rental properties and funds, prioritize cash flow with some appreciation rather than appreciation alone. <a href="/guides/cash-flow-vs-appreciation">Cash flow vs appreciation</a>. Sh. Umer also notes there's no zakat on rental property itself.</p>

<h2>Cash, but not too much</h2>
<p>A larger cash share makes sense near retirement. But idle cash loses value to inflation and carries zakat every year, so don't let it grow beyond what they'll actually need. See <a href="/guides/emergency-fund-without-interest">how much cash to keep</a>.</p>

<h2>Start with a full picture</h2>
<p>Sit down together and list every account in the <a href="/#portfolio">portfolio tracker</a>. Seeing the whole mix is usually the conversation starter.</p>
""",
),

dict(
slug="why-muslims-need-a-will",
title="Why every Muslim family needs a will, and the US options",
h1="Why every Muslim family needs a will",
desc="Without a will, state law decides who inherits, and it won't follow Islamic shares. Why to write one now, and the US services built for Muslim families.",
section="wills", section_name="Wills and estate planning",
short="If you die without a will, your state's law decides who gets what, and it won't follow Islamic inheritance. A will lets you follow the Islamic shares, name guardians for your children and make a bequest to charity. There are online services built for Muslims in the US.",
related=["donor-advised-funds-muslims","masjid-nonprofit-endowment","custodial-account-vs-savings-account","split-your-paycheck"],
body="""
<p>Writing a will is one of those things everyone means to do. It matters more for Muslims in the US than most people realize.</p>

<h2>What happens without one</h2>
<p>If you die without a will, your state's intestacy laws decide who inherits your assets. Those rules weren't written with Islamic inheritance in mind, so the shares your family receives may be very different from what the Shariah sets out.</p>

<h2>What a will lets you do</h2>
<ul>
  <li><b>Follow Islamic inheritance</b> for how your estate is divided.</li>
  <li><b>Name guardians</b> for your minor children.</li>
  <li><b>Leave a bequest</b> to charity or others who aren't heirs.</li>
  <li><b>Make it easier</b> on your family at an already hard time.</li>
</ul>

<h2>Options in the US</h2>
<ul>
  <li><a href="https://shariawiz.sjv.io/gOjBaA" target="_blank" rel="noopener">ShariaWiz</a>: Islamic wills online.</li>
  <li><a href="https://islamicinheritance.com/free-templates-vault/" target="_blank" rel="noopener">Islamic Inheritance</a>: free will templates.</li>
  <li><a href="https://www.mywassiyah.com/" target="_blank" rel="noopener">MyWassiyah</a>: Islamic wills and estate plans.</li>
</ul>

<h2>Don't forget beneficiary forms</h2>
<p>Retirement accounts and some other accounts pass by the beneficiary you named with the provider, not by your will. When you write your will, check that those match your plan too.</p>
""",
),

# ================================================================ GIVING
dict(
slug="donate-stock-instead-of-cash",
title="Donate stock instead of cash: give more and pay less tax",
h1="Why donate stock instead of cash?",
desc="Donating shares you've held for a while lets you deduct their full market value and avoid capital gains tax. How it works and how to do it.",
section="giving", section_name="Charity and zakat",
short="If you give shares you've held for more than a year instead of selling them and giving cash, you can deduct their full market value and never pay capital gains tax on the growth. It's also a simple way to trim a position that's grown too large.",
related=["donor-advised-funds-muslims","zakat-on-stocks-and-401k","split-your-paycheck","masjid-nonprofit-endowment"],
body="""
<h2>The difference</h2>
<p>Say you bought shares for $1,000 that are now worth $5,000, and you want to give $5,000.</p>
<ul>
  <li><b>Sell, then give cash:</b> you owe capital gains tax on the $4,000 gain, so the charity effectively costs you more.</li>
  <li><b>Give the shares:</b> you avoid the capital gains tax, and if you itemize, you can generally deduct the full $5,000 market value.</li>
</ul>
<p>To deduct the full market value, you generally need to have held the shares for more than a year.</p>

<h2>Two more reasons</h2>
<ul>
  <li><b>Reduce concentrated positions.</b> If one stock has grown into too much of your portfolio, donating appreciated shares trims it without the tax bill.</li>
  <li><b>Then rebuy if you want.</b> Use the cash you would have given to buy back into your investments at today's price.</li>
</ul>

<h2>How to do it</h2>
<p>Many masjids and smaller charities can't easily accept stock. A donor-advised fund solves that: you give the shares to the fund, take the deduction, and send cash grants to any charity. We highly recommend """ + CHARITYVEST + """, which makes donating stock easy. See <a href="/guides/donor-advised-funds-muslims">donor-advised funds</a>.</p>
""",
),

dict(
slug="donor-advised-funds-muslims",
title="Donor-advised funds for Muslims: how they work",
h1="What is a donor-advised fund, and should Muslims use one?",
desc="A donor-advised fund lets you give once, take the tax deduction, and send grants to charities over time. How it works and why we recommend CharityVest.",
section="giving", section_name="Charity and zakat",
short="A donor-advised fund is an account you give to once, take the tax deduction for, and then use to send grants to charities over time. It makes giving consistent and makes donating stock easy. We recommend CharityVest.",
related=["donate-stock-instead-of-cash","zakat-on-stocks-and-401k","split-your-paycheck","masjid-nonprofit-endowment"],
body="""
<h2>How it works</h2>
<ol>
  <li><b>Give to your fund.</b> Cash or stock. The donation is final, and you can take the tax deduction that year.</li>
  <li><b>Recommend grants.</b> Send money from the fund to the charities you choose, whenever you choose.</li>
</ol>

<h2>Why we use one</h2>
<ul>
  <li><b>Consistent giving.</b> The best deeds are consistent. Automate a monthly contribution to your fund as part of <a href="/guides/split-your-paycheck">your paycheck split</a>, and give from it all year.</li>
  <li><b>Donating stock becomes easy.</b> Most masjids can't accept shares; your fund can. <a href="/guides/donate-stock-instead-of-cash">Why that matters</a>.</li>
  <li><b>One place for records.</b> Every gift is tracked for tax time.</li>
</ul>

<h2>Our recommendation</h2>
<p>We highly recommend """ + CHARITYVEST + """ to streamline your donations through a donor-advised fund. It also makes it easy to donate stocks, which lets you take a deduction on the full market value and avoid capital gains taxes from selling shares.</p>

<h2>Zakat</h2>
<p>To work out how much zakat you owe, see <a href="/guides/zakat-on-stocks-and-401k">zakat on stocks and your 401(k)</a>.</p>
""",
),

dict(
slug="zakat-productive-wealth",
title="Zakat and productive wealth: what you pay on and why",
h1="Zakat and productive wealth: Sh. Umer's zakat grid",
desc="Sh. Umer's framework for zakat: no zakat on wealth that's being put to use, 2.5% on wealth that sits idle. What falls where, for individuals and businesses.",
section="giving", section_name="Charity and zakat",
short="Sh. Umer explains zakat with a simple grid: there's no zakat on productive wealth (your home, car, a rented property, a factory's machines), and 2.5% a year on idle wealth (cash, crypto, gold, land held for appreciation). Either your wealth creates benefit, or zakat makes it.",
related=["zakat-on-stocks-and-401k","is-bitcoin-halal","emergency-fund-without-interest","growth-vs-income-and-zakat"],
review=True,
body="""
<p>In his Islamic Principles of Wealth session, Sh. Umer used zakat as a case study for how Allah wants us to think about wealth. He starts from a narration in Sunan al-Tirmidhi about an orphan's wealth: trade with it or invest it, and don't leave it to be eaten up by zakat. Left idle, $100 becomes $97.50 the next year, then about $95, and keeps shrinking.</p>
""" + W_WEALTH + """

<h2>Productive vs unproductive</h2>
<p><b>Productive wealth</b> is deployed: it provides benefit, creates products and services, and supports jobs. <b>Unproductive wealth</b> is idle money, just sitting there. Zakat is due on the idle wealth, not the productive.</p>

<h2>The grid</h2>
<div class="table-scroll"><table class="wide">
  <tr><th></th><th>Productive: no zakat</th><th>Idle: 2.5% a year</th></tr>
  <tr><td><b>Personal</b></td><td>The home you live in, furniture, clothing, cars, jewelry that is worn</td><td>Cash, crypto, gold and silver, collectibles and art bought to appreciate, money you're owed</td></tr>
  <tr><td><b>Business</b></td><td>Buildings in use, machinery, rented real estate, intangible assets</td><td>Cash, crypto, inventory, receivables, real estate held unused</td></tr>
</table></div>
<p>Money you owe that's due in the next 30 days is subtracted, not your whole mortgage or long-term loan. Agriculture, livestock and buried treasure have their own zakat rules.</p>

<h2>A few cases he answered</h2>
<ul>
  <li><b>Your house:</b> no zakat, whatever its size. You live in it.</li>
  <li><b>A rental property:</b> no zakat on the property. It's providing value to the tenants.</li>
  <li><b>Land:</b> it depends on your intention. If you're holding it to build on, no zakat. If you're holding it to sell for a profit, zakat on its value.</li>
  <li><b>Jewelry:</b> scholars differ. Sh. Umer follows the view that worn jewelry has no zakat, and jewelry bought mainly as an investment does. If it's both, go by your main intention.</li>
  <li><b>Money you've lent:</b> zakatable if you expect to get it back.</li>
  <li><b>Stocks:</b> a company has both kinds of wealth, so you pay on its idle part. <a href="/guides/zakat-on-stocks-and-401k">How to calculate it</a>.</li>
</ul>

<h2>The lesson</h2>
<p>Sh. Umer's point is that the design of zakat pushes us to move wealth from idle to productive. Either we put it to use and it creates benefit, or 2.5% of it is given away and creates benefit anyway. Keep the cash you need, then invest the rest with the intention of doing good.</p>
""",
),

dict(
slug="buying-a-home",
title="Buying a home: what we list, and why a mortgage is still debt",
h1="How should a Muslim think about buying a home?",
desc="Sh. Umer's mortgage example of why interest-based debt doesn't share the outcome, and the home options listed on muslim.finance. How close each model is to a partnership is on neeyah.com.",
section="home", section_name="Buying a home",
short="A conventional mortgage is the same riba problem as any other loan: the lender's return doesn't depend on how things go for you. We list Neeyah and Ameen Housing first, then UIF, Guidance and Devon. How close each model comes to a real partnership is covered on neeyah.com.",
related=["why-debt-weighs-on-you","pay-off-debt-before-investing","cash-flow-vs-appreciation","halal-portfolio-in-10-minutes"],
review=True,
body="""
<p>The home section of this site is a short list, not a ruling on every product in the market. What Sh. Umer has walked through, in his talk on Islamic mortgages, is why a conventional mortgage has the same problem as any other interest-based loan.</p>
""" + watch("jGUdGaMrZtI", "How Halal Are Islamic Mortgages?", "Sh. Umer · 1 hr 28 min") + """

<h2>The mortgage example</h2>
<p>A mortgage is debt secured against your home. Say you borrow $500,000 to buy a $600,000 home. If you sell it for $700,000, the bank gets back its $500,000 plus interest, say $550,000. If you miss payments and the home is foreclosed and sold for $550,000, the bank still gets its $550,000, and you lose the $100,000 you put in. Either way, the bank's return doesn't depend on how things go for you.</p>
<p>That's the same shape as his other examples: one side is guaranteed a gain, and the risk sits on the other side. The longer version, including the $100 business loan and the drug-company conflict, is in <a href="/guides/why-debt-weighs-on-you">why riba is forbidden</a>.</p>

<h2>What this site lists</h2>
<p>Preferred:</p>
<ul>
  <li><a href="https://neeyah.com" target="_blank" rel="noopener">Neeyah</a></li>
  <li><a href="http://www.ameenhousing.com" target="_blank" rel="noopener">Ameen Housing</a></li>
</ul>
<p>Also good:</p>
<ul>
  <li><a href="http://www.myuif.com" target="_blank" rel="noopener">UIF</a></li>
  <li><a href="https://www.guidanceresidential.com" target="_blank" rel="noopener">Guidance Residential</a></li>
  <li><a href="https://www.devonbank.com" target="_blank" rel="noopener">Devon Bank</a></li>
</ul>
<p>Islamic home financing, and how close each model comes to a real partnership, is covered on neeyah.com: <a href="https://neeyah.com/learn/halal-mortgages-us" target="_blank" rel="noopener">how halal mortgages work in the US</a>. Debt-free real estate, co-ownership, and choosing not to own a home are taught there too, not here.</p>
<p class="byline">Neeyah is affiliated with Cordoba Funds, a real estate fund co-managed by Safeer Mohiuddin.</p>
""",
),

dict(
slug="zakat-nisab-debts-and-401k",
title="Zakat nisab, which debts count, and your 401(k)",
h1="Zakat: the nisab, which debts you subtract, and your 401(k)",
desc="Three answers from Sh. Umer's investor session that people search for on their own: the gold nisab, debts due within 30 days, and zakat on a 401(k) every year.",
section="giving", section_name="Charity and zakat",
short="Sh. Umer uses the gold nisab, the value of 85 grams of gold. Subtract only debts due in the next 30 days, not your whole mortgage. A 401(k) is treated like stocks and is due every year, not only when you retire. Unvested amounts owe nothing.",
related=["zakat-on-stocks-and-401k","zakat-productive-wealth","is-bitcoin-halal","halal-401k-vanguard-fidelity"],
review=True,
body="""
<p>These three answers sit inside the longer zakat guides. They're the ones people ask on their own, from Sh. Umer's session for investors.</p>
""" + W_ZAKAT + """

<h2>Which nisab</h2>
<p>Scholars differ on whether to use the gold or silver nisab. Sh. Umer uses the gold nisab, the value of 85 grams of gold, as many do following Sh. Yusuf al-Qaradawi. It changes with the gold price. Zakat is due once a year, on your zakat date. Whatever is in your bank account that day is zakatable, including dividends and income that came in during the year.</p>

<h2>Which debts</h2>
<p>Subtract what you owe that's due in the next 30 days. Do not subtract your whole mortgage or another long-term loan. Money you've lent, and expect to get back, is added.</p>

<h2>Your 401(k)</h2>
<p>Asked about a 401(k), Sh. Umer said it's treated just like stocks, generally speaking. Use the same calculation on the funds inside it. It's due every year, not only when you retire. Amounts that haven't vested yet owe nothing. You can pay the zakat from other money.</p>
<p>For the calculation itself, pay on the company's idle wealth (cash, receivables, inventory), not the full value of the shares. <a href="/guides/zakat-on-stocks-and-401k">How to calculate zakat on stocks and a 401(k)</a>. The wider grid, including a home and a rental, is in <a href="/guides/zakat-productive-wealth">zakat and productive wealth</a>.</p>

<h2>Calculators</h2>
<ul>
  <li><a href="https://www.seemyzakat.com" target="_blank" rel="noopener">See My Zakat</a>, a full calculator. It shows today's nisab.</li>
  <li>""" + ZOYA_ZAKAT + """, for stocks, ETFs and mutual funds.</li>
</ul>
""",
),

dict(
slug="no-shorting-options-or-margin",
title="No shorting, no options, no margin",
h1="Can I short a stock, trade options, or use margin?",
desc="Asked which trading strategies are Shariah-approved, Sh. Umer's answer was only going long on halal stocks: no short selling, no derivatives, and no margin.",
section="investing", section_name="Investing",
short="Sh. Umer's answer: only go long on halal stocks. No short selling, no derivatives (call or put options, CFDs), and no margin accounts. The same limit applies to Bitcoin. Screen the stock, then purify any impermissible income.",
related=["is-this-stock-halal","is-bitcoin-halal","halal-funds-we-recommend","why-debt-weighs-on-you"],
review=True,
body="""
<p>Asked what trading strategies are Shariah-approved, Sh. Umer's answer was short: only going long on halal stocks.</p>
<ul>
  <li>No short selling.</li>
  <li>No derivatives: call or put options, or CFDs.</li>
  <li>No margin accounts.</li>
</ul>
<p>He gives the same limit for Bitcoin: own it outright. No derivatives and no margin. See <a href="/guides/is-bitcoin-halal">is Bitcoin halal?</a></p>

<h2>Going long still needs a screen</h2>
<p>Owning a stock outright doesn't make the company halal. Screen the business and the debt. Sh. Umer recommends an app like <a href="https://zoya.finance" target="_blank" rel="noopener">Zoya</a> rather than doing that by hand. <a href="/guides/is-this-stock-halal">How to check if a stock is halal</a>.</p>

<h2>Then purify what's left</h2>
<p>Even a compliant company may earn a small slice of impermissible income. You purify it by giving that share of your dividends and gains to charity. Sh. Umer points people to Zoya's step-by-step guide, <a href="https://blog.zoya.finance/stock-purification-guide/" target="_blank" rel="noopener">How to Purify Stocks</a>.</p>

<h2>Or don't pick stocks</h2>
<p>For most of your money, a screened fund does this work for you. <a href="/guides/halal-funds-we-recommend">The halal funds we recommend</a>.</p>
""" + W_WEALTH,
),

dict(
slug="cash-flow-vs-appreciation",
title="Cash flow vs appreciation in real estate",
h1="Cash flow or appreciation: how we look at a rental",
desc="When you look at a rental property or a real estate fund, prioritize cash flow with some appreciation, not appreciation alone. How that fits the allocation, and the zakat difference.",
section="portfolio", section_name="Track your portfolio",
short="When you evaluate a rental or a real estate fund, prioritize cash flow with some appreciation, not price going up by itself. Real estate is a larger share of the mix when you'll need the money sooner. There's no zakat on a rented property; there is on land held only to appreciate.",
related=["halal-portfolio-in-10-minutes","helping-parents-income-investments","growth-vs-income-and-zakat","zakat-productive-wealth"],
body="""
<p>Many people only think about the stock market when they think about investing. Real estate is the other long-term piece, and it forces a long horizon. There are also tax benefits. The test we use is narrower than "is real estate good."</p>

<h2>Cash flow first</h2>
<p>When evaluating rental properties and funds, prioritize cash flow with some appreciation rather than appreciation alone. A rental offers medium returns with medium volatility, and it pays income along the way. Buying only because you hope the price rises is a different bet.</p>

<h2>Where it sits in the mix</h2>
<p>How much real estate you hold depends on when you'll need the money. In the allocation we use, real estate is about 5% when the horizon is 20 years or more, about 20% at 10 years or more, and about half when it's under 10 years. Stocks do the opposite. <a href="/guides/halal-portfolio-in-10-minutes">The full mix</a>.</p>

<h2>Zakat is not the same in both cases</h2>
<p>Sh. Umer: there is no zakat on a rental property itself. It's providing value to the tenants. Land you are holding so you can sell it for a profit is idle, and zakat is due on its value. <a href="/guides/zakat-productive-wealth">The zakat grid</a>. Compare investments on the net return after tax and zakat, not the headline number. <a href="/guides/growth-vs-income-and-zakat">Growth vs income</a>.</p>

<p>How to buy real estate without debt, including co-ownership, is taught on neeyah.com, not on this page.</p>
""" + W_PORTFOLIO,
),
]
