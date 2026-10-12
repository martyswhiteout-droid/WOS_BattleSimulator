"""DIAGNOSTIC, REPORT ONLY (critic): the lab engine (Options beyond_table t10_standin) on B00009 / B00013 (and any id
given) with the aggregate class tiles read from the reports' own screenshots instead of build()'s participant scaling.
Reuses the lab analyst's mx_diag_matrix.run_task (bookkeeping patch only); nothing fitted."""
import sys, json, time
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review")
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/critic")
import mx_diag_matrix as M
from tiles_prod import er as ER, fix
class FakeER:
    @staticmethod
    def build():
        return [fix(b) for b in ER.build()]
M._load_er = lambda: FakeER
def task(args):
    return M.run_task(args)
if __name__ == "__main__":
    from multiprocessing import Pool
    n = int(sys.argv[1]); ids = sys.argv[2].split(","); variants = sys.argv[3].split(","); workers = int(sys.argv[4])
    tag = sys.argv[5] if len(sys.argv) > 5 else "run"
    chunk = 5
    tasks = [(bid, vn, list(range(k, min(n, k + chunk)))) for vn in variants for bid in ids for k in range(0, n, chunk)]
    merged = {}
    t0 = time.time()
    with Pool(workers) as p:
        for r in p.imap_unordered(task, tasks):
            key = (r["id"], r["variant"])
            if key in merged:
                merged[key]["runs"] += r["runs"]
            else:
                merged[key] = r
    out = []
    for (bid, vn), r in sorted(merged.items()):
        runs = [x for x in r["runs"] if "error" not in x]
        errs = [x for x in r["runs"] if "error" in x]
        wins = sum(1 for x in runs if x["winner"] == r["real_winner"])
        turns = sorted(x["turns"] for x in runs)
        med = turns[len(turns) // 2] if turns else None
        print(bid, vn, "real", r["real_winner"], f"wins {wins}/{len(runs)}", "median turns", med, "errors", len(errs),
              "start", r["start"], flush=True)
        out.append({"id": bid, "variant": vn, "wins": wins, "n": len(runs), "median_turns": med, "start": r["start"],
                    "errors": errs[:2]})
    json.dump(out, open(f"tiles_lab_{tag}.json", "w"), indent=1)
    print("secs", round(time.time() - t0))
