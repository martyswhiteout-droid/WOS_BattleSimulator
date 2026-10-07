"""recheck Task 2: double / triple rallies (sets 1 and 2), captains only, divisor reading, X1."""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor
import rt06_model as M
import rt07_shape as S7
import multilib as L

SETS = ["set1 rally Seigel/Ursar/Viveca", "set2 rally Seigel/Dominic/Viveca"]
SCOPES = ("stack", "side")
RULES = ("rearmost", "none", "front")
OWN = ["60-40-0", "70-30-0", "50-10-40", "50-20-30", "40-30-30", "60-20-20", "40-20-40"]
ENS = S7.EN_SHAPES
BS = (0.5, 0.75, 1.0, 1.5, 2.0)
REQ_B = (1.0, 1.5, 2.0)
K = 3
PRES = 1e-9


def task(args):
    set_name, scope, rule, es, rebuild = args
    M.AMBUSH_NO_MM = rule
    S = M.SETS[set_name]
    en = M.ENEMY_LINES[S["enemy"]]
    own_rows = M.side_rows(S["captains"], [])
    en_rows = M.side_rows(en["captains"], en["joiners"])
    esh = M.shape(es)
    res = {}
    for os_ in OWN:
        osh = M.shape(os_)

        def mk(Edict):
            sh = {c: (1.0 if Edict[c] > PRES else 0.0) for c in M.CL}   # only presence matters ('needs' rows)
            Mo = M.mults(own_rows, en_rows, osh, sh, S["role"], S["captains"], S7.READING)
            Me = M.mults(en_rows, own_rows, sh, osh, en["role"], en["captains"], S7.READING)
            return Mo, Me
        Mo0, Me0 = mk({c: v for c, v in esh.items()})
        for B in BS:
            seq = L.multi_rally(osh, esh, Mo0, Me0, scope, B, K, rebuild=(mk if rebuild else None))
            res[f"{os_}|{B}"] = seq
    return dict(set=set_name, scope=scope, rule=rule, en=es, rebuild=rebuild, res=res)


def fmt_cell(seq, i):
    r = seq[i]
    return f"{r['garr_rem']:.3f}{'W' if r['win'] else ('*' if not r['own_alive'] else ' ')}"


if __name__ == "__main__":
    tasks = [(s, sc, ru, es, rb) for rb in (False, True) for s in SETS for sc in SCOPES for ru in RULES for es in ENS]
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=26) as ex:
        out = list(ex.map(task, tasks))
    print(f"# {len(tasks)} tasks in {time.time()-t0:.1f}s", file=sys.stderr)
    json.dump(out, open("multirally_results.json", "w", encoding="utf-8"), indent=1)
