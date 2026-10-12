import sys, time, copy
from pathlib import Path
ROOT = Path(r"E:/WOS/Battle Simulator")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "docs" / "svs_191v182_2026-10-10"))
t0=time.time()
import engine_replay as E
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup
battles = {b["id"]: b for b in E.build()}
print("build", time.time()-t0, flush=True)
b = battles["B00024"]
for cap in ("Karol","Estrella"):
    att = copy.deepcopy(b["att"]); att["lead_heroes"]={**att["lead_heroes"],"Lancer":cap}
    t1=time.time()
    m = Matchup(serialize.profile_from_dict(att), serialize.profile_from_dict(b["def"]))
    bb = adapters.battle_from_real(m)
    print("adapt", cap, time.time()-t1, flush=True)
    t1=time.time()
    r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=0, beyond_table="t10_standin"))
    print("sim", time.time()-t1, flush=True)
    print([a for a in dir(r) if not a.startswith("_")])
    print({a: getattr(r,a) for a in dir(r) if not a.startswith("_") and not callable(getattr(r,a)) and a not in ("log","events","trace")} if True else None)
