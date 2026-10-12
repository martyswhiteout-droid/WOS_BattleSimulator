import sys, json
sys.path.insert(0, r"E:/WOS/Battle Simulator")
from wos_sim.loader import load_skill_book
from wos_sim import lab_gate
from wos_sim import pvp_turn_engine as pte
from wos_sim.models import SkillSource, CombatContext
book = load_skill_book()
print(type(book))
gens = json.load(open(r"E:/WOS/Battle Simulator/wos_sim/data/hero_generations.json", encoding="utf-8"))
for h in sys.argv[1:]:
    try:
        name = lab_gate.catalog_hero(h)
    except Exception as e:
        print(h, "NOT IN CATALOG", e); continue
    print("====", h, "->", name, "gen/troop:", {k: v for k, v in gens.get(name, {}).items() if k in ("generation", "troop", "gen")})
    for src in (SkillSource.SKILL_1, SkillSource.SKILL_2, SkillSource.SKILL_3, SkillSource.WIDGET):
        for ctx in (CombatContext.RALLY,):
            rows = pte._hero_rows(book, name, src, ctx)
            print(" ", src.name, ctx.name, len(rows))
            if ctx == CombatContext.RALLY or True:
                for r in rows:
                    print("     ", r)
