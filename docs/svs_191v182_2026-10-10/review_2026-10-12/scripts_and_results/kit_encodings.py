"""DIAGNOSTIC (read-only): how the catalog and the lab engine read each skill row of the Lancer-slot candidates.
Nothing is changed; no fit.  Prints per hero / slot / context: the lab_rows re-encodings, each row's channel and label,
the class-tie (tied_classes), the cadence and the per-attack flag."""
import sys
sys.path.insert(0, r"E:/WOS/Battle Simulator")
from wos_sim import pvp_turn_engine as pte
from wos_sim.loader import load_skill_book
from wos_sim.models import CombatContext, SkillSource, TroopType
from wos_sim.formula_research.lab_engine import heroes as H

book = load_skill_book()
SRC = {"skill_1": SkillSource.SKILL_1, "skill_2": SkillSource.SKILL_2, "skill_3": SkillSource.SKILL_3,
       "widget": SkillSource.WIDGET}
heroes = sys.argv[1:] or ["Karol", "Dominic", "Ursar", "Estrella", "Flora", "Seigel", "Aisling"]
cls_of = {"Karol": TroopType.LANCER, "Dominic": TroopType.LANCER, "Ursar": TroopType.LANCER,
          "Estrella": TroopType.LANCER, "Flora": TroopType.LANCER, "Seigel": TroopType.INFANTRY,
          "Aisling": TroopType.MARKSMAN}
for hero in heroes:
    for ctx in (CombatContext.RALLY, CombatContext.GARRISON):
        print(f"===== {hero}  context={ctx.value}")
        for slot, src in SRC.items():
            rows = pte._hero_rows(book, hero, src, ctx)
            if not rows:
                print(f"  {slot}: no rows in this context")
                continue
            rows2, notes = H.lab_rows(hero, slot if slot != "widget" else "widget", rows)
            sk = pte._make_hero_skill(hero, src, rows2, "attacker", "captain", cls_of.get(hero), 0)
            print(f"  {slot}: passive={sk.is_passive} freq={pte._skill_frequency(sk)} unit={pte._skill_trigger_unit(sk)}"
                  f" start={sk.start_turn} per_attack={pte._is_per_attack_effect(sk)} tied={H.tied_classes(sk)}"
                  f" cand={pte._trigger_candidate_troops(sk) if not sk.is_passive else '-'}")
            for n in notes:
                print(f"     note: {n[0][:160]} [{n[1]}]")
            for r in sk.rows:
                lr = r
                name, status = H.channel_of(sk, r, lr, 5)
                print(f"     row {r.side.value} {r.receiver.value} {r.attribute.value} {pte._row_amount(r):+g} "
                      f"dmg={r.damage_category.value} p={r.probability} freq={r.frequency} "
                      f"unit={getattr(r.trigger_unit,'value',r.trigger_unit)} dur={r.duration} "
                      f"durunit={getattr(r.duration_unit,'value',r.duration_unit)}")
                print(f"         -> {name[:150]} [{status}]")
