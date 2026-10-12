"""DIAGNOSTIC re-run (2026-10-13), REPORT ONLY: lab default / W3 / W13 on garrison wins B00004, B00008, B00010, B00011
with the corrected class counts (B00008-B00011 now the report's troop tiles).  Same run_task as mx_diag_matrix.py."""
import sys, json, time
from multiprocessing import Pool
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review")
import mx_diag_matrix as M

IDS = ["B00009", "B00013"]
VS = ["W11_W1_plus_hold_GlMM", "W12_W2_plus_hold_GlMM", "W16_W13_plus_no_stat_rows", "W17_W13_plus_no_stat_increases", "W18_W13_plus_no_stat_cuts"]

if __name__ == "__main__":
    n, chunk = 30, 5
    tasks = [(bid, vn, list(range(k, min(n, k + chunk)))) for vn in VS for bid in IDS for k in range(0, n, chunk)]
    merged = {}
    with Pool(20) as p:
        for r in p.imap_unordered(M.run_task, tasks):
            key = (r["id"], r["variant"])
            if key in merged:
                merged[key]["runs"] += r["runs"]
            else:
                merged[key] = r
    json.dump(list(merged.values()), open("mx_tiles_rerun_b3_20261013.json", "w", encoding="utf-8"))
    for (bid, vn), r in sorted(merged.items()):
        runs = [x for x in r["runs"] if "error" not in x]
        wins = sum(1 for x in runs if x["winner"] == r["real_winner"])
        turns = sorted(x["turns"] for x in runs)
        print(bid, vn, f"{wins}/{len(runs)}", "median turns", turns[len(turns) // 2] if turns else None, flush=True)
