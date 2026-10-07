"""extra: named alternative fours (proc-EV primary and no-proc) -- robust gains under both readings.  MODEL-BASED."""
import json, os
import common as C, fmodel as F, greedy as G
GI, GP, LG, JS, NO = "Inf Def+30 Gisela/Gatot", F.G_GP, F.G_LIG, F.G_JES, "Nora (I+M DT-15, DD+15)"
RP, HK, SY = "Reina normal +30 (pooled with DD)", F.G_HANK, "Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca"
FOURS = {
 "S1": [[("Gisela", GI), ("Reina", RP), ("Ligeia", LG), ("Nora", NO)], [("Gisela", GI), ("Gregory", GP), ("Ligeia", LG), ("Nora", NO)],
        [("Gisela", GI), ("Jessie", JS), ("Ligeia", LG), ("Nora", NO)], [("Gisela", GI), ("Jessie", JS), ("Ligeia", LG), ("Gregory", GP)],
        [("Gregory", GP), ("Philly", GP), ("Jessie", JS), ("Ligeia", LG)]],
 "S3": [[("Hank", HK), ("Seo-yoon", SY), ("Gisela", GI), ("Nora", NO)], [("Hank", HK), ("Gregory", GP), ("Gisela", GI), ("Nora", NO)],
        [("Hank", HK), ("Gregory", GP), ("Nora", NO), ("Philly", GP)], [("Hank", HK), ("Nora", NO), ("Gregory", GP), ("Nora", NO)],
        [("Hank", HK), ("Gregory", GP), ("Philly", GP), ("Ligeia", LG)]],
}
if __name__ == "__main__":
    ev = C.Evaluator()
    out = {}
    for proc in (True, False):
        cfg = (("proc", proc), ("dominic", 0.6))
        for sk, fl in FOURS.items():
            vs = C.variants(sk)
            for scope in ("both", "stack", "side"):
                vv = [v for v in vs if scope == "both" or v[3] == scope]
                b = {rd: G.obj_of(ev, sk, [], vv, cfg, rd) for rd in C.READINGS}
                for j in fl:
                    r = {rd: G.obj_of(ev, sk, j, vv, cfg, rd) - b[rd] for rd in C.READINGS}
                    lab = f"{'proc' if proc else 'noproc'}|{sk}|{scope}|" + ", ".join(h for h, _ in j)
                    out[lab] = r
                    print(f"{lab}: div {r['divisor']:+.4f} signed {r['signed']:+.4f}", flush=True)
    json.dump(out, open("results_extra.json", "w", encoding="utf-8"), indent=1)
    ev.close()
