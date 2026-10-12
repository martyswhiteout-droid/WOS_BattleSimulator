"""DIAGNOSTIC: per-seed spread of the lab engine's margin (survivor share) for recorded inputs; no change to anything."""
import sys
from pathlib import Path
ROOT = Path(r"E:/WOS/Battle Simulator")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "docs" / "svs_191v182_2026-10-10"))
import engine_replay as E
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup
B = {b["id"]: b for b in E.build()}
for bid in sys.argv[2:]:
    b = B[bid]
    bb = adapters.battle_from_real(Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"])))
    out = []
    for seed in range(int(sys.argv[1])):
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=seed, beyond_table="t10_standin"))
        out.append((round(100 * r.survivors["attacker"] / b["att"]["troops_total"], 1), round(100 * r.survivors["defender"] / b["def"]["troops_total"], 1), r.turns))
    print(bid, "per seed (att %, def %, turns):", out, flush=True)
