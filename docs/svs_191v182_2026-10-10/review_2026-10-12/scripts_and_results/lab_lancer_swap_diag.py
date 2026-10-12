"""DIAGNOSTIC (report only, nothing fitted) beside lab_lancer_swap.py, same inputs, same CRN seeds:
  NONE        the KRS Lancer captain slot left EMPTY (no Karol, no replacement) -- what the lab credits Karol's kit with
  KAROL_S2CAT Karol with his Skill 2 read as the CATALOG codes it (enemy Lancer / Infantry damage TAKEN +30 / +25 %, a
              product factor) instead of the lab's wording reading (DAMAGE_DEALT_TO_CLASS: the damage-dealt pile against
              that class, ADDING with Aisling S1 and the joiners' damage-dealt rows).  heroes.DAMAGE_DEALT_TO_CLASS is
              patched in memory for this variant only; no file is changed.
Usage: py lab_lancer_swap_diag.py [n] [battle ids comma-separated]
"""
from __future__ import annotations

import copy
import io
import json
import statistics
import sys
import time

import lab_lancer_swap as sw
from wos_sim.formula_research.lab_engine import Options, adapters, heroes, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup


def run(b, role, variant, n):
    bb_in = copy.deepcopy(b)
    leads = bb_in[role]["lead_heroes"]
    slot = [k for k, v in leads.items() if v == "Karol"][0]
    saved = None
    if variant == "NONE":
        leads[slot] = None
    elif variant == "KAROL_S2CAT":
        saved = heroes.DAMAGE_DEALT_TO_CLASS.pop(("karol", "skill_2"))
    try:
        m = Matchup(serialize.profile_from_dict(bb_in["att"]), serialize.profile_from_dict(bb_in["def"]))
        bb = adapters.battle_from_real(m)
        krs_side = "attacker" if role == "att" else "defender"
        enemy_side = "defender" if role == "att" else "attacker"
        enemy_start = sum(u["count"] for u in bb["def_army" if role == "att" else "att_army"])
        krs_start = sum(u["count"] for u in bb["att_army" if role == "att" else "def_army"])
        wins, turns, killed, lost = 0, [], [], []
        rules = set()
        for s in range(n):
            r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"],
                         Options(seed=s, beyond_table="t10_standin"))
            wins += r.scored_winner == krs_side
            turns.append(r.turns)
            killed.append(enemy_start - r.survivors[enemy_side])
            lost.append(krs_start - r.survivors[krs_side])
            if s == 0 and variant == "KAROL_S2CAT":
                rules = {f"{v['status']}: {k[:200]}" for k, v in r.provenance.rules.items()
                         if "Karol skill_2" in k and krs_side in k}
    finally:
        if saved is not None:
            heroes.DAMAGE_DEALT_TO_CLASS[("karol", "skill_2")] = saved
    ts = sorted(t for t in turns if t is not None)
    return {"win_share": wins / n, "median_turns": ts[len(ts) // 2] if ts else None,
            "enemy_killed_mean": statistics.mean(killed), "krs_lost_mean": statistics.mean(lost),
            "enemy_start": enemy_start, "krs_start": krs_start, "karol_s2_rules": sorted(rules)}


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    ids = sys.argv[2].split(",") if len(sys.argv) > 2 else sw.GARRISONS + sw.RALLIES
    battles = {b["id"]: b for b in sw.er.build()}
    res = {}
    for bid in ids:
        b = battles[bid]
        role = sw.krs_role(b)
        res[bid] = {}
        for v in ("NONE", "KAROL_S2CAT"):
            t0 = time.time()
            res[bid][v] = x = run(b, role, v, n)
            print(f"{bid} {role} {v:12s} win {x['win_share']:.2f} turns {x['median_turns']} killed "
                  f"{x['enemy_killed_mean']:,.0f} lost {x['krs_lost_mean']:,.0f} ({time.time() - t0:.1f}s)", flush=True)
        json.dump(res, io.open(sw.OUT / f"lab_lancer_swap_diag_{n}_{ids[0]}.json", "w", encoding="utf-8"), indent=1,
                  ensure_ascii=False, default=str)


if __name__ == "__main__":
    main()
