# Patch notes

Newest first. Engine changes carry their gate results (`py -m wos_sim.backtest` = G12, `py -m pytest wos_sim`, `py -m wos_sim.regression`).

## 2026-10-01 (later) — Displayed win%: a decisive disagreement between the strength index and the simulation is no longer a confident call

**Display layer only (`winprob.hybrid_win_prob_ex`, decisive-disagree branch); the engine is unchanged.** This is option (b) from `ENGINE_HANDOFF_refresh_window.md`, the follow-up Martin asked for when the 2026-09-28 refresh-window fix turned RAW_05 into a 0.991 unflagged miss.

**What was wrong.** When the joiner-folded strength index and the turn engine disagree decisively, the display blended from the near-even value toward the strength sigmoid with weight max(edge distance, joiner share). Two defects: (1) the near-even value's sign guard pins it at exactly 0.5 whenever the kernel sweep (which uses the same multipliers as the index) sides with the index against the engine, so ANY weight crossed to the index's side; (2) the edge-distance term let a TROOP-driven disagreement drift all the way to the sigmoid, trusting a static index over the simulation that had actually seen the troops. The only two real decisive disagreements on record are RAW_04 (engine 0.20, index says own wins, real loss) and RAW_05 (engine 0.25, index 1.33×, real loss): the engine was right in both, the display read 0.976 and 0.991.

**What changed.** The blend weight is the joiner share alone (the part of the gap the engine is blind to; still measured on the 0-vs-4 fixture, where the engine calls own the winner at 1.00). A troop-driven disagreement stays at the near-even value. The branch's coin-flip badge now follows the number: a value inside the near-even display range (0.5 ± DAMP/2 = 0.25–0.75, the only values the near-even branch can produce) is flagged; a value beyond it (the 0-vs-4 override) stays directional. Monotone in own strength (flat until the engine's own flip lifts it, so the previously tolerated 0.05 dip at that boundary is gone), continuous at the band edge, no new constant. The two agreeing branches are untouched; RAW_03 stays 0.000.

| Battle | Real (own) | Before | After |
|---|---|---|---|
| RAW_04 | loss | 0.546 unflagged (0.976 before the fold) | 0.532 flagged coin flip |
| RAW_05 | loss | 0.742 unflagged (0.991 before the fold) | 0.511 flagged coin flip |
| Scenario_1, 0 vs 4 joiners | — | 0.162 directional | 0.162 directional (unchanged) |

**Also designed (no code):** `wos_sim/formula_research/EXPERIMENT_GATOT_SHIELD.md`, the pre-registered Gatot shield ladder (item 3): vary the number of T6 Infantry killers against minimart's Gatot-led T1 Infantry to decide whether the shield is a subtractive per-turn budget or a multiplier and whether dealers pool linearly or as √N; frozen prediction table and decision rule; the engine's +30 % Defense proxy for Gatot S2 is unchanged until the ladder is fought.

**Gates.** `py -m pytest wos_sim` 318 passed / 2 xfailed before the new test file; `test_winprob_disagree.py` adds 4 (RAW_04/RAW_05 hedged and flagged; the 0-vs-4 override kept; badge rule exact on every disagree anchor). G12 winner lock 7/13 (baseline 7), VERDICT PASS; `golden_baseline.json::silent_miss_baseline` shrinks to `[RAW_03]` (RAW_04 and RAW_05 are flagged now, and the ratchet forbids un-flagging them). Regression only the pre-existing A1–A4 line. 22-battle calibration: calls 16/22 unchanged, raw Brier 0.2002 → 0.1863, LOO 0.2177 unchanged, the only move above 0.05 is RAW_05.

## 2026-10-01 — Displayed win%: duplicate timed/chance joiner copies count once; Damage-Dealt joiners now move the number

**Display layer only (`wos_sim/predictor/winprob.py`); the engine is unchanged.** Two fixes to the joiner fold behind the displayed win% (the effective-strength index that feeds the near-even / decisive branches and the call-stability sweep):

- **Duplicate copies of one joiner skill are folded by the measured rule.** Copies are grouped by (side, hero, skill slot). Passive stat rows stack per copy, (1+x)^k − 1 (Wu Ming 2026-09-11, Norah 2026-09-29). Timed and chance rows put ONE status on the troops however many copies fire (Ahmose 2026-09-29: 1/2/3 copies = 673 turns; Flora 2026-09-30), so they fold as per-proc amount × duty cycle × union uptime 1 − (1−p)^k. Before, every copy multiplied separately (two Renee copies read as ×4 Lancer damage; now ×2).
- **Damage Dealt rows fold into offence** the way Damage Taken folds into toughness (+25% dealt ≈ ×1.25 offence). Before, the fold ignored every Damage-Dealt joiner Skill 1 (Jessie, Reina, Aisling, half of Nora; Gen-16 QA gate Round 3 note / Round 5 R5-MINOR-1), so those joiners never moved the displayed number. Timed rows are credited at the loader's expected value (Renee S1: +200% for 1 turn every 2 turns = +100%).

**What moved (22-battle calibration, `calibrate_winprob.py`, run to scratch):** calls unchanged 16/22; raw displayed-win% Brier 0.2179 → 0.2002 (better); calibrated leave-one-out 0.2177 unchanged. `winprob_calibration.json` was NOT regenerated: its `brier_old_heuristic` is the 2026-07-28 snapshot and a fresh fit would leave the calibrated LOO worse than the raw heuristic. Seven displayed numbers changed:

| Battle | Real outcome (own) | Before | After | Branch after |
|---|---|---|---|---|
| T12_01 | win | 0.750 | 0.691 | near-even (flagged) |
| RAW_02 | win | 0.691 | 0.750 | near-even (flagged) |
| RAW_03 | win (defender) | 0.368 flagged | **0.000** | decisive-agree |
| RAW_04 | loss | 0.976 | 0.546 | decisive-disagree |
| RAW_05 | loss | 0.991 | 0.742 | decisive-disagree |
| RAW_07 | win | 0.500 | 0.368 | near-even (flagged) |
| RAW_08 | win | 0.632 | 0.721 | decisive-agree |

**RAW_03, stated plainly.** The attacker brought three Jessie copies (Damage Dealt +25% each → ×1.95 offence). With those credited, the strength index puts the attacker decisively ahead, and the simulation is unanimous that the defender loses (call-stability 0.0), so the display no longer hedges: 0.000 for a battle the defender really won. The old 0.368 was an accident of ignoring Jessie, not a judgement. This is the known garrison structural gap (large defenders under-credited); RAW_03 was already listed in `golden_baseline.json::silent_miss_baseline` (note updated). RAW_04 and RAW_05 (real losses the simulation calls correctly) are much less confidently wrong but still on the wrong side; the decisive-disagree rework below addresses them.

**Gates.** `py -m pytest wos_sim` 318 passed / 2 xfailed; G12 winner lock 7/13 (baseline 7), VERDICT PASS, no new silent miss; regression only the pre-existing A1–A4 line.

## 2026-09-30 (evening) — every-N-turn skills fire first at turn N

**Engine.** A hero skill described as "every N turns" now fires first at the END of its first cycle (turn N) and then every N turns. Before, 15 such skills fired on turn 1 (Vulcanus S3, Bradley S3, Hank S3, Flora S3, Hendrik S2/S3, Aisling S2/S3, Ursar S2, Gordon S2/S3, Lloyd S2, Jeronimo S3, Sonya S3, Wayne S1, Renee S1); only Ahmose S1 (turn 5) and Cara S3 (turn 2) had explicit starts. Evidence: Vulcanus S3 fires on turns 3, 6, 9 (the Type-1 law's clock, `troop-passives.md`), and Ahmose S1 on 5, 10 (673 turns → 134 fires; a turn-1 start would give 135). Uptime is unchanged; the first window moves later and trigger counts drop by one per battle. Implemented in `_make_hero_skill` (`start_turn = max(explicit, N)` for turn-cadence skills); per-strike, per-attack and chance skills are untouched. Tests: cadence table (Vulcanus S3 → 3, 6, 9 …), Ursar S2 window tests (nothing on turn 1; Lethality 2–3 and 4–5, Defense on 2 and 4), the no-Marksmen captain-trigger test moved to turn 3.

**Gates.** `py -m pytest wos_sim` 318 passed / 2 xfailed; G12 winner lock 7/13 (baseline 7), VERDICT PASS, every displayed p_win identical; composition anchors identical; regression only the pre-existing A1–A4 line (A1 8 → 9 turns); 22-battle calibration unchanged (calls 16/22, Brier 0.2179 / LOO 0.2177, no p_win move > 0.05).

## 2026-09-30 — Ahmose Viper Formation: 5-turn cycle, duplicate copies share one status; Norah ladder; A05 record corrected

Source: Martin's 2026-09-29 Gatot-clock ladders (`wos_sim/data/experiments/Norah_Ahmose_2026-09-29`, 10 Type-1 reports ingested by Codex, registered in the corpus).

### Engine: Ahmose S1 (owner-approved 2026-09-30)

- **Cadence every 5 turns, first fire on turn 5** (was every 4 from turn 4). "Pauses the attack once every four times" = four attacks then a pause, and the skill fires on the pause: 673 turns → 134 triggers, 705 → 141. `loader._normalize_skill_effect` sets the row's frequency to 5 (the workbook says 4); `_hero_skill_start_turn` returns 5. Uptime of the 2-turn shield drops from 50 % to the measured 40 %.
- **Duplicate copies of a timed skill share ONE status.** 1, 2 and 3 Ahmose copies all gave 673 turns; a Lv2 captain plus two Lv1 joiners gave the same 705 as the Lv2 captain alone; the report's aggregate counter scaled with the copies (134 → 268 → 402, i.e. 134 per copy). `_add_active_effect` now merges active windows by `_status_key` = (side, hero, slot) for captain/joiner hero skills instead of the per-copy source id, so the second and third copies refresh the same status instead of multiplying with it. Per-copy trigger telemetry is unchanged. Scope: the rule reaches every hero whose Skill 1 is timed or chance-based — measured on Ahmose; Gordon and Logan (timed) follow the same logic, and Alonso, Flora, Greg, Hector, Lynn, Mia, Molly and Natalia (chance-based) are covered by extension, unmeasured (a Flora ×2 ladder would settle them). Passive rows are untouched and still stack (Norah, Wu Ming, Reina S1). Troop, T12 and Lynn S3 (self-stacking whitelist) unchanged. Simulation-level side effect on the golden anchors: RAW_04 and RAW_05 own win rates move 0.425 → 0.125 and 0.225 → 0.175, toward the real results; no displayed number moved. Follow-up: the win-% display (`winprob._joiner_mults`) still folds every duplicate joiner copy, so display and engine now disagree for duplicate timed/chance joiners (QA Round 5 R5-MINOR-1) — owner decision pending.
- Measured skill factors after the stage-6 Defense×Health correction: Lv1 1.036 (2-of-5 cycle model 1.042), Lv2 1.086 (model 1.111) — the reduction lands at roughly 88 % / 79 % of face value; the engine still applies the level-5 value (no skill-level concept; known gap).
- Tests: `TestAhmoseLadder20260929` (fires on 5/10/15…, 134 in 673 and 141 in 705; three copies = one status; three copies = three trigger counters), `test_ahmose_skill_1_pauses_infantry_and_delays_defense_window` and the cadence table updated to the 5-turn cycle.

**Gates.** `py -m pytest wos_sim` 318 passed / 2 xfailed; G12 winner lock 7/13 (baseline 7), VERDICT PASS, every displayed p_win identical to the previous run; composition anchors identical; regression only the pre-existing A1–A4 line.

### Norah ladder (no code change)

281 / 289 / 297 / 306 turns for 0 / 1 / 2 / 3 Lv1 copies, panels identical. Copies STACK (no-stack would read 289 for all three); each copy delivers ≈2.75 % against a nominal 3 %. Additive vs multiplicative is not separable at this level (predictions within one turn); the engine's multiplicative rule (Wu Ming ladder, 2026-09-11) stands.

### Data: A05 record corrected

A05's defender Stat Bonuses panel had been ingested with the A04 control's values (Infantry 189.1/181.7). Martin re-checked the source screenshot: the A05 panel is identical to A06's (306.7/299.4/112/108.7), as expected for the same captain with only joiners changed. Corrected in-file and registered in `_corpus/corrections.json`; corpus rebuilt. With the right panel A05's skill factor is exactly A06's.

### Flora ladder, killer side (G01–G04, 2026-09-30 evening) — chance-based copies confirmed one-status

Garrison of 30 T6 Infantry with Gatot + 0/1/2/3 Flora Lv1 flags versus minimart's single T1 Infantry with Gatot (the victim): 52 / 44 / 41 / 39 turns, Flora procs 0 / 22 / 46 / 59. Each copy rolls independently at ≈0.50 per turn and the report counter is the sum over copies. The extra damage per turn grows with the number of turns that have at least one proc, not with the number of procs: relative to one copy it is 1.48× (two copies) and 1.83× (three), where one shared status predicts 1.6× / 1.8×, additive stacking 2.2× / 3.0× and multiplicative 2.3× / 3.2×. Fitting the victim's Gatot shield from rung 1 (it absorbs ≈72 % of each turn's gross damage, which is why a 10 % proc moves the clock by 18 %), the one-status rule predicts 40.2 and 39.4 turns for rungs 2 and 3 against 41 and 39 observed; the stacking rules predict 33–37. This measures what the 2026-09-30 engine change had only extended by analogy: duplicate chance-based copies share one status. No further code change; `GAME_RULES.md` §3 upgraded from "by extension" to measured. Earlier that day the F01–F04 ladder had Flora on the garrison while the attacker took zero losses, so its unchanged turn counts were by construction and carried no stacking information (documented in `docs/HERO_KITS.md`).

### Also learned

Ahmose's hero card as captain added +117.6 Attack / +117.7 Defense and nothing to Lethality/Health — consistent with the GEN_STAT Lethality/Health column being the exclusive gear's stat (absent without the gear). Tactics report consequences: Ahmose ×N is worth Ahmose ×1; Flora ×2 is suspect for the same reason (timed buff), untested.

## 2026-09-28 — Gen-16 heroes + engine refresh-window fix

### Engine: skills that repeat now repeat (refresh-window fix)

**Bug.** A skill described as "every N turns, X for N turns" re-fires exactly as its previous effect window ends. `wos_sim/pvp_turn_engine.py::_add_active_effect` merged the two windows but kept the FIRST firing's start turn; each row's expiry was then counted from that original start, so from the second window on **nothing was applied while the skill kept logging triggers and the UI kept showing the proc**. Skills fully dark after their first window: Ursar S2, Vulcanus S3, Rufus S2, Dominic S2, Elif S3, Ahmose S3, Logan S1. Partly dark: Rufus S3, Greg S1/S2, Alonso S1/S2, Flora S1, Gisela S2/S3, Hector S1, Lloyd S3, Lynn S1, Magnus S2, Mia S1/S2/S3, Molly S1, Natalia S1, Philly S3, Reina S2 — 70 timed rows across 26 skills in the standard sweep (T6 troops). With T10+ troops, whose Volley extra attacks add per-strike re-fires, Ligeia S2, Ligeia S3 and Xura S2 were also partly dark: 73 rows across 29 skills. Found by the Gen-16 QA gate (`docs/GEN16_QA_GATE.md` MAJOR-1).

**Fix (owner decision, Martin, 2026-09-28: "the pattern should always repeat itself rather than stop").** The merged window is re-anchored on the newest firing (`max(existing.starts_at, effect.starts_at)`), so every row's duration restarts on each re-fire. Verified with the catalog-wide probe `py scripts/refresh_window_sweep.py "E:/WOS/Battle Simulator"`: 133 timed rows across all 57 heroes applied exactly on the union of their windows, 0 dark, 0 applied outside a window. Real-data support: the Lab Rat Ursar report (139 S2 triggers vs 138 predicted by the every-2-turns cadence) and the stage-6 law's continuous Vulcanus S3 fold.

**What users will see.** Skills with these patterns are stronger than before, as their descriptions say. An Ursar-led rally's losses read about 3.6 points lower and battles 1.5–2.2 rounds shorter than before; Vulcanus S3's −60 % Defense shred now applies every turn instead of 3 of 218. Six of the 13 golden anchors resolve 25–30 % faster; the others change between −22 % and +3 %. The A1–A4 duration error grows from ≈7.1 to ≈10.4 turns, and some magnitudes drift (T12_04 simulation hold 0.95 → 0.65; RAW_02 own losses 22 → 35 %). `rate=168` was calibrated while these skills were dark; nothing was re-tuned, per the no-fudge rule.

**Gates.** G12 winner lock 7/13 (baseline 7, no locked battle regressed); composition-magnitude anchors byte-identical; regression only the pre-existing "turn engine ranks anchors A1-A4" line. Simulation-level winners improve to 9/13 (RAW_04 and RAW_05 now called correctly by the sim).

**Accepted consequence — RAW_05 display miss (recorded, not hidden).** The win-% display (`winprob.py` `decisive_disagree` branch) overrides a simulation it disagrees with when the paper-strength estimate is decisive. With the sim now correctly calling RAW_05 a loss, that override turns the displayed number from 0.675 (flagged coin-flip) into 0.991 (unflagged). RAW_05 is therefore added to `golden_baseline.json::silent_miss_baseline` with a note naming the display branch as the cause. Displayed-win% Brier on the 22-battle set moves from 0.1817 to ≈0.218 (measured post-fix). The branch's note text also misattributes the number ("win% = the simulation's own margin" while it is the strength-estimate override; `winprob_calibrated.py`). **Follow-up recommended:** rework the display branch so a stable simulation disagreement can never produce a confident unflagged call (option (b) in `ENGINE_HANDOFF_refresh_window.md`), fix that note, then remove the RAW_05 baseline entry. **Owner acceptance of the RAW_05 baseline entry is to be confirmed explicitly** (the engine-change checklist has no owner-exception clause). QA review of the fix: `docs/GEN16_QA_GATE.md` Round 4 — APPROVED WITH NOTES.

**Tests.** `test_same_skill_duration_reproc_refreshes_instead_of_stacking` now asserts the turn after a re-proc is live; `TestGen16EngineSemantics::test_ursar_skill2_turns_3_and_4_stay_live_after_refresh` (formerly an expectedFailure tripwire); `test_modifier_stacking.py` uses `_cliff_scenario()` (rally Lancer lead Dominic → Estrella) because Dominic S2's per-strike +25 % target damage taken is now live every turn and lifted the legacy fixture off its −100 % immunity floor.

### Gate tooling: the silent-miss detector was blind

`wos_sim/eval_reports.py` flagged a wrong call as "honest" whenever the engine note contained "near-even"; since `41a17ea` the directional note ends "… this battle is not near-even", so every miss counted as flagged and G12 could never fail on a silent miss. Fixed to read `Forecast.near_even` / `Forecast.confidence == "coin_flip"`; guarded by `test_golden_anchors.py::TestSilentMissDetector`. Commit separately from the engine fix.

### Heroes: Generation 16 — Seigel (Infantry), Ursar (Lancer), Aisling (Marksman)

Added end to end without workbook edits, following the Gen-15 pattern: `wos_sim/data/hero_generations.json`, `wos_sim/hero_stats.py` `GEN_STAT[16] = (21.317, 5.325)` (wiki Expedition Attack/Defense 2131.70 % and exclusive-gear Expedition Lethality/Health 532.50 %, the mapping Gen-15's panel confirmed; PROVISIONAL until a Gen-16 stat panel is captured), `wos_sim/loader.py` `_SUPPLEMENTAL_HEROES` + 35 `_SUPPLEMENTAL_SKILL_ROWS` (wiki-verbatim comments; Ursar S2 cadence every 2 turns corroborated by the Lab Rat report), portraits + skill icons + manifest + image blocklist, `prototype/index.html` `ROSTER` / `HERO_GEN_STAT` (generation picker offers Gen 16), display cache and `widget_effects.js` (new generator `scripts/build_widget_effects.py`), data scripts version-tagged `?v=20260928`. Wiki typo "Rock Strom" shown as "Rock Storm". Repeatable recipe: `TOOLS.md` § "Add a new hero generation". QA gate PASSED (`docs/GEN16_QA_GATE.md`), audit SEAMLESS WITH NOTES (`docs/GEN16_AUDIT.md`), tactics `docs/GEN16_TACTICS.md`.

### Rules doc

`GAME_RULES.md` §3: duplicate joiners stack, but same-skill Damage-Taken reductions compose multiplicatively (measured 2026-09-11, Wu Ming ladder); Damage-Dealt increases multiplicative by symmetry only (unmeasured). The earlier "additively" wording pre-dated the measurement.
