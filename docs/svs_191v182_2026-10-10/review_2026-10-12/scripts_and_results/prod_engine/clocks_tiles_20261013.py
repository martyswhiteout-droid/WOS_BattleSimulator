"""DIAGNOSTIC re-run (2026-10-13): the production engine's one-sided clocks (clocks.py job) for the six battles whose
class counts were re-read from the report's troop tiles; variants A (as is) and B (defender factor off)."""
import sys, json, io
from multiprocessing import Pool
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine")
import clocks as C
IDS = ["B00008", "B00009", "B00010", "B00011", "B00012", "B00013"]
if __name__ == "__main__":
    with Pool(12) as p:
        res = p.map(C.job, [(i, v) for i in IDS for v in ("A", "B")], chunksize=1)
    json.dump(res, io.open("clocks_tiles_20261013.json", "w", encoding="utf-8"), indent=1)
    for r in res:
        print(r["id"], r["v"], round(r["M"], 2), round(r["rally_clock"], 1), round(r["garrison_clock"], 1))
