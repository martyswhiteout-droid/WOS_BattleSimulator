"""DIAGNOSTIC: engine per-trigger kills of the captain burst skills (mean over 20 runs, seed 4471) vs the report's
SKILLS.csv triggers / kills.  Variant A (as is) and K (K_skill 1.0, params override)."""
import sys, csv, io, json
from multiprocessing import Pool
sys.path.insert(0, r"E:/WOS/Battle Simulator")
sys.path.insert(0, r"E:/WOS/Battle Simulator/docs/svs_191v182_2026-10-10")
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine")
SKL = {("Aisling", "skill_3"), ("Aisling", "skill_2"), ("Viveca", "skill_2"), ("Ursar", "skill_3")}


def job(args):
    bid, ks = args
    import engine_replay as er
    from variants import variant_params
    from wos_sim.predictor import serialize, construct, kernel
    from wos_sim.predictor.profiles import Matchup
    from wos_sim import pvp_turn_engine as pte
    b = {x["id"]: x for x in er.build()}[bid]
    att, de, p = variant_params(b, "A")
    p["K_skill"] = ks
    con = construct.build(Matchup(serialize.profile_from_dict(att), serialize.profile_from_dict(de)), apply_legacy_skills=False)
    ep = dict(con.engine_params); ep.update(p)
    acc = {}
    N = 20
    for i in range(N):
        res = pte.run_construct(con, kernel._run_rng(4471, i), ep)
        for side in ("attacker", "defender"):
            for t in res.skill_telemetry[side]["troop_skills"]:
                nm = t["name"].replace(" II", "").replace(" I", "")
                if nm in ("Crystal Gunpowder", "Crystal Lance"):
                    a = acc.setdefault((side, "troop", nm), [0, 0.0])
                    a[0] += t["triggers"]; a[1] += t["kills"]
            for h in res.skill_telemetry[side]["heroes"]:
                if h["role"] != "captain":
                    continue
                for s in h["skills"]:
                    if (h["hero"], s["slot"]) in SKL:
                        k = (side, h["hero"], s["slot"])
                        a = acc.setdefault(k, [0, 0.0])
                        a[0] += s["triggers"]; a[1] += s["kills"]
    rows = [r for r in csv.DictReader(io.open(er.DATA / "SKILLS.csv", encoding="utf-8-sig")) if r["report_id"] == bid]
    for r in csv.DictReader(io.open(er.DATA / "TROOP_SKILL_COUNTERS.csv", encoding="utf-8-sig")):
        if r["report_id"] == bid and r["name"] in ("Crystal Gunpowder", "Crystal Lance"):
            rows.append({"side": r["side"], "hero": "troop", "slot": r["name"], "triggers": r["triggers"], "kills": r["kills"]})
    out = []
    for (side, hero, slot), (tr, kl) in sorted(acc.items()):
        rep = [r for r in rows if r["side"] == side and r["hero"] == hero and (r["slot"].replace("skill_", "") == slot.replace("skill_", ""))]
        rt = rep[0]["triggers"] if rep else ""
        rk = rep[0]["kills"] if rep else ""
        out.append({"id": bid, "K_skill": ks, "side": side, "hero": hero, "slot": slot,
                    "eng_trig": tr / N, "eng_kills": kl / N, "eng_per_trig": (kl / tr if tr else None),
                    "rep_trig": rt, "rep_kills": rk,
                    "rep_per_trig": (float(rk) / float(rt) if rt not in ("", "0") and rk not in ("",) else None)})
    return out


if __name__ == "__main__":
    import engine_replay as er
    ids = [b["id"] for b in er.build()]
    with Pool(8) as pool:
        res = pool.map(job, [(i, k) for i in ids for k in (0.15, 1.0)], chunksize=1)
    flat = [r for x in res for r in x]
    json.dump(flat, io.open("skillkills.json", "w", encoding="utf-8"), indent=1)
    for r in flat:
        if r["K_skill"] == 0.15:
            k1 = [x for x in flat if x["K_skill"] == 1.0 and (x["id"], x["side"], x["hero"], x["slot"]) == (r["id"], r["side"], r["hero"], r["slot"])][0]
            f = lambda v: "-" if v is None else f"{v:,.0f}"
            print(f"{r['id']} {r['side'][:3]} {r['hero']:8s} {r['slot']} report {r['rep_trig']:>3} trig {r['rep_kills']:>8} kills ({f(r['rep_per_trig'])}/trig) | engine K.15 {r['eng_trig']:.1f} trig {f(r['eng_per_trig'])}/trig | K1 {k1['eng_trig']:.1f} trig {f(k1['eng_per_trig'])}/trig")
