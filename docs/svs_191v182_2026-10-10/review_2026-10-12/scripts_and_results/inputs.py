"""DIAGNOSTIC (read only): print the engine inputs engine_replay.build() makes for each battle."""
import sys, json
sys.path.insert(0, r"E:/WOS/Battle Simulator")
sys.path.insert(0, r"E:/WOS/Battle Simulator/docs/svs_191v182_2026-10-10")
import engine_replay as er
B = er.build()
for b in B:
    print(f"{b['id']} winner={b['winner']} {b['state_att']}->{b['state_def']}")
    for s in ("att", "def"):
        x = b[s]
        f = x["formation_counts"]
        q = x["quality"]
        P = x["panel"]
        print(f"   {s} {x['role']:8s} n={x['troops_total']:>9,} I/L/M={f['Infantry']:>9,.0f}/{f['Lancer']:>8,.0f}/{f['Marksman']:>9,.0f} "
              f"tier={[q[c]['tier'] for c in er.CLASSES]} fc={[q[c]['fc'] for c in er.CLASSES]} t12={[q[c]['t12_stack'] for c in er.CLASSES]} "
              f"leads={list(x['lead_heroes'].values())} joiners={x['joiners']}")
        print("        panel%", {c: [round(P[f'{c}|{st}']*100) for st in er.STATS] for c in er.CLASSES})
    for n in b["notes"]:
        print("     note:", n)
