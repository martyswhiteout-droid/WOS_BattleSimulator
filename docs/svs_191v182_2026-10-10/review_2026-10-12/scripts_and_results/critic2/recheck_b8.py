"""DIAGNOSTIC re-check (critic): production facade on B00008 with the report's own class tiles, def_k 1.0 and
def_k 1.0 + K_skill 1.0, n=200, seed 4471.  Nothing fitted."""
import sys
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/critic")
from tiles_prod import er, fix
from wos_sim import lab_gate
from wos_sim.predictor import api, serialize
b = fix({x["id"]: x for x in er.build()}["B00008"])
print({k: round(v, 3) for k, v in b["def"]["formation"].items()})
for extra in ({}, {"def_k": 1.0}, {"def_k": 1.0, "K_skill": 1.0}):
    p = dict(lab_gate.FACADE_PARAMS); p.update(extra)
    fc = api.predict(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]), n=200, seed=4471, params=p)
    hold = fc.sim_hold_rate.p if getattr(fc, "sim_hold_rate", None) is not None else fc.p_win.p
    print(extra, "real winner (garrison) share", round(1.0 - hold, 3))
