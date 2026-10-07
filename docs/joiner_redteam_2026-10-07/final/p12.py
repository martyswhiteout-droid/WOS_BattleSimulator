"""p12: Method steps 1-2 -- single-flag tables and greedy fours for S1-S4 (primary tier, OPEN tier, per-scope and
signed objectives), S4 shape iteration, S4 defensive-only / offensive-only fours.  MODEL-BASED.
Usage: py p12.py [proc]      (proc -> the troop-proc EV case, results_p12_proc.json; PRIMARY since the owner decision 2026-10-08)"""
import json
import os
import sys
import time

import common as C
import fmodel as F
import greedy as G

PROC = len(sys.argv) > 1 and sys.argv[1] == "proc"
TAG = "_proc" if PROC else ""
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, f"results_p12{TAG}.json")
LOG = open(os.path.join(HERE, f"p12{TAG}.log"), "a", encoding="utf-8")


def log(s):
    print(s, flush=True)
    LOG.write(s + "\n")
    LOG.flush()


def cfgs(setkey):
    base = [("proc", PROC)]
    if setkey in ("S2", "S4"):
        return [tuple(base + [("dominic", 0.6)]), tuple(base + [("dominic", 0.0)])]
    return [tuple(base + [("dominic", 0.6)])]


def cfgname(cfg):
    d = dict(cfg)
    return f"dominic{d['dominic']}" + ("_proc" if d.get("proc") else "")


def main():
    t0 = time.time()
    ev = C.Evaluator(workers=26)
    results = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    prim = C.candidates("primary")
    allc = C.candidates("all")
    for setkey in ("S1", "S2", "S3", "S4"):
        for cfg in cfgs(setkey):
            key = f"{setkey}|{cfgname(cfg)}"
            if key in results and results[key].get("done"):
                log(f"skip {key}")
                continue
            log(f"== {key}  ({time.time() - t0:.0f}s)")
            R = {}
            if setkey == "S4":
                fixed = C.SETS["S4"]["fixed"]
                sw0 = G.sweep(ev, "S4", fixed, cfg, lambda s: C.variants("S4", s))
                shape = next(iter(sw0))
                R["sweep_captains_mia"] = sw0
                log(f"   S4 sweep captains+Mia best: {list(sw0.items())[:5]}")
                hist = [shape]
                for it in range(3):
                    vs = C.variants("S4", shape)
                    four, _ = G.greedy(ev, "S4", cfg, vs, prim, log=log)
                    sw = G.sweep(ev, "S4", four, cfg, lambda s: C.variants("S4", s))
                    nshape = next(iter(sw))
                    log(f"   S4 iter {it}: four {[h for h, _ in four]} at {shape}; best shape with it {nshape} "
                        f"{list(sw.items())[:4]}")
                    R[f"sweep_four_iter{it}"] = {"four": four, "at": shape, "sweep": sw}
                    if G.norm_shape(nshape) == G.norm_shape(shape):
                        break
                    shape = nshape
                    hist.append(shape)
                R["shape"] = shape
                R["shape_history"] = hist
                vs_all = C.variants("S4", shape)
            else:
                vs_all = C.variants(setkey)
            vs_stack = [v for v in vs_all if v[3] == "stack"]
            vs_side = [v for v in vs_all if v[3] == "side"]
            log(f"   singles ({len(allc)} flags x {len(vs_all)} variants)")
            R["singles"] = G.singles(ev, setkey, cfg, vs_all, allc)
            log(f"   greedy primary robust_all")
            four, trace = G.greedy(ev, setkey, cfg, vs_all, prim, log=log)
            R["primary"] = G.analyse(ev, setkey, cfg, vs_all, four, allc)
            R["primary"]["trace"] = trace
            log(f"   -> {[h for h, _ in four]} gain div {R['primary']['gain_divisor']:+.4f} signed {R['primary']['gain_signed']:+.4f}")
            if False:     # (light mode disabled: the proc-EV case is now PRIMARY, owner decision 2026-10-08)
                R["done"] = True
                results[key] = R
                json.dump(results, open(OUT, "w", encoding="utf-8"), indent=1, default=str)
                ev.save()
                log(f"   saved ({time.time() - t0:.0f}s, jobs run {ev.n_run})")
                continue
            for nm, vs in (("stack", vs_stack), ("side", vs_side)):
                f4, _ = G.greedy(ev, setkey, cfg, vs, prim, log=lambda s: None)
                R[f"primary_{nm}"] = G.analyse(ev, setkey, cfg, vs, f4, prim)
                log(f"   scope {nm}: {[h for h, _ in f4]} gain div {R[f'primary_{nm}']['gain_divisor']:+.4f}")
            f4, _ = G.greedy(ev, setkey, cfg, vs_all, allc, log=lambda s: None)
            R["open_tier"] = G.analyse(ev, setkey, cfg, vs_all, f4, allc)
            log(f"   OPEN tier ('if the row is right'): {[h for h, _ in f4]} gain div {R['open_tier']['gain_divisor']:+.4f}")
            f4, _ = G.greedy(ev, setkey, cfg, vs_all, prim, reading="signed", log=lambda s: None)
            R["signed_objective"] = G.analyse(ev, setkey, cfg, vs_all, f4, prim)
            log(f"   signed objective: {[h for h, _ in f4]} gain signed {R['signed_objective']['gain_signed']:+.4f} "
                f"div {R['signed_objective']['gain_divisor']:+.4f}")
            if setkey == "S4":
                for cat in ("def", "off"):
                    cc = C.candidates("primary", cats=(cat,))
                    f4, _ = G.greedy(ev, "S4", cfg, vs_all, cc, log=lambda s: None)
                    R[f"only_{cat}"] = G.analyse(ev, "S4", cfg, vs_all, f4, cc)
                    sw = G.sweep(ev, "S4", f4, cfg, lambda s: C.variants("S4", s))
                    R[f"only_{cat}"]["sweep_top"] = list(sw.items())[:6]
                    log(f"   S4 only-{cat}: {[h for h, _ in f4]} robust ln kills {R[f'only_{cat}']['four_divisor']:+.4f}; "
                        f"its best shape {list(sw.items())[:2]}")
            R["done"] = True
            results[key] = R
            json.dump(results, open(OUT, "w", encoding="utf-8"), indent=1, default=str)
            ev.save()
            log(f"   saved ({time.time() - t0:.0f}s, jobs run {ev.n_run})")
    ev.close()
    log(f"ALL DONE {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
