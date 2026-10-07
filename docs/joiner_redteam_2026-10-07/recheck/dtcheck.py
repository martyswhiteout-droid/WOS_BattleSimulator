import os, sys, math
rule = sys.argv[1]
os.environ["AMBUSH_NO_MM"] = rule
import rt06_model as M, rt07_shape as S7
S = M.SETS["set1 rally Seigel/Ursar/Viveca"]; en = M.ENEMY_LINES[S["enemy"]]
own_rows = M.side_rows(S["captains"], []); en_rows = M.side_rows(en["captains"], en["joiners"])
def auto_dt(osh, esh, B, Mo, Me):
    A = dict(osh); E = {c: v*B for c, v in esh.items()}; m = min(sum(A.values()), sum(E.values()))
    offA, ambA, touA, ampA = Mo; offE, ambE, touE, ampE = Me
    cA = {(c, t): offA[c]*ampA/(M.K[(c, t)]*touE[t]) for c in M.CL for t in M.CL}
    cE = {(c, t): offE[c]*ampE/(M.K[(c, t)]*touA[t]) for c in M.CL for t in M.CL}
    eps=1e-12
    pA0 = sum(math.sqrt(A[c]*m) for c in M.CL if A[c] > eps); pE0 = sum(math.sqrt(E[c]*m) for c in M.CL if E[c] > eps)
    rE = pA0*max(cA.values())*1.2; rA = pE0*max(cE.values())*1.2
    return 0.0025/max(rE/sum(E.values()), rA/sum(A.values()))
for osh_s in ("60-40-0", "50-10-40"):
  for esh_s in ("5-1-4", "6-4-0"):
    osh = M.shape(osh_s); esh = M.shape(esh_s)
    Mo = M.mults(own_rows, en_rows, osh, esh, S["role"], S["captains"], S7.READING)
    Me = M.mults(en_rows, own_rows, esh, osh, en["role"], en["captains"], S7.READING)
    for sc in ("stack", "side"):
        Bs = M.breakeven(osh, esh, Mo, Me, sc)
        d0 = auto_dt(osh, esh, Bs, Mo, Me)
        r = [M.race(osh, esh, Mo, Me, sc, Bs, dt=d0*f) for f in (1.0, 0.5, 0.25)]
        # break-even with dt/4 via simple bisection around Bs
        def g(B): return M.race(osh, esh, Mo, Me, sc, B, dt=auto_dt(osh, esh, B, Mo, Me)/4)
        lo, hi = Bs*0.9, Bs*1.1
        for _ in range(30):
            mid = (lo+hi)/2
            if g(mid) > 0: lo = mid
            else: hi = mid
        print(rule, osh_s, esh_s, sc, f"B*={Bs:.4f} margin@B* dt,dt/2,dt/4 = " + ", ".join(f"{x:+.5f}" for x in r) + f"  B*(dt/4)={lo:.4f}", flush=True)
