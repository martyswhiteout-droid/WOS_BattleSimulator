"""DIAGNOSTIC (report only, nothing fitted): the widget term the plain swap leaves in the panel.

The displayed panel is final (widgets inside).  On the KRS rallies it carries "Rally Troops' Attack 15" (OBSERVED,
SPECIAL_BONUSES.csv, all six KRS rallies) -- Karol's rally widget in the catalog (Rally Attack +15 %); their garrisons
carry no Karol widget (Karol has none for garrison).  A replacement brings its own widget (catalog, max level, +15 %):
Dominic Rally Lethality, Ursar Rally Attack (= Karol's), Estrella Garrison Attack, Flora Garrison Health.
Form (register row 15, MEASURED): a captain's widget is a factor on the WHOLE stat, (1 + panel) x (1 + w), side-wide,
role-gated.  The size for the hypothetical captain is the catalog's max +15 % (ASSUMED: that account owns the gear at max,
as the Karol account's +15 rally line says it does for Karol).

Variants (only where the widget differs from Karol's):
  garrison  Estrella_W: Attack x 1.15 on every class      Flora_W: Health x 1.15 on every class
  rally     Estrella_W / Flora_W: Attack / 1.15 (Karol's line removed, none added)
            Dominic_W: Attack / 1.15 and Lethality x 1.15
Usage: py lab_lancer_swap_widget.py [n] [battle ids]
"""
from __future__ import annotations

import copy
import io
import json
import statistics
import sys
import time

import lab_lancer_swap as sw
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup

CLASSES = ("Infantry", "Lancer", "Marksman")
W = 0.15


def widget_variants(role):
    if role == "def":
        return {"Estrella_W": ("Estrella", {"Attack": 1 + W}), "Flora_W": ("Flora", {"Health": 1 + W})}
    return {"Estrella_W": ("Estrella", {"Attack": 1 / (1 + W)}), "Flora_W": ("Flora", {"Attack": 1 / (1 + W)}),
            "Dominic_W": ("Dominic", {"Attack": 1 / (1 + W), "Lethality": 1 + W})}


def run(b, role, hero, factors, n):
    bb_in = copy.deepcopy(b)
    side = bb_in[role]
    slot = [k for k, v in side["lead_heroes"].items() if v == "Karol"][0]
    side["lead_heroes"][slot] = hero
    for cls in CLASSES:
        for stat, f in factors.items():
            key = f"{cls}|{stat}"
            side["panel"][key] = (1.0 + side["panel"][key]) * f - 1.0
    m = Matchup(serialize.profile_from_dict(bb_in["att"]), serialize.profile_from_dict(bb_in["def"]))
    bb = adapters.battle_from_real(m)
    krs_side = "attacker" if role == "att" else "defender"
    enemy_side = "defender" if role == "att" else "attacker"
    enemy_start = sum(u["count"] for u in bb["def_army" if role == "att" else "att_army"])
    krs_start = sum(u["count"] for u in bb["att_army" if role == "att" else "def_army"])
    wins, turns, killed, lost = 0, [], [], []
    for s in range(n):
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"],
                     Options(seed=s, beyond_table="t10_standin"))
        wins += r.scored_winner == krs_side
        turns.append(r.turns)
        killed.append(enemy_start - r.survivors[enemy_side])
        lost.append(krs_start - r.survivors[krs_side])
    ts = sorted(t for t in turns if t is not None)
    return {"win_share": wins / n, "median_turns": ts[len(ts) // 2] if ts else None,
            "enemy_killed_mean": statistics.mean(killed), "krs_lost_mean": statistics.mean(lost),
            "enemy_start": enemy_start, "krs_start": krs_start, "factors": factors}


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    ids = sys.argv[2].split(",") if len(sys.argv) > 2 else sw.GARRISONS + sw.RALLIES
    battles = {b["id"]: b for b in sw.er.build()}
    res = {}
    for bid in ids:
        b = battles[bid]
        role = sw.krs_role(b)
        res[bid] = {}
        for name, (hero, factors) in widget_variants(role).items():
            t0 = time.time()
            res[bid][name] = x = run(b, role, hero, factors, n)
            print(f"{bid} {role} {name:11s} win {x['win_share']:.2f} turns {x['median_turns']} killed "
                  f"{x['enemy_killed_mean']:,.0f} lost {x['krs_lost_mean']:,.0f} ({time.time() - t0:.1f}s)", flush=True)
        json.dump(res, io.open(sw.OUT / f"lab_lancer_swap_widget_{n}_{ids[0]}.json", "w", encoding="utf-8"),
                  indent=1, ensure_ascii=False, default=str)


if __name__ == "__main__":
    main()
