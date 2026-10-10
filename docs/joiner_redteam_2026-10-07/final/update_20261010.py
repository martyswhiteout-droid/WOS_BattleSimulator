"""update_20261010: the two lab-driven re-encodings of 2026-10-09/10 as single flags, plus the robust gains of the
candidate fours the owner asked about (garrison S3; rally leads S1, S2, S4).  MODEL-BASED (fmodel docstring); same
variants, cfg (procs on, Dominic S2 ev 0.6) and objectives as p12.py so the numbers compare with singles_*_proc.csv.

New flags (top level so that the worker processes see them too):
- Wayne L5 = an extra normal attack every 4 turns dealing 100 % (MEASURED L3 / L4 on the 1,033 / 1,027-turn instrument:
  the extra attack carries the damage-dealt pile, the damage-taken factors and the kill-dash extras, never the Kills-row
  bursts) -> an own-pool x1.25 on normal damage ('ddn', the Reina own-pool kind), bursts untouched.
- Mia L5 = the target curse (MEASURED M06 / M07: multiplies the bursts too, product with Gwen; L3 read 1.18 against the
  face 1.15) -> the 'amp' kind at the face expectation 0.5 x 0.50 = +25 % (not fitted to the 1.18).
Usage: py update_20261010.py   (env FWORKERS, FCACHE honoured by common.py)"""
import json
import os
import sys
import time

os.environ.setdefault("FCACHE", "cache_update_20261010b.pkl")
import common as C
import fmodel as F
import greedy as G

W_L5 = "Wayne L5 extra attack (own x1.25 normal-only, lab-based)"
M_L5 = "Mia L5 target curse (EV x1.25 all damage, lab-based)"
F.J[W_L5] = dict(heroes=["Wayne"], rows=[F.R("ddn", cls="ILM", val=0.25)], tier="primary", cat="off", family="Wayne")
F.J[M_L5] = dict(heroes=["Mia", "Flora"], rows=[F.R("amp", val=0.25)], tier="primary", cat="off", family="Mia")
F.J[F.G_MIA]["family"] = "Mia"
F.J["Wayne extra attack every 4t (OPEN)"]["family"] = "Wayne"

G_GWEN = "Gwen target +25 (all-enemy, OPEN)"
G_HEN = F.G_LIG
G_HANK = F.G_HANK
G_JES = F.G_JES
G_SEO = "Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca"
G_GIS = "Inf Def+30 Gisela/Gatot"
G_NORA = "Nora (I+M DT-15, DD+15)"
G_ELIF = "en-Atk-25 Elif/Ursar"
G_FRED = "en-Leth-20 Cara/Lloyd/Fred"
G_LX = "en-Atk-20 Ling Xue/Vulcanus/Freya"
G_REINA = "Reina normal +30 (pooled with DD)"
G_GP = F.G_GP

CFG = (("ampform", "product"), ("dominic", 0.6), ("proc", True))   # product = one target-DT factor per hero (Gwen x Mia MEASURED)
F.J[G_GWEN]["tier"] = "primary"                                        # Gwen's row MEASURED 2026-10-08/09 (whole-stack, permanent, own factor)
C.SETS["S4"]["fixed"] = [("Mia", M_L5)]                                # the fixed softener Mia in her lab encoding
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results_update_20261010.json")


def vs_of(setkey):
    if setkey == "S4":
        return C.variants("S4", "5-1-4")
    return C.variants(setkey)


FOURS = {
    "S1": [
        ("Gwen, Mia, Hendrik, Hank (recommended rally four)", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Hank", G_HANK)]),
        ("Gwen, Mia, Hendrik, Jessie", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Jessie", G_JES)]),
        ("Gwen, Mia, Hendrik, Blanchette (= Hank-type)", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Blanchette", G_HANK)]),
        ("Gwen, Mia, Hendrik, Wayne L5", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Wayne", W_L5)]),
        ("Gwen, Mia, Hendrik, Reina", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Reina", G_REINA)]),
        ("Gwen, Mia, Hendrik, Seo-yoon", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Seo-yoon", G_SEO)]),
        ("Hendrik, Mia, Hank, Jessie (owner's earlier shared four)", [("Hendrik", G_HEN), ("Mia", M_L5), ("Hank", G_HANK), ("Jessie", G_JES)]),
        ("Gwen, Hendrik, Hank, Jessie (without Mia)", [("Gwen", G_GWEN), ("Hendrik", G_HEN), ("Hank", G_HANK), ("Jessie", G_JES)]),
        ("Gwen, Mia, Hendrik, Nora", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Nora", G_NORA)]),
        ("Gwen, Mia (old per-attack encoding), Hendrik, Hank", [("Gwen", G_GWEN), ("Mia", F.G_MIA), ("Hendrik", G_HEN), ("Hank", G_HANK)]),
        ("Gisela, Gregory, Ligeia, Nora (model optimum 2026-10-08)", [("Gisela", G_GIS), ("Gregory", G_GP), ("Ligeia", G_HEN), ("Nora", G_NORA)]),
    ],
    "S2": [
        ("Gwen, Mia, Hendrik, Hank (recommended rally four)", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Hank", G_HANK)]),
        ("Gwen, Mia, Hendrik, Jessie", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Jessie", G_JES)]),
        ("Gwen, Mia, Hendrik, Blanchette (= Hank-type)", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Blanchette", G_HANK)]),
        ("Gwen, Mia, Hendrik, Wayne L5", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Wayne", W_L5)]),
        ("Gwen, Mia, Hendrik, Seo-yoon", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Seo-yoon", G_SEO)]),
        ("Hendrik, Mia, Hank, Jessie (owner's earlier shared four)", [("Hendrik", G_HEN), ("Mia", M_L5), ("Hank", G_HANK), ("Jessie", G_JES)]),
        ("Gwen, Hendrik, Hank, Jessie (without Mia)", [("Gwen", G_GWEN), ("Hendrik", G_HEN), ("Hank", G_HANK), ("Jessie", G_JES)]),
        ("Gwen, Mia, Hendrik, Nora", [("Gwen", G_GWEN), ("Mia", M_L5), ("Hendrik", G_HEN), ("Nora", G_NORA)]),
        ("Gwen, Mia (old per-attack encoding), Hendrik, Hank", [("Gwen", G_GWEN), ("Mia", F.G_MIA), ("Hendrik", G_HEN), ("Hank", G_HANK)]),
        ("Gisela, Hank, Ligeia, Gregory (model optimum 2026-10-08)", [("Gisela", G_GIS), ("Hank", G_HANK), ("Ligeia", G_HEN), ("Gregory", G_GP)]),
    ],
    "S3": [
        ("Gisela, Nora, Elif, Hendrik (owner's proposal)", [("Gisela", G_GIS), ("Nora", G_NORA), ("Elif", G_ELIF), ("Hendrik", G_HEN)]),
        ("Gisela, Nora, Ling Xue, Hendrik (owner's proposal with Ling Xue)", [("Gisela", G_GIS), ("Nora", G_NORA), ("Ling Xue", G_LX), ("Hendrik", G_HEN)]),
        ("Hank, Gwen, Gisela, Seo-yoon (model-led garrison four)", [("Hank", G_HANK), ("Gwen", G_GWEN), ("Gisela", G_GIS), ("Seo-yoon", G_SEO)]),
        ("Hank, Gwen, Gisela, Hendrik", [("Hank", G_HANK), ("Gwen", G_GWEN), ("Gisela", G_GIS), ("Hendrik", G_HEN)]),
        ("Hank, Gwen, Gisela, Nora", [("Hank", G_HANK), ("Gwen", G_GWEN), ("Gisela", G_GIS), ("Nora", G_NORA)]),
        ("Hank, Gwen, Gisela, Elif", [("Hank", G_HANK), ("Gwen", G_GWEN), ("Gisela", G_GIS), ("Elif", G_ELIF)]),
        ("Hank, Gwen, Gisela, Mia", [("Hank", G_HANK), ("Gwen", G_GWEN), ("Gisela", G_GIS), ("Mia", M_L5)]),
        ("Hank, Gwen, Mia, Seo-yoon (no defensive flag)", [("Hank", G_HANK), ("Gwen", G_GWEN), ("Mia", M_L5), ("Seo-yoon", G_SEO)]),
        ("Gisela, Hank, Elif, Hendrik (owner's proposal, Hank for Nora)", [("Gisela", G_GIS), ("Hank", G_HANK), ("Elif", G_ELIF), ("Hendrik", G_HEN)]),
        ("Gisela, Hank, Gwen, Fred", [("Gisela", G_GIS), ("Hank", G_HANK), ("Gwen", G_GWEN), ("Fred", G_FRED)]),
        ("Hank, Seo-yoon, Gisela, Nora (model optimum 2026-10-08)", [("Hank", G_HANK), ("Seo-yoon", G_SEO), ("Gisela", G_GIS), ("Nora", G_NORA)]),
    ],
    "S4": [
        ("Mia + Hendrik, Gwen, Elif", [("Hendrik", G_HEN), ("Gwen", G_GWEN), ("Elif", G_ELIF)]),
        ("Mia + Hendrik, Gwen, Hervor (= Hank-type)", [("Hendrik", G_HEN), ("Gwen", G_GWEN), ("Hervor", G_HANK)]),
        ("Mia + Hendrik, Gwen, Wayne L5", [("Hendrik", G_HEN), ("Gwen", G_GWEN), ("Wayne", W_L5)]),
        ("Mia + Hendrik, Gwen, Jessie", [("Hendrik", G_HEN), ("Gwen", G_GWEN), ("Jessie", G_JES)]),
        ("Mia + Hendrik, Gwen, Seo-yoon", [("Hendrik", G_HEN), ("Gwen", G_GWEN), ("Seo-yoon", G_SEO)]),
        ("Mia + Hendrik, Elif, Hervor", [("Hendrik", G_HEN), ("Elif", G_ELIF), ("Hervor", G_HANK)]),
        ("Mia + Hendrik, Elif, Seo-yoon (conventional 2026-10-08)", [("Hendrik", G_HEN), ("Elif", G_ELIF), ("Seo-yoon", G_SEO)]),
        ("Mia + Hendrik, Gwen, Hank-type Blanchette", [("Hendrik", G_HEN), ("Gwen", G_GWEN), ("Blanchette", G_HANK)]),
        ("Mia + Hendrik, Elif, Gisela (defensive but allowed?)", [("Hendrik", G_HEN), ("Elif", G_ELIF), ("Gisela", G_GIS)]),
        ("Mia + Gisela, Eleonora, Ligeia (model optimum 2026-10-08)", [("Gisela", G_GIS), ("Eleonora", "HP+25 Eleonora/Patrick/Seigel"), ("Ligeia", G_HEN)]),
    ],
}


def main():
    t0 = time.time()
    ev = C.Evaluator(workers=int(os.environ.get("FWORKERS", "8")))
    out = {"cfg": dict(CFG), "singles": {}, "fours": {}}
    for setkey in ("S1", "S2", "S3", "S4"):
        vs = vs_of(setkey)
        cands = [g for g in C.candidates("all") if not (setkey == "S4" and g in (M_L5, F.G_MIA))]
        print(f"== {setkey} singles ({len(vs)} variants) {time.time() - t0:.0f}s", flush=True)
        s = G.singles(ev, setkey, CFG, vs, cands)
        out["singles"][setkey] = {g: {k: v for k, v in r.items() if not k.startswith("per_")} for g, r in s.items()}
        with open(os.path.join(HERE, f"singles_{setkey}_20261010_product_proc.csv"), "w", encoding="utf-8") as fh:
            fh.write("flag,hero,tier,cat,robust_div,robust_signed,mean_div,mean_signed,worst_div,worst_signed\n")
            for g, r in sorted(s.items(), key=lambda kv: -kv[1]["robust_divisor"]):
                fh.write(f"{g},{r['hero']},{r['tier']},{r['cat']},{r['robust_divisor']:.5f},{r['robust_signed']:.5f},"
                         f"{r['mean_divisor']:.5f},{r['mean_signed']:.5f},{r['worstgain_divisor']:.5f},{r['worstgain_signed']:.5f}\n")
                print(f"   {g[:60]:60s} robust div {r['robust_divisor']:+.4f} signed {r['robust_signed']:+.4f}", flush=True)
        fixed = list(C.SETS[setkey]["fixed"])
        reqs = [(setkey, tuple(fixed), v, CFG) for v in vs]
        for _, four in FOURS[setkey]:
            reqs += [(setkey, tuple(fixed + four), v, CFG) for v in vs]
        print(f"== {setkey} fours ({len(FOURS[setkey])}) {time.time() - t0:.0f}s", flush=True)
        ev.run(reqs)
        base = {rd: G.obj_of(ev, setkey, fixed, vs, CFG, rd) for rd in C.READINGS}
        out["fours"][setkey] = []
        for label, four in FOURS[setkey]:
            j = fixed + four
            rec = {"label": label, "joiners": j}
            for rd in C.READINGS:
                rec[f"gain_{rd}"] = G.obj_of(ev, setkey, j, vs, CFG, rd) - base[rd]
            out["fours"][setkey].append(rec)
            print(f"   {label[:62]:62s} div {rec['gain_divisor']:+.4f} signed {rec['gain_signed']:+.4f}", flush=True)
        ev.save()
        json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1, default=str)
    ev.close()
    print(f"ALL DONE {time.time() - t0:.0f}s, jobs run {ev.n_run}", flush=True)


if __name__ == "__main__":
    main()
