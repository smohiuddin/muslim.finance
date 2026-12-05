# muslim.finance Plan

Planning app (not a Mint-style tracker): plan modules, asset bands, ethics screens, and guides.

## Dev

```bash
cd plan
npm install
npm run dev
```

Open http://127.0.0.1:5173

## Deploy (Cloudflare Worker / assets)

```bash
npm run deploy
```

Uses account `muslim.finance` via `wrangler.toml`.

## What’s real vs later

- **Now:** React app with routed screens, localStorage for purpose / ethics / not-relevant, sample portfolio data from the Investment Portfolio Template shape.
- **Next:** auth, live brokerage sync, editable accounts, checklist progress persistence, production guide URLs on muslim.finance.
