R1: ACCEPT WITH CONDITIONS

# STAGE 8R / R1, evaluation (eval-R1, 2026-10-02)

I evaluated R1 uncommitted on HEAD `29f3c60` in worktree `agent-a38883ac0913ae879`. My scripts and outputs are in the session scratchpad under `stage8r/eval_r1/`. I compared against a clean `git archive 29f3c60`.

## 1. `gatot_unresolved="frozen"`

**What it computes.** It is the stage-6.5 rule for a Gatot whose copy is unresolved, which is always the case from a profile:
- a non-Infantry dealer abstains with `gatot_gate_unmodeled`;
- an Infantry dealer runs the plain law, which is a lower bound on its clock. The answer stands only if that clock does not decide the battle; otherwise it abstains with `gatot_kit_unmeasured_inf_dealer`.

It never reads the budget B, the S-curve or a budget rule.

**Effect on the router (`q1_gatot.py`).**
- 209 of the 265 router inputs have an unresolved Gatot target: 66 answer, 143 abstain.
- No router answer uses B, the S-curve or a budget rule.
- The frozen rule is recorded as DERIVED, so `confident_headline_allowed` is False on all 66 answers.
- That flag is in fact False on all 115 router forecasts (103 validated, 12 coin-flip).

The router does not rest on the contradicted budget model.

## 2. `_fast_forward`

**Exact, as far as my sample goes (`ff_check.py`).**
- I compared 6,608 one-direction clocks with the jump against the same clocks stepped every turn. The sample covers every corpus row on both paths plus synthetic cases, under seven option sets: router, 1500 limit, 6000 limit, cadence folds, closed-form, budget start, budget live.
- 0 differences.
- 45 of those clocks run past 1500 turns; the longest is 23,981,958 turns.

**It cannot skip a turn where damage changes.** It only jumps when the fold plan is constant and the target has no damage-taken schedule. Cadence modes and lab kits therefore step every turn.

**MINOR quirk.** Against a pure turn-by-turn loop, 188 capped clocks (all in the off-path budget branches) report `turns = 1` instead of 1500. The winner and the capped flag are the same.

## 3. The identity claim

**Re-run (`identity_check.py`).** The builder's 265 inputs (108 snapshot, 14 lab-law, 143 gate) show **0 differences** against the closed form patched back in.

**The test that pins identity has teeth.** Each of four in-memory mutations makes it FAIL:
- `t_unit` × 1.002;
- the jump skipping one turn too many;
- the whole-turn float guard widened from 1e-9 to 1e-3;
- pooling L instead of C beyond the measured range.

**But "zero differences" is false over the router's domain. There are two unlisted classes.**

**a. HP-mode attrition (MAJOR, unlisted).**
- I swept 5,664 synthetic inputs of N Infantry against one unit. 329 differ: in the two-sided battle the N side loses as its troops die. All 329 are abstains and only the reason changes:
  - 163 go from `count_dealer_clock_unvalidated` to `loser_clock_unsupported`;
  - 166 go from `gatot_kit_unmeasured_inf_dealer` to `loser_clock_unsupported`.
- The note then quotes independent clocks that make the "loser" faster.

**b. Long clocks onto a lab-kit target (MAJOR), on 1-against-1 inputs.**
- The closed form's `DamageTakenSchedule.advance` stops at `_LOOP_LIMIT` = 20,000 turns and prints 20001. The lab engine instead steps every turn to the true clock.
- Test input: 1 × T1 Infantry against 1 × T7 Infantry with Ahmose (`perf_check3.py`, `perf_check4.py`):

| Defense / Health panel | Note shows (lab engine) | Closed form shows | One `api.predict` call (lab) | Closed form |
|---|---|---|---|---|
| +500 % | 49,645 | 20001 | 0.7 s | under 0.1 s |
| +2000 % | 608,147 | 20001 | 7.3 s | under 0.1 s |
| +4000 % | 2,318,129 | 20001 | **28 s** | under 0.1 s |

- The time is unbounded: a 30.6-million-turn clock took 374 s.

**No validated forecast changed in either class.**

## 4. The SOURCE rule

`q4_loo.py` takes the 10 baseline rows tagged SOURCE only as 1 of the 39 rows behind K(Inf→Inf). For each it re-derives K without that row (a change of 0.033 % or less) and replays the row through the facade. All 10 still REPRODUCE, so they are out-of-sample evidence.

**Recommendation: change the rule.**
- Make it leave-one-out: SOURCE if the row fails when its cell is solved without it, or if the cell cannot be solved without it. This adds no size threshold.
- Accept a source drop only when the tagged cell's value changed. To make that checkable, store the value in the tag.

**Consequence.** SOURCE would fall from 24 to at most 14. The protected EVIDENCE set would grow from 15 to at least 25. A dated note could no longer excuse an unrelated regression of a "1 of 39" row, which it can today.

## 5. Serialization and untouched files

- `serialize.forecast_to_dict` is explicit and unchanged, and nothing calls `asdict` on a `Forecast`.
- `server.py`, `app.py`, `prototype/`, `pvp_turn_engine.py`, `winprob.py` and the corpus have no diff.
- `lab_baseline.json` `reproduced` is identical (39 rows), so there are no additions.

## 6. Gates (worktree vs `29f3c60`)

| Gate | Result |
|---|---|
| `stage6_validate` | byte-identical (exit 1, the standing FAILs) |
| scoreboard | byte-identical |
| `regression` | identical, ALL GREEN |
| `backtest` | PASS 39/39; output identical except one added SOURCE/EVIDENCE count line |
| full `pytest` | 1332 passed, 7 skipped, 21 xfailed (master: 1311 / 7 / 21) |

`wos_sim/data/avatars/manifest.json` was restored after pytest (md5 unchanged).

## Conditions

1. **Bound the one-direction clocks.** Jump whole damage-taken schedule periods exactly, or stop at the closed form's 20,000 turns and report "beyond". Add a test that the +4000 % Ahmose input returns in under 1 s.
2. **List and pin the two difference classes** (3a, 3b) in the report and in a test. Choose the abstain reason consistently with the clocks the note quotes.
3. **Adopt the leave-one-out SOURCE rule with a value-checked `source_drops_accepted`,** or record Martin's explicit decision to keep "any membership".
