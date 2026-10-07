import os, sys, time
os.environ["AMBUSH_NO_MM"] = sys.argv[1] if len(sys.argv) > 1 else "none"
import rt06_model as M, multilib as L, rt07_shape as S7
S = M.SETS["set1 rally Seigel/Ursar/Viveca"]; en = M.ENEMY_LINES[S["enemy"]]
own_rows = M.side_rows(S["captains"], []); en_rows = M.side_rows(en["captains"], en["joiners"])
for osh_s, esh_s in (("60-40-0", "5-1-4"), ("50-10-40", "4-3-3"), ("60-40-0", "6-4-0")):
    osh = {k: v for k, v in zip("ILM", [float(x)/100 for x in osh_s.split("-")])}
    esh = M.shape(esh_s)
    Mo = M.mults(own_rows, en_rows, osh, esh, S["role"], S["captains"], S7.READING)
    Me = M.mults(en_rows, own_rows, esh, osh, en["role"], en["captains"], S7.READING)
    for sc in ("stack", "side"):
        for B in (0.6, 1.0):
            t0 = time.time(); a = M.race(osh, esh, Mo, Me, sc, B); t1 = time.time() - t0
            b = L.margin_via_state(osh, esh, Mo, Me, sc, B)
            print(sys.argv[1] if len(sys.argv) > 1 else "none", osh_s, esh_s, sc, B, f"race {a:.12f} state {b:.12f} diff {abs(a-b):.2e}  race time {t1:.2f}s")
