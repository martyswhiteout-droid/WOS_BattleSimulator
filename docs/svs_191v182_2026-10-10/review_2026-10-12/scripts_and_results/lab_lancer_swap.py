"""DIAGNOSTIC (report only, nothing fitted): the lab engine's counterfactual for the KRS side's Lancer captain slot.

For every SvS 191 v 182 battle in which a KRS side fielded Karol, Karol is replaced in that side's lead_heroes by
Dominic / Ursar / Estrella / Flora; the panel (which already carries Karol's Lancer-slot hero block and, on a rally,
possibly his widget), the troops, tiers, T12 levels, joiners and the enemy are unchanged.  Lab engine:
adapters.battle_from_real + simulate, Options(beyond_table="t10_standin"), seeds 0..n-1 (the same CRN seeds for every
variant).

Usage: py lab_lancer_swap.py [n] [battle ids comma-separated]
"""
from __future__ import annotations

import copy
import importlib.util
import io
import json
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(r"E:/WOS/Battle Simulator")
sys.path.insert(0, str(ROOT))
OUT = Path(__file__).resolve().parent

spec = importlib.util.spec_from_file_location("engine_replay", ROOT / "docs" / "svs_191v182_2026-10-10" / "engine_replay.py")
er = importlib.util.module_from_spec(spec)
spec.loader.exec_module(er)

from wos_sim.formula_research.lab_engine import Options, adapters, simulate  # noqa: E402
from wos_sim.predictor import serialize  # noqa: E402
from wos_sim.predictor.profiles import Matchup  # noqa: E402

GARRISONS = ["B00002", "B00003", "B00005", "B00006", "B00007", "B00008", "B00009", "B00010", "B00018", "B00019",
             "B00020", "B00021"]
RALLIES = ["B00014", "B00022", "B00023", "B00024", "B00025", "B00026"]
VARIANTS = ["Karol", "Dominic", "Ursar", "Estrella", "Flora"]


def krs_role(b):
    for role in ("att", "def"):
        if "Karol" in (b[role]["lead_heroes"] or {}).values():
            return role
    return None


def run_variant(b, role, hero, n):
    bb_in = copy.deepcopy(b)
    leads = bb_in[role]["lead_heroes"]
    slot = [k for k, v in leads.items() if v == "Karol"][0]
    leads[slot] = hero
    m = Matchup(serialize.profile_from_dict(bb_in["att"]), serialize.profile_from_dict(bb_in["def"]))
    bb = adapters.battle_from_real(m)
    krs_side = "attacker" if role == "att" else "defender"
    enemy_side = "defender" if role == "att" else "attacker"
    enemy_start = sum(u["count"] for u in bb["def_army" if role == "att" else "att_army"])
    krs_start = sum(u["count"] for u in bb["att_army" if role == "att" else "def_army"])
    wins, turns, killed, lost, trig = 0, [], [], [], {}
    flags = set()
    for s in range(n):
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"],
                     Options(seed=s, beyond_table="t10_standin"))
        wins += r.scored_winner == krs_side
        turns.append(r.turns)
        killed.append(enemy_start - r.survivors[enemy_side])
        lost.append(krs_start - r.survivors[krs_side])
        for k, v in (r.hero_triggers or {}).items():
            if k[0] == krs_side and k[2] == hero:
                trig.setdefault(f"{k[1]} {k[2]} {k[3]}", []).append(v)
        if s == 0:
            prov = r.provenance
            for f in prov.flags:
                if hero.lower() in str(f).lower():
                    flags.add("FLAG " + str(f)[:300])
            for name, rr in prov.rules.items():
                if hero.lower() in name.lower() and krs_side in name:
                    flags.add(f"{rr['status']}: {name[:260]}")
    turns_sorted = sorted(t for t in turns if t is not None)
    return {"slot": slot, "krs_side": krs_side, "win_share": wins / n,
            "median_turns": turns_sorted[len(turns_sorted) // 2] if turns_sorted else None,
            "enemy_killed_mean": statistics.mean(killed), "krs_lost_mean": statistics.mean(lost),
            "enemy_start": enemy_start, "krs_start": krs_start,
            "triggers_mean": {k: statistics.mean(v) for k, v in trig.items()},
            "hero_flags": sorted(flags), "notes": bb["notes"],
            "krs_kit_keys": sorted((bb["att_kit" if role == "att" else "def_kit"] or {}).keys())}


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    ids = sys.argv[2].split(",") if len(sys.argv) > 2 else GARRISONS + RALLIES
    battles = {b["id"]: b for b in er.build()}
    res = {}
    for bid in ids:
        b = battles[bid]
        role = krs_role(b)
        assert role is not None, bid
        res[bid] = {"winner": b["winner"], "krs_role": role, "krs_formation": b[role]["formation"],
                    "krs_leads": b[role]["lead_heroes"], "krs_joiners": b[role]["joiners"],
                    "enemy_leads": b["def" if role == "att" else "att"]["lead_heroes"], "variants": {}}
        for h in VARIANTS:
            t0 = time.time()
            res[bid]["variants"][h] = v = run_variant(b, role, h, n)
            print(f"{bid} {role} {h:9s} win {v['win_share']:.2f} turns {v['median_turns']} killed "
                  f"{v['enemy_killed_mean']:,.0f} lost {v['krs_lost_mean']:,.0f} trig {v['triggers_mean']} "
                  f"({time.time() - t0:.1f}s)", flush=True)
        json.dump(res, io.open(OUT / f"lab_lancer_swap_results_{n}_{ids[0]}.json", "w", encoding="utf-8"), indent=1,
                  ensure_ascii=False, default=str)


if __name__ == "__main__":
    main()
