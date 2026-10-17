# CONTEXT_INDEX — "I need to know X → open file Y"

Purpose: this repo has too many docs to read wholesale. Look up your question here, open only the file(s) listed, and respect the **Currency** column — several docs contain stale sections that later docs override.

Currency legend: **CURRENT** (trust it) · **PARTIAL** (trust with the noted caveat) · **HISTORICAL** (background/rationale only) · **STALE-TRAP** (contains statements now known false).

Last audited: 2026-09-10 (rows for the 2026-10-02 hero stat-skill pile change added; no full re-audit).

---

## 1. Quick router

| Your question | Open |
|---|---|
| What is this product supposed to do? Profile JSON schema? | `BRD.md` (§9 for schema) |
| What is the confirmed formula for game mechanic X? | `GAME_RULES.md` (find the section; prefer later dated corrections) |
| How do hero stat skills combine (with each other, with a widget, with a buff item)? Is a captain's skill inside the displayed panel? | `GAME_RULES.md` §6t (+ §2): three piles, skills in NO panel (measured on Health with two captains' skills; joiners, copies, timed rows and A/D/L are adopted, not measured); data `wos_sim/data/experiments/Health_Eleanora_Patrick_2026-10-01/`; plan + results `wos_sim/formula_research/EXPERIMENT_SKILL_POOLS.md`; engine change `PATCH_NOTES.md` 2026-10-02 |
| Why do Bonus Overview / scouted / battle-report stats differ? How do I convert one panel into another (OCR mapping)? | `docs/STAT_PANELS_FORMULA.md` (CONFIRMED 2026-08-05 law) + `GAME_RULES.md` §6s |
| What do Experts (Romulus, Gareth-3, Valeria, Fabian) buff, and by how much per level? | `docs/EXPERTS_RULES.md` |
| What is the engine ⇄ app data contract? | `ENGINE_INTERFACE.md` |
| What are the binding rules before I change the engine? | `ENGINE_REBUILD/ENGINE_CHANGE_CHECKLIST.md` ← **most current policy** |
| What is the current strategic direction? | `ENGINE_REBUILD/DEEPSEEK_FORMULA_DERIVATION_BRIEF.md` (newest doc, 07-10) |
| Is the engine trustworthy? For what? | `ENGINE_REBUILD/QA_REPORT.md` (read TOP entry only) |
| What's the chronological history of how we got here? | `STATUS.md` (read HIGHEST-numbered sections first) |
| What known bugs are open in the predictor layer? | `QA_FINDINGS.md` |
| How do I run / test / deploy anything? | `TOOLS.md` |
| What must pass before something ships to WOSTests.com? | `PRODUCTION_CRITERIA.md` |
| How do we turn the prototype into the paid SaaS? (shell, Supabase, Stripe, OCR, gate pipeline) | `PRODUCTION_PLAN.md` (Stage-2 DRAFT — not yet red-teamed or approved for execution) |
| How do I ingest a battle report screenshot? | `.claude/skills/wos-battlereport-ingestion/SKILL.md` |
| How do I design and write up a lab battle for Martin to fight (any new experiment)? | `.claude/skills/WOS-BattleExperiment-Writing/SKILL.md` (thought process, owner constraints, the standard battle, the exact table format; example `wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md`) |
| Which lab findings of 7-10 October 2026 are in which engine, with the battles that fixed them? | `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` (one row per finding: label, data folder and ids, GAME_RULES 6v block, lab_engine symbol, tests, production status) |
| Which joiners / captains / formation are optimal for a rally or garrison, and how do I present the figures? | `.claude/skills/WOS-optimal-joiner-analysis/SKILL.md` (model in `docs/joiner_redteam_2026-10-07/final/`, accepted table format `JOINER_TABLE_2026-10-10.md`) |
| Which real SvS battles can each engine not reproduce, and why did 182 lead with Karol? (191 v 182, 10-11 Oct 2026) | `docs/svs_191v182_2026-10-10/ANALYSIS_1_IMPOSSIBLE_BATTLES.md` and `ANALYSIS_2_KAROL.md` (2026-10-13, plain-words answer first; evidence and scripts in `review_2026-10-12/`); the earlier `SVS_191v182_ANALYSIS.md` is superseded |
| How will users OCR their stat-panel screenshots (architecture, engines, costs)? | `docs/OCR_SERVICE_PLAN.md` (proposal 2026-08-05, awaiting Martin) |
| Where is the clickable OCR-flow UX mock (screenshot → scan → review → fill)? | `prototype/mocks/ocr_flow_mock.html` — self-contained; serve `prototype/` statically (e.g. `py -m http.server 8790 --directory prototype`) → `/mocks/ocr_flow_mock.html`; evaluator-approved 2026-08-06, NOT wired to the API |
| What are the BINDING owner decisions for the OCR feature's flow (per-side OCR, S5 layout, hero defaulting, tiering)? | `docs/OCR_UX_FLOW_SPEC.md` (build spec / PRD, 2026-08-06) |
| How do I BUILD the OCR feature (executor-ready TDD tasks with code + golden vectors)? | `docs/plans/2026-08-06-ocr-panel-tdd-plan.md` (Tasks 0–12; Task 12 gated on owner PNGs) |
| What do I paste into Codex to execute the OCR build plan? | `docs/plans/2026-08-07-codex-ocr-build-prompt.md` (verbatim prompt + owner pre-flight) |
| How do I QA the OCR feature to production standard (edge cases, unhappy paths, release gate)? | `docs/OCR_QA_PLAN.md` |
| How do I deploy the shell (with OCR) to a VPS as password-gated private staging, pre-Clerk? | `docs/VPS_DEPLOY_RUNBOOK.md` (2026-08-29; Hostinger KVM2 + Docker + Caddy basic_auth stopgap) |
| How do I (Martin) hands-on test the shipped OCR feature (run command, pro-in-dev, fixture walkthroughs, expected values, suite commands)? | `docs/OCR_TEST_INSTRUCTIONS.md` (written at merge, 2026-08-15) |
| Can we run OCR free on Google's Gemini API (1,500/day), and how do we set it up? | `docs/OCR_GEMINI_FREE_TIER.md` (verified 2026-08-06; setup walkthrough + caveats) |
| What are the chief-gear / chief-charm / hero-gear / widget LADDERS, and does OCR need them? | `docs/GEAR_LADDERS.md` (2026-08-07: charm 1–16 + gear 110 rungs codified; law needs NO gear levels — proven on account C; Leth/HP non-max sub-question OPEN) |
| What are the Gen-16 heroes (Seigel/Ursar/Aisling), how are their skills encoded, and how do I add the NEXT generation? | `TOOLS.md` § "Add a new hero generation" (recipe); `wos_sim/loader.py` `_SUPPLEMENTAL_SKILL_ROWS` (rows + wiki text); `docs/GEN16_QA_GATE.md`; tactics `docs/GEN16_TACTICS.md`; engine caveat `ENGINE_HANDOFF_refresh_window.md` |
| Where is the FULL set of Type-1 deterministic battle data? (check here BEFORE asking Martin) | `wos_sim/data/experiments/_corpus/` — `TYPE1_CORPUS.md` (human table + coverage matrices), `TYPE1_CORPUS.json` + `corpus.py` (query CLI); OCR corrections pre-applied (`corrections.json`); rebuild with `build_corpus.py` after new ingestion |
| What's the current formula-derivation state / how do I continue it? | `.claude/skills/run-stage/SKILL.md` + `wos_sim/formula_research/STAGE5_SPEC.md` (+ `STAGE5_PREFLIGHT_REVIEW.md` audit) |
| I'm editing the front-end — what must I not break? | `UX_BACKLOG.md` (§0 encoding rules + "already done" list) |
| I'm changing how the UI **looks/moves** (styling, components, polish) | `prototype/DESIGN_SYSTEM.md` — binding visual contract (use skill `.claude/skills/wos-ui-styling/`); enforced by `wos_sim/predictor/tests/test_ui_style_guard.py` + `prototype/style_baseline.json` |

---

## 2. Product & rules docs (root)

| File | Answers | Read cost | Currency |
|---|---|---|---|
| `BRD.md` | Product vision: G2 Predictor + G1 Optimizer; functional reqs M1–M7; profile JSON contract (§9); phasing; acceptance criteria | 18 KB, medium | **PARTIAL** — vision is current; its "~10-15% accuracy" framing is optimistic vs. actual engine state |
| `GAME_RULES.md` | Source of truth for confirmed game mechanics: stat-bonus aggregation law, expedition activation, battle mechanics, troop skills, §6b–6r dated calibration discoveries, §7 open items | 58 KB, large — **skim by heading, never read whole** | **PARTIAL** — authoritative, but combat is SIMULTANEOUS (later correction, commit `dcf1917`); early first-strike text is superseded by the dated corrections later in the file |
| `STATUS.md` | Session-by-session engine/working-state history, §18–23 = latest (turn-engine recalibration, joiner suppression, overfit guardrail) | 44 KB, large — read newest sections only | **STALE-TRAP (banner applied 07-11)** — header says "updated 07-02" but content runs to 07-08; early sections describe abandoned fit states; §22 dedup claim reversed later (see §6 below) |
| `ROADMAP.md` | The E-0…E-11 engine task numbering (still cited elsewhere); two-track engine/app plan | 9.6 KB, medium | **HISTORICAL** — predates the ENGINE_REBUILD turn engine and the no-fudge pivot; keep only for E-task references |
| `ENGINE_PLAN.md` | Farm/PvE kernel derivation; `farm_engine.py` BEST_PARAMS provenance | 8 KB, medium | **HISTORICAL** for PvP; still accurate for the farm/PvE kernel |
| `ENGINE_INTERFACE.md` | The engine⇄predictor seam contract: `Unit` input, `RunRecord` output, `run_batch`, CRN/determinism, T12 params, Final-Stats panel (§7), per-stat buff channel (§8), `skill_telemetry` shape (§9) | 23 KB, med-large | **CURRENT** — definitive interface reference |
| `ENGINE_REPLY.md` | Why `engine_meta` returns path + model_error; honesty-badge rationale; severe fraction 0.35 | 7.6 KB, medium | **HISTORICAL** — decisions implemented; rationale only |
| `ENGINE_HANDOFF_joiner_stacking.md` | Joiner Skill-1 stacking: the dedup was WRONG and was removed (commit `8e816f2`) | 4.8 KB, short | **CURRENT** — overrides QA_REPORT & STATUS §22 on this point |
| `ENGINE_HANDOFF_kill_matrix.md` | Kill-matrix / per-turn telemetry handoff | 6.7 KB, short | CURRENT |
| `ENGINE_HANDOFF_winprob_surface_what_varies.md` | Why the headline win% sits at exactly 25%/75% for every near-even (garrison) scenario: one-bit display collapse x `def_k=0.45` stuck bit x band-edge cliff/non-monotone; 35-variation repro, G12 check of `def_k=1.0` (6/13, gate-blocked), proposed fix = surface hold rate / casualty margin / strength ratio / branch + continuous call-stability headline | 12 KB, medium | **IMPLEMENTED 2026-09-10** (commit `41a17ea`: call-stability headline + 'what moved' strip; G12 7/13, Brier 0.2011) |
| `ENGINE_HANDOFF_refresh_window.md` | Pre-existing engine bug found by the Gen-16 QA gate (2026-09-28): `_add_active_effect` keeps the FIRST firing's start when a window refreshes, so cadence==duration skills (Ursar S2, Vulcanus S3, Rufus S2, Dominic S2, Elif S3, Ahmose S3, Logan S1) go dark after their first window and 19 more are partly dark (70 timed rows / 26 skills on the shipped tree). One-line fix APPLIED 2026-09-28 (owner decision; `PATCH_NOTES.md`); RAW_05 display miss accepted into the golden baseline pending a `winprob` decisive-disagree rework (option b); `eval_reports.py` silent-miss detector fixed | 10 KB, short | **CURRENT — fix applied; option (b) follow-up open** |
| `PATCH_NOTES.md` | Newest-first patch notes with gate results per change (started 2026-09-28: Gen-16 heroes, refresh-window engine fix + RAW_05 accepted consequence, silent-miss detector fix, GAME_RULES §3 stacking wording; 2026-09-30: every-N-turn first fire, Ahmose 5-turn cycle; 2026-10-01: displayed-win% joiner fold + decisive-disagree rework, **per-attack chance skills affect that attack only — Mia S1/S2, Flora S1, Reina S2 dodge**; 2026-10-02: **hero stat skills add in one pile per stat and sit outside every panel — captains' stat skills now apply with a final panel**; 2026-10-02 (later): **lab law — the deterministic router DECIDES H10 / H11 and gives only the target's death clock (in an abstain note, no winner) for H01–H09 and AV01–AV03: `SideProfile.hero_levels`, Eleonora / Patrick / Ahmose kits, one measured T10-FC2 cell, a linear count rule; the army engine is unchanged and is what the facade shows on an abstain**) | short | **CURRENT** — append here for every user-visible change |
| `wos_sim/formula_research/EXPERIMENT_DT_STACKING.md` + `dt_stacking_ladder.py` | PRE-REGISTERED experiment: how the game composes k copies of a Damage-Taken joiner (Wu Ming −25%): additive / multiplicative / engine-today (gamma 0.30) / capped, frozen prediction table + ±5% decision rule; Gatot-instrument design (the DT side must die), control ladder for joiner troops; triggered by `Gen15_Rally_WM` (3× WM holds 99/100 in the sim) | 6 KB, short | **ENGINE CHANGED 2026-09-16** — `TURN_PARAMS["modifier_stacking"]="multiplicative"` (DT measured, DD by symmetry; G12 7/13, Brier 0.1817); max-level rungs infeasible (owner) |
| `wos_sim/formula_research/EXPERIMENT_GATOT_SHIELD.md` | PRE-REGISTERED experiment (2026-10-01, DESIGNED, not fought): does the Gatot S2 shield act as a subtractive per-turn budget or a multiplier against INFANTRY dealers, and do N dealers pool linearly or as √N — four candidate laws (L0/S0/LB/SB) anchored on G01 (30 T6 Inf kill 1 Gatot-led T1 Inf in 52 turns) with a frozen prediction table (N = 5…60; budget models CAP below N\* 21.6 / 15.6), rungs 30→20→25→10→15 + knife edge, decision rule, what changes in the engine either way | 9 KB, short | The engine's Gatot S2 is a +30% Def proxy; the lab law abstains (`gatot_kit_unmeasured_inf_dealer`); the per-unit law + √N pooling + 72% budget reproduces G01 (50.7 vs 52) with no fitted constant |
| `wos_sim/formula_research/EXPERIMENT_SKILL_POOLS.md` + `health_pools_20261001.py` | PRE-REGISTERED five tests (A–E, 2026-10-01) of how hero stat skills combine with each other, with a widget and with a buff item; **Test A FOUGHT as the nine-battle Health ladder H01–H09 plus the H10/H11 follow-up (2026-10-02)**: three piles (standard × special [widget + item, added] × hero skills [added]), skills are in NO panel, results in §9 (measured: Health, two captains, one widget, one item); the script prints every candidate law's residuals. Tests B–E designed, not fought | 16 KB, short | **CURRENT (2026-10-02)** — law in `GAME_RULES.md` §6t / §2, implemented in `pvp_turn_engine._stat_multiplier` (`PATCH_NOTES.md` 2026-10-02) |
| `QA_CONTEXT.md` | QA onboarding: source-of-truth doc order, full `wos_sim/data/` inventory, claims register, known weaknesses | 9.8 KB, medium | **PARTIAL** — data inventory valid; "round-3 mechanism ACTIVE" framing predates the turn engine |
| `QA_FINDINGS.md` | Concrete defect list w/ file:line: fast-path gate over-claiming, hardcoded `engine_model_error=0.13`, aliased RunRecords, perf misses | 12 KB, medium | **PARTIAL** — structural findings (confidence over-claiming) still open; verify others against code before re-reporting |
| `QA_PROMPT.md` | Reusable QA brief for the UI/API layer (adversarial payloads, form-reader robustness, a11y) | 4.5 KB, short | CURRENT |
| `UX_BACKLOG.md` | Front-end backlog from Nielsen critique; §0 UTF-8 encoding discipline; shipped-do-not-regress list (mobile) | 14 KB, medium | CURRENT |
| `prototype/DESIGN_SYSTEM.md` | **Binding visual contract** for `prototype/index.html`: palette tokens, material recipes (glossy buttons, game tiles, glass sliders, parchment cards), motion grammar, append-only style "rounds", verification steps. Palette/self-containment enforced by `test_ui_style_guard.py` + `prototype/style_baseline.json` | 8 KB, short | CURRENT (2026-07-11) |
| `docs/plans/2026-07-07-ux-backlog.md` | Task-by-task implementation plan for the UX backlog (NOT a duplicate of UX_BACKLOG.md) | 14 KB, medium | CURRENT |
| `docs/STAT_PANELS_FORMULA.md` | The three stat panels (Bonus Overview ⇄ scouted ⇄ battle report) mapped by one deterministic law: multiplicative special fold, enemy-penalty divisors, U hero block, OCR conversion recipes | 10 KB, short | **CURRENT (2026-08-05)** — CONFIRMED zero-fudge on same-state captures; open items §7 inside |
| `docs/EXPERTS_RULES.md` | Expert system rules + per-level skill tables (full: Romulus, Gareth-3, Valeria, Fabian; brief: all 10 as of Aug 2026); worked buff totals for Martin's expert levels | 18 KB, medium | **CURRENT (2026-08-05)** — wiki-sourced, UNKNOWNs flagged inline, never-fabricate honored |
| `docs/GEN16_QA_GATE.md` | Independent QA gate for the Gen-16 hero add (Seigel/Ursar/Aisling): plan, per-check results; Round 1 (2 MAJOR) → Round 2 (engine-fix side effect BLOCKER + detector bug) → Round 3 (pre-fix shipped state) → Round 4 (engine refresh-window fix review: APPROVED WITH NOTES) | ~110 KB, long | **CURRENT (2026-09-28)** — read the latest Round section first |
| `docs/GEN16_AUDIT.md` | Independent post-QA audit of the Gen-16 construction (front-end ⇄ back-end seamlessness) | short | **CURRENT (2026-09-28)** |
| `docs/GEN16_TACTICS.md` | Combat-tactics assessment of the Gen-16 heroes: garrison/rally formations, captain trios, joiners, the three substitution scenarios; engine evidence under both engine variants (FIXED = the engine as it now ships since 2026-09-28; SHIPPED = pre-fix); caveats | long | **CURRENT (2026-09-28)** — directional; engine CONDITIONAL |
| `docs/OCR_SERVICE_PLAN.md` | Stat-panel OCR architecture: client-side tesseract.js primary ($0/scan) → VPS RapidOCR fallback; vision-LLM tier DEFERRED to a future build; **D1 decided: free tier = NO OCR, manual input only** (both owner 2026-08-06); deterministic parser + reconciliation vs the panel law; phased rollout, costs, risks | 30 KB, medium | **PROPOSAL (2026-08-05, owner-amended 08-06)** — complements (does not replace) shell's battle-report LLM OCR |
| `VERCEL_DEPLOY.md` | Deploy steps; demo capped at 1,000 sims/request | 0.6 KB, trivial | CURRENT |
| `PRODUCTION_PLAN.md` | SaaS productionization plan: shell architecture, Supabase data model, Stripe, OCR service, IP-safe asset pack, `promote.py` gate pipeline, phases 0–5 | 11 KB, medium | **DRAFT (2026-07-11)** — Stage 2 of architectural review; pending red-team + Martin approval before execution |

## 3. ENGINE_REBUILD/ (turn-engine effort — docs only, code lives in `wos_sim/`)

| File | Answers | Currency |
|---|---|---|
| `00_HANDOVER.md` | Rebuild mission ("kills must drive the result"); exact comps/outcomes of ground-truth anchors report_001/002 | **STALE-TRAP (banner applied 07-11)** — opens with "SPEC ONLY. No engine code has been written." **FALSE**: `pvp_turn_engine.py` (1,717 lines) is built, tested (47 tests), and is the default API path |
| `01_BUILD_SPEC.md` | Turn-engine architecture: data structures, `base_strike_damage()`, skill-packet kill attribution (§4), turn loop, calibration knobs | CURRENT (architecture reference) |
| `02_TDD_TESTS.md` | Ordered TDD tiers 0–5 for the engine | CURRENT |
| `03_QA_CALIBRATION.md` | Acceptance gates G1–G12; **G12 = the LAB GATE (binding; redefined 2026-10-02: Type-1 corpus replayed through `api.predict`, ratchet in `wos_sim/data/lab_baseline.json`; the 13 real battles are report-only with an IMPOSSIBLE flag)**; calibration procedure; honesty audit. §8 keeps the retired 2026-07-08 winner-lock text as history | CURRENT — G12 (lab gate) actively enforced; the rest of the file still carries the pre-no-fudge calibration narrative |
| `04_WHATS_LEFT.md` | Reuse-vs-build inventory B1–B10 | HISTORICAL — checklist essentially delivered |
| `05_ANCHOR3_AMANDA_OMAR.md` | Scouted-mode double-count bug (fixed); bypass/wall-holding diagnostics | HISTORICAL — diagnostic record |
| `06_NEXT_FIXES.md` | Prioritized engine fixes as of 07-08 (P1 refit, P2 anchor-3 inversion, P3 18 skill-audit failures, P4 honesty surface) | **PARTIAL** — P1 approach overtaken by no-fudge pivot; P3 + structural-bypass gap remain open |
| `07_CONTROLLED_EXPERIMENTS.md` | Evidence that grind-magnitude and winner-ranking are coupled through `def_k`; counter-triangle data | **STALE-TRAP (banner applied 07-11)** — its headline "km 1.206→2.41 landed" was REVERTED by commit `036e4ed` (07-10, "remove km fudge") |
| `ENGINE_CHANGE_CHECKLIST.md` | **THE governing rule (07-09):** Type-1 exact-fit zero-fudge; Type-2 distribution-only; mandatory `py -m wos_sim.backtest` — **gate redefined 2026-10-02 (Martin: "no fudge factors should exist and that includes anything that predates my declaration")**: blocking = Type-1 corpus rows reproduced (REPRODUCED definition, ratchet `lab_baseline.json`); the 13 real battles report-only | **CURRENT — overrides all earlier calibration narratives** |
| `DEEPSEEK_FORMULA_DERIVATION_BRIEF.md` | Current direction (07-10): clean-room derivation of the deterministic battle formula from NanoMart/MiniMart controls; list of params considered fudges; hidden-HP hypothesis | **CURRENT — newest strategic doc** |
| `QA_REPORT.md` | Engine certification status. Top entry (07-08, 4th pass): **CONDITIONAL** — winner/ranking certified on A1–A4; A5 tracked coin-flip miss; near-even survivor depth NOT certified. Locked TURN_PARAMS history | **PARTIAL** — read top entry only; its "kept dedup" claim is reversed by `ENGINE_HANDOFF_joiner_stacking.md` |
| `SKILL_SOURCE_AUDIT.md` | Per-hero/per-slot workbook-vs-wiki alignment: 145 checks, 18 mismatches (G10 FAIL) | CURRENT (generated artifact) |

## 4. Code map (what's authoritative)

| Path | What it is | Status |
|---|---|---|
| `wos_sim/pvp_turn_engine.py` | Turn-by-turn skill-firing engine, per-proc kill attribution, telemetry | **AUTHORITATIVE / DEFAULT** (`engine="turn"` hardcoded in server.py) |
| `wos_sim/predictor/` | The app layer: `api.py` (facade — the ONLY entry point), `construct.py`, `kernel.py` (seam), `summary.py`, `serialize.py`, `winprob.py`, `validate.py`, `server.py` (FastAPI) | CURRENT |
| `wos_sim/predictor/tests/` | All 108 tests (13 files; largest: `test_pvp_turn_engine.py` = 47) | CURRENT |
| `wos_sim/pvp_engine.py` | Older aggregate engine | LEGACY but load-bearing: `_side_damage`, `COUNTERS`, absorption reused by turn engine; fallback path in `engine_meta` |
| `wos_sim/pvp_kernel.py`, `proc.py`, `battle.py`, `farm_engine.py`, `farm_fit.py` | Prior engines / calibration artifacts | LEGACY — do not assume current behavior |
| `wos_sim/models.py`, `loader.py`, `mechanics.py`, `troop_catalog.py`, `hero_stats.py`, `t12.py`, `reports.py`, `assemble.py` | Data/model core; `loader.py` reads the xlsx workbook | CURRENT |
| `wos_sim/` module harnesses (`regression`, `backtest` + `lab_gate` (the blocking lab gate; data `wos_sim/data/lab_baseline.json`), `pvp_backtest`, `calibrate`, `fit_*`, `anchor_eval`, `eval_reports`, `normalize_reports`, `skill_source_audit`, `reconcile_troop_skills`, `demo`) | Run as `py -m wos_sim.X`; not part of the serving path | CURRENT (see TOOLS.md) |
| `prototype/index.html` | THE live UI — single file, ~3,300 lines, styles+JS inline | CURRENT — active work area |
| `prototype/wos-style-*.html`, `*-preview.html` | Design mockups, NOT wired to the API | Do not confuse with the live UI |
| `app.py`, `vercel.json`, `requirements-vercel.txt`, `.vercelignore` | Vercel serverless deploy (see TOOLS.md) | CURRENT |
| `WoS battle simulator.xlsx` | 2.8 MB workbook — **numeric source of truth** for stats/skills | CURRENT — do not edit casually |

## 5. Data & scenarios

| Path | What it is |
|---|---|
| `wos_sim/data/` | Reverse-engineering data: battle reports, skill display metadata; inventory catalogued in `QA_CONTEXT.md` |
| `wos_sim/data/experiments/NanoMart_*` | Controlled 1v1/NvM experiment series (mostly UNTRACKED, mid-ingestion) — feeds the DeepSeek derivation |
| `wos_sim/data/experiments/Health_Eleanora_Patrick_2026-10-01/` | H01–H11, Type-1 Gatot-clock Health ladder (Eleonora 4/4/4, Patrick S1 L1/L2, widget 0/5 %, item 0/10/20 %; H10/H11 = Patrick alone / no hero): canonical v2 JSONs, `HEALTH_LADDER.csv`, `SKILLS.csv`, `STATS.csv`, `sources/`. Basis of the three-pile law; analysed by `py -m wos_sim.formula_research.health_pools_20261001` |
| `Scenarios/*.json` | Saved battle setups in the BRD §9 profile format (the exact `/api/predict` payload shape) |
| `Scenarios/normalized/` | 13 real battle-report anchors converted to scenario format; `T12_01/02` are the two ENGINE_REBUILD ground-truth anchors |

## 6. Stale traps & contradictions (read before trusting any single doc)

**Update 2026-07-11:** the five worst offenders (`STATUS.md`, `ROADMAP.md`, `ENGINE_REBUILD/00_HANDOVER.md`, `ENGINE_REBUILD/07_CONTROLLED_EXPERIMENTS.md`, `ENGINE_REBUILD/QA_REPORT.md`) now carry a dated **status banner at the top of the file** stating exactly which claims are superseded and where the current truth lives. Original content is untouched (append-only lab-notebook convention). The list below remains as the consolidated record.

1. **Joiner dedup:** `QA_REPORT.md` + `STATUS.md` §22 say dedup kept → **REVERSED** by `ENGINE_HANDOFF_joiner_stacking.md` (07-09, commit `8e816f2`). Dedup is removed.
2. **km fudge:** `07_CONTROLLED_EXPERIMENTS.md` celebrates km→2.41 → **REVERTED** by commit `036e4ed` (07-10) under the no-fudge rule.
3. **Calibration philosophy:** STATUS / QA_REPORT / 06_NEXT_FIXES / 03_QA_CALIBRATION treat fitting `def_k`, `rate`, `mod_gamma`, `K_skill` as legitimate → the 07-09 `ENGINE_CHANGE_CHECKLIST.md` declares them fudges. **The checklist wins.**
4. **"SPEC ONLY" in `00_HANDOVER.md`** — false; the turn engine is built and default.
5. **TURN_PARAMS values drift across docs** — no single doc states current values. Ground truth = the code (`wos_sim/pvp_turn_engine.py`) at HEAD, not any doc.
6. **`STATUS.md` header date (07-02)** — misleading; content runs to 07-08 and the repo has moved further since.
7. **BRD accuracy framing** ("~10-15%") — optimistic; PvP is directionally trustworthy only (7/13 real-battle winners; misses are structural).
7b. **"G12 = 13 golden real battles, pass count may only increase" (`golden_baseline.json`, `locked_pass`, `golden_regression()`, `test_golden_anchors.py`)** appears in 07-08 … 10-01 docs (STATUS, QA_REPORT, PATCH_NOTES, GAME_RULES, handoffs) → **RETIRED 2026-10-02** by Martin's decision; G12 is now the lab gate (`py -m wos_sim.backtest`; Type-1 corpus, ratchet `lab_baseline.json`). The "G12 7/13", "9 of 13" figures in those docs are history, not a gate; `golden_baseline.json` is a historical record.
8. **Two near-identical-size UX docs are NOT duplicates** — `UX_BACKLOG.md` (brief) vs `docs/plans/2026-07-07-ux-backlog.md` (implementation plan).
9. **Hero stat skills "inside the panel" / "multiplying each other":** `GAME_RULES.md` §2 (before 2026-10-02) filed hero expedition-skill stat buffs in the standard pool; `ENGINE_REBUILD/05_ANCHOR3_AMANDA_OMAR.md` L1 and the 07-08 `QA_REPORT.md` entry say the final/scouted panel already contains each side's own permanent stat skills (the engine then suppressed captains' stat rows); `GAME_RULES.md` §6l and older engine comments say stat skills multiply each other (`Prod(1 + skill_i)`). **All superseded 2026-10-02** by the Health ladder (§6t): hero skills are in NO panel, two different captains' Health increases ADD into one pile (MEASURED; joiners, copies, timed rows and A/D/L are adopted, not measured), the pile multiplies the panel at face value; engine, `ENGINE_INTERFACE.md` §7 and §2 corrected. The engine's stat multiplier follows the law, but the engine does NOT yet replay the lab battles (`PATCH_NOTES.md` 2026-10-02, "What mirroring the lab battles still needs"). **Later 2026-10-02 (owner: "never apply fudge factors ever, use deterministic algorithms"):** stat cuts / self-penalties are ONE divisor `1/(1 + Σ cuts)` with no `mod_gamma` and no floor, damage-taken / damage-dealt cuts pool in one divisor per channel, increases keep the product; the older "cuts compose as a product / mod_gamma squeezes them" statements (`GAME_RULES.md` §3 and §6l, `ENGINE_REBUILD/*`, the 2026-09-16 DT-stacking verdict) are superseded. `docs/GEN16_AUDIT.md` NOTE-1, `docs/GEN16_QA_GATE.md` NOTE-4 and `docs/GEN16_TACTICS.md` item 13 describe the old suppression and are historical.

## 7. Maintenance rule for this index

When you finish a work session that changes project state (new doc, reversed decision, new governing rule, engine certification change), append/update the relevant row here and bump the "Last audited" date at the top. Keep entries one line each — this file must stay skimmable.
