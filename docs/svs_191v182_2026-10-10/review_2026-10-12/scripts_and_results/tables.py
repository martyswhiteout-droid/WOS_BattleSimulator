import runpy, io, contextlib, math
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path("forensics.py")
troops, skills, idx, uniq, T_mid, B, battle_T, tot, pc, num = (g[k] for k in ("troops","skills","idx","uniq","T_mid","B","battle_T","tot","pc","num"))
IDS = g["IDS"]; SIDES = ("attacker", "defender"); OTHER = g["OTHER"]; CL3 = ("Infantry","Lancer","Marksman")
def sv(sk, h, s):
    v = sk.get((h, s)); return "n/a" if v is None else str(v[0])
def tv(tr, nm):
    v = tr.get(nm)
    if v is None: return "0"
    return "unread" if v[0] is None else str(v[0])
W = lambda bid, side: "won" if idx[bid]["winner"] == side else "lost"
print("TABLE 1")
print("| Battle | Winner | Aisling S2 attacker | Aisling S2 defender | Ursar S2 attacker | Ursar S2 defender | Hank S3 attacker | Turns low | Turns high |")
print("|---|---|---|---|---|---|---|---|---|")
for bid in IDS:
    a = skills[(bid,"attacker")]; d = skills[(bid,"defender")]; T = battle_T[bid]
    print(f"| {bid} | {idx[bid]['winner']} | {sv(a,'Aisling','2')} | {sv(d,'Aisling','2')} | {sv(a,'Ursar','2')} | {sv(d,'Ursar','2')} | {sv(a,'Hank','3')} | {T[0]} | {T[1]} |")
print("\nTABLE 2")
print("| Battle | Side | Result | Formation Inf-Lan-MM | Ursar S3 | Lancers last attack low | Lancers last attack high | Aisling S3 | Marksmen last attack low | Marksmen last attack high | Hank S2 | Infantry attacks at least |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|")
for bid in uniq:
    for side in SIDES:
        sk = skills[(bid, side)]; T = battle_T[bid]
        f = B[bid][side[:3]]["formation"]; form = "-".join(f"{f[k]*100:.0f}" for k in CL3)
        u3 = sk.get(("Ursar","3")); a3 = sk.get(("Aisling","3")); h2 = sk.get(("Hank","2"))
        if not (u3 or a3 or h2): continue
        ul = uh = al = ah = hi = "n/a"
        if u3:
            if u3[0] < sk[("Ursar","2")][0]: ul, uh = 2*u3[0], 2*u3[0]+1
            else: ul, uh = "to end", "to end"
        if a3:
            if a3[0] < sk[("Aisling","2")][0]: al, ah = 3*a3[0], 3*a3[0]+2
            else: al, ah = "to end", "to end"
        if h2: hi = 5*h2[0]
        print(f"| {bid} | {side} | {W(bid,side)} | {form} | {u3[0] if u3 else 'n/a'} | {ul} | {uh} | {a3[0] if a3 else 'n/a'} | {al} | {ah} | {h2[0] if h2 else 'n/a'} | {hi} |")
print("\nTABLE 3")
print("| Battle | Side | Result | Turns | Crystal Gunpowder | Volley | Viveca S2 | Ambusher | Crystal Lance | Incandescent Field | Crystal Shield |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for bid in uniq:
    for side in SIDES:
        sk = skills[(bid, side)]; tr = troops[(bid, side)]
        print(f"| {bid} | {side} | {W(bid,side)} | {T_mid(bid):g} | {tv(tr,'Crystal Gunpowder')} | {tv(tr,'Volley')} | {sv(sk,'Viveca','2')} | {tv(tr,'Ambusher')} | {tv(tr,'Crystal Lance')} | {tv(tr,'Incandescent Field')} | {tv(tr,'Crystal Shield')} |")
print("\nTABLE 4")
print("| Battle | Side | Indomitable Wall members | Indomitable Wall level | Meridian Phalanx members | Meridian Phalanx level | Starfire members | Starfire level |")
print("|---|---|---|---|---|---|---|---|")
for bid in IDS:
    for side in SIDES:
        tr = troops[(bid, side)]
        cells = []
        for nm in ("Indomitable Wall","Meridian Phalanx","Starfire"):
            v = tr.get(nm)
            if v is None: cells += ["0", "n/a"]
            else: cells += ["unread" if v[0] is None else str(v[0]), (v[2] if v[2] else "unread")]
        print(f"| {bid} | {side} | " + " | ".join(cells) + " |")
print("\nTABLE 6")
print("| Battle | Winner | Lancer share pct | Lancer survivors pct | Infantry survivors pct | Marksman survivors pct | Class wiped | Enemy Aisling S3 | Enemy Viveca S2 | Enemy Ambusher | Enemy Lancer share pct |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for bid in uniq:
    side = idx[bid]["winner"]; en = OTHER[side]; p = pc[(bid, side)]
    f = B[bid][side[:3]]["formation"]; ef = B[bid][en[:3]]["formation"]
    s = {c: ("not visible" if not p[c][0] else f"{p[c][1]/p[c][0]*100:.0f}") for c in CL3}
    wiped = ", ".join(c for c in CL3 if p[c][0] and p[c][1] == 0) or "none"
    esk = skills[(bid, en)]; etr = troops[(bid, en)]
    print(f"| {bid} | {side} | {f['Lancer']*100:.1f} | {s['Lancer']} | {s['Infantry']} | {s['Marksman']} | {wiped} | {sv(esk,'Aisling','3')} | {sv(esk,'Viveca','2')} | {tv(etr,'Ambusher')} | {ef['Lancer']*100:.1f} |")
print("\nTABLE 7")
print("| Battle | Side | Result | Side kills | Captain skill kills | Captain skill pct | Gunpowder kills | Crystal Lance kills | Troop proc pct | Skills and procs pct | Marksman share of visible kills pct | Infantry share pct | Lancer share pct |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for bid in uniq:
    for side in SIDES:
        en = OTHER[side]; et = tot[(bid, en)]
        kills = (num(et["losses"]) or 0) + (num(et["injured"]) or 0)
        sk = skills[(bid, side)]; tr = troops[(bid, side)]
        capk = sum((v[1] or 0) for v in sk.values())
        gp = (tr.get("Crystal Gunpowder") or (0,0))[1] or 0; cl = (tr.get("Crystal Lance") or (0,0))[1] or 0
        p = pc[(bid, side)]; vk = sum(p[c][2] for c in CL3)
        sh = {c: f"{p[c][2]/vk*100:.0f}" for c in CL3} if vk else {c: "n/a" for c in CL3}
        print(f"| {bid} | {side} | {W(bid,side)} | {kills} | {capk} | {capk/kills*100:.1f} | {gp} | {cl} | {(gp+cl)/kills*100:.1f} | {(capk+gp+cl)/kills*100:.1f} | {sh['Marksman']} | {sh['Infantry']} | {sh['Lancer']} |")
print("\nTABLE 8 (captain skill kill rows)")
print("| Battle | Side | Hero and skill | Triggers | Kills | Pct of side kills | Kills per trigger |")
print("|---|---|---|---|---|---|---|")
for bid in uniq:
    for side in SIDES:
        en = OTHER[side]; et = tot[(bid, en)]
        kills = (num(et["losses"]) or 0) + (num(et["injured"]) or 0)
        for (h, s), v in skills[(bid, side)].items():
            if v[1]:
                print(f"| {bid} | {side} | {h} S{s} | {v[0]} | {v[1]} | {v[1]/kills*100:.1f} | {v[1]/v[0]:.0f} |")
