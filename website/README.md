# kokkafoundation.org

The Foundation's website. **Source:** kokkaco.com (same stack, type, spacing and logo
motion). **The change:** the Foundation's own world: the MAPS mantra (*Modernization and
Accountability for Public Services*) at the centre, the smiling K, and an evergreen ground
alternating with off-white paper instead of white.

**Production model: content site.** Every page is prerendered to static HTML at build
time (`scripts/prerender.mjs`), so the text is in the HTML and readable without
JavaScript; React then hydrates it for navigation. No Framer Motion, no third-party
scripts or fonts, no cookies.

```bash
npm install
npm run dev       # http://localhost:5173
npm run build     # typecheck, build, prerender every page into dist/
npm run preview   # serve dist/ as the host would
```

## The vocabulary (keep it small)

Checked against the "vibe-coded" diagnosis in `kokkaco-sites/virgil/README.md`.

| | |
|---|---|
| Type | Playfair Display (self-hosted) for headings, never bold; system sans for everything else |
| Tones | `dark` evergreen `#1B3320` (nav, page headers, every other band), `paper` off-white `#F4F2EC` (never pure white), `deep` `#0A1A10` (footer only) |
| Accent | One role, `ink-accent`: mint on dark, forest green on paper. Mint never on paper |
| Section patterns | Four: `PageHeader`, `Split` (heading left, content right), `Rows` (ruled list), `MapsHalves` |
| Links | One style, `TextLink`; one button, the nav's Get Involved |
| Radius / shadow | `rounded` (0.25rem) only; no shadows, no glass, no glow |
| Motion | One easing `cubic-bezier(0.22, 1, 0.36, 1)`; 200ms for interactions, 600ms for the one entrance (fade up on scroll) and the logo intro |
| Images | None. No stock photography; real photographs only when the Foundation has them |

## Files

| Where | What |
|---|---|
| `src/data/content.ts` | **All the copy**, each block tagged with its source (bylaws, strategy, framework, MAPS). Anything tagged `[DRAFT]` was written for the site and needs approving or replacing. |
| `src/pages/` | Home, Mission, Focus areas (what we plan to take on first; none running yet), one page per focus area (`/focus-areas/:slug`), About, Get Involved. |
| `src/assets/`, `public/` | Logos and favicons copied from `../brand/`. Recopy rather than edit. |
| `wrangler.jsonc`, `worker.js`, `public/_redirects`, `public/_headers` | Cloudflare (Workers static assets) on kokkafoundation.org and www: 404 page, redirects from the old `/work`, `/research`, `/focus-areas` and `/ideas` URLs, and security headers. `worker.js` runs only for `/media/*`, adding the byte-range support Safari on iPhone and iPad needs to play the home page video. Deploy with `npm run deploy`. |

Rules carried over from the brand kit: the logo's baby blue is never used for text, and the
site never uses a `@kokkaco.com` address.
