"""rt12: robust best four (short-list greedy, fixed model) for set 2 at 6-4-0 and set 3 at 4-0-6 (their per-side robust
shapes) and set 2 at 5-1-4 / set 3 at 5-1-4 for comparison.  stack scope, X1.  MODEL-BASED."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import rt06_model as M

SHORT = ["Inf Def+30 Gisela/Gatot", "Renee Lancer +200% every 2t (OPEN)", "Atk+15 Def+10 Gregory/Philly", "DD+25 Jessie/Jasser/Jeronimo",
         "en-Def-25 Estrella/Ligeia/Hendrik", "en-Atk-25 Elif/Ursar", "en-Leth-20 Cara/Lloyd/Fred", "HP+25 Eleonora/Patrick/Seigel",
         "Edith (Lan DD+20, MM DT-20)", "Leth+25 Hank/Hervor/Blanchette", "Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca",
         "Nora (I+M DT-15, DD+15)"]
import os as _os
if _os.environ.get("EXTRA_SHORT"):
    SHORT = SHORT + _os.environ["EXTRA_SHORT"].split("|")


def task(args):
    s, own, scope = args
    import rt06_rank as RK
    RK.OWN_SHAPE = own
    caps = M.SETS[s]["captains"]
    base = {cu: RK.lnB(s, [], {"cut": cu, "dd": "X1"}, scope) for cu in RK.CUTS}
    cache = {}

    def g(j):
        key = tuple(sorted(j))
        if key not in cache:
            out = {}
            for cu in RK.CUTS:
                l = RK.lnB(s, j, {"cut": cu, "dd": "X1"}, scope)
                out[cu] = sum(l[e] - base[cu][e] for e in RK.EN_SHAPES) / 4
            cache[key] = out
        return cache[key]
    res = {}
    for obj in ("divisor", "signed", "robust"):
        chosen = []
        for _ in range(4):
            best = None
            for grp in SHORT:
                h = RK.pick_hero(grp, [x for x, _ in chosen], caps)
                v = g(chosen + [(h, grp)])
                val = min(v.values()) if obj == "robust" else v[obj]
                if best is None or val > best[0] + 1e-9:
                    best = (val, (h, grp))
            chosen.append(best[1])
        res[obj] = {"joiners": chosen, "scores": g(chosen)}
    return {"set": s, "own": own, "scope": scope, "best": res}


if __name__ == "__main__":
    tasks = [("set2 rally Seigel/Dominic/Viveca", "60-40-0", "stack"), ("set3 garrison Seigel/Estrella/Aisling", "40-0-60", "stack"),
             ("set2 rally Seigel/Dominic/Viveca", "60-40-0", "side"), ("set3 garrison Seigel/Estrella/Aisling", "40-0-60", "side")]
    with ProcessPoolExecutor(max_workers=4) as ex:
        out = list(ex.map(task, tasks))
    json.dump(out, open("rt12_results.json", "w", encoding="utf-8"), indent=1)
    for r in out:
        for obj, b in r["best"].items():
            print(f"{r['set'][:4]} @{r['own']} {r['scope']} [{obj}]: " + ", ".join(h for h, _ in b["joiners"]) +
                  f" | div {b['scores']['divisor']:+.3f} signed {b['scores']['signed']:+.3f}")
