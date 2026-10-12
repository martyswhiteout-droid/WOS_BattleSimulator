"""OBSERVED vs engine: kills per troop by class.  Report: PARTICIPANT_CLASS_ROWS.csv (visible participants only; start =
losses + injured + lightly_injured + survivors).  Engine: kills_by_troop summed over the turn log, 10 runs, variant A
and BCE.  Ratio printed = Marksman kills per troop / Infantry kills per troop (side by side)."""
import sys, csv, io, collections, json
from multiprocessing import Pool
SCR = r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine"
for pth in (r"E:/WOS/Battle Simulator", r"E:/WOS/Battle Simulator/docs/svs_191v182_2026-10-10", SCR):
    sys.path.insert(0, pth)
CL = ("Infantry", "Lancer", "Marksman")


def job(args):
    bid, v = args
    import engine_replay as er
    from variants import variant_params
    from wos_sim.predictor import serialize, construct, kernel
    from wos_sim.predictor.profiles import Matchup
    from wos_sim import pvp_turn_engine as pte
    b = {x["id"]: x for x in er.build()}[bid]
    att, de, p = variant_params(b, v)
    con = construct.build(Matchup(serialize.profile_from_dict(att), serialize.profile_from_dict(de)), apply_legacy_skills=False)
    ep = dict(con.engine_params); ep.update(p)
    kills = {"attacker": collections.Counter(), "defender": collections.Counter()}
    for i in range(10):
        res = pte.run_construct(con, kernel._run_rng(4471, i), ep)
        for tr in res.turn_log:
            for side in ("attacker", "defender"):
                for t, k in tr.kills_by_troop[side].items():
                    kills[side][t.value] += k / 10
    start = {"attacker": {u.troop.value: u.n for u in con.attacker_units}, "defender": {u.troop.value: u.n for u in con.defender_units}}
    return {"id": bid, "v": v, "kills": {s: dict(kills[s]) for s in kills}, "start": start}


if __name__ == "__main__":
    import engine_replay as er
    B = er.build()
    rows = list(csv.DictReader(io.open(er.DATA / "PARTICIPANT_CLASS_ROWS.csv", encoding="utf-8-sig")))
    obs = collections.defaultdict(lambda: collections.defaultdict(lambda: [0.0, 0.0]))
    for r in rows:
        try:
            st = sum(float(r[k] or 0) for k in ("losses", "injured", "lightly_injured", "survivors"))
            k = float(r["kills"] or 0)
        except ValueError:
            continue
        o = obs[(r["report_id"], r["side"])][r["troop_type"]]
        o[0] += st; o[1] += k
    with Pool(16) as pool:
        res = pool.map(job, [(b["id"], v) for b in B for v in ("A", "BCE")], chunksize=1)
    out = []
    def kpt(d, c):
        return d[c][1] / d[c][0] if d.get(c) and d[c][0] > 0 else None
    for b in B:
        for side in ("attacker", "defender"):
            o = obs.get((b["id"], side), {})
            line = {"id": b["id"], "side": side, "role": b["att" if side == "attacker" else "def"]["role"]}
            oi, om = kpt(o, "Infantry"), kpt(o, "Marksman")
            line["obs_kpt"] = {c: kpt(o, c) for c in CL}
            line["obs_share"] = {c: (o[c][1] / sum(x[1] for x in o.values()) if o.get(c) and sum(x[1] for x in o.values()) else None) for c in CL}
            for r in res:
                if r["id"] == b["id"]:
                    k, s = r["kills"][side], r["start"][side]
                    tot = sum(k.values()) or 1
                    line[r["v"] + "_kpt"] = {c: (k.get(c, 0) / s[c] if s.get(c) else None) for c in CL}
                    line[r["v"] + "_share"] = {c: k.get(c, 0) / tot for c in CL}
            out.append(line)
    json.dump(out, io.open("classkills.json", "w", encoding="utf-8"), indent=1)
    f = lambda x: "  -  " if x is None else f"{x*100:5.1f}"
    print("kills share by class, percent: Inf / Lan / MM   (report visible participants | engine A | engine BCE)")
    for l in out:
        print(l["id"], l["side"][:3], l["role"][:4], "report", "/".join(f(l["obs_share"][c]) for c in CL), "| A", "/".join(f(l["A_share"][c]) for c in CL), "| BCE", "/".join(f(l["BCE_share"][c]) for c in CL))
