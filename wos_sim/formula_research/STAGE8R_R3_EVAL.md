R3: ACCEPT WITH CONDITIONS

# STAGE 8R / R3, evaluation (eval-R3, 2026-10-07)

I evaluated R3, uncommitted on HEAD `bcbe88c`, and compared it with a clean `git archive bcbe88c`. My scripts and outputs are in the session scratchpad under `stage8r/eval_r3/`.

## Gates

| gate | result (worktree vs bcbe88c) |
|---|---|
| `backtest` | byte-identical, PASS 39/39 |
| `regression` | byte-identical, ALL GREEN |
| `stage6_validate` | byte-identical (exit 1, the standing D6 / W6 FAILs) |
| scoreboard [1]–[9b] | byte-identical |
| full `pytest` | 1400 passed / 7 skipped / 21 xfailed (base 1380) |

The avatars manifest was restored after pytest (md5 unchanged).

**My mutations, on a copy (`mutations.py`): 10 of 10 caught.**
- drop the overflow;
- tanking factors on every multi-class side;
- no N ≤ 5 limit;
- any known Gatot copy;
- target tiers unchecked;
- the law's latency instead of MM 2 / Lan 3;
- tie rule reversed;
- fewest troops standing first;
- proportional;
- a death's excess dropped.

## 1. Focus fire

**What holds:**
- There is no constant.
- Stack order does not matter.
- One Gatot-led stack in the "front" regime gives the linear count.
- One-way, any split of identical stacks equals the merged stack.

**MAJOR: two-sided, the identity fails, because rule C pools per dealer stack** (`focus_check.py`, `split_scope.py`).

| battle | per-stack pooling (default) | `pool_scope="side"` (R0 branch) |
|---|---|---|
| 5 v 5 exact mirror | mutual wipe at t28 | mutual wipe at t28 |
| same mirror, attacker split 2 + 3 | attacker wins t16 with 2 survivors | mutual wipe at t28 |
| both sides split | different again | mutual wipe at t28 |

R3 makes mixed tiers (several stacks of one class) a supported shape, so this split dependence is now live.

**MAJOR: the rule is a hidden choice, and its stated justification is wrong.**
- "Most standing first" levels the stacks; it is not the analogue of a uniformly random troop.
- Example: 9 × T1 + 1 × T3. The T3 dies **last** (#10 of 10); a random pick has a mean of #5.5.
- Two-sided, 4 × T1 + 2 strong T3 defending: the rule gives turn 21 with 3 survivors, strongest-first gives 27 / 3, weakest-first 21 / 2.
- No corpus row has mixed tiers. A lab row would decide: a mixed-tier class whose surviving tier changes the reverse clock.

## 2. The duo-regime gate

- **The limits match the corpus:** N ≤ 5 (`manual_ladder_n5`) and k ≤ 10 (`ColonelMuller_11v2`, `manual_mixed_1_infantry_10_lancer`).
- **The tanking factors are applied nowhere else.** My mutation that applied them elsewhere was caught by a test.

**MAJOR: the gate accepts shapes that were never measured, and labels them MEASURED** (`duo_check.py`):
- **The target's hero state is never checked.** The measured set is Mueller's aura'd Gatot-led front, plus the naked pair at N = 2 (anchor mode). The gate also admits:
  - hero-less fronts with N ≥ 3 or with a backline;
  - Far Seer Gatot fronts;
  - Seo-yoon-led fronts.
- **An unknown dealer copy is always admitted,** and a profile never carries the copy.
- **The rungs k = 6–9 lie between the measured rungs** (5 and 10).

## 3. Rule C and the misses

- **Single-class rows are unchanged:** 0 of them differ (scoreboard [10a]).
- **The 2 reproduced rows do not test R3.** They come out identical under all three readings; the duo takes no losses, and its deciding clock hits a single-class target.

**MuellerAlpaca_2v2 (19 against 90): the report's "Mueller's Gatot detected inert" is false.**
- The Infantry Attack panel is 481.0. `_gatot_resolve` returns `('mueller', 'aurad')` (aura'd value 481.03).
- The detection never runs on a multi-unit front. The engine applies the factors measured in anchor mode to the **shield-free** plain-law clock, without the monotonicity guard: flag `gatot_kit_multiunit_unmodeled`, and an answer instead of an abstain.
- The same front with one unit abstains (`needs_fitted_piece`).

## 4. The router

`api.predict` fingerprints (`predict_fp.py`) cover 216 router inputs, the 14 multi-class rows the gate can express, and the 13 real battles. Worktree against base: **0 differences**.

- The R1 pin test passes.
- The router still declines every multi-class input.
- Both ColonelMuller_2v2 rows are answered by the army engine; the backtest is identical.

## 5. The old sections

The old sections are byte-identical **only because they are pinned** to the R2 reading. Unpinned (`sb_unpinned.py`), 85 lines change:
- validator NOT REPRODUCED goes from 84 to 87;
- ABSTAIN goes from 82 to 79;
- the abstain reasons change;
- the manual rows are answered (wrongly).

The report discloses this (21 differing row × path pairs, all multi-class), but sections [2] / [3] no longer describe the default.

## Conditions for committing

1. **Make the pooling of one class's stacks split-invariant.** Use side or class scope (`pool_scope="side"` already restores the identity), or record Martin's decision. Add a two-sided merge test (a 2 + 3 split against a mirror of 5).
2. **Restrict the duo regime to what was measured.** Admit Mueller's aura'd Gatot-led front, or the naked pair at N = 2; everything else goes to front, or is labelled ASSUMED. Put multi-unit Gatot-led fronts under the shield-free-clock guard, so that MuellerAlpaca_2v2 abstains.
3. **Correct the report:**
   - the 2v2 cause;
   - the levelling nature of the focus rule, and the lab row that would decide it;
   - the fact that the 2 reproduced rows do not exercise R3's targeting.
