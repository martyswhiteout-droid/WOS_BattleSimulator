"""rt06_rank (v2): single-flag ranking + greedy best four (one 1-swap pass) per captain set.
Per task (set, scope, damage-dealt pooling X1/X2) BOTH stat-cut readings are scored, and three best-four
objectives are searched: divisor, signed, and ROBUST = maximise min(divisor gain, signed gain).
Own shape 5-1-4; enemy = GEN16 design s.3.6 line-c kit (garrison c vs the rallies, rally c vs the garrison) at
shapes 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0; gain = mean over the four enemy shapes of ln B(with) - ln B(captains only).
MODEL-BASED (rt06_model docstring), not an engine result.
Usage: py rt06_rank.py [outfile] [set-filter]     (env DOMINIC_S2_EV=0 for the engine-inert Dominic S2 sensitivity)"""
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor

import rt06_model as M

EN_SHAPES = ("5-1-4", "4-3-3", "3-5-2", "6-4-0")
import os as _os
OWN_SHAPE = _os.environ.get("OWN_SHAPE", "5-1-4")
CUTS = ("divisor", "signed")


def pick_hero(group, used, captains):
    heroes = M.J[group][0]
    order = [h for h in heroes if h not in captains] + [h for h in heroes if h in captains]
    for h in order:
        if h not in used:
            return h
    return order[0]


def lnB(set_name, joiners, reading, scope):
    S = M.SETS[set_name]
    en = M.ENEMY_LINES[S["enemy"]]
    own_rows = M.side_rows(S["captains"], joiners)
    en_rows = M.side_rows(en["captains"], en["joiners"])
    osh = M.shape(OWN_SHAPE)
    out = {}
    for es in EN_SHAPES:
        esh = M.shape(es)
        Mo = M.mults(own_rows, en_rows, osh, esh, S["role"], S["captains"], reading)
        Me = M.mults(en_rows, own_rows, esh, osh, en["role"], en["captains"], reading)
        out[es] = math.log(M.breakeven(osh, esh, Mo, Me, scope))
    return out


def task(args):
    set_name, scope, dd = args
    caps = M.SETS[set_name]["captains"]
    base = {cu: lnB(set_name, [], {"cut": cu, "dd": dd}, scope) for cu in CUTS}

    def gains(joiners):
        out = {}
        for cu in CUTS:
            l = lnB(set_name, joiners, {"cut": cu, "dd": dd}, scope)
            g = {es: l[es] - base[cu][es] for es in EN_SHAPES}
            out[cu] = {"mean": sum(g.values()) / len(g), "min": min(g.values()), "per_enemy": g}
        out["robust"] = {"mean": min(out["divisor"]["mean"], out["signed"]["mean"])}
        return out

    singles = {}
    for grp in M.J:
        h = pick_hero(grp, [], caps)
        singles[grp] = dict(hero=h, **gains([(h, grp)]))
    best = {}
    for obj in ("divisor", "signed", "robust"):
        chosen = []
        for _ in range(4):
            cand = None
            for grp in M.J:
                h = pick_hero(grp, [x for x, _ in chosen], caps)
                v = gains(chosen + [(h, grp)])
                if cand is None or v[obj]["mean"] > cand[0] + 1e-9:
                    cand = (v[obj]["mean"], (h, grp), v)
            chosen.append(cand[1])
        cur = gains(chosen)
        for i in range(4):                     # one 1-swap pass
            for grp in M.J:
                others = chosen[:i] + chosen[i + 1:]
                h = pick_hero(grp, [x for x, _ in others], caps)
                trial = others[:i] + [(h, grp)] + others[i:]
                v = gains(trial)
                if v[obj]["mean"] > cur[obj]["mean"] + 1e-6:
                    chosen, cur = trial, v
        best[obj] = {"joiners": chosen, "scores": cur}
    return {"set": set_name, "scope": scope, "dd": dd, "dominic_s2_ev": M.DOMINIC_S2_EV,
            "base": base, "singles": singles, "best4": best}


if __name__ == "__main__":
    outfile = sys.argv[1] if len(sys.argv) > 1 else "rt06_results.json"
    filt = sys.argv[2] if len(sys.argv) > 2 else ""
    dds = _os.environ.get("DDS", "X1,X2").split(",")
    tasks = [(s, sc, dd) for s in M.SETS if filt in s for sc in ("stack", "side") for dd in dds]
    with ProcessPoolExecutor(max_workers=len(tasks)) as ex:
        res = list(ex.map(task, tasks))
    json.dump(res, open(outfile, "w", encoding="utf-8"), indent=1)
    for r in res:
        print(f"== {r['set']} | {r['scope']} | DD {r['dd']} | Dominic S2 EV {r['dominic_s2_ev']}")
        for cu in CUTS:
            top = sorted(r["singles"].items(), key=lambda kv: -kv[1][cu]["mean"])[:6]
            print(f"   singles [{cu}]: " + "; ".join(f"{k} {v[cu]['mean']:+.3f}" for k, v in top))
        for obj, b in r["best4"].items():
            s = b["scores"]
            print(f"   best four [{obj}]: " + ", ".join(h for h, _ in b["joiners"]) +
                  f" | divisor {s['divisor']['mean']:+.3f} signed {s['signed']['mean']:+.3f}")
