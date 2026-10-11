"""karol_joiners_20261012: single-flag joiner gains for the state-182 line Seigel / Karol / Aisling, as a rally (against the
owner's S3-type garrison) and as a garrison (against the owner's S1 / S2 rallies), to judge their joiner picks (Elif, Wu
Ming, Ligeia, Nora, Jessie, Bradley, Seo-yoon, Lynn, Jeronimo) beside THEIR captains.  MODEL-BASED (fmodel docstring),
divisor reading, procs on, one target-damage-taken factor per hero, level 5.  Their formations as read from the 10-11
October reports: rally 55-5-40 (B00014, B00022-B00026), garrison 60-5-35 (B00002-B00021 median).
Usage: py karol_joiners_20261012.py   (env FWORKERS / FCACHE)"""
import json
import math
import os

os.environ.setdefault("FCACHE", "cache_karol_joiners_20261012.pkl")
import common as C
import fmodel as F
import greedy as G
import enemy_karol_20261011 as EK   # registers Karol, the lab-driven flags and the owner's lines

CFG = EK.CFG
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results_karol_joiners_20261012.json")
C.SETS["KR"] = dict(name="Seigel/Karol/Aisling rally", role="rally", captains=["Seigel", "Karol", "Aisling"], fixed=[])
C.SETS["KG"] = dict(name="Seigel/Karol/Aisling garrison", role="garrison", captains=["Seigel", "Karol", "Aisling"], fixed=[])
CANDS = ["en-Atk-25 Elif/Ursar", "Wu Ming Inf DT-25", "en-Def-25 Ligeia/Hendrik/Estrella", "Nora (I+M DT-15, DD+15)",
         "DD+25 Jessie/Jasser/Jeronimo", "Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca", "Lynn DD+50 40%/turn",
         "Leth+25 Hank/Hervor/Blanchette", EK.G_GWEN, EK.M_L5, "Inf Def+30 Gisela/Gatot", "en-Leth-20 Cara/Lloyd/Fred",
         "DT-20 Karol/Sergey/Bahiti (= Xura wording)", "HP+25 Eleonora/Patrick/Seigel"]


def main():
    ev = C.Evaluator(workers=int(os.environ.get("FWORKERS", "8")))
    out = {}
    for setkey, vs, label in (
            ("KR", EK.vs_rally("55-5-40"), "their RALLY vs the owner's S3 garrison"),
            ("KG", EK.vs_garrison("60-5-35", [("R_S1new", "5-1-4"), ("R_S2new", "5-1-4")]), "their GARRISON vs the owner's S1 / S2 rallies")):
        s = G.singles(ev, setkey, CFG, vs, CANDS)
        out[setkey] = {g: {"hero": r["hero"], "robust": r["robust_divisor"], "pct": (math.exp(r["robust_divisor"]) - 1) * 100}
                       for g, r in s.items()}
        print(f"== {label}")
        for g, r in sorted(s.items(), key=lambda kv: -kv[1]["robust_divisor"]):
            print(f"   {g[:52]:52s} {(math.exp(r['robust_divisor']) - 1) * 100:5.1f} %", flush=True)
    ev.close()
    json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
