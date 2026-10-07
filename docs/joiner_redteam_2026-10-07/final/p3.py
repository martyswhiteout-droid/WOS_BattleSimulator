"""p3: objectives beyond the greedy -- 4-3-3 check (S1, S2), two-rally wind-down at B = 1.5 (S1, S2 vs the S3 garrison),
S3 survival of two sequential rallies at B = 1.0, S4 + S1 sequences at B = 1.5 (per S4 flag choice), Hank S2 duty
sensitivity, formation sweeps of the final fours.  MODEL-BASED.
Usage: py p3.py [proc]   (proc: everything with the troop-proc EV multipliers -- the PRIMARY case since 2026-10-08)"""
import json
import os
import sys
import time

import common as C
import fmodel as F
import greedy as G
import seq as Q

PROC = len(sys.argv) > 1 and sys.argv[1] == "proc"
TAG = "_proc" if PROC else ""
HERE = os.path.dirname(os.path.abspath(__file__))
P12 = json.load(open(os.path.join(HERE, f"results_p12{TAG}.json"), encoding="utf-8"))
P12_BASE = json.load(open(os.path.join(HERE, "results_p12.json"), encoding="utf-8"))
OUT = os.path.join(HERE, f"results_p3{TAG}.json")
LOG = open(os.path.join(HERE, f"p3{TAG}.log"), "a", encoding="utf-8")
GAR = ("Seigel", "Estrella", "Aisling")
S1C = ("Seigel", "Ursar", "Viveca")
S2C = ("Seigel", "Dominic", "Viveca")
S4C = ("Hank", "Dominic", "Viveca")
BASELINE = {"S1": [("Gregory", F.G_GP), ("Philly", F.G_GP), ("Jessie", F.G_JES), ("Ligeia", F.G_LIG)],
            "S2": [("Hank", F.G_HANK), ("Gregory", F.G_GP), ("Ligeia", F.G_LIG), ("Philly", F.G_GP)],
            "S3": [("Hank", F.G_HANK), ("Gregory", F.G_GP), ("Philly", F.G_GP), ("Ligeia", F.G_LIG)]}
GAR_FOUR = [tuple(x) for x in F.ENEMY_LINES["G_S3"]["joiners"]]


def log(s):
    print(s, flush=True)
    LOG.write(s + "\n")
    LOG.flush()


def T(j):
    return tuple(tuple(x) for x in j)


def cfg_of(dom, proc=PROC, **kw):
    d = [("proc", proc), ("dominic", dom)] + sorted(kw.items())
    return tuple(d)


def four(key, which="primary"):
    if TAG and not key.endswith(TAG):
        key = key + TAG
    return [tuple(x) for x in P12[key][which]["four"]]


def main():
    t0 = time.time()
    ev = C.Evaluator(workers=26)
    res = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}

    def save():
        json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, default=str)
        ev.save()

    # ---------------------------------------------------------------- formation sweeps of the final fours
    sw = {}
    for setkey, dom in (("S1", 0.6), ("S2", 0.6), ("S2", 0.0)):
        key = f"{setkey}|dominic{dom}" + TAG
        cfg = cfg_of(dom)
        for lab, j in (("final", four(key)), ("captains", [])) + ((("final_noproc", [tuple(x) for x in P12_BASE[f"{setkey}|dominic{dom}"]["primary"]["four"]]),) if PROC else ()):
            for scope in ("both", "stack", "side"):
                vs_fn = (lambda s, sc=scope, sk=setkey: [v for v in C.variants(sk, s) if sc == "both" or v[3] == sc])
                r = G.sweep(ev, setkey, j, cfg, vs_fn)
                sw[f"{key}|{lab}|{scope}"] = list(r.items())[:8] + [("5-1-4", r.get("5-1-4")), ("4-3-3", r.get("4-3-3")),
                                                                     ("5-2-3", r.get("5-2-3")), ("6-4-0", r.get("6-4-0"))]
                log(f"sweep {key} {lab} {scope}: {[(s, round(v, 4)) for s, v in list(r.items())[:5]]}  5-1-4 {r.get('5-1-4'):.4f}")
    key = "S3|dominic0.6" + TAG
    cfg = cfg_of(0.6)
    for lab, j in (("final", four(key)), ("captains", [])) + ((("final_noproc", [tuple(x) for x in P12_BASE["S3|dominic0.6"]["primary"]["four"]]),) if PROC else ()):
        for scope in ("stack", "side"):
            vs_fn = (lambda s, sc=scope: [v for v in C.variants("S3", s) if v[3] == sc])
            r = G.sweep(ev, "S3", j, cfg, vs_fn)
            sw[f"{key}|{lab}|{scope}"] = list(r.items())[:8] + [("5-1-4", r.get("5-1-4")), ("4-0-6", r.get("4-0-6")), ("6-4-0", r.get("6-4-0"))]
            log(f"sweep {key} {lab} {scope}: {[(s, round(v, 4)) for s, v in list(r.items())[:5]]}")
    res["sweeps"] = sw
    save()

    # ---------------------------------------------------------------- 4-3-3 check for S1 / S2
    chk = {}
    for setkey, dom in (("S1", 0.6), ("S2", 0.6), ("S2", 0.0)):
        key = f"{setkey}|dominic{dom}"
        cfg = cfg_of(dom)
        prim = C.candidates("primary")
        for own in ("5-1-4", "4-3-3"):
            vs = C.variants(setkey, own)
            for lab, j in (("final", four(key)), ("baseline", BASELINE[setkey]), ("captains", [])):
                if lab == "captains":
                    ev.run([(setkey, (), v, cfg) for v in vs])
                    chk[f"{key}|{own}|{lab}"] = {"robust_lnB_div": G.obj_of(ev, setkey, [], vs, cfg, "divisor"),
                                                 "robust_lnB_signed": G.obj_of(ev, setkey, [], vs, cfg, "signed")}
                    continue
                a = G.analyse(ev, setkey, cfg, vs, [tuple(x) for x in j], prim, thr=0.025)
                chk[f"{key}|{own}|{lab}"] = {"robust_lnB_div": a["four_divisor"], "robust_lnB_signed": a["four_signed"],
                                             "gain_div": a["gain_divisor"], "gain_signed": a["gain_signed"],
                                             "better_swaps": [r for r in a["runner_ups"] if r["delta_div"] > 1e-6]}
                log(f"433 {key} {own} {lab}: lnB {a['four_divisor']:+.4f} gain {a['gain_divisor']:+.4f}; better swaps "
                    f"{[(r['slot'], r['replace_with'], round(r['delta_div'], 4)) for r in a['runner_ups'] if r['delta_div'] > 1e-6][:4]}")
    res["check_433"] = chk
    save()

    # ---------------------------------------------------------------- two-rally wind-down (S1, S2) at B = 1.5
    wd = []
    reqs, meta = [], []
    for setkey, caps, dom in (("S1", S1C, 0.6), ("S2", S2C, 0.6), ("S2", S2C, 0.0)):
        key = f"{setkey}|dominic{dom}"
        for lab, j in (("final", four(key)), ("baseline", BASELINE[setkey]), ("captains", [])):
            for es in C.GAR_SHAPES:
                for sc in C.SCOPES:
                    for rd in C.READINGS:
                        att = ((caps, T(j), "5-1-4"),) * 2
                        reqs.append((att, (GAR, T(GAR_FOUR), es), 1.5, sc, cfg_of(dom), rd))
                        meta.append(dict(set=key, four=lab, joiners=[h for h, _ in j], garrison=es, scope=sc, reading=rd))
    out = Q.run_many(ev, reqs)
    for m, o in zip(meta, out):
        m["seq"] = o
        wd.append(m)
    res["winddown_B1.5"] = wd
    save()
    log(f"wind-down done {time.time() - t0:.0f}s")

    # ---------------------------------------------------------------- S3 survival: two sequential rallies at B = 1.0
    sv = []
    reqs, meta = [], []
    key = "S3|dominic0.6"
    for lab, j in (("final", four(key)), ("baseline", BASELINE["S3"]), ("captains", [])):
        for own, sc in (("5-1-4", "stack"), ("4-0-6", "side"), ("5-1-4", "side"), ("4-0-6", "stack")):
            for line, es in (("R_S1", "5-1-4"), ("R_S1", "4-3-3"), ("R_S2", "5-1-4"), ("R_S2", "5-2-3")):
                L = F.ENEMY_LINES[line]
                for rd in C.READINGS:
                    att = ((tuple(L["captains"]), T(L["joiners"]), es),) * 2
                    reqs.append((att, (GAR, T(j), own), 1.0, sc, cfg_of(0.6), rd))
                    meta.append(dict(four=lab, joiners=[h for h, _ in j], garrison_shape=own, scope=sc, rally=line, rally_shape=es, reading=rd))
    out = Q.run_many(ev, reqs)
    for m, o in zip(meta, out):
        m["seq"] = o
        sv.append(m)
    res["s3_survival_B1.0"] = sv
    save()
    log(f"S3 survival done {time.time() - t0:.0f}s")

    # ---------------------------------------------------------------- S4 + S1 at B = 1.5
    s1four = T(four("S1|dominic0.6"))
    sq = []
    for dom in (0.6, 0.0):
        k4 = f"S4|dominic{dom}" + TAG
        shp = P12[k4]["shape"]
        f4 = four(k4)
        variants4 = [("S1 alone", None), ("S1 + S1", "S1"), ("S4 captains+Mia + S1", [tuple(x) for x in C.SETS["S4"]["fixed"]]),
                     ("S4 final + S1", f4), ("S4 only-def + S1", four(k4, "only_def")), ("S4 only-off + S1", four(k4, "only_off"))]
        # every primary single flag beside Mia, and every swap of the final four
        for g in C.candidates("all"):
            h = C.pick_hero(g, ["Mia"], list(S4C))
            variants4.append((f"S4 Mia+{h} [{g}] + S1", [("Mia", F.G_MIA), (h, g)]))
        for i in range(1, 4):
            others = f4[:i] + f4[i + 1:]
            for g in C.candidates("all"):
                if g == f4[i][1] or not C.allowed(g, others):
                    continue
                h = C.pick_hero(g, [x for x, _ in others], list(S4C))
                variants4.append((f"S4 final, {f4[i][0]} -> {h} [{g}] + S1", others[:i] + [(h, g)] + others[i:]))
        reqs, meta = [], []
        for lab, j in variants4:
            for es in C.GAR_SHAPES:
                for sc in C.SCOPES:
                    for rd in C.READINGS:
                        if j is None:
                            att = ((S1C, s1four, "5-1-4"),)
                        elif j == "S1":
                            att = ((S1C, s1four, "5-1-4"),) * 2
                        else:
                            att = ((S4C, T(j), shp), (S1C, s1four, "5-1-4"))
                        reqs.append((att, (GAR, T(GAR_FOUR), es), 1.5, sc, cfg_of(dom), rd))
                        meta.append(dict(dominic=dom, label=lab, s4_shape=shp, garrison=es, scope=sc, reading=rd))
        out = Q.run_many(ev, reqs)
        for m, o in zip(meta, out):
            m["seq"] = o
            sq.append(m)
        log(f"S4+S1 dominic {dom} done ({len(reqs)} sequences) {time.time() - t0:.0f}s")
    res["s4_then_s1_B1.5"] = sq
    save()

    # ---------------------------------------------------------------- Hank S2 duty 0.4 (reading R-n, 2 turns)
    hk = {}
    for dom in (0.6,):
        k4 = f"S4|dominic{dom}" + TAG
        shp = P12[k4]["shape"]
        cfg = cfg_of(dom, hank_duty=0.4)
        vs = C.variants("S4", shp)
        f4, _ = G.greedy(ev, "S4", cfg, vs, C.candidates("primary"), log=lambda s: None)
        a = G.analyse(ev, "S4", cfg, vs, f4, C.candidates("primary"))
        swp = G.sweep(ev, "S4", f4, cfg, lambda s: C.variants("S4", s))
        hk[k4] = {"four": f4, "four_divisor": a["four_divisor"], "gain_divisor": a["gain_divisor"], "sweep_top": list(swp.items())[:6]}
        log(f"Hank duty 0.4: {[h for h, _ in f4]} {a['four_divisor']:+.4f}; shape {list(swp.items())[:3]}")
    res["hank_s2_duty_0.4"] = hk
    save()

    # ---------------------------------------------------------------- attribution: the round-3 enemies (line c)
    att = {}
    for setkey, dom in (("S1", 0.6), ("S2", 0.6), ("S3", 0.6)):
        key = f"{setkey}|dominic{dom}"
        cfg = cfg_of(dom)
        vs_old = C.variants_old(setkey)
        vs_new = C.variants(setkey)
        f_old, _ = G.greedy(ev, setkey, cfg, vs_old, C.candidates("primary"), log=lambda s: None)
        rec = {"four_vs_line_c": f_old}
        for lab, j in (("final", four(key)), ("baseline", BASELINE[setkey]), ("four_vs_line_c", f_old)):
            for en, vs in (("new_enemy", vs_new), ("line_c", vs_old)):
                ev.run([(setkey, T(j), v, cfg) for v in vs] + [(setkey, (), v, cfg) for v in vs])
                rec[f"{lab}|{en}"] = G.obj_of(ev, setkey, [tuple(x) for x in j], vs, cfg, "divisor") - G.obj_of(ev, setkey, [], vs, cfg, "divisor")
                rec[f"{lab}|{en}|signed"] = G.obj_of(ev, setkey, [tuple(x) for x in j], vs, cfg, "signed") - G.obj_of(ev, setkey, [], vs, cfg, "signed")
        att[key] = rec
        log(f"attribution {key}: four vs line c {[h for h, _ in f_old]}; " + "; ".join(f"{k} {v:+.3f}" for k, v in rec.items() if k != "four_vs_line_c"))
    res["attribution_line_c"] = att
    save()
    ev.close()
    log(f"P3 DONE {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
