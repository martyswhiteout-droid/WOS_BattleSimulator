import runpy, io, contextlib, math
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path("forensics.py")
troops, skills, idx, uniq, T_mid, B = g["troops"], g["skills"], g["idx"], g["uniq"], g["T_mid"], g["B"]
SIDES = ("attacker", "defender")
for nm, p in (("Ambusher", 0.2), ("Volley", 0.1), ("Crystal Gunpowder", 0.3), ("Crystal Lance", 0.15)):
    for grp in ("W", "L"):
        k = t = 0; n = 0
        for bid in uniq:
            for side in SIDES:
                if (idx[bid]["winner"] == side) != (grp == "W"):
                    continue
                cls = {"Ambusher": "Lancer", "Crystal Lance": "Lancer"}.get(nm, "Marksman")
                if B[bid][side[:3]]["formation"][cls] <= 0:
                    continue
                v = troops[(bid, side)].get(nm)
                if v and v[0] is None:
                    continue
                k += (v[0] if v else 0); t += T_mid(bid); n += 1
        print(f"{nm:18s} {grp} sides={n:2d} count={k:4d} battle-turns={t:6.1f} per turn={k/t:.3f} (p={p}) z={(k-p*t)/math.sqrt(t*p*(1-p)):+.2f}")
