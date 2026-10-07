"""recheck: rt07a (captains-only shape sweep) under an ambush rule given as argv[1] (none|rearmost|front)."""
import json, os, sys, time
rule = sys.argv[1]
os.environ["AMBUSH_NO_MM"] = rule
from concurrent.futures import ProcessPoolExecutor
import rt06_model as M
import rt07_shape as S7

SHOW = ["60-40-0", "50-10-40", "50-20-30", "40-30-30", "60-20-20", "70-30-0"]

if __name__ == "__main__":
    assert M.AMBUSH_NO_MM == rule
    tasks = [(s, sc, []) for s in M.SETS for sc in ("stack", "side")]
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=len(tasks)) as ex:
        out = list(ex.map(S7.task, tasks))
    el = time.time() - t0
    json.dump(out, open(f"shape_{rule}.json", "w", encoding="utf-8"), indent=1)
    print(f"# AMBUSH_NO_MM={rule}  wall time for all 6 set/scope tasks in parallel: {el:.1f}s")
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
        # explicit B of requested shapes (6-4-0, 5-1-4, 5-2-3, 4-3-3, 6-2-2, 7-3-0) for every enemy shape
        print("   explicit B (own shape -> enemy 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | min):")
        for k in ("60-40-0", "50-10-40", "50-20-30", "40-30-30", "60-20-20", "70-30-0"):
            v = sh[k]
            print(f"     {k}: " + " / ".join(f"{v[es]:.3f}" for es in ens) + f" | min {min(v.values()):.3f}")
