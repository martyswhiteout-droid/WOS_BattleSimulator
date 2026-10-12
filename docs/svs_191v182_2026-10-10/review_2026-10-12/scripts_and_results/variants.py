"""DIAGNOSTIC ONLY (not a fit): real-winner share of the 25 SvS battles through the production facade api.predict
(n=200, seed 4471, params {"engine": "turn"} = lab_gate.FACADE_PARAMS) under switched-off ingredients:
  A    as is
  B    def_k 1.0 (params override; simulate_turns layers params over TURN_PARAMS)
  C    T12 tier gate removed: a_t12 / d_t12 = the recorded levels (params override)
  D    joiners removed, both sides;  Dr = rally's joiners only removed; Dg = garrison's joiners only removed
  combos BC BD CD BCD
  K.xx def_k sweep (sensitivity of the margin, never a proposed value)
Nothing here changes engine, catalog or data."""
import sys, json, io, statistics
from multiprocessing import Pool
ROOT = r"E:/WOS/Battle Simulator"
sys.path.insert(0, ROOT)
sys.path.insert(0, ROOT + r"/docs/svs_191v182_2026-10-10")

SK = {"Infantry": "indomitable_wall", "Lancer": "meridian_phalanx", "Marksman": "starfire"}


def t12_raw(side):
    lv = {SK[c]: int(side["quality"][c]["t12_stack"]) for c in SK}
    return lv if any(lv.values()) else None


def variant_params(b, v):
    p = {"engine": "turn"}
    att, de = dict(b["att"]), dict(b["def"])
    if "B" in v:
        p["def_k"] = 1.0
    if v.startswith("K"):
        p["def_k"] = float(v[1:])
    if "C" in v:
        p["a_t12"] = t12_raw(att)
        p["d_t12"] = t12_raw(de)
    if "D" in v:
        if v.endswith("Dr"):
            att["joiners"] = []
        elif v.endswith("Dg"):
            de["joiners"] = []
        else:
            att["joiners"] = []
            de["joiners"] = []
    return att, de, p


def job(args):
    bid, v = args
    import engine_replay as er
    from wos_sim.predictor import api, serialize, construct, kernel
    from wos_sim.predictor.profiles import Matchup
    b = {x["id"]: x for x in er.build()}[bid]
    att, de, p = variant_params(b, v)
    own, en = serialize.profile_from_dict(att), serialize.profile_from_dict(de)
    # identical records to api.predict's (same construct, same params merge, same CRN seed); api.predict's extra
    # display work (near-even probe, call stability) does not touch the records.  Checked against api.predict on A.
    m = Matchup(own, en)
    con = construct.build(m, apply_legacy_skills=False)
    ep = dict(con.engine_params)
    ep.update(p)
    recs = kernel.run_batch(con, n=200, seed=4471, params=ep)
    w_att = sum(1 for r in recs if r.winner in ("A", "mutual"))
    real = w_att / len(recs) if b["winner"] == "attacker" else 1 - w_att / len(recs)
    tw = [r.turns for r in recs if ((r.winner in ("A", "mutual")) == (b["winner"] == "attacker"))]
    ta = sorted(r.turns for r in recs)
    # winner's survivor fraction (engine) averaged over all runs, by side
    def surv(r, side):
        st = r.attacker_start if side == "A" else r.defender_start
        ic = r.attacker_incap if side == "A" else r.defender_incap
        tot = sum(st.values())
        return 1 - sum(ic.values()) / tot if tot else 0.0
    out = {"id": bid, "v": v, "real_frac": real, "median_turns_all": ta[len(ta) // 2],
           "median_turns_realwin": (sorted(tw)[len(tw) // 2] if tw else None),
           "att_surv_mean": statistics.mean(surv(r, "A") for r in recs),
           "def_surv_mean": statistics.mean(surv(r, "D") for r in recs),
           "a_t12": ep.get("a_t12"), "d_t12": ep.get("d_t12")}
    if v == "A":
        fc = api.predict(own, en, n=200, seed=4471, params={"engine": "turn"})
        h = fc.sim_hold_rate.p
        out["api_check"] = (h if b["winner"] == "attacker" else 1 - h)
    return out


if __name__ == "__main__":
    import engine_replay as er
    ids = [b["id"] for b in er.build()]
    vs = sys.argv[1].split(",") if len(sys.argv) > 1 else ["A", "B", "C", "D", "Dr", "Dg", "BC", "BD", "CD", "BCD"]
    jobs = [(i, v) for i in ids for v in vs]
    with Pool(20) as pool:
        res = pool.map(job, jobs, chunksize=1)
    tag = sys.argv[2] if len(sys.argv) > 2 else "main"
    json.dump(res, io.open(f"variants_{tag}.json", "w", encoding="utf-8"), indent=1)
    print("done", len(res))
