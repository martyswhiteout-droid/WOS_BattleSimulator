"""Check fmodel reproduces recheck/rt06_model (AMBUSH_NO_MM=rearmost) where nothing changed."""
import os, sys, time, math
os.environ["AMBUSH_NO_MM"] = "rearmost"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src_copies"))
import rt06_model as O
import fmodel as F
rd = {"cut": "divisor", "dd": "X1"}
gj = [("Hank", "Leth+25 Hank/Hervor/Blanchette"), ("Gregory", "Atk+15 Def+10 Gregory/Philly"),
      ("Philly", "Atk+15 Def+10 Gregory/Philly"), ("Ligeia", "en-Def-25 Estrella/Ligeia/Hendrik")]
gjF = [("Hank", F.G_HANK), ("Gregory", F.G_GP), ("Philly", F.G_GP), ("Ligeia", F.G_LIG)]
for caps, own_j_old, own_j_new in ((["Seigel", "Ursar", "Viveca"], [], []),
                                   (["Seigel", "Dominic", "Viveca"], [("Jessie", "DD+25 Jessie/Jasser/Jeronimo")], [("Jessie", F.G_JES)])):
    for es in ("5-1-4", "4-0-6"):
        for scope in ("stack", "side"):
            osh, esh = O.shape("5-1-4"), O.shape(es)
            t0 = time.time()
            orow = O.side_rows(caps, own_j_old); erow = O.side_rows(["Seigel", "Estrella", "Aisling"], gj)
            Mo = O.mults(orow, erow, osh, esh, "rally", caps, rd); Me = O.mults(erow, orow, esh, osh, "garrison", ["Seigel", "Estrella", "Aisling"], rd)
            b_old = O.breakeven(osh, esh, Mo, Me, scope)
            t1 = time.time()
            orow = F.side_rows(caps, own_j_new); erow = F.side_rows(["Seigel", "Estrella", "Aisling"], gjF)
            Mo = F.mults(orow, erow, osh, esh, "rally", caps, rd); Me = F.mults(erow, orow, esh, osh, "garrison", ["Seigel", "Estrella", "Aisling"], rd)
            b_new = F.breakeven(osh, esh, Mo, Me, scope)
            t2 = time.time()
            print(caps[1], es, scope, round(b_old, 6), round(b_new, 6), "diff", f"{b_new-b_old:+.2e}", f"t_old {t1-t0:.2f}s t_new {t2-t1:.2f}s")
