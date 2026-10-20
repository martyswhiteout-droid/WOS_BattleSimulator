"""stack_S1_20261020: S1 rally Seigel / Ursar / Viveca at 50-10-40 (the model's own shape 5-1-4) - each level-5 joiner flag
alone (single gain over the captains) and the extra gain of a SECOND copy of the same hero (stacking).  MODEL-BASED
(fmodel docstring), standard cfg (one target-damage-taken factor per hero, Dominic S2 ev 0.6, procs on), standard S1
variants (enemy S3-type garrison at 5-1-4, 4-0-6, 5-2-3, both pooling scopes), robust = worst case over the variants.

How a second copy is counted, by the lab notes (GAME_RULES 6v and the joiner memories):
  - stat rows, damage dealt, enemy stat cuts, own damage-taken cuts: copies add inside their pile (Attack copies MEASURED
    M11; Health copies of different heroes MEASURED; Norah copies stack MEASURED at level 1; the rest ADOPTED) = the
    model's own handling.
  - chance rows (Hector, Lynn, Greg, Alonso): copies share one status, 1 - (1 - p)^n (Flora G-series MEASURED) = model.
  - Mia / Flora curse: one status (MEASURED) -> two copies = 50 percent x (1 - 0.5^2) = +37.5 percent, not +50.
  - Wayne: the second copy adds 0.725 to 0.75 of the first (MEASURED twice) -> 1.725 x 25 percent.
  - Ahmose: timed-buff copies do not stack (MEASURED 673 / 673 / 673) -> second copy 0.
  - Gwen: a second copy is UNMEASURED; the model's "copies add in her factor" is shown and labelled OPEN.
Usage: FWORKERS=8 py stack_S1_20261020.py"""
import json
import math
import os
import time

os.environ.setdefault("FCACHE", "cache_stack_S1_20261020.pkl")
import common as C
import fmodel as F
import greedy as G
import update_20261010 as U          # registers the lab-based Wayne L5 / Mia L5 flags and the standard cfg

CFG = U.CFG
SET = "S1"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results_stack_S1_20261020.json")

M2 = "Mia L5 two copies (one status, +37.5 percent)"
W2 = "Wayne L5 two copies (second adds 0.725)"
F.J[M2] = dict(heroes=["Mia", "Flora"], rows=[F.R("amp", val=0.5 * (1 - 0.5 ** 2))], tier="calc", cat="off", family="Mia2")
F.J[W2] = dict(heroes=["Wayne"], rows=[F.R("ddn", cls="ILM", val=0.25 * 1.725)], tier="calc", cat="off", family="Wayne2")
SKIP = {F.G_MIA, "Wayne extra attack every 4t (OPEN)"}
SPECIAL_PAIR = {U.M_L5: [("Mia", M2)], U.W_L5: [("Wayne", W2)], "Ahmose S1 (DT 2-in-5, pause)": None}


def pct(x):
    return (math.exp(x) - 1) * 100


def main():
    t0 = time.time()
    ev = C.Evaluator(workers=int(os.environ.get("FWORKERS", "8")))
    vs = C.variants(SET)
    caps = C.SETS[SET]["captains"]
    cands = [g for g in C.candidates("primary") if g not in SKIP]
    one, two = {}, {}
    for g in cands:
        h = C.pick_hero(g, [], caps)
        one[g] = [(h, g)]
        if g in SPECIAL_PAIR:
            two[g] = SPECIAL_PAIR[g]
        else:
            h2 = C.pick_hero(g, [h], caps)
            two[g] = [(h, g), (h2, g)]
    reqs = [(SET, (), v, CFG) for v in vs]
    for g in cands:
        reqs += [(SET, tuple(one[g]), v, CFG) for v in vs]
        if two[g]:
            reqs += [(SET, tuple(two[g]), v, CFG) for v in vs]
    ev.run(reqs)
    base = G.obj_of(ev, SET, [], vs, CFG)
    rows = []
    for g in cands:
        s1 = G.obj_of(ev, SET, one[g], vs, CFG) - base
        s2 = (G.obj_of(ev, SET, two[g], vs, CFG) - base - s1) if two[g] else 0.0
        rows.append({"flag": g, "heroes": F.J[g]["heroes"], "single_ln": s1, "second_copy_ln": s2,
                     "single_pct": pct(s1), "second_copy_pct": pct(s2)})
    rows.sort(key=lambda r: -r["single_ln"])
    json.dump({"set": SET, "cfg": dict(CFG), "variants": [C.vlabel(v) for v in vs], "rows": rows},
              open(OUT, "w", encoding="utf-8"), indent=1)
    for r in rows:
        print(f"{r['flag'][:58]:58s} single {r['single_pct']:6.1f} %   second copy {r['second_copy_pct']:6.1f} %")
    ev.save()
    print(f"{time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
