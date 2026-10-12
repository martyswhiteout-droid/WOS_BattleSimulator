import sys
sys.path.insert(0, r"E:/WOS/Battle Simulator")
from wos_sim.loader import load_skill_book
from wos_sim.models import SkillSource, CombatContext
from wos_sim import pvp_turn_engine as pte
book = load_skill_book()
for hero in ('Karol','Aisling','Viveca','Ursar'):
    for src in (SkillSource.SKILL_1, SkillSource.SKILL_2, SkillSource.SKILL_3):
        rows = pte._hero_rows(book, hero, src, CombatContext.GARRISON)
        for r in rows:
            print(hero, src.name, r.side.value, r.attribute.value, getattr(r,'troop',None) and getattr(r.troop,'value',r.troop), getattr(r,'receiver',None), pte._row_amount(r), getattr(r,'damage_category',None), getattr(r,'specific_target',None), getattr(r,'duration',None), getattr(r,'duration_unit',None))
