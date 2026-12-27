# The 90-Mile Ledger

A bold, news-like, six-page static website about the U.S.–Cuba crisis, written in plain language from an explicit millennial-left perspective. It is built around a simple rule: **every factual claim gets a source and a date; every judgment is labeled as judgment.**

Snapshot edition: **Dec. 27, 2026**. This is a dated publication, not a live feed.

---

## Open it

Everything needed to run the site is in this folder. No build tools, CDNs, trackers or third-party scripts are required to view the finished site.

- **Quick look:** open `index.html` in a browser.
- **Recommended local preview** (so every asset, including the SVG map, behaves as it would on a server):

  ```powershell
  python tools/serve_site.py
  ```

  Then open <http://127.0.0.1:8000/>. Use a different port with `python tools/serve_site.py 8080`.

- **Publish:** upload the root HTML files and the `assets/` folder to any static host (GitHub Pages, Netlify, Cloudflare Pages, S3, etc.). The generated pages are already in the root. `src/` and `tools/` are the editable source; they are not needed at runtime.

---

## What is on the site

| Page | What it does |
|---|---|
| `index.html` — **Front Page** | Recent headline and analysis, the 60-second brief, four key numbers, the week's recent news, a cost-scorecard preview, the claims-vs-evidence teaser and the editorial lens. |
| `latest.html` — **The Latest** | A newest-first timeline of Dec. 17–27 with status labels, five dates from earlier in 2026, and a watchlist. |
| `ledger.html` — **The Cost Ledger** | Receipts, an explanation of budgeted vs. unbudgeted costs, the four-scenario scorecard, an interactive what-if calculator, unpriced human costs, and a method summary. |
| `evidence.html` — **Claims vs. Evidence** | Five claims tested against the public record, a truth-and-context banner about Cuban authoritarianism, war-powers explainer and April 2026 Senate vote, the left case, a steelman and a “what would change our mind” list. |
| `buildup.html` — **The Buildup** | A custom schematic map, sourced air/sea/land facts with labeled file photos, the reported options menu, and an explanation of what a buildup does and does not prove. |
| `sources.html` — **Sources & Methods** | The editorial statement, label definitions, full cost-model methodology and formulas, all 29 source records, image/type credits, and corrections policy. |

The Front Page is the recommended entry point. Every page is responsive; the six pages share one visual system and are self-contained at runtime.

---

## The editorial idea

- **Lens:** millennial, left-of-center, anti-war, anti-authoritarian, evidence-first. A viewpoint, not neutral stenography and not a slogan.
- **Voice:** direct, analytic, plain English, with a dry sense of humor. The body prose measured at roughly a grade 7–8 Flesch–Kincaid level and about grade 10–11 SMOG in the first edition — high-school accessible without flattening uncertainty.
- **Design:** a broadsheet front page crossed with a forensic dossier. Condensed poster headlines, newsprint paper, pure black, signal red, yellow status stamps, oversized numerals, collage-like image cards, offset shadows, a scrolling wire and a large amount of sourced data. No dark-pattern pop-ups, autoplay or fake “live” indicators.
- **Evidence rules:** `Confirmed` / on the record, `Reported`, `Not decided`, `Analysis`, `Our model`, `Context`. The definitions appear on `sources.html#labels`.
- **Do not blur opinion into reporting.** If you change a verdict on the evidence page, keep it in the analysis cells. If you add a new fact, add a source and date.

---

## Folder map

```text
.
├── index.html                  generated Front Page
├── latest.html                 generated The Latest
├── ledger.html                 generated The Cost Ledger
├── evidence.html               generated Claims vs. Evidence
├── buildup.html                generated The Buildup
├── sources.html                generated Sources & Methods
├── site.json                   site metadata, titles, snapshot dates
├── src/
│   ├── _layout.html            shared header, masthead, nav, ticker, footer
│   ├── index.html              page body source
│   ├── latest.html
│   ├── ledger.html
│   ├── evidence.html
│   ├── buildup.html
│   └── sources.html
├── assets/
│   ├── css/styles.css          design tokens, type, layout, home-page system
│   ├── css/pages.css           inner pages, calculator styling, responsive rules
│   ├── js/site.js              small enhancements (active nav centering, source links)
│   ├── js/ledger.js            interactive cost calculator
│   ├── data/cost-model.json    the single source of truth for the calculator
│   ├── data/cost-model.js      generated browser copy of the model
│   ├── fonts/                  self-hosted WOFF2 fonts
│   ├── img/                    optimized WebP photos + custom SVG pressure map
│   └── favicon.svg
├── tools/
│   ├── build_site.py           assembles src pages + layout → root HTML
│   ├── validate_site.py        stdlib-only link, citation and model checks
│   ├── serve_site.py           local preview server
│   └── generate_map.py         regenerates the schematic SVG from Natural Earth data
├── preview-desktop.png         first-edition desktop screenshot
├── preview-mobile.png          first-edition mobile screenshot
├── research-notes-2026-12-27.md   raw starting notes (not part of the live site)
├── robots.txt
├── .nojekyll
└── README.md
```

**Do not edit the generated HTML in the root directly.** The next build overwrites it. Edit `src/*.html`, `site.json`, the CSS/JS or the cost model, then rebuild.

---

## Daily update ritual

This was designed so a new day is an edit, not a redesign.

1. **Set the new date.** Edit `site.json`:
   - `snapshot_human` → e.g. `Dec. 28, 2026`
   - `snapshot_long` → e.g. `December 28, 2026`
   - `snapshot_iso` → e.g. `2026-12-28`
   - bump `edition` if you like (`VOL. 01 / NO. 02`).
2. **Update the Front Page** in `src/index.html`:
   - lead headline/dek/status if the top line changes;
   - the 60-second brief — **What changed / What it means / What we don’t know**;
   - the four numbers strip if a number moves;
   - the lead Recent News card and the three brief cards (the `.news-receipt` strip belongs to the diesel seizure lead and should be swapped out if that story stops being the lead);
   - the cost promotional rows and evidence quotes only if they change.
3. **Prepend to the timeline** in `src/latest.html`. Use the newest item first; date it; add a status; use the right class on the `<li>`: `timeline__item--confirmed`, `--reported` or `--undecided`. Add the new date to the “last N days” heading.
4. **Update the watchlist** only when a signal actually changes.
5. **If costs change**, edit `assets/data/cost-model.json` (the numbers the calculator uses) **and** the matching static text in `src/ledger.html` and `src/sources.html`, plus the version number. Rebuild and run the calculator checks again.
6. **Add any new source record** at the end of the list in `src/sources.html` using the next number (`s30`, `s31`, …). **Never renumber old sources**: citations across the site point at those IDs. Add the date, publisher, used-for note, and link.
7. **Log a correction or update.** Add a dated line under “Corrections &amp; editions” in `src/sources.html#errors`. If a report changes the picture, add a new dated item to the timeline rather than quietly rewriting yesterday.
8. **Update the ticker** in `src/_layout.html` (two copies of the items exist; change both).
9. **Rebuild and validate:**

   ```powershell
   python tools/build_site.py
   python tools/validate_site.py
   python tools/serve_site.py
   ```

   Then open the site, click the four calculator tabs and the rebuilding checkbox, and check one narrow width.

If you only have time for one update: change the date, edit the Front Page lead story and prepend one timeline item, add the source, rebuild. The site will still be honest about the rest because everything is dated to the snapshot.

### Adding a citation quickly

```html
<a class="cite" href="sources.html#s30" aria-label="Source 30">30</a>
```

Add the matching record in the source list:

```html
<li class="source-item" id="s30">
  <span class="source-item__num">[30]</span>
  <div>
    <h3><a href="https://example.org/story" target="_blank" rel="noopener noreferrer">Story title</a></h3>
    <p class="source-item__meta">Publisher · Dec. 28, 2026</p>
    <p>What this source supports.</p>
  </div>
</li>
```

The validator fails if a citation points to a missing record, if a source record is never cited, or if an internal link/fragment is broken.

---

## The Cost Ledger model

The live calculator reads `window.COST_MODEL`, generated from `assets/data/cost-model.json`. The JSON is also linked on the site for download. Version **1.0**, updated **Dec. 27, 2026**.

**Four scenarios:**

| id | Display | Range | Calculation |
|---|---|---|---|
| `pressure` | Pressure, continued | $31M/day | 365 × $31M ≈ $11.3B total; 365 × $3M ≈ $1.1B unbudgeted. Point estimate from CSIS’s Jan. 2026 snapshot. |
| `limited` | Limited strike | $0.3B–$1.0B over 7–14 days | Low/high targets per day × days × 1.3 weapons × $1.34M average + $31M/day + up to $200M losses. |
| `airwar` | Sustained air campaign | $3B–$14B first 30 days | Same formula at 40–250 targets/day × 30 days + up to $250M/month losses. Slider holds tempo for 1–12 months. |
| `invasion` | Invasion + occupation | $25B–$150B first 12 months | Upfront $15B–$87.5B + $10B–$60B/year occupation + $0–$2.5B/year stabilization (up to 4 years). Rebuilding optional $275B–$375B. |

**Receipts in the model:** $31M/day CSIS posture snapshot; $4.7B+ Costs of War regional operations floor; $835.7M FY2026 USSOUTHCOM obligations; ≈ $40B CSIS Iran war estimate; $3.7B first 100 hours; Tomahawk/JASSM $2.6M vs. cheap guided bombs under $100,000; $10B stabilization and up to $375B reconstruction; $6.612B Cuba electricity-generation estimate; 2003 CRS/CBO Iraq planning figures.

**Important labels:** weapon mix, target counts, durations, occupation troop levels, loss allowances and the inflation factor are **editorial assumptions**, not a government plan. The model is rounded, undiscounted and not a forecast. Human toll, most long-term veterans’ care, borrowing interest, oil-price shocks, trade disruption and opportunity costs are explicitly outside the scenario totals. Full formulas and caveats: `sources.html#cost-method`.

If you change a scenario, keep these in sync: `cost-model.json` → run build (regenerates `cost-model.js`) → static scenario cards and receipts in `src/ledger.html` → method text and table in `src/sources.html` → Front Page scorecard preview (`src/index.html`). Bump the version in the ledger kickers and model.

---

## Build and check

```powershell
python tools/build_site.py      # src/*.html + _layout.html + site.json + model → root HTML + model JS
python tools/validate_site.py   # links, fragments, unique IDs, ARIA refs, alt text, citations, model shape
python tools/serve_site.py      # optional local preview at 127.0.0.1:8000
```

`build_site.py` replaces these tokens in `src/_layout.html`: `{{title}}`, `{{description}}`, `{{page}}`, `{{nav}}`, `{{content}}`, `{{scripts}}`, `{{edition}}`, `{{snapshot_human}}`, `{{snapshot_long}}`, `{{tagline}}`. Content is inserted last, so literal braces in copy do not interfere.

`generate_map.py` needs the Natural Earth 50m GeoJSON in the system temp folder (`ne_50m_admin_0_countries.geojson`); it was used once to generate the self-contained SVG. You do not need to rerun it for ordinary updates.

### QA already performed on this first edition

- Six pages checked over local HTTP at 1440, 1024, 768 and 390 px: no horizontal overflow, all images loaded, all fonts loaded at used weights.
- Link/citation validator: **PASS** — 6 pages, 29 source records, 125 citation links, 4 model scenarios, 8 receipt entries.
- axe-core 4.10.3, WCAG 2.0/2.1/2.2 A+AA tags: **0 violations** on all six pages at 1440 px and 390 px (automated scan, not a guarantee).
- Interactive ledger: tested all four tabs, keyboard arrow navigation, slider changes, rebuilding checkbox and defaults. E.g. pressure 365 days = $11.3B; limited 10 days = $0.4B–$0.8B; air war 1 month = $3B–$14B; invasion year one + rebuilding = $300B–$525B.
- Readability: first-edition body copy samples by Flesch–Kincaid were about grade 7–8.5; SMOG about 10–11.
- All third-party photos are labeled file photos and credited. Fonts are self-hosted. No runtime third-party requests.

These checks will need to be rerun after edits. Browser-based checks used a local Playwright install in a temp folder and were not added as runtime dependencies.

---

## Credits and reuse

- **Typography:** Anton, Barlow Condensed, Newsreader and IBM Plex Mono are self-hosted WOFF2 files under the SIL Open Font License 1.1.
- **Havana photograph:** RenaatPeeters, “DJI 0197 crp wiki,” CC BY-SA 4.0, Wikimedia Commons. Resized/compressed; page CSS crops/filters it. Attribution is printed on the photo and at `sources.html#images`.
- **KC-46A/E-7A photograph:** Richard Gonzales, U.S. Air Force, public domain, via Wikimedia Commons. 2025 file photo.
- **USNS Hershel “Woody” Williams photograph:** Bill Mesta, U.S. Navy, public domain, via Wikimedia Commons. 2019 file photo.
- **Guantánamo photograph:** Bill Mesta, U.S. Navy, public domain, via Wikimedia Commons. 2010 file photo.
- **Map:** original schematic generated from Natural Earth 1:50m country boundaries (public domain). Not to scale, not for navigation.
- **Editorial content:** © 2026 The 90-Mile Ledger. It is an independent editorial project, not affiliated with any government, party, campaign or news organization.

---

## Known limits (keep them visible)

- The site is a **public-record audit**. We could not see classified intelligence, and neither can most readers. It does not claim to know whether an attack will happen.
- The cost model is an **illustrative editorial model**, not a budget score or official forecast. The ranges are wide on purpose.
- Some links point to paywalled, syndicated or Spanish/Ukrainian-language reporting; the source list notes that.
- A static snapshot cannot be a live feed. Do not remove “not a live feed.” Update the date and content instead.
- Automated accessibility checks do not prove usability for every person. Manual testing with a keyboard and screen reader is still worthwhile before a major relaunch.
