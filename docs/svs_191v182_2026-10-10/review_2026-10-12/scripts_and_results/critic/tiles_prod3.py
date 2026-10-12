"""DIAGNOSTIC (critic): the production analyst's own variant recipe (prod_engine/variants.variant_params, kernel.run_batch
n=200 seed 4471) on B00008 with build() counts vs the screen-tile counts.  Nothing fitted."""
import sys, json
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine")
from tiles_prod import er, fix
import variants as V
from wos_sim.predictor import serialize, construct, kernel
from wos_sim.predictor.profiles import Matchup
def run(b, v):
    att, de, p = V.variant_params(b, v)
    if "S" in v:
        V._spread_patch()
    m = Matchup(serialize.profile_from_dict(att), serialize.profile_from_dict(de))
    con = construct.build(m, apply_legacy_skills=False)
    ep = dict(con.engine_params); ep.update(p)
    recs = kernel.run_batch(con, n=200, seed=4471, params=ep)
    w_att = sum(1 for r in recs if r.winner in ("A", "mutual"))
    return round(w_att / len(recs) if b["winner"] == "attacker" else 1 - w_att / len(recs), 3)
ids = sys.argv[1].split(","); vs = sys.argv[2].split(",")
bs = {b["id"]: b for b in er.build()}
res = {}
for bid in ids:
    for tag, bb in (("build", bs[bid]), ("tiles", fix(bs[bid]))):
        row = {v: run(bb, v) for v in vs}
        res[f"{bid}:{tag}"] = row
        print(bid, tag, row, flush=True)
json.dump(res, open("tiles_prod3_results.json", "w"), indent=1)
