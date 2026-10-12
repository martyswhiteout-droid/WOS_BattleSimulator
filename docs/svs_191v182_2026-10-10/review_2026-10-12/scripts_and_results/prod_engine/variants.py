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
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine")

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
        return att, de, p
    if "L" in v:
        # L = live-count firing (fire_blend 0: a class fires with its CURRENT headcount, Lanchester taper) instead of
        # the fitted "start" mode; diagnostic only
        p["fire_mode"] = "live"
    if "G" in v:
        # G = the two troop damage procs whose report Kills counters exist switched off (diagnostic, both sides):
        # the engine credits Crystal Gunpowder / Crystal Lance 2-13x the report's per-trigger kills
        p["crystal_gunpowder_proc"] = 0.0
        p["crystal_lance_proc"] = 0.0
    if "E" in v:
        p["K_skill"] = 1.0   # E = the fitted skill-packet scale removed (face value, the lab's MEASURED burst size)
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


def _spread_patch():
    """DIAGNOSTIC (wording reading, ADOPTED as a hypothesis only): Aisling S3 ("extra damage against all enemy troops")
    and Viveca S2 ("extra damage to all enemy troops") hit EVERY alive enemy class with the stated percent of the
    source stack's hit against that class, instead of one packet into the front.  Monkeypatch of
    pvp_turn_engine._skill_packets in this worker only; no file is changed."""
    from wos_sim import pvp_turn_engine as pte
    from wos_sim.models import DamageCategory, TroopType
    if getattr(pte, "_svs_spread", False):
        return
    orig = pte._skill_packets
    SPREAD = {("aisling", "skill_3"), ("viveca", "skill_2")}

    def patched(skill, trigger_troops, own, enemy, mods, p, scale, marks_dd, target_inf_dt, target_enemy_out):
        if skill.troop_skill or not skill.deals_damage or (skill.owner.casefold(), skill.slot) not in SPREAD:
            return orig(skill, trigger_troops, own, enemy, mods, p, scale, marks_dd, target_inf_dt, target_enemy_out)
        target_side = "defender" if skill.side == "attacker" else "attacker"
        own_front = pte._front(own)
        rows = tuple(skill.rows)
        drows = [r for r in rows if pte._row_is_direct_damage_for_skill(r, rows)]
        out = []
        for troop in trigger_troops or [skill.troop]:
            srcs = [own[troop]] if troop in own else [st for st in own.values() if st.n > pte.EPS]
            for row in drows:
                for src in srcs:
                    if src.n <= pte.EPS:
                        continue
                    for tcls, tgt in enemy.items():
                        if tgt.n <= pte.EPS:
                            continue
                        base = pte._damage_for(src, tgt, own_front, skill.side, target_side, mods, p, marks_dd,
                                               DamageCategory.SKILLS)
                        if tgt.troop == TroopType.INFANTRY:
                            base *= target_inf_dt
                        base *= target_enemy_out
                        amount = pte._row_amount(row) * float(p.get("K_skill", 1.0))
                        out.append(pte.DamagePacket(skill, skill.side, base * amount * scale, "backline", (tcls,), src.troop))
        return out
    pte._skill_packets = patched
    pte._svs_spread = True


def job(args):
    bid, v = args
    import engine_replay as er
    from wos_sim.predictor import api, serialize, construct, kernel
    from wos_sim.predictor.profiles import Matchup
    b = {x["id"]: x for x in er.build()}[bid]
    att, de, p = variant_params(b, v)
    if "S" in v:
        _spread_patch()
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
    acc = {}
    for r in recs:
        for side in ("attacker", "defender"):
            for h in (r.skill_telemetry or {}).get(side, {}).get("heroes", []):
                if h["role"] != "captain":
                    continue
                for sk in h["skills"]:
                    if (h["hero"], sk["slot"]) in (("Aisling", "skill_3"), ("Viveca", "skill_2")):
                        a = acc.setdefault(f"{side}:{h['hero']}:{sk['slot']}", [0, 0.0])
                        a[0] += sk["triggers"]; a[1] += sk["kills"]
    out["bursts"] = {k: {"triggers_per_run": t / len(recs), "kills_per_firing": (kl / t if t else None)} for k, (t, kl) in acc.items()}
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
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 16) as pool:
        res = pool.map(job, jobs, chunksize=1)
    tag = sys.argv[2] if len(sys.argv) > 2 else "main"
    json.dump(res, io.open(f"variants_{tag}.json", "w", encoding="utf-8"), indent=1)
    print("done", len(res))
