"""DIAGNOSTIC (critic): production engine with switches, build() counts vs screen-tile counts."""
import sys, json, time
from tiles_prod import er, fix
from wos_sim import lab_gate
from wos_sim.predictor import api, serialize
def run(b, n, extra):
    p = dict(lab_gate.FACADE_PARAMS); p.update(extra)
    fc = api.predict(serialize.profile_from_dict(b["att"]), serialize.profile_from_dict(b["def"]), n=n, seed=4471, params=p)
    hold = fc.sim_hold_rate.p if getattr(fc, "sim_hold_rate", None) is not None else fc.p_win.p
    return hold if b["winner"] == "attacker" else 1.0 - hold
n = int(sys.argv[1]); ids = sys.argv[2].split(",")
VARS = {"as_is": {}, "defk1": {"def_k": 1.0}, "defk1_K1": {"def_k": 1.0, "K_skill": 1.0},
        "defk1_K1_procsoff": {"def_k": 1.0, "K_skill": 1.0, "crystal_gunpowder_proc": 0.0, "crystal_lance_proc": 0.0}}
bs = {b["id"]: b for b in er.build()}
res = {}
for bid in ids:
    for tag, bb in (("build", bs[bid]), ("tiles", fix(bs[bid]))):
        row = {}
        for vn, ex in VARS.items():
            try:
                row[vn] = round(run(bb, n, ex), 3)
            except Exception as e:
                row[vn] = f"ERR {type(e).__name__}: {e}"[:120]
        res[f"{bid}:{tag}"] = row
        print(bid, tag, bb["winner"], row, flush=True)
json.dump(res, open("tiles_prod2_results.json", "w"), indent=1)
