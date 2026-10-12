"""DIAGNOSTIC, REPORT ONLY (critic): lab engine W13 reading (mx_diag_matrix variant W13_W3_plus_hold_GlMM) on the
long rally wins with the Starfire ramp switched off on BOTH sides (t12 Marksman stack 0), to see how much of W13's
success rests on the ADOPTED, unbounded Starfire ramp.  Nothing fitted; engine, catalog and data untouched."""
import copy, sys, time, json
SR = r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review"
sys.path.insert(0, SR); sys.path.insert(0, SR + "/critic")
import mx_diag_matrix as M
from tiles_prod import er as ER, fix
MODE = {"sf": "on"}
class FakeER:
    @staticmethod
    def build():
        out = []
        for b in ER.build():
            b = fix(b)
            if MODE["sf"] == "off":
                b = copy.deepcopy(b)
                for s in ("att", "def"):
                    b[s]["quality"]["Marksman"]["t12_stack"] = 0
            out.append(b)
        return out
M._load_er = lambda: FakeER
def task(args):
    mode, bid, vn, seeds = args
    MODE["sf"] = mode
    r = M.run_task((bid, vn, seeds))
    r["mode"] = mode
    return r
if __name__ == "__main__":
    from multiprocessing import Pool
    n = int(sys.argv[1]); ids = sys.argv[2].split(","); variants = sys.argv[3].split(","); workers = int(sys.argv[4])
    tasks = [(mode, bid, vn, list(range(k, min(n, k + 5)))) for mode in ("on", "off") for vn in variants for bid in ids
             for k in range(0, n, 5)]
    merged = {}
    t0 = time.time()
    with Pool(workers) as p:
        for r in p.imap_unordered(task, tasks):
            key = (r["mode"], r["id"], r["variant"])
            merged.setdefault(key, {"runs": [], "real": r["real_winner"]})["runs"] += r["runs"]
    for (mode, bid, vn), v in sorted(merged.items()):
        runs = [x for x in v["runs"] if "error" not in x]
        wins = sum(1 for x in runs if x["winner"] == v["real"])
        turns = sorted(x["turns"] for x in runs)
        print(bid, vn, "starfire", mode, f"real winner {wins}/{len(runs)}", "median turns", turns[len(turns)//2] if turns else None, flush=True)
    print("secs", round(time.time() - t0))
