"""DIAGNOSTIC re-run (2026-10-13) of the production-engine switch variants for the six battles whose class counts the
first engine_replay.build() misread (B00008-B00013; fixed to the report's icon-matched troop tiles).  Same job() as
variants.py (api.predict-equivalent records, n=200, seed 4471).  Nothing in the project changes."""
import sys, json, io
from multiprocessing import Pool
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine")
import variants as V

IDS = ["B00008", "B00009", "B00010", "B00011", "B00012", "B00013"]
VS = ["A", "B", "BL", "C", "E", "L", "Dr", "Dg", "D", "BC", "BE", "BCE", "BCEL", "BCEG", "BCDEG", "BCES",
      "K0.55", "K0.65", "K0.75", "K0.85", "K0.95"]

if __name__ == "__main__":
    jobs = [(i, v) for i in IDS for v in VS]
    with Pool(14) as pool:
        res = pool.map(V.job, jobs, chunksize=1)
    json.dump(res, io.open("variants_tiles_20261013.json", "w", encoding="utf-8"), indent=1)
    for r in res:
        print(r["id"], r["v"], round(100 * r["real_frac"], 1), r["median_turns_all"])
