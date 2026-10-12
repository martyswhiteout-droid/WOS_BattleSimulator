import sys, time, importlib.util, gc
ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
spec = importlib.util.spec_from_file_location("er", ROOT + "/docs/svs_191v182_2026-10-10/engine_replay.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup
b = {x["id"]: x for x in er.build()}["B00023"]
m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
bb = adapters.battle_from_real(m)
gc.disable()
for seed in range(4):
    t0 = time.time()
    r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=seed, beyond_table="t10_standin"))
    print(seed, r.scored_winner, r.turns, r.survivors, round(time.time() - t0, 2), flush=True)
    del r; gc.collect()
