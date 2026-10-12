"""DIAGNOSTIC (read only): dump the production catalog rows of the SvS heroes, compactly."""
import sys, json, io
sys.path.insert(0, r"E:/WOS/Battle Simulator")
from wos_sim.loader import load_skill_book
from wos_sim.models import SkillSource, CombatContext
from wos_sim import pvp_turn_engine as pte
book = load_skill_book()
disp = json.load(io.open(r"E:/WOS/Battle Simulator/wos_sim/data/skill_display/hero_skills.json", encoding="utf-8"))
heroes = sys.argv[1:] or ["Seigel","Karol","Aisling","Ursar","Viveca","Hank","Estrella","Dominic","Flora"]
def v(x):
    if x is None: return "-"
    return getattr(x, "value", x)
for h in heroes:
    print("="*10, h)
    rec = (disp.get("heroes") or {}).get(h) or {}
    for sk in rec.get("skills") or []:
        print("  TEXT", sk.get("slot"), "|", sk.get("effect"))
    for src in (SkillSource.SKILL_1, SkillSource.SKILL_2, SkillSource.SKILL_3, SkillSource.WIDGET):
        seen = None
        for ctx in (CombatContext.RALLY, CombatContext.GARRISON):
            rows = pte._hero_rows(book, h, src, ctx)
            if not rows: continue
            sig = tuple(id(r) for r in rows)
            if sig == seen:
                print(f"  {src.name} ctx={ctx.name}: same rows as RALLY"); continue
            seen = sig
            sd = pte._make_hero_skill(h, src, rows, "attacker", "captain", None, 0)
            print(f"  {src.name} ctx={ctx.name} passive={sd.is_passive} dmg={sd.deals_damage} freq={pte._skill_frequency(sd)} unit={v(pte._skill_trigger_unit(sd))} prob={pte._skill_probability(sd):.2f} dur={pte._skill_duration(sd)} start={sd.start_turn} per_attack={pte._is_per_attack_effect(sd)} direct={[t.value for t in pte._direct_trigger_troops(sd)]}")
            for r in rows:
                print(f"     ctx={v(r.context)} {v(r.side)}/{v(r.receiver)} {v(r.attribute)} amt={r.amount} perproc={r.amount_per_proc} cat={v(r.damage_category)} mech={v(r.mechanic)} p={r.probability} freq={r.frequency}/{v(r.trigger_unit)} dur={r.duration}/{v(r.duration_unit)} tgt={r.specific_target} DIRECT={pte._row_is_direct_damage_for_skill(r, rows)}")
