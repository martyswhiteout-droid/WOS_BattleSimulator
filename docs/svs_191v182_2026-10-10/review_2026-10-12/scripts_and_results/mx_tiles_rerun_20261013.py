"""DIAGNOSTIC re-run (2026-10-13), REPORT ONLY: the lab matrix rows of B00009, B00013 and B00012, whose class counts the
first engine_replay.build() misread (now the report's icon-matched troop tiles).  Same run_task as mx_diag_matrix.py
(bookkeeping patch only, same seeds 0-29); nothing fitted, no project file touched."""
import sys, json, time
from multiprocessing import Pool
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review")
import mx_diag_matrix as M

IDS = ["B00009", "B00013", "B00012"]
VS = ["default", "comp_hp_limited", "pool_side", "pool_stack", "no_kits", "D1_all_tiers_T10", "D3_all_tiers_T12",
      "D4_hold_GlMM_T6", "D2_no_joiners", "W5_no_ambusher_damage", "W7_no_passive_stat_rows", "W14_no_stat_increases",
      "W15_no_stat_cuts", "W1_ae_spread_count", "W2_ae_spread_equal", "W3_ae_full_each_class", "W13_W3_plus_hold_GlMM",
      "W19_all_spread_equal", "W20_W19_plus_hold_GlMM"]

if __name__ == "__main__":
    n, chunk = 30, 5
    tasks = [(bid, vn, list(range(k, min(n, k + chunk)))) for vn in VS for bid in IDS for k in range(0, n, chunk)]
    merged = {}
    t0 = time.time()
    with Pool(20) as p:
        for r in p.imap_unordered(M.run_task, tasks):
            key = (r["id"], r["variant"])
            if key in merged:
                merged[key]["runs"] += r["runs"]
            else:
                merged[key] = r
    json.dump(list(merged.values()), open("mx_tiles_rerun_20261013.json", "w", encoding="utf-8"))
    for (bid, vn), r in sorted(merged.items()):
        runs = [x for x in r["runs"] if "error" not in x]
        wins = sum(1 for x in runs if x["winner"] == r["real_winner"])
        turns = sorted(x["turns"] for x in runs)
        print(bid, vn, f"{wins}/{len(runs)}", "median turns", turns[len(turns) // 2] if turns else None, flush=True)
    print("secs", round(time.time() - t0))
