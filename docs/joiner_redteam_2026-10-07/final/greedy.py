"""greedy: single-flag tables, greedy fours (one 1-swap pass, repeated until stable), marginal gains, runner-ups and
shape sweeps on top of common.Evaluator.  MODEL-BASED."""
from __future__ import annotations

import math

import common as C
import fmodel as F


def shapes_grid(min_inf=2):
    out = []
    for i in range(min_inf, 11):
        for l in range(0, 11 - i):
            m = 10 - i - l
            out.append(f"{i * 10}-{l * 10}-{m * 10}")
    return out


def norm_shape(s):
    """'50-10-40' -> '5-1-4' when divisible (cosmetic)."""
    p = [int(x) for x in s.split("-")]
    if all(x % 10 == 0 for x in p):
        return "-".join(str(x // 10) for x in p)
    return s


def objective(setkey, vals, vs, reading="divisor"):
    return min(C.metric(setkey, vals[v], reading) for v in vs)


def score(setkey, val):
    """S1-S3 objective already ln B; S4 objective = ln(enemy Infantry killed) so that gains are ratio-like."""
    return val if setkey != "S4" else math.log(max(val, 1e-12))


def evaluate(ev, setkey, joiners, vs, cfg):
    return ev.vals(setkey, joiners, vs, cfg)


def obj_of(ev, setkey, joiners, vs, cfg, reading="divisor"):
    return score(setkey, objective(setkey, evaluate(ev, setkey, joiners, vs, cfg), vs, reading))


def greedy(ev, setkey, cfg, vs, cands, reading="divisor", n_total=4, log=print):
    S = C.SETS[setkey]
    caps = S["captains"]
    fixed = list(S["fixed"])
    chosen = list(fixed)
    trace = []
    while len(chosen) < n_total:
        trials = []
        for g in cands:
            if not C.allowed(g, chosen):
                continue
            h = C.pick_hero(g, [x for x, _ in chosen], caps)
            trials.append((g, chosen + [(h, g)]))
        ev.run([(setkey, tuple(j), v, cfg) for _, j in trials for v in vs])
        scored = sorted(((obj_of(ev, setkey, j, vs, cfg, reading), g, j) for g, j in trials), key=lambda x: -x[0])
        trace.append([(g, round(s, 4)) for s, g, _ in scored[:8]])
        chosen = scored[0][2]
        log(f"   {setkey} {dict(cfg)} slot {len(chosen)}: {scored[0][1]} {scored[0][0]:+.4f}  (next: "
            + "; ".join(f"{g} {s:+.4f}" for s, g, _ in scored[1:4]) + ")")
    # 1-swap passes until stable (max 3)
    cur = obj_of(ev, setkey, chosen, vs, cfg, reading)
    for _ in range(3):
        improved = False
        for i in range(len(fixed), len(chosen)):
            others = chosen[:i] + chosen[i + 1:]
            trials = []
            for g in cands:
                if g == chosen[i][1] or not C.allowed(g, others):
                    continue
                h = C.pick_hero(g, [x for x, _ in others], caps)
                trials.append(others[:i] + [(h, g)] + others[i:])
            ev.run([(setkey, tuple(j), v, cfg) for j in trials for v in vs])
            for j in trials:
                s = obj_of(ev, setkey, j, vs, cfg, reading)
                if s > cur + 1e-6:
                    chosen, cur, improved = j, s, True
        if not improved:
            break
    return chosen, trace


def analyse(ev, setkey, cfg, vs, four, cands_all, thr=0.025):
    """total gain, per-variant gains, marginal gains (both readings), runner-ups within thr of the four (divisor)."""
    S = C.SETS[setkey]
    caps = S["captains"]
    fixed = list(S["fixed"])
    base = fixed
    out = {"four": four}
    reqs = [(setkey, tuple(base), v, cfg) for v in vs] + [(setkey, tuple(four), v, cfg) for v in vs]
    minus = []
    for i in range(len(fixed), len(four)):
        minus.append(four[:i] + four[i + 1:])
    reqs += [(setkey, tuple(j), v, cfg) for j in minus for v in vs]
    swaps = []
    for i in range(len(fixed), len(four)):
        others = four[:i] + four[i + 1:]
        for g in cands_all:
            if g == four[i][1] or not C.allowed(g, others):
                continue
            h = C.pick_hero(g, [x for x, _ in others], caps)
            swaps.append((i, g, others[:i] + [(h, g)] + others[i:]))
    reqs += [(setkey, tuple(j), v, cfg) for _, _, j in swaps for v in vs]
    ev.run(reqs)
    for rd in C.READINGS:
        b = obj_of(ev, setkey, base, vs, cfg, rd)
        f = obj_of(ev, setkey, four, vs, cfg, rd)
        out[f"base_{rd}"] = b
        out[f"four_{rd}"] = f
        out[f"gain_{rd}"] = f - b
        vb = evaluate(ev, setkey, base, vs, cfg)
        vf = evaluate(ev, setkey, four, vs, cfg)
        out[f"per_variant_{rd}"] = {C.vlabel(v): (score(setkey, C.metric(setkey, vf[v], rd)) - score(setkey, C.metric(setkey, vb[v], rd)))
                                    for v in vs}
        out[f"raw_{rd}"] = {C.vlabel(v): vf[v][rd] for v in vs}
        out[f"raw_base_{rd}"] = {C.vlabel(v): vb[v][rd] for v in vs}
        out[f"marginal_{rd}"] = {}
        for i, j in zip(range(len(fixed), len(four)), minus):
            out[f"marginal_{rd}"][f"{four[i][0]} [{four[i][1]}]"] = f - obj_of(ev, setkey, j, vs, cfg, rd)
    f = out["four_divisor"]
    runners = []
    for i, g, j in swaps:
        s = obj_of(ev, setkey, j, vs, cfg, "divisor")
        s2 = obj_of(ev, setkey, j, vs, cfg, "signed")
        if s >= f - thr:
            runners.append(dict(slot=f"{four[i][0]}", replace_with=f"{j[i][0]} [{g}]", tier=F.J[g]["tier"],
                                delta_div=s - f, delta_signed=s2 - out["four_signed"]))
    out["runner_ups"] = sorted(runners, key=lambda r: -r["delta_div"])
    return out


def singles(ev, setkey, cfg, vs, cands_all):
    S = C.SETS[setkey]
    caps = S["captains"]
    fixed = list(S["fixed"])
    reqs = [(setkey, tuple(fixed), v, cfg) for v in vs]
    sets = {}
    for g in cands_all:
        h = C.pick_hero(g, [x for x, _ in fixed], caps)
        sets[g] = fixed + [(h, g)]
        reqs += [(setkey, tuple(sets[g]), v, cfg) for v in vs]
    ev.run(reqs)
    vb = evaluate(ev, setkey, fixed, vs, cfg)
    rows = {}
    for g, j in sets.items():
        vf = evaluate(ev, setkey, j, vs, cfg)
        r = {"hero": j[-1][0], "tier": F.J[g]["tier"], "cat": F.J[g]["cat"]}
        for rd in C.READINGS:
            per = {C.vlabel(v): score(setkey, C.metric(setkey, vf[v], rd)) - score(setkey, C.metric(setkey, vb[v], rd)) for v in vs}
            r[f"per_{rd}"] = per
            r[f"robust_{rd}"] = obj_of(ev, setkey, j, vs, cfg, rd) - obj_of(ev, setkey, fixed, vs, cfg, rd)
            r[f"mean_{rd}"] = sum(per.values()) / len(per)
            r[f"worstgain_{rd}"] = min(per.values())
            if setkey == "S4":
                r[f"inf_killed_robust_{rd}"] = objective(setkey, vf, vs, rd)
        rows[g] = r
    return rows


def sweep(ev, setkey, joiners, cfg, vs_fn, grid=None, reading="divisor"):
    grid = grid or shapes_grid()
    reqs = []
    for s in grid:
        reqs += [(setkey, tuple(joiners), v, cfg) for v in vs_fn(s)]
    ev.run(reqs)
    res = {}
    for s in grid:
        vs = vs_fn(s)
        res[norm_shape(s)] = obj_of(ev, setkey, joiners, vs, cfg, reading)
    return dict(sorted(res.items(), key=lambda kv: -kv[1]))
