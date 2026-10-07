"""rt10: does the single-flag ranking depend on the ENEMY's kit?  Same model, enemy = s.3.6 line a
(garrison a = Hank / Estrella / Cara + Ling Xue, Gatot, Ahmose, Wu Ming vs the rallies; rally a = Hank / Dominic /
Viveca + Jessie x4 vs the garrison).  Stack scope, X1, both cut readings.  MODEL-BASED.
Hank S2 read as 1 turn per 5 Infantry attacks (R-n primary), Hank S3 'enemy Infantry takes +30 %' as an amplifier
on all our damage at duty 0.5 (upper bound: it is Infantry-only), Cara S3 omitted (it never reaches the front)."""
import json, math
from concurrent.futures import ProcessPoolExecutor
import rt06_model as M
import rt06_rank as RK

M.CAPTAINS["Hank"] = dict(cls="I", gen=15, widget={"garrison": ("H", 0.15)}, rows=[
    M.R("stat", stat="L", cls="ILM", val=0.25, skill="Hank1"),
    M.R("dd", cls="ILM", val=0.25, duty=0.2, skill="Hank2a"),
    M.R("dt", cls="ILM", val=0.25, duty=0.2, skill="Hank2b"),
    M.R("amp", val=0.30, duty=0.5, skill="Hank3a"),
    M.R("foedd", cls="M", val=0.30, duty=0.5, skill="Hank3b")])
M.CAPTAINS["Cara"] = dict(cls="M", gen=14, widget={"garrison": ("L", 0.15)}, rows=[
    M.R("foestat", stat="L", cls="ILM", val=0.20, skill="Cara1"),
    M.R("ddn", cls="ILM", val=0.30, skill="Cara2")])
M.ENEMY_LINES["garrison_a"] = dict(role="garrison", captains=["Hank", "Estrella", "Cara"],
                                   joiners=M.ENEMY_LINES["garrison_c"]["joiners"])
M.ENEMY_LINES["rally_a"] = dict(role="rally", captains=["Hank", "Dominic", "Viveca"],
                                joiners=M.ENEMY_LINES["rally_c"]["joiners"])
LINE_A = {"set1 rally Seigel/Ursar/Viveca": "garrison_a", "set2 rally Seigel/Dominic/Viveca": "garrison_a",
          "set3 garrison Seigel/Estrella/Aisling": "rally_a"}


def task(set_name):
    M.SETS[set_name]["enemy"] = LINE_A[set_name]
    caps = M.SETS[set_name]["captains"]
    base = {cu: RK.lnB(set_name, [], {"cut": cu, "dd": "X1"}, "stack") for cu in RK.CUTS}
    out = {}
    for grp in M.J:
        h = RK.pick_hero(grp, [], caps)
        g = {}
        for cu in RK.CUTS:
            l = RK.lnB(set_name, [(h, grp)], {"cut": cu, "dd": "X1"}, "stack")
            g[cu] = sum(l[es] - base[cu][es] for es in RK.EN_SHAPES) / len(RK.EN_SHAPES)
        out[grp] = g
    return set_name, out


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=3) as ex:
        res = dict(ex.map(task, list(LINE_A)))
    json.dump(res, open("rt10_results.json", "w", encoding="utf-8"), indent=1)
    for s, d in res.items():
        print("==", s, "vs line a")
        for cu in RK.CUTS:
            top = sorted(d.items(), key=lambda kv: -kv[1][cu])[:8]
            print(f"  [{cu}] " + "; ".join(f"{k} {v[cu]:+.3f}" for k, v in top))
