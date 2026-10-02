# STAGE 8R / R0 — the lab engine core (builder report, 2026-10-02, revised after eval-R0)

Status: BUILT, NOT WIRED, NOT COMMITTED. Base: master `96c9f1c`. Evaluation: `STAGE8R_R0_EVAL.md` ("ACCEPT WITH CONDITIONS"); its five conditions are applied (section 2).
Design: `STAGE8R_DESIGN.md` v2.1. The design's probes and the review's scripts are in the repo under `stage8r_evidence/`.

Every number in this report is printed by `py -m wos_sim.formula_research.stage8r_scoreboard` (add `--rows` for one line per corpus row), by the tests in `test_lab_engine.py`, or by the evidence scripts.

## 1. What was built

| file | what it is |
|---|---|
| `lab_engine/engine.py` | the state and the simultaneous turn loop (turns 1–1500, exact `Fraction` HP accumulators); the target-side regimes; the cap; the tie rule; the Gatot-target logic; `Options`, with `Options.closed_form()` |
| `lab_engine/cells.py` | the per-unit clock's lookups over the frozen `stage6_tables`, each recorded with its status; the two R6 candidate readings, off by default |
| `lab_engine/pooling.py` | P(N): the measured regimes, rule C beyond them, and L / literal sqrt as diagnostics |
| `lab_engine/kits.py` | the hero folds, Gatot kit and lab kits reused from the law files; fold modes; kit builders |
| `lab_engine/provenance.py` | cells and rules with their statuses; roll-up; `all_cells_measured`, `all_rules_measured`, `confident_headline_allowed` |
| `lab_engine/sources.py` | the rows each frozen cell and each count rule was solved from or constructed with |
| `lab_engine/adapters.py` | GATE path (`lab_gate.row_matchup` → the router's unit dicts and kits) and VALIDATOR path (corpus effective stats + `stage6_validate._kit_for_side`) |
| `lab_engine/battle.py` | `run_battle`: the default answer plus every live branch |
| `stage8r_scoreboard.py` | the offline scoreboard |
| `test_lab_engine.py` | 53 tests |
| `stage8r_evidence/probes/`, `stage8r_evidence/review/` | probe01–10 and rv01–rv05, each with its saved output |

Nothing outside `wos_sim/formula_research/` changed.

## 2. Corrections applied

**Design review (before evaluation).** Acceptance uses the lab gate's REPRODUCED definition. The hero-led S-curve is FITTED and off by default. Rule C is the pooling rule beyond the measured range; L is a diagnostic only. No residual factor exists anywhere in `lab_engine`.

**Evaluation (eval-R0).**

1. **Cap sentinel.** When the Gatot gate is capped, the closed form returns 1/(CAP+1) as a clock marker. The engine now adds ZERO damage for it.
   - The marker counts as damage only in the closed-form replication (`cap_sentinel_as_damage`, set by `Options.closed_form()`).
   - Counted as damage, the marker kills a capped Gatot front that tanks at turn 636 (= ceil(33/78 × 1501)); test on `ColonelMuller_1v2_T1MMvFC1T1Inf+FC1T1MM`.
   - With zero damage, the live-volley budget branch CAPS F_MM_33, F_Lan_67 and 205v1, so the defender wins all three; the observed winner is the attacker. The test asserts those winners.
   - The default never reaches the budget or the S-curve (test over every corpus row), so the leak cannot reach a multi-unit Gatot-led front.
2. **Gatot budget.** The default follows design 4.4 (`gatot_budget="off"`): a hero-less dealer races the plain law into the Gatot unit.
   - That clock is a LOWER bound: the shield, Gatot S1 and Royal Legion can only lengthen it. The answer abstains `gatot_shield_mechanism_unknown` when that clock decides the battle, or when it kills a unit of the side that still wins. This is the closed form's own monotonicity guard (`stage5_composition` part (i)), applied to every dealer class.
   - Lancer dealers abstain outright. Their lower bound would use K(Lan→Inf) = 90.38, which was itself solved through the budget model.
   - A Vulcanus-led dealer is treated the same way under `needs_fitted_piece`.
   - Linear volley pooling against B is labelled ASSUMED, "model-conditional; contradicted under HP mode on F_MM_33, F_Lan_67, 205v1", and never MEASURED (`pooling.py`, `engine.py`). Each B cell is `solved_model_conditional`.
   - The starting-volley convention survives only as the replication branch `gatot_budget_start`; `gatot_budget_live` is beside it.
   - Acceptance (a) and (b) are unaffected (section 4).
3. **Headline flag.** `confident_headline_allowed` now requires every cell AND every rule to be MEASURED. It is now True on **0** answered rows on either path (gate 133, validator 176); before it was True on 38 non-reproducing gate rows. A SetC 2v2 test asserts False, and a hero-free 1v1 test asserts True.
4. **Sources.** `sources.py` now tags:
   - NanoMart_100/200/250/300_NoHero as SOURCE of rule C;
   - SetC 2v2 and 10v10 as its CONSTRUCTION rows;
   - the measured sqrt rows: NanoMart 2v1 / SetC 3v1 / 1v2 / SetC 1v3 / SetC 1v5 Inf mirrors and ENIF1b R03;
   - the linear target-count rows: the three FarSeer 1v18 beast rows that killed all 18, A04 and N01.

   Rule C is graded in two parts. Its exponent, the square root of the dealer's own live count with HP mode, is **SUPPORTED** by 6 out-of-sample rows (the Seo-yoon N v 200 rows). Its normalisation min(N_a0, N_b0) is **ASSUMED**: no in-corpus row tests it; T1′ and the v9 rows after R4b will.
5. **Evidence.** probe01–10 and rv01–rv05 are copied with their outputs. Only their path lines were changed: the hard-coded checkout path became the repo root. Each runs from the repo root, e.g. `py -m wos_sim.formula_research.stage8r_evidence.probes.probe03_pooling`. 13 of 15 reproduce their saved outputs exactly (ignoring a BOM). The two exceptions:
   - `probe01_counts`: the design ran on the main checkout's 273-row corpus, 6 rows of which are uncommitted; this repo has 267.
   - `rv05`: one blank line differs.

   The design copy now points its citations at the evidence folder.

## 3. Replication: the turn loop is the closed form where the closed form's shortcuts do not bite

`Options.closed_form()` runs the turn loop with the closed form's shortcuts:
- dealers fire at their starting count;
- literal sqrt(N) pooling;
- the budget at the starting volley;
- the S-curve on;
- the capped marker counted as damage.

It equals `stage5_composition.predict_battle` on winner, end turn and both sides' losses (and on the abstain flag) for every row: **209/209** (gate path), **258/258** (validator path, linear count law), **258/258** (validator path, legacy count law).

## 4. Scoreboard and acceptance

**GATE path** (the gate's converter; the Gatot copy is unknown from a profile):

| family | rows | expr | engine REPRO | NOT | ABSTAIN | out of domain | SOURCE among REPRO | cf REPRO | engine = cf |
|---|---|---|---|---|---|---|---|---|---|
| NanoMart | 70 | 70 | 26 | 44 | 0 | 0 | 5 | 17 | 52 |
| Lab Rat | 50 | 17 | 17 | 0 | 0 | 0 | 17 | 17 | 17 |
| MuellerAlpaca | 32 | 32 | 5 | 4 | 23 | 25 | 3 | 5 | 32 |
| FarSeerGatot_v3 | 18 | 18 | 9 | 0 | 9 | 9 | 9 | 1 | 10 |
| MuellerAlpaca_Gatot_2v2 | 16 | 5 | 2 | 1 | 2 | 2 | 2 | 0 | 3 |
| MuellerAlpaca_Gatot_v4 | 15 | 15 | 8 | 0 | 7 | 7 | 8 | 0 | 7 |
| ENIF | 12 | 12 | 6 | 2 | 4 | 11 | 6 | 5 | 11 |
| Health_Eleanora_Patrick | 11 | 11 | 2 | 0 | 9 | 9 | 1 | 2 | 11 |
| Norah_Ahmose | 10 | 5 | 1 | 1 | 3 | 4 | 1 | 1 | 5 |
| MuellerAlpaca_Gatot_v5 | 9 | 9 | 2 | 0 | 7 | 7 | 2 | 2 | 9 |
| legacy | 9 | 0 | – | – | – | – | – | – | – |
| Meuller_Alpaca_v5_8_Battle | 8 | 8 | 0 | 0 | 8 | 8 | 0 | 0 | 8 |
| AlpacaGatot_FC1_T6_LanMM | 4 | 4 | 0 | 0 | 4 | 4 | 0 | 0 | 4 |
| Ahmose_ViperFormation | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 3 |
| **TOTAL** | **267** | **209** | **81** | **52** | **76** | **86** | **54** | **53** | **172** |

Of the 81 reproduced rows, 54 use a cell or count rule solved from that same row (SOURCE, non-evidence); **27 are evidence**.

**VALIDATOR path** (the Gatot copy is read from the report name), as information: engine 102 reproduced (cf 126), 74 NOT, 82 ABSTAIN, 75 of the 102 SOURCE. The 35 rows the closed form reproduces and the engine does not are exactly the rows that need the contradicted budget, the circular Lancer lower bound, or the FITTED S-curve. They are now "shield mechanism unknown" or "needs a fitted piece".

**Acceptance (a):** of the 39 baseline rows, 37 are inside the domain and **all 37 reproduce**. The two outside are the `ColonelMuller_2v2` multi-class rows: a multi-stack dealer side meets a Gatot front, and the frozen kit abstains on both paths.

**Acceptance (b):** the closed form reproduces 19 kit-free rows; the **engine reproduces all 19**.

**Gate path, engine against closed form:** 28 rows GAINED, **0 LOST**. Of the 28 gained:
- 19 Marksman-into-Gatot rows. The closed form abstained on them only because a profile carries no Gatot copy. With the budget off the copy no longer matters, and the shield-free Marksman clock (K(MM→Inf) = 90.11, measured against Gordon-led Infantry) does not decide those battles. All 19 are SOURCE rows of the K / G_w cells or the composition rule they use, so they are not evidence.
- 9 NanoMart N v 200 rows, with exact survivor counts. 3 are SOURCE of rule C; **6 are out of sample** (the Seo-yoon rows).

**NanoMart count rows** (scoreboard [4], 31 rows):
- N v 200 without Vulcanus: 9 of 10 reproduced. `200_NoHero` has 5 survivors against 4 observed.
- N v 200 with Vulcanus: 0 of 5.
- SetC 2v2 Infantry, SetC 2v2 Lancer and 10v10: wrong winner.
- Measured-sqrt rows (2v1, 1v2, SetC 3v1 / 1v3 / 1v5): equal to the closed form. The misses there come from the closed form's own cells or from the open Vulcanus offset.
- Every Vulcanus miss has Vulcanus on the defending side. The open −6.5 % Vulcanus-dealer offset (design L18) is not in R0's scope.

## 5. Rows where the engine differs from the closed form, with the cause

Each departure was toggled alone from the closed form (scoreboard [5]).

**Gate path, 37 rows:**
- the 19 Marksman-into-Gatot rows above (cause: Gatot budget off);
- the 18 NanoMart count rows N v 200, 10v10 and SetC 2v2 (causes: HP mode AND rule C).

**Validator path, 67 rows:**
- 41 Gatot-target rows: budget off (shield unknown, or the circular Lancer lower bound);
- 7 hero-led Gatot rows: S-curve off;
- 19 count rows (HP mode and rule C): the same 18, plus `manual_mixed_2_naked_infantry`, an assumed-tier manual row;
- `ColonelMuller_2v2_2T1MMvFC1T1Inf+FC1T1MM`: rule C on its 2-unit stacks (engine 4 turns, closed form 5, observed 3; the engine is within ±1).

## 6. Findings (reported, not fixed)

a. **The budget model is contradicted under HP mode** (corrected after eval-R0 M1/M2). With a capped gate adding zero damage and dealers counted live, F_MM_33, F_Lan_67 and 205v1 all cap at 1500 turns (defender), against an observed attacker win at 186 / 334 / 575. Only the starting-volley convention, in which dead dealers keep firing, reproduces them, and every such row is a SOURCE row of its B. My earlier "186 → 1048 turns, never flips a status" was an artifact of counting the cap marker as damage. The decisive test is T2 / T3; design 4.4 now governs the default.

b. **The seam's S-curve use differs from the model it was solved in.** With the FITTED S-curve on and stage6_gatot's own fold model (`h6_model`), the four hero-led singles land exactly (102 / 21 / 6 / 6). The seam folds the averaged Vulcanus folds into d before S and gets 85 / 16 / 5 / 5.

c. **M_Lan_41 / F_Lan_67** (H6, budget branch): 117 and 310 turns against 286 and 334 observed. The seam's frozen edge value K(Lan→Inf) = 90.38 differs from H6's own bracket-solved product. Both rows are SOURCE rows.

d. **C6 beasts:** the engine's 18th kill lands at ceil(18 × t_unit), 2 turns after the observed kill on two rows.

e. **R6 candidates** (off): they move 6 rows into REPRODUCED and break `AlpacaMueller_22v1`.

## 7. stage6_validate sections recomputed through the engine (information)

| section | rows | validator passes | engine passes of those |
|---|---|---|---|
| A6 | 106 | 88 | 88 |
| B6 | 15 | 9 | 9 |
| C6 | 3 | 3 | 3 (whole-turn, see 6d) |
| H6 | 12 | 12 | 10 (thresholds through the `gatot_budget="start"` branch; misses 6c; singles only with the FITTED S-curve) |
| E6 | 4 | 4 | 4 |

## 8. Branch list (the default never takes a branch's number)

| option | default | alternatives |
|---|---|---|
| `pooling_branch` | C beyond the measured range (exponent SUPPORTED, normalisation ASSUMED) | L (diagnostic), sqrt (replication) |
| `pool_scope` | per dealer stack | per side, shared by count (`pool_C_side_scope`) |
| `dealer_output` | live (HP mode) | start (closed-form shortcut) |
| `gatot_budget` | off (shield mechanism unknown: lower-bound clock + guard) | start (replication of the frozen kit), live |
| `cap_sentinel_as_damage` | False | True only in `Options.closed_form()` |
| `gatot_s_curve` | off (`needs_fitted_piece`) | on, FITTED |
| `fold_mode` | average (stage-6.7 seam folds) | cadence, h6_model |
| `composition` | stage5 (MEASURED only for a Gatot-led front vs the Alpaca duo; ASSUMED elsewhere) | hp_limited |
| `cells_mode` | stage6 | derived_r6 (passive-corrected K, hidden-base m(τ)) |
| `count_law` | linear_unless_gatot | legacy |
| tie rule | `mutual`, scored for the attacker, ASSUMED | — |

**Known R3 item (eval-R0 m1): stacks of one class at mixed tiers.**
- In the tanking regime, the target is always `fronts[0]`.
- In the linear regime, damage beyond a stack's last troop is not carried to a second stack of the same class.

No corpus row has two stacks of one class, so R0 is unaffected. R3 must handle it.

Also not implemented: joiner copies (UNMODELLED), and the Vulcanus True-Strike "1 turn in 3" reading (it is not in the law files).

## 9. Literal audit

Unchanged from the first submission, and the revision adds no numeric literal. Physics literals:

| literal | where | status and source |
|---|---|---|
| 1.10 and the counter triangle | `cells.py` | used only by the off-by-default R6 branch; SKILL.md confirmed mechanics |
| Vulcanus cadences 6 / 0.2 / 3 | `kits.py` | SKILL.md; asserted equal to `stage5_composition`'s frozen folds |
| measured-range limits 5 and 18 | `pooling.py` | 18 is test-tied to `type1_router.MAX_LINEAR_TARGETS` |
| skill levels 1–5 | `kits.py` | game rule |
| ×100 panel → percent | `adapters.py` | the router's unit conversion |
| CAP_TURNS + 1 | M-bound | the closed form's clock convention |

The scoreboard copies stage6_validate's own criteria and anchors. No residual factor exists anywhere.

## 10. Gates, before and after

| gate | result |
|---|---|
| `py -m wos_sim.formula_research.stage6_validate` | byte-identical to master (exit 1, the standing D6 / W6 FAILs) |
| `py -m wos_sim.backtest` | byte-identical to master (PASS, 39/39 ratchet) |
| `py -m pytest wos_sim/formula_research -q` | 77 passed (24 existing + 53 new) |
| tracked files | none changed; new paths only under `wos_sim/formula_research/` |

## 11. What R0 could not do

1. Reproduce the Vulcanus-defender count rows: the fold offset (design L18) is open.
2. Answer any battle the Gatot budget decides: the budget model is contradicted under HP mode, and only T2 / T3 can settle the shield mechanism.
3. Bound Lancer clocks into a Gatot: K(Lan→Inf) comes from the budget model itself.
4. Answer the two multi-class baseline rows, the hero-led Gatot rows (they need the FITTED S-curve), joiners, Norah, Gordon and the other heroes without a frozen kit.
5. Test C's normalisation: no in-corpus row does.
