R0: ACCEPT WITH CONDITIONS

# STAGE 8R / R0, evaluation (eval-R0, 2026-10-02)

I evaluated the uncommitted worktree `agent-a38883ac0913ae879` on master `96c9f1c`. My scripts and outputs are in the session scratchpad, under `stage8r/eval_r0/`:
- `indep_check.py` and `indep_check.out.txt`: my own loop. It does not import `lab_engine` or `stage5_composition`.
- `sb_eval.txt` and `sb_eval.json`: the scoreboard re-run.
- gate outputs from this worktree (`wt_*`) and from a clean `git archive 96c9f1c` (`m_*`).

## Reproduction

The scoreboard (`--rows`) prints every number in the builder's report:
- replication: gate path 209/209; validator path 258/258 under both count laws;
- gate path: 62 rows reproduced by the engine, 53 by the closed form;
- acceptance (a): 37 of the 37 baseline rows in the domain reproduce;
- acceptance (b): 19 of 19 kit-free rows;
- 9 rows gained, none lost.

`pytest wos_sim/formula_research`: 70 passed.

The replication is real. `predict_battle` is never called. The turn loop integrates rational (`Fraction`) accumulators on its own. It does share `_gatot_gate_rate`, `_hero_folds`, `_gatot_resolve` and the tanking and mop-up constants with the closed form, so the replication proves the timing and composition logic, not those shared functions.

No literal or residual factor is outside the builder's list. Nothing in `lab_engine` reads an observed outcome (`sources.py` reads outcomes only to tag source rows). The S-curve is off by default; rows that need it abstain and are not counted. L appears only as a branch. Each budget B is keyed by its Gatot copy.

## Findings

No finding is a BLOCKER.

### MAJOR

**M1. The cap sentinel is added as damage (`engine.py:349-359`).**
- When a gate is capped, `_gatot_gate_rate` returns the clock sentinel 1/(CAP+1) (`stage5_composition.py:368-372`). The turn loop adds it to the HP accumulator as if it were damage.
- My loop gets the builder's live-volley numbers (1048 / 1020 / 861) only when it adds the sentinel. With zero damage instead, the live reading caps F_MM_33, F_Lan_67 and 205v1, which gives the wrong winner on all three.
- So report §7a ("186 → 1048 …, never flips a status") is an artifact of this bug.
- The same leak is latent in the default for multi-unit Gatot-led fronts: the first tanking factor 33/78 × 1501 gives a death at turn 636 (inherited from the closed form).
- The test at `test_lab_engine.py:290-297` only checks `turns != 186`, so it does not catch this.

**M2. Under HP mode the budget model contradicts its own source rows.**
- My scan covered every B′ and every dealer-death clock that each pair's recorded casualties allow, with live dealer counts. No B′ reproduces:
  - F_MM_33 / F_MM_32;
  - F_Lan_67 / F_Lan_66;
  - 205v1 / 204v1.
- Only M_MM_22 / M_MM_21, where no dealer dies, is feasible (246 points).
- Yet the default labels the gate's linear volley pooling MEASURED (`engine.py:292-296`, `pooling.py:55`) and records HP mode as MEASURED, while switching HP mode off for Gatot targets only.
- Design §4.4 says such rows are "Gatot shield mechanism unknown", and that a pooling rule which depends on the target's hero is a fit.
- The acceptance numbers are unaffected, because the gate path never engages the budget.

**M3. The headline flag ignores rule status (`provenance.py:108-114`).**
- `confident_headline_allowed` checks only cells, FITTED and UNMODELLED. On the gate path it is True for 38 rows that do not reproduce.
- 13 of those 38 have the wrong winner: SetC 2v2 Infantry, 10v10, the T1/T2/T3/T6 Infantry mirrors (with Seo-yoon against Vulcanus), Exp4 ×3, SetA and SetB, the 1v1 MM→Inf row, and the 151127 row.
- Design §4.9 requires every cell and every rule to be MEASURED. Rule C (SUPPORTED), the ASSUMED rules and the DERIVED Vulcanus folds (the open L18 offset) must all demote the answer.

**M4. Rule C is labelled SUPPORTED, but no reproduced row tests its normalisation.**
- In my loop, c = 20, c = 50 and c = min(N0) give the same survivors on all 8 gained rows I swept. The normalisation c = min(N_a0, N_b0) is therefore not tested by these rows.
- These rows pin only √(own live count), HP mode, and c ≳ 20.
- Every row that could pin c misses in the engine: the 5 Vulcanus-clocked N v 200 rows, SetC 2v2 Infantry and Lancer, and 10v10. Three of them have the wrong winner.

### MINOR

- **m1. Mixed-tier stacks of one class.**
  - Tanking regime: the target is always `fronts[0]`, and its dead count passes n0 (`engine.py:385, 437`).
  - Linear regime: overflow beyond a stack's last troop is dropped (`engine.py:421-430`).
  - No corpus row has this shape; it matters from R3 on.
- **m2. C per stack is not split-invariant.** Two 1-unit stacks out-fire one 2-unit stack. The builder flagged this as a branch.
- **m3. The design copy cites scripts that are not in the repo.** `STAGE8R_DESIGN.md` refers to probe and review scripts that exist only in a scratchpad (guardrail 1).
- **m4. `sources.py` does not tag the source rows of the count rules.** There is no entry for C, `sqrt_measured` or the linear-target rule, so the SOURCE column reads 0 for NanoMart.
- **m5. The C6 check compares the engine with the law, not with the observation.** Under the whole-turn rule the beasts land 2 turns late (the builder disclosed this).

## Recomputed rows (my own loop vs the engine)

| row | mine | engine | observed |
|---|---|---|---|
| NanoMart_250_NoHero (gained) | att t305, 109/0 | att t305, 109/0 | att, 109/0 |
| NanoMart_300_NoHero / 100_NoHero | 178/0 t259; 0/149 t212 | same | same |
| MuellerMiniMart_1v1_T6 v T1 Inf, Vulcanus (1v1, kit-free) | 13.72 → att t14 | att t14 | 12–14 |
| NanoMart_1v1_T2 v T1 Inf, Seo-yoon L3 + Vulcanus (baseline) | 178.49 → att t179 | att t179 | 177–179 |
| AlpacaMueller_22v1 (Gatot gate) | d1 9.2694, net +1.976 → t147 | t147 | 147 (source of B) |
| LabRat_33v1 (Gatot gate) | start t186, 31 survivors; live CAP | t186, 31 | t186, 30 |

All the Seo-yoon N v 200 rows also match the engine exactly.

## Gates

Comparing this worktree with a clean `96c9f1c`:

| gate | result | exit code |
|---|---|---|
| `py -m wos_sim.backtest` | byte-identical (md5 b48471a8…), PASS | 0 |
| `py -m wos_sim.formula_research.stage6_validate` | byte-identical (md5 cc8e5cf3…) | 1 (the standing D6 / W6 FAILs) |

`git status` shows only the 5 new paths, all under `formula_research/`.

## Ruling on question 5 (ratchet)

**The four NoHero rows are fit sources and must be tagged SOURCE.** probe03 PART 1 chose the exponent by grid best fit on NanoMart_100/200/250/300_NoHero ("joint best p=0.50"). Under ratchet rule 1 those rows are SOURCE for rule C and must stay out of the protected set; that covers 3 of the 9 gained rows. SetC 2v2 and 10v10 are construction rows too: rv04 set their clock to the observed 1v1 band, assuming the kits cancel.

**The five Seo-yoon rows are genuinely out of sample, for the exponent only.** They may be protected, labelled as evidence for √(live n) with a symmetric constant plus HP mode, not for min(N0).

**No out-of-sample evidence for C's normalisation remains inside the corpus.** The engine applies the frozen folds and gets the wrong winner on SetC Infantry, SetC Lancer and 10v10. That removes the review's clocked support; even rv04's own favourable setup missed 10v10 (421 against 402–404). The rule should read: "exponent SUPPORTED (5 out-of-sample rows), normalisation ASSUMED". Only the v9 duration ratios, once ingested at R4b, could test min().

## Ruling on question 6 (Gatot starting-count convention)

**Keeping "start" is not honest as currently framed.** It is the only reading under which the linear budget model survives, and physically it means that dead dealers keep firing. Under live counts the data reject the budget model (M2); the builder's "data cannot decide" is wrong.

**The honest labelling** is "budget model contradicted under HP mode on F_MM_33, F_Lan_67 and 205v1", with those rows reported as "Gatot shield mechanism unknown" (design §4.4). "Start" may stay as a labelled replication branch.

**What decides it:** T2 / T3. One battle would do: 33 × T3 MM against FarSeer with only Health and Defense raised. Start predicts 186 turns unchanged; any HP-mode reading predicts a change.

## Conditions for committing

1. **Fix the sentinel.** A capped gate must add zero HP damage. Correct report §7a and §12.2, and add a test on the winner of the live branch.
2. **Re-label the Gatot budget gate.** Mark it model-conditional and contradicted (not MEASURED). Then either apply design §4.4's "mechanism unknown" in the default, or record Martin's explicit decision to keep the gate.
3. **Make the headline flag follow design §4.9.** Every cell and every rule must be MEASURED. Add a test using a wrong-winner row such as SetC 2v2.
4. **Tag the count-rule sources and re-grade C.** In `sources.py`, mark the NoHero N v 200 rows as SOURCE of rule C, and SetC 2v2 and 10v10 as construction rows. In `pooling.regime_rule` and the report, change the C label to "exponent supported, normalisation ASSUMED".
5. **Make the design's numbers re-runnable.** Commit the design's probe and review scripts with `STAGE8R_DESIGN.md`, or mark those numbers as not re-runnable from the repo.
