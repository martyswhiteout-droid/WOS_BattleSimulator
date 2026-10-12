"""DIAGNOSTIC: the production engine's skill-modifier ledger for one battle (as is): per side and class, the factor on
each stat on top of the panel, the damage-dealt and damage-taken factors (normal channel), at turn 1 (passives only)
and at turn 3 (Aisling S2 / Ursar S2 windows), plus the T12 multipliers and def_k."""
import sys
sys.path.insert(0, r"E:/WOS/Battle Simulator")
sys.path.insert(0, r"E:/WOS/Battle Simulator/docs/svs_191v182_2026-10-10")
sys.path.insert(0, r"C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine")
import engine_replay as er
from variants import variant_params
from wos_sim.predictor import serialize, construct
from wos_sim.predictor.profiles import Matchup
from wos_sim import pvp_turn_engine as pte
from wos_sim.models import TroopType, StatType, DamageCategory
import random

bid, v = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "A")
b = {x["id"]: x for x in er.build()}[bid]
att, de, p = variant_params(b, v)
con = construct.build(Matchup(serialize.profile_from_dict(att), serialize.profile_from_dict(de)), apply_legacy_skills=False)
ep = dict(con.engine_params); ep.update(p)
skills = pte.skill_defs_from_matchup(con, ep)
a, d = pte._clone_units(con.attacker_units), pte._clone_units(con.defender_units)
base = pte._passive_mods(skills, a, d)
active = []
rng = random.Random(0)
P = dict(pte.BEST_PARAMS); P.update(pte.TURN_PARAMS); P.update(ep)
print(bid, v, "def_k", P["def_k"], "K_skill", P["K_skill"], "a_t12", ep.get("a_t12"), "d_t12", ep.get("d_t12"))
print("captains/joiners:", [(s.side[0], s.owner, s.slot, s.role) for s in skills if s.role in ("captain", "joiner") and not s.is_passive])
for t in (1, 2, 3, 4):
    for s in skills:
        own = pte._side_stacks(s.side, a, d)
        tr = pte._trigger_count_for_skill(s, t, own, 0, rng, P)
        if tr and pte._should_track_active_effect(s, {}):
            st = pte._effect_start_turn(s, t)
            pte._add_active_effect(active, pte._ActiveEffect(s, st, st + pte._skill_duration(s) - 1, pte._effect_procced_classes(s, tr)))
    mods = pte._build_mods(base, active, t, a, d, {})
    if t not in (1, 3):
        continue
    print(f"--- turn {t}")
    for side in ("attacker", "defender"):
        stacks = a if side == "attacker" else d
        md, idt, eo = pte._side_t12(P, side, t)
        print(f"  {side}: T12 own-marks-dd x{md:.3f}  own-inf-dt x{idt:.3f}  enemy-output x{eo:.3f}")
        for troop in stacks:
            sm = {st.value[:3]: round(pte._stat_multiplier(mods, side, troop, st), 3) for st in (StatType.ATTACK, StatType.DEFENSE, StatType.LETHALITY, StatType.HEALTH)}
            ddn = mods.dd_factor(side, troop, DamageCategory.NORMAL)
            dds = mods.dd_factor(side, troop, DamageCategory.SKILLS)
            dtn = mods.dt_factor(side, troop, DamageCategory.NORMAL)
            dts = mods.dt_factor(side, troop, DamageCategory.SKILLS)
            print(f"    {troop.value:9s} stat x{sm}  DD normal x{ddn:.3f} skill x{dds:.3f}  DT normal x{dtn:.3f} skill x{dts:.3f}")
