import runpy, io, contextlib, math
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path("forensics.py")
troops, skills, idx, uniq, B, tot, num = (g[k] for k in ("troops","skills","idx","uniq","B","tot","num"))
OTHER = g["OTHER"]
print("Lancer groups dated by Ursar S3: bursts the enemy fired by the Lancers' last attack, and the share of those bursts' credited casualties the Lancers must have taken")
for bid in uniq:
    for side in ("attacker","defender"):
        sk = skills[(bid, side)]
        if ("Ursar","3") not in sk: continue
        k3, k2 = sk[("Ursar","3")][0], sk[("Ursar","2")][0]
        if k3 >= k2: continue
        en = OTHER[side]; esk = skills[(bid, en)]
        lan = B[bid][side[:3]]["formation_counts"]["Lancer"]
        last = 2*k3 + 1
        if ("Aisling","3") in esk:
            n, kk = esk[("Aisling","3")]
            per = kk / n / 0.35
            fired = last // 3
            kind = "Aisling S3"
        elif ("Viveca","2") in esk:
            n, kk = esk[("Viveca","2")]
            if not n: print(f"{bid} {side[:3]} Lancers {lan:,.0f} last attack <= {last}: enemy Viveca S2 0 -> no burst"); continue
            per = kk / n / 0.35
            fired = None; kind = "Viveca S2"
        else:
            continue
        if fired is None:
            print(f"{bid} {side[:3]} Lancers {lan:,.0f} last attack <= {last}: enemy {kind} {n} firings in {g['battle_T'][bid]}, {per:,.0f} casualties per firing (timing unknown)")
        else:
            tot_c = fired * per
            print(f"{bid} {side[:3]} Lancers {lan:,.0f} last attack <= {last}: enemy {kind} fired {fired} times by then, {per:,.0f} casualties per firing, {tot_c:,.0f} in all -> Lancer share needed {lan / tot_c * 100 if tot_c else float('inf'):.0f} pct; Lancer share of the side {B[bid][side[:3]]['formation']['Lancer']*100:.0f} pct")
print()
print("Marksman groups dated by Aisling S3 (losing Aisling sides): enemy bursts by then")
for bid in uniq:
    for side in ("attacker","defender"):
        sk = skills[(bid, side)]
        if ("Aisling","3") not in sk: continue
        k3, k2 = sk[("Aisling","3")][0], sk[("Aisling","2")][0]
        if k3 >= k2: continue
        en = OTHER[side]; esk = skills[(bid, en)]; etr = troops[(bid, en)]
        mm = B[bid][side[:3]]["formation_counts"]["Marksman"]
        last = 3*k3 + 2
        if ("Aisling","3") in esk:
            n, kk = esk[("Aisling","3")]; per = kk / n / 0.35; fired = k3; kind = "Aisling S3"
        else:
            n, kk = esk[("Viveca","2")]; per = kk / n / 0.35; fired = None; kind = "Viveca S2"
        amb = (etr.get("Ambusher") or (0,))[0]
        if fired is None:
            print(f"{bid} {side[:3]} MM {mm:,.0f}: enemy {kind} {n} in battle, {per:,.0f} per firing; enemy Ambusher {amb}")
        else:
            print(f"{bid} {side[:3]} MM {mm:,.0f} last attack <= {last}: enemy {kind} fired {fired} by then ({per:,.0f} casualties per firing, {fired*per:,.0f} in all) -> MM share needed {mm/(fired*per)*100:.0f} pct; enemy Ambusher {amb} in whole battle")
