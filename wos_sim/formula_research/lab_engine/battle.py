"""Stage 8R / R0 -- one battle answered by the engine's default reading, with every live branch reported
side by side.  The default answer never takes a branch's number.

Default reading (2026-10-02 review + eval-R0 applied): HP mode; P(N) measured where measured and the C rule
beyond (exponent SUPPORTED, normalisation ASSUMED); NO Gatot budget (the shield is a flat absorb once per turn for
the whole shielded class -- the form MEASURED, design v2.8 and the 2026-10-17 tests 3A / 3B / 3C; its size SUPPORTED,
about 0.41-0.45 T1 Infantry a turn at Mueller's level 2 and about 0.50 at Alpaca's level 3 (3D, B00048, 2026-10-19: her
levels never read from a page, her level-3 burst factor 3-6 % above face value), applied after Defense; its growth with
level and Attack OPEN (the text-sized x1.58 disfavoured on one instrument, a constant not excluded): a naive lower-bound
clock under the monotonicity guard, the abstain flag and its name kept); the FITTED hero-led S-curve OFF; stage-6.7 averaged
folds; R3's composition (front-class absorption, HP-limited overflow, the stage-5 tanking / mop-up only in the
measured duo regime; engine.py "TARGET-SIDE REGIMES"); the stage-6 cells; target curses cross-class (2026-10-17,
`Options.curse_coverage`: the own-class reading is a branch the caller may run, never reported here by default --
8A rejected it).

Branches (each a full re-simulation; only run where it can matter):
  closed_form          stage5_composition.predict_battle replicated EXACTLY (dealers at starting count,
                       literal sqrt(N), budget at the starting volley, S-curve on, capped marker as damage)
                       -- the proof that the turn loop IS the law wherever the law's shortcuts do not bite
  pool_L_diagnostic    linear pooling beyond the measured range (refuted; printed, never an answer)
  pool_C_side_scope    C pooled over a multi-stack dealer SIDE (shared by count) instead of per class (R3 default)
                       / per stack (R0 / R2); class vs side scope is ASSUMED (the pooling-scope ladder decides)
  gatot_budget_start   the Gatot budget absorb with the volley at its STARTING count (the convention B was
                       solved in; replication of the frozen kit, model-conditional)
  gatot_budget_live    the same budget with the volley at its LIVE count (contradicted on F_MM_33,
                       F_Lan_67, 205v1: they cap)
  gatot_s_curve_fitted the FITTED hero-led S-curve switched on (rows that need it: "needs a fitted piece")
  fold_cadence         Vulcanus folds turn by turn instead of averaged
  hp_limited           per-class HP overflow instead of the stage-5 composition algorithm (R0 branch: run only
                       when the base reading is the stage-5 dispatch, composition="stage5")
  stage5_composition   (R3) the R0 / R2 composition reading -- the stage-5 tanking + mop-up for every multi-unit
                       side that is not a one-class non-Gatot side -- next to R3's front absorption
  front_hp             (R3) HP-limited overflow in the duo regime too (C pooling), next to the measured cadence
                       reading: the two readings the owner's T6b decides between
  derived_r6           the two disabled R6 candidate readings (passive-corrected K, hidden-base m(tau))
"""
from __future__ import annotations

from dataclasses import replace

from .engine import Options, Result, simulate
from .provenance import Provenance


def summary(res: Result) -> dict:
    return {"winner": res.winner, "scored_winner": res.scored_winner, "turns": res.turns,
            "survivors": dict(res.survivors), "capped": res.capped,
            "abstain": (res.abstain or {}).get("flag") if res.abstain else None}


def same_outcome(a: Result, b: Result) -> bool:
    return (a.winner == b.winner and a.turns == b.turns and a.survivors == b.survivors
            and a.capped == b.capped)


def run_battle(att_army, def_army, att_kit=None, def_kit=None, *, options: Options | None = None,
               unmodelled: dict | None = None, branches: bool = True) -> dict:
    base = options or Options()
    res = simulate(att_army, def_army, att_kit, def_kit, base)
    prov = Provenance()
    for role, items in (unmodelled or {}).items():
        for it in items:
            prov.rule(f"{role}: {it}", "UNMODELLED", "no frozen kit models it; the turn loop runs without it")
    prov.merge(res.provenance)
    out = {"result": res, "provenance": prov, "branches": {}}
    if not branches:
        return out
    br = out["branches"]
    br["closed_form"] = simulate(att_army, def_army, att_kit, def_kit,
                                 replace(base, dealer_output="start", pooling_branch="sqrt", gatot_s_curve=True,
                                         gatot_budget="start", cap_sentinel_as_damage=True, composition="stage5",
                                         pool_scope="stack"))
    if res.beyond_measured_pooling:
        br["pool_L_diagnostic"] = simulate(att_army, def_army, att_kit, def_kit, replace(base, pooling_branch="L"))
    if res.multi_stack_beyond:
        br["pool_C_side_scope"] = simulate(att_army, def_army, att_kit, def_kit, replace(base, pool_scope="side"))
    if res.gate_engaged:
        br["gatot_budget_start"] = simulate(att_army, def_army, att_kit, def_kit,
                                            replace(base, gatot_budget="start"))
        br["gatot_budget_live"] = simulate(att_army, def_army, att_kit, def_kit,
                                           replace(base, gatot_budget="live"))
    if res.abstain and res.abstain.get("flag") == "needs_fitted_piece":
        br["gatot_s_curve_fitted"] = simulate(att_army, def_army, att_kit, def_kit,
                                              replace(base, gatot_s_curve=True))
    kits_ = [k for k in (att_kit, def_kit) if k]
    if base.apply_kits and base.fold_mode == "average" and any(k.get("vulcanus") for k in kits_):
        br["fold_cadence"] = simulate(att_army, def_army, att_kit, def_kit, replace(base, fold_mode="cadence"))
    if base.composition == "stage5":
        if _has_untested_backline(att_army, att_kit) or _has_untested_backline(def_army, def_kit):
            br["hp_limited"] = simulate(att_army, def_army, att_kit, def_kit,
                                        replace(base, composition="hp_limited"))
    elif base.composition in ("front", "front_hp"):
        regs = set(res.regimes.values())
        if regs & {"front", "tanking"}:
            br["stage5_composition"] = simulate(att_army, def_army, att_kit, def_kit,
                                                replace(base, composition="stage5"))
        if base.composition == "front" and "tanking" in regs:
            br["front_hp"] = simulate(att_army, def_army, att_kit, def_kit, replace(base, composition="front_hp"))
    if res.provenance.cell_level() in ("derived", "extrapolated"):
        r6 = simulate(att_army, def_army, att_kit, def_kit, replace(base, cells_mode="derived_r6"))
        if any(c["status"].startswith("derived_") for c in r6.provenance.cells.values()):
            br["derived_r6"] = r6
    return out


def _has_untested_backline(army, kit) -> bool:
    classes = {u["cls"] for u in army}
    return len(classes) > 1 and not (kit and kit.get("gatot"))
