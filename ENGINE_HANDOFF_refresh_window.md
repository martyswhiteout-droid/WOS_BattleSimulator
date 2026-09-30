# Engine handoff — refresh-window bug in `_add_active_effect` (found 2026-09-28) — **FIXED 2026-09-28 (owner decision)**

**Status:** APPLIED. Martin decided on 2026-09-28 that the repeating interpretation is the correct one ("the pattern should **Option (b) DONE 2026-10-01:** the decisive-disagree branch blends by the joiner share alone and its badge follows the number; RAW_04 0.532 / RAW_05 0.511 are flagged coin flips and `silent_miss_baseline` is back to `[RAW_03]` (PATCH_NOTES.md 2026-10-01 (later); `test_winprob_disagree.py`).
always repeat itself rather than stop") and the one-line fix in §2 is in `wos_sim/pvp_turn_engine.py`. Catalog-wide probe
after the fix: 133 timed rows across all 57 heroes, 0 dark, 0 applied outside a window (`scripts/refresh_window_sweep.py`).
Gates: G12 7/13 PASS (no locked battle regressed); regression only the pre-existing A1–A4 line; suite green.
**Accepted consequence:** the display-layer miss on RAW_05 (§3) is now recorded in `golden_baseline.json::silent_miss_baseline`
with a note naming `winprob`'s `decisive_disagree` override as the cause — option (c) below, taken transparently. **Follow-up
recommended:** option (b), rework that display branch so a stable simulation disagreement can never yield a confident unflagged
call, then delete the RAW_05 baseline entry. Patch note: `PATCH_NOTES.md`. The sections below are kept as the evidence record.

## 1. The defect

`wos_sim/pvp_turn_engine.py::_add_active_effect` merges a firing that overlaps or abuts a live window of the same
skill (`existing.expires_after >= effect.starts_at - 1`) into one `_ActiveEffect`, keeping
`min(existing.starts_at, effect.starts_at)`. `_row_active_for_effect` then expires every row from that ORIGINAL
start (`row_expires = starts_at + duration - 1`). So any skill whose cadence equals its duration re-fires exactly
as its window ends, gets merged, and **all of its rows go dark after the first window while its trigger counter
keeps counting** (the UI shows the procs firing).

Catalog-wide sweep on the shipped tree (`py scripts/refresh_window_sweep.py "E:/WOS/Battle Simulator"`,
the QA gate's Round 2/3 probe, copied into the repo): **70 timed rows across 26 skills** are wholly or partly
dark (HEAD without Gen-16: 65 rows / 25 skills; Ursar S2 adds 5 rows; with T10+ troops, whose Volley extra attacks
add per-strike re-fires, Ligeia S2/S3 and Xura S2 join: 73 rows / 29 skills — QA Round 4). Fully dark after their first window:
Ursar S2 (every 2t / 2t: Lethality rows applied on 2 of 194 turns, Defense rows on 1 of 97), Vulcanus S3 (every
3t / 3t: Defense 3 of 218 turns), Rufus S2, Dominic S2, Elif S3, Ahmose S3, Logan S1 (every turn / 1 turn).
Partly dark: Rufus S3, Greg S1/S2, Alonso S1/S2, Flora S1, Gisela S2/S3, Hector S1, Lloyd S3, Lynn S1, Magnus S2,
Mia S1/S2/S3, Molly S1, Natalia S1, Philly S3, Reina S2 (full table: `docs/GEN16_QA_GATE.md` R2-E2 / R3-W). Gisela and
Flora lead both sides of RAW_04/RAW_05.

Real-data evidence that the effects re-apply: the Lab Rat Ursar report (139 S2 triggers ≈ 138 predicted by the
every-2-turns cadence; the as-shipped behaviour predicts 148) and the stage-6 deterministic law's fold of
Vulcanus S3 as a CONTINUOUS effect (measured on MiniMart).

## 2. The fix (one line, plus the comment)

```diff
--- a/wos_sim/pvp_turn_engine.py
+++ b/wos_sim/pvp_turn_engine.py
@@ def _add_active_effect(active_effects, effect):
         if existing.expires_after < effect.starts_at - 1:
             continue
+        # A re-fire that overlaps or abuts the live window REFRESHES it: re-anchor
+        # on the newest firing so every row's own duration restarts
+        # (_row_active_for_effect: starts_at + duration - 1).
         active_effects[idx] = _ActiveEffect(
             effect.skill,
-            min(existing.starts_at, effect.starts_at),
+            max(existing.starts_at, effect.starts_at),
             max(existing.expires_after, effect.expires_after),
         )
```

Verified with it applied (2026-09-28, QA Round 2): all 133 timed rows apply exactly on the union of their windows
and never outside (0 DARK / 0 OVER in the sweep); QA engine-semantics checks 32/32.

**Complete change set when the fix lands (all verified together on 2026-09-28):**
1. the diff above;
2. `wos_sim/predictor/tests/test_pvp_turn_engine.py`: `TestGen16EngineSemantics::test_ursar_skill2_turns_3_and_4_stay_live_after_refresh`
   (formerly the expectedFailure tripwire `…_known_limitation`, now a normal test), and extend `test_same_skill_duration_reproc_refreshes_instead_of_stacking`
   to assert the turn AFTER the re-proc is still live (`_build_mods(..., 3, ...)` → normal_dd −0.50;
   `active[0].starts_at == 2`);
3. `wos_sim/predictor/tests/test_modifier_stacking.py`: `test_legacy_is_byte_identical`,
   `test_mode_reaches_engine_through_api` and `test_default_does_not_reproduce_the_immunity_cliff` rely on the
   rally's Dominic S2 (+25 % target damage taken every strike, 1 turn) being dark after turn 1 in the
   `Gen15_Rally_WM` fixture; with it live the garrison's additive −100 % Normal-DT stack sits at −75 % and the
   legacy immunity cliff disappears under every mode (all holds 0.00). Add a `_cliff_scenario()` helper that
   swaps the rally's Lancer lead Dominic → Estrella (no target-DT effect in her kit; Karol would NOT work — his
   S2 +25 % Infantry DT lifts the sum): legacy hold re-measures at 0.97 on both engines (n=100, seed=4471),
   dt_multiplicative 0.00, multiplicative 0.00; update the frozen 0.99 → 0.97;
4. `golden_baseline.json` / `winprob` per the option chosen in §5.

## 3. Measured consequences (measured before the decision; the reason the fix was first held back)

| What | Shipped (HEAD engine) | With the fix |
|---|---|---|
| `py -m wos_sim.backtest` winners | 7/13, PASS | 7/13; with the honest detector (§4) NEW silent miss = [RAW_05] → FAIL until RAW_05 was recorded in the baseline (done 2026-09-28) → PASS |
| Composition-magnitude anchors (section [2]) | 58.4 / 49.9 / 55.5 / 72.0 % | byte-identical |
| Simulation's OWN winner call (before the display layer) | 7/13 | **9/13** — RAW_04 and RAW_05 now called correctly |
| RAW_05 (own = garrison, real: own LOST) — sim hold rate | 0.850 (sim says own holds: wrong) | 0.225 (own loses: right), stable across seeds |
| RAW_05 displayed win % | 0.675, flagged near-even | **0.991, unflagged** ← new silent wrong-winner |
| RAW_04 (own = garrison, real: own lost) — displayed | 0.825 | 0.976 |
| 22-battle Brier of the displayed win % | 0.1817 | 0.2179 (the 2026-09-10 legacy figure was 0.2011) |
| Regression anchor durations A1/A2/A3/A4/A5 (real 16/25/19–20/~16/?) | 12/16/19/31/13 t | 8/11/11/27/9 t (winners unchanged A/A/A/D/A); mean abs error A1–A4 ≈7.1 → ≈10.4 t |

Attribution: the sim-level flip on RAW_04/RAW_05 is driven by the rally's **Vulcanus S3** (−60 % enemy
Infantry/Lancer Defense) becoming continuous — exactly what the Type-1 law measured
(`docs/GEN16_QA_GATE.md` R2-E4, `qa_raw05_attribution.py`). Display mechanism: the sim now calls the battle
correctly (own garrison loses), the effective-strength estimate still says "own decisively stronger", and
`winprob.py`'s `decisive_disagree` branch (built for the sim being blind to joiners) overrides the sim with the
strength sigmoid → 0.99, no near-even flag; the winprob docstring itself records this exact symptom on RAW_05 as
the kind of silent miss it must never produce. `winprob_calibration.json` stays valid (a fresh post-fix run
reproduces a = 0.9803, b = 0).

Durations: `rate=168` and the other locked `TURN_PARAMS` were calibrated while 25 skills were partly dark; with
skills live, near-even battles resolve faster. Per the no-fudge rule nothing was re-tuned, and Type-2 (proc)
battles may not be regression-fitted anyway.

## 4. A second, independent defect: the silent-miss detector could not see any miss (FIXED in this tree)

`wos_sim/eval_reports.py` flagged a miss as "honest" when the engine note contained "near-even". Since `41a17ea`
the directional note ends with "... this battle is not near-even", so every miss counted as flagged and
`backtest`, `regression` check #13 and `test_no_new_silent_wrong_winners` could never fail on a silent miss —
which is why the first post-fix backtest printed PASS. Fixed 2026-09-28 to read `Forecast.near_even` /
`Forecast.confidence == "coin_flip"` (guarded by `test_golden_anchors.py::TestSilentMissDetector`). On the
pre-fix engine the corrected detector reported silent misses = [RAW_04]; after the fix [RAW_04, RAW_05], with RAW_05 recorded (RAW_03 is flagged near-even at 0.368;
`golden_baseline.json` still lists it in `silent_miss_baseline` — tightening that is Martin's call) and no new
one; with the refresh fix it reports NEW = [RAW_05].

## 5. Owner decision (pick one)

- **(a) Keep the fix out; record MAJOR-1 as an accepted engine limitation.** Zero change to the shipped calls;
  26 skills (incl. Ursar S2) stay under-credited after their first window. *Rejected by Martin 2026-09-28.*
- **(b) Apply the fix and rework the display so a sim-vs-strength disagreement can never produce a confident,
  unflagged call** (e.g. cap `decisive_disagree` at the near-even band or force `coin_flip`); also fix that branch's
  note text, which says "win% = the simulation's own margin" while the number is the strength override
  (`winprob_calibrated.py`, QA Round 4 R4-MINOR-2). This touches the
  honesty-badge design (CLAUDE.md rule 4) and must be re-scored on the 22-battle set and G12. Context: a pure
  strength sigmoid scored 5/13 in 2026-07 (`winprob.py` docstring); on today's engine the locked winners whose
  effective strength ratio favours the ENEMY — i.e. the ones a sigmoid-only display would flip — are T12_02
  (ratio 0.991) and RAW_02 (0.931).
- **(c) Apply the fix and explicitly accept RAW_05 into `golden_baseline.json::silent_miss_baseline`** (and
  note RAW_04's 0.976). Honest in the file, but it ships a 99 % call on a battle that was lost. *Applied 2026-09-28 as the
  interim state, pending (b).*

Either (b) or (c) must land as its own commit with the G12 back-test before and after, per the checklist, and
with the complete change set of §2.

## 6. Re-verification commands

```
py scripts/refresh_window_sweep.py "E:/WOS/Battle Simulator"            # DARK/OVER per timed row (all heroes); add hero names to filter
py -m wos_sim.backtest                      # winners 7/13 + NO new silent miss (detector now honest)
py -m wos_sim.regression                    # only the pre-existing A1-A4 line may fail
py -m pytest wos_sim -q                     # 314 passed / 2 xfailed after the fix (2026-09-28)
```

References: `docs/GEN16_QA_GATE.md` (Round 1 MAJOR-1; Round 2 R2-BLOCKER-1 + R2-MAJOR-1; Round 3 findings 1–3),
`docs/PROC_CATALOG.md` §4 (Ursar S2 cadence evidence), `ENGINE_REBUILD/ENGINE_CHANGE_CHECKLIST.md`,
`wos_sim/data/golden_baseline.json`, `scripts/refresh_window_sweep.py`.
