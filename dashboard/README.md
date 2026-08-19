# Canada AI PM job market dashboard

Static snapshot of 30 verified LinkedIn Product Manager jobs in Canada (past 30 days, as of 19 Aug 2026). No live job collection.

## Open locally

From the repo root:

```bash
python3 -m http.server 4173 --directory dashboard
```

Then open http://localhost:4173

## Vercel

Production build (from repo root):

```bash
npm run build
```

- **Build command:** `npm run build`
- **Output directory:** `dist`
- **Install command:** skip (`echo "No npm dependencies"` in `vercel.json`)

The dashboard is a single `index.html` with hash sections (`#overview`, `#skills`, `#trends`, `#jobs`). Unknown paths rewrite to `index.html`.

Regenerate baked-in data after analysis changes:

```bash
python3 scripts/generate_dashboard_data.py
```
