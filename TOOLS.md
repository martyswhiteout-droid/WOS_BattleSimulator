# TOOLS — every command a future agent needs

All commands run from repo root `E:\WOS\Battle Simulator`. Python lives in the local `.venv` (Windows). `py` = the Windows Python launcher; use `.venv\Scripts\python` when the venv's packages are required.

## Run the app locally (UI + API together)

```
.venv\Scripts\python -m uvicorn wos_sim.predictor.server:app --reload
```
Then open http://127.0.0.1:8000/ — `server.py` serves `prototype/` as static files and exposes `POST /api/predict` and `POST /api/battle`.

VS Code launch configs (`.claude/launch.json`): `prototype` (port 8137) and `prototype-verify` (port 8138).

## Tests & guardrails (run these before claiming anything works)

| Command | What it does | When required |
|---|---|---|
| `py -m pytest` | Full suite — 108 tests in `wos_sim/predictor/tests/` (no pytest config needed) | Any code change |
| `py -m wos_sim.regression` | End-to-end "nothing broke" gate | Any code change |
| `py -m wos_sim.backtest` | **Lab gate (G12, redefined 2026-10-02). MANDATORY before any engine/TURN_PARAMS change lands.** Replays every Type-1 corpus row through `api.predict`; the verdict FAILS if any row listed in `wos_sim/data/lab_baseline.json` stops reproducing (winner, turns ±1, survivors); IMPROVED rows are added deliberately with `--accept-improved`. Each listed row is tagged SOURCE or EVIDENCE by leave-one-out (SOURCE: its deterministic answer uses a cell that cannot be solved without the row, that no repo function re-solves, or that, re-solved without the row, no longer reproduces it; the cell value is stored in the tag); a dropped SOURCE row fails too unless `source_drops_accepted` retires it with a dated reason AND one of its SOURCE cells has a new value (Stage 8R R1); `--tag-sources` refreshes the tags and adds no id. The 13 real army battles and the composition magnitudes are printed report-only (flag `IMPOSSIBLE` = the real winner wins 0 of ≥200 runs); they never affect the verdict. About 70 s. | Any engine change |

## Calibration / analysis harnesses (`py -m wos_sim.X` — not part of the serving path)

| Command | Purpose |
|---|---|
| `py -m wos_sim.demo` | Load & inspect the xlsx workbook data |
| `py -m wos_sim.anchor_eval` | Evaluate engine against the anchor battles |
| `py -m wos_sim.eval_reports` | Evaluate against ingested battle reports |
| `py -m wos_sim.pvp_backtest` | PvP backtest harness |
| `py -m wos_sim.calibrate` / `pvp_calibrate` / `fit_kernel` / `fit_turn_params` / `fit_report` | Fitting harnesses. **Caution:** the 07-09 no-fudge rule (`ENGINE_REBUILD/ENGINE_CHANGE_CHECKLIST.md`) forbids regression-fitting Type-2 reports — check the rule before using these |
| `py -m wos_sim.normalize_reports` | Convert raw ingested reports → normalized scenario format |
| `py -m wos_sim.skill_source_audit --live` | Audit modeled hero skills vs the wiki (regenerates `ENGINE_REBUILD/SKILL_SOURCE_AUDIT.md`, whose tracked copy, a live run committed on 2026-07-07 before the Gen-17 heroes, shows 18 mismatches in 145 checks; run to a scratch file on 2026-12-10: 163 checks, 15 non-ok, the same without `--live`; `--output <file>` writes the report elsewhere) |
| `py -m wos_sim.reconcile_troop_skills` | Reconcile troop skill data |
| `py -m wos_sim.formula_research.stage6_lab_kits` | Lab-law cell (2026-10-02): re-derives the one measured pair cell (G_w for T10 FC2 Infantry with Gatot 3/2/2 against T9: per-battle bands, the joint band, the frozen value and its drift). What the router answers for H01-H11 / AV01-AV03 through `api.predict` (two decided, twelve clocks in abstain notes) is `py -m pytest wos_sim/predictor/tests/test_lab_law.py -q`; the law validator `py -m wos_sim.formula_research.stage6_validate` (11 PASS + the two standing FAILs D6 / W6) must print the same output before and after any router or table change. `py -m wos_sim.formula_research.dt_pooled_divisor_wuming_20261002` re-reads the 2026-09-11 Wu Ming ladder against the divide-rule readings of damage taken (pooled 0.7 %, one divisor per cut 2.4 %, product of (1 - x) 4.8 %) |

## Data ingestion

- **Battle report screenshots → canonical JSON:** follow `.claude/skills/wos-battlereport-ingestion/SKILL.md` (v2 schema, Type-1/Type-2 classification, never fabricate). Validate with:
  ```
  py .claude\skills\wos-battlereport-ingestion\scripts\validate_report.py <file.json>
  ```
- **Refresh hero skill display assets from the wiki:**
  ```
  py scripts\fetch_hero_skill_assets.py
  ```
  (writes to `prototype/assets/` and `wos_sim/data/skill_display/`; numeric skill effects come from the workbook, not this scraper)
- **Add a new hero generation (recipe used for Gen-15, Gen-16 (2026-09-28) and Gen-17 (2026-12-09)):** no workbook edit needed. The wiki's hero pages now live at `https://whiteoutsurvival.wiki/hero/<slug>` (the old `www.whiteoutsurvival.wiki/heroes/<slug>/` address redirects there with new markup); `scripts/fetch_hero_skill_assets.py` and `wos_sim/skill_source_audit.py` were updated for it on 2026-12-09 —
  1. `wos_sim/data/hero_generations.json` (+name → generation/troop), `wos_sim/hero_stats.py` `GEN_STAT` (the wiki hero page's
     "Expedition Attack/Defense %" ÷100 and the exclusive-gear "Expedition Lethality/Health %" ÷100) and `prototype/index.html`
     `ROSTER` + `HERO_GEN_STAT` (must stay in parity with the two Python tables);
  2. `wos_sim/loader.py` `_SUPPLEMENTAL_HEROES` + `_SUPPLEMENTAL_SKILL_ROWS` (one atomic effect per row, workbook column order);
  3. `py scripts\fetch_hero_skill_assets.py --only <Hero> [<Hero> ...]` (merges only those heroes into the display cache, downloads
     portrait + skill icons, updates `prototype/avatars/manifest.json`; add a `SLUG_OVERRIDES` entry if the wiki slug is not the name, or a `PAGE_SLUG_OVERRIDES` entry if only the page's address differs from the icon folder's name; the audit keeps its own table, `HERO_SLUG_FIXES` in `wos_sim/skill_source_audit.py`);
  4. `py scripts\build_widget_effects.py` (regenerates `prototype/assets/widget_effects.js` from the skill book's Widget rows) — then bump the `?v=` query on the two data `<script>` tags in `prototype/index.html` (`skill_display.js`, `widget_effects.js`) so returning browsers refetch the data files;
  5. `py shell\tools\phash_blocklist.py build --roots prototype/avatars prototype/assets wos_sim/data/avatars --out shell\tools\blocklist.json`;
  6. gates: `py -m pytest`, `py -m wos_sim.backtest` (lab gate: no listed row may stop reproducing), `py -m wos_sim.regression`
     (its check of the turn engine's winners on the real anchors A1-A5 has been report only since 2026-10-18,
     CLAUDE.md rule 2 — the engine is CONDITIONAL, see `ENGINE_REBUILD/QA_REPORT.md` — so the gate here is NO NEW
     failures; with Gen-17 added it ended ALL GREEN, 2026-12-10), `py -m wos_sim.skill_source_audit --hero <Hero> --output <scratch file>` from the saved text and again with `--live` (without `--output` it rewrites the tracked `ENGINE_REBUILD/SKILL_SOURCE_AUDIT.md`).

## Deploy (Vercel — demo only; this is NOT the production push to WOSTests.com)

```
npx vercel deploy --prod
```
- Entrypoint: `app.py` (re-exports the FastAPI app). Config: `vercel.json` (`maxDuration: 300`).
- Uses `requirements-vercel.txt` (minimal: openpyxl, numpy, fastapi, pydantic — no scipy/uvicorn). Dev set is `requirements.txt`.
- `.vercelignore` excludes `.venv`, `.pytest_cache`, `.claude`, `ENGINE_REBUILD`, `Scenarios`, `reports`.
- Demo is capped at 1,000 sims/request (`DEFAULT_RUNS=1000`; UI-enforced + API 400). See `VERCEL_DEPLOY.md`.

## Environment notes / gotchas

- Two requirements files diverge on purpose — scipy and uvicorn are dev-only.
- The workbook `WoS battle simulator.xlsx` is the numeric source of truth; `wos_sim/loader.py` reads it via openpyxl.
- Repo is often mid-experiment: expect a dirty `git status` (untracked `wos_sim/data/experiments/NanoMart_*` etc.). Branch: `master` only.
- `prototype/index.html` is UTF-8 — read `UX_BACKLOG.md` §0 before editing.
- `.claude/settings.local.json` holds the Claude Code permission allowlist (incl. `WebFetch(domain:www.whiteoutsurvival.wiki)`).
