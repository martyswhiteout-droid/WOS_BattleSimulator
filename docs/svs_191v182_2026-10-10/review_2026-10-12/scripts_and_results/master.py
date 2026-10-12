import runpy, io, contextlib, math
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path("forensics.py")
troops, skills, idx, uniq, T_mid, B, battle_T, tot, pc, num = (g[k] for k in ("troops","skills","idx","uniq","T_mid","B","battle_T","tot","pc","num"))
IDS = g["IDS"]
SIDES = ("attacker", "defender"); OTHER = g["OTHER"]
def c(tr, nm):
    v = tr.get(nm)
    if v is None: return "0"
    return "null" if v[0] is None else str(v[0])
print("| Battle | Side | Role | State | W/L | Captains | Inf-Lan-MM % | T (turns) | Lancer stop | Marksman stop | Infantry | GP | Volley | Viveca S2 | Ambusher | Crystal Lance | Inc. Field | Shield | IW / MP / SF members |")
for bid in IDS:
    T = battle_T[bid]
    for side in SIDES:
        sk = skills[(bid, side)]; tr = troops[(bid, side)]
        caps = "/".join(sorted({h for (h, s) in sk}, key=lambda h: ["Hank","Seigel","Ursar","Karol","Estrella","Dominic","Viveca","Aisling"].index(h) if h in ["Hank","Seigel","Ursar","Karol","Estrella","Dominic","Viveca","Aisling"] else 9))
        f = B[bid][side[:3]]["formation"]
        form = "-".join(f"{f[k]*100:.0f}" for k in ("Infantry","Lancer","Marksman"))
        lan = mm = inf = "-"
        if ("Ursar","3") in sk:
            k3 = sk[("Ursar","3")][0]; k2 = sk[("Ursar","2")][0]
            lan = f"Ursar S3 {k3} (S2 {k2}): {2*k3}-{2*k3+1}" if k3 < k2 else f"Ursar S3 {k3} = S2: to end"
        if ("Aisling","3") in sk:
            k3 = sk[("Aisling","3")][0]; k2 = sk[("Aisling","2")][0]
            mm = f"Aisling S3 {k3} (S2 {k2}): {3*k3}-{3*k3+2}" if k3 < k2 else f"Aisling S3 {k3} = S2: to end"
        if ("Hank","2") in sk:
            k = sk[("Hank","2")][0]
            inf = f"Hank S2 {k}: >= {5*k} attacks"
        viv = str(sk[("Viveca","2")][0]) if ("Viveca","2") in sk else "-"
        t12 = "/".join(c(tr, n) for n in ("Indomitable Wall","Meridian Phalanx","Starfire"))
        print(f"| {bid} | {side[:3]} | {tot[(bid,side)]['role']} | {tot[(bid,side)]['state']} | {'W' if idx[bid]['winner']==side else 'L'} | {caps} | {form} | {T[0]}-{T[1]} | {lan} | {mm} | {inf} | {c(tr,'Crystal Gunpowder')} | {c(tr,'Volley')} | {viv} | {c(tr,'Ambusher')} | {c(tr,'Crystal Lance')} | {c(tr,'Incandescent Field')} | {c(tr,'Crystal Shield')} | {t12} |")
