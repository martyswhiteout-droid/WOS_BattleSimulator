# Stage 8R / R3: sides with more than one class (builder report, 2026-10-07; eval-R3 conditions applied)

Worktree `agent-a38883ac0913ae879` on `bcbe88c` (R2). Uncommitted. **Not wired:** the router's domain is unchanged
(the widening is empty, section 5), so no answer of `api.predict` changes.

The evaluator (`STAGE8R_R3_EVAL.md`) accepted R3 with three conditions. All three are applied here:

1. **Split invariance:** pooling is now per class (2.5).
2. **The duo-regime gate:** restricted to what was measured, and multi-unit Gatot fronts get the guard (2.3, 2.6).
3. **Report corrections:** 2.4, 3, 6.

## 1. Files

| file | change |
|---|---|
| `lab_engine/engine.py` | **Composition.** New default `composition="front"` and the reading `"front_hp"`. Kept: `"stage5"` (the R0 / R2 dispatch, the closed form's) and `"hp_limited"` (the R0 branch). **Pooling.** New default `pool_scope="class"`; `"side"` is the printed alternative; `"stack"` is R0 / R2. **New functions:** `_duo_regime` (restricted, `_gatot_copy`), `_Stream`, `_front_streams`, `_redirects`, `_focus`, `_standing`, `_apply_front`, `_fast_forward_front`. **Rules:** multi-unit Gatot-led fronts get the one-unit front's Gatot handling (2.6); the Gatot-led multi-stack dealer rule (2.7); the measured latency in the duo regime. **Other:** `Result.regimes`. `Options.closed_form()` pins `"stage5"` and `"stack"`. |
| `lab_engine/battle.py` | Branches `stage5_composition` and `front_hp` under the R3 readings. `hp_limited` runs only under `"stage5"`. `closed_form` pins `"stage5"` and `"stack"`. |
| `lab_engine/sources.py` | The R3 tanking rule maps to the composition rule's source rows. |
| `stage8r_scoreboard.py` | Sections [1]–[9b] **pinned** to the R2 reading (`R2_READING`: `composition="stage5"`, `pool_scope="stack"`). New section [10]. |
| `test_lab_engine.py`, `test_lab_engine_r2.py` | Two tests whose subject is a tanking front (the capped-gate marker, the mop-up packet flag) now run the R2 reading, each with an R3 assertion added. The stepping helper reads the front packet. The jump test gains a stage-5 variant. |
| `test_lab_engine_r3.py` | New, 26 tests. |

## 2. The rules and their labels

### 2.1 Targeting: MEASURED order

- Every dealer stack hits the enemy's **front class**, the first of Infantry → Lancer → Marksman with a live troop (GAME_RULES §4).
- The backline takes nothing until the front class is dead.
- Rates of several dealer stacks onto one target add (ADOPTED, as R0).
- Deaths land on whole turns through each stack's HP accumulator.

### 2.2 Overflow: ASSUMED, HP-limited

- The damage beyond the front class's last troop flows to the next class **in the same turn** (design 4.5; GAME_RULES 2026-07-02 rule 4).
- Outside the duo regime there is **no cadence rule and no tanking factor**.

### 2.3 The duo regime: MEASURED, restricted to what was measured (eval-R3 condition 2)

`_duo_regime` admits only the measured battles:

- **Dealer:** the **Alpaca** duo as a **known copy**: one T1 Gatot-led Infantry plus one T1 Vulcanus-led Marksman, one unit each, FC1 or FC not recorded, no other hero.
- **Target:** **Mueller's aura'd** Gatot-led T1 front, with copy and state as `stage5_composition._gatot_resolve` reads them, and no other hero.
- **The measured rungs:**
  - `DUO_FRONT_RUNGS` = N 2, 3, 4, 5 Infantry;
  - `DUO_BACKLINE_RUNGS` = 1 Infantry plus k 1, 2, 3, 4, 5 or 10 backliners of one class.
  - Both sets are pinned to the corpus by `test_the_rungs_are_the_measured_ladders`.
- **Outside the regime, and so "front", ASSUMED:**
  - hero-less, Far Seer, inert-Mueller and Seo-yoon fronts;
  - k = 6–9;
  - any unknown copy. No app profile carries a copy, so **no app input is ever in the regime**.
- **The naked pair** (N = 2) stays measured in anchor mode only (E6).

Inside the regime:
- the tank factors are 33/54/57 of 78;
- the mop-up runs at 4/3 turns per unit, with the measured latency (MM 2 / Lan 3).

In law mode every regime battle abstains: the duo's Vulcanus-led clock into Mueller's aura'd Gatot needs the FITTED S-curve. The cadence reading's numbers therefore exist only in anchor mode (section 4).

### 2.4 Mixed tiers of one class: ASSUMED, a choice

- **The rule.** A class of several stacks is hit **one troop at a time**, as one stack is (the measured linear count).
  - The next troop comes from the stack with the **most standing troops**; ties go to the troop that dies sooner.
  - Each troop dies on its own stack's per-unit clock.
  - A death's excess goes to the next troop in the same turn.
  - Two identical stacks give exactly one merged stack.
- **What the rule does (corrected, eval-R3 condition 3b).** It **levels** the stacks. It is not the analogue of a random pick.
  - With 9 × T1 + 1 × T3, the T3 dies **last** (#10 of 10); a uniformly random pick averages #5.5.
  - So a stronger minority tier survives longest. Weakest-first and strongest-first are the alternatives.
- **The deciding lab row:** a mixed-tier class whose surviving tier changes the reverse clock. With the test's stats (`test_the_stack_choice_levels_the_stacks_and_a_mixed_tier_row_would_decide_it`), 6 × T1 Infantry attack 4 × T1 + 2 strong T3 Infantry:

  | stack choice | outcome |
  |---|---|
  | most standing first (R3) | defender t33, 1 survivor |
  | weakest first | defender t29, 1 survivor |
  | strongest first | attacker t36, 2 survivors |

  The same battle fought with captured panels decides. No corpus row has mixed tiers.
- **Rejected:** sharing the damage by live count. Each stack rounds on its own, so 2 + 3 identical troops die later than 5.

### 2.5 Rule C, pooled per CLASS (eval-R3 condition 1: split invariance)

- **Class scope (R3 default).**
  - The stacks of one class of a side pool together: the regime comes from the class's starting total and P = √(n_class × min(N_a0, N_b0)) from its live total.
  - Each stack takes the class's P in proportion to its count. The focus-fire logic on the receiving side is unchanged.
  - The same troops filed in different stacks give the same battle: `test_the_same_troops_filed_in_different_stacks_give_the_same_battle` passes under both scopes, two-sided. It covers 2+3, 1+4 and 1+1+3 splits against the mirror, another tier, a multi-class side and one unit, as attacker, as defender and with both sides split.
- **Per-stack pooling (R0 / R2) broke this.** √2 + √3 > √5: the 5 v 5 mirror is a mutual wipe at t28, but the 2+3 split wins at t16 with 2 survivors.
- **Single-class rows are unaffected.** No corpus side files one class in two stacks, so class scope equals stack scope on every corpus row; `test_class_scope_is_per_stack_scope_on_every_corpus_row` checks both compositions and both paths.
- **The side scope** (the R0 branch: beyond the measured range the side's total pools once, shared by count) is printed for every multi-class row in [10].
- **Class against side scope is ASSUMED.** The pooling-scope ladder decides it (round-2 red team: 300 hero-less T1 Inf+MM vs 480 T1 Inf).
- L (P = n) stays the diagnostic.

### 2.6 A multi-unit Gatot-led front: the one-unit front's guard (eval-R3 condition 2)

- **R3 default.** A Gatot-led front of several units goes through the same Gatot handling as a one-unit front:
  - a dealer racing it shield-free has a lower-bound clock;
  - the monotonicity guard abstains where that clock decides the battle or the winner's survivors;
  - the budget and S-curve gates are one-unit models, so they abstain on such a front.
- **The R2 reading** used the plain law with the flag `gatot_kit_multiunit_unmodeled`, and kept doing so in the pinned sections.

### 2.7 A Gatot-led dealer side of several stacks: DERIVED lower bound (default reading only)

- Every stack races the plain law into the Gatot unit. This is the hero-less dealers' rule, under the guard.
- A Lancer stack still abstains: K(Lan→Inf) is edge-implied, so it gives no lower bound.
- The router's frozen rule is unchanged.

### 2.8 Redirect machinery: flagged R4

- A hero packet whose skill names another live class lands on that class (Cara S3).
- Every such packet is flagged `REDIRECTED … -- the redirect rules are R4` (ASSUMED).
- In the R2 reading, packets keep R2's "flagged, not applied".

## 3. The multi-class scoreboard (section [10]; status = the lab gate's REPRODUCED definition)

[10a] R3 default against the R2 reading, every row, both paths: compared 487, identical 466; the 21 that differ are all multi-class rows (single-class with a multi-unit Gatot-led side: 0; any other single-class row: 0).

**Multi-class rows (25 non-relative; the 10 v9 rows stay RELATIVE ONLY), as REPRODUCED / NOT / ABSTAIN:**

| path | class scope (R3 default) | side scope | R2 reading | front_hp | not expressible |
|---|---|---|---|---|---|
| validator | 2 / 5 / 18 | 2 / 3 / 20 | 2 / 3 / 20 | 2 / 5 / 18 | 0 |
| gate | 2 / 1 / 11 | 1 / 2 / 11 | 2 / 1 / 11 | 2 / 1 / 11 | 11 |

- **The two reproduced rows (EVIDENCE) do not exercise R3** (eval-R3 condition 3c). R3 equals R2 on both, and the duo takes no losses: its deciding clock hits a single-class target.
  - ColonelMuller_1v2_T1MMvFC1T1Inf+FC1T1MM (t3) is identical under every reading.
  - ColonelMuller_2v2_2T1MMvFC1T1Inf+FC1T1MM (2 hero-less Marksmen against the duo, observed t3) separates the scopes: class scope gives t4 (passes on ±1), side scope t5. That is one ±1 row, not a decision.
- **MuellerAlpaca_2v2_2T1Inf (observed 90) now ABSTAINS** (`needs_fitted_piece`), as its one-unit front does.
  - Correction to the earlier report: Mueller's Gatot is **aura'd** on that row. The 481.0 Attack panel resolves to `('mueller', 'aurad')`.
  - The R2 reading never ran the detection on a multi-unit front. It applied the anchor-measured factors to the shield-free plain-law clock, without the guard, and answered 19.
- **NOT REPRODUCED (validator):**
  - ColonelMuller_1v2_T1MMvT1Inf: t8 against 6.
  - Four manual rows (no panel, tier assumed; their attacker records no Gatot, so they are outside the regime). R2 abstained on three of them.
- **ABSTAIN:**
  - The composition-regime rows: `needs_fitted_piece`.
  - The Lancer rows: no lower bound for K(Lan→Inf).
- **ColonelMuller_2v2 × 2 (lab_baseline.json, EVIDENCE, army engine):**
  - The router declines them (`multi_class`), so the army engine still answers them and the backtest keeps both.
  - lab_engine abstains on both (Inf+Lan: no lower bound; Inf+MM: `needs_fitted_piece`).
- **Army-scale rows** (exp1–X2): one class per side, so R3 changes nothing for them. Every row is NOT REPRODUCED (R5's residual).
- **The pinning, disclosed (eval-R3 condition 3d).** Sections [1]–[9b] are byte-identical to R2 **only because they are pinned** to the R2 reading.
  - Unpinned (`sb_unpinned.py`), they run R3's default and 52 lines change:
    - validator family TOTAL: NOT REPRODUCED 84 → 86, ABSTAIN 82 → 80, REPRODUCED unchanged at 102;
    - gate path: counts unchanged, but 2 reproduced rows lose their SOURCE tag, because no composition rule is used;
    - abstain reasons change, and two manual rows are answered (wrongly).

## 4. T6b: both readings, in anchor mode (t_solo = 78, the measured N = 1 rung)

**Front ladder**

| N | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| observed | 78 | 90 | 144 | 198 | 252 |
| cadence | 78 | 90 | 144 | 198 | 252 |
| HP-limited (C) | 78 | 111 | 166 | 221 | 276 |

- **Cadence** reproduces its own source rows by construction (not evidence).
- **HP-limited** gets C's interval (55.2 against 54 / 57) but misses the first death (56 against 33).
- **Backline:** the law clock onto one backliner is MM 2.32 and Lan 2.20. The HP-limited mop-up spans are about k × t_back / √2 (MM k = 10: 16 against 14).
- **T6b decides.**

## 5. The router domain: the exact rule is EMPTY

- On the 14 expressible multi-class rows, the router's own reading reproduces 0, misses 1 (its winner guard abstains anyway) and abstains on 13.
- `type1_router._type1_classifiable` keeps declining every multi-class input, unchanged.
- Pinned by:
  - the router-domain test;
  - the R1 identity test (all router inputs, against the full R2 reading);
  - the single / linear-regime test.

## 6. Gates (final tree; references on a clean archive of `bcbe88c`)

| gate | result |
|---|---|
| `py -m wos_sim.backtest` | PASS. Ratchet 39/39 (SOURCE 4/4, EVIDENCE 35/35), **0 IMPROVED** (nothing to split or add), 0 DROPPED. **Byte-identical** to `bcbe88c`. |
| `py -m wos_sim.regression` | ALL GREEN. |
| `py -m pytest wos_sim` | 868 passed, 7 skipped, 21 xfailed (R2: 842 + the 26 R3 tests). Manifest restored with `git checkout --`. |
| `stage6_validate` | Byte-identical to `bcbe88c` (exit 1: the standing D6 / W6 FAILs). |
| scoreboard `--rows` | [1]–[9b] byte-identical to `bcbe88c`, **because pinned** (section 3); [10] is new. |
| literal audit | New numeric literals in code: the measured rungs `DUO_FRONT_RUNGS = (2, 3, 4, 5)` and `DUO_BACKLINE_RUNGS = (1, 2, 3, 4, 5, 10)`, test-pinned to the corpus. Every other literal is structural (0/1, the whole-troop mark, T1, one unit, FC1). |

## 7. Deviations and open items

1. **Class-scope pooling is ASSUMED against the side scope.** The pooling-scope ladder decides. Per-stack pooling is gone from the default: it was not split-invariant.
2. **Mixed tiers:** "most standing first" is a choice that levels the stacks. A mixed-tier lab row decides (2.4).
3. **The duo regime covers no app input and answers nothing in law mode.** The tanking / cadence numbers live in anchor mode, on their own source rows.
4. **The Gatot changes (2.6, 2.7) sit outside "composition"** but are needed for multi-class sides. On the corpus they change one answer (MuellerAlpaca_2v2: answered 19 → abstain) and some abstain reasons.
5. **The manual rows' stats are unreliable** (tier assumed, no panel).
6. **Redirected packets are applied** (machinery). The redirect rules, Cara S3's targets and the Ambusher are R4.
