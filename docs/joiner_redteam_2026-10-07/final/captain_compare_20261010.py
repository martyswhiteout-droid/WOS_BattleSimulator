"""captain_compare_20261010: Ursar against Dominic as the offensive captain of a rally, skills only (stat blocks are the
same generation in the model: gen_factor is applied to the lead class only and both are Lancers, so 'stats aside' holds
when the two are compared beside the same other two captains).  MODEL-BASED (fmodel docstring); same enemy (the
owner's S3-type garrison at 5-1-4, 4-0-6, 5-2-3; both pooling scopes), procs on, one target-damage-taken factor per hero.
Usage: py captain_compare_20261010.py   (env FWORKERS, FCACHE honoured by common.py)"""
import json
import math
import os
import time

os.environ.setdefault("FCACHE", "cache_captain_compare_20261010.pkl")
import common as C
import fmodel as F
import greedy as G

# the two lab-driven flags of update_20261010.py (same keys, so the cache lines up)
W_L5 = "Wayne L5 extra attack (own x1.25 normal-only, lab-based)"
M_L5 = "Mia L5 target curse (EV x1.25 all damage, lab-based)"
F.J[W_L5] = dict(heroes=["Wayne"], rows=[F.R("ddn", cls="ILM", val=0.25)], tier="primary", cat="off", family="Wayne")
F.J[M_L5] = dict(heroes=["Mia", "Flora"], rows=[F.R("amp", val=0.25)], tier="primary", cat="off", family="Mia")
G_GWEN = "Gwen target +25 (all-enemy, OPEN)"
F.J[G_GWEN]["tier"] = "primary"

C.SETS["U_SV"] = dict(name="rally Seigel / Ursar / Viveca", role="rally", captains=["Seigel", "Ursar", "Viveca"], fixed=[])
C.SETS["D_SV"] = dict(name="rally Seigel / Dominic / Viveca", role="rally", captains=["Seigel", "Dominic", "Viveca"], fixed=[])
C.SETS["U_HV"] = dict(name="rally Hank / Ursar / Viveca", role="rally", captains=["Hank", "Ursar", "Viveca"], fixed=[])
C.SETS["D_HV"] = dict(name="rally Hank / Dominic / Viveca", role="rally", captains=["Hank", "Dominic", "Viveca"], fixed=[])
PAIRS = [("U_SV", "D_SV", "beside Seigel and Viveca"), ("U_HV", "D_HV", "beside Hank and Viveca")]

JOINER_SETS = {
    "captains only": [],
    "plus Gwen, Mia, Hendrik, Hank-type": [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", F.G_LIG), ("Hank", F.G_HANK)],
    "plus Gwen, Mia, Hendrik, Jessie": [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", F.G_LIG), ("Jessie", F.G_JES)],
    "plus Gwen, Hank-type, Hendrik, Jessie": [("Gwen", G_GWEN), ("Hank", F.G_HANK), ("Hendrik", F.G_LIG), ("Jessie", F.G_JES)],
}
OWN_SHAPES = ["5-1-4", "5-2-3"]
CFGS = [(("ampform", "product"), ("dominic", 0.6), ("proc", True)), (("ampform", "product"), ("dominic", 0.0), ("proc", True))]
HERE = os.path.dirname(os.path.abspath(__file__))
URSAR_WIDGET = os.environ.get("URSAR_WIDGET")  # e.g. 0.075 = a level-4 Typhoon Drums (+7.5 % rally Attack) instead of the full 0.15
if URSAR_WIDGET:
    F.CAPTAINS["Ursar"]["widget"] = {"rally": ("A", float(URSAR_WIDGET))}
BLOCKS = os.environ.get("BLOCKS")              # "uA,uL,dA,dL": the two captains' own stat blocks (Attack = Defense, Lethality = Health, as 1.0 = 100 %)
if BLOCKS:
    uA, uL, dA, dL = (float(x) for x in BLOCKS.split(","))
    F.GEN[1601] = (uA, uL); F.GEN[1401] = (dA, dL)
    F.CAPTAINS["Ursar"]["gen"] = 1601; F.CAPTAINS["Dominic"]["gen"] = 1401
SAME_GEN = os.environ.get("SAME_GEN")          # "stats aside": put both Lancer captains on one generation block
if SAME_GEN:
    F.CAPTAINS["Ursar"]["gen"] = F.CAPTAINS["Dominic"]["gen"] = int(SAME_GEN)
OUT = os.path.join(HERE, "results_captain_compare_20261010" + (f"_gen{SAME_GEN}" if SAME_GEN else "") + (f"_ursarwidget{URSAR_WIDGET}" if URSAR_WIDGET else "") + ("_ownerblocks" if BLOCKS else "") + ".json")


def variants(own):
    return [(own, "G_S3", es, sc, None) for es in C.GAR_SHAPES for sc in C.SCOPES]


def joiners_for(setkey, js):
    caps = C.SETS[setkey]["captains"]
    out, used = [], []
    for hero, group in js:
        h = C.pick_hero(group, used, caps)      # Hervor when Hank is a captain
        out.append((h, group))
        used.append(h)
    return out


def main():
    t0 = time.time()
    ev = C.Evaluator(workers=int(os.environ.get("FWORKERS", "8")))
    out = []
    reqs = []
    for cfg in CFGS:
        for own in OWN_SHAPES:
            vs = variants(own)
            for setkey in ("U_SV", "D_SV", "U_HV", "D_HV"):
                for jl, js in JOINER_SETS.items():
                    j = joiners_for(setkey, js)
                    reqs += [(setkey, tuple(j), v, cfg) for v in vs]
    ev.run(reqs)
    print(f"evaluated in {time.time() - t0:.0f}s, jobs run {ev.n_run}", flush=True)
    for cfg in CFGS:
        d = dict(cfg)
        for own in OWN_SHAPES:
            vs = variants(own)
            for u, dk, where in PAIRS:
                for jl, js in JOINER_SETS.items():
                    rec = dict(dominic_s2=d["dominic"], own=own, pair=where, joiners=jl)
                    for rd in C.READINGS:
                        ju, jd = joiners_for(u, js), joiners_for(dk, js)
                        vu = G.obj_of(ev, u, ju, vs, cfg, rd)
                        vd = G.obj_of(ev, dk, jd, vs, cfg, rd)
                        mu = sum(C.metric(u, x, rd) for x in ev.vals(u, ju, vs, cfg).values()) / len(vs)
                        md = sum(C.metric(dk, x, rd) for x in ev.vals(dk, jd, vs, cfg).values()) / len(vs)
                        rec[f"ursar_{rd}"] = vu
                        rec[f"dominic_{rd}"] = vd
                        rec[f"diff_{rd}"] = vu - vd
                        rec[f"diff_mean_{rd}"] = mu - md
                        rec[f"joiners_u"] = [h for h, _ in ju]
                        rec[f"joiners_d"] = [h for h, _ in jd]
                    out.append(rec)
                    print(f"Dominic S2 {d['dominic']:.1f} own {own} {where:26s} {jl:36s} "
                          f"Ursar {rec['ursar_divisor']:+.3f} Dominic {rec['dominic_divisor']:+.3f} "
                          f"diff div {rec['diff_divisor']:+.3f} ({(math.exp(rec['diff_divisor']) - 1) * 100:+.1f} %) "
                          f"signed {rec['diff_signed']:+.3f} ({(math.exp(rec['diff_signed']) - 1) * 100:+.1f} %)", flush=True)
    ev.close()
    json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1)
    print(f"ALL DONE {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
