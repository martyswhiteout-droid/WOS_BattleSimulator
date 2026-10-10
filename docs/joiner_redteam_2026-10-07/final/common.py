"""common: sets, enemy variants, the job function and a cached parallel evaluator.  MODEL-BASED (fmodel docstring)."""
from __future__ import annotations

import math
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor

import fmodel as F

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_FILE = os.path.join(HERE, os.environ.get("FCACHE", "cache.pkl"))
READINGS = ("divisor", "signed")
GAR_SHAPES = ("5-1-4", "4-0-6", "5-2-3")
SCOPES = ("stack", "side")

SETS = {
    "S1": dict(name="S1 rally Seigel/Ursar/Viveca", role="rally", captains=["Seigel", "Ursar", "Viveca"], fixed=[]),
    "S2": dict(name="S2 rally Seigel/Dominic/Viveca", role="rally", captains=["Seigel", "Dominic", "Viveca"], fixed=[]),
    "S3": dict(name="S3 garrison Seigel/Estrella/Aisling", role="garrison", captains=["Seigel", "Estrella", "Aisling"], fixed=[]),
    "S4": dict(name="S4 softener rally Hank/Dominic/Viveca + Mia", role="rally", captains=["Hank", "Dominic", "Viveca"],
               fixed=[("Mia", F.G_MIA)]),
}


def variants(setkey, own=None):
    """variant = (own_shape, enemy_line, enemy_shape, scope, B or None)."""
    if setkey in ("S1", "S2"):
        own = own or "5-1-4"
        return [(own, "G_S3", es, sc, None) for es in GAR_SHAPES for sc in SCOPES]
    if setkey == "S3":
        out = []
        for line, es in (("R_S1", "5-1-4"), ("R_S1", "4-3-3"), ("R_S2", "5-1-4"), ("R_S2", "5-2-3")):
            if own:
                out += [(own, line, es, sc, None) for sc in SCOPES]
            else:
                out += [("5-1-4", line, es, "stack", None), ("4-0-6", line, es, "side", None)]
        return out
    if setkey == "S4":
        return [(own, "G_S3", es, sc, B) for B in (1.5, 2.0) for es in GAR_SHAPES for sc in SCOPES]
    raise KeyError(setkey)


OLD_SHAPES = ("5-1-4", "4-3-3", "3-5-2", "6-4-0")


def variants_old(setkey):
    """round-3 enemies (line c) at the round-3 four enemy shapes, both scopes -- attribution cross-check only."""
    if setkey in ("S1", "S2"):
        return [("5-1-4", "G_c", es, sc, None) for es in OLD_SHAPES for sc in SCOPES]
    if setkey == "S3":
        out = []
        for es in OLD_SHAPES:
            out += [("5-1-4", "R_c", es, "stack", None), ("4-0-6", "R_c", es, "side", None)]
        return out
    raise KeyError(setkey)


def vlabel(v):
    own, line, es, sc, B = v
    s = f"{line}@{es}|{sc}|own {own}"
    return s + (f"|B{B}" if B else "")


def apply_cfg(cfg):
    cfg = dict(cfg)
    F.PROC = bool(cfg.get("proc", False))
    F.set_dominic(cfg.get("dominic", 0.6))
    F.set_hank_s2_duty(cfg.get("hank_duty", 0.2))
    F.AMBUSH_NO_MM = cfg.get("amb", "rearmost")
    F.AMP_FORM = cfg.get("ampform", "X1")


def sides(setkey, joiners, v, reading):
    S = SETS[setkey]
    own, line, es, sc, B = v
    en = F.ENEMY_LINES[line]
    osh, esh = F.shape(own), F.shape(es)
    own_rows = F.side_rows(S["captains"], list(joiners))
    en_rows = F.side_rows(en["captains"], en["joiners"])
    rd = {"cut": reading, "dd": "X1"}
    Mo = F.mults(own_rows, en_rows, osh, esh, S["role"], S["captains"], rd)
    Me = F.mults(en_rows, own_rows, esh, osh, en["role"], en["captains"], rd)
    return osh, esh, Mo, Me


def job(args):
    """(setkey, joiners tuple, variant, cfg tuple) -> {reading: value}.  S1-S3: ln break-even B.
    S4: dict of softener metrics at garrison size B."""
    setkey, joiners, v, cfg = args
    apply_cfg(cfg)
    out = {}
    for rd in READINGS:
        osh, esh, Mo, Me = sides(setkey, joiners, v, rd)
        if v[4] is None:
            out[rd] = math.log(F.breakeven(osh, esh, Mo, Me, v[3]))
        else:
            B = v[4]
            E0 = {c: esh[c] * B for c in F.CL}
            A, E, a0, e0, t = F.race_state(osh, E0, Mo, Me, v[3])
            out[rd] = dict(inf_killed=E0["I"] - E["I"], tot_killed=e0 - sum(E.values()),
                           inf_frac=(E0["I"] - E["I"]) / E0["I"] if E0["I"] > 0 else 0.0,
                           t=t, own_left=sum(A.values()) / a0, garr_left=sum(E.values()) / e0,
                           left={c: E[c] for c in F.CL})
    return out


def key_of(setkey, joiners, v, cfg):
    return (setkey, tuple(sorted(joiners)), v, tuple(sorted(dict(cfg).items())))


class Evaluator:
    def __init__(self, workers=int(os.environ.get('FWORKERS', '26'))):
        self.ex = ProcessPoolExecutor(max_workers=workers)
        self.cache = {}
        if os.path.exists(CACHE_FILE):
            try:
                self.cache = pickle.load(open(CACHE_FILE, "rb"))
            except Exception:
                self.cache = {}
        self.n_run = 0
        self.t_last_save = time.time()

    def save(self):
        tmp = CACHE_FILE + ".tmp"
        pickle.dump(self.cache, open(tmp, "wb"))
        os.replace(tmp, CACHE_FILE)

    def run(self, requests):
        """requests: list of (setkey, joiners, variant, cfg).  Fills the cache, returns nothing."""
        todo, seen = [], set()
        for r in requests:
            k = key_of(*r)
            if k not in self.cache and k not in seen:
                seen.add(k)
                todo.append((k, (r[0], tuple(r[1]), r[2], tuple(sorted(dict(r[3]).items())))))
        if todo:
            res = self.ex.map(job, [a for _, a in todo], chunksize=1)
            for (k, _), v in zip(todo, res):
                self.cache[k] = v
            self.n_run += len(todo)
            if time.time() - self.t_last_save > 30:
                self.save()
                self.t_last_save = time.time()

    def get(self, setkey, joiners, v, cfg):
        return self.cache[key_of(setkey, joiners, v, cfg)]

    def vals(self, setkey, joiners, vs, cfg):
        self.run([(setkey, joiners, v, cfg) for v in vs])
        return {v: self.get(setkey, joiners, v, cfg) for v in vs}

    def close(self):
        self.save()
        self.ex.shutdown()


# ------------------------------------------------------------------ hero picking / candidates
def pick_hero(group, used, captains):
    heroes = F.J[group]["heroes"]
    order = [h for h in heroes if h not in captains] + [h for h in heroes if h in captains]
    for h in order:
        if h not in used:
            return h
    return order[0]          # a duplicate copy (another player with the same hero), as rt06_rank


def candidates(tier="primary", cats=None):
    out = []
    for g, d in F.J.items():
        if tier == "primary" and d["tier"] != "primary":
            continue
        if cats and d["cat"] not in cats:
            continue
        out.append(g)
    return out


def family(g):
    return F.J[g].get("family", g)


def allowed(g, chosen):
    fam = family(g)
    for _, cg in chosen:
        if family(cg) == fam and cg != g:
            return False
    return True


# ------------------------------------------------------------------ objectives
def metric(setkey, val, reading):
    """scalar per variant: ln B (S1-S3) or enemy Infantry killed (S4)."""
    x = val[reading]
    return x if not isinstance(x, dict) else x["inf_killed"]


def robust(ev, setkey, joiners, vs, cfg, reading="divisor"):
    d = ev.vals(setkey, joiners, vs, cfg)
    return min(metric(setkey, d[v], reading) for v in vs)
