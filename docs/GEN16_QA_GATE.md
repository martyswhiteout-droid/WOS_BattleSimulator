# Gen-16 heroes (Seigel / Ursar / Aisling) — independent QA gate

**Round 1 · 2026-09-28** · Reviewer: independent QA gate (Claude, sub-agent; did not write the change)
Scope: uncommitted working tree vs `HEAD 0f35431`. Tree fingerprint `b079fdc8f3343a1e`
(`git diff HEAD` + hashes of untracked files). The fingerprint did not change during the review.

**Verdict: `GATE: BLOCKED`.** There are 0 BLOCKER, 2 MAJOR, 4 MINOR and 11 NOTE findings (§3).

In short:
- **The data is right.** All 35 skill rows, the stat block (2131.70 % / 532.50 %), the portraits, the icons, the manifests, the blocklist and the front-end tables match the live wiki. They also match the conventions of existing heroes. Every existing hero's rows are byte-identical to HEAD, and no engine file changed. Every claimed gate reproduces exactly.
- **MAJOR-1: Ursar Skill 2 (Horn of the Ancients) stops working after turn 2.** The skill keeps "firing" every 2 turns, and the UI shows it firing, but its Lethality buff and Defense debuff never apply again. The cause is an existing engine bug in how refreshed effect windows are merged. The same bug already disables Vulcanus S3, Rufus S2, Dominic S2, Elif S3 and others.
- **MAJOR-2: the new tests do not protect the data.** 18 of 24 plausible encoding errors (a wrong sign, side, receiver, cadence or magnitude) pass the new tests. Four of them pass the entire `wos_sim` suite.

---

## 1. QA plan

All QA scripts live in the session scratchpad `…\scratchpad\qa\`. None of them write to the repo. `run_all.sh` re-runs every scripted check. It creates a detached HEAD worktree for the comparisons and removes it afterwards.

| ID | Check | Command / inspection | Pass criterion |
|---|---|---|---|
| **A — data fidelity** | | | |
| A1 | Live wiki re-fetch | `py qa/qa_live_wiki.py` (fetches seigel-6, ursar, aisling, hank-2 live) | 9/9 skill names and texts equal `hero_skills.json`, except the documented title fix "Rock Strom" → "Rock Storm". Expedition Atk/Def = 2131.70 % and Special Leth/HP = 532.50 % on all three pages (Hank control: 1961.56 / 490.00). Widget sentences match the encoding. |
| A2 | Field-by-field audit of all 35 rows | `py qa/qa_rows_audit.py`. This compares against the QA gate's own encoding written from the wiki text at level 5. | 35/35 rows match on source, context, side, receiver, attribute, mechanic, per-proc value, cadence, trigger unit, duration, duration unit, damage category, target, probability and category. `amount` equals per-proc × min(duration/cadence, 1) and equals `assemble.expected_amount`. |
| A3 | Stat block | Compare `GEN_STAT[16]`, `_SUPPLEMENTAL_HEROES` and `HERO_GEN_STAT[16]` with the wiki numbers | 21.317 / 5.325 = 2131.70 % / 532.50 % ÷ 100, using the same mapping as the Hank control. The generation-to-generation step is consistent. |
| A4 | Conventions vs existing heroes | `py qa/dump_rows.py Hervor Gatot Vulcanus Xura "Wu Ming" Hendrik Fred Ligeia Eleonora Greg` | Every Gen-16 row matches an existing, validated pattern, or the difference has no effect on the engine. |
| A5 | `hero_generations.json` | Diff | +3 entries, integer generation 16, correct troop class, alphabetical position. |
| **B — engine semantics** (controlled constructs through `construct.build` → `skill_defs_from_matchup` → `_passive_mods` / `simulate_turns`; `api.predict` for B15) | | | |
| B1–B15 | 32 checks, see §2 | `py qa/qa_engine_semantics.py` | Each effect lands on the intended side, class, stat and channel, with the intended magnitude and cadence. Details per row in §2. |
| B6d | Timed modifier rows actually applied turn by turn | `py qa/qa_refresh_generic.py Ursar:Lancer Aisling:Marksman Seigel:Infantry Vulcanus:Marksman`. This records every `_apply_row_to_mods` call made from `_build_mods`. | Each row is applied on exactly the union over firings f of [f, f + duration − 1]. |
| B16 | Real-report cross-check of the Ursar S2 cadence | `py qa/qa_labrat_ursar.py`. Uses the stage-6 1v1 law on the only Ursar battle in the corpus. | Only the encoded cadence reproduces the report's 139 S2 triggers. |
| B17 | Forecast impact of B6d | `py qa/qa_refresh_impact.py`. Compares the shipped engine with a QA-only monkeypatch that re-anchors a refreshed window. | Informational only. |
| **C — front-end** | | | |
| C1 | `ROSTER` / `HERO_GEN_STAT` parity; portrait files; data blobs | `py qa/qa_frontend_parity.py` | Both-direction parity with `hero_generations.json` and `GEN_STAT` for every generation. All portraits exist. Nine names and icons ("Rock Storm") and three widget rows are present. |
| C2 | Pickers in the real UI | Browser on a fresh origin `http://127.0.0.1:8137/`, so `localhost` localStorage is not read | Default captains unchanged. "Gen 16" is the first option. Picking it sets the Gen-16 trio on both sides. Class pickers list Gen-16 first with a "G16" tag, and search works. Widget labels follow the rally/garrison role. |
| C3 | Forecast and telemetry | Browser: 10-run forecast with the Gen-16 trio on both sides | `/api/predict` and `/api/battle` return 200. All 9 skill names and icons render. |
| C4 | Console and image loading | Browser console and network logs; in-page `Image()` decode of the 12 files | 0 console errors. 12/12 images return 200 and decode at 350×350 (avatars) and 128×128 (icons). |
| C5 | Encoding discipline (UX_BACKLOG §0) | Part of `qa_frontend_parity.py`, plus `grep -c "Â\|â€\|â—\|âš" prototype/index.html` | Strict UTF-8, BOM unchanged, 0 mojibake, CRLF unchanged, diff = 2 lines, no non-ASCII added. |
| C6 | Style guard | `py -m pytest wos_sim/predictor/tests/test_ui_style_guard.py -q` | 7 passed. |
| C7 | Will the updated data files reach returning users? | `curl -sI http://localhost:8137/assets/widget_effects.js`; `server.py` `_NoCacheHTML`; `<script src>` in `index.html` | The two data files are revalidated or version-busted, so they cannot fall out of step with `index.html`. |
| **D — assets** | | | |
| D1–D7 | Files, dimensions, manifests, blocklist, regenerated JS, `hero_skills.json`, provenance | `py qa/qa_assets.py` (D7 downloads the source URLs) | All pass. See §2. |
| D8 | The documented recipe reproduces the artifacts | Copy the new fetch script and `hero_generations.json` into a scratch HEAD worktree, then run `fetch_hero_skill_assets.py --only Seigel Ursar Aisling` | Outputs are byte-identical to the committed ones, apart from the timestamp. |
| **E — regression safety** | | | |
| E1 | Runtime catalog, HEAD vs working tree | `qa_dump_catalog.py` in both trees, then `qa_compare_catalog.py` | 541 existing SkillBook rows identical and in the same order; +35 rows. Roster, profiles, `GEN_STAT` 1–15 and the validate known-hero set unchanged apart from +3 heroes. |
| E2 | Workbook untouched | `git diff HEAD -- "WoS battle simulator.xlsx"`; blob hash | No diff; blob hash = HEAD. |
| E3 | No engine logic change; `TURN_PARAMS` untouched | `git diff --stat HEAD --` on engine, api, construct, kernel, winprob, server, models, assemble; hunk list of `loader.py` | Empty. `loader.py` hunks are data tables plus one note string only. |
| E4 | Diff scope | `git status --porcelain -uall` | Only expected files. |
| E5 | All suites | pytest (wos_sim, repo root, shell), node, style guard | Numbers match the claims. |
| E6 | `backtest` and `regression` vs HEAD | Run in both trees and diff the outputs | Identical. The only regression FAIL already exists at HEAD. |
| **F — completeness** | | | |
| F1 | Every place that lists heroes or generations | `grep -rl` for Estrella / Viveca / Hank; `GEN_STAT` values; `range(1, 16)`, `<= 15`, `max_gen`; `hero_generations` consumers | Every hit is either updated, data-driven, or judged not to need Gen-16. |
| **G — tests** | | | |
| G1 | Do the new tests pin the encoding? | `py qa/qa_test_mutation.py`: 24 in-memory mutants of `_SUPPLEMENTAL_*` | Every plausible wrong sign, receiver, side, cadence, context or magnitude fails a new test. |
| G2 | Does anything else in the suite catch the survivors? | `py qa/qa_test_mutation_full.py M01\|M09\|M12\|M19` (full `wos_sim` pytest run inside the mutated process) | Informational. |

---

## 2. Results

| ID | Result | Evidence |
|---|---|---|
| A1 | **PASS** | All 9 names and texts identical to the live wiki; the only difference is the title fix "Rock Strom" → "Rock Storm". All three pages show `Expedition Attack 2131.70% Defense 2131.70%` and `Expedition Lethality 532.50% Health 532.50%`. Hank control: 1961.56 / 490.00. Widgets: Seigel "Defender Troops Lethality by 15%", Ursar "Rally Troops' Attack by 15%", Aisling "Defender Troops' Defense by 15%". |
| A2 | **PASS** | 35/35 rows (Seigel 11, Ursar 13, Aisling 11) match every field. Display amounts check out: Ursar S2 Lethality 0.30 (2/2 duty), Defense −0.15 (1/2), S3 0.50 / 0.125; Aisling S2 0.50 / −0.10, S3 0.1333. All equal `assemble.expected_amount`. |
| A3 | **PASS** | 21.317 / 5.325 in `GEN_STAT`, `_SUPPLEMENTAL_HEROES` and `HERO_GEN_STAT`. Step from 15 to 16 = 1.7014 Atk/Def (14→15 = 1.7013, 13→14 = 1.7014) and 0.425 Leth/HP (constant across generations). See MINOR-2 for provenance. |
| A4 | **PASS** | Seigel S1 = Eleonora S1 / Greg S3 (Friend ×3 Health 0.25). Seigel S3 = Hervor S2 / Wu Ming S1 (Normal −0.25 and Skills −0.30, same numbers). Ursar S1 = Gatot S3 (Foe ×3 Attack −0.25). Ursar S2 cadence = longest duration, as Vulcanus S3 does; B16 adds real-game evidence. Ursar S3 = Ligeia S2 / Xura S2 (every 2 Strikes, extra-damage packet plus a 1-turn target damage-taken debuff). Aisling S1 = Wu Ming S2. Aisling S2 debuff on all three enemy classes = Fred S3. Aisling S3 = Hendrik S3. The differences that remain have no engine effect (NOTE-5). |
| A5 | **PASS** | Aisling, Seigel and Ursar added with integer generation 16 and troops Marksman, Infantry and Lancer, each in alphabetical position. |
| B1a–c | **PASS** | Seigel as captain produces skill 1–3 definitions; no widget definition when `widgets_in_panel=True`. S1 applies +0.25 own Health to all three classes. With `panel_is_final=True`, S1 and S2's own-side row are suppressed, like Hank S1 (NOTE-4). |
| B2a–b | **PASS** | Seigel S2: own Infantry Attack −0.20; enemy Lancer and Marksman −0.35; enemy Infantry and own Lancer/Marksman untouched. The enemy Lancer stack view shows Attack × 0.878768 (= 0.65^0.30 from the engine's `mod_gamma`; NOTE-11). |
| B3a–b | **PASS** | Seigel S3: `normal_dt_mult` 0.75 and `skill_dt_mult` 0.70 on own Infantry only. Direct damage check (enemy Lancer hitting our Infantry, with and without S3): ratio 0.7500 on normal hits, 0.7000 on skill hits. |
| B4 / B8 / B12 | **PASS** | With `widgets_in_panel=False`: Seigel widget is garrison-only, +0.15 Lethality on all classes; Ursar widget is rally-only, +0.15 Attack; Aisling widget is garrison-only, +0.15 Defense. None appear in the other role, and no widget definition exists when `widgets_in_panel=True`. |
| B5 | **PASS** | Ursar S1 is passive: enemy Attack −0.25 on all three classes; own Attack untouched. |
| B6a–b | **PASS** | Ursar S2: every 2 Turns, 2-turn window, not damage-bearing. In a 194-turn battle it fires on turns 1, 3, 5, … (97 triggers). |
| **B6c** | **FAIL** | From turn 3 onwards, own Lancer/Marksman Lethality and enemy Defense are no longer applied. Recorded values for the first 4 turns, enemy Infantry Defense: [−0.3, 0, 0, 0]. See MAJOR-1. |
| **B6d** | **FAIL** | Ursar S2 Lethality rows applied on 2 of the 194 turns they should cover; Defense rows applied on 1 of 97. Controls measured with the same script are correct: Ursar S3 target damage-taken 97/97, Aisling S2 enemy damage-dealt 61/61, Hendrik S2 102/102, Hank S2/S3 37/37 and 93/93, Xura S2 97/97, Fred S3 49/49, Eleonora S3 78/78. |
| B7a–e | **PASS** | Ursar S3: damage-bearing, every 2 Strikes, triggers from the Lancer stack only. Triggers 97 = floor(194 Lancer strikes / 2), on even turns. ×1.25 damage taken on the enemy front class on firing turns only. 77,032 skill kills over 194 turns; S1 and S2 have 0 kills. |
| B9 | **PASS** | Aisling S1 is passive: own damage dealt ×1.20 on all classes, normal and skill channels. |
| B10a–c | **PASS** | Aisling S2 and S3 fire every 3 Turns from the Marksman stack, on turns 1, 4, 7, … (61 triggers in 183 turns = ceil(T/3)). S2 applies enemy damage dealt ×0.70 on all classes and both channels, on firing turns only. |
| B11a–b | **PASS** | Aisling S2 gets 49,863 skill kills and S3 13,297; S1 has none. The S2 : S3 packet ratio is exactly 3.75 (= 1.50 / 0.40). |
| B13 / B13b | **PASS** | Joiners Seigel, Ursar, Aisling, Seigel give exactly 4 Skill-1 definitions and nothing else. The duplicate Seigel S1 stacks to +0.5625 Health (1.25² − 1). A joiner Seigel S1 still applies with `panel_is_final=True`. |
| B14a–d | **PASS** | `hero_generation` returns 16 for all three. `hero_stat(16)` = 21.317 / 5.325. The construct relayer on a mixed trio (Seigel g16 + Gen-15 Lancer/Marksman) removes exactly 1.7014 Atk/Def and 0.425 Leth/HP from the Gen-15 classes, and the Gen-15 enemy is unchanged. In the UI, switching Gen 15 → Gen 16 moves Infantry Defense in the final panel by +170.14 % (= 2131.70 − 1961.56). |
| B15 | **PASS** | `api.predict` with the turn engine: all 9 skill names appear in both own and enemy telemetry (widgets too with `widgets_in_panel=False`); `engine_path = pvp_turn_engine`. |
| B16 | **PASS** (supports the encoding) | Lab Rat report `FarSeer_1v1_T1InfvT1Inf_Ursarlvl2_…_013710.json`: Ursar Lv2, S2 triggers = 139. The stage-6 law gives T0 = 294.39 turns. Cadence every 2 turns predicts 138 firings (−0.7 %). Every 1 turn predicts 260 (+87 %) and every 3 turns predicts 94 (−32 %); both rejected. The engine as shipped (debuff only in the first window) predicts 148 (+6.5 %). The real battle therefore contradicts the B6c behaviour. |
| B17 | Info | Ursar-led rally vs Gen-15 garrison (n=200): own losses 37.7 % as shipped vs 34.4 % with re-anchored windows; mean rounds 12.5 vs 11.3. Gen-16 mirror: 30.5 % vs 30.8 %; rounds 14.2 vs 12.8. Displayed win % unchanged (0.691) in both. |
| C1a–d | **PASS** | `ROSTER` (57) matches `hero_generations.json` (57) in both directions. `HERO_GEN_STAT` equals `GEN_STAT` for generations 1–16. All portraits present. `skill_display.js` holds the 9 names and icons; `widget_effects.js` holds 3×3 widget rows. |
| C2 | **PASS** | Fresh origin: defaults are still Hank / Estrella / Viveca and "Gen 15". The generation select lists "Gen 16", "Gen 15" … "Gen 1". Choosing Gen 16 sets Seigel / Ursar / Aisling on both sides. Widget labels on the rally side show only Ursar "+15% Attack"; on the garrison side Seigel "+15% Lethality" and Aisling "+15% Defense". Class pickers show Seigel/G16, Ursar/G16 and Aisling/G16 first, and the joiner picker lists them after "No joiners". Searching "ursar" finds Ursar only in the Lancer picker. The `localhost` origin starts on Gen 16 only because an earlier session saved `wos:lastConfig:v2` in localStorage. |
| C3 | **PASS** | `POST /api/predict` 200 and `POST /api/battle` ×2 200. The telemetry lists every Gen-16 skill with its `assets/hero_skills/<slug>/skill_N.png` icon. Per-turn proc icons read e.g. "You: Rock Storm (turn 1) killed 1,835 troops" and "Horn of the Ancients (turn 1 / 3 / 5 …)" (the last is misleading, see MAJOR-1). |
| C4 | **PASS** | 0 console messages. All 12 new images plus both JS blobs are served with HTTP 200 and are byte-identical to disk. The in-page decode gives 350×350 and 128×128. |
| C5 | **PASS** | 0 mojibake (HEAD also 0). No BOM before or after (UX_BACKLOG §0 claims a BOM exists; that statement is stale and predates this change). 5733/5733 CRLF. `numstat 2 2`. No non-ASCII added. |
| C6 | **PASS** | 7 passed. |
| C7 | **FAIL** | Response headers: `content-type: application/javascript`, `last-modified`, `etag`, no `Cache-Control`. The script tags have no version query, so the files are cached heuristically. See MINOR-4. |
| D1 | **PASS** | 3 avatars are PNG 350×350; 9 icons are PNG 128×128; no stray files. These are the same dimensions as the Gen-15 assets. |
| D2 | **PASS** | Both manifests: sha1, bytes, generation "16" and file name match disk. Other entries in `prototype/avatars/manifest.json` are identical to HEAD (54 → 57 entries). |
| D3 | **PASS** | 355 → 367 entries: exactly the 12 new images added and none removed; the rest of the diff is ordering. phash values recompute. A fresh rebuild is identical apart from the `built` date. |
| D4 / D5 | **PASS** | `skill_display.js` and `widget_effects.js` equal their regenerations, modulo CRLF (Windows `write_text`). |
| D6 | **PASS** | 54 existing records unchanged; only the 3 heroes and `generated_at` added. Heroes are no longer in alphabetical order (MINOR-1). |
| D7 | **PASS** | All 12 local files are byte-identical to the live `source_icon_url` / `source_media`. Icon ids …4 / …5 / …6 map to S1 / S2 / S3 for each hero. |
| D8 | **PASS** | Recipe step 3 re-run in a scratch worktree: 12 images and the prototype manifest byte-identical; `hero_skills.json` and `skill_display.js` equal apart from the timestamp. |
| E1 | **PASS** | HEAD has 541 rows; the working tree has the same 541 in the same order, plus 35 Gen-16 rows. Roster, profiles, `GEN_STAT` 1–15 and known heroes unchanged apart from +3. |
| E2 | **PASS** | Workbook blob `e8b150f9…` = HEAD; mtime 2026-07-06. |
| E3 | **PASS** | No diff in `pvp_turn_engine.py` (so `TURN_PARAMS` untouched), `pvp_engine.py`, `api.py`, `construct.py`, `kernel.py`, `winprob.py`, `server.py`, `models.py` or `assemble.py`. `loader.py` hunks are only @302 (note text), @331–348 (heroes) and @419–526 (rows). |
| E4 | **PASS** (see NOTE-8) | 17 modified files, including `TOOLS.md` (recipe; not in the change summary). 14 untracked: 12 images, `scripts/build_widget_effects.py`, and **`prototype/formula_reference.html`, which is unrelated (dated 2026-09-05)**. |
| E5 | **PASS** | `pytest wos_sim`: 299 passed, 2 xfailed (HEAD 296 / 2; +3 = the new tests). Repo root: 837 passed, 2 xfailed. Shell: 538 passed. Node: 261 pass, 1 skipped (262). Style guard: 7. |
| E6 | **PASS** | `backtest`: 7/13 winners (baseline 7), "VERDICT: PASS", byte-identical to HEAD. `regression`: the only FAIL is "turn engine ranks anchors A1-A4 … A4:D/31t", byte-identical to HEAD, so it already existed (claim confirmed). `skill_source_audit` (cached and `--live`): 9 checks, 1 non-OK (Ursar skill_2 "every 2 turns"; heuristic, expected). |
| F1 | **PASS** with notes | Data-driven and fine: OCR `fill_mapper.buildGenTable` / `defaultHeroes` (built from `hero_generations.json`; the production controller does not pass a gen table), `normalize_reports`, `validate`, `type1_router` (Gen-16 is not in its kit list, so it falls back to the turn engine, which is correct). No hard-coded generation limits remain in app code. Not updated: docs (MINOR-3), the research roster (NOTE-9), and mocks/previews/`Scenarios/*.json` (no update needed). |
| **G1** | **FAIL** | 6/24 mutants killed; 18 survive. See MAJOR-2. Three runs agree. One earlier `run_all.sh` pass counted M10 as killed without any assertion failure, most likely a transient error while `load_hero_profiles()` was rewriting the avatar files. The harness now counts only assertion FAILs as kills, retries error-only runs, and reports INCONCLUSIVE. The latest run shows 0 inconclusive. |
| G2 | Info | Survivors M01, M09, M12 and M19 run against the whole `wos_sim` suite: 292 passed, 0 failed. Nothing in the repo guards them. |

---

## 3. Findings

### MAJOR-1 — Ursar S2 "Horn of the Ancients" is inert after turn 2 (existing engine bug); the telemetry says otherwise

- **Where.** The encoding is at `wos_sim/loader.py:462-476` and is correct. The defect is in `wos_sim/pvp_turn_engine.py`:
  - `_add_active_effect` (`:615-630`) merges a firing that is contiguous with the previous window into it, keeping `min(existing.starts_at, effect.starts_at)` (`:626`).
  - `_row_active_for_effect` (`:552-561`) anchors each row's expiry on that original start: `row_expires = effect.starts_at + duration - 1` (`:560`).
  - Ursar S2 has cadence 2 and a window of 2, so every re-fire is contiguous. The merged effect keeps `starts_at = 1`, and from turn 3 onwards no row is active. Triggers keep counting.
- **Reproduce.**
  - `py qa/qa_refresh_generic.py Ursar:Lancer` prints `DARK Ursar skill_2 Friend/Lancer/Lethality fired=97 dur=2 should-be-up=194 applied=2 of T=194` and `Foe/*/Defense … should-be-up=97 applied=1`.
  - `py qa/qa_engine_semantics.py` fails B6c at turn 3.
  - In the UI, a forecast with Ursar shows a "Horn of the Ancients (turn 1 / 3 / 5 …)" proc icon every 2 turns (`prototype/index.html:3540/3688`) and about 11 triggers per battle, while nothing is applied after turn 2.
- **Why it matters.**
  - Ursar is the new flagship Lancer. His Lethality buff should be up 100 % of the time, and the −30 % enemy Defense on half the turns.
  - The only real Ursar battle in the corpus contradicts the as-shipped behaviour (B16): the model where S2 re-applies predicts 138 firings against 139 observed; the as-shipped engine predicts 148 (+6.5 %).
  - Forecast impact (B17): own losses 37.7 % → 34.4 %, battle length 12.5 → 11.3 rounds for an Ursar-led rally.
- **The engine's own refresh test shows the intent.** `test_pvp_turn_engine.py:867-887` (`test_same_skill_duration_reproc_refreshes_instead_of_stacking`) asserts that a re-proc refreshes the window (`expires_after == 3`), but it only evaluates turn 2. Evaluating turn 3 of the same scenario (Greg S2 re-fired at turn 2) gives `normal_dd = None`: the refreshed turn is dark.
- **The bug predates this change.** HEAD is identical: Vulcanus S3 −60 % Defense is applied 3/218 turns, Rufus S2 1/212, Dominic S2 1/175, Elif S3 1/217, Ahmose S3 1/208, and Rufus S3, Greg S1/S2 and Alonso S1/S2 are partly dark (NOTE-1). The Gen-16 diff does not introduce it, but it adds a skill whose described behaviour does not happen.
- **What correct looks like.** Lancer and Marksman Lethality +30 % on every turn while Ursar leads, and enemy Defense −30 % on odd turns: B6c and B6d PASS.
  - The fix belongs in the engine, for example re-anchoring row expiry on a refresh or tracking expiry per row. It should be its own commit behind gate G12, because it also changes Vulcanus S3 and the other skills listed, so the backtest must be re-run. The loader rows need no change.
  - Alternatively, Martin can explicitly accept "Ursar S2 limited like Vulcanus S3" as a recorded known limitation, in which case the gate downgrades this finding to NOTE.

### MAJOR-2 — the new tests do not pin the Gen-16 encoding

- **Where.** `wos_sim/predictor/tests/test_pvp_turn_engine.py:244-326` and `:1297-1311`; `wos_sim/predictor/tests/test_validate.py:39-42`.
- **Reproduce.** `py qa/qa_test_mutation.py` makes in-memory edits to `_SUPPLEMENTAL_SKILL_ROWS` / `_SUPPLEMENTAL_HEROES`; the repo is never written. **18 of 24 mutants survive** the three new tests:
  - Seigel S1 sign, dropped receiver, or Health → Defense
  - Seigel S3 receiver
  - Seigel widget side
  - Ursar S1 Foe → Friend, or magnitude
  - Ursar S2 cadence 2 → 3, Defense sign, or Lethality receiver
  - Ursar S3 target-debuff side, packet magnitude, or source class
  - Aisling S1 sign
  - Aisling S2 debuff sign or side, or packet magnitude
  - Aisling S3 magnitude

  Only these are pinned: the Seigel S2 receivers and signs, the Seigel S3 Normal/Skills split, two widget contexts or attributes, and the roster stat value. `py qa/qa_test_mutation_full.py M09` (Ursar's S1 turned into a self-debuff) and M01, M12 and M19 pass the **entire** `wos_sim` suite (292 passed).
- **Why it matters.** These 35 hand-typed rows replace the workbook as the source of truth for Gen-16. Under the no-fudge rule, the tests are the only guard against a silent sign or receiver regression.
- **What correct looks like.** A table-driven test asserting every field of all 35 SkillBook rows (the `EXPECTED` table in `qa/qa_rows_audit.py` is ready to port). Add one behavioural assertion per timed skill: which side and class receives the modifier, and on which turns (see `qa_engine_semantics.py` B6–B11). **Re-check:** `qa_test_mutation.py` must report 24/24 killed.

### MINOR-1 — `--only` merge breaks the alphabetical order of `hero_skills.json` and restamps the whole file

- **Where.** `scripts/fetch_hero_skill_assets.py:221-238` appends into the existing dict; `:190-191` writes with `json.dumps(out, indent=2)`, which does not sort.
- **Effect.** The hero order now ends "…Zinman, Seigel, Ursar, Aisling" (HEAD was alphabetical). `generated_at` = 2026-09-27T16:32Z now stamps 54 records that were fetched on 2026-07-06. The next full re-fetch will reorder the three records and produce a noisy diff.
- **What correct looks like.** Sort `out["heroes"]` before writing in both modes, and keep per-hero fetch times (or leave `generated_at` alone in `--only` mode). Otherwise the recipe reproduces byte-for-byte (D8).

### MINOR-2 — `GEN_STAT[16]` comes from the wiki, which conflicts with the hero-identifier rule

- **The conflict.** `.claude/skills/wos-hero-identifier/SKILL.md:38-40` says to "extend HERO_GEN_STAT only with measured values (no-fudge rule)". The 2131.70 / 532.50 values in `wos_sim/hero_stats.py:75`, `prototype/index.html:3227` and `wos_sim/loader.py:331-348` are wiki max-star values, not measured from a Gen-16 panel. The new `TOOLS.md` recipe tells agents to use the wiki numbers, so the two documents now contradict each other.
- **Why the values are still plausible.** They follow the exact per-generation step, and the Gen-15 wiki values were later confirmed from a panel (`docs/STAT_PANELS_FORMULA.md:112`).
- **Related caveat.** The Leth/HP column is really the maximum-level exclusive-widget base stat (`docs/GEAR_LADDERS.md:41`). 532.50 % is that same quantity for Gen-16, consistent with Gen-15's 490.
- **What correct looks like.** Either mark 16 as provisional ("wiki max-star, pending first Gen-16 panel") in `hero_stats.py` and SKILL.md, or amend the rule. Ask Martin for one Gen-16 stat-panel screenshot to confirm.

### MINOR-3 — documentation not updated for Gen-16

- `docs/HERO_KITS.md:105-107` still says "Elif / Ursar … Tooltips not yet captured". The file's own maintenance rule says to add new kit information there.
- `docs/PROC_CATALOG.md:118` (§4, the deterministic-cadence clock skills) has no Ursar S2 row (every 2 Turns, evidenced by B16), nor Ursar S3 or Aisling S2/S3.
- `wos_sim/data/experiments/_corpus/TYPE1_CORPUS.md:168` still marks the Ursar Lab Rat battle `no_turn_clock`. With the cadence known, S2 = 139 implies T ∈ [277, 278]; this needs Martin's confirmation.
- Lower priority, and partly older than this change:
  - `GAME_RULES.md:894` (§6q) lists generations only up to g14 (g15 is missing too).
  - `docs/UX_START_JOURNEY_SPEC.md:178` says "Options: Gen 15 … Gen 1".
  - `ENGINE_REBUILD/SKILL_SOURCE_AUDIT.md` has not been regenerated.

### MINOR-4 — returning users can run with stale data files after deploy

- **Where.** `prototype/index.html:3061-3062` loads `assets/skill_display.js` and `assets/widget_effects.js` with no version query. `wos_sim/predictor/server.py:95-106` (`_NoCacheHTML`) adds `Cache-Control: no-cache` to HTML only; `curl -sI /assets/widget_effects.js` shows no Cache-Control. Browsers therefore cache the JS heuristically (about 10 % of the file's age; both files are unchanged since 2026-07-06/07).
- **Effect.** After a deploy, a returning user gets the new `index.html` (the Gen-16 `ROSTER`, picker and generation option) but can keep the old `widget_effects.js` for hours or days. The Gen-16 widgets (Ursar +15 % Attack in rallies, Seigel +15 % Lethality and Aisling +15 % Defense in garrisons) are then silently missing from `widgetBonusFraction` and the Final Stats panel sent to the engine. The same happens with any later data refresh. The project has hit this before (the "stale staging tab" lesson).
- **What correct looks like.** Add a cache-busting query to both data files (content hash or date), or extend `_NoCacheHTML` to send `no-cache` for `.js`.

### NOTEs

1. **Blast radius of the existing refresh-window bug** (behind MAJOR-1). Measured turns applied vs turns expected, identical at HEAD:
   - Vulcanus S3 Defense 3/218 and Marksman Attack 1/73
   - Rufus S2 1/212
   - Dominic S2 target damage-taken 1/175
   - Elif S3 1/217
   - Ahmose S3 1/208
   - Rufus S3 54/164
   - Greg S1 65/94, Greg S2 50/154
   - Alonso S1 50/72, Alonso S2 46/161

   This deserves a separate engine task with G12. Repro: `qa_refresh_generic.py Vulcanus:Marksman Rufus:Marksman Dominic:Lancer Elif:Infantry`.
2. **The Lab Rat battle supports Ursar S2 = every 2 turns** (B16). Cite it in the `loader.py:462-465` comment instead of only the Vulcanus convention.
3. **Aisling S1 as a joiner does not move the displayed win %.** `wos_sim/predictor/winprob.py:88` `_ATTR` has no "Damage Dealt" bucket, so Damage-Dealt joiner Skill-1s are ignored by `_joiner_mults`. This already applies to 14 other heroes, including Jessie, Jeronimo and Jasser. Out of scope here.
4. **In the live UI, Seigel S1 and S2's own-side row never apply.** The UI sends `panel_is_final=True` (`prototype/index.html:4301`), so captain Friend stat rows are suppressed. In base-stats mode the UI's final panel does not fold captain skills in either. This is the existing convention (Hank S1, Viveca S1, Estrella S2 behave the same), and it is correct only if the in-game panel really contains captain stat skills. Seigel S2 is the first captain *self-debuff* in this class: if that assumption is wrong, the error overstates Seigel's side instead of understating it.
5. **Engine-neutral differences from the cited patterns.**
   - The direct-damage rows (Ursar S3, Aisling S2/S3) use damage category "Skills", as Ligeia S2 and Vulcanus S2 do. Xura S2 and Hendrik S3 use "Both". Both values classify and route identically.
   - Ursar S3's debuff uses the receiver "Target" rather than Xura's "Infantry"; this is an improvement.
   - Aisling S2's "exhausted enemies" is applied to all three enemy classes (Fred S3 pattern). The wiki wording is ambiguous.
6. **`amount` is not strictly display-only.** Its sign drives `_row_amount` / `_signed_per_proc`, `winprob._joiner_mults` reads it for joiner rows, and `assemble.expected_amount` uses it for Stats-based rows. All Gen-16 amounts are consistent, so this causes no defect.
7. **The note edit at `loader.py:302` never takes effect for Gen-16.** Gen-16 profiles are created by the `hero_generations.json` loop with the notes "Scraped from whiteoutsurvival.wiki", so the "Supplemental Gen-15/16 …" `setdefault` never runs for them.
8. **Commit hygiene.**
   - Do not sweep the unrelated untracked `prototype/formula_reference.html` (2026-09-05) into the Gen-16 commit.
   - Include `TOOLS.md` (the recipe); it is part of the change but not in its summary.
   - `wos_sim/data/avatars/manifest.json` stores absolute `E:\…` paths. This is an existing side effect of the loader.
9. **`wos_sim/formula_research/hero_roster.py` (research roster, `assert len == 54`, not wired to the engine) has no Gen-16 heroes.** It still imports fine.
10. **Recipe step 6 in `TOOLS.md` lists `py -m wos_sim.regression` as a gate, but that command already FAILs at HEAD** ("A1-A4"). Say so in the recipe so future runs don't misread it.
11. **The engine's `mod_gamma` = 0.30 shrinks every captain stat row.** Seigel S2's −35 % on enemy Attack ends up as ×0.879 effective, and S1's +25 % HP as ×1.069. This is an existing global calibration, noted here only so the expected magnitudes are clear. The Damage Dealt / Damage Taken channels are applied exactly (×0.75, ×0.70, ×1.20, ×1.25, ×0.70).

---

## 4. Claims reproduced

Every implementer claim reproduced:
- The suite counts in the brief (299/2, 837, 538, 261/1, style guard 7).
- Backtest 7/13 PASS.
- The only regression FAIL already exists at HEAD (outputs byte-identical).
- The audit reports 9 checks with 1 heuristic mismatch.
- Mojibake count 0.
- Blocklist 355 → 367.
- Gen-16 appears first in the picker, and "Gen 16" is the first option.
- The generation picker sets the captains.
- The 12 images return HTTP 200.
- The Gen-16-vs-Gen-16 forecast calls `/api/battle` without error.

One claim did not hold: that the engine applies Ursar S2's rows every 2 turns (MAJOR-1).

## 5. Re-verification kit (for Round 2)

Everything is in `C:\Users\Martin\AppData\Local\Temp\claude\E--WOS-Battle-Simulator\38bd991b-2bb4-4b40-88e3-d13b59ca5393\scratchpad\qa\`.

| File | Purpose |
|---|---|
| `run_all.sh` | Runs every scripted check (A1–A2, B, D, E, C1/C5, G1, audit). Logs go to `logs/rerun_*.log`. |
| `fingerprint.sh` | Working-tree fingerprint. |
| `qa_live_wiki.py` | A1 |
| `qa_rows_audit.py` | A2, and the portable 35-row expected table |
| `dump_rows.py` | A4 |
| `qa_engine_semantics.py` | B1–B15 |
| `qa_refresh_generic.py` | B6d and NOTE-1 |
| `qa_labrat_ursar.py` | B16 |
| `qa_refresh_impact.py` | B17 |
| `qa_frontend_parity.py` | C1, C5 |
| `qa_assets.py` | D1–D7 |
| `qa_dump_catalog.py`, `qa_compare_catalog.py` | E1 |
| `qa_test_mutation.py`, `qa_test_mutation_full.py` | G1, G2 |

The browser checks C2–C4 need to be repeated by hand on a fresh origin (`http://127.0.0.1:8137/`). C7 is `curl -sI http://localhost:8137/assets/widget_effects.js` plus the `<script src>` lines in `index.html`.

Round 2 exit criteria:
- MAJOR-1: B6c and B6d PASS, with the G12 backtest pass count not decreasing; or a recorded owner acceptance.
- MAJOR-2: `qa_test_mutation.py` reports 24/24 killed.
- Every other check must stay PASS. The exceptions are C7 and the MINOR/NOTE findings: they are recommended fixes but do not block the gate.

---

`GATE: BLOCKED`


---
---

# Round 2 · 2026-09-28 — re-verification of the remediation

Reviewer: the same independent QA gate. Round 1 above is left unchanged.
Scope: working tree vs `HEAD 0f35431`, fingerprint **`0cb7ea3b24cbd872`**, which was identical at the start and end of this round.

**Changed since Round 1** (checked by mtime and content):
- `wos_sim/pvp_turn_engine.py` — the engine fix.
- `wos_sim/predictor/tests/test_modifier_stacking.py` — new `_cliff_scenario()`.
- `wos_sim/predictor/tests/test_pvp_turn_engine.py` — new `TestGen16Encoding` (3 tests), `TestGen16EngineSemantics` (9 tests), and an extended refresh test.
- `scripts/fetch_hero_skill_assets.py`, plus the repaired `hero_skills.json` and regenerated `skill_display.js`.
- `wos_sim/hero_stats.py`, `.claude/skills/wos-hero-identifier/SKILL.md`.
- Docs: `docs/HERO_KITS.md`, `docs/PROC_CATALOG.md`, `GAME_RULES.md`, `docs/UX_START_JOURNEY_SPEC.md`, `TOOLS.md`.
- `wos_sim/loader.py` — comments only.
- `prototype/index.html` — `?v=20260928` on the two data scripts.

**Unchanged since Round 1:** `hero_generations.json`, the 12 images, both manifests, `build_widget_effects.py`, `widget_effects.js`, `blocklist.json`, `test_validate.py`, `skill_source_audit.py`, and `regression.py`. Item 8 is confirmed: `set(range(1, 17))` is exactly what Round 1 reviewed.

## R2.0 Verdict

**`GATE: BLOCKED`** — 1 BLOCKER, 1 MAJOR (existed before this change, but it is what hid the blocker), 1 MINOR, 12 NOTEs.

**Everything Round 1 raised is fixed** (§R2.3):
- MAJOR-2 is resolved: 36 of 36 mutants are now killed, including one that reverts the engine fix.
- All four MINORs are resolved.
- As mechanics, MAJOR-1's engine fix is correct and complete. Across the whole catalog, 65 timed rows in 25 skills that were dark are now applied exactly, and nothing is over-applied. Real in-game data supports the fix.

**The blocker (R2-BLOCKER-1) is a side effect of that fix:**
- **RAW_05** is a real battle the defender lost. The golden baseline lists it as "flagged near-even". It now shows **99.1 % for the losing side with no coin-flip flag** (it was 67.5 % with the flag).
- That is a **new confident wrong call with no coin-flip flag** — what the checklist calls a "silent wrong-winner". The mandatory G12 rule says such a change is "not shippable".
- `py -m wos_sim.backtest` still printed PASS because its silent-miss detector cannot see any miss at all (R2-MAJOR-1).
- The 22-battle Brier score of the displayed win % gets worse: **0.1817 → 0.2179**.
- The underlying simulation actually moved toward the truth: counted by the simulation's own majority winner, 9/13 real battles are now called right (7/13 before). The win % display then overrides the simulation's call with a confident wrong number.
- How to resolve this is **Martin's decision** (§R2.4).

## R2.1 Plan (Round 1 battery plus Round 2 additions)

Everything re-runs with `bash qa/r2/run_all_r2.sh`; logs go to `qa/r2/logs/rr_*.log`. It builds and removes its own detached HEAD worktree. Two Round 1 checks changed their expected values because the remediation legitimately changed their targets: D6 (`hero_skills.json` structure) and C5 (`index.html` diff size). Both use `_r2` variants.

| ID | Check | Command | Pass criterion |
|---|---|---|---|
| R2-S | All suites | pytest wos_sim / root / shell, node, style guard | Green; counts equal Round 1 + 12 new tests. |
| R2-E1 | Engine fix code review | Read `_add_active_effect`, `_row_active_for_effect`, `_effect_start_turn`, and the companion path | Refresh re-anchors on the newest firing; delayed-start effects and mark companions are not harmed. |
| R2-E2 | Catalog-wide timed-row sweep, HEAD vs current | `qa/r2/qa_refresh_sweep.py <root>`. Every hero leads its own class. Rows are keyed by identity (so duplicate rows are counted separately). The expected window uses the engine's own start turn (`_effect_start_turn`; the firing turn + 1 for the Renee marks). | 0 DARK (turns applied < turns declared) and 0 OVER (applied outside any declared window) on the current tree. |
| R2-E3 | G12 with a **correct** near-even flag | `qa/r2/qa_g12_correct.py <root>`. Identical to `golden_regression()` (n=40, seed 4471, winner = p_win ≥ 0.5, same baseline file), except the flag comes from `fc.near_even` / `fc.confidence`. | No locked battle broken; no silent miss beyond `silent_miss_baseline`. |
| R2-E4 | Golden anchors HEAD vs current, in detail; robustness; attribution | `qa/r2/qa_golden_detail.py`, `qa/r2/qa_raw05_robust.py`, `qa/r2/qa_raw05_attribution.py` (the old merge applied to one skill at a time) | Informational, feeds R2-E3 and §R2.5. |
| R2-E5 | Post-engine-change re-calibration (documented as mandatory "after any engine change") | `qa/r2/qa_calib_compare.py`: `calibrate_winprob.main()` with `OUT` redirected to scratch, in both trees | The shipped `winprob_calibration.json` equals a fresh post-fix run. Brier values are recorded. |
| R2-E6 | backtest / regression diff vs HEAD | Harness diff | Only expected lines change. Every change is explained. |
| R2-T1 | Scrutiny of the `test_modifier_stacking` fixture | `qa/r2/qa_cliff_fixture.py <root>` (hold rates per mode, per-turn legacy damage-taken sum, rally skills that add damage-taken to the enemy) | The tests still guard their intent, and Estrella is a clean swap. |
| R2-G1 | Mutation test of the tests as they now stand | `qa/r2/qa_test_mutation_r2.py`. Covers 16 tests (the Round 1 tests, all 12 new ones, and the refresh test) against 36 mutants: Round 1's 24, 10 new data mutants, a troop-type mutant, and an **engine mutant that reverts the fix**. | 36/36 KILLED. A kill must be an assertion failure; runs that only error are retried and otherwise reported INCONCLUSIVE. |
| R2-D1 | The `--only` recipe reproduces with the **new** fetch script | Scratch worktree at HEAD, new script + `hero_generations.json`, `--only Seigel Ursar Aisling`; diff the outputs | Byte-identical assets and manifest. `hero_skills.json` / `skill_display.js` identical apart from `fetched_at`. |
| R2-C | Browser C2–C4, C7 | A fresh `prototype-verify` server on :8138 (the current code; see NOTE R2-8) at the origin `127.0.0.1:8138` | As in Round 1, plus the versioned script URLs are what the page loads. |
| A1–A5, B1–B16, C1/C5, D1–D7, E1–E6 | The Round 1 battery | `qa/qa_live_wiki.py`, `qa_rows_audit.py`, `qa_engine_semantics.py`, `qa_labrat_ursar.py`, `qa/r2/qa_assets_r2.py`, `qa_dump_catalog.py` + `qa_compare_catalog.py`, `qa/r2/qa_frontend_parity_r2.py`, `skill_source_audit` | As Round 1. |

## R2.2 Results

| ID | Result | Evidence |
|---|---|---|
| R2-S | **PASS** | `pytest wos_sim` 311 passed, 2 xfailed (Round 1: 299; +12). Repo root 849 passed, 2 xfailed (837 + 12). Shell 538. Node 261 pass, 1 skipped. Style guard 7. Mojibake grep 0. |
| A1 / A2 / A3–A5 | **PASS** | Live wiki: 9/9 texts and all stat blocks identical. 35/35 rows match field by field. Catalog HEAD vs current: the 541 pre-existing rows are identical and in the same order, plus 35 new rows. |
| B1–B15 | **PASS** | `qa_engine_semantics.py` passes 32/32. **B6c and B6d, which failed in Round 1, now PASS**: Ursar S2 Lethality is applied on 172 of 172 turns and the Defense debuff on 86 of 86. |
| B16 | **PASS** | Lab Rat: every-2-turns cadence predicts 138 firings against 139 observed (−0.7 %); every 1 turn and every 3 turns are rejected. |
| R2-E1 | **PASS** | `pvp_turn_engine.py:634` merges with `max(existing.starts_at, effect.starts_at)` and keeps max expiry. Row expiry (`:560`) now counts from the newest firing, so a refresh can only extend a row's remaining time. Troop skills and Lynn S3 still append (unchanged). Delayed starts (Ahmose S1 at the firing turn + 1, Renee marks at + 1) never overlap their previous window at the current cadences, so the new `max` cannot hide a still-live tail (checked for both in R2-E2). |
| R2-E2 | **PASS** | Current tree: **133 timed rows, 0 DARK, 0 OVER**. HEAD: **65 DARK rows in 25 skills**, 0 OVER: Ahmose S3; Alonso S1 and S2; Dominic S2; Elif S3; Flora S1; Gisela S2 and S3; Greg S1 and S2; Hector S1; Lloyd S3; Logan S1; Lynn S1; Magnus S2; Mia S1, S2 and S3; Molly S1; Natalia S1; Philly S3; Reina S2; Rufus S2 and S3; Vulcanus S3. Round 1's NOTE-1 list was incomplete. The Gen-16 rows are fine: Ursar S2 Lethality 172/172, Defense 86/86, S3 target debuff 86/86; Aisling S2 debuff 61/61. |
| **R2-E3** | **FAIL** | Corrected G12 at HEAD: silent misses = [RAW_04], which is within the baseline [RAW_03, RAW_04]. **Current: silent misses = [RAW_04, RAW_05], so NEW = [RAW_05].** No locked battle is broken. `eval_reports`' own flag reports no silent misses at all, both at HEAD and now. See R2-BLOCKER-1 and R2-MAJOR-1. |
| R2-E4 | Info | Fed into R2-E3 and §R2.5. Robustness at n=200 with seeds 4471, 7 and 12345: RAW_04 has the simulation holding 0.31–0.35 while the display shows 0.976; RAW_05 has the simulation holding 0.27–0.33 while the display shows 0.991; branch `decisive_disagree` in every run. Attribution: Vulcanus S3 (rally) drives the flip; see R2-BLOCKER-1. |
| R2-E5 | **PASS** (the file is current) + Info | The shipped `winprob_calibration.json` equals a fresh post-fix run (a = 0.9803, b = 0). Winner calls are correct on 16/22 in both trees, with no per-battle call changes. **The Brier score of the displayed win % (the "OLD heuristic" line) goes from 0.18170 to 0.21794.** |
| R2-E6 | Info (explained) | Backtest: the only changed lines are RAW_04 0.84 → 0.98 and RAW_05 0.67 → 0.99, with the verdict still printed as PASS (see R2-E3). The composition section is byte-identical. Regression: only the line that already failed at HEAD changed; its turn counts went A1 12→8, A2 16→11, A3 19→11, A4 31→27, A5 13→9 with the same winners A/A/A/D/A (§R2.5). |
| R2-T1 | **PASS** with notes | See NOTE R2-5. |
| R2-G1 | **PASS** | **36/36 KILLED, 0 inconclusive.** M36 (the fix reverted) is killed by `test_ursar_skill2_lethality_is_continuous_defense_pulses_every_other_turn` at turn 3, and by the extended refresh test. |
| R2-D1 | **PASS** | Assets and `prototype/avatars/manifest.json` are byte-identical. Top-level `hero_skills.json` fields (including `generated_at`) are identical to HEAD. Records are equal apart from `fetched_at`, the order is alphabetical, and `skill_display.js` is equal apart from `fetched_at`. |
| D1–D7 (`qa_assets_r2.py`) | **PASS** | 7/7. D6 with the Round 2 expectations: the 54 pre-existing records are identical to HEAD; top level unchanged; alphabetical; `fetched_at` appears only on the 3 new records (it records the original fetch time, 2026-09-27T16:32:13Z); `git diff --numstat` shows 84 lines added, 0 removed. |
| C1 / C5 (`qa_frontend_parity_r2.py`) | **PASS** | 6/6. `index.html` differs from HEAD in exactly 4 lines: `ROSTER`, `HERO_GEN_STAT` and the two `?v=20260928` script tags. All CRLF, no mojibake, no non-ASCII added. |
| C2–C4 | **PASS** | Fresh server, fresh origin: defaults are still the Gen-15 trio. The generation list is "Gen 16 … Gen 1". Picking Gen 16 sets Seigel, Ursar and Aisling on both sides. Widget labels follow the role (rally: Ursar "+15% Attack"; garrison: Seigel "+15% Lethality" and Aisling "+15% Defense"). The class pickers put the Gen-16 hero first. A 10-run forecast calls `/api/predict` and 2 × `/api/battle`, all 200. All 9 names and icons render. The per-turn icons show "Horn of the Ancients" on turns 1, 3, 5, 7, 9, and that is now backed by the engine. 0 console messages. All 12 images return 200. |
| C6 | **PASS** | 7 passed. |
| C7 | **PASS** | The page loads `assets/skill_display.js?v=20260928` and `assets/widget_effects.js?v=20260928` (both 200, byte-identical to disk). HTML is `no-cache`, so returning users pick up the new URLs on their next visit. See NOTE R2-6. |
| E2 / E4 | **PASS** | The workbook is still `e8b150f9…`, unchanged. The diff contains only the expected files; `prototype/formula_reference.html` (2026-09-05, unrelated) is still untracked. |
| Source audit | as Round 1 | 9 checks, 1 heuristic mismatch (Ursar skill_2 "every 2 turns", expected). |

## R2.3 Round 1 findings — status

| Round 1 finding | Status | Evidence |
|---|---|---|
| **MAJOR-1** Ursar S2 dark after turn 2 | **RESOLVED** (the defect) → **replaced by R2-BLOCKER-1** (a side effect of the fix) | B6c/B6d pass; the sweep shows 0 DARK. The fix is supported by real in-game data: the Lab Rat battle (139 observed vs 138 predicted), and the stage-6 deterministic law, which folds Vulcanus S3 as a **continuous** ×0.88 Defense reduction (`docs/HERO_KITS.md:75`, `CODEX_QA_PROMPT_V2.md:27`). HEAD applied Vulcanus S3 on only 3 of 218 turns, which contradicts that measurement. |
| **MAJOR-2** tests don't pin the encoding | **RESOLVED** | 36/36 mutants killed (Round 1: 6/24). |
| **MINOR-1** `--only` order and restamp | **RESOLVED** | R2-D1 and D6. |
| **MINOR-2** `GEN_STAT[16]` provenance | **RESOLVED** | Marked PROVISIONAL in `hero_stats.py:75-79`, `GAME_RULES.md` §6q and `docs/HERO_KITS.md`. The rule in `SKILL.md:37-43` was amended; see NOTE R2-7. |
| **MINOR-3** docs | **RESOLVED** (one item deferred to Martin; accepted) | HERO_KITS, PROC_CATALOG §4, GAME_RULES §6q, UX_START_JOURNEY_SPEC and TOOLS.md are updated and accurate. The `TYPE1_CORPUS.md` reclassification is deliberately left to Martin (accepted). `ENGINE_REBUILD/SKILL_SOURCE_AUDIT.md` was not regenerated (low priority, as in Round 1). |
| **MINOR-4** stale data-file cache | **RESOLVED** | C7. |
| NOTE-1 (reach of the refresh bug) | superseded | The real HEAD scope is 25 skills / 65 rows (R2-E2). All are fixed. |
| NOTE-2 (cite the Lab Rat battle) | **RESOLVED** | `loader.py:462-467` and `docs/PROC_CATALOG.md` §4 cite it. |
| NOTE-7 (dead note edit at `loader.py:302`) | **RESOLVED** | Reverted to the HEAD wording. |
| NOTE-8 (commit hygiene) | open | See NOTE R2-10. |
| NOTE-10 (`regression` already fails at HEAD) | **RESOLVED** | The `TOOLS.md` recipe step 6 now says so. |
| NOTE-3, 4, 5, 6, 9, 11 | unchanged | Informational, as Round 1. |

## R2.4 New findings

### R2-BLOCKER-1 — the engine fix creates a new silent wrong-winner (RAW_05), which the mandatory G12 rule forbids

**Where.** The trigger is `wos_sim/pvp_turn_engine.py:634` (the MAJOR-1 fix). The mechanism is `wos_sim/predictor/winprob.py:262-267`, the `decisive_disagree` branch of `hybrid_win_prob_ex`.

**Reproduce.**
- `py qa/r2/qa_g12_correct.py "E:\WOS\Battle Simulator"` prints `silent misses (correct flag): ['RAW_04', 'RAW_05'] -> NEW vs baseline ['RAW_03','RAW_04']: ['RAW_05']`.
- The same script on HEAD prints NEW = [].
- `qa/r2/qa_golden_detail.py --compare` (HEAD → current) gives:

| Battle (real winner = enemy; own = the defending garrison) | Simulation hold rate (own) | Displayed p_win (own) | Near-even flag | Display branch |
|---|---|---|---|---|
| RAW_04 | 0.825 → **0.425** | 0.825 → **0.976** | False → False | `decisive_agree` → `decisive_disagree` |
| RAW_05 | 0.850 → **0.225** | 0.675 → **0.991** | **True → False** | `decisive_agree_knife_edge` → `decisive_disagree` |

**What happened.**
- After the fix, the simulation calls RAW_04 and RAW_05 for the real winner (the rally): its own-hold rate falls from 0.825 / 0.85 to 0.43 / 0.23.
- `qa/r2/qa_raw05_attribution.py` (n=100) pins the cause on the rally's **Vulcanus S3** (−60 % enemy Infantry/Lancer Defense). It is now applied continuously, which is how the Type-1 law measured it. Putting only Vulcanus S3 back on the old merge restores hold rates of 0.90 / 0.80. Doing the same for Gisela S2+S3 or Flora S1 barely changes anything (0.29 / 0.28 and 0.36 / 0.32).
- The win % display now sees the simulation disagreeing with the joiner-aware strength ratio (1.60 / 1.45 in favour of the garrison). It takes the `decisive_disagree` branch and replaces the simulation's call with the strength-based probability.
- Result: a confident wrong **99.1 % / 97.6 % "you win"** for battles the player lost.
- RAW_05 loses its near-even flag. The baseline records it as "flagged near-even", so this is exactly the case `golden_baseline.json:17` forbids: "may NOT increase silent_miss beyond baseline. If it does, the regression FAILS".
- `ENGINE_CHANGE_CHECKLIST.md:66-67` says such a change "**adds a new silent wrong-winner** … A FAIL change is **not shippable** — revert or rework".
- `winprob.py:271-277` already records the same symptom as unacceptable: "pushed RAW_05 -- a REAL lost battle -- from 0.75 to 0.991, exactly the confident-wrong silent miss the module docstring forbids".
- The 22-battle Brier score of the displayed win % gets worse: 0.1817 → 0.2179. `TURN_PARAMS` cites 0.1817 as the evidence for the multiplicative default and 0.2011 for legacy (`pvp_turn_engine.py:106`), so the display now scores worse than the legacy figure did.

**Why this blocks.** The only reason the gate reported PASS is the detector defect (R2-MAJOR-1). Scored correctly, this tree fails G12.

**What correct looks like — Martin decides; the gate can't pick for him:**
- **(a)** Ship Gen-16 without the engine fix. Split the fix out, together with the test changes that depend on it (`_cliff_scenario`, the refresh-test extension, and the Ursar-S2 turn-3/4 assertion). Record MAJOR-1 as an owner-accepted known limitation, which Round 1's offered alternative downgrades to a NOTE.
- **(b)** Keep the fix and rework the display. A `decisive_disagree` result that contradicts the simulation should not leave the near-even band, or should keep the coin-flip flag. Then re-measure G12 (correct flag) and the Brier score.
- **(c)** Martin explicitly accepts RAW_05 as a new silent miss, with a written justification in `golden_baseline.json` ("the simulation now calls it correctly; the display layer is the open issue").

In every option, fix R2-MAJOR-1 first so the numbers above come from the project's own tool.

### R2-MAJOR-1 — G12's silent-miss detector has been blind since 2026-09-10 (existed before this change, but it is what let R2-BLOCKER-1 through)

**Where.** `wos_sim/eval_reports.py:63` flags a battle as near-even if its engine note contains "coin flip" **or "near-even"**. Since commit `41a17ea` (2026-09-10), every directional note ends "…this battle is **not near-even**" (`wos_sim/predictor/winprob_calibrated.py:91`).

**Effect.** Every miss counts as flagged, so `silent_misses` is always `[]` (at HEAD as well: both HEAD and current print `silent misses (eval_reports): []`). Three guards therefore **cannot fail on a new silent miss**:
- `py -m wos_sim.backtest` (`backtest.py:108`)
- `py -m wos_sim.regression` check #13 (`regression.py:226`)
- `test_golden_anchors.test_no_new_silent_wrong_winners`

**Reproduce.** `py qa/r2/qa_g12_correct.py <root>` prints both flags side by side.

**What correct looks like.**
- Take the flag from the structured `Forecast` fields (`fc.near_even` / `fc.confidence == "coin_flip"`), not from note text.
- Add a test in which a directional wrong call is counted as silent.
- Re-run G12 for this tree.

If the engine fix is split out under option (a), this stays a must-fix for that engine change, and it becomes a NOTE for the Gen-16 commit on its own. With Gen-16 alone, the corrected G12 shows no new silent miss: Round 1's tree reproduced HEAD's backtest exactly.

### R2-MINOR-1 — the engine behaviour change and its side effects are recorded only in a code comment

- `docs/PROC_CATALOG.md:149` (§5, "still binding in the engine") still says reprocs "merge **min-start**/max-expiry". This file was edited in this round, but that line was left. It now contradicts the code.
- `pvp_turn_engine.py:106-108` (`TURN_PARAMS` comment) still gives the adoption evidence ("22-battle Brier 0.1817"; "Gen15_Rally_WM … 99/100 hold"). Neither is true any more: the Brier is 0.2179, and the real Gen15_Rally_WM holds 0.00 in every mode.
- There is no `ENGINE_REBUILD/QA_REPORT.md` entry for an engine change that brings back 25 skills. The effects Martin needs to see before choosing option (a), (b) or (c) — durations, magnitudes, win %, Brier; see §R2.5 — are written down nowhere in the repo.

**Correct:** a dated QA_REPORT/STATUS entry, PROC_CATALOG §5 corrected, and the `TURN_PARAMS` comment annotated as history.

### Round 2 NOTEs

- **R2-1 — Ahmose S1 "DARK 78/79": the coordinator's presumption is confirmed.** It was an artefact of my Round 1 probe. The probe expected windows to start on the firing turn, but `_effect_start_turn` starts Ahmose S1 (attack pause) on the firing turn + 1. With the engine's own start, Ahmose S1 applies 78/78 on the current tree and matches at HEAD too.
- **R2-2 — Round 1 NOTE-1 undercounted.** The true HEAD scope was 65 rows in 25 skills (list in R2-E2). All are fixed, with 0 over-application.
- **R2-3 — Real-data support for the fix.** Lab Rat Ursar (139 vs 138), and the stage-6 law's continuous Vulcanus S3 fold, which was measured on MiniMart at L1. Also a side observation (existed before this change, out of scope): in-game Vulcanus S3 fires on turns 3, 6, 9…, while the engine fires every 3 turns starting on turn 1.
- **R2-4 — `winprob_calibration.json` does not need regenerating.** A fresh post-fix run reproduces a = 0.9803, b = 0 (winner calls are unchanged). Only the displayed-probability Brier moved.
- **R2-5 — The `_cliff_scenario` swap (item 2) is sound.**
  - **Legacy hold numbers.** The original fixture now holds 0.00 in every mode (it was 0.99 in legacy at HEAD); the new fixture holds 0.97 / 0.00 / 0.00 / 0.00 in legacy / dt_mult / mult / default. The 0.97 is **identical at HEAD and now**, so the new fixture is unaffected by the fix: a good, stable guard.
  - **Estrella is a clean swap.** Among the rally's skills, the only other one that adds damage taken to the enemy is Hank S3, which was also in the original. Karol would break the stack (his S2 adds enemy damage taken; legacy hold 0.00).
  - **Two corrections to the stated rationale.**
    - The docstring's "exact four-quarter stack" holds for the passive layer only (Estrella S3 + 3 × Wu Ming S1 = −100 %). Timed Hank S2/S3 rows move the per-turn legacy sum, which is at or below −100 % on 18 of 36 turns in one run.
    - `test_default_does_not_reproduce_the_immunity_cliff` would **not** have failed on the original fixture (default hold 0.00 < 0.5). Switching it keeps it meaningful: on the original fixture no mode reproduces the cliff, so the assertion would pass trivially.
  - **Stale docstrings.** The three tests' docstrings still quote the 99/100 hold of the original scenario.
- **R2-6 — MINOR-4's `?v=20260928` token is manual.** The new-generation recipe in `TOOLS.md` does not say to bump it when `skill_display.js` / `widget_effects.js` are regenerated. `prototype/skill-telemetry-preview.html:60` (a dev preview) still loads the file without a version.
- **R2-7 — Policy change.** The `SKILL.md` "measured values only (no-fudge)" rule was amended to accept wiki stat blocks, marked provisional. The wording is sound, but it changes a project rule; Martin should acknowledge it.
- **R2-8 — The `prototype` dev server on :8137 serves the pre-fix engine.** It was started at 00:46, has no `--reload`, and the fix landed at 01:44. Restart it before any manual check. The Round 2 browser checks used a fresh `prototype-verify` server on :8138, which I have since stopped.
- **R2-9 — Gordon S1 has two identical Foe/Infantry Damage-Dealt rows and no Foe/Lancer row** (from the workbook, existed before this change). The wiki says the poison applies to its target. It looks like a receiver typo; worth a separate task.
- **R2-10 — Commit hygiene.**
  - Whichever of (a), (b) or (c) is chosen, put the engine fix and its test changes in a commit separate from the Gen-16 data and UI commit, as Round 1 recommended.
  - Do not commit `prototype/formula_reference.html` with either.
- **R2-11 — Item 2's description is slightly off.** It says three `test_modifier_stacking` tests "failed". Measured on the fixed engine, `test_default_does_not_reproduce_the_immunity_cliff` would still pass on the original fixture. This has no impact.
- **R2-12 — Durations and magnitudes moved** (the consequence the coordinator asked me to assess; details in §R2.5).
  - These are **outside the engine's certified scope**: winners on A1–A4, still A/A/A/D/A.
  - Under the no-fudge rule, they must not be "fixed" by re-tuning `rate` against Type-2 (proc) battles. The legitimate route is deriving the clock from Type-1 data.

## R2.5 Engine-fix consequences (for Martin's decision)

**Regression anchors, turn counts (HEAD → current):**

| Anchor | HEAD | Current | Real |
|---|---|---|---|
| A1 | 12 | 8 | 16 |
| A2 | 16 | 11 | 25 |
| A3 | 19 | 11 | 19–20 |
| A4 | 31 | 27 | ~16 |
| A5 | 13 | 9 | — |

- Winners are unchanged: A / A / A / D / A. The A4 miss already existed.
- The real values are the ones quoted in the `TURN_PARAMS` comment.
- Mean absolute error on A1–A4 grows from ≈7.1 to ≈10.4 turns. The engine was already too fast and is now faster: `rate=168` was calibrated while 25 skills were partly dark.

**Golden battles, mean rounds (HEAD → current):**

| Battle | HEAD | Current |
|---|---|---|
| T12_01 | 12.4 | 8.8 |
| T12_02 | 15.0 | 10.5 |
| RAW_01 | 29.3 | 22.1 |
| RAW_06 | 13.8 | 10.1 |
| RAW_08 | 15.7 | 11.2 |

Most battles are 25–30 % shorter. Survivor magnitudes shift as well (e.g. RAW_02 own losses 22 % → 35 %; T12_04 simulation hold 0.95 → 0.65, still the correct side).

**Winner accuracy on the 13 golden battles:**

| Measure | HEAD | Current |
|---|---|---|
| Displayed call (what G12 scores) | 7/13 | 7/13 |
| Simulation's own majority call | 7/13 | **9/13** (+RAW_04, RAW_05) |

**Displayed win % on the 22 labelled battles:** Brier 0.1817 → 0.2179. Winner-call correctness is 16/22 in both trees. `winprob_calibration.json` is still valid.

## R2.6 Round 3 exit criteria and kit

**Kit:** `qa/r2/run_all_r2.sh` re-runs everything scripted. Browser checks C2–C4 and C7 are manual: restart or start a server on the current code and use a fresh origin.

**To exit Round 3:**
- **R2-BLOCKER-1:** Martin's recorded decision (a), (b) or (c), and then the corrected G12 (`qa_g12_correct.py`) showing no new silent miss beyond the baseline that decision leaves in place.
- **R2-MAJOR-1:** the detector fixed (or, under option (a), tracked with the split-out engine work).
- **R2-MINOR-1:** docs updated.
- **Everything else:** must stay PASS, including 36/36 mutants and the sweep at 0 DARK / 0 OVER if the fix stays.

---

`GATE: BLOCKED`


---
---

# Round 3 · 2026-09-28 — shipped state (engine fix withheld)

Reviewer: the same independent QA gate. Rounds 1 and 2 above are left unchanged.
Scope: working tree vs `HEAD 0f35431`, fingerprint **`233636776be7f753`**, which was identical at the start and end of this round.

**Changes since Round 2, all verified:**
- `wos_sim/pvp_turn_engine.py` and `wos_sim/predictor/tests/test_modifier_stacking.py` are back to HEAD (`git diff HEAD` = 0 lines).
- `test_same_skill_duration_reproc_refreshes_instead_of_stacking` is back to HEAD content.
- `TestGen16EngineSemantics::test_ursar_skill2_lethality_is_continuous_defense_pulses_every_other_turn` is now `@unittest.expectedFailure`.
- `wos_sim/eval_reports.py`: the near-even flag now comes from `Forecast.near_even` / `confidence`.
- New `ENGINE_HANDOFF_refresh_window.md`.
- A dated banner at the top of `ENGINE_REBUILD/QA_REPORT.md`.
- New `CONTEXT_INDEX.md` rows.
- `TOOLS.md` recipe step 4 now includes the `?v=` bump.
- Everything else is as in Round 2 (mtimes and content unchanged).

## R3.0 Verdict

**`GATE: PASSED for the Gen-16 scope; MAJOR-1 (engine refresh-window defect) OPEN pending owner decision`** — Martin chooses (a), (b) or (c) in `ENGINE_HANDOFF_refresh_window.md`; the gate cannot close it for him. Within scope there are 0 BLOCKER and 0 MAJOR, plus 3 MINOR and 7 NOTEs.

**Why the Gen-16 scope can ship on the current engine:**
- The data is exactly right: all 35 rows, the stat block, the images and the front end; re-verified in full.
- The encoding is pinned by tests: 36 of 37 mutants killed; the survivor is the engine-side probe described in R3-MINOR-2.
- The shipped tree reproduces HEAD exactly on every engine gate (backtest, regression, golden detail, calibration). The Round 2 blocker is gone.
- Only **one** of the nine Gen-16 skills is hit by the withheld defect: Ursar S2, which is applied in its first window only. It is under-credited in exactly the same way as 25 pre-existing skills, Vulcanus S3 included.
- The limitation is documented (handoff, QA_REPORT banner, docstrings) and has a tripwire: when the fix lands, the `expectedFailure` test turns into an unexpected success and fails the suite (verified).
- Withholding Gen-16 would not make any forecast more correct.

**The 3 MINORs, recommended before commit:**
- The handoff has factual errors. It is the document Martin decides from (R3-MINOR-1).
- The `expectedFailure` test hides any Ursar-S2 regression, not only the known one (R3-MINOR-2).
- The detector fix has no regression test (R3-MINOR-3).

## R3.1 Plan (Round 2 battery plus Round 3 additions)

Everything scripted re-runs with `bash qa/r3/run_all_r3.sh`; logs go to `qa/r3/logs/rr_*.log`. The browser checks were run by hand.

| ID | Check | Command | Pass criterion |
|---|---|---|---|
| R3-S | All suites | pytest wos_sim / root / shell, node, style guard | Green. Counts = Round 2 with one test moved to xfail. |
| R3-E | backtest / regression / golden / calibration vs HEAD | Harness diffs (blank-line-insensitive); `qa/r2/qa_golden_detail.py`, `qa/r2/qa_calib_compare.py` | Identical to HEAD. |
| R3-D | Does the fixed silent-miss detector fire when it should, and do all three guards go through it? | `qa/r3/qa_detector_r3.py`: S0 shipped · S1 RAW_05 forced to a confident unflagged miss · S2 negative control (RAW_04 forced flagged) · S3 the withheld fix applied · S4 the old substring detector under S1 | S0 pass; S1 and S3 FAIL in `golden_regression()`, `backtest` (rc 1), `regression` #13 and `test_no_new_silent_wrong_winners`; S2 pass; S4 blind. |
| R3-F | Fix readiness: what fails the day the fix lands? | `qa/r3/qa_fix_readiness_r3.py` (`pytest wos_sim` with the one-line fix patched in) | The tripwire fires. Every other failure is listed in the handoff's recipe. |
| R3-G | Mutation test, Round 3 test set | `qa/r3/qa_test_mutation_r3.py`: 16 tests × 37 mutants. Includes M37 (the fix lands; the tripwire must fire) and M38 (Ursar S2 never applied, not even turns 1–2). Also `qa/r3/qa_m38_full.py`. | All killed. |
| R3-W | Catalog sweep of timed rows on the shipped tree | `qa/r2/qa_refresh_sweep.py` | Expected: HEAD's 65 dark rows in 25 skills, plus Ursar S2. 0 OVER. |
| R3-H | Accuracy of the handoff and the new docs against my evidence | Read `ENGINE_HANDOFF_refresh_window.md`, the QA_REPORT banner, the CONTEXT_INDEX rows, TOOLS.md | Every number and claim matches. |
| R3-B | Browser C2–C4, C7 | A fresh `prototype-verify` server (:8138, current code); a fresh origin `localhost:8138`; plus `127.0.0.1:8138` | As Round 2. |
| A1–A5, B1–B16, C1/C5, D1–D7, E1–E6 | The Round 1/2 battery | As Round 2 (`qa_live_wiki`, `qa_rows_audit`, `qa_engine_semantics`, `qa_labrat_ursar`, `qa_assets_r2`, catalog compare, `qa_frontend_parity_r2`, `qa_cliff_fixture`, source audit) | As Round 2, except B6c/B6d are expected to FAIL (the known limitation). |

## R3.2 Results

| ID | Result | Evidence |
|---|---|---|
| R3-S | **PASS** | `pytest wos_sim`: 310 passed, 3 xfailed (the third xfail is the new Ursar-S2 test). Repo root: 848 passed, 3 xfailed. Shell 538. Node 261 pass, 1 skipped. Style guard 7. Mojibake grep 0. |
| R3-E | **PASS** | `backtest` and `regression` output identical to HEAD: winners 7/13 (baseline 7), VERDICT PASS. The only regression FAIL is the one that already exists at HEAD, with the same line: A1:A/12t A2:A/16t A3:A/19t A4:D/31t A5:A/13t. Golden detail is identical to HEAD on all 13 battles (RAW_05 is back to 0.675 and flagged; RAW_04 0.825). Calibration is identical: Brier of the displayed win % = 0.18170, LOO 0.21768, and the shipped `winprob_calibration.json` equals a fresh run. |
| R2-E3 (corrected G12) | **PASS** | silent = [RAW_04], within the baseline [RAW_03, RAW_04]; **new = []**; no locked battle broken. |
| R3-D | **PASS** | S0: ok, silent [RAW_04], new [], backtest rc 0, #13 PASS, test PASS. **S1: new [RAW_05], backtest rc 1 "VERDICT: FAIL … NEW silent wrong-winner: ['RAW_05']", regression #13 FAIL "NEW SILENT MISS ['RAW_05']", `test_no_new_silent_wrong_winners` FAIL.** S2: silent [], all pass. **S3 (withheld fix): new [RAW_05], all three guards FAIL**, so the Round 2 blocker would now be caught by the project's own tools. S4 (old detector): new [], blind. |
| R3-F | **PASS** with a finding | With the fix patched in, `pytest wos_sim` gives 4 failures: (1) the Ursar-S2 test, "Unexpected success" (the tripwire fires); (2) `test_no_new_silent_wrong_winners` (intended until option (b)/(c) resolves RAW_05); (3) `test_modifier_stacking::test_legacy_is_byte_identical` and (4) `::test_mode_reaches_engine_through_api`. Failures 3 and 4 are **not in the handoff's recipe** (R3-MINOR-1 #6). `test_default_does_not_reproduce_the_immunity_cliff` still passes, as Round 2 NOTE R2-11 predicted. |
| R3-G | **36/37 KILLED** | M37 (the fix lands) is killed by the tripwire (unexpected success). **M38 (Ursar S2 rows never applied) SURVIVES**, both the 16 Gen-16 tests and the whole `wos_sim` suite (303 passed, 3 xfailed): see R3-MINOR-2. |
| R3-W | **As expected** | 70 dark rows in **26** skills: HEAD's 25 plus **Ursar S2**. Its Lethality rows apply on 2 of 194 turns and its Defense rows on 1 of 97. 0 OVER. This is the known limitation (MAJOR-1). |
| B1–B16 | **As expected** | `qa_engine_semantics.py` 31/32: the only FAIL is B6c (Ursar S2 dark from turn 3), which is the known limitation. B6b (the cadence) and all Seigel, Aisling, Ursar-S1/S3, widget, joiner and generation checks PASS. Lab Rat unchanged: every-2-turns predicts 138 vs 139 observed; the as-shipped behaviour predicts 148 (+6.5 %). |
| A1–A5, C1/C5, D1–D7, E1/E2/E4 | **PASS** | Live wiki: 9/9 texts and stat blocks identical. Rows 35/35. Catalog vs HEAD: 541 identical + 35 new. Assets 7/7 (D6 per Round 2). Front-end parity 6/6 (`index.html` = 4 changed lines). Workbook unchanged. Source audit: 9 checks, 1 expected heuristic mismatch. |
| Cliff fixture | Consistent | The original `Gen15_Rally_WM` on the shipped engine: legacy 0.99 / dt_mult 0.00 / mult 0.00 / default 0.00, so the reverted `test_modifier_stacking.py` is correct for HEAD's engine. |
| R3-B (C2–C4, C7) | **PASS** | On a fresh origin, defaults are Hank / Estrella / Viveca with "Gen 15" selected and "Gen 16" as the first option. Choosing Gen 16 on both sides sets Seigel / Ursar / Aisling. Widget labels follow the role (rally: Ursar "+15% Attack"; garrison: Seigel "+15% Lethality", Aisling "+15% Defense"). The class pickers put the G16 hero first. All 12 images decode at 350×350 and 128×128. A 10-run forecast calls `/api/predict` + `/api/battle`, all 200. All 9 Gen-16 skill names appear for both sides. The page loads `skill_display.js?v=20260928` and `widget_effects.js?v=20260928` (200; byte-identical to disk; HTML is `no-cache`). 0 console messages. The "Horn of the Ancients" proc icons appear on turns 1, 3, 5, … while the shipped engine applies the effect only in the first window: known limitation, NOTE R3-N4. |
| R3-H | **Findings** | See R3-MINOR-1 and NOTE R3-N1. |

## R3.3 Status of every finding

| Finding | Status | Evidence / condition |
|---|---|---|
| R1 **MAJOR-1** (Ursar S2 dark after turn 2; engine refresh-window defect) | **OPEN — pending owner decision** | The fix is withheld; the tree runs HEAD's engine. The limitation is documented and has a tripwire (R3-F). **This does not block the Gen-16 scope** (R3.0). It closes when Martin records (a) acceptance, or (b)/(c) lands and passes the corrected G12. |
| R1 MAJOR-2 (tests don't pin the encoding) | **RESOLVED** | 36/37 mutants killed. The survivor is engine-side (R3-MINOR-2), not a data mutant: all 35 data/stat/troop mutants are killed. |
| R1 MINOR-1…4 | **RESOLVED** | Unchanged since Round 2 and re-verified: D6 / recipe, provenance wording, docs, cache-busting (C7). |
| R2 **BLOCKER-1** (the fix creates a new silent miss on RAW_05) | **RESOLVED for the shipped state** | The fix is out. Corrected G12: new = []. RAW_05 is 0.675 and flagged again. It re-opens automatically if the fix lands without (b) or (c): the repaired detector now fails on it (R3-D S3). |
| R2 **MAJOR-1** (silent-miss detector blind since `41a17ea`) | **RESOLVED** | `eval_reports.py:62-68`. Verified to fire when it should, and `backtest`, `regression` #13 and `test_no_new_silent_wrong_winners` all go through it (R3-D). There is no regression test yet (R3-MINOR-3). |
| R2 MINOR-1 (engine change recorded only in a code comment) | **RESOLVED** | With the fix out, `PROC_CATALOG.md` §5 ("min-start") and the `TURN_PARAMS` comment (0.1817, 99/100) are accurate for the shipped engine. The withheld change is documented in the handoff and the QA_REPORT banner (accuracy corrections in R3-MINOR-1). |
| R2 NOTEs | R2-6 **RESOLVED**; R2-8, R2-5, R2-11, R2-12 **moot** while the fix is withheld; R2-7, R2-9, R2-10 **open** (see R3 NOTEs) | R2-6: `TOOLS.md` step 4. R2-8: the :8137 server runs HEAD's engine, which is now the shipped engine. R2-5 and R2-12 carry over to the day the fix lands (R3-MINOR-1 #6). |

## R3.4 New findings

### R3-MINOR-1 — `ENGINE_HANDOFF_refresh_window.md` has factual errors, and Martin decides from it

The handoff is checked against my Round 2 and Round 3 evidence. Its §3 table matches my numbers exactly. These points need correcting:

1. **§4:** "At HEAD the corrected detector reports the baseline silent misses (**RAW_03, RAW_04**)". It reports **[RAW_04] only**; RAW_03 is currently flagged near-even (p 0.368). The QA_REPORT banner and the coordinator's own numbers already say so.
2. **§3, "Mechanism of the RAW_05 flip":** "the sim now calls the battle correctly (**defender wins**)". Wrong. The own side is the defending garrison, which **lost**. With the fix, the simulation says the **attacking rally** wins (garrison hold 0.23). The table two lines above has it right.
3. **Counts.** "65 timed effects across 25 skills" is the count at HEAD *without* Gen-16, yet Ursar S2 is listed among them. On the shipped tree the count is **70 effects / 26 skills**. Option (a)'s "25 skills (incl. Ursar S2)" should read "26 skills incl. Ursar S2". The same nuance appears in the QA_REPORT banner, the CONTEXT_INDEX row and the xfail docstring ("at HEAD" makes the docstring's version correct).
4. **Incomplete lists.** The fully-dark list omits **Logan S1** (1/226 turns). The partly-dark list omits Flora S1, Gisela S2/S3, Hector S1, Lloyd S3, Lynn S1, Magnus S2, Mia S1/S2/S3, Molly S1, Natalia S1, Philly S3 and Reina S2 (R2-E2). **Gisela and Flora lead both sides of RAW_04/RAW_05**, which matters for option (a) vs (b). Give the full list, or label the list as examples and point to R2-E2. The QA_REPORT banner's "every skill whose cadence equals its duration" describes only the fully-dark subset; most of the 25 are chance procs that re-fire inside their window.
5. **Missing attribution.** The sim-level flip on RAW_04/RAW_05 is driven by the rally's **Vulcanus S3** (−60 % enemy Infantry/Lancer Defense) becoming continuous. That is the behaviour the Type-1 law measured (`qa/r2/qa_raw05_attribution.py`: putting only Vulcanus S3 back on the old merge restores hold rates of 0.90 / 0.80). This bears directly on choosing between (b) and (c).
6. **The recipe in §2 is incomplete.** When the fix lands, 4 tests fail (R3-F):
   - the tripwire (intended);
   - `test_no_new_silent_wrong_winners` (intended until (b) or (c));
   - `test_modifier_stacking::test_legacy_is_byte_identical` and `::test_mode_reaches_engine_through_api`, **which the recipe does not mention.** Their fixture relies on Dominic S2 being dark. The tested remedy is Round 2's `_cliff_scenario()`: the rally's Lancer lead Dominic → Estrella; legacy hold 0.97, measured identically on both engines.
7. **Wrong tool reference.** §2 and §6 cite `qa_refresh_generic.py` for "all 133 timed effects apply exactly". That result came from `qa/r2/qa_refresh_sweep.py`; the Round 1 probe ignores delayed starts and prints a spurious Ahmose S1 miss (R2-1). Both are session scratch paths that Martin won't have: commit the sweep as a tool, or describe it.
8. **§5(b):** "a pure strength sigmoid scored 5/13" is documented (`winprob.py:26-30`). But "**load-bearing for RAW_06/RAW_08**" is not supported. On today's engine, the locked winners whose effective strength ratio favours the enemy are **T12_02 (r_own 0.991) and RAW_02 (0.931)**; RAW_06 (1.058) and RAW_08 (1.035) favour own.

**Correct:** fix points 1–8 in the handoff, and fix point 3 in the QA_REPORT banner and the CONTEXT_INDEX row.

### R3-MINOR-2 — the `expectedFailure` test hides every Ursar-S2 failure mode, not only the known one

- **Where:** `wos_sim/predictor/tests/test_pvp_turn_engine.py:1657-1691`.
- **Reproduce:** mutant M38 (an engine mutant that makes Ursar S2 never apply, not even on turns 1–2) passes both the Gen-16 tests and the **whole suite** (`qa/r3/qa_m38_full.py`: 303 passed, 3 xfailed).
- **Why:** the only behavioural test of Ursar S2 is expected to fail, so any failure counts as "expected". The data rows themselves are still pinned by the table test.
- **Correct:** split it.
  - A normal test asserts the first window, which works on the shipped engine: Lan/MM Lethality +0.30 on turns 1–2, enemy Defense −0.30 on turn 1, nothing on turn 2.
  - The `expectedFailure` covers turns 3–4 only.

### R3-MINOR-3 — the detector fix has no regression test

- **Where:** `wos_sim/eval_reports.py:62-68`. Round 2 asked for "a test in which a directional wrong call is counted as silent"; none was added.
- **Consequence:** reverting the fix to note matching would pass the whole suite on the shipped engine. R3-D S4 shows the old detector reports new [] even for a forced confident miss.
- **Correct:** a unit test that feeds `golden_regression()` a synthetic confident, unflagged miss (as in R3-D S1) and asserts `new_silent == ['RAW_05']` and `ok is False`, plus the negative control (S2).

### Round 3 NOTEs

- **R3-N1 — CONTEXT_INDEX rows.**
  - The three new doc-inventory rows (4 columns) were inserted into §1 "Quick router", which is a 2-column question → file table (`CONTEXT_INDEX.md:19-21`). They belong in the §2 inventory table.
  - `docs/GEN16_AUDIT.md` and `docs/GEN16_TACTICS.md` **do not exist yet** but are marked **CURRENT**. Mark them PLANNED, or add the rows when the files land.
  - The GEN16_QA_GATE row says "40 KB"; the file is now over 60 KB.
- **R3-N2 — Ahmose S1 confirmed as a probe artefact** (R2-1). With the engine's declared start, Ahmose S1 is exact on both engines.
- **R3-N3 — `golden_baseline.json`** still lists RAW_03 as a "SILENT" baseline miss, but it is currently flagged near-even. Tightening `silent_miss_baseline` to [RAW_04] is optional and is Martin's decision.
- **R3-N4 — The kit docs don't mention the limitation.** The Ursar S2 rows in `docs/HERO_KITS.md` and `docs/PROC_CATALOG.md` §4 describe the every-2-turns cadence, but not that the shipped engine applies it only in the first window. The UI shows the proc every 2 turns. Cross-reference the handoff from both.
- **R3-N5 — Commit hygiene.** Use separate commits:
  - (1) the Gen-16 data, UI, tests and docs;
  - (2) the `eval_reports.py` detector fix together with its missing test (R3-MINOR-3);
  - (3) later, the engine fix, per Martin's decision.

  Exclude `prototype/formula_reference.html`.
- **R3-N6 — Still awaiting Martin's acknowledgement:** the `SKILL.md` rule amendment (wiki stat blocks accepted as provisional; R2-7).
- **R3-N7 — Gordon S1 receiver typo** (R2-9): open, workbook data that predates this change. Needs a separate task.

## R3.5 Kit

`bash qa/r3/run_all_r3.sh` re-runs every scripted check. It builds and removes its own HEAD worktree.

Round 3 scripts:
- `qa_detector_r3.py`
- `qa_fix_readiness_r3.py`
- `qa_test_mutation_r3.py`
- `qa_m38_full.py`

Reused from Round 2 (`qa/r2/`):
- `qa_refresh_sweep.py`
- `qa_g12_correct.py`
- `qa_golden_detail.py`
- `qa_calib_compare.py`
- `qa_cliff_fixture.py`
- `qa_raw05_attribution.py`
- `qa_assets_r2.py`
- `qa_frontend_parity_r2.py`

Browser checks (manual): start a server on the current code and open a fresh origin.

**When Martin decides:**
- **Under (a):** record it (for example in the handoff and the QA_REPORT banner); MAJOR-1 becomes a NOTE.
- **Under (b) or (c):** re-run `run_all_r3.sh`. Expect:
  - the sweep at 0 DARK;
  - the tripwire decorator removed;
  - the `test_modifier_stacking` fixture updated;
  - the corrected G12 consistent with the decision: (b) no new silent miss; (c) RAW_05 added to the baseline, with the justification in the file.

---

`GATE: PASSED for the Gen-16 scope; MAJOR-1 (engine refresh-window defect) OPEN pending owner decision`


---

## Round 3b · 2026-09-28 — confirmation pass on the Round 3 MINORs

Scope: fingerprint **`d130a433fdf1e54b`**. The engine and `test_modifier_stacking.py` are still at HEAD. Rounds 1–3 above are unchanged.

**Changes since Round 3:**
- `ENGINE_HANDOFF_refresh_window.md` rewritten.
- New `ENGINE_REBUILD/tools/refresh_window_sweep.py`.
- `ENGINE_REBUILD/QA_REPORT.md` banner and `CONTEXT_INDEX.md` updated.
- The Ursar-S2 test split in two.
- New `test_golden_anchors.py::TestSilentMissDetector`.
- `docs/HERO_KITS.md` and `docs/PROC_CATALOG.md` cross-references.

| Check | Result | Evidence |
|---|---|---|
| Suites | **PASS** | `pytest wos_sim`: 313 passed, 3 xfailed (Round 3 had 310 passed; +2 detector tests, +1 first-window test). Repo root: 851 passed, 3 xfailed. Style guard 7. Mojibake 0. |
| Gates | **PASS**, unchanged from Round 3 | `backtest` 7/13, VERDICT PASS. `regression`: only the FAIL that already exists at HEAD (A1:A/12t … A4:D/31t); #13 PASS. |
| Mutation test (`qa/r3/qa_test_mutation_r3b.py`) | **PASS: 39/39 KILLED, 0 inconclusive** | The test set is now 19 tests. It adds the split Ursar-S2 tests and `TestSilentMissDetector`. **M38 (Ursar S2 never applied) is now killed** by `test_ursar_skill2_first_window_applies_lethality_and_defense` ("turn 1 Lancer Lethality 0.0 != 0.3"). M37 (the fix lands) is killed by the tripwire (unexpected success). New detector mutants: **M39** (revert to note-substring matching) is killed by `test_confident_unflagged_miss_is_a_new_silent_miss`; **M40** (flag nothing) is killed by `test_flagged_coin_flip_miss_is_honest`. |
| In-repo sweep tool | **PASS** | `py ENGINE_REBUILD/tools/refresh_window_sweep.py "E:/WOS/Battle Simulator" Ursar Vulcanus Logan Reina` runs from the repo and reproduces the Round 3 rows. It is byte-identical to `qa/r2/qa_refresh_sweep.py`, apart from line endings. |
| Handoff accuracy (spot-check of every number and claim against my evidence) | **PASS**, with residual NOTEs | All eight R3-MINOR-1 points are fixed: RAW_05 direction; detector at HEAD = [RAW_04] only; the 70/26 vs 65/25 counts; Logan S1 added; Vulcanus S3 attribution; `_cliff_scenario()` in the change set; T12_02 / RAW_02; the in-repo tool cited. Every §3 number matches R2/R3. |

**Status of the Round 3 findings:**

| Finding | Status | Evidence |
|---|---|---|
| R3-MINOR-1 (handoff factual errors) | **RESOLVED** | See the handoff row above. |
| R3-MINOR-2 (xfail hides every Ursar-S2 regression) | **RESOLVED** | The test is split; M38 is killed. |
| R3-MINOR-3 (detector fix has no regression test) | **RESOLVED** | `TestSilentMissDetector`; M39 and M40 are killed. |
| R3-N1 (CONTEXT_INDEX rows) | **PARTLY RESOLVED** | The rows are now in the §2 4-column table. `docs/GEN16_AUDIT.md` and `docs/GEN16_TACTICS.md` still don't exist but are marked CURRENT, and the QA-gate row still says "40 KB" (it is now about 80 KB). |
| R3-N4 (kit docs don't mention the limitation) | **RESOLVED** | The Ursar S2 rows in `HERO_KITS.md` and `PROC_CATALOG.md` §4 now say "Engine limitation (shipped): applied in its first window only", with a link to the handoff. |

**Residual NOTEs, none of which blocks:**
- **3b-1 — Partly-dark list still one short.** The handoff §1 list omits **Reina S2** (the sweep above: 42/78 turns). As written the lists cover 25 of the stated 26 skills.
- **3b-2 — Banner and index wording.** The QA_REPORT banner and the CONTEXT_INDEX handoff row still describe all "70 rows / 26 skills" as "cadence equals its duration … dark after its first window". That is true only of the 7 fully-dark skills. The handoff §1 has the correct split.
- **3b-3 — Finding label mismatch.** The handoff references, `eval_reports.py:66` and the `TestSilentMissDetector` docstring call the detector finding "Round 2 **MAJOR-2**". This gate report names it **R2-MAJOR-1**.
- **3b-4 — Hygiene.**
  - `ENGINE_REBUILD/tools/refresh_window_sweep.py` still has my scratch docstring ("Round 2", `Run: py qa_refresh_sweep.py …`, line 13).
  - `CONTEXT_INDEX.md` §3 describes `ENGINE_REBUILD/` as "docs only, code lives in `wos_sim/`", so the tool arguably belongs under `scripts/` or `wos_sim/`.
  - `TestSilentMissDetector` is defined after the `if __name__ == "__main__": unittest.main()` guard (`test_golden_anchors.py:35` vs `:39`). pytest collects it, but running the file as a script skips it.

**Verdict (unchanged from Round 3):**

`GATE: PASSED for the Gen-16 scope; MAJOR-1 (engine refresh-window defect) OPEN pending owner decision`


---
---

## Round 4 — engine refresh-window fix review (2026-09-28)

Reviewer: the same independent QA gate (Claude, sub-agent; did not write the change). Rounds 1–3b above are left unchanged.
Scope: working tree vs `HEAD 0f35431`, fingerprint **`8058743a7e5c4947`** at the start (22:35) and at the end (23:11) of this round. It already contains the coordinator's re-pointing of `TestSilentMissDetector` from RAW_05 to RAW_01 (file mtime 22:30). No repo file was written except this section. Scripts and logs are in `…\scratchpad\qa\r4\`; `run_all_r4.sh` re-runs everything.

**Changes since Round 3b (all verified):**
- `pvp_turn_engine.py:637-641`: the merge now keeps `max(existing.starts_at, effect.starts_at)` (`:639`), with a comment at `:627-636`. The `TURN_PARAMS` comment gained 3 lines at `:107-109`.
- Tests:
  - the Ursar-S2 turns 3–4 test is a normal test again, renamed `..._after_refresh`;
  - the refresh test asserts turn 3 and `starts_at == 2`;
  - `_cliff_scenario()` is back in `test_modifier_stacking.py`;
  - `TestSilentMissDetector` now forces its miss on RAW_01.
- `golden_baseline.json`: RAW_05 added to `silent_miss_baseline`, new and updated notes, and the lists reformatted (values unchanged).
- Docs: `PATCH_NOTES.md` is new. The handoff was rewritten as APPLIED. Also updated: the QA_REPORT banner, PROC_CATALOG §4/§5, HERO_KITS (Ursar), CONTEXT_INDEX, and update banners on GEN16_TACTICS and GEN16_AUDIT.
- The sweep tool moved to `scripts/refresh_window_sweep.py` with a clean docstring. `ENGINE_REBUILD/tools/` is gone.

### R4.0 Verdict

**`FIX REVIEW: APPROVED WITH NOTES`**: 0 BLOCKER, 0 MAJOR, 4 MINOR, 12 NOTEs.

- **The fix is correct and complete for every case the battle loop can produce.**
  - In all of them, `max(start)` gives exactly "the pattern repeats": the union of the declared windows, one application per turn.
  - It never stacks and never applies an effect outside a window. It does not change firing: trigger counts and per-turn firing are identical when troop state is identical.
  - Evidence: direct `_add_active_effect` + `_build_mods` calls on 26 cases (25 real-catalogue skills or skill groups, plus a synthetic every-2-turns-for-3 case), 760 random proc sequences, 12 sweep runs over 6 scopes (0 DARK / 0 OVER / 0 STACKED in every run), and 114 zero-damage identity runs.
- **The one wrong case cannot happen today.** It needs a delayed-start effect (start = fired + 1) that re-fires while its window is still live (R4-N1). None of 14,455 merges in 346 battles has that shape.
- **Every claimed gate reproduces:**
  - `pytest wos_sim` 314 passed / 2 xfailed; repo root 852 passed / 2 xfailed; style guard 7;
  - `backtest` 7/13, VERDICT PASS;
  - `regression`: only the FAIL that already exists;
  - the two named tests kill the fix-revert mutant; `test_confident_unflagged_miss_is_a_new_silent_miss` kills the detector-revert mutant.
- **The accepted consequence reproduces exactly, and the golden-baseline note is factually right.**
  - RAW_05: the simulation's hold rate goes 0.850 → 0.225; the displayed value goes 0.675 (flagged) → 0.991 (unflagged).
  - RAW_04 displays 0.825 → 0.976.
  - 22-battle Brier 0.18170 → 0.21794. `winprob_calibration.json` a/b still equal a fresh run.
- **The notes are documentation accuracy plus one latent robustness gap:**
  - The documented reach of the bug (70 rows / 26 skills) only counts one T6 rally scenario; with T10+ troops it is 73 rows / 29 skills (R4-MINOR-1).
  - The decisive-disagree note tells the user a 0.991 is "the simulation's own margin" (R4-MINOR-2).
  - Several docs still describe the pre-fix engine as the shipped one, or the fix as withheld (R4-MINOR-3).
  - The patch notes overstate "25–30 % faster" and omit the larger duration error (R4-MINOR-4).

### R4.1 Plan

| ID | Check | Command / method | Pass criterion |
|---|---|---|---|
| **R4-1 code** | | | |
| R4-1a | Read the merge and every consumer of `starts_at` / `expires_after` | `_ActiveEffect :284`, `_row_duration_turns :545`, `_row_active_for_effect :555-564`, `_skill_allows_self_stacking :614`, `_add_active_effect :618-643`, `_effect_start_turn :663`, creation sites `:1533-1543` (companions start `t + 1`, `:1540`) and `:1599-1604` (volley re-roll, troop skills only), `_build_mods :1204-1240`, `_damage_offsets :1243-1250`; repo-wide grep | No consumer outside the engine; every consumer understood |
| R4-1b | Direct edge cases, CUR vs PRE vs oracle | `qa_r4_merge_edgecases.py`: PRE = HEAD's `min` merge patched in-process; oracle = union over firings of [start, start + row duration − 1], applied once | Every reachable case exact under CUR |
| R4-1c | Can the risky merge shapes happen? | `qa_r4_merge_reachability.py`: wraps the merge across all 57 heroes × 3 scopes, the 13 golden anchors, and 22 `Scenarios/*.json` | 0 merges that are out of order, shrinking, or delayed-start |
| **R4-2 all heroes** | | | |
| R4-2a | In-repo probe | `py scripts/refresh_window_sweep.py "E:/WOS/Battle Simulator"` | 133 rows, 0 DARK, 0 OVER |
| R4-2b | Wider sweep, both variants | `qa_r4_sweep_wide.py`: A = rally T6 (the probe's scope); B = garrison T10/FC5 against a Hank/Estrella/Viveca + 4 Nora rally; C = joiner. `qa_r4_sweep_scopes.py`: rally-T10, garrison-T6, garrison-T10, seeds 3/17/29. Keyed by `source_id`; also counts STACKED (a row applied twice in one turn) | CUR 0 / 0 / 0 everywhere; PRE scope measured |
| R4-2c | Per-turn magnitudes, 8 previously dark skills; the Round 1 probe on 14 heroes | `qa_r4_spotcheck.py`; `qa/qa_refresh_generic.py` | Single-application magnitudes on every turn of every window |
| R4-2d | Firing unchanged | `qa_r4_sweep_wide.py`: rate = 0 (no casualties), 80 turns, 57 heroes × 2 scopes, CUR vs PRE | Firing lists, telemetry and turn counts identical |
| **R4-3 tests and gates** | | | |
| R4-3a | Suites and gates | `run_suites_r4.sh`; backtest and regression also re-run with PRE (`qa_r4_gates_pre.py`) and diffed | Claimed counts; the only differences are the explained lines |
| R4-3b | Whole-suite mutation | `qa_test_mutation_r4.py` via `run_mutation_r4.sh`: FIX_MIN, APPEND, NEWWIN, ROWDUR, DET_OLD, DET_NONE, BASE_NO05, against an unmutated control; plus `qa/r3/qa_test_mutation_r3b.py` re-run | The fix revert and the detector revert are killed |
| R4-3c | Round 1/2 batteries | `qa_engine_semantics.py`; `qa_labrat_ursar.py` | 32/32; Lab Rat unchanged |
| **R4-4 accepted consequence** | | | |
| R4-4a | Golden anchors CUR vs PRE, robustness, G12 with the corrected flag | `qa_r4_golden.py` (n = 40, seed 4471; RAW_03/04/05 at n = 200 × 3 seeds); `golden_regression` at n = 40 and n = 20 | Baseline note and handoff numbers reproduce |
| R4-4b | Calibration | `calibrate_winprob.main()` with `OUT` redirected, CUR and PRE; `qa/r2/qa_calib_compare.py`; `qa_r4_brier_modes.py` (legacy vs multiplicative) | Shipped a/b = fresh run; Brier before and after recorded |
| R4-4c | Side claims | `qa_r4_cliff.py` (cliff fixture, both variants); `qa_r4_ursar_impact.py` (the audit's 4 UI-shaped matchups, global fix vs global PRE) | Numbers in the tests and PATCH_NOTES reproduce |
| **R4-5 / R4-6 docs** | Every factual claim in `PATCH_NOTES.md`, the handoff, the QA_REPORT banner, PROC_CATALOG, HERO_KITS, CONTEXT_INDEX and the code and TURN_PARAMS comments; "withheld" wording repo-wide (GEN16_TACTICS / GEN16_AUDIT) | Read; grep; compare with the evidence above | Each claim matches, or is listed with the correct value |

### R4.2 Results

| ID | Result | Evidence |
|---|---|---|
| R4-1a | **PASS** | The only consumers are in the engine. Troop skills and Lynn S3 still append before the merge loop (`:619-621`). `_damage_offsets` touches troop skills only. The volley re-roll adds troop-skill effects only. |
| R4-1b | **PASS** (26/26 reachable) + 3 synthetic FAIL → R4-N1 | Reachable cases: **CUR exact on all 26.** PRE is wrong on 17 of them and exact on the 9 where no refresh merge happens (Hank/Bradley/Flora S3, Lloyd S2, Ahmose S1, Renee S2/S3 companions, troop skills, Lynn S3). The randomized battery has 0 CUR mismatches. Details below. Synthetic adversarial cases fail under both variants; see R4-N1. |
| R4-1c | **PASS** | 346 battles, **14,455 merges: 0 out of order, 0 shrinking expiry, 0 delayed-start**, plus 30,173 appends (troop skills and Lynn S3). In every real merge the new start and expiry are ≥ the existing ones, so `max(start)` equals taking the new window. Mutant NEWWIN survives the whole suite (R4-N2). |
| R4-2a | **PASS** | 133 timed rows, 0 DARK, 0 OVER. The 133 rows belong to 37 of the 57 heroes. |
| R4-2b | **PASS** + finding | CUR: scope A 133 rows, B 141, C 31, and all 9 scope × seed runs (133 or 141 rows): **0 DARK / 0 OVER / 0 STACKED in every run**. PRE: A 70 rows / 26 skills (exactly the PATCH_NOTES list); B 73 / 29; C 25 / 9. Union over all scopes: **73 rows / 29 skills: the 26 plus Ligeia S2, Ligeia S3 and Xura S2** (R4-MINOR-1). |
| R4-2c | **PASS** | Details below. The only DARK the Round 1 probe reports is Ahmose S1 78/79, its known start-turn artefact (R2-1); the in-repo probe with the engine's own start gives 78/78. |
| R4-2d | **PASS** | 114/114 hero-scenarios identical: firing lists, `skill_telemetry` and turns. RNG is consumed only in `_trigger_count_for_skill` (`:510`, `:1143-1198`), which never reads active effects. |
| R4-3a | **PASS** | `pytest wos_sim` 314 passed / 2 xfailed (the two `TestT12AnchorGates`). Repo root 852 / 2. Style guard 7. `test_golden_anchors.py -v` 5/5. `backtest` 7/13 (baseline 7), VERDICT PASS; diff vs PRE: only RAW_04 0.84 → 0.98 and RAW_05 0.67 → 0.99 (backtest n = 25); composition 58.4 / 49.9 / 55.5 / 72.0 byte-identical. `regression`: only the FAIL that already exists (turns go 12/16/19/31/13 → 8/11/11/27/9); #13 PASS. |
| R4-3b | **PASS** | Details below. |
| R4-3c | **PASS** | `qa_engine_semantics.py` 32/32; B6c: Ursar S2 Lethality every turn. Lab Rat: every 2 turns predicts 138 firings vs 139 observed. Every 1 turn (260) and every 3 turns (94) are rejected. The dark model predicts 148. |
| R4-4a | **PASS** | Table below. Displayed calls 7/13 in both trees. The simulation's majority call goes 7/13 → **9/13** (+RAW_04, RAW_05). G12 with the corrected flag, n = 40 and n = 20: PRE silent [RAW_04]; CUR silent **[RAW_04, RAW_05]** ⊂ baseline; new [] in both. |
| R4-4b | **PASS** | Shipped a = 0.980335, b = 0 = a fresh CUR run. Brier of the displayed win %: **0.18170 → 0.21794**. LOO 0.21768 in both. 16/22 calls correct in both, with no per-battle call change. Raw p moves > 0.05: only RAW_04 (0.825 → 0.976) and RAW_05 (0.675 → 0.991). Legacy stacking: PRE 0.20108; CUR **0.21794, the same as multiplicative** (R4-N4). |
| R4-4c | **PASS** | Cliff fixture: the original `Gen15_Rally_WM` legacy hold goes 0.99 → 0.00 (other modes 0.00 in both). `_cliff_scenario()` legacy hold is **0.97 on both engines**, other modes 0.00. Ursar impact reproduces PATCH_NOTES with the global fix (next paragraph). |
| R4-5 / R4-6 | **Findings** | R4-MINOR-1…4 and NOTEs below. |

**R4-1b in detail.** Reachable cases, CUR exact on all 26:
- cadence = duration: Ursar S2, Vulcanus S3, Dominic S2, Rufus S2, Elif S3, Ahmose S3, Logan S1;
- cadence < duration: Greg S2 every turn; Greg S1 and S2 on irregular procs; a synthetic "every 2 for 3";
- cadence > duration (must be untouched): Hank S3, Bradley S3, Flora S3, Lloyd S2;
- Ahmose S1 (start = fired + 1);
- consecutive chance procs: Gisela S2/S3, Flora S1, Mia S1, Reina S2, Molly S1;
- Renee S2/S3 mark companions (RECEIVED duration);
- Lynn S3: 3 live instances under both variants;
- troop skills: appended under both variants.

Randomized battery: 19 chance skills × 40 random proc sequences, 60 turns, p 0.2–0.8. CUR: 0 mismatches against the oracle.

Durations of different lengths within one skill behave correctly (Ursar S2: Lethality every turn, Defense on firing turns only; Vulcanus S3: Defense every turn, Attack on firing turns only). The Dominic S2 ATTACKS-duration row is never applied from `_build_mods`, as designed.

**R4-2c in detail** (rally, T6, rate 3, seed 3; first 12 turns, CUR vs PRE):

| Skill | CUR | PRE |
|---|---|---|
| Ursar S2 | Lancer and Marksman Lethality +0.300 on every turn; enemy Defense −0.300 on odd turns only | 0 from turn 3 |
| Vulcanus S3 | Infantry and Lancer Defense −0.600 on every turn; Marksman Attack +0.600 on firing turns | 0 from turn 4 |
| Dominic S2 | front-class damage taken +0.250 on every turn | 0 from turn 2 |
| Rufus S3 / Greg S2 | −0.500 across each proc window, including chained procs | dark on turns 4–8 |
| Reina S2 | −1.000 on turn 7 (a proc right after turn 6's) | 0 on turn 7 |
| Logan S1 | −0.200 on every turn | 0 from turn 2 |
| Ahmose S3 | Damage Dealt ×3.2 and damage taken +0.25 on every turn | ×2.0 (the static S2 only) from turn 2 |

No magnitude is ever doubled.

**R4-3b in detail.** The control run fails only `test_skill_book_loader_accepts_string_paths`: my harness's working directory is not the repo root, so the relative `.xlsx` path cannot resolve. It passes from the repo root. Kills below are counted beyond that failure.

| Mutant | Result | Killed by |
|---|---|---|
| **FIX_MIN** (fix reverted) | **KILLED** | exactly `test_same_skill_duration_reproc_refreshes_instead_of_stacking` + `test_ursar_skill2_turns_3_and_4_stay_live_after_refresh` |
| APPEND (no merge, stacking) | KILLED | the dedup guard + the refresh test |
| ROWDUR (row durations ignored) | KILLED | both Ursar tests |
| **DET_OLD** (note-substring detector) | **KILLED** | `test_confident_unflagged_miss_is_a_new_silent_miss` ("'RAW_01' not found in []") |
| DET_NONE (detector flags nothing) | KILLED | `test_flagged_coin_flip_miss_is_honest` + `test_no_new_silent_wrong_winners` |
| BASE_NO05 (RAW_05 removed from the baseline) | KILLED | `test_no_new_silent_wrong_winners`, so the baseline entry is load-bearing |
| NEWWIN (take the new window verbatim) | survives | equivalent mutant (R4-1c) |

Round 3b encoding harness re-run: 38/39 killed. The survivor is M37 ("the fix lands"), which is now the shipped code and no longer a mutant.

**Ursar impact with the global fix** (the audit's 4 UI-shaped matchups, n = 400, seed 0):
- Ursar-led rally own losses: 39.2 → 35.6 %; rounds: 17.5 → 16.0.
- Gen-16 rally: 31.2 → 27.6 %; 18.8 → 17.0.
- Mirror: 38.6 → 38.4 %; 23.1 → 20.9.
- Displayed win % unchanged in all four.
- These numbers are identical to the audit's Ursar-only patch, because no other skill in those lineups was affected.

**RAW_03 / RAW_04 / RAW_05** (own = defending garrison; n = 40, seed 4471; PRE → CUR):

| Battle | Real | Simulation hold rate | Displayed p_win | Near-even flag | Branch |
|---|---|---|---|---|---|
| RAW_03 | own won | 0.000 → 0.000 | 0.368 → 0.368 | True → True | `near_even` → `near_even` |
| RAW_04 | own lost | 0.825 → **0.425** | 0.825 → **0.976** | False → False | `decisive_agree` → `decisive_disagree` |
| RAW_05 | own lost | 0.850 → **0.225** | 0.675 → **0.991** | **True → False** | `decisive_agree_knife_edge` → `decisive_disagree` |

Robustness (n = 200, seeds 4471 / 7 / 12345), CUR:
- RAW_04: simulation hold 0.35 / 0.34 / 0.31, displayed 0.976.
- RAW_05: simulation hold 0.27 / 0.33 / 0.29, displayed 0.991, `decisive_disagree` in every run.

The `golden_baseline.json` notes match all of this: RAW_05 "0.85 -> 0.23" and "0.675 flagged -> 0.991 unflagged"; RAW_03 "flagged near-even … 0.37"; RAW_04 "SILENT".

### R4.3 Findings

#### R4-MINOR-1 — the bug's documented reach is a one-scenario lower bound: Ligeia S2, Ligeia S3 and Xura S2 are also changed by the fix

- **Where:**
  - `PATCH_NOTES.md:9` ("70 timed rows across 26 skills");
  - the code comment at `pvp_turn_engine.py:633-634`;
  - `ENGINE_HANDOFF_refresh_window.md:22-28`;
  - the QA_REPORT banner (`:10`);
  - `CONTEXT_INDEX.md:61`;
  - `docs/GEN16_TACTICS.md:71` and `:910`.
- **What:** "70 / 26" is the pre-fix count for **one** scope: every hero leading a T6 rally. In that scope there are no extra attacks.
  - With T10+ troops, the Marksman volley gives extra attacks, so every-2-strikes skills re-fire on consecutive turns. On the pre-fix engine these were partly dark:
    - **Ligeia S2** (+25 % Infantry damage taken): 102/112 turns;
    - **Ligeia S3** (−20 % Infantry damage dealt): 102/112;
    - **Xura S2** (+25 % Infantry damage taken): 129/142.
  - The union over scopes is **73 rows / 29 skills**. All 29 are now exact.
- **Why it matters:** the docs present the list as the catalogue-wide scope, and the "What users will see" section is based on it. Xura and Ligeia are common Marksman captains.
  - The in-repo probe runs only the T6 rally scope, so it cannot see a regression that is confined to extra attacks or to the garrison side.
- **Reproduce:**
  - `py qa/r4/qa_r4_sweep_scopes.py "E:\WOS\Battle Simulator"`: PRE 73 DARK rows in the rally-T10 and garrison-T10 scopes, 3 seeds each.
  - `qa_r4_sweep_wide.py` scope B.
- **Correct:**
  - Name the three skills, or call the list "measured on a T6 rally; at least these".
  - Add a T10 garrison scope to `scripts/refresh_window_sweep.py`.

#### R4-MINOR-2 — the display note calls the 0.991 "the simulation's own margin" while the simulation says the opposite

- **Where:**
  - `winprob_calibrated.py:91`: `turn_engine_summary(near_even=False)` returns "win% = the simulation's own margin; this battle is not near-even" for **every** non-near-even branch.
  - In the `decisive_disagree` branch (`winprob.py:262-267`), the number is the strength-sigmoid blend that **overrides** the simulation.
- **Reproduce:** the RAW_05 note on CUR reads "…win% = the simulation's own margin; this battle is not near-even." for p = 0.991, while the simulation's own hold rate is 0.225 (n = 40) and 0.27–0.33 (n = 200). RAW_04 shows the same.
- **Why it matters:**
  - The branch's text was already wrong before this change. But the fix creates the first two golden battles that hit it: 0 → 2 `decisive_disagree` anchors.
  - So the accepted consequence is worse than recorded: the user gets a confident, unflagged 99 %, **and** a provenance line that attributes it to the simulation.
  - None of the accepted-consequence records mention this: PATCH_NOTES, handoff §3/§5, and the baseline note.
  - The docstring at `winprob_calibrated.py:83-84` says the line "must describe the rule api.py ACTUALLY applies".
- **Correct:**
  - Record it now in PATCH_NOTES / handoff §5.
  - Make the branch-specific provenance text part of option (b), e.g. "win% = the stat-strength estimate, which overrides the simulation's call here".

#### R4-MINOR-3 — several docs still describe the pre-fix engine as the shipped one, or the fix as withheld

**(a) QA_REPORT banner:**
- `:16`: "(shipped engine: silent misses = [RAW_04] ⊂ baseline, none new)". With the fix, the silent misses are **[RAW_04, RAW_05]**, both inside the baseline [RAW_03, RAW_04, RAW_05]; none new.
- `:10`: "(70 timed rows / 26 skills on the shipped tree)". That count is for the pre-fix tree; the shipped tree has 0 dark rows (and see R4-MINOR-1).

**(b) Handoff:**
- §2 item 2 (`:58-59`) names `test_ursar_skill2_turns_3_and_4_stay_live_known_limitation`. The test is now `..._after_refresh`, and the decorator is already gone.
- §3 heading (`:73`) still says "(this is why it is withheld)", and the column is headed "Shipped (HEAD engine)".
- §3 row 1 (`:77`): "NEW silent miss = [RAW_05] → FAIL". It is now PASS, because RAW_05 is in the baseline.
- §4 (`:105-108`): "On the shipped engine the corrected detector reports silent misses = [RAW_04]". It is now [RAW_04, RAW_05], none new.
- §6 (`:133`): "the expectedFailure flips to UNEXPECTED SUCCESS once fixed". There is no such xfail any more; the suite is simply green.
- §1 (`:25`): "Logan S1 (every strike / 1 turn)". Logan S1 has no cadence: it fires every turn.

The top banner declares the sections below to be "the evidence record", but §2 and §6 are operational and now mislead.

**(c) `docs/GEN16_TACTICS.md` contradicts its own update banner (`:3-5`):**
- `:70`: "The fix is **withheld from the repo** until Martin decides".
- `:71`: SHIPPED is "the repo engine as it stands (… `pvp_turn_engine.py` is unmodified in the working tree) … **The live app computes SHIPPED numbers**".
- `:909`: "(the repo at HEAD `0f35431`, which is what the live app runs)".
- `:912`: "It is withheld only because … (the owner decision is still open)".
- `:913`: "Until the fix ships…".
- `:48`: "the live app shows the flipped ones".
- The phrase "SHIPPED (the live app)" also appears at `:16`, `:207`, `:351`, `:514`, `:533` and `:576`.

These are true only of the deployed public instance (R4-N10) until the fix is committed and pulled. They are false for the repo engine, which is now FIXED: the study's FIXED patch (`_refresh_add_active_effect`, `tactics/tac.py:224-245`) is code-identical to the repo change.

`docs/GEN16_AUDIT.md` has the same kind of body ("KNOWN LIMITATION (not fixed, by instruction)", `:53`, `:181`, `:212`), but its banner explicitly re-labels the body as the pre-fix record. That is acceptable.

**Correct:** update (a)–(c), or add "(pre-fix; historical)" labels where the text is kept as evidence.

#### R4-MINOR-4 — "Near-even golden anchors resolve 25–30 % faster" overgeneralizes, and PATCH_NOTES omits that predicted durations move further from reality

**Where:** `PATCH_NOTES.md:13` and the QA_REPORT banner (`:14`).

**Measured** (n = 40, seed 4471, mean rounds, PRE → CUR):

| Change | Anchors |
|---|---|
| 25–30 % shorter (6 of 13) | T12_01 −29 %, T12_02 −30 %, RAW_01 −25 %, RAW_05 −26 %, RAW_06 −27 %, RAW_08 −28 % |
| 9–22 % shorter | T12_03 −15 %, T12_05 −22 %, RAW_04 −20 %, RAW_02 −9 % |
| unchanged | RAW_03, RAW_07 |
| longer | T12_04 +3 % |

**Durations against real reports:** the regression anchors A1–A4 (real 16 / 25 / 19–20 / ~16) go from 12/16/19/31 to 8/11/11/27 turns. The mean absolute error grows **7.1 → 10.4 turns**. Only handoff §3 records this.

**Survivor magnitudes also move:**
- T12_04's simulation hold rate falls 0.95 → 0.65 (own losses 70.7 → 85.8 %). It is still the correct side, but a locked battle has lost margin.
- RAW_02 own losses go 22.4 → 34.9 %.

**Correct:** give the measured range, and add one line on duration accuracy and survivor-magnitude drift to PATCH_NOTES. `rate` must still not be re-tuned: the no-fudge rule applies.

#### Round 4 NOTEs

- **R4-N1 — Latent: `max(start)` is wrong for delayed-start effects that re-fire into a window still live at the firing turn.**
  - Delayed-start effects are Ahmose S1 (attack pause, start = fired + 1) and Renee's mark companions (start = S1 fire + 1). For them the merge moves `starts_at` past the current turn, so that turn goes dark.
  - A skill that re-fired every turn would **never** apply.
  - Synthetic reproductions in `qa_r4_merge_edgecases.py`:
    - Ahmose S1's rows fired at turns 4 and 5: turn 5 is dark.
    - Fired every turn from 4: applied on 0 of 8 turns.
    - Renee S2 companion with S1 firing every turn: applied on 0 of 11 turns.
  - The pre-fix `min` was also wrong in these cases, but on different turns.
  - **It is unreachable today:**
    - Ahmose S1 fires every 4 turns for a 2-turn window, so its windows never meet.
    - Renee S1 fires every 2 turns, and the 1-turn companion windows never meet either.
    - R4-1c: 0 delayed-start merges.
  - Nothing pins this assumption: no assertion, no test, no line in the code comment. A future attack-pause skill with cadence ≤ duration + 1 would go silently dark.
  - Suggest an assertion (or skip the re-anchor) when `effect.starts_at > firing turn` while the existing window covers the firing turn, or per-row union semantics, plus one sentence in the comment.
- **R4-N2 — `max(existing.starts_at, effect.starts_at)` is defensive.** In every real merge it equals `effect.starts_at` (mutant NEWWIN is equivalent). That is fine, and it is the safer spelling.
- **R4-N3 — Governance of the accepted consequence.**
  - The tree passes G12 only because the change adds RAW_05 to `silent_miss_baseline` itself (mutant BASE_NO05 fails `test_no_new_silent_wrong_winners`).
  - `ENGINE_CHANGE_CHECKLIST.md` says such a change "is **not shippable** — revert or rework", and has no owner-exception clause. `golden_baseline.json::rule` says "may NOT increase silent_miss beyond baseline".
  - The only quoted owner words are about repetition ("the pattern should always repeat itself rather than stop"), not about accepting option (c).
  - Recommend recording Martin's explicit acceptance of (c) with its date (handoff §5 and the baseline note), and tracking (b) as a task.
- **R4-N4 — The multiplicative-default evidence is gone after the fix.**
  - The 22-battle displayed Brier is 0.21794 under **both** legacy and multiplicative stacking. Before the fix it was 0.20108 vs 0.18170.
  - The adoption evidence quoted in `TURN_PARAMS` (`:106`, "0.1817 (vs 0.2011 legacy)") no longer separates the modes. The default now rests on the Type-1 damage-taken measurement alone, which is its principled basis anyway.
  - The new annotation (`:107-109`) was inserted **mid-sentence**, splitting "The legacy hazard this retires:" (`:106`) from its object (`:110-111`).
  - `:111`'s "99/100 hold" is pre-fix history: the original fixture now holds 0.00 in every mode.
- **R4-N5 — Test coverage of the fix is narrow.**
  - Two tests pin it: Greg S2 (direct call) and Ursar S2 (simulation).
  - The 3-second catalogue probe is a tool, not a test. Wrapping `scripts/refresh_window_sweep.py`, plus a T10 garrison scope, in a pytest (assert 0 DARK / 0 OVER) would pin all 29 skills.
- **R4-N6 — Coordinator heads-up: count check.** `test_golden_anchors.py` has **5** tests (3 in `TestGoldenAnchors` + 2 in `TestSilentMissDetector`), not 7. All 5 pass. The re-pointing is sound: RAW_01 is a real loss that is flagged near-even in both trees and is not in the baseline. The class now sits before the `__main__` guard (3b-4 resolved).
- **R4-N7 — Small stale references:**
  - `eval_reports.py:66` still says "Round 2, MAJOR-2" (it should be R2-MAJOR-1; 3b-3 residual; the test docstring was fixed).
  - `PROC_CATALOG.md:150-151` cites `pvp_turn_engine.py:570–589` and `805–839`. Lynn S3 and the merge are now at `:614-643`.
  - `test_modifier_stacking.py:165`, `:216`, `:221` and `:229` still quote the original fixture's 0.99 hold; the fixture now in use measures 0.97 (R2-5 residual).
  - `CONTEXT_INDEX.md:39` calls the handoff an "engine caveat", and `:61` says "70/26 … on the shipped tree".
  - The GEN16_QA_GATE row should mention Round 4.
- **R4-N8 — Vulcanus S3 start turn (existed before this change; amplified by the fix).** In game, S3 fires on turns 3, 6, 9 … (`HERO_KITS.md:75`, R2-3). The engine starts it on turn 1, because `_hero_skill_start_turn` has no entry for it. Now that the shred is continuous, every Vulcanus battle gets −60 % enemy Infantry/Lancer Defense on turns 1–2 that the game does not apply. Worth a separate task.
- **R4-N9 — `winprob_calibration.json` metadata is stale (existed before this change).** a/b and the LOO Brier equal a fresh run. But the file's informational `brier_old_heuristic` (0.25227) and per-point `old_p` values (0.55 / 0.45) come from an older generation and match neither PRE (0.18170) nor CUR (0.21794). The display is unaffected. Regenerate it with the next calibration commit.
- **R4-N10 — Deployment.** The fix and the Gen-16 work are uncommitted. The public testing instance on :8202 (running since 2026-09-27 12:05) serves its own clone, which is pre-fix. Commit per R3-N5, with the engine fix, its tests and the baseline in their own commit and the detector fix separate. Then pull and restart before any live check.
- **R4-N11 — Record the owner's rule in `GAME_RULES.md`**, the rules source of truth: "an 'every N turns, X for N turns' skill repeats all battle; a re-proc refreshes the window, never stacks (Lynn S3 excepted)". Today it lives only in PATCH_NOTES, the handoff and PROC_CATALOG §5.
- **R4-N12 — Harness caveat for future rounds.** In-process `pytest.main` runs from a working directory other than the repo root fail `test_skill_book_loader_accepts_string_paths`, because it uses a relative `.xlsx` path. This is not a regression.

### R4.4 Status of earlier findings

| Finding | Status | Evidence |
|---|---|---|
| R1 **MAJOR-1** (refresh-window defect) | **RESOLVED** | Fix applied and verified (R4-1, R4-2). |
| R2 **BLOCKER-1** (RAW_05 new silent miss) | **Closed as owner-accepted option (c)** | Baselined and documented, with the numbers verified (R4-4a). Option (b) is **open**; see R4-MINOR-2 and R4-N3. |
| R2 MAJOR-1 (blind detector) | **RESOLVED** | Re-verified by DET_OLD / DET_NONE. |
| R2 MINOR-1 (engine change recorded only in a code comment) | **RESOLVED** | Residual wording in R4-MINOR-3 and R4-N4. |
| R2-5 / R2-11 (cliff fixture) | **RESOLVED** | 0.97 on both engines. Stale 0.99 text: R4-N7. |
| R2-12 (durations) | Carried | R4-MINOR-4. |
| 3b-1 / 3b-2 / 3b-4 | **RESOLVED** | Reina S2 listed; fully-dark vs partly-dark split in the banner and index; tool under `scripts/`; test class before the guard. |
| 3b-3 | **PARTLY** | `eval_reports.py:66` (R4-N7). |
| R3-N5 (commit hygiene), R3-N6 / R2-7 (SKILL.md rule acknowledgement), R3-N7 / R2-9 (Gordon S1 typo) | **Open** | Unchanged; out of this scope. |

### R4.5 Kit

`bash qa/r4/run_all_r4.sh` re-runs every check above. It writes nothing to the repo; PRE is always an in-process patch.

Scripts:
- `qa_r4_merge_edgecases.py`
- `qa_r4_merge_reachability.py`
- `qa_r4_sweep_wide.py`
- `qa_r4_sweep_scopes.py`
- `qa_r4_spotcheck.py`
- `qa_test_mutation_r4.py` (driven by `run_mutation_r4.sh`)
- `qa_r4_golden.py` + `cmp_golden.py`
- `qa_r4_brier_modes.py`
- `qa_r4_gates_pre.py`
- `qa_r4_cliff.py`
- `qa_r4_ursar_impact.py`
- `run_suites_r4.sh`

Reused:
- `qa/qa_refresh_generic.py`
- `qa/qa_engine_semantics.py`
- `qa/qa_labrat_ursar.py`
- `qa/r2/qa_calib_compare.py`
- `qa/r2/qa_cliff_fixture.py`
- `qa/r3/qa_test_mutation_r3b.py`

---

`FIX REVIEW: APPROVED WITH NOTES`

---

## Round 5 — Ahmose cadence + shared-status review (2026-09-30)

Reviewer: the same independent QA gate (Claude, sub-agent; did not write the change). Rounds 1–4 above are left unchanged.
Scope: working tree vs `HEAD ed92484`, fingerprint **`7c045a70956f0c2d`** (`git diff HEAD` without this file, plus hashes of untracked files) at the start (01:11) and at the end (01:37) of this round.
- Code: `wos_sim/loader.py` (Ahmose S1 frequency 4 → 5), `wos_sim/pvp_turn_engine.py` (`_hero_skill_start_turn` 4 → 5; new `_status_key`; `_add_active_effect` merges by it).
- Tests: `test_pvp_turn_engine.py` (cadence table, pause test, new `TestAhmoseLadder20260929`).
- Docs and data: `PATCH_NOTES.md`, `GAME_RULES.md` §3, `docs/PROC_CATALOG.md`, `docs/HERO_KITS.md`, `docs/GEN16_TACTICS.md`, the new `wos_sim/data/experiments/Norah_Ahmose_2026-09-29/`, and the rebuilt `_corpus/`.

PRE comparisons use a `git archive HEAD` snapshot in the scratchpad, or in-process patches. Scripts and logs are in `…\scratchpad\qa_r5\`; `run_all_r5.sh` re-runs everything. This round's tooling wrote to the repo twice by accident; both writes were reverted within minutes (R5-N13).

### R5.0 Verdict

**`FIX REVIEW: APPROVED WITH NOTES`**: 0 BLOCKER, 0 MAJOR, 4 MINOR, 13 NOTEs.

- **The ladder measurements reproduce from the JSONs, and they force the new cadence.**
  - In all 10 reports, turns = Gatot S2 triggers.
  - Ahmose S1 aggregates are 134 / 268 / 402 for 1 / 2 / 3 copies (A01–A03), 423 = 3 × 141 (A05) and 141 (A06).
  - A brute force over every period 1–12 and first-fire turn 1–24 leaves exactly two fits for "134 in 673 and 141 in 705": **period 5, first fire on turn 4 or on turn 5**.
  - First fire on turn 1 (or 2 or 3) gives **135** in 673. HEAD's encoding (every 4 from turn 4) gives 168 / 176.
- **Copies add nothing; Norah copies stack.**
  - Stage-6 correction: the Defense×Health ratio vs the A04 control is 1.41782. The law-corrected factor is 1.0364 for 1, 2 and 3 Lv1 copies alike, and 1.0857 for A06 and A05 alike.
  - Stacking would have predicted 696–698 turns for 2 copies and 719–726 for 3, not 673.
  - Norah: 281 / 289 / 297 / 306 turns. That is ≈2.75 % damage-taken reduction per copy, with identical Infantry panels.
- **The A05 correction is consistent everywhere in the repo** (in-file, `corrections.json`, corpus row, REPORT_INDEX, validator PASS). But the only archived source image still shows the old panel (R5-MINOR-3).
- **The three code changes are correct for every case the engine can produce.**
  - Timed Skill-1 copies (Ahmose, Gordon, Logan): 3 copies give identical modifiers to 1 copy on every one of 120 turns (3 seeds), with 3× the triggers.
  - Chance Skill-1 copies (8 heroes): never over-applied, and applied exactly on the union of all copies' windows.
  - The 43 passive Skill-1s stack exactly (3 compositions). Damage-only Skill-1s are untouched.
  - Mirror heroes on opposite sides stay separate. Renee companions, troop skills, T12 and Lynn S3 are unchanged vs HEAD.
  - Per-copy triggers survive `api.predict` → `serialize`. A kill-ended 705-turn battle logs 141 per copy, with the last pause on turn 705.
  - Round 4's delayed-start hazard (R4-N1) is still unreachable: 0 hazards in 4,244 delayed-start merges.
- **Every claimed gate reproduces:**
  - `pytest wos_sim` 318 passed / 2 xfailed (HEAD 315 / 2; +3 = the new class; no test removed);
  - `backtest` 7/13, VERDICT PASS, output identical to HEAD;
  - regression: only the existing A1–A4 FAIL;
  - every displayed p_win is identical on all 13 anchors and all 7 `Scenarios/*.json`.
- **Mutation:** each of the three code changes, reverted alone, is killed by at least one new or updated test.
- **The notes are about reach and documentation.** None of them is a defect in the engine change.
  - The display layer's joiner fold still stacks the copies the engine now shares (R5-MINOR-1).
  - The change reaches 11 heroes, 8 of them chance skills that nobody has measured. The docs describe it as Ahmose / timed only (R5-MINOR-2).
  - A05's provenance (R5-MINOR-3).
  - The new test class sits after the `__main__` guard (R5-MINOR-4).

### R5.1 Plan

| ID | Check | Command / method | Pass criterion |
|---|---|---|---|
| **R5-A data** | | | |
| R5-A1 | Rebuild turns, triggers and panels from the 10 JSONs | `a_analysis.py` | Gatot clock = turns; aggregates = copies × per-copy count |
| R5-A2 | Cadence identifiability | `a_analysis.py`: every (period 1–12, first fire 1–24) against 134 @ 673 and 141 @ 705 | Period 5 with first fire on turn 5 is a fit; first fire on turn 1 gives 135 |
| R5-A3 | Stage-6 correction; copies; Norah | Turns ÷ [(1+D)(1+H)]\_test / [(1+D)(1+H)]\_A04 (Norah: panels equal, so the ratio is 1) | Lv1 / Lv2 factors as documented; copies add nothing; Norah copies stack |
| R5-A4 | A05 correction | In-file values, `corrections.json`, `TYPE1_CORPUS.json` row, REPORT_INDEX, README/OCR_AUDIT, `validate_report.py`, and the archived PDF images (PyMuPDF `extract_image`) | All equal A06's panel; evidence archived |
| **R5-B code** | | | |
| R5-B1 | Read `_status_key :621-635`, `_add_active_effect :638-669`, `_hero_skill_start_turn :602-610`, `loader.py:672-678`, `_build_mods`, `_apply_row_to_mods`, `_row_active_for_effect`, `simulate_turns :1524-1700`, `skill_telemetry`; `grep source_id` repo-wide | Reasoning | Which per-copy fields survive a merge; no other consumer of source-id equality |
| R5-B2 | Skill-1 classification and suppress-flag scan | `b_classify.py` | Every hero's Skill-1 classed; count the tracked rows that the captain's `suppress_own_stat_passives` could touch |
| R5-B3 | Keys on real construct SkillDefs; end-to-end | `b_endtoend.py`, `b_endtoend2.py` (kill-ended battles of exactly 673 / 705 turns; `api.predict` + `serialize`) | Same side merges, other side and other slots do not; per-copy triggers 134 / 141 |
| R5-B4 | Renee mark companions | `b_renee.py`, CUR vs HEAD snapshot | Unchanged |
| R5-B5 | Merge shapes under the new key | `b_reachability.py`: 11 affected heroes × captain + 3 joiner copies × (rally T6, rally T10, garrison T10) × `panel_is_final` on/off × 2 seeds, plus 13 anchors and 7 scenarios | 0 out-of-order, 0 shrinking, 0 delayed-start hazards |
| R5-B6 | Earlier batteries | `qa/qa_engine_semantics.py`; `qa/r4/qa_r4_merge_edgecases.py` | 32/32; the R4 profile is unchanged |
| **R5-C all heroes** | | | |
| R5-C1 | In-repo probe | `py scripts/refresh_window_sweep.py "E:/WOS/Battle Simulator"` | 0 DARK, 0 OVER |
| R5-C2 | Duplicate-copy sweep, all 57 heroes with a Skill 1 | `c_copies_sweep.py <root>`: own-class captain vs captain + 2 joiner copies; rate 0 (no casualties); 120 turns; seeds 3/17/29; Skill-1-only `_build_mods` recorded per turn, plus per-row application counts, firing turns and telemetry. Run on CUR and on the HEAD snapshot | Timed: 3 copies = 1 copy on every turn, triggers 3×. Chance: ≤ 1 application per row per turn, and exactly the union oracle. Passive: 3 compositions. Damage-only: untracked |
| **R5-D gates** | | | |
| R5-D1 | Suites and gates | `run_suites_r5.sh`; backtest and regression also in the HEAD snapshot, then diffed | Claimed counts; the only FAIL is the existing one |
| R5-D2 | Per-battle movement | `d_golden.py` (n = 40, seed 4471) on CUR and HEAD for 13 anchors + 7 scenarios + calibration; `d_attribution.py` (REV_CADENCE / REV_KEY / NOSIDE / FOLD_DEDUP) | Displayed p_win unchanged; every sim move attributed |
| R5-D3 | Mutation, whole `wos_sim` suite (style guard excluded) | `d_mutation.py` via `run_mutation_r5.sh`: M_FREQ, M_START, M_KEY, M_ALL, M_START4, M_KEY_NOSIDE, M_KEY_NOSLOT, M_TRIG_ONCE, control; plus `d_mutation_extra.py` (M_NODELAY) | Each of the three changes is killed by a new or updated test |
| **R5-E docs** | Every number in PATCH_NOTES 2026-09-30, GAME_RULES §3, the PROC_CATALOG row, the HERO_KITS entry, the GEN16_TACTICS banner and the experiment README | Compared with R5-A…D | Each matches, or is listed with the correct value |

### R5.2 Results

| ID | Result | Evidence |
|---|---|---|
| R5-A1 | **PASS** | Gatot S2 = turns in all 10 (281/289/297/306; 673×3; 458; 705×2). Ahmose S1 aggregates 134/268/402 = 1/2/3 × 134; A05 423 = 3 × 141; A06 141. All ten are attacker wins, with the defender's 3 units injured. |
| R5-A2 | **PASS** + R5-N1 | Fits: **(5, 4) and (5, 5) only.** First fire on turn 1/2/3 → 135 @ 673 (141 @ 705); turn 6 → 140 @ 705; HEAD (every 4 from 4) → 168 / 176. With first fire on turn 5, the 141st fire lands on turn 705, the final turn. The engine counts final-turn fires (R5-B3). |
| R5-A3 | **PASS** | Defense×Health ratio 3.994·2.087 / 2.817·2.087 = **1.41782**. Corrected turns: A01–A03 474.67 → factor **1.0364**; A05/A06 497.24 → **1.0857**. The 2-of-5 model gives 1.0417 / 1.1111 (HEAD's 2-of-4: 1.0526 / 1.1429). Implied reduction: **87.8 % / 78.9 %** of face value. If copies stacked, 2 Lv1 copies → 696–698 turns and 3 → 719–726 (additive / multiplicative); observed 673 / 673. With the pre-correction panel, A05's factor would be 1.539. Norah: M = 1.0285 / 1.0569 / 1.0890; per-copy reduction additive 2.77 / 2.69 / 2.72 %, multiplicative 2.77 / 2.73 / 2.80 %; at 2.75 %, additive vs multiplicative predict 297.35 / 297.12 and 306.27 / 305.52. Captain card: Atk +117.6, **Def +117.7**, Leth 0, HP 0. |
| R5-A4 | **PASS** + R5-MINOR-3 | A05 in-file = A06 = the `corrections.json` `set` = corpus `panel_pct` (Inf 306.7/299.4/112/108.7; Lan 189.1/171.2/105.3/102.6; MM 189.1/177.2/121.2/118.6). The corpus row lists the correction; REPORT_INDEX and README are updated; `validate_report.py` PASSes. But the PDF's A05 Stat Bonuses image (page 3, xref 45) and `sources/p3_r2` OCR read **189.1 / 181.7**. |
| R5-B1 | **PASS** + R5-N2, R5-N3 | Key: (side, hero, slot) for captain/joiner; `(source_id,)` otherwise. Troop skills and Lynn S3 append before the key is read. T12 and widgets never create active effects. `source_id` is otherwise used only to build SkillDefs, in the catalog report, for packet kill attribution (`:1486`) and in the per-turn proc display (`:1668`). Triggers are counted per SkillDef in `_trigger_count_for_skill`, which never reads active effects. Kills come from each copy's own packets. The merged status carries the newest firing's SkillDef. The only per-copy field `_apply_row_to_mods` reads is `suppress_own_stat_passives`. |
| R5-B2 | **PASS** | Skill 1: **43 passive** (stack; untouched); **3 tracked timed**: Ahmose (every 5 from 5, 2 turns), Gordon (every 2 strikes), Logan (every turn); **8 tracked chance**: Alonso 0.4, Flora 0.5, Greg 0.2 (3 turns), Hector 0.4, Lynn 0.4, Mia 0.5, Molly 0.4, Natalia 0.4; **3 damage-only**: Flint, Renee, Wayne (per-copy packets; untouched). Only Skill 1 can have same-side copies. Suppress scan: **0 rows** in any slot of any tracked skill can be suppressed by the captain's `panel_is_final` flag. |
| R5-B3 | **PASS** | Construct keys: rally captain + 2 joiner Ahmose → one key, 3 source ids. Captain + joiner Flora → one key; Flora S2/S3 separate; the defender's Ahmose and Flora separate; troop keys = source id. Kill-ended battles of **673 turns → [134, 134, 134]**, **705 → [141, 141, 141]**, last pause on turn 705. `api.predict` + `serialize.forecast_to_dict` (Gen15_Rally, own captain Ahmose + 2 Ahmose joiners, n = 8): three Ahmose rows, each with S1 mean 1.875 triggers. |
| R5-B4 | **PASS** | Renee captain alone vs + 2 Renee joiners: companion applications identical (turns 2, 4, 6, …), 30/30 triggers. A mirror Renee on the other side has its own companions. CUR = HEAD. |
| R5-B5 | **PASS** + R5-N3 | 237 battles: 161,743 merges, **135,426 of them cross-copy**; **0 out-of-order, 0 shrinking**; 4,244 delayed-start merges (same-turn Ahmose copies), **0 R4-N1 hazards**. 25,106 "carrier flips" (a merged status switching between a `panel_is_final` captain and a joiner). All are inert per R5-B2. |
| R5-B6 | **PASS** | `qa_engine_semantics.py` 32/32. `qa_r4_merge_edgecases.py`: same profile as Round 4. Every reachable case passes: Lynn S3 still keeps 3 live instances; troop skills are still appended; single-copy consecutive procs of Gisela S2/S3, Flora/Mia/Molly S1 and Reina S2 are exact. The 3 synthetic R4-N1 cases FAIL as before. |
| R5-C1 | **PASS** | 133 timed rows across 33 heroes: **0 DARK, 0 OVER**. Ahmose S1: 31 activations at T = 156 (turns 5 … 155), declared 61 = applied 61. |
| R5-C2 | **PASS** | CUR: **0 failures** in 57 heroes × 3 seeds. Timed 3/3: identical on all 120 turns, triggers [24,24,24] / [60,60,60] / [120,120,120]. Chance 8/8: 0 over-applications, 0 oracle mismatches; uptime 1 → 3 copies e.g. Mia 107 → 120 and Alonso 47 → 94 turns of 120; every live turn's magnitude is one a single copy produces. Passive 43/43: exactly 3 compositions. Damage-only 3/3: untracked. HEAD for contrast: timed 9/9 FAIL (copies stacked) and chance 24/24 FAIL (Greg 153–189 row-turns applied 2–3×, …). Per-copy trigger telemetry (seed 3) is identical HEAD vs CUR for all 10 other affected heroes; Ahmose goes 30 → 24 per 120 turns (cadence only). |
| R5-D1 | **PASS** | `pytest wos_sim` **318 passed / 2 xfailed** (the two `TestT12AnchorGates`). Repo root 856 / 2. Style guard 7. `test_golden_anchors.py -v` 5/5. `backtest` **7/13, VERDICT PASS**, identical to the HEAD snapshot line for line. `regression`: only #15 FAIL (A1:A/8t A2:A/11t A3:A/11t A4:D/27t A5:A/9t), identical to HEAD; #8 PASS with moved numbers (R5-N5). |
| R5-D2 | **PASS** + R5-N4 | **Displayed p_win identical on all 13 anchors and 7 scenarios**; calibration output identical; G12 new silent = [] in both. The simulation moved only where Ahmose is present, all from the cadence change. On RAW_04 / RAW_05, REV_CADENCE restores HEAD and REV_KEY = CUR. The scenarios contain no duplicate of an affected Skill 1, so the key change is a no-op there. RAW_04 sim hold **0.425 → 0.125**, own losses 91.2 → 97.2 %, enemy 84.0 → 69.5 %, rounds 27.1 → 25.2. RAW_05 **0.225 → 0.175**, 93.1 → 96.5 %, 76.9 → 66.5 %, 20.0 → 19.9. Gen15 scenarios: enemy losses 18.6 → 18.7 / 30.1 → 27.1 / 26.9 → 25.0 %, rounds 10.8 → 10.5 / 17.1 → 15.6 / 12.6 → 11.7. Both anchors are real own losses, so the sim moved toward reality; the display (`decisive_disagree`) ignores it. |
| R5-D3 | **PASS** | Details below. |
| R5-E | **Findings** | R5-MINOR-1/2/4 and NOTEs below. Every other number checked matches (table below). |

**R5-D3 in detail** (whole `wos_sim` suite, style guard deselected; the control is green at 311 + 7 deselected + 2 xfailed).

| Mutant | Result | Killed by |
|---|---|---|
| **M_FREQ** (loader frequency back to 4) | **KILLED** | `TestAhmoseLadder20260929::test_fires_every_five_turns_from_turn_five`, the pause test, the cadence table |
| **M_START** (first fire back on turn 4) | **KILLED** | the same 3 |
| **M_KEY** (merge by source id = HEAD) | **KILLED** | exactly `test_duplicate_copies_share_one_status_window` |
| M_ALL (all three reverted) | KILLED | 5 tests |
| M_START4 (start 4, frequency 5 — the other data fit) | KILLED | the same 3 as M_FREQ. The tests pin turn 5 by reading, not by data (R5-N1) |
| M_KEY_NOSIDE | KILLED | the new test + `test_legacy_is_byte_identical` + `test_no_joiners_vs_four_is_an_underdog_not_a_coinflip`. On the real anchors it would flip RAW_05 to 0.75 displayed / 1.0 sim hold, because Gisela and Flora captain both sides |
| M_KEY_NOSLOT | KILLED | `test_legacy_is_byte_identical` + both Ursar S2 tests |
| M_TRIG_ONCE (only the first copy fires) | KILLED | `test_every_copy_still_logs_its_own_triggers` + `test_all_troop_attack_chance_rolls_independently_per_attack` |
| M_NODELAY (DT window starts on the pause turn, not +1) | **survives** | nothing (R5-N7) |

`test_refresh_window_sweep.py` runs the probe in a subprocess, so in-process mutants cannot reach it. It is not counted as a killer.

**R5-E in detail** (✓ = matches my reproduction).
- PATCH_NOTES.md:
  - `:7` 10 Type-1 reports registered ✓ (253 corpus rows, +10).
  - `:11` every 5 from turn 5 (was every 4 from 4) ✓; 673 → 134, 705 → 141 ✓ (phase: R5-N1); 50 % → 40 % ✓ ("measured": R5-N8).
  - `:12` 673/673/673 ✓; Lv2 + 2×Lv1 = Lv2 = 705 ✓; "134 per copy" is inferred (R5-N8); key = (side, hero, slot) ✓; telemetry unchanged ✓ (R5-C2); passives stack ✓; troop/T12/Lynn S3 unchanged ✓.
  - `:13` Lv1 1.036 / 1.042, Lv2 1.086 / 1.111, 88 % / 79 % ✓; level-5 gap ✓.
  - `:14` tests as described ✓.
  - `:16` 318 / 2 ✓, 7/13 ✓, PASS ✓, displayed p_win identical ✓, composition identical ✓, regression line ✓. The simulation moves and the #8 move are unmentioned (R5-N4, R5-N5).
  - `:20` 281/289/297/306 ✓; no-stack 289 ✓; ≈2.75 % ✓; not separable ✓; "panels identical" (R5-N10).
  - `:24` A05 values ✓; factor equal to A06's ✓.
  - `:28` +117.6 Atk ✓, Def is +117.7 (R5-N9); "Flora ×2 … timed buff, untested" (R5-MINOR-2).
- GAME_RULES.md `:86-90`: all numbers ✓; "timed/proc … MEASURED" overclaims for proc skills (R5-MINOR-2).
- PROC_CATALOG.md `:141` ✓ (phase: R5-N1).
- HERO_KITS.md `:131-137`: tooltips ✓ (= SKILLS.csv); Gen-4 Infantry ✓; factors ✓; Def +117.7 (R5-N9).
- GEN16_TACTICS.md `:3`: see R5-MINOR-1 and R5-MINOR-2.

### R5.3 Findings

#### R5-MINOR-1 — the displayed win % still stacks duplicate timed and chance joiners; the engine no longer does

- **Where:** `wos_sim/predictor/winprob.py:107-163` (`_joiner_mults`, which loops over every joiner SkillDef at `:113`). It feeds `effective_ratio` (`:177-180`, the hybrid rule's strength index) and the call-stability sweep (`api.py:105`).
- **What:** the fold multiplies every joiner copy's rows into the side's "tough" / "off" multipliers. So 2–4 copies of Ahmose, Gordon, Logan, Alonso, Flora, Greg, Hector, Lynn, Mia, Molly or Natalia still count 2–4 times in the displayed number. The engine now gives them one status.
- **Measured** (Gen15_Rally, own garrison joiners varied, n = 40, seed 4471; CUR vs CUR with the fold counting each tracked non-passive hero skill once per side):

  | Own garrison joiners | Displayed now | Fold matched to engine | Engine enemy losses (now / old per-copy key) |
  |---|---|---|---|
  | 4×Ahmose | 0.500 (r_own 1.139) | 0.250 (0.957) | 19.6 % / 21.1 % |
  | 4×Flora | 0.4265 | 0.250 | 22.2 % / 65.2 % |
  | 4×Molly, 4×Hector | 0.4265 | 0.250 | 25.8 % / 35.2 % |
  | 2×Flora + 2×Nora | 0.397 | 0.309 | 32.8 % / 44.9 % |
  | 2×Ahmose + 2×Nora | 0.4265 | 0.338 | 26.0 % / 28.1 % |

- **Why it matters:**
  - The fold exists because "the sim is proven blind to joiners for the winner", and its own comments say it mirrors the engine. For these lineups the joiner-driven part of the displayed number is now the only part still assuming stacking.
  - Before this change both layers stacked. The change created the divergence, although no displayed number moved (no anchor or scenario has such duplicates).
  - The tactics banner's "Ahmose ×N is worth Ahmose ×1 (the engine now models this)" is true for the engine only. The app still shows 4×Ahmose 25 points above 1×Ahmose here.
  - Precedent: R4-MINOR-2 (display text vs the simulation) was graded MINOR.
- **Reproduce:** `py d_attribution.py CUR|FOLD_DEDUP|REV_KEY <out>`; `py d_attribution_mixed.py …`.
- **Correct:** in `_joiner_mults`, count a tracked, non-passive hero skill once per (side, hero, slot). For chance skills, the closer fold is union coverage. Ship it in its own commit with G12. Alternatively, state the gap in PATCH_NOTES and in the tactics banner.

#### R5-MINOR-2 — the change reaches 11 heroes, 8 of them chance skills that were never measured; the docs describe an Ahmose / timed-skill rule

- **Where:**
  - `PATCH_NOTES.md:12` ("Duplicate copies of a timed skill share ONE status");
  - `GAME_RULES.md:86-89` ("**Timed same-skill copies do NOT stack (MEASURED …)**: duplicate copies of a timed/proc skill put ONE status on the troops");
  - `docs/GEN16_TACTICS.md:3` ("Flora ×2 is suspect for the same reason (untested)");
  - `PATCH_NOTES.md:28` ("Flora ×2 … (timed buff), untested").
- **What:**
  - `_status_key` applies to every tracked captain/joiner hero skill. Only Skill 1 can repeat on a side, so the behaviour changes for exactly these Skill-1s (R5-B2, R5-C2):
    - timed: Ahmose, Gordon, Logan;
    - chance: Alonso, Flora, Greg, Hector, Lynn, Mia, Molly, Natalia.
  - For the chance skills the new semantics are "union of the copies' windows, one magnitude". That is an extrapolation: the ladder measured one fixed-cadence skill, whose copies all fire on the same turns.
  - GAME_RULES, the rules source of truth, now records "timed/proc" as MEASURED.
  - Flora S1 is a 50 % chance proc, not a timed buff. The engine already de-stacks Flora ×2, so the question is no longer untested for the engine; it is unverified against the game.
  - The engine effect is large, e.g. 4×Flora enemy losses 65.2 % → 22.2 % (R5-MINOR-1 table). The tactics tables built with Flora ×2 / ×4, Molly or Ahmose duplicates were computed with stacking. That is not only §9: see `:20`, `:23`, `:203`, `:276`, `:312-342`, `:376`, `:419`, `:757`, `:777`.
- **Correct:**
  - List the 11 heroes in PATCH_NOTES.
  - In GAME_RULES, split the rule: MEASURED for a fixed-cadence timed skill (Ahmose S1); EXTRAPOLATED / UNMEASURED for chance skills.
  - Widen the tactics banner to every table that uses duplicate joiners of those heroes.
  - A Gatot-clock ladder with 1/2/3 Flora or Molly joiners on the loser side would settle the chance case: shared status gives union uptime, stacking gives additive magnitude.

#### R5-MINOR-3 — A05's correction rests on a screenshot that is not archived; the archived source still shows the old panel

- **Where:** the `Norah_Ahmose_2026-09-29/` README (`Review notes`), `OCR_AUDIT.txt`, and the `_corpus/corrections.json` A05 entry.
- **What:**
  - `sources/Norah_AhmoseTests.pdf`, page 3 report 2 (A05: 22:46:39, "3x Ahmose, of which 1 Lvl 2"), embeds a Stat Bonuses image (xref 45) reading Infantry **+189.1 % / +181.7 %** and the rest of A04's panel. `sources/p3_r2.txt` OCR reads the same.
  - It is a different JPEG from A04's own panel (the A05 slot's xref 45 is 370×569; A04's xref 42 is 327×525), so the PDF does not simply re-use A04's image. It carries a separate capture with the control's numbers.
  - The corrected values (= A06's) come only from Martin's re-check of a screenshot that is not in `sources/`.
  - The README line "All five panels were visually checked; no values were copied over to erase a difference" is now contradicted: A05's panel was replaced with A06's values.
- **Physics supports the correction:**
  - A05 = A06 = 705 turns with the same captain.
  - With the old panel, A05's factor would be 1.539, which A02 and A03 (copies add nothing) rule out.
  - The OCR-anomaly rule was followed.
  - This is a provenance gap in a canonical Type-1 corpus row, not a data error.
- **Correct:**
  - Archive the re-checked screenshot (e.g. `sources/p3_r2_stat_bonuses_recheck.png`) and cite it in `verified_by`.
  - State in OCR_AUDIT and README that the PDF's A05 stat-panel image is a mis-pasted capture.
  - Fix the README sentence.

#### R5-MINOR-4 — the new test class sits after the `__main__` guard (a repeat of Round 3b-4)

- **Where:** `test_pvp_turn_engine.py:1885-1886` (`if __name__ == "__main__": unittest.main()`) and `:1889` (`class TestAhmoseLadder20260929`). At HEAD the guard was the last statement.
- **Reproduce:**
  - `PYTHONPATH=<repo> py wos_sim/predictor/tests/test_pvp_turn_engine.py -k Ladder` → "Ran 0 tests".
  - `py -m unittest wos_sim.predictor.tests.test_pvp_turn_engine -k Ahmose` → 3 tests.
  - pytest is unaffected, so the gate still runs them.
- **Correct:** move the class above the guard.

#### Round 5 NOTEs

- **R5-N1 — The first-fire turn is inferred from the tooltip, not measured.**
  - The counts fix the period (5) but fit a first fire on turn 4 or on turn 5 equally.
  - Turn 5 ("four attacks then a pause") is the natural reading, and the tests pin it (M_START4 killed).
  - It requires the 141st fire, on turn 705, to count on the final turn. The engine does count it (R5-B3).
  - PATCH_NOTES and PROC_CATALOG present "turns 5, 10, 15" as MEASURED. Suggested wording: "period measured; phase from the tooltip".
- **R5-N2 — Stale comment:** `pvp_turn_engine.py:660-661` says Ahmose S1 "fires every 4 turns for 2" (now every 5). It also calls Ahmose S1 "the only delayed-start skill", but Renee's companions are delayed-start too (R4-N1).
- **R5-N3 — Latent: the merged status carries the newest-firing copy's SkillDef.**
  - Inert today:
    - every copy carries the same level-5 rows (no skill levels exist);
    - the one per-copy field that `_apply_row_to_mods` reads (`suppress_own_stat_passives`) touches 0 tracked rows;
    - 25,106 carrier flips were observed in R5-B5, all without effect.
  - If per-copy skill levels arrive, "last fire wins" would give Lv1 joiner rows for A05's Lv2 captain. The ladder says Lv2 captain + Lv1 joiners = Lv2 alone. The merge would then need the strongest copy, or captain priority.
- **R5-N4 — Simulation moves are unrecorded.** RAW_04 sim hold 0.425 → 0.125 and RAW_05 0.225 → 0.175, with the loss and round shifts in R5-D2, all from the cadence. `golden_baseline.json`'s RAW_05 note still quotes "0.85 -> 0.23". Its conclusion (the sim-level call is correct) holds more strongly now. Worth one line in PATCH_NOTES.
- **R5-N5 — Regression #8's numbers moved +49 %, still PASS.**
  - Legacy `pvp_engine` on report_004: det 121,102 → 180,175, mc 123,120 → 183,450.
  - The cause is the loader normalization flowing into `assemble.expected_amount`: Ahmose S1 EV −0.35 → −0.28 Infantry and −0.15 → −0.12 Lancer/Marksman; defender board DT −0.856 → −0.786.
  - This is supporting evidence. The workbook's own EV column already says −0.28 / −0.12 = per-proc × 2/5, so the workbook's amount encoded a 5-turn cycle all along and only its frequency column said 4.
  - Neither the move nor this evidence is in PATCH_NOTES.
- **R5-N6 — Other stale "every 4" encodings, none of them wired to the app:**
  - `wos_sim/formula_research/hero_roster.py:32-34`: `attacks(4)`, research kit. The Type-1 router accepts only Seo-yoon / Vulcanus / Gatot and no joiners.
  - `ENGINE_REBUILD/QA_REPORT.md:283`: historical.
  - `ENGINE_REBUILD/SKILL_SOURCE_AUDIT.md:97`: generated. Regenerating gives "every 5 turns, for 2 turns", still a token mismatch vs the wiki's "once every four times", as at HEAD.
- **R5-N7 — Test coverage is thin beyond Ahmose.**
  - M_KEY is killed by one direct-call unit test only.
  - Nothing pins the chance-copy union semantics (8 heroes) or an end-to-end "1 copy = 3 copies" simulation.
  - The delayed DT window (turns 6–7) is unpinned: M_NODELAY survives the suite, although the test is named `…_delays_defense_window`. This gap existed at HEAD.
  - Suggest a pytest wrapper of `c_copies_sweep.py` restricted to the 11 heroes, plus an assertion on the Ahmose window turns.
- **R5-N8 — Wording:**
  - "each copy still logged its own triggers (134 per copy)": the reports show aggregates only (268 = 2×134, 402 = 3×134, 423 = 3×141), and the README says per-copy counters are unknown.
  - "Uptime … the measured 40 %": the cadence is measured; the 2-turn duration comes from the tooltip.
  - "2-turn shield": the skill is a damage-taken reduction, not a shield.
- **R5-N9 — Small number:**
  - Defense +117.7 (299.4 − 181.7), not +117.6, in PATCH_NOTES `:28` and HERO_KITS `:137`.
  - "no exclusive gear" (HERO_KITS) is inferred from Leth/HP = 0; the source record does not state it.
- **R5-N10 — "panels identical" (Norah) holds for the Infantry rows that fight.** The Lancer rows differ between N01 (12.2 / 2.2) and N02–N04 (68.2 / 58.2, Norah's captain card). This does not matter, because only Infantry fights.
- **R5-N11 — The corpus rebuild also dropped `legacy_class_inferred` on `exp3a_lancer`.** This correctly catches up with `102ae8c` (2026-07-28), which cleaned the source file's class field. It is unrelated to this change; mention it in the commit message.
- **R5-N12 — Commit hygiene:**
  - The untracked `prototype/formula_reference.html` (2026-09-05) is unrelated; keep it out of this commit.
  - Commit the engine and its tests separately from the data, corpus and docs.
  - The public testing instance runs its own clone, so pull after committing.
- **R5-N13 — QA incident and a tooling trap.**
  - `py -m wos_sim.skill_source_audit` without `--output` rewrites the tracked `ENGINE_REBUILD/SKILL_SOURCE_AUDIT.md` (`DEFAULT_REPORT`, `skill_source_audit.py:24/273`). My run did that at 01:28. I restored the file at once with `git checkout HEAD --`: its content equals HEAD and git shows it unmodified. Its line endings were re-written as CRLF by `core.autocrlf`.
  - A relative output path also put three `attrmix_*.json` files in the repo root for under a minute; they were moved to the scratchpad.
  - The fingerprint is unchanged start to end. Future rounds should always pass `--output` to the audit.

### R5.4 Status of earlier findings touched by this change

| Finding | Status | Evidence |
|---|---|---|
| R4-N1 (delayed-start `max(start)`) | **Still latent, still unreachable** | 0 hazards in 4,244 delayed-start merges, including the new cross-copy ones (R5-B5). A 5-turn cadence with a 2-turn window keeps a larger gap than 4/2 did. The comment is stale (R5-N2). |
| R4-MINOR-2 (display says "the simulation's own margin") | Open, unchanged | RAW_04 / RAW_05 are still `decisive_disagree` at 0.976 / 0.991, now with sim hold 0.125 / 0.175. |
| R4-N5 (sweep as a test) | Resolved at HEAD | `test_refresh_window_sweep.py`. It is captain-only, so it does not cover copies (R5-N7). |

### R5.5 Kit

`bash qa_r5/run_all_r5.sh` re-runs every check above. It writes only under `qa_r5/`. PRE is a `git archive HEAD` snapshot (`qa_r5/head/`) or an in-process patch.

Scripts:
- `a_analysis.py`
- `b_classify.py`, `b_endtoend.py`, `b_endtoend2.py`, `b_renee.py`, `b_reachability.py`, `b_affected_rows.py`
- `c_copies_sweep.py`
- `run_suites_r5.sh`
- `d_golden.py` + `d_cmp_golden.py`
- `d_attribution.py`, `d_attribution_mixed.py`
- `d_r004_legacy.py`
- `d_mutation.py` (driven by `run_mutation_r5.sh`), `d_mutation_extra.py`
- `fingerprint.sh`

Reused:
- `qa/qa_engine_semantics.py`
- `qa/r4/qa_r4_merge_edgecases.py`
- the in-repo `scripts/refresh_window_sweep.py`

---

`FIX REVIEW: APPROVED WITH NOTES`
