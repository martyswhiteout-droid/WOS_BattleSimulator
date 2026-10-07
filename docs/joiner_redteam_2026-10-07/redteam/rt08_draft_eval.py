"""rt08: score the coordinator's draft fours (PER_SET_DRAFT_v1) and a few alternatives in every variant, next to
the model's own best fours (rt06_results.json).  MODEL-BASED."""
import json
import math
from concurrent.futures import ProcessPoolExecutor

import rt06_model as M
import rt06_rank as RK

DRAFT = {
    "set1 rally Seigel/Ursar/Viveca": [("Gisela", "Inf Def+30 Gisela/Gatot"), ("Jessie", "DD+25 Jessie/Jasser/Jeronimo"),
                                       ("Jasser", "DD+25 Jessie/Jasser/Jeronimo"), ("Cara", "en-Leth-20 Cara/Lloyd/Fred")],
    "set2 rally Seigel/Dominic/Viveca": [("Gisela", "Inf Def+30 Gisela/Gatot"), ("Hank", "Leth+25 Hank/Hervor/Blanchette"),
                                         ("Ligeia", "en-Def-25 Estrella/Ligeia/Hendrik"), ("Cara", "en-Leth-20 Cara/Lloyd/Fred")],
    "set3 garrison Seigel/Estrella/Aisling": [("Gisela", "Inf Def+30 Gisela/Gatot"), ("Hank", "Leth+25 Hank/Hervor/Blanchette"),
                                              ("Cara", "en-Leth-20 Cara/Lloyd/Fred"), ("Jessie", "DD+25 Jessie/Jasser/Jeronimo")],
}


def task(args):
    set_name, scope, dd, label, joiners = args
    out = {}
    for cu in RK.CUTS:
        base = RK.lnB(set_name, [], {"cut": cu, "dd": dd}, scope)
        l = RK.lnB(set_name, joiners, {"cut": cu, "dd": dd}, scope)
        g = {es: l[es] - base[es] for es in RK.EN_SHAPES}
        out[cu] = sum(g.values()) / len(g)
    return {"set": set_name, "scope": scope, "dd": dd, "label": label, "joiners": joiners, "gain": out}


if __name__ == "__main__":
    r6 = json.load(open("rt06_results.json", encoding="utf-8"))
    tasks = []
    for r in r6:
        s, sc, dd = r["set"], r["scope"], r["dd"]
        tasks.append((s, sc, dd, "draft", DRAFT[s]))
        for obj in ("divisor", "signed", "robust"):
            tasks.append((s, sc, dd, f"model best [{obj}]", [tuple(x) for x in r["best4"][obj]["joiners"]]))
    with ProcessPoolExecutor(max_workers=24) as ex:
        res = list(ex.map(task, tasks))
    json.dump(res, open("rt08_results.json", "w", encoding="utf-8"), indent=1)
    for x in res:
        print(f"{x['set'][:5]} {x['scope']:5} {x['dd']} {x['label']:22} divisor {x['gain']['divisor']:+.3f} "
              f"signed {x['gain']['signed']:+.3f} | " + ", ".join(h for h, _ in x["joiners"]))
