# Financial Peace — product mock

A clickable UI exploration for turning muslim.finance from a guide site into a calm **system tool**: set a strategic mix once, list accounts, see the gap, recalibrate a few times a year.

Open [`financial-peace/index.html`](financial-peace/index.html) locally (or via any static server). Nothing is wired to production.

## Why this product

muslim.finance already teaches the Framework of Financial Peace and ships a browser-local portfolio tracker plus a Google Sheet. The sheet is Safeer’s real workflow; the on-page tracker is a first cut. People still bounce between guides, the sheet, and brokerage apps.

**Financial Peace** is the product-shaped next step: one place that holds the system (paycheck split awareness → time-horizon mix → accounts → gap → next action), without turning money into a daily dashboard.

## Product principles

1. **System over tracking.** No net-worth charts that beg to be checked. Recalibrate 2–4× a year.
2. **Allocation first.** Growth / transition / income targets from the existing guides.
3. **One next action.** Home shows the gap or the checklist item that matters, not a KPI wall.
4. **Guides on demand.** Content stays the SEO surface; the app surfaces the right guide at the right step.
5. **Privacy by default.** v1 stays in-browser (same as today’s tracker). Accounts optional later.
6. **Physician path is a funnel, not a fork.** Same product; residency/attending copy and account types when relevant.

## Screens in the mock

| Screen | Job |
| --- | --- |
| Landing | Brand + promise + start |
| Setup | Who you are + time horizon → target mix |
| Home | One next action + quiet status |
| Mix | Target vs actual by asset class |
| Accounts | List every account (evolved tracker) |
| Guides | Contextual reading from existing content |

## Out of scope (on purpose)

Brokerage linking, returns performance, tax filing, zakat calculation (link out), mortgages (Neeyah / partners), social feeds.

## How this relates to the site

- Keep `muslim.finance` as the public guide + SEO home.
- Ship the product as `/peace` (or `app.muslim.finance`) when ready.
- Physician SEO pages remain top-of-funnel into setup with `?path=physician`.
