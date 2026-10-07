"""rt07 (R3.4): formation per captain set with the captains' own-class skills (and with each set's best four from
rt06, ROBUST objective, X1 pooling; shapes scored under the divisor reading), both pooling scopes, vs the line-c enemy kit at four shapes.  10 % grid, Infantry >= 20 %.
MODEL-BASED (rt06_model docstring)."""
import json
import math
from concurrent.futures import ProcessPoolExecutor

import rt06_model as M

EN_SHAPES = ("5-1-4", "4-3-3", "3-5-2", "6-4-0")
READING = {"cut": "divisor", "dd": "X1"}


def grid(step=10):
    for i in range(20, 100, step):
        for l in range(0, 100 - i + 1, step):
            yield (i, l, 100 - i - l)


def task(args):
    set_name, scope, joiners = args
    S = M.SETS[set_name]
    en = M.ENEMY_LINES[S["enemy"]]
    own_rows = M.side_rows(S["captains"], joiners)
    en_rows = M.side_rows(en["captains"], en["joiners"])
    res = {}
    for (i, l, mm) in grid():
        osh = {"I": i / 100, "L": l / 100, "M": mm / 100}
        bs = {}
        for es in EN_SHAPES:
            esh = M.shape(es)
            Mo = M.mults(own_rows, en_rows, osh, esh, S["role"], S["captains"], READING)
            Me = M.mults(en_rows, own_rows, esh, osh, en["role"], en["captains"], READING)
            bs[es] = M.breakeven(osh, esh, Mo, Me, scope)
        res[f"{i}-{l}-{mm}"] = bs
    return {"set": set_name, "scope": scope, "joiners": joiners, "shapes": res}


if __name__ == "__main__":
    r6 = json.load(open("rt06_results.json", encoding="utf-8"))
    best4 = {(r["set"], r["scope"]): [tuple(x) for x in r["best4"]["robust"]["joiners"]]
             for r in r6 if r["dd"] == "X1"}
    tasks = []
    for s in M.SETS:
        for sc in ("stack", "side"):
            tasks.append((s, sc, []))
            tasks.append((s, sc, best4[(s, sc)]))
    with ProcessPoolExecutor(max_workers=len(tasks)) as ex:
        out = list(ex.map(task, tasks))
    json.dump(out, open("rt07_results.json", "w", encoding="utf-8"), indent=1)
    for r in out:
        sh = r["shapes"]
        lab = "captains only" if not r["joiners"] else "captains + best four (" + ", ".join(h for h, _ in r["joiners"]) + ")"
        print(f"== {r['set']} | {r['scope']} | {lab}")
        for es in EN_SHAPES:
            top = sorted(sh.items(), key=lambda kv: -kv[1][es])[:3]
            print(f"   vs {es}: " + ", ".join(f"{k} {v[es]:.3f}" for k, v in top) + f" | 5-1-4 {sh['50-10-40'][es]:.3f}")
        rob = sorted(((min(v.values()), k) for k, v in sh.items()), reverse=True)[:4]
        print("   max-min: " + ", ".join(f"{k} {b:.3f}" for b, k in rob) +
              f" | 5-1-4 worst {min(sh['50-10-40'].values()):.3f} | 60-40-0 worst {min(sh['60-40-0'].values()):.3f}")
