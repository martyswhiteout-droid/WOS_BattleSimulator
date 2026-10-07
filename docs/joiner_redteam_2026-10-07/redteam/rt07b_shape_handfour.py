"""rt07b: formation per set with a hand-picked robust four (from the rt06 single ranking: Gregory / Philly-led)."""
import json
from concurrent.futures import ProcessPoolExecutor
import rt07_shape as S7
G = ("Gregory", "Atk+15 Def+10 Gregory/Philly"); P = ("Philly", "Atk+15 Def+10 Gregory/Philly")
J1 = ("Jessie", "DD+25 Jessie/Jasser/Jeronimo"); L = ("Ligeia", "en-Def-25 Estrella/Ligeia/Hendrik")
H = ("Hank", "Leth+25 Hank/Hervor/Blanchette")
FOURS = {"set1 rally Seigel/Ursar/Viveca": [G, P, J1, L], "set2 rally Seigel/Dominic/Viveca": [H, G, L, P],
         "set3 garrison Seigel/Estrella/Aisling": [H, G, P, L]}
if __name__ == "__main__":
    tasks = [(s, sc, j) for s, j in FOURS.items() for sc in ("stack", "side")]
    with ProcessPoolExecutor(max_workers=len(tasks)) as ex:
        out = list(ex.map(S7.task, tasks))
    json.dump(out, open("rt07b_results.json", "w", encoding="utf-8"), indent=1)
    for r in out:
        sh = r["shapes"]
        rob = sorted(((min(v.values()), k) for k, v in sh.items()), reverse=True)[:3]
        print(f"== {r['set'][:4]} {r['scope']} with " + ",".join(h for h, _ in r["joiners"]) + ": max-min " +
              ", ".join(f"{k} {b:.3f}" for b, k in rob) + f" | 5-1-4 worst {min(sh['50-10-40'].values()):.3f}"
              f" | 60-40-0 worst {min(sh['60-40-0'].values()):.3f} | 40-0-60 worst {min(sh['40-0-60'].values()):.3f}")
