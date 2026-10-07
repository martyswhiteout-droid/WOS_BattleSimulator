"""rt07a: rt07 for the captains-only case (no rt06 dependency); writes rt07a_results.json."""
import json
from concurrent.futures import ProcessPoolExecutor
import rt06_model as M
import rt07_shape as S7

if __name__ == "__main__":
    tasks = [(s, sc, []) for s in M.SETS for sc in ("stack", "side")]
    with ProcessPoolExecutor(max_workers=len(tasks)) as ex:
        out = list(ex.map(S7.task, tasks))
    import os
    json.dump(out, open(os.environ.get("OUT", "rt07a_results.json"), "w", encoding="utf-8"), indent=1)
    ens = S7.EN_SHAPES
    for r in out:
        sh = r["shapes"]
        print(f"== {r['set']} | {r['scope']} | captains only")
        for es in ens:
            top = sorted(sh.items(), key=lambda kv: -kv[1][es])[:3]
            print(f"   vs {es}: " + ", ".join(f"{k} {v[es]:.3f}" for k, v in top) + f" | 5-1-4 {sh['50-10-40'][es]:.3f}")
        rob = sorted(((min(v.values()), k) for k, v in sh.items()), reverse=True)[:4]
        print("   max-min: " + ", ".join(f"{k} {b:.3f}" for b, k in rob) +
              f" | 5-1-4 worst {min(sh['50-10-40'].values()):.3f} | 60-40-0 worst {min(sh['60-40-0'].values()):.3f}")
