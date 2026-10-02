# Engine calibration — THE governing rule (Martin, 2026-07-09) — DO NOT FIT TO NOISE

**This rule overrides every calibration decision below.**

Battle reports are exactly TWO kinds:

- **Type 1 — deterministic (NO proc skills).** Same inputs → same survivors/kills,
  every time (Lv/T1-T6 troops, or any battle with no hero/troop procs). The
  outcome is a KNOWN function of stats + mechanics with ZERO free parameters.
  **These are the ONLY legitimate calibration targets. Fit them EXACTLY — to a T,
  0 exceptions.**
- **Type 2 — has procs (Ambusher, Volley, Crystal Gunpowder, hero procs).** The
  report gives how MANY times each skill fired, never WHEN. One report is ONE
  sample of millions of proc-timing permutations — a SIGNAL, not ground truth.

**The rules:**
1. **If every Type 1 report fits, NO fudge factor may exist.** A fudge (a
   non-physical knob like an attacker-bias `def_k`, or a global clock scalar like
   `rate` that has not been derived from the battle rules) is an admission that a real
   mechanic is missing or wrong. FIX THE MECHANIC — never paper over it with a
   knob. Every knob must map to a real, stat-derived mechanic or be deleted.
2. **NEVER regression-fit / calibrate to a Type 2 report.** Treat it as a signal:
   reproduce the proc COUNTS, Monte-Carlo ≥10k runs, build the outcome
   distribution, and ask "is the real outcome inside it?" Inside (not "impossible")
   → **do NOTHING**, no calibration, no fudge. Only an IMPOSSIBLE outcome (outside
   the entire distribution) implicates the engine. A cluster of edge cases is NOT
   proof of a bug — you cannot conclude "the engine is wrong" from within-
   distribution samples.
3. **Never reason about real battles from synthetic equal-stat "mirrors."** Real
   reports NEVER have exactly-equal stats (each player's gear/island/expert/
   research differ), so mutual annihilation is not a real outcome to chase. Always
   capture BOTH sides' real Stat Bonuses (see the wos-battle-report skill).

Why this matters: we previously calibrated `def_k=0.45` to force-fit noisy Type-2
PvP winners, which BROKE the deterministic Type-1 mirror (engine 57% vs real
24%). That was fitting noise at the expense of ground truth. Phase plan: (1) nail
Type 1 with 0 fudge, (2) delete the Type-2 fudges, (3) validate Type 2 by
distribution only (start with single-skill reports where all proc permutations
are enumerable).

---

# Engine-change checklist — MANDATORY lab gate (redefined 2026-10-02)

> **Martin, 2026-10-02 — decision on the gate.** The previous back-test (G12) locked which of the 13 old real
> army battles (Jul 2025 – May 2026; chance-based skills, one sample each) the engine of 8 July 2026 happened
> to call right, and failed any change that lost one. That engine already contained fitted factors, so the gate
> protected them (a September attempt to remove the `def_k` fudge failed it). Martin's ruling, verbatim:
> **"Yes change the gate - no fudge factors should exist and that includes anything that predates my
> declaration of no fudge factors."** The gate now follows the rule at the top of this file: deterministic lab
> reports (Type 1) are the only blocking targets; real battles (Type 2) are report-only and may only raise the
> IMPOSSIBLE flag. The 2026-07-09 directive that every engine change must pass a back-test stands; only what it
> blocks on has changed.

**Any change to the engine or `TURN_PARAMS` MUST pass this before it is kept.**

## The one command

```
py -m wos_sim.backtest
```

It prints, in order, and the VERDICT depends on the first two only:
1. **Lab gate (BLOCKING)** — every row of the Type-1 corpus
   (`wos_sim/data/experiments/_corpus/TYPE1_CORPUS.json`) is turned into the two profiles the app would
   receive and answered by the PRODUCTION facade `wos_sim/predictor/api.py` (engine `turn`, deterministic router
   on: the router first, the army turn engine where it abstains; `wos_sim/lab_gate.py`). Counts per corpus
   family (folder) and per status: REPRODUCED / NOT REPRODUCED / NOT EXPRESSIBLE (reason printed).
2. **Ratchet** — `wos_sim/data/lab_baseline.json` lists the rows reproduced today.
3. **The 13 real army battles (REPORT ONLY)** — simulated win fraction of the real winner (n >= 200), median
   turns, displayed win %, the coin-flip flag column, the flag `IMPOSSIBLE` when the real winner wins **0** of the
   runs (the 07-09 rule: "outside the entire distribution"), and a line listing every **CONFIDENT WRONG
   headline** (displayed win % on the wrong side of 0.5 and not flagged as a coin flip: display honesty stays
   visible). Never affects the verdict.
4. **Composition magnitudes (REPORT ONLY, printed as before)** — the four hand-built Lv6 controlled
   matchups against their real survivor %. They are the legacy `exp*.json` lab rows, whose corpus rows record
   no tier (NOT EXPRESSIBLE in the lab gate), so they stay a printed table, not a blocking one.
5. **VERDICT: PASS / FAIL** (exit 0 / 1).

## REPRODUCED — the definition (also at the top of `wos_sim/data/lab_baseline.json`)

A corpus row is REPRODUCED when **every quantity it records, and that the facade can return, matches within
its recording precision**:

- **winner** — the facade names the recorded winner (displayed `p_win` > 0.5 = the attacker, < 0.5 = the
  defender; exactly 0.5 names nobody and is NOT reproduced);
- **turns** — the facade's median turn count (of the runs that agree with the winner it names) lies in the
  row's recorded interval (`turns_range`, or `[turns, turns]` when only `turns` is recorded) **widened by one
  whole turn on each side** (deaths land on whole turns); a row that records no turns is not scored on turns;
- **survivors**, each side, where recorded — **exactly** for whole-unit counts (the facade's count rounded to a
  whole unit equals the recorded integer); within half the displayed rounding step otherwise
  (`casualties.survivors_resolution` > 1; none in the current corpus).

Not scored, because the facade has no field for them: kills, the injured / lightly-injured split, skill
trigger counts. **NOT EXPRESSIBLE** = the row cannot be written as app inputs (a beast battle, a joiner's
skill level, no tier recorded, ...): it is neither scored nor a miss, and **a missing field is never
invented**. In particular a Stat Bonuses stat the report did not capture is **not** taken as base: the row is
NOT EXPRESSIBLE with the reason `panel stat not captured: <side> <stats>` (all four stats enter the damage or
hit points of the battle, so none is shown to be irrelevant). The one exception is the NanoMart ledger (70
rows), which records effective stats: its panel is their exact inversion on the catalog base (the forward
round trip `base x (1 + panel)` has to give every recorded stat back to its 3 printed decimals, panel on the
0.1 % grid; a row that fails is NOT EXPRESSIBLE), and its Lethality / Health rest on Martin's confirmation,
recorded in `NANOMART_EXPERIMENT_LEDGER.md`, that chief-panel Lethality and Health are 0 % in that corpus.
A hero skill level outside 1-5 is not a skill level and stays unrecorded; the corpus spelling `Norah` is the
catalog's `Nora`.
**Hero slots:** a captain sits in the slot of its own troop class when that class is deployed; a captain whose own
class is **not** deployed is moved into the deployed class's slot (a one-class side; `lab_gate._hero_slots`),
because the reports show its skills fired (Vulcanus in MuellerAlpaca, Seo-yoon in NanoMart, Patrick in H10); two
captains never share a slot.

## The rule (blocking)

- Run it **before** your change (record the numbers) and **after**.
- The verdict is **FAIL** if **any row listed in `lab_baseline.json` stops reproducing** (a listed row that has
  left the corpus counts as dropped: remove it from the baseline deliberately, never to make a change pass).
  A FAIL change is **not shippable** — fix the mechanic, never the baseline.
- A row that starts reproducing prints as **IMPROVED**; add it deliberately with
  `py -m wos_sim.backtest --accept-improved` (that command only ever ADDS ids). The reproduced count may only
  go **up**.
- The real battles never fail the gate. An `IMPOSSIBLE` flag on one of them is a signal to look at the
  engine (the 07-09 rule), not a veto and not a calibration target; never regression-fit them.
- Also enforced automatically: `regression.py` check #13 and `wos_sim/predictor/tests/test_lab_gate.py`.
  `py -m wos_sim.regression` and the pytest suite must stay green.

## The starting point (2026-10-02)

The corpus now holds **267 rows** (the 253 of the 2026-09-30 build plus the Health ladder H01-H11 and the
Ahmose Viper Formation ladder AV01-AV03; `build_corpus.py` registers both folders). The facade reproduces
**39 of the 209 scored rows (18.7 %)**; 170 are scored and missed; 58 are not expressible (27 of them because the
report did not capture a panel stat). By answering path: **37 of the 67 rows the deterministic router answers,
2 of the 142 the army turn engine answers** (it is known not to replay lab battles; most misses are the turn
count, then the survivors). Of the 14 new rows the router decides **H10 and H11** (winner and turns) and
the other twelve abstain and fall through to the army engine, which misses all their turns (H01-H09 also the
attacker's survivors; H06, H08, H09 also the winner). That is a minority, and it is the honest number the
ratchet starts from; nothing was adjusted to raise it. The four real battles with the IMPOSSIBLE flag at that
date are T12_05, RAW_01, RAW_03 and RAW_07 (report only).

## Why (do not skip)

Calibration is coupled: tuning a parameter to match the latest report can silently break battles that were
already reproduced. The back-test makes that damage impossible to miss, **on the evidence the 07-09 rule
allows to steer the engine** — deterministic reports reproduced with zero fudge — not on Type-2 samples.
`wos_sim/data/golden_baseline.json` is kept as a historical record of the retired winner lock; it is not a gate.

## Data the back-test covers

- **The Type-1 corpus** (`_corpus/TYPE1_CORPUS.json`; rebuild with `_corpus/build_corpus.py` after ingesting
  new reports): 267 rows at the 2026-10-02 rebuild. A folder must be registered in `FOLDER_PREFIXES` to enter.
  New rows enter automatically; they can only show as IMPROVED or as misses, never as a failure.
- **13 real battles** (`normalize_reports.golden_anchors`): 5 T12 PvP reports + 8 raw reports, report only.
- **4 controlled composition matchups**: report only.

When a NEW Type-1 report arrives: ingest it, rebuild the corpus, run the back-test; if the facade reproduces
it, add it with `--accept-improved`.
