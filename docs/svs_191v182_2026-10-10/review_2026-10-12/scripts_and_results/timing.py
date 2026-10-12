import sys, time, importlib.util
ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
spec = importlib.util.spec_from_file_location("er", ROOT + "/docs/svs_191v182_2026-10-10/engine_replay.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup
bs = {b["id"]: b for b in er.build()}
for bid in sys.argv[1:]:
    b = bs[bid]
    m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
    bb = adapters.battle_from_real(m)
    for seed in range(3):
        t0 = time.time()
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=seed, beyond_table="t10_standin"))
        print(bid, seed, r.scored_winner, r.turns, round(time.time() - t0, 2), flush=True)
