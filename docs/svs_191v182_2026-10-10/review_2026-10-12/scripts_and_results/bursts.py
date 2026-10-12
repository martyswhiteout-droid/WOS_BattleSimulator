"""DIAGNOSTIC / descriptive only: kills per firing of the two all-enemy bursts (Aisling S3, Viveca S2), divided by the
firing side's Marksman count at the start and by the product-law index (own Marksman (1+A)(1+L) over the enemy
Infantry (1+D)(1+H), final panels).  ASSUMED normalisation (bursts scale with own Marksmen and the law rate); no fit."""
import io, json
from pathlib import Path
rows = json.load(io.open(Path(__file__).with_name("lancer_groups.json"), encoding="utf-8"))
by = {(r["id"], r["side"]): r for r in rows}
import sys
sys.path.insert(0, r"E:/WOS/Battle Simulator/docs/svs_191v182_2026-10-10"); sys.path.insert(0, r"E:/WOS/Battle Simulator")
import engine_replay as E
B = {b["id"]: b for b in E.build()}
out = []
for r in rows:
    o = by[(r["id"], "defender" if r["side"] == "attacker" else "attacker")]
    s = B[r["id"]]["att" if r["side"] == "attacker" else "def"]
    mm = s["formation_counts"]["Marksman"]
    pm, pe = r["panel_M"], o["panel_I"]
    law = (1 + pm["Attack"] / 100) * (1 + pm["Lethality"] / 100) / ((1 + pe["Defense"] / 100) * (1 + pe["Health"] / 100))
    for key in ("Aisling3", "Viveca2"):
        v = r["all_skills"].get(key)
        if not v or v[0] in ("", "0", None):
            continue
        n, k = int(v[0]), int(v[1])
        idx = k / n / mm / law * 1000
        out.append((key, r["id"], r["side"][:3], r["caps"], o["caps"], n, k, round(k / n), round(mm), round(law, 3), round(idx, 2)))
for key in ("Aisling3", "Viveca2"):
    print(f"== {key}: id side own-caps | enemy-caps | firings kills kills/firing ownMM law index(x1000)")
    for t in out:
        if t[0] == key:
            print(" ", *t[1:])
