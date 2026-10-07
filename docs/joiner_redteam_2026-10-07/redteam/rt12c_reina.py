"""rt12c: rt12b's short-list greedy at own 5-1-4 (stack, X1, one-status model) with Reina (normal-attack +30 %) and
Mia/Flora added to the short-list.  Reina's row is modelled in its own normal-attack pool (optimistic: under one pool per
channel with 'damage dealt' rows counted in the normal channel too, she would be diluted by Jessie / the captains)."""
import json
from concurrent.futures import ProcessPoolExecutor
import rt12_shape_fours as R12
if __name__ == "__main__":
    tasks = [("set1 rally Seigel/Ursar/Viveca", "50-10-40", "stack"), ("set2 rally Seigel/Dominic/Viveca", "50-10-40", "stack"),
             ("set3 garrison Seigel/Estrella/Aisling", "50-10-40", "stack")]
    with ProcessPoolExecutor(max_workers=3) as ex:
        out = list(ex.map(R12.task, tasks))
    json.dump(out, open("rt12c_results.json", "w", encoding="utf-8"), indent=1)
    for r in out:
        for obj, b in r["best"].items():
            print(f"{r['set'][:4]} @{r['own']} {r['scope']} [{obj}]: " + ", ".join(h for h, _ in b["joiners"]) +
                  f" | div {b['scores']['divisor']:+.3f} signed {b['scores']['signed']:+.3f}", flush=True)
