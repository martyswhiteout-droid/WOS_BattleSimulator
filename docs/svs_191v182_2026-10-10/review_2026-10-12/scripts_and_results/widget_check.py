import sys
sys.path.insert(0, r"E:/WOS/Battle Simulator")
from wos_sim.loader import load_skill_book
from wos_sim import pvp_turn_engine as pte
from wos_sim.models import SkillSource, CombatContext
book = load_skill_book()
for h in sys.argv[1:]:
    for ctx in (CombatContext.RALLY, CombatContext.GARRISON):
        rows = pte._hero_rows(book, h, SkillSource.WIDGET, ctx)
        print(h, ctx.name, [str(r) for r in rows][:1])
