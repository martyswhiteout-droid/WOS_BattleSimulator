import sys, time, copy
from pathlib import Path
ROOT = Path(r"E:/WOS/Battle Simulator")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "docs" / "svs_191v182_2026-10-10"))
import engine_replay as E
from wos_sim.formula_research.lab_engine import Options, adapters, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup
battles = {b["id"]: b for b in E.build()}
b = battles["B00010"]
m = Matchup(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]))
bb = adapters.battle_from_real(m)
t1=time.time()
r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=0, beyond_table="t10_standin"))
print("sim", time.time()-t1)
print("survivors", r.survivors); print("winner", r.winner, r.scored_winner, r.turns, r.wipe_turn)
print("hero_triggers", r.hero_triggers)
print("dmg src keys", list(r.damage_by_source)[:40] if isinstance(r.damage_by_source, dict) else type(r.damage_by_source))
print("notes", bb["notes"])
print("att kit keys", list((bb["att_kit"] or {}).keys()))
hc = (bb["att_kit"] or {}).get("hero_channels")
print(type(hc)); print(str(hc)[:3000])
