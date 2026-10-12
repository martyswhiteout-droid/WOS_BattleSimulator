"""DIAGNOSTIC upper bound (report only, nothing fitted): how much do the KRS Lancer panel rows matter at all?
The displayed Lancer rows carry Karol's Gen-12 block (GAME_RULES s.6o: a lead hero's block lands on its own class only).
Here the KRS Lancer rows (all four stats) are raised to the KRS Infantry rows of the same report -- a block that closes the
whole observed Lancer-Infantry gap, larger than any measured block difference -- for Karol and for Ursar, same seeds."""
import copy, io, json, statistics, sys
import lab_lancer_swap as sw
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup

def run(b, role, hero, raise_rows, n=30):
    bb_in = copy.deepcopy(b); side = bb_in[role]
    slot = [k for k, v in side["lead_heroes"].items() if v == "Karol"][0]; side["lead_heroes"][slot] = hero
    if raise_rows:
        for st in ("Attack", "Defense", "Lethality", "Health"):
            side["panel"][f"Lancer|{st}"] = max(side["panel"][f"Lancer|{st}"], side["panel"][f"Infantry|{st}"])
    m = Matchup(serialize.profile_from_dict(bb_in["att"]), serialize.profile_from_dict(bb_in["def"]))
    bb = adapters.battle_from_real(m)
    krs = "attacker" if role == "att" else "defender"; en = "defender" if role == "att" else "attacker"
    e0 = sum(u["count"] for u in bb["def_army" if role == "att" else "att_army"]); k0 = sum(u["count"] for u in bb["att_army" if role == "att" else "def_army"])
    w, ki, lo = 0, [], []
    for s in range(n):
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=s, beyond_table="t10_standin"))
        w += r.scored_winner == krs; ki.append(e0 - r.survivors[en]); lo.append(k0 - r.survivors[krs])
    return w / n, statistics.mean(ki), statistics.mean(lo)

ids = "B00003 B00005 B00006 B00007 B00009 B00020 B00014 B00022 B00023 B00024 B00025 B00026".split()
bs = {b["id"]: b for b in sw.er.build()}
res = {}
for bid in ids:
    b = bs[bid]; role = sw.krs_role(b)
    for hero in ("Karol", "Ursar"):
        base = run(b, role, hero, False); up = run(b, role, hero, True)
        res[f"{bid} {hero}"] = (base, up)
        print(bid, hero, "Lancer share", round(b[role]["formation"]["Lancer"], 3), "win", round(base[0], 2), "->", round(up[0], 2),
              "killed", f"{(up[1]/base[1]-1)*100:+.1f}%", "lost", f"{(up[2]/base[2]-1)*100:+.1f}%", flush=True)
json.dump(res, io.open(sw.OUT / "lab_lancer_rows_bound.json", "w", encoding="utf-8"), indent=1)
