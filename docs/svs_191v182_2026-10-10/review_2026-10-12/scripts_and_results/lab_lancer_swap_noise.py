"""DIAGNOSTIC: run-to-run spread of the lab Lancer-slot swap (same inputs as lab_lancer_swap.py) -- the standard error of
the 30-run means and the paired (same seed) ratio spread, for a few battles.  Report only."""
import copy
import statistics
import sys

import lab_lancer_swap as sw
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup


def runs(b, role, hero, seeds):
    bb_in = copy.deepcopy(b)
    leads = bb_in[role]["lead_heroes"]
    slot = [k for k, v in leads.items() if v == "Karol"][0]
    leads[slot] = hero
    m = Matchup(serialize.profile_from_dict(bb_in["att"]), serialize.profile_from_dict(bb_in["def"]))
    bb = adapters.battle_from_real(m)
    krs = "attacker" if role == "att" else "defender"
    en = "defender" if role == "att" else "attacker"
    e0 = sum(u["count"] for u in bb["def_army" if role == "att" else "att_army"])
    k0 = sum(u["count"] for u in bb["att_army" if role == "att" else "def_army"])
    out = []
    for s in seeds:
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"],
                     Options(seed=s, beyond_table="t10_standin"))
        out.append((r.scored_winner == krs, r.turns, e0 - r.survivors[en], k0 - r.survivors[krs]))
    return out


ids = sys.argv[1].split(",")
heroes = sys.argv[2].split(",") if len(sys.argv) > 2 else ["Karol", "Estrella", "Ursar"]
battles = {b["id"]: b for b in sw.er.build()}
for bid in ids:
    b = battles[bid]
    role = sw.krs_role(b)
    base = runs(b, role, "Karol", range(30))
    base2 = runs(b, role, "Karol", range(30, 60))
    for name, rr in (("Karol seeds 0-29", base), ("Karol seeds 30-59", base2)):
        k = [x[2] for x in rr]
        lo = [x[3] for x in rr]
        print(bid, name, "win", sum(x[0] for x in rr) / 30, "killed mean", round(statistics.mean(k)), "sd",
              round(statistics.pstdev(k)), "lost mean", round(statistics.mean(lo)), "sd", round(statistics.pstdev(lo)),
              "turns", sorted(x[1] for x in rr)[15], flush=True)
    for h in heroes[1:]:
        rr = runs(b, role, h, range(30))
        kr = [a[2] / c[2] for a, c in zip(rr, base)]
        lr = [a[3] / c[3] for a, c in zip(rr, base) if c[3]]
        print(bid, h, "paired killed ratio mean", round(statistics.mean(kr), 4), "sd", round(statistics.pstdev(kr), 4),
              "paired lost ratio mean", round(statistics.mean(lr), 4), "sd", round(statistics.pstdev(lr), 4), flush=True)
