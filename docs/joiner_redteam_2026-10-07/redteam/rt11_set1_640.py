"""rt11: set 1 at its robust shape 6-4-0 (stack, X1): short-list greedy best four under divisor / signed / robust,
with the one-status rule for copies of timed / chance / burst skills (fixed model).  MODEL-BASED."""
import json
import rt06_rank as RK, rt06_model as M
RK.OWN_SHAPE = "60-40-0"
s = "set1 rally Seigel/Ursar/Viveca"
caps = M.SETS[s]["captains"]
base = {cu: RK.lnB(s, [], {"cut": cu, "dd": "X1"}, "stack") for cu in RK.CUTS}
cache = {}
def g(j):
    key = tuple(sorted(j))
    if key not in cache:
        out = {}
        for cu in RK.CUTS:
            l = RK.lnB(s, j, {"cut": cu, "dd": "X1"}, "stack")
            out[cu] = sum(l[e] - base[cu][e] for e in RK.EN_SHAPES) / 4
        cache[key] = out
    return cache[key]
short = ["Inf Def+30 Gisela/Gatot", "Renee Lancer +200% every 2t (OPEN)", "Atk+15 Def+10 Gregory/Philly", "DD+25 Jessie/Jasser/Jeronimo",
         "en-Def-25 Estrella/Ligeia/Hendrik", "en-Atk-25 Elif/Ursar", "en-Leth-20 Cara/Lloyd/Fred", "HP+25 Eleonora/Patrick/Seigel",
         "Edith (Lan DD+20, MM DT-20)", "Leth+25 Hank/Hervor/Blanchette"]
res = {}
singles = {grp: g([(RK.pick_hero(grp, [], caps), grp)]) for grp in short}
for obj in ("divisor", "signed", "robust"):
    chosen = []
    for _ in range(4):
        best = None
        for grp in short:
            h = RK.pick_hero(grp, [x for x, _ in chosen], caps)
            v = g(chosen + [(h, grp)])
            val = min(v.values()) if obj == "robust" else v[obj]
            if best is None or val > best[0] + 1e-9:
                best = (val, (h, grp))
        chosen.append(best[1])
    res[obj] = {"joiners": chosen, "scores": g(chosen)}
json.dump({"singles": singles, "best": res}, open("rt11_results.json", "w", encoding="utf-8"), indent=1)
for k, v in singles.items():
    print(f"single {k:40s} div {v['divisor']:+.3f} signed {v['signed']:+.3f}")
for obj, b in res.items():
    print(f"best [{obj}]: " + ", ".join(h for h, _ in b["joiners"]) + f" | div {b['scores']['divisor']:+.3f} signed {b['scores']['signed']:+.3f}")
