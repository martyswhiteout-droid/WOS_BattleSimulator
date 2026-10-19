"""Stage 8R / R1 -- the Type-1 router's law call, answered by the lab engine.

`router_battle` returns the dict shape of stage5_composition.predict_battle -- winner, turns, att_deaths,
def_deaths, survivors, flags, capped, gatot_abstain -- so the router's validity guards, coin-flip relabel and
notes run unchanged (R1 changes the engine, not the display), plus:

    battle                                  the TWO-SIDED battle's own reading (winner, turns, survivors)
    battle_att_deaths / battle_def_deaths   the casualties of the two-sided battle
    answer_att_deaths / answer_def_deaths   the casualties of the reading answered (the battle's when it
                                            agrees with the clocks, else the clocks')
    clock_reading                           the reading of the two independent clocks (winner, turns, abstain)
    provenance                              `provenance_summary` of every run behind the answer

What comes from where:
  * the TWO-SIDED turn loop, default reading (HP mode, the measured pooling regimes and rule C beyond them,
    the Gatot budget off), with the router's own rule for a Gatot whose copy a profile cannot carry
    (`gatot_unresolved="frozen"`: the stage-6.5 rule, so the router's domain does not widen in R1).
  * att_deaths / def_deaths: each side's INDEPENDENT death clock -- a one-direction run in which the other
    side does not fire.  These are exactly the closed form's two timelines (a dealer at full strength), and
    they are what the router's clock margin, coin-flip gap and abstain notes report ("the law's clocks").
    They may run past the 1500-turn cap (no winner is read from them): a clock runs until its target is
    wiped, jumping exactly over whole periods of its per-turn damage (engine._fast_forward), or reports
    never.

THE ROUTER'S READING (rule A, eval-R1 condition 2, 2026-10-02).  The note quotes the two independent clocks,
so every reason the router gives is read from THOSE clocks: the winner its validity guards judge is the
side whose clock kills first (a tie and the cap as the closed form: the attacker wins a tie, both clocks
past 1500 = the defender at 1500; the cap MEASURED again 2026-10-17, B00007 / B00021), and a Gatot target raced
NAIVELY (shield-free, a lower bound) abstains when that naive clock is the shorter one (stage5_composition.predict_battle
part (i)) -- the shield is a flat absorb once per turn for the whole shielded class (form MEASURED 2026-10-10 and on
3A / 3B / 3C 2026-10-17), its size SUPPORTED (about 0.41-0.45 T1 Infantry a turn at Mueller's level 2, about 0.50 at
Alpaca's level 3: 3D, B00048, 2026-10-19, her levels unread and her level-3 burst factor 3-6 % above face value; applied
after Defense), its growth with level and Attack OPEN (the text's x1.58 disfavoured on one instrument, a constant not
excluded; engine.py), so the abstain "gatot_shield_mechanism_unknown" stays, under its name.  The two-sided
battle gives the answer -- winner, turns, survivors, losses -- where it agrees with the clocks, which it
always does with one unit a side (the router validates nothing else): a unit fires at full strength until
it dies, so each side's battle clock IS its independent clock.  With several units a side, HP mode makes a
side lose output as its troops die and the battle can be won by the side whose clock is the LONGER one;
then the top-level answer is the clocks' reading (the router's guards abstain on every multi-unit side)
and the battle's verdict is recorded in `battle` and as a provenance flag -- never in the note.
"""
from __future__ import annotations

import math
from dataclasses import replace

from . import sources
from .engine import CAP_TURNS, Options, simulate
from .provenance import CELL_LEVEL, Provenance

LEVELS = ("measured", "measured_model_conditional", "derived", "extrapolated", "fitted")


def router_options(count_law="linear_unless_gatot") -> Options:
    """The router's reading.  R4: troop_skills=False -- the troop layer is NOT wired into the app's answers (the only
    troop skill inside the router's domain is Bands of Steel on T7 Infantry, which applies against a Lancer attacker:
    no corpus row tests that pair, so wiring it is an owner-visible decision for later)."""
    return Options(count_law=count_law, gatot_unresolved="frozen", troop_skills=False)


def _timeline(run, side):
    """The deaths of `side` ("att" | "def") in a one-direction clock run; None when that direction abstains
    or its target is never wiped."""
    if run.winner == "uncertain" and run.abstain is not None and run.turns is None:
        return None
    if run.wipe_turn.get(side) is None:
        return None
    return list(run.att_deaths if side == "att" else run.def_deaths)


def clock_reading(att_deaths, def_deaths, naive_into_att=None, naive_into_def=None) -> dict:
    """The reading of the two INDEPENDENT clocks -- stage5_composition.predict_battle's own rules, applied to
    the lab engine's one-direction runs: part (i) first (a naive dealer's clock into a Gatot target is a lower
    bound, so the call abstains when that clock is the shorter one), then the cap (both clocks past 1500 = the
    defender at 1500), then the shorter clock wins, a tie to the attacker.  A clock that never ends (None)
    counts as infinitely long.  `naive_into_att`: the abstain flag of the defender's naive race into the
    attacker (the closed form's fl1), `naive_into_def` the attacker's (fl2)."""
    a = att_deaths[-1][0] if att_deaths else math.inf          # the attacker army's death (the defender's clock)
    d = def_deaths[-1][0] if def_deaths else math.inf
    if naive_into_att and a <= d:
        return {"winner": "uncertain", "turns": None, "abstain": {
            "flag": naive_into_att, "direction": "defender_kills_attacker",
            "M_bound_ge": d / a if a > 0 else math.inf}}
    if naive_into_def and d <= a:
        return {"winner": "uncertain", "turns": None, "abstain": {
            "flag": naive_into_def, "direction": "attacker_kills_defender",
            "M_bound_ge": a / d if d > 0 else math.inf}}
    if min(a, d) > CAP_TURNS:
        return {"winner": "defender", "turns": CAP_TURNS, "capped": True, "abstain": None}
    if d <= a:
        return {"winner": "attacker", "turns": d, "capped": False, "abstain": None}
    return {"winner": "defender", "turns": a, "capped": False, "abstain": None}


def router_battle(att_army, def_army, att_kit=None, def_kit=None, *, count_law="linear_unless_gatot") -> dict:
    opt = router_options(count_law)
    res = simulate(att_army, def_army, att_kit, def_kit, opt)
    att_clock = simulate(att_army, def_army, att_kit, def_kit,
                         replace(opt, directions=("def",), until_wiped=True))
    def_clock = simulate(att_army, def_army, att_kit, def_kit,
                         replace(opt, directions=("att",), until_wiped=True))
    prov = Provenance()
    for r in (res, att_clock, def_clock):
        prov.merge(r.provenance)
    att_deaths, def_deaths = _timeline(att_clock, "att"), _timeline(def_clock, "def")
    out = {
        "att_deaths": att_deaths,
        "def_deaths": def_deaths,
        "battle_att_deaths": list(res.att_deaths),
        "battle_def_deaths": list(res.def_deaths),
        "lab_result": res,
    }
    att_total = sum(u["count"] for u in att_army)
    def_total = sum(u["count"] for u in def_army)

    def finish(abstain=None):
        out["flags"] = sorted(prov.flags)
        out["provenance"] = provenance_summary(prov, abstain=abstain)
        return out

    if res.winner == "uncertain" and res.turns is None:        # abstained at set-up: no clock, no battle
        out.update({"winner": "uncertain", "turns": None, "survivors": None, "capped": False,
                    "gatot_abstain": res.abstain})
        return finish(res.abstain)
    battle = {"winner": res.winner, "turns": res.turns, "capped": res.capped, "abstain": res.abstain,
              "survivors": dict(res.survivors)}
    out["battle"] = battle
    clock = clock_reading(att_deaths, def_deaths, att_clock.naive.get("def"), def_clock.naive.get("att"))
    out["clock_reading"] = clock
    battle_winner = "uncertain" if res.winner == "uncertain" else res.scored_winner
    if battle_winner != clock["winner"]:
        prov.flag(f"router reads the clocks (R1 rule A): the two-sided HP-mode battle gives "
                  f"{battle_winner} at turn {res.turns}, the independent clocks give {clock['winner']}")
    if clock["winner"] == "uncertain":
        out.update({"winner": "uncertain", "turns": None, "survivors": None, "capped": False,
                    "gatot_abstain": clock["abstain"]})
        return finish(clock["abstain"])
    if res.winner == "uncertain":                              # the battle's own naive guard, not the clocks'
        out.update({"winner": "uncertain", "turns": None, "survivors": None, "capped": False,
                    "gatot_abstain": res.abstain})
        return finish(res.abstain)
    winner = clock["winner"]
    total = att_total if winner == "attacker" else def_total
    if winner == res.scored_winner:
        # the answer is the battle's (equal to the clocks' with one unit a side)
        left = res.survivors["attacker" if winner == "attacker" else "defender"]
        out.update({"winner": winner, "turns": res.turns, "capped": res.capped,
                    "survivors": {"winner_units_left": left, "winner_units_total": total},
                    "answer_att_deaths": list(res.att_deaths), "answer_def_deaths": list(res.def_deaths)})
    else:
        # the readings disagree (HP mode, several units a side): the clocks' reading, as the closed form
        own = (att_deaths if winner == "attacker" else def_deaths) or []
        lost = sum(1 for t, _cls in own if t <= clock["turns"])
        out.update({"winner": winner, "turns": clock["turns"], "capped": clock["capped"],
                    "survivors": {"winner_units_left": total - lost, "winner_units_total": total},
                    "answer_att_deaths": list(att_deaths or []), "answer_def_deaths": list(def_deaths or [])})
    return finish(None)


# =========================================================================== the provenance summary
def provenance_summary(prov: Provenance, abstain=None) -> dict:
    """JSON-ready summary carried by the Forecast (not serialized to the UI in R1): cells by level, rules
    and their status, the source rows of every cell / count rule used, the headline flags."""
    reg = sources.registry()
    cells = {}
    by_level = {lv: [] for lv in LEVELS}
    src, con = {}, {}
    for key, c in sorted(prov.cells.items()):
        ids = reg["cells"].get(key)
        cells[key] = {"value": c["value"], "status": c["status"], "level": c["level"],
                      "source_rows": len(ids) if ids else 0}
        by_level[CELL_LEVEL[c["status"]]].append(key)
        if ids:
            src[key] = sorted(ids)
    for rk in sources.rule_keys(prov.rules):
        ids = reg["cells"].get(rk)
        if ids:
            src[rk] = sorted(ids)
        cids = reg["construction"].get(rk)
        if cids:
            con[rk] = sorted(cids)
    out = {
        "engine": "lab_engine (Stage 8R R1)",
        "law_version": "stage6.7",
        "rollup": prov.rollup(),
        "cell_level": prov.cell_level(),
        "all_cells_measured": prov.all_cells_measured,
        "all_rules_measured": prov.all_rules_measured,
        "confident_headline_allowed": prov.confident_headline_allowed,   # stored; the display does not use it in R1
        "cells": cells,
        "cells_by_level": {k: v for k, v in by_level.items() if v},
        "rules": {name: r["status"] for name, r in sorted(prov.rules.items())},
        "flags": sorted(prov.flags),
        "sources": src,
        "construction": con,
        "abstain": (abstain or {}).get("flag") if abstain else None,
        "cap_turns": CAP_TURNS,
    }
    return out


def add_rule(summary: dict, name: str, status: str) -> None:
    """Record a rule the ROUTER applied (its validity guards) in a summary; demotes the headline flags."""
    if summary is None:
        return
    summary["rules"][name] = status
    summary["all_rules_measured"] = all(s == "MEASURED" for s in summary["rules"].values())
    summary["confident_headline_allowed"] = summary["all_cells_measured"] and summary["all_rules_measured"]


def source_hits(summary: dict, row_id: str) -> list:
    """[(key, n_rows, kind)] for a corpus row: the cells / rules of THIS answer that were solved from
    (SOURCE) or constructed with (CONSTRUCTION) that row."""
    if not summary:
        return []
    hits = [(k, len(ids), "SOURCE") for k, ids in summary.get("sources", {}).items() if row_id in ids]
    hits += [(k, len(ids), "CONSTRUCTION") for k, ids in summary.get("construction", {}).items() if row_id in ids]
    return sorted(hits)
