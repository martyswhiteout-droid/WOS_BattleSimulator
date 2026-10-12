import runpy, io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path("forensics.py")
troops, IDS = g["troops"], g["IDS"]
def m(tr, nm):
    v = tr.get(nm)
    if v is None: return "0", "n/a"
    return ("unread" if v[0] is None else str(v[0])), (v[2] or "unread")
print("| Battle | Att IW members | Att IW level | Att MP members | Att MP level | Att SF members | Att SF level | Def IW members | Def IW level | Def MP members | Def MP level | Def SF members | Def SF level |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for bid in IDS:
    cells = []
    for side in ("attacker","defender"):
        for nm in ("Indomitable Wall","Meridian Phalanx","Starfire"):
            cells += list(m(troops[(bid, side)], nm))
    print(f"| {bid} | " + " | ".join(cells) + " |")
