"""seq: sequential rallies against one garrison (absolute troop numbers, the garrison's survivors carried over, no
healing / reinforcement; each rally has size 1, the garrison starts at B x its shape).  A generalisation of
recheck/multilib.multi_rally (different rallies may follow each other).  Multipliers are rebuilt before every rally
from the classes still standing ('needs' rows).  MODEL-BASED."""
from __future__ import annotations

import common as C
import fmodel as F

PRES = 1e-9


def seq_job(args):
    attackers, defender, B, scope, cfg, reading = args
    C.apply_cfg(cfg)
    d_caps, d_join, d_shape = defender
    dsh = F.shape(d_shape)
    E = {c: dsh[c] * B for c in F.CL}
    orig = sum(E.values())
    rd = {"cut": reading, "dd": "X1"}
    d_rows = F.side_rows(list(d_caps), list(d_join))
    out = []
    for a_caps, a_join, a_shape in attackers:
        ash = F.shape(a_shape)
        a_rows = F.side_rows(list(a_caps), list(a_join))
        pres = {c: (1.0 if E[c] > PRES else 0.0) for c in F.CL}
        Mo = F.mults(a_rows, d_rows, ash, pres, "rally", list(a_caps), rd)
        Me = F.mults(d_rows, a_rows, pres, ash, "garrison", list(d_caps), rd)
        E_start = dict(E)
        A, E, a0, e0, t = F.race_state(ash, E, Mo, Me, scope)
        out.append(dict(garr_rem=sum(E.values()) / orig, garr_classes={c: E[c] / orig for c in F.CL},
                        inf_killed=E_start["I"] - E["I"], rally_surv=sum(A.values()) / a0,
                        wiped=sum(E.values()) <= 1e-9, t=t))
        if sum(E.values()) <= 1e-9:
            break
    return out


def run_many(ev, reqs):
    """reqs: list of seq args; uses ev's pool; returns list of results (not cached)."""
    return list(ev.ex.map(seq_job, reqs, chunksize=1))
