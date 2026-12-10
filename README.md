# GreySky's PoE 3.30 build guides (multi-build)

Static personal guide site. A home page lists every build; each build has its own page at
`/builds/<slug>`. Current builds:

| Slug | Build | Status |
|---|---|---|
| `earthshatter-berserker` | Earthshatter Berserker (Library_IT_guy, 3.29 Reddit guide plus updated 12 Nov PoB still titled [3.29]; campaign gems and LEVELING 1–6 trees from that paste, compared with ImExile and followed where stronger; checked vs 3.30.0) | **Main 3.30** (featured, order 1; Phil’s pick since 12 Nov 2026) |
| `boneshatter-juggernaut` | Boneshatter Juggernaut (Zizaran / Maxroll 3.29 guide, Ziz’s PoB with 3.30 notes; checked vs 3.30.0; head-to-head vs Earthshatter on both pages) | **Backup 3.30** (order 2; added 12 Nov 2026) |
| `penance-brand-elementalist` | Penance Brand Ignite Elementalist (animeprincess, 3.29 guide checked vs 3.30.0) | **Alternative** (order 3) |
| `toxic-rain-pathfinder` | Toxic Rain Pathfinder (PathofEvening, 3.29) | Archived (order 4) |

## How it works
- `builds/<slug>.json`: **all build-specific data**: hero, callouts, sections (HTML strings), the leveling
  intro, vendor regexes, and Acts 1–10. Each act is a list of blocks:
  - `{"type":"route","steps":[{"id":"a1s1","n":1,"text":"..."}, {"id":"a1o1","text":"...","optional":true}]}`
  - `{"type":"setup","kicker":"after X","cards":[{"slot":"...","nlink":"4-link","unlinked":false,"gems":[{"name":"Penance Brand","color":"b","new":true}]}],"note":"..."}`
    (`color`: r = strength, g = dexterity, b = intelligence, w = white; `new: true` shows the NEW tag)
  - `{"type":"checkpoint","id":"cp-act3","label":"Act 3","items":[["Links","..."]],"rule":"...","checks":[["c3-link","..."]]}`
  - `{"type":"html","html":"..."}` for anything else.
- `common.json`: shared sections (launch timing, resist-penalty callout, general Fast leveling tips).
  A build can append its own tips with `fastExtra`, or replace the whole list with `fastOverride`.
- `build.mjs`: zero-dependency Node renderer (shared templates). Writes `dist/index.html` (home),
  `dist/builds/<slug>.html`, and copies `styles.css` and `app.js`. Vercel runs it on every deploy (`vercel.json`).
- `app.js`: checkboxes, the "I'm in Act" control, tabs, copy buttons, and the header build switcher. localStorage keys
  are namespaced per build with the build's `storageKey` (`<storageKey>-checklist`, `<storageKey>-acts`).

## Add a new build
1. Copy an existing file in `builds/` to `builds/<new-slug>.json`.
2. Set `slug` (must match the file name), `name`, `class`, `ascendancy`, `status` (e.g. "Main 3.30",
   "Alternative", "Archived"), `order`, a **new unique `storageKey`**, `pob`, `summary`, and the content.
   Step and checkbox ids must be unique inside the build (the build script fails on duplicates).
3. Only one build should have `"featured": true`. It is the home page's featured card, and old root anchors
   like `/#act-3` redirect to it.
4. Run `node build.mjs` and open `dist/index.html` to check. Then deploy (Vercel project `poe-guide-330`).

Old single-page links such as `https://poe-guide-330.vercel.app/#checkpoints` redirect to the featured build with
the same anchor. Inside build pages, `#act-N`, `#checkpoints`, and checkpoint anchors (`#cp-act3`, ...) open and
highlight the right act.

## Regenerating builds (generators in `tools/`)
- Earthshatter: `cd tools && python3 patch4_swap.py && python3 es_data.py` writes `builds/earthshatter-berserker.json`
  **Do not regenerate blindly:** on 13 Nov 2026 (afternoon) the campaign act cards, bandit route, lab notables and early-maps swap were edited in the JSON from the new PoB (`pobb.in/-qaBw-u7dKYl`). `acts_es.py` / the campaign strings in `es_data.py` are stale.
  (`es_gchoice.py` holds the "Why this guide" comparison; `patch4_swap.py` is idempotent and also patches `pb_data.py` strings).
- Penance: `pb_data.py` is stale (it writes to `../../poe-guide-330-site/` and still contains Heist text that was removed by hand from the
  JSON). Edit `builds/penance-brand-elementalist.json` directly; `patch4_pb_json.py` applied the 12 Nov 2026 main/backup swap.
- Boneshatter: `cd tools && python3 bs_data.py` writes `builds/boneshatter-juggernaut.json`. It reads the Earthshatter JSON's acts (`bs_acts.py` rewrites every build-specific line from Ziz's PoB, gem sources from Exile Leveling), `bs_tree.py` reads `/workspace/ziz.xml` and the 3.29 tree data in `/workspace/pob/tree.json`.
- `patch5_compare.py` (idempotent; run last: `python3 es_data.py && python3 bs_data.py && python3 patch5_compare.py`) adds the "Earthshatter vs Boneshatter Juggernaut" section to the Earthshatter JSON, sets Penance = Alternative (order 3) and Toxic Rain order 4, and patches the matching strings in `es_data.py` and `es_gchoice.py`.
- Status as of 12 Nov 2026: Earthshatter = Main 3.30 (featured, order 1; about 60% confidence after the Boneshatter head-to-head), Boneshatter Juggernaut = Backup 3.30 (order 2), Penance = Alternative (order 3), Toxic Rain = Archived (order 4).


## Interactive features (added 12 Nov 2026)
All client code is `viewer.js` (no dependencies) and styles are at the end of `styles.css`. Data is static JSON, lazy-loaded.

| Feature | Where | Data |
|---|---|---|
| Gem hover/tap tooltips | socket cards, gem mentions in the text, gems in the PoB panel | `data/<slug>-gems.json` (loaded on page load, ~40-200 KB) |
| Paper doll (gear grid, flasks, jewels, swap) with PoB tooltips | "Gear, gems and passive tree" section (`#viewer`, tabs per PoB stage) and a collapsible "Show example gear" panel in every gear checkpoint | `data/<slug>-pob.json` + `assets/art-<slug>.json` (item/gem art as data URIs) |
| Passive tree (canvas, pan/zoom/pinch, node hover/tap, ascendancy mini-map, keystones/notables/mastery/tattoo lists, fullscreen) | same section, per stage | `data/tree.json` (shared) |
| Act readability highlighter | every act route step, intro, link-setup note and checkpoint text, plus a color legend | `highlight.json` (NPC/boss/zone/quest/key/points words) + each build's gem names |

Which stages show where is configured in `viewer.json` (default stage, source order, checkpoint -> stage mapping, labels).
A build without an entry in `viewer.json` (Toxic Rain) gets gem tooltips and the highlighter but no viewer.

### How the data is generated (`tools3/`, committed output, nothing here runs on Vercel)
1. `/workspace/pob/venv/bin/python tools3/extract_pob.py [slug]`: loads each decoded PoB XML (`/workspace/pob/<id>.xml`; pobb.in/<id>/raw is url-safe base64 zlib) into **headless Path of Building** (`/workspace/pob/pobsrc`, via `lupa`), switches spec/item set/skill set per stage, and writes `data/<slug>-pob.raw.json` (item tooltips exactly as PoB renders them, PoB stat sheet, gem groups with level/quality, allocated nodes, masteries, tattoo overrides, jewel sockets). Stage -> gear/skill set matching uses the `{n}` numbers or equal titles. Which PoB files feed which build is the `BUILDS` table at the top of that script.
2. `python3 tools3/build_assets.py` (stdlib only; downloads and caches into `tools3/cache/`):
   - `data/<slug>-gems.json`: RePoE-fork `gems.json` (3.29 game data; **GGG has not shipped 3.30 data files yet**, so numbers are 3.29) plus the `NOTES330` overlay in the script (Flame Link, golems, Pact of Beidat, Winter Orb, Transfusion, Vaal Sacrifice, Berserk) taken from forum threads 4013680 and 4013898. Gems that do not exist in the 3.29 export (e.g. Herald of the Hive) show a "no data" tooltip.
   - `data/<slug>-pob.json`: the raw file with PoB colour codes turned into HTML and item art resolved from RePoE base item / unique art paths.
   - `data/tree.json`: GGG `skilltree-export` `data.json` at commit 550fb34 ("3.30.0 preview"), converted to node positions (orbit maths as in PoB), stats and edges. The PoB stages are 3.29 (ImExile 3.28); every allocated node exists in 3.30, and the only changes on nodes these builds use are keyword markup, not values.
   - `assets/art-<slug>.json`: item/gem art (RePoE-fork exports GGG's art as webp) as data URIs, one file per build; the webp originals are cached in `assets/art/` and are not deployed.
3. `python3 tools3/build_highlight.py` writes `highlight.json` (zone names come from RePoE `world_areas.json`; NPC/boss/quest/key lists are hand-curated at the top of the script).
4. `node build.mjs` (what Vercel runs) renders pages, applies the highlighter at render time and copies `data/` (minus `*.raw.json`) and `assets/art-*.json` into `dist/`.

When the 3.30 game data lands (RePoE-fork re-export) rerun `build_assets.py` after deleting `tools3/cache/gems.json`, `base_items.json`, `uniques.json`, and update the tree commit in the script if GGG republishes. When a PoB changes, re-decode it to `/workspace/pob/<id>.xml` and rerun steps 1-2.

## Path of Exile 2 area (added 8 Dec 2026, multi-build since 10 Dec 2026)
Separate from the PoE 1 builds. Everything lives in `poe2/` (JS modules with HTML strings, not in `builds/`, so PoE 1 code never reads them):

| Page | Source | Status |
|---|---|---|
| `/poe2` (`dist/poe2.html`) | `poe2/hub.mjs` | The plan (weekend + mid-week), launch overview and pre-flight, build cards, starter shortlist and avoid list. Old `/poe2#anchor` links redirect to the sword page (`legacyHashTarget`). |
| `/poe2/djinn-disciple` | `poe2/builds/djinn-disciple.mjs` | **Launch pick · weekend** (order 1, `featured`) |
| `/poe2/sword-knight` | `poe2/builds/sword-knight.mjs` | Second character · mid-week (order 2). Keeps its original `storageKey` so existing ticks survive. |

To add a PoE 2 build, drop `poe2/builds/<slug>.mjs` (file name must match `slug`) with a **new unique `storageKey`**, `order`, `status`, `hero`, `callouts`, `before`, `stages`, `after` and optional `levelingIntro`; `build.mjs` picks it up, lists it in the switcher, sidebars and home page, and fails on duplicate ids or storage keys. Each build reuses `app.js` (stages use the `.act-block` / `act-N` ids). Skills and supports are rendered as neutral cards (no socket colors, no `data-gem` tooltips). PoE 2 styles are at the end of `styles.css`. Source text: `/home/box/agent-data/poe-kb/POE2-1.0-sword-duelist-plan-2026-12-08.md`. Deploy script used (Vercel REST API, production): `/workspace/poe-guide-330-deploy/deploy.py` (needs `VERCEL_TOKEN` in the environment). TODO on launch day: fill the Pending items (passive tree, PoB/poe.ninja data, Cyclone supports).

## Play mode (added 10 Dec 2026)
Shared by every guide page (`app.js`, styles at the end of `styles.css`), state in `localStorage["play-mode"]`:
- **"You are here" bar** fixed at the bottom of any page with act/stage blocks: current act, ticked count, the act's skills, the next unticked step, **✓ Done** (ticks it through the normal checkbox handler), **Show** (scrolls to the step), **▼** to minimise. It follows the "I'm in act" buttons.
- **A+** toggles larger text (scales the root font size). **Keep screen on** uses the Screen Wake Lock API (hidden where unsupported) and re-takes the lock when you come back to the tab.
- PoE 2 build modules can set `stageWord` ("Act"), per-stage `label` (e.g. "5–6") and `html` (extra block after the skill cards), `quickLinks` (hero buttons + indented TOC entries), and `planner`: `null` shows a "pending" pill, a URL shows an "Open the 1.0 build planner" button. **Launch day:** paste the Djinn creator planner URL into `planner` in `poe2/builds/djinn-disciple.mjs`.
