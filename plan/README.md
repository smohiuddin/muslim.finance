# muslim.finance Plan (`/peace`)

Planning app (not a Mint-style tracker): checklist modules, sample asset bands, ethics screens, and guides from muslim.finance.

## Dev

```bash
cd plan
npm install
npm run dev
```

Open http://127.0.0.1:5173/peace/

## Deploy (Cloudflare Worker / assets)

From repo root:

```bash
npm run deploy
```

## What’s real vs later

- **Now:** Checklists for Foundations, Investing, Retirement, Estate, Education, Home, and Giving — progress in `localStorage`. Foundations coach (paycheck → two accounts → emergency fund). Guide drawer links to published `/guides/*.html` articles. Sample Assets / Ethics portfolios clearly labeled.
- **Next:** auth, live brokerage sync, editable accounts, production polish on empty states.
