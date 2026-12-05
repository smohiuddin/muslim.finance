(() => {
  const screens = [...document.querySelectorAll(".screen")];

  function go(name) {
    screens.forEach((s) => s.classList.toggle("active", s.dataset.screen === name));
    window.scrollTo({ top: 0, behavior: "instant" in window ? "instant" : "auto" });
  }

  function setRelevant(module, relevant) {
    const badge = module.querySelector(".status-badge");
    const naBtn = module.querySelector("[data-na]");
    if (relevant) {
      module.classList.remove("is-na");
      if (badge) {
        badge.className = "badge badge-todo status-badge";
        badge.textContent = "Open";
      }
      if (naBtn) naBtn.textContent = "Not relevant";
    } else {
      module.classList.add("is-na");
      if (badge) {
        badge.className = "badge badge-na status-badge";
        badge.textContent = "Not relevant";
      }
      if (naBtn) naBtn.textContent = "Bring back";
    }
  }

  const guides = {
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
  };

  const drawer = document.getElementById("guide-drawer");

  function openGuide(id) {
    const g = guides[id];
    if (!g || !drawer) return;
    document.getElementById("guide-drawer-crumb").textContent = g.crumb;
    document.getElementById("guide-drawer-title").textContent = g.title;
    document.getElementById("guide-drawer-tldr").textContent = g.tldr;
    document.getElementById("guide-drawer-body").innerHTML = g.body;
    const full = document.getElementById("guide-drawer-full");
    full.href = g.href;
    drawer.hidden = false;
  }

  function closeGuide() {
    if (drawer) drawer.hidden = true;
  }

  document.addEventListener("click", (e) => {
    const naBtn = e.target.closest("[data-na]");
    if (naBtn) {
      e.preventDefault();
      e.stopPropagation();
      const module = naBtn.closest(".module");
      if (!module) return;
      setRelevant(module, module.classList.contains("is-na"));
      return;
    }

    const goEl = e.target.closest("[data-go]");
    if (goEl) {
      e.preventDefault();
      closeGuide();
      go(goEl.dataset.go);
      return;
    }

    const openGuideBtn = e.target.closest("[data-open-guide]");
    if (openGuideBtn) {
      e.preventDefault();
      openGuide(openGuideBtn.dataset.openGuide);
      return;
    }

    if (e.target.closest("[data-close-guide]")) {
      e.preventDefault();
      closeGuide();
      return;
    }

    const toggle = e.target.closest(".check-toggle");
    if (toggle) {
      const item = toggle.closest(".check");
      if (!item) return;
      const done = item.classList.toggle("done");
      toggle.setAttribute("aria-pressed", done ? "true" : "false");
      if (done) item.classList.add("is-open");
      return;
    }

    const checkMain = e.target.closest(".check-main");
    if (checkMain && !e.target.closest(".check-toggle")) {
      const item = checkMain.closest(".check");
      if (!item || item.classList.contains("done")) return;
      item.classList.toggle("is-open");
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeGuide();
  });

  // Interactive coach (Foundations · two checking accounts)
  const coach = document.getElementById("coach-two-checking");
  if (coach) {
    const steps = [...coach.querySelectorAll(".coach-step")];
    const dots = [...coach.querySelectorAll(".coach-dot")];
    const progress = document.getElementById("coach-progress");
    const takehome = document.getElementById("coach-takehome");
    const splitEl = document.getElementById("coach-split");
    const ddHint = document.getElementById("coach-dd-hint");
    const finishBtn = document.getElementById("coach-finish");
    let step = 0;

    function money(n) {
      return `$${Math.round(n).toLocaleString("en-US")}`;
    }

    function renderSplit() {
      const total = Math.max(0, Number(takehome?.value || 0));
      const living = total * (2 / 3);
      const rest = total - living;
      const third = rest / 3;
      if (splitEl) {
        splitEl.innerHTML = `
          <div class="split-row is-main">
            <div><strong>Main account</strong><span>Living expenses (~⅔)</span></div>
            <div class="split-amt">${money(living)}</div>
          </div>
          <div class="split-row">
            <div><strong>Second account</strong><span>Giving · saving · investing</span></div>
            <div class="split-amt">${money(rest)}</div>
          </div>
          <div class="split-row">
            <div><strong>Inside the second</strong><span>~11% each way</span></div>
            <div class="split-amt" style="font-size:14px;font-weight:600;color:var(--muted)">${money(third)} · ${money(third)} · ${money(third)}</div>
          </div>`;
      }
      if (ddHint) {
        ddHint.textContent = `Send about ${money(living)} to main each month; about ${money(rest)} to the second account.`;
      }
    }

    function syncTodos() {
      if (!finishBtn) return;
      const boxes = [...coach.querySelectorAll("[data-coach-todo]")];
      finishBtn.disabled = !boxes.every((b) => b.checked);
    }

    function showStep(n) {
      step = Math.max(0, Math.min(n, steps.length - 1));
      steps.forEach((el, i) => el.classList.toggle("is-active", i === step));
      dots.forEach((d, i) => {
        d.classList.toggle("is-on", i === Math.min(step, dots.length - 1));
        d.classList.toggle("is-done", i < step);
      });
      if (progress) {
        progress.textContent =
          step >= steps.length - 1 ? "Complete" : `Step ${step + 1} of ${steps.length - 1}`;
      }
      if (step === 2) renderSplit();
      coach.dataset.step = String(step);
    }

    coach.addEventListener("click", (e) => {
      if (e.target.closest("[data-coach-next]")) {
        if (e.target.closest("#coach-finish")?.disabled) return;
        showStep(step + 1);
      }
      if (e.target.closest("[data-coach-back]")) showStep(step - 1);
      if (e.target.closest("[data-coach-restart]")) {
        coach.querySelectorAll("[data-coach-todo]").forEach((b) => {
          b.checked = false;
        });
        syncTodos();
        showStep(0);
      }
    });
    coach.addEventListener("change", (e) => {
      if (e.target.matches("[data-coach-todo]")) syncTodos();
    });
    takehome?.addEventListener("input", renderSplit);

    renderSplit();
    syncTodos();
    showStep(0);
  }

  // Portfolio actuals from the public spreadsheet sample
  const TOTAL = 342558;
  const holdings = [
    { name: "Stocks", dollars: 282558 },
    { name: "Real Estate", dollars: 35000 },
    { name: "Cash", dollars: 20000 },
    { name: "Alternatives", dollars: 5000 },
    { name: "Fixed Income", dollars: null },
  ];

  const actual = Object.fromEntries(
    holdings.map((h) => [h.name, h.dollars == null ? null : (h.dollars / TOTAL) * 100])
  );

  const guidelines = {
    growth: {
      label: "Growth",
      rows: [
        { name: "Stocks", target: "90% ±10%", mid: 90, band: 10 },
        { name: "Fixed Income", target: "No good option", mid: null },
        { name: "Real Estate", target: "5% ±5%", mid: 5, band: 5 },
        { name: "Alternatives", target: "0% ±5%", mid: 0, band: 5 },
        { name: "Cash", target: "0% ±5%", mid: 0, band: 5 },
      ],
    },
    transition: {
      label: "Transition",
      rows: [
        { name: "Stocks", target: "70% ±10%", mid: 70, band: 10 },
        { name: "Fixed Income", target: "No good option", mid: null },
        { name: "Real Estate", target: "20% ±10%", mid: 20, band: 10 },
        { name: "Alternatives", target: "0% ±5%", mid: 0, band: 5 },
        { name: "Cash", target: "5% ±5%", mid: 5, band: 5 },
      ],
    },
    income: {
      label: "Income & stability",
      rows: [
        { name: "Stocks", target: "20% ±10%", mid: 20, band: 10 },
        { name: "Fixed Income", target: "No good option", mid: null },
        { name: "Real Estate", target: "50% ±10%", mid: 50, band: 10 },
        { name: "Alternatives", target: "0% ±5%", mid: 0, band: 5 },
        { name: "Cash", target: "30% ±5%", mid: 30, band: 5 },
      ],
    },
  };

  let purposeKey = "growth";

  function fmt(n) {
    return `${n.toFixed(1)}%`;
  }

  function money(n) {
    return `$${Math.round(n).toLocaleString("en-US")}`;
  }

  function statusFor(row) {
    const yours = actual[row.name];
    if (row.mid == null || yours == null) {
      return { key: "na", label: "n/a", lo: null, hi: null, delta: null };
    }
    const lo = row.mid - row.band;
    const hi = row.mid + row.band;
    const delta = yours - row.mid;
    if (yours < lo) return { key: "under", label: "Under", lo, hi, delta };
    if (yours > hi) return { key: "over", label: "Over", lo, hi, delta };
    return { key: "ok", label: "In band", lo, hi, delta };
  }

  function gapCell(row) {
    const st = statusFor(row);
    if (st.key === "na") return `<td class="gap-na">—</td>`;
    const sign = st.delta > 0 ? "+" : "";
    const cls = st.key === "ok" ? "gap-ok" : st.key === "under" ? "gap-under" : "gap-over";
    return `<td class="num ${cls}">${sign}${fmt(st.delta)} <span class="gap-note">${st.label.toLowerCase()}</span></td>`;
  }

  function renderGuidelines(key) {
    const g = guidelines[key];
    const nameEl = document.getElementById("purpose-name");
    const tbody = document.querySelector("#guidelines-table tbody");
    if (!nameEl || !tbody) return;
    nameEl.textContent = g.label;
    tbody.innerHTML = g.rows
      .map((row) => {
        const yours = actual[row.name];
        const yoursCell =
          row.mid == null
            ? `<td class="gap-na">n/a</td>`
            : `<td class="num">${yours == null ? "—" : fmt(yours)}</td>`;
        return `<tr>
          <td>${row.name}</td>
          <td>${row.target}</td>
          ${yoursCell}
          ${gapCell(row)}
        </tr>`;
      })
      .join("");
  }

  function renderAssetsBands(key) {
    const g = guidelines[key];
    const ribbon = document.getElementById("alloc-ribbon");
    const summary = document.getElementById("bands-summary");
    if (!ribbon) return;

    const rows = g.rows.filter((r) => r.name !== "Fixed Income");
    let under = 0;
    let over = 0;

    ribbon.innerHTML = rows
      .map((row) => {
        const hold = holdings.find((h) => h.name === row.name);
        const pct = actual[row.name];
        const st = statusFor(row);
        if (st.key === "under") under += 1;
        if (st.key === "over") over += 1;
        const bandText =
          row.mid == null ? "No target" : `${row.mid}% ±${row.band}% · ${st.lo}–${st.hi}%`;
        const meter =
          row.mid == null || pct == null
            ? ""
            : `<div class="alloc-meter" aria-hidden="true">
                <i class="alloc-band" style="left:${Math.max(0, st.lo)}%;width:${Math.min(100, st.hi) - Math.max(0, st.lo)}%"></i>
                <i class="alloc-mark" style="left:${Math.min(100, Math.max(0, pct))}%"></i>
              </div>`;
        return `<div class="alloc-item is-${st.key}">
          <div class="alloc-top">
            <span class="alloc-label">${row.name}</span>
            <span class="alloc-status status-${st.key}">${st.label}</span>
          </div>
          <strong>${hold?.dollars == null ? "—" : money(hold.dollars)}</strong>
          <span class="alloc-pct">${pct == null ? "—" : fmt(pct)} · target ${bandText}</span>
          ${meter}
        </div>`;
      })
      .join("");

    if (summary) {
      const parts = [];
      if (under) parts.push(`${under} under`);
      if (over) parts.push(`${over} over`);
      summary.textContent = parts.length
        ? `${g.label}: ${parts.join(", ")} vs target bands`
        : `${g.label}: all classes in band`;
    }
  }

  function setPurpose(key) {
    if (!guidelines[key]) return;
    purposeKey = key;

    document.querySelectorAll(".purpose").forEach((b) => {
      b.classList.toggle("is-selected", b.dataset.purpose === key);
    });

    const select = document.getElementById("assets-purpose");
    if (select && select.value !== key) select.value = key;

    renderGuidelines(key);
    renderAssetsBands(key);
  }

  document.querySelectorAll(".purpose").forEach((btn) => {
    btn.addEventListener("click", () => setPurpose(btn.dataset.purpose));
  });

  document.getElementById("assets-purpose")?.addEventListener("change", (e) => {
    setPurpose(e.target.value);
  });

  setPurpose("growth");

  // ——— Ethics screening ———
  const ethicsBusinessDefs = [
    { id: "alcohol", label: "Alcohol", hint: "Producers, distributors, major retailers" },
    { id: "gambling", label: "Gambling", hint: "Casinos, betting, lottery" },
    { id: "finance", label: "Conventional finance", hint: "Banks, interest lenders, most insurers" },
    { id: "adult", label: "Adult entertainment", hint: "Pornography and related" },
    { id: "pork", label: "Pork / non-halal food", hint: "Primary business in pork products" },
    { id: "tobacco", label: "Tobacco", hint: "Producers and major distributors" },
    { id: "weapons", label: "Weapons / defense", hint: "Defense contractors and weapons makers" },
    { id: "cannabis", label: "Cannabis", hint: "Recreational cannabis businesses" },
  ];

  const ethicsFinancialDefs = [
    { id: "debt", label: "Debt / market cap", min: 10, max: 40, step: 1, unit: "%" },
    { id: "interestInc", label: "Interest income / revenue", min: 1, max: 10, step: 0.5, unit: "%" },
    { id: "interestSec", label: "Interest securities / assets", min: 10, max: 40, step: 1, unit: "%" },
  ];

  const ethicsPresets = {
    zoya: {
      business: {
        alcohol: true,
        gambling: true,
        finance: true,
        adult: true,
        pork: true,
        tobacco: true,
        weapons: false,
        cannabis: true,
      },
      financial: { debt: 33, interestInc: 5, interestSec: 33 },
    },
    strict: {
      business: {
        alcohol: true,
        gambling: true,
        finance: true,
        adult: true,
        pork: true,
        tobacco: true,
        weapons: true,
        cannabis: true,
      },
      financial: { debt: 25, interestInc: 3, interestSec: 25 },
    },
  };

  // Mock equity slice (~$282,558) with screening attributes
  const ethicsHoldings = [
    { ticker: "SPUS", name: "SP Funds S&P 500 Sharia", dollars: 95000, flags: [], debt: 14, interestInc: 0.4, interestSec: 9, purify: 0.002 },
    { ticker: "AMAGX", name: "Amana Growth", dollars: 40000, flags: [], debt: 16, interestInc: 0.6, interestSec: 11, purify: 0.003 },
    { ticker: "AAPL", name: "Apple", dollars: 45000, flags: [], debt: 28, interestInc: 1.1, interestSec: 18, purify: 0.004 },
    { ticker: "MSFT", name: "Microsoft", dollars: 38000, flags: [], debt: 18, interestInc: 0.9, interestSec: 14, purify: 0.003 },
    { ticker: "NVDA", name: "NVIDIA", dollars: 28000, flags: [], debt: 12, interestInc: 0.5, interestSec: 8, purify: 0.002 },
    { ticker: "META", name: "Meta", dollars: 18000, flags: [], debt: 10, interestInc: 0.7, interestSec: 12, purify: 0.003 },
    { ticker: "V", name: "Visa", dollars: 12000, flags: ["finance"], debt: 22, interestInc: 1.5, interestSec: 16, purify: 0.005 },
    { ticker: "BA", name: "Boeing", dollars: 6558, flags: ["weapons"], debt: 45, interestInc: 1.2, interestSec: 15, purify: 0.006 },
  ];

  const ethicsEquityTotal = ethicsHoldings.reduce((s, h) => s + h.dollars, 0);

  let ethicsRules = structuredClone(ethicsPresets.zoya);
  let ethicsPresetKey = "zoya";

  function ethicsEvaluate(h, rules) {
    const reasons = [];
    for (const flag of h.flags) {
      if (rules.business[flag]) {
        const def = ethicsBusinessDefs.find((d) => d.id === flag);
        reasons.push(def ? def.label : flag);
      }
    }
    if (h.debt > rules.financial.debt) {
      reasons.push(`Debt ${h.debt}% > ${rules.financial.debt}%`);
    }
    if (h.interestInc > rules.financial.interestInc) {
      reasons.push(`Interest income ${h.interestInc}% > ${rules.financial.interestInc}%`);
    }
    if (h.interestSec > rules.financial.interestSec) {
      reasons.push(`Interest securities ${h.interestSec}% > ${rules.financial.interestSec}%`);
    }
    return { pass: reasons.length === 0, reasons };
  }

  function markEthicsCustom() {
    ethicsPresetKey = "custom";
    document.querySelectorAll("[data-ethics-preset]").forEach((btn) => {
      btn.classList.toggle("is-selected", btn.dataset.ethicsPreset === "custom");
    });
  }

  function renderEthics() {
    const scoreEl = document.getElementById("ethics-score");
    const bizEl = document.getElementById("ethics-business");
    const finEl = document.getElementById("ethics-financial");
    const tbody = document.querySelector("#ethics-table tbody");
    if (!scoreEl || !bizEl || !finEl || !tbody) return;

    bizEl.innerHTML = ethicsBusinessDefs
      .map(
        (d) => `<li>
          <label>
            <input type="checkbox" data-ethics-biz="${d.id}" ${ethicsRules.business[d.id] ? "checked" : ""} />
            <span><strong>${d.label}</strong><em>${d.hint}</em></span>
          </label>
        </li>`
      )
      .join("");

    finEl.innerHTML = ethicsFinancialDefs
      .map((d) => {
        const val = ethicsRules.financial[d.id];
        return `<div class="ethics-slider">
          <label>${d.label}<span id="ethics-val-${d.id}">${val}${d.unit} max</span></label>
          <input type="range" data-ethics-fin="${d.id}" min="${d.min}" max="${d.max}" step="${d.step}" value="${val}" />
          <div class="range-meta"><span>${d.min}${d.unit}</span><span>${d.max}${d.unit}</span></div>
        </div>`;
      })
      .join("");

    let passDollars = 0;
    let failCount = 0;
    let purify = 0;

    const rows = ethicsHoldings.map((h) => {
      const result = ethicsEvaluate(h, ethicsRules);
      const weight = (h.dollars / ethicsEquityTotal) * 100;
      if (result.pass) {
        passDollars += h.dollars;
        purify += h.dollars * h.purify;
      } else {
        failCount += 1;
      }
      const status = result.pass
        ? `<span class="ethics-pill pass">Pass</span>`
        : `<span class="ethics-pill fail">Fail</span>`;
      const why = result.pass
        ? "Within your screens"
        : result.reasons.join(" · ");
      return `<tr>
        <td><strong>${h.ticker}</strong><span class="holding-name">${h.name}</span></td>
        <td class="num">${fmt(weight)}</td>
        <td>${status}</td>
        <td class="ethics-why">${why}</td>
      </tr>`;
    });

    tbody.innerHTML = rows.join("");

    const passPct = (passDollars / ethicsEquityTotal) * 100;
    const scoreClass = passPct >= 90 ? "is-good" : "is-warn";
    scoreEl.innerHTML = `
      <div class="ethics-metric ${scoreClass}">
        <span class="label">Compliant</span>
        <strong>${fmt(passPct)}</strong>
        <span class="hint">of equity AUM passes your rules</span>
      </div>
      <div class="ethics-metric ${failCount ? "is-warn" : "is-good"}">
        <span class="label">Fails</span>
        <strong>${failCount}</strong>
        <span class="hint">${failCount === 1 ? "holding" : "holdings"} outside your screen</span>
      </div>
      <div class="ethics-metric">
        <span class="label">Purification</span>
        <strong>${money(purify)}</strong>
        <span class="hint">est. impure income on passing holdings</span>
      </div>`;
  }

  function applyEthicsPreset(key) {
    if (key === "custom") {
      ethicsPresetKey = "custom";
    } else if (ethicsPresets[key]) {
      ethicsRules = structuredClone(ethicsPresets[key]);
      ethicsPresetKey = key;
    }
    document.querySelectorAll("[data-ethics-preset]").forEach((btn) => {
      btn.classList.toggle("is-selected", btn.dataset.ethicsPreset === ethicsPresetKey);
    });
    renderEthics();
  }

  document.querySelectorAll("[data-ethics-preset]").forEach((btn) => {
    btn.addEventListener("click", () => applyEthicsPreset(btn.dataset.ethicsPreset));
  });

  document.getElementById("ethics-reset")?.addEventListener("click", () => {
    applyEthicsPreset("zoya");
  });

  document.getElementById("ethics-business")?.addEventListener("change", (e) => {
    const input = e.target.closest("[data-ethics-biz]");
    if (!input) return;
    ethicsRules.business[input.dataset.ethicsBiz] = input.checked;
    markEthicsCustom();
    renderEthics();
  });

  document.getElementById("ethics-financial")?.addEventListener("input", (e) => {
    const input = e.target.closest("[data-ethics-fin]");
    if (!input) return;
    const id = input.dataset.ethicsFin;
    const val = Number(input.value);
    ethicsRules.financial[id] = val;
    const label = document.getElementById(`ethics-val-${id}`);
    const def = ethicsFinancialDefs.find((d) => d.id === id);
    if (label && def) label.textContent = `${val}${def.unit} max`;
    markEthicsCustom();
    // Don't full re-render on every input tick (destroys range focus) — update score/table only
    const tbody = document.querySelector("#ethics-table tbody");
    const scoreEl = document.getElementById("ethics-score");
    if (!tbody || !scoreEl) return;

    let passDollars = 0;
    let failCount = 0;
    let purify = 0;
    tbody.innerHTML = ethicsHoldings
      .map((h) => {
        const result = ethicsEvaluate(h, ethicsRules);
        const weight = (h.dollars / ethicsEquityTotal) * 100;
        if (result.pass) {
          passDollars += h.dollars;
          purify += h.dollars * h.purify;
        } else failCount += 1;
        return `<tr>
          <td><strong>${h.ticker}</strong><span class="holding-name">${h.name}</span></td>
          <td class="num">${fmt(weight)}</td>
          <td>${result.pass ? '<span class="ethics-pill pass">Pass</span>' : '<span class="ethics-pill fail">Fail</span>'}</td>
          <td class="ethics-why">${result.pass ? "Within your screens" : result.reasons.join(" · ")}</td>
        </tr>`;
      })
      .join("");
    const passPct = (passDollars / ethicsEquityTotal) * 100;
    scoreEl.innerHTML = `
      <div class="ethics-metric ${passPct >= 90 ? "is-good" : "is-warn"}">
        <span class="label">Compliant</span>
        <strong>${fmt(passPct)}</strong>
        <span class="hint">of equity AUM passes your rules</span>
      </div>
      <div class="ethics-metric ${failCount ? "is-warn" : "is-good"}">
        <span class="label">Fails</span>
        <strong>${failCount}</strong>
        <span class="hint">${failCount === 1 ? "holding" : "holdings"} outside your screen</span>
      </div>
      <div class="ethics-metric">
        <span class="label">Purification</span>
        <strong>${money(purify)}</strong>
        <span class="hint">est. impure income on passing holdings</span>
      </div>`;
  });

  applyEthicsPreset("zoya");
})();
