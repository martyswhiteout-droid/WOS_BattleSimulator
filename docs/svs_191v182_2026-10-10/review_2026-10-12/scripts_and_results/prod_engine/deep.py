"""DIAGNOSTIC: one engine run (seed 4471, run 0) of a battle under a variant; per-turn casualties, turn-1 damage
decomposition and per-skill kill telemetry next to the report's captain-skill kills."""
import sys, csv, io
sys.path.insert(0, r"E:/WOS/Battle Simulator")
sys.path.insert(0, r"E:/WOS/Battle Simulator/docs/svs_191v182_2026-10-10")
import engine_replay as er
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine")
from variants import variant_params
from wos_sim.predictor import serialize, construct, kernel
from wos_sim.predictor.profiles import Matchup
from wos_sim import pvp_turn_engine as pte
from wos_sim.models import TroopType, StatType

bid, v = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "A")
b = {x["id"]: x for x in er.build()}[bid]
att, de, p = variant_params(b, v)
con = construct.build(Matchup(serialize.profile_from_dict(att), serialize.profile_from_dict(de)), apply_legacy_skills=False)
ep = dict(con.engine_params); ep.update(p)
print(bid, v, "real winner", b["winner"], "| t12", ep.get("a_t12"), ep.get("d_t12"))
for side, units in (("A", con.attacker_units), ("D", con.defender_units)):
    for u in units:
        print(f"  {side} {u.troop.value:9s} n={u.n:>10,.0f} tier={u.tier} A={u.astat[StatType.ATTACK]:.0f} D={u.astat[StatType.DEFENSE]:.0f} L={u.astat[StatType.LETHALITY]:.0f} H={u.astat[StatType.HEALTH]:.0f} baseA={u.base_atk:.1f}")
res = pte.run_construct(con, kernel._run_rng(4471, 0), ep)
print("engine winner", res.winner, "turns", res.turns)
for tr in res.turn_log[:int(sys.argv[3]) if len(sys.argv) > 3 else 30]:
    ca, cd = tr.casualties["attacker"], tr.casualties["defender"]
    sa, sd = tr.start_counts["attacker"], tr.start_counts["defender"]
    f = lambda d: "/".join(f"{d.get(t, 0)/1000:.0f}" for t in (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN))
    print(f"  t{tr.turn:>3} A alive {f(sa)}k lost {f(ca)}k | D alive {f(sd)}k lost {f(cd)}k | procs {[ (q['side'][0], q['name'], q['slot']) for q in tr.procs]}")
# skill kill telemetry
print("engine per-skill kills (this run):")
for side in ("attacker", "defender"):
    for h in res.skill_telemetry[side]["heroes"]:
        print("  ", side, h["hero"], h["role"], [(s["slot"], s["triggers"], round(s["kills"])) for s in h["skills"]])
    for t in res.skill_telemetry[side]["troop_skills"]:
        if t["kills"] or t["triggers"]:
            print("  ", side, "troop", t["name"], t["troop"], t["triggers"], round(t["kills"]))
rows = [r for r in csv.DictReader(io.open(er.DATA / "SKILLS.csv", encoding="utf-8-sig")) if r["report_id"] == bid]
print("report captain skills (triggers, kills):")
for r in rows:
    if (r["kills"] not in ("", "0")) or r["triggers"] not in ("", "1"):
        print("  ", r["side"], r["hero"], r["slot"], r["triggers"], r["kills"])
