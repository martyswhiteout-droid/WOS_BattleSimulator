"""REVIEW DIAGNOSTIC (read-only, no fit): does the lancer_slot_model environment (patched fmodel.mults / race_state)
reproduce results_enemy_karol_20261011.json 'enemy garrison (Seigel/Karol/Aisling + their four)' per-variant ln B?
Imports lancer_slot_model (registers captains, patches F) and runs common.job on two of the four variants."""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ["FCACHE"] = os.path.join(HERE, "review_c14_cache_unused.pkl")

import lancer_slot_model as LSM  # noqa: E402  (module level: registers Flora etc., patches F.mults / F.race_state)

C, EK = LSM.C, LSM.EK
ref = json.load(open(r"E:/WOS/Battle Simulator/docs/joiner_redteam_2026-10-07/final/results_enemy_karol_20261011.json",
                     encoding="utf-8"))
key = [k for k in ref if k.startswith("enemy garrison (Seigel/Karol/Aisling")][0]
per = ref[key]["per"]
for v in (("55-5-40", "R_S1new", "5-1-4", "stack", None), ("55-5-40", "R_S2new", "5-1-4", "side", None)):
    t0 = time.time()
    out = C.job(("EKg", tuple(EK.ENEMY_FOUR), v, EK.CFG))
    lab = C.vlabel(v)
    print(lab, "now", repr(out["divisor"]), "ref", repr(per[lab]), "diff", out["divisor"] - per[lab],
          f"({time.time() - t0:.1f}s)", flush=True)
