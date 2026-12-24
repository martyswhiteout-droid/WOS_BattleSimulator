"""Turn engine structural tests: catalog coverage, telemetry, conservation."""
import json
import random
import unittest
from pathlib import Path

from wos_sim.loader import load_hero_profiles, load_hero_roster, load_skill_book
from wos_sim import pvp_turn_engine
from wos_sim.models import (
    AffectingSide,
    CombatContext,
    DamageCategory,
    EffectReceiver,
    SkillAttribute,
    SkillSource,
    StatType,
    TriggerUnit,
    TroopType,
)
from wos_sim.hero_stats import hero_generation, hero_stat
from wos_sim.predictor import api, construct
from wos_sim.predictor.profiles import ClassQuality, Matchup, SideProfile
from wos_sim.pvp_engine import A, D, H, L, Unit
from wos_sim.pvp_turn_engine import (
    DamagePacket,
    SkillDef,
    TypeStack,
    _make_hero_skill,
    _make_troop_skill,
    _skill_frequency,
    _skill_trigger_unit,
    _trigger_count_for_skill,
    apply_packets,
    catalog_classification_report,
    run_construct,
    skill_defs_from_matchup,
    simulate_turns,
)
from wos_sim.skill_source_audit import wiki_tokens, workbook_tokens, troop_skill_rule_tokens
from wos_sim.troop_catalog import TROOP_SKILL_CATALOG


DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def _panel():
    return {(c, s): 10.0
            for c in ("Infantry", "Lancer", "Marksman")
            for s in ("Attack", "Defense", "Lethality", "Health")}


def _side(role="rally", leads=None, joiners=None, widgets_in_panel=None):
    return SideProfile(
        role=role,
        troops_total=120_000,
        panel=_panel(),
        formation={"Infantry": 0.4, "Lancer": 0.3, "Marksman": 0.3},
        quality={c: ClassQuality(tier=12, fc=10, t12_stack=4)
                 for c in ("Infantry", "Lancer", "Marksman")},
        lead_heroes=leads or {
            "Infantry": "Elif",
            "Lancer": "Dominic",
            "Marksman": "Vulcanus",
        },
        joiners=joiners or ["Jessie", "Seo-yoon", "Ligeia", "Bradley"],
        widgets_in_panel=widgets_in_panel,
    )


def _unit(troop, n=100_000, tier=11.0):
    astat = {A: 100.0, D: 100.0, L: 100.0, H: 100.0}
    return Unit(troop, tier, float(n), astat, 100.0)


def _silent(troop, n=100_000, tier=11.0):
    """A target that deals no damage (Attack 0). Replaces the old `def_k: 0.0` parameter these
    runtime tests used to silence the defender: def_k was deleted on 2026-10-18 (no role term,
    MEASURED B00012 / B00014), so a silent side is now a side with no Attack."""
    astat = {A: 0.0, D: 100.0, L: 100.0, H: 100.0}
    return Unit(troop, tier, float(n), astat, 100.0)


def _troop_skill(name):
    return next(s for s in TROOP_SKILL_CATALOG if s.name == name)


def _anchor_side(raw):
    comp = raw["composition"]
    total = sum(v["count"] for v in comp.values())
    levels = raw.get("t12_skill_levels") or raw.get("t12_skill_levels_ASSUMED") or {}
    t12_by_class = {
        "Infantry": levels.get("indomitable_wall", 0),
        "Lancer": levels.get("meridian_phalanx", 0),
        "Marksman": levels.get("starfire", 0),
    }
    joiners = ["Eleonora" if h == "Eleanora" else h
               for h in raw.get("joiner_flags", [])]
    return SideProfile(
        role=raw["role"],
        troops_total=total,
        stats_mode="scouted",
        formation={cls: comp[cls]["count"] / total for cls in comp},
        quality={
            cls: ClassQuality(
                tier=comp[cls]["avg_tier"],
                fc=10,
                t12_stack=t12_by_class[cls],
            )
            for cls in comp
        },
        panel={(cls, stat): value / 100.0
               for cls, stats in raw["panel_pct"].items()
               for stat, value in stats.items()},
        lead_heroes=raw.get("lead_heroes", {}),
        joiners=joiners,
    )


def _anchor_score(filename):
    data, res = _anchor_result(filename)
    survivors = res.a_survivors if res.winner == "A" else res.d_survivors
    live = {troop.value: n for troop, n in survivors.items() if n > 1e-6}
    expected_survivor = "Marksman" if filename.endswith("001.json") else "Lancer"
    return {
        "predicted_winner": res.winner,
        "predicted_turns": res.turns,
        "predicted_survivor_troop": next(iter(live)) if len(live) == 1 else None,
        "predicted_live_survivors": live,
        "predicted_survivors": sum(live.values()),
        "expected_winner": "A",
        "expected_survivor_troop": expected_survivor,
        "expected_survivors": data["attacker"]["survivors"],
    }


def _anchor_result(filename):
    data = json.loads((DATA_DIR / filename).read_text())
    matchup = Matchup(_anchor_side(data["attacker"]), _anchor_side(data["defender"]))
    con = construct.build(matchup, apply_legacy_skills=False)
    params = {
        "engine": "turn",
        "a_t12": data["attacker"].get("t12_skill_levels")
                 or data["attacker"].get("t12_skill_levels_ASSUMED"),
        "d_t12": data["defender"].get("t12_skill_levels")
                 or data["defender"].get("t12_skill_levels_ASSUMED"),
    }
    res = run_construct(con, random.Random(0), params=params)
    return data, res


def _death_turns(result, side: str) -> dict[str, int]:
    deaths = {}
    for record in result.turn_log:
        start = record.start_counts[side]
        casualties = record.casualties[side]
        for troop in TroopType:
            if troop.value in deaths:
                continue
            before = start.get(troop, 0.0)
            after = before - casualties.get(troop, 0.0)
            if before > 1e-6 and after <= 1e-6:
                deaths[troop.value] = record.turn
    return deaths


def _trigger_count(result, side: str, hero: str, slot: str) -> int:
    telemetry = result.skill_telemetry or {}
    for row in (telemetry.get(side, {}) or {}).get("heroes", []):
        if row.get("hero") != hero:
            continue
        for skill in row.get("skills") or []:
            if skill.get("slot") == slot:
                return int(skill.get("triggers") or 0)
    return 0


class TestCatalogCoverage(unittest.TestCase):
    def test_every_workbook_hero_skill_group_classifies(self):
        book = load_skill_book()
        count = 0
        for hero in book.heroes():
            for source in (SkillSource.SKILL_1, SkillSource.SKILL_2,
                           SkillSource.SKILL_3, SkillSource.WIDGET):
                rows = tuple(e for e in book.for_hero(hero) if e.source == source)
                if not rows:
                    continue
                skill = _make_hero_skill(hero, source, rows, "attacker",
                                         "captain", TroopType.INFANTRY, count)
                self.assertTrue(skill.rows)
                self.assertTrue(skill.is_passive or skill.deals_damage or skill.rows)
                count += 1
        self.assertGreater(count, 100)

    def test_skill_book_loader_accepts_string_paths(self):
        self.assertGreater(len(load_skill_book("WoS battle simulator.xlsx")), 100)

    def test_every_troop_skill_classifies(self):
        for idx, troop_skill in enumerate(TROOP_SKILL_CATALOG):
            skill = _make_troop_skill(troop_skill, "attacker", idx)
            self.assertEqual(skill.owner, troop_skill.name)
            self.assertEqual(skill.role, "troop_skill")
        tokens = troop_skill_rule_tokens()
        for expected in ("Ambusher", "Volley", "Crystal Shield II",
                         "Crystal Lance II", "Crystal Gunpowder II",
                         "indomitable_wall", "meridian_phalanx", "starfire"):
            self.assertIn(expected, tokens)

    def test_matchup_defs_include_widgets_troop_skills_and_t12(self):
        con = construct.build(Matchup(
            _side("rally", widgets_in_panel=False),
            _side("garrison", widgets_in_panel=False),
        ), apply_legacy_skills=False)
        report = catalog_classification_report(con)
        self.assertEqual(report["unclassified"], [])
        self.assertGreaterEqual(report["widgets"], 3)
        self.assertGreaterEqual(report["troop_skills"], 12)
        self.assertEqual(report["t12"], 6)

    def test_gen15_heroes_are_loaded_with_full_catalog_rows(self):
        profiles = load_hero_profiles()
        roster = load_hero_roster()
        book = load_skill_book()
        expected = {
            "Hank": TroopType.INFANTRY,
            "Estrella": TroopType.LANCER,
            "Viveca": TroopType.MARKSMAN,
        }
        for hero, troop in expected.items():
            self.assertEqual(profiles[hero].generation, "15")
            self.assertEqual(profiles[hero].troop_type, troop)
            self.assertEqual(roster.get(hero).troop_type, troop)
            self.assertEqual(hero_generation(hero), 15)
            self.assertAlmostEqual(roster.get(hero).get(StatType.ATTACK), 19.6156)
            self.assertAlmostEqual(hero_stat(15, StatType.ATTACK), 19.6156)
            self.assertAlmostEqual(hero_stat(15, StatType.LETHALITY), 4.9)
            self.assertEqual(
                {source for source in (SkillSource.SKILL_1, SkillSource.SKILL_2,
                                       SkillSource.SKILL_3, SkillSource.WIDGET)
                 if any(row.source == source for row in book.for_hero(hero))},
                {SkillSource.SKILL_1, SkillSource.SKILL_2,
                 SkillSource.SKILL_3, SkillSource.WIDGET},
            )
        hank_skill_2 = tuple(row for row in book.for_hero("Hank")
                             if row.source == SkillSource.SKILL_2)
        hank_def = _make_hero_skill("Hank", SkillSource.SKILL_2, hank_skill_2,
                                    "attacker", "captain", TroopType.INFANTRY, 0)
        self.assertEqual(_skill_frequency(hank_def), 5.0)
        self.assertEqual(_skill_trigger_unit(hank_def), TriggerUnit.STRIKES)
        self.assertTrue(all(row.duration is None for row in hank_skill_2))
        self.assertFalse(hank_def.deals_damage)

    def test_gen16_heroes_are_loaded_with_full_catalog_rows(self):
        profiles = load_hero_profiles()
        roster = load_hero_roster()
        book = load_skill_book()
        expected = {
            "Seigel": TroopType.INFANTRY,
            "Ursar": TroopType.LANCER,
            "Aisling": TroopType.MARKSMAN,
        }
        for hero, troop in expected.items():
            self.assertEqual(profiles[hero].generation, "16")
            self.assertEqual(profiles[hero].troop_type, troop)
            self.assertEqual(roster.get(hero).troop_type, troop)
            self.assertEqual(hero_generation(hero), 16)
            self.assertAlmostEqual(roster.get(hero).get(StatType.ATTACK), 21.317)
            self.assertAlmostEqual(roster.get(hero).get(StatType.LETHALITY), 5.325)
            self.assertAlmostEqual(hero_stat(16, StatType.ATTACK), 21.317)
            self.assertAlmostEqual(hero_stat(16, StatType.LETHALITY), 5.325)
            self.assertEqual(
                {source for source in (SkillSource.SKILL_1, SkillSource.SKILL_2,
                                       SkillSource.SKILL_3, SkillSource.WIDGET)
                 if any(row.source == source for row in book.for_hero(hero))},
                {SkillSource.SKILL_1, SkillSource.SKILL_2,
                 SkillSource.SKILL_3, SkillSource.WIDGET},
            )

        ursar_skill_3 = tuple(row for row in book.for_hero("Ursar")
                              if row.source == SkillSource.SKILL_3)
        ursar_def = _make_hero_skill("Ursar", SkillSource.SKILL_3, ursar_skill_3,
                                     "attacker", "captain", TroopType.LANCER, 0)
        self.assertEqual(_skill_frequency(ursar_def), 2.0)
        self.assertEqual(_skill_trigger_unit(ursar_def), TriggerUnit.STRIKES)
        self.assertTrue(ursar_def.deals_damage)

        for source in (SkillSource.SKILL_2, SkillSource.SKILL_3):
            aisling_rows = tuple(row for row in book.for_hero("Aisling")
                                 if row.source == source)
            aisling_def = _make_hero_skill("Aisling", source, aisling_rows,
                                           "attacker", "captain",
                                           TroopType.MARKSMAN, 0)
            self.assertEqual(_skill_frequency(aisling_def), 3.0)
            self.assertEqual(_skill_trigger_unit(aisling_def), TriggerUnit.TURNS)
            self.assertTrue(aisling_def.deals_damage)

        aisling_skill_1 = tuple(row for row in book.for_hero("Aisling")
                                if row.source == SkillSource.SKILL_1)
        aisling_s1_def = _make_hero_skill("Aisling", SkillSource.SKILL_1,
                                          aisling_skill_1, "attacker", "captain",
                                          TroopType.MARKSMAN, 0)
        self.assertTrue(aisling_s1_def.is_passive)

        seigel_skill_3 = [row for row in book.for_hero("Seigel")
                          if row.source == SkillSource.SKILL_3]
        self.assertEqual(
            {row.damage_category: row.amount for row in seigel_skill_3},
            {DamageCategory.NORMAL: -0.25, DamageCategory.SKILLS: -0.30},
        )

        seigel_skill_2_foe = [row for row in book.for_hero("Seigel")
                              if row.source == SkillSource.SKILL_2
                              and row.side == AffectingSide.FOE]
        self.assertEqual({row.receiver for row in seigel_skill_2_foe},
                         {EffectReceiver.LANCER, EffectReceiver.MARKSMAN})
        self.assertTrue(all(row.amount == -0.35 for row in seigel_skill_2_foe))
        seigel_skill_2_friend = [row for row in book.for_hero("Seigel")
                                 if row.source == SkillSource.SKILL_2
                                 and row.side == AffectingSide.FRIEND]
        self.assertEqual(len(seigel_skill_2_friend), 1)
        self.assertEqual(seigel_skill_2_friend[0].receiver, EffectReceiver.INFANTRY)
        self.assertEqual(seigel_skill_2_friend[0].amount, -0.20)

        widget_expect = {
            "Seigel": (CombatContext.GARRISON, SkillAttribute.LETHALITY),
            "Ursar": (CombatContext.RALLY, SkillAttribute.ATTACK),
            "Aisling": (CombatContext.GARRISON, SkillAttribute.DEFENSE),
        }
        for hero, (context, attribute) in widget_expect.items():
            widget_rows = [row for row in book.for_hero(hero)
                          if row.source == SkillSource.WIDGET]
            self.assertTrue(widget_rows)
            self.assertTrue(all(row.context == context for row in widget_rows))
            self.assertTrue(all(row.attribute == attribute for row in widget_rows))
            self.assertTrue(all(row.amount == 0.15 for row in widget_rows))

    def test_gen17_heroes_are_loaded_with_full_catalog_rows(self):
        profiles = load_hero_profiles()
        roster = load_hero_roster()
        book = load_skill_book()
        expected = {
            "Aiden": TroopType.INFANTRY,
            "Bertha": TroopType.LANCER,
            "Eleanor": TroopType.MARKSMAN,
        }
        for hero, troop in expected.items():
            self.assertEqual(profiles[hero].generation, "17")
            self.assertEqual(profiles[hero].troop_type, troop)
            self.assertEqual(roster.get(hero).troop_type, troop)
            self.assertEqual(hero_generation(hero), 17)
            self.assertAlmostEqual(roster.get(hero).get(StatType.ATTACK), 23.0184)
            self.assertAlmostEqual(roster.get(hero).get(StatType.LETHALITY), 5.75)
            self.assertAlmostEqual(hero_stat(17, StatType.ATTACK), 23.0184)
            self.assertAlmostEqual(hero_stat(17, StatType.DEFENSE), 23.0184)
            self.assertAlmostEqual(hero_stat(17, StatType.LETHALITY), 5.75)
            self.assertAlmostEqual(hero_stat(17, StatType.HEALTH), 5.75)
            self.assertEqual(
                {source for source in (SkillSource.SKILL_1, SkillSource.SKILL_2,
                                       SkillSource.SKILL_3, SkillSource.WIDGET)
                 if any(row.source == source for row in book.for_hero(hero))},
                {SkillSource.SKILL_1, SkillSource.SKILL_2,
                 SkillSource.SKILL_3, SkillSource.WIDGET},
            )

        def hero_def(hero, source, troop):
            rows = tuple(row for row in book.for_hero(hero) if row.source == source)
            return _make_hero_skill(hero, source, rows, "attacker", "captain", troop, 0)

        bertha_s2 = hero_def("Bertha", SkillSource.SKILL_2, TroopType.LANCER)
        self.assertEqual(_skill_frequency(bertha_s2), 2.0)
        self.assertEqual(_skill_trigger_unit(bertha_s2), TriggerUnit.STRIKES)
        self.assertTrue(bertha_s2.deals_damage)
        bertha_s3 = hero_def("Bertha", SkillSource.SKILL_3, TroopType.LANCER)
        self.assertEqual(_skill_frequency(bertha_s3), 1.0)
        self.assertEqual(_skill_trigger_unit(bertha_s3), TriggerUnit.STRIKES)
        self.assertFalse(bertha_s3.deals_damage)

        eleanor_s3 = hero_def("Eleanor", SkillSource.SKILL_3, TroopType.MARKSMAN)
        self.assertEqual(_skill_frequency(eleanor_s3), 2.0)
        self.assertEqual(_skill_trigger_unit(eleanor_s3), TriggerUnit.STRIKES)
        self.assertTrue(eleanor_s3.deals_damage)
        eleanor_s2 = hero_def("Eleanor", SkillSource.SKILL_2, TroopType.MARKSMAN)
        self.assertTrue(eleanor_s2.deals_damage)
        self.assertIsNone(_skill_frequency(eleanor_s2))
        self.assertAlmostEqual(pvp_turn_engine._skill_probability(eleanor_s2), 0.5)

        aiden_s3 = hero_def("Aiden", SkillSource.SKILL_3, TroopType.INFANTRY)
        self.assertEqual(_skill_frequency(aiden_s3), 2.0)
        self.assertEqual(_skill_trigger_unit(aiden_s3), TriggerUnit.TURNS)
        self.assertFalse(aiden_s3.deals_damage)
        self.assertEqual(aiden_s3.start_turn, 2)
        aiden_s1 = hero_def("Aiden", SkillSource.SKILL_1, TroopType.INFANTRY)
        self.assertFalse(aiden_s1.is_passive)
        self.assertFalse(aiden_s1.deals_damage)
        self.assertAlmostEqual(pvp_turn_engine._skill_probability(aiden_s1), 0.4)

        self.assertTrue(hero_def("Aiden", SkillSource.SKILL_2, TroopType.INFANTRY).is_passive)
        self.assertTrue(hero_def("Bertha", SkillSource.SKILL_1, TroopType.LANCER).is_passive)
        self.assertTrue(hero_def("Eleanor", SkillSource.SKILL_1, TroopType.MARKSMAN).is_passive)

        widget_expect = {
            "Aiden": (CombatContext.GARRISON, SkillAttribute.ATTACK),
            "Bertha": (CombatContext.GARRISON, SkillAttribute.LETHALITY),
            "Eleanor": (CombatContext.RALLY, SkillAttribute.LETHALITY),
        }
        for hero, (context, attribute) in widget_expect.items():
            widget_rows = [row for row in book.for_hero(hero)
                           if row.source == SkillSource.WIDGET]
            self.assertEqual(len(widget_rows), 3)
            self.assertEqual({row.receiver for row in widget_rows},
                             {EffectReceiver.INFANTRY, EffectReceiver.LANCER,
                              EffectReceiver.MARKSMAN})
            self.assertTrue(all(row.side == AffectingSide.FRIEND for row in widget_rows))
            self.assertTrue(all(row.context == context for row in widget_rows))
            self.assertTrue(all(row.attribute == attribute for row in widget_rows))
            self.assertTrue(all(row.amount == 0.15 for row in widget_rows))

    def test_source_normalization_fixes_sign_side_and_per_proc(self):
        book = load_skill_book()

        cara = [row for row in book.for_hero("Cara")
                if row.source == SkillSource.SKILL_1]
        self.assertTrue(cara)
        self.assertTrue(all(row.side == AffectingSide.FOE for row in cara))
        self.assertTrue(all(row.amount < 0 for row in cara))

        vulcanus_def = [row for row in book.for_hero("Vulcanus")
                        if row.source == SkillSource.SKILL_3
                        and row.attribute == SkillAttribute.DEFENSE]
        self.assertTrue(vulcanus_def)
        self.assertTrue(all(row.side == AffectingSide.FOE for row in vulcanus_def))
        self.assertTrue(all(row.amount_per_proc < 0 for row in vulcanus_def))

        flora_marks = next(row for row in book.for_hero("Flora")
                           if row.source == SkillSource.SKILL_3
                           and row.receiver == EffectReceiver.MARKSMAN
                           and row.attribute == SkillAttribute.DAMAGE_DEALT)
        self.assertLess(flora_marks.amount_per_proc, 0)

        jeronimo = [row for row in book.for_hero("Jeronimo")
                    if row.source == SkillSource.SKILL_3]
        self.assertTrue(jeronimo)
        self.assertTrue(all(row.side == AffectingSide.FRIEND for row in jeronimo))
        self.assertTrue(all(abs(row.amount_per_proc - 0.30) < 1e-9
                            for row in jeronimo))

        for hero, source in (("Hector", SkillSource.SKILL_1),
                             ("Nora", SkillSource.SKILL_3),
                             ("Philly", SkillSource.SKILL_3),
                             ("Alonso", SkillSource.SKILL_2)):
            rows = [row for row in book.for_hero(hero) if row.source == source
                    and row.attribute in (SkillAttribute.DAMAGE_TAKEN,
                                          SkillAttribute.DAMAGE_DEALT)]
            self.assertTrue(rows, hero)
            negative_rows = [row for row in rows if row.amount < 0]
            self.assertTrue(negative_rows, hero)
            self.assertTrue(all(row.amount_per_proc is None
                                or row.amount_per_proc < 0
                                for row in negative_rows), hero)

    def test_strikes_and_turns_have_distinct_cadence(self):
        book = load_skill_book()

        def hero_skill(hero, source, troop):
            rows = tuple(row for row in book.for_hero(hero) if row.source == source)
            return _make_hero_skill(hero, source, rows, "attacker", "captain",
                                    troop, 0)

        def trigger_turns(skill, turns=26):
            stacks = {
                troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100)
                for troop in TroopType
            }
            side_events = 0
            out = []
            rng = random.Random(0)
            for turn in range(1, turns + 1):
                if _trigger_count_for_skill(skill, turn, stacks, side_events, rng, {}):
                    out.append(turn)
                for stack in stacks.values():
                    stack.attacks_made += 1
                    side_events += 1
            return out

        vulcanus_2 = hero_skill("Vulcanus", SkillSource.SKILL_2,
                                TroopType.MARKSMAN)
        vulcanus_3 = hero_skill("Vulcanus", SkillSource.SKILL_3,
                                TroopType.MARKSMAN)
        cara_3 = hero_skill("Cara", SkillSource.SKILL_3, TroopType.MARKSMAN)
        ligeia_2 = hero_skill("Ligeia", SkillSource.SKILL_2,
                              TroopType.MARKSMAN)
        ahmose_1 = hero_skill("Ahmose", SkillSource.SKILL_1,
                              TroopType.INFANTRY)

        self.assertEqual(trigger_turns(vulcanus_2), [5, 10, 15, 20, 25])
        # every-N-turn skills fire first at turn N (Vulcanus S3 measured on 3, 6, 9 ...)
        self.assertEqual(trigger_turns(vulcanus_3), [3, 6, 9, 12, 15, 18, 21, 24])
        self.assertEqual(trigger_turns(cara_3, 8), [2, 4, 6, 8])
        self.assertEqual(trigger_turns(ligeia_2, 8), [2, 4, 6, 8])
        # Ahmose S1: 4 attacks then a pause -> fires on turns 5, 10, ... (measured 2026-09-29)
        self.assertEqual(trigger_turns(ahmose_1, 12), [5, 10])

    def test_ahmose_skill_1_pauses_infantry_and_delays_defense_window(self):
        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Ahmose")
                     if row.source == SkillSource.SKILL_1)
        skill = _make_hero_skill("Ahmose", SkillSource.SKILL_1, rows,
                                 "attacker", "captain", TroopType.INFANTRY, 0)
        result = simulate_turns(
            [_unit(TroopType.INFANTRY), _unit(TroopType.LANCER),
             _unit(TroopType.MARKSMAN)],
            [_unit(TroopType.INFANTRY), _unit(TroopType.LANCER),
             _unit(TroopType.MARKSMAN)],
            [skill],
            params={"rate": 0.0},
            rng=random.Random(0),
            max_turns=10,
        )
        events = {record.turn: record.attack_events["attacker"]
                  for record in result.turn_log}
        # pauses on turns 5 and 10 (fires every 5 turns, first on turn 5 -
        # Norah_Ahmose ladder 2026-09-29: 673 turns -> 134, 705 -> 141)
        self.assertEqual(events[5][TroopType.INFANTRY], 0)
        self.assertEqual(events[10][TroopType.INFANTRY], 0)
        self.assertEqual(events[6][TroopType.INFANTRY], 1)
        self.assertEqual(events[4][TroopType.INFANTRY], 1)
        self.assertEqual(events[5][TroopType.LANCER], 1)
        self.assertEqual(events[5][TroopType.MARKSMAN], 1)
        self.assertEqual(skill.triggers, 2)

    def test_all_class_direct_skills_fire_per_receiver_class(self):
        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Vulcanus")
                     if row.source == SkillSource.SKILL_2)
        skill = _make_hero_skill("Vulcanus", SkillSource.SKILL_2, rows,
                                 "attacker", "captain", TroopType.MARKSMAN, 0)
        stacks = {
            troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100,
                             attacks_made=4)
            for troop in TroopType
        }
        self.assertEqual(
            _trigger_count_for_skill(skill, 5, stacks, 12, random.Random(0), {}),
            [TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN],
        )

    def test_specific_target_rows_lock_damage_packets_to_target_class(self):
        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Wayne")
                     if row.source == SkillSource.SKILL_2)
        skill = _make_hero_skill("Wayne", SkillSource.SKILL_2, rows,
                                 "attacker", "captain", TroopType.MARKSMAN, 0)
        self.assertEqual(_skill_trigger_unit(skill), TriggerUnit.STRIKES)
        astat = {A: 100.0, D: 100.0, L: 100.0, H: 100.0}
        own = {troop: TypeStack(troop, 12, 100_000, 100_000, dict(astat), 100)
               for troop in TroopType}
        enemy = {troop: TypeStack(troop, 12, 100_000, 100_000, dict(astat), 100)
                 for troop in TroopType}
        mods = pvp_turn_engine._Mods()
        params = dict(pvp_turn_engine.BEST_PARAMS)
        params.update({"K_skill": 1.0, "rate": 1.0})
        packets = pvp_turn_engine._skill_packets(
            skill, [TroopType.MARKSMAN], own, enemy, mods, params,
            1.0, 1.0, 1.0, 1.0)
        self.assertEqual({pkt.target_types for pkt in packets},
                         {(TroopType.LANCER,), (TroopType.MARKSMAN,)})
        self.assertTrue(all(pkt.target_mode == "backline" for pkt in packets))
        casualties, _kills = apply_packets(packets, enemy)
        self.assertEqual(casualties[TroopType.INFANTRY], 0.0)
        self.assertGreater(casualties[TroopType.LANCER], 0.0)
        self.assertGreater(casualties[TroopType.MARKSMAN], 0.0)

    def test_t1_troop_damage_passives_are_target_class_scoped(self):
        astat = {A: 100.0, D: 100.0, L: 100.0, H: 100.0}
        params = dict(pvp_turn_engine.BEST_PARAMS)
        params.update({"mod_gamma": 1.0, "stat_floor": 0.0})

        cases = [
            ("Master Brawler", TroopType.INFANTRY, TroopType.LANCER,
             TroopType.MARKSMAN),
            ("Charge", TroopType.LANCER, TroopType.MARKSMAN,
             TroopType.INFANTRY),
            ("Ranged Strike", TroopType.MARKSMAN, TroopType.INFANTRY,
             TroopType.LANCER),
        ]
        for skill_name, source, target, non_target in cases:
            with self.subTest(skill=skill_name):
                skill = _make_troop_skill(_troop_skill(skill_name), "attacker", 0)
                mods = pvp_turn_engine._passive_mods([skill], {}, {})
                self.assertNotIn(("attacker", source), mods.normal_dd)
                self.assertAlmostEqual(
                    mods.normal_dd_target[("attacker", source, target)],
                    0.10,
                )

                src = TypeStack(source, 1, 100.0, 100.0, dict(astat), 100.0)
                target_stack = TypeStack(target, 1, 100.0, 100.0,
                                         dict(astat), 100.0)
                other_stack = TypeStack(non_target, 1, 100.0, 100.0,
                                        dict(astat), 100.0)
                base_target = pvp_turn_engine._damage_for(
                    src, target_stack, src, "attacker", "defender",
                    pvp_turn_engine._Mods(), params, 1.0)
                buffed_target = pvp_turn_engine._damage_for(
                    src, target_stack, src, "attacker", "defender",
                    mods, params, 1.0)
                base_other = pvp_turn_engine._damage_for(
                    src, other_stack, src, "attacker", "defender",
                    pvp_turn_engine._Mods(), params, 1.0)
                buffed_other = pvp_turn_engine._damage_for(
                    src, other_stack, src, "attacker", "defender",
                    mods, params, 1.0)

                self.assertAlmostEqual(buffed_target / base_target, 1.10)
                self.assertAlmostEqual(buffed_other / base_other, 1.0)

    def test_all_troop_attack_chance_rolls_independently_per_attack(self):
        class SeqRng:
            def __init__(self, values):
                self.values = iter(values)

            def random(self):
                return next(self.values)

        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Wayne")
                     if row.source == SkillSource.SKILL_3)
        skill = _make_hero_skill("Wayne", SkillSource.SKILL_3, rows,
                                 "attacker", "captain", TroopType.MARKSMAN, 0)
        stacks = {troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100)
                  for troop in TroopType}
        self.assertEqual(len(_trigger_count_for_skill(
            skill, 1, stacks, 0, SeqRng([0.1, 0.9, 0.1]), {})), 2)
        self.assertEqual(len(_trigger_count_for_skill(
            skill, 1, stacks, 0, SeqRng([0.9, 0.9, 0.9]), {})), 0)
        self.assertEqual(len(_trigger_count_for_skill(
            skill, 1, stacks, 0, SeqRng([0.1, 0.1, 0.1]), {})), 3)

    def test_renee_companion_skills_do_not_self_trigger(self):
        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Renee")
                     if row.source == SkillSource.SKILL_2)
        skill = _make_hero_skill("Renee", SkillSource.SKILL_2, rows,
                                 "attacker", "captain", TroopType.LANCER, 0)
        stacks = {troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100)
                  for troop in TroopType}
        self.assertEqual(_trigger_count_for_skill(
            skill, 1, stacks, 0, random.Random(0), {}), [])

    def test_widgets_apply_as_selected_passive_stats(self):
        scouted = construct.build(
            Matchup(_side("rally"), _side("garrison")),
            apply_legacy_skills=False,
        )
        self.assertEqual(
            catalog_classification_report(scouted)["widgets"],
            0,
        )
        final_rally = _side("rally", widgets_in_panel=False)
        final_garrison = _side("garrison", widgets_in_panel=False)
        final_rally.panel_is_final = True
        final_garrison.panel_is_final = True
        final_panel = construct.build(
            Matchup(final_rally, final_garrison),
            apply_legacy_skills=False,
        )
        self.assertEqual(
            catalog_classification_report(final_panel)["widgets"],
            0,
        )

        book = load_skill_book()
        widget_rows = tuple(row for row in book.for_hero("Vulcanus")
                            if row.source == SkillSource.WIDGET)
        widget = _make_hero_skill("Vulcanus", SkillSource.WIDGET, widget_rows,
                                  "attacker", "captain", TroopType.MARKSMAN, 0)
        pvp_turn_engine._init_passive_triggers([widget])
        widget_mods = pvp_turn_engine._passive_mods([widget], {}, {})
        # widget rows form the SPECIAL pile (GAME_RULES s.6t), not the skill pile
        self.assertGreater(
            widget_mods.special_stat.get(("attacker", TroopType.MARKSMAN, StatType.ATTACK), 0.0),
            0.0,
        )
        self.assertEqual(widget_mods.skill_stat, {})

        con = construct.build(Matchup(
            _side("rally", widgets_in_panel=False),
            _side("garrison", widgets_in_panel=False),
        ), apply_legacy_skills=False)
        skills = skill_defs_from_matchup(con, {"engine": "turn"})
        pvp_turn_engine._init_passive_triggers(skills)
        mods = pvp_turn_engine._passive_mods(skills, {}, {})
        self.assertGreater(
            mods.stat_increment("attacker", TroopType.MARKSMAN, StatType.ATTACK),
            0.0,
        )
        row = next(row for row in pvp_turn_engine.skill_telemetry(skills)["attacker"]["heroes"]
                   if row["hero"] == "Vulcanus" and row["role"] == "captain")
        widget = next(skill for skill in row["skills"] if skill["slot"] == "widget")
        self.assertEqual(widget["triggers"], 1)

    def test_non_final_panel_turn_engine_applies_passive_hero_stat_skills(self):
        own = _side("rally", leads={"Infantry": "", "Lancer": "", "Marksman": ""},
                    joiners=["Gatot"], widgets_in_panel=True)
        enemy = _side("garrison", leads={"Infantry": "", "Lancer": "", "Marksman": ""},
                      joiners=[], widgets_in_panel=True)
        low_quality = {
            cls: ClassQuality(tier=6, fc=0, t12_stack=0)
            for cls in ("Infantry", "Lancer", "Marksman")
        }
        own.quality = low_quality
        enemy.quality = low_quality
        own.panel_is_final = False
        enemy.panel_is_final = False
        con = construct.build(Matchup(own, enemy), apply_legacy_skills=False)
        skills = skill_defs_from_matchup(con, {"engine": "turn"})
        mods = pvp_turn_engine._passive_mods(
            skills,
            {u.troop: pvp_turn_engine.TypeStack(u.troop, u.tier, u.n, u.n,
                                                dict(u.astat), u.base_atk)
             for u in con.attacker_units},
            {u.troop: pvp_turn_engine.TypeStack(u.troop, u.tier, u.n, u.n,
                                                dict(u.astat), u.base_atk)
             for u in con.defender_units},
        )
        own_no_joiner = _side(
            "rally",
            leads={"Infantry": "", "Lancer": "", "Marksman": ""},
            joiners=[],
            widgets_in_panel=True,
        )
        own_no_joiner.panel_is_final = True
        own_no_joiner.quality = low_quality
        base_con = construct.build(Matchup(own_no_joiner, enemy),
                                   apply_legacy_skills=False)
        base_skills = skill_defs_from_matchup(base_con, {"engine": "turn"})
        base_mods = pvp_turn_engine._passive_mods(
            base_skills,
            {u.troop: pvp_turn_engine.TypeStack(u.troop, u.tier, u.n, u.n,
                                                dict(u.astat), u.base_atk)
             for u in base_con.attacker_units},
            {u.troop: pvp_turn_engine.TypeStack(u.troop, u.tier, u.n, u.n,
                                                dict(u.astat), u.base_atk)
             for u in base_con.defender_units},
        )
        # (the stat now lives in three piles; stat_increment is their composed value)
        self.assertAlmostEqual(
            mods.stat_increment("attacker", TroopType.INFANTRY, StatType.DEFENSE),
            (1.0 + base_mods.stat_increment("attacker", TroopType.INFANTRY, StatType.DEFENSE))
            * 1.30 - 1.0,
        )

    def test_final_panel_turn_engine_applies_captain_stat_rows_and_enemy_cuts(self):
        # REWRITTEN 2026-10-02 (was: ..._suppresses_own_static_stat_rows_only).
        # A final panel carries no hero skill (GAME_RULES s.6g / s.6t), so a
        # captain's Friend stat row (Karol S3: own Lancer Attack +15 %) is applied
        # like a joiner's, in the SKILL pile; enemy cuts (Vulcanus S1, -20 % Attack
        # on the other side) go into the CUT DIVISOR (2026-10-02: they used to
        # compose as a product in the old accumulator, `mods.stat`).
        # joiners=[""] -> genuinely NO joiners: the helper's `joiners or [...]`
        # default silently adds four, which would mask that this test is
        # captain-only.
        own = _side(
            "rally",
            leads={"Infantry": "Gisela", "Lancer": "", "Marksman": ""},
            joiners=[""],
            widgets_in_panel=True,
        )
        enemy = _side(
            "garrison",
            leads={"Infantry": "", "Lancer": "Karol", "Marksman": "Vulcanus"},
            joiners=[""],
            widgets_in_panel=True,
        )
        own.panel_is_final = True
        enemy.panel_is_final = True
        con = construct.build(Matchup(own, enemy), apply_legacy_skills=False)
        skills = skill_defs_from_matchup(con, {"engine": "turn"})
        stacks = {
            troop: TypeStack(troop, 12, 100_000, 100_000,
                             {A: 100.0, D: 100.0, L: 100.0, H: 100.0}, 100.0)
            for troop in TroopType
        }
        mods = pvp_turn_engine._passive_mods(skills, stacks, stacks)

        self.assertAlmostEqual(
            mods.skill_stat[("defender", TroopType.LANCER, StatType.ATTACK)], 0.15)
        self.assertNotIn(("defender", TroopType.LANCER, StatType.ATTACK), mods.cut_stat)
        self.assertAlmostEqual(
            mods.cut_stat[("attacker", TroopType.INFANTRY, StatType.ATTACK)],
            0.20,
        )
        self.assertAlmostEqual(
            mods.stat_increment("attacker", TroopType.INFANTRY, StatType.ATTACK),
            1.0 / 1.20 - 1.0,
        )

    def test_final_panel_does_not_suppress_joiner_stat_rows(self):
        # A joiner is ANOTHER player's hero: its stat skills are never inside
        # this side's scouted/final panel, so they must apply at battle time.
        # Gatot SK1 = +30% own Infantry Defense (pure stat row).
        own = _side(
            "rally",
            leads={"Infantry": "Gisela", "Lancer": "", "Marksman": ""},
            joiners=["Gatot"],
            widgets_in_panel=True,
        )
        enemy = _side(
            "garrison",
            leads={"Infantry": "", "Lancer": "Karol", "Marksman": "Vulcanus"},
            joiners=[""],
            widgets_in_panel=True,
        )
        own.panel_is_final = True
        enemy.panel_is_final = True
        con = construct.build(Matchup(own, enemy), apply_legacy_skills=False)
        skills = skill_defs_from_matchup(con, {"engine": "turn"})
        joiner_defs = [s for s in skills if s.role == "joiner"]
        self.assertEqual([s.owner for s in joiner_defs], ["Gatot"])
        stacks = {
            troop: TypeStack(troop, 12, 100_000, 100_000,
                             {A: 100.0, D: 100.0, L: 100.0, H: 100.0}, 100.0)
            for troop in TroopType
        }
        mods = pvp_turn_engine._passive_mods(skills, stacks, stacks)
        self.assertGreater(
            mods.skill_stat.get(("attacker", TroopType.INFANTRY, StatType.DEFENSE), 0.0),
            0.0)

    def test_duplicate_joiners_stack(self):
        # GUARDRAIL: duplicate joiners STACK - N copies of a hero fire N Skill-1s,
        # they do NOT dedupe to one (WoS game-authoritative, Martin 2026-07-09).
        # This is the REVERSE of the retired test_duplicate_joiners_apply_once;
        # if it fails because a `seen_joiners`/`seen` dedup was re-added, remove
        # that dedup - do not weaken this test. See ENGINE_HANDOFF_joiner_stacking.md.
        for joiners, expected in ((["Nora"], 1), (["Nora"] * 4, 4),
                                  (["Nora", "Gatot", "Nora"], 3)):
            own = _side(
                "rally",
                leads={"Infantry": "Gisela", "Lancer": "", "Marksman": ""},
                joiners=joiners,
                widgets_in_panel=True,
            )
            enemy = _side(
                "garrison",
                leads={"Infantry": "", "Lancer": "Karol", "Marksman": "Vulcanus"},
                joiners=[""],
                widgets_in_panel=True,
            )
            own.panel_is_final = True
            enemy.panel_is_final = True
            con = construct.build(Matchup(own, enemy), apply_legacy_skills=False)
            skills = skill_defs_from_matchup(con, {"engine": "turn"})
            names = [s.owner for s in skills if s.role == "joiner"]
            self.assertEqual(len(names), expected, joiners)   # every copy applies - no dedup
        # magnitude: 4x a stat joiner shifts the joiner-aware strength fold
        # materially more than 1x (stacks, not collapses to one).
        from wos_sim.predictor import winprob

        def ratio(nj):
            o = _side("rally", leads={"Infantry": "Gisela", "Lancer": "", "Marksman": ""},
                      joiners=(["Gatot"] * nj), widgets_in_panel=True)
            e = _side("garrison", leads={"Infantry": "", "Lancer": "Karol", "Marksman": "Vulcanus"},
                      joiners=[""], widgets_in_panel=True)
            o.panel_is_final = True
            e.panel_is_final = True
            return winprob.effective_ratio(construct.build(Matchup(o, e), apply_legacy_skills=False))

        self.assertGreater(ratio(4), ratio(1) + 0.03, "4x joiner must stack well beyond 1x")

    def test_qa_named_static_stat_skills_emit_turn_engine_mods(self):
        book = load_skill_book()
        stacks = {
            troop: TypeStack(troop, 12, 100_000, 100_000,
                             {A: 100.0, D: 100.0, L: 100.0, H: 100.0}, 100.0)
            for troop in TroopType
        }
        cases = [
            ("Seo-yoon", SkillSource.SKILL_1, "attacker", TroopType.INFANTRY, StatType.ATTACK, 0.25),
            ("Elif", SkillSource.SKILL_1, "defender", TroopType.INFANTRY, StatType.ATTACK, 1.0 / 1.25 - 1.0),
            ("Elif", SkillSource.SKILL_2, "attacker", TroopType.LANCER, StatType.ATTACK, 0.15),
            ("Elif", SkillSource.SKILL_2, "attacker", TroopType.MARKSMAN, StatType.DEFENSE, 0.10),
            ("Cara", SkillSource.SKILL_1, "defender", TroopType.MARKSMAN, StatType.LETHALITY, 1.0 / 1.20 - 1.0),
            ("Cara", SkillSource.SKILL_2, "attacker", TroopType.LANCER, StatType.ATTACK, 0.30),
            ("Jeronimo", SkillSource.SKILL_2, "attacker", TroopType.MARKSMAN, StatType.ATTACK, 0.25),
        ]
        for hero, source, side, troop, stat, expected in cases:
            with self.subTest(hero=hero, source=source.value, troop=troop.value, stat=stat.value):
                rows = tuple(row for row in book.for_hero(hero) if row.source == source)
                skill = _make_hero_skill(hero, source, rows, "attacker",
                                         "captain", troop, 0)
                mods = pvp_turn_engine._passive_mods([skill], stacks, stacks)
                # one row: a positive row's composed increment is its amount (skill
                # pile); a cut of x divides the stat by 1 + x, so its increment is
                # 1/(1 + x) - 1 (2026-10-02: it used to be -x, a product slot, then
                # squeezed by mod_gamma and floored)
                self.assertAlmostEqual(mods.stat_increment(side, troop, stat), expected)

    def test_static_hero_stat_skills_add_in_one_pile(self):
        # REWRITTEN 2026-10-02 (was: ..._stack_multiplicatively, 1.25 x 1.15 x 1.25).
        # Several heroes' increases on ONE stat ADD inside one skill pile that then
        # multiplies the panel (Health ladder H01-H11, GAME_RULES.md s.6t).
        book = load_skill_book()
        stacks = {
            troop: TypeStack(troop, 12, 100_000, 100_000,
                             {A: 100.0, D: 100.0, L: 100.0, H: 100.0}, 100.0)
            for troop in TroopType
        }
        skills = []
        for hero, source in (
            ("Seo-yoon", SkillSource.SKILL_1),
            ("Gregory", SkillSource.SKILL_1),
            ("Jeronimo", SkillSource.SKILL_2),
        ):
            rows = tuple(row for row in book.for_hero(hero) if row.source == source)
            skills.append(_make_hero_skill(hero, source, rows, "attacker",
                                           "captain", TroopType.INFANTRY, len(skills)))
        mods = pvp_turn_engine._passive_mods(skills, stacks, stacks)
        factor = 1.0 + mods.stat_increment("attacker", TroopType.INFANTRY, StatType.ATTACK)
        self.assertAlmostEqual(factor, 1.0 + 0.25 + 0.15 + 0.25)       # not 1.25 * 1.15 * 1.25
        self.assertAlmostEqual(
            mods.skill_stat[("attacker", TroopType.INFANTRY, StatType.ATTACK)], 0.65)

    def test_all_troop_attack_chance_modifiers_roll_per_attack(self):
        class SeqRng:
            def __init__(self, values):
                self.values = iter(values)

            def random(self):
                return next(self.values)

        book = load_skill_book()
        stacks = {troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100)
                  for troop in TroopType}
        cases = [
            ("Alonso", SkillSource.SKILL_2, TroopType.MARKSMAN),
            ("Greg", SkillSource.SKILL_2, TroopType.INFANTRY),
            ("Rufus", SkillSource.SKILL_3, TroopType.MARKSMAN),
        ]
        for hero, source, troop in cases:
            with self.subTest(hero=hero, source=source.value):
                rows = tuple(row for row in book.for_hero(hero) if row.source == source)
                skill = _make_hero_skill(hero, source, rows, "attacker",
                                         "captain", troop, 0)
                self.assertEqual(len(_trigger_count_for_skill(
                    skill, 1, stacks, 0, SeqRng([0.1, 0.9, 0.1]), {})), 2)
                self.assertEqual(len(_trigger_count_for_skill(
                    skill, 1, stacks, 0, SeqRng([0.9, 0.9, 0.9]), {})), 0)
                self.assertEqual(len(_trigger_count_for_skill(
                    skill, 1, stacks, 0, SeqRng([0.1, 0.1, 0.1]), {})), 3)

    def test_all_troop_effect_receivers_do_not_imply_all_troop_triggers(self):
        class SeqRng:
            def __init__(self, values):
                self.values = iter(values)

            def random(self):
                return next(self.values)

        book = load_skill_book()
        stacks = {troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100)
                  for troop in TroopType}
        cases = [
            ("Gisela", SkillSource.SKILL_2, TroopType.INFANTRY),
            ("Gisela", SkillSource.SKILL_3, TroopType.INFANTRY),
            ("Hector", SkillSource.SKILL_1, TroopType.INFANTRY),
            ("Philly", SkillSource.SKILL_3, TroopType.LANCER),
            ("Molly", SkillSource.SKILL_1, TroopType.INFANTRY),
        ]
        for hero, source, troop in cases:
            with self.subTest(hero=hero, source=source.value):
                rows = tuple(row for row in book.for_hero(hero) if row.source == source)
                skill = _make_hero_skill(hero, source, rows, "attacker",
                                         "captain", troop, 0)
                self.assertEqual(
                    _trigger_count_for_skill(skill, 1, stacks, 0, SeqRng([0.1]), {}),
                    [troop],
                )
                self.assertEqual(
                    _trigger_count_for_skill(skill, 1, stacks, 0, SeqRng([0.9]), {}),
                    [],
                )

    def test_same_skill_duration_reproc_refreshes_instead_of_stacking(self):
        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Greg")
                     if row.source == SkillSource.SKILL_2)
        skill = _make_hero_skill("Greg", SkillSource.SKILL_2, rows,
                                 "attacker", "captain", TroopType.INFANTRY, 0)
        stacks = {troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100)
                  for troop in TroopType}
        active = []
        pvp_turn_engine._add_active_effect(
            active, pvp_turn_engine._ActiveEffect(skill, 1, 2))
        pvp_turn_engine._add_active_effect(
            active, pvp_turn_engine._ActiveEffect(skill, 2, 3))
        self.assertEqual(len(active), 1)
        self.assertEqual(active[0].expires_after, 3)
        mods = pvp_turn_engine._build_mods(
            pvp_turn_engine._Mods(), active, 2, stacks, stacks)
        self.assertAlmostEqual(
            mods.normal_dd[("defender", TroopType.INFANTRY)],
            -0.50,
        )
        # The refreshed window must stay live on the turn AFTER the re-proc
        # (turn 3 here): a refresh re-anchors the row durations, it does not
        # keep the first firing's clock (refresh-window fix, 2026-09-28).
        mods3 = pvp_turn_engine._build_mods(
            pvp_turn_engine._Mods(), active, 3, stacks, stacks)
        self.assertAlmostEqual(
            mods3.normal_dd[("defender", TroopType.INFANTRY)],
            -0.50,
        )
        self.assertEqual(active[0].starts_at, 2)

    def test_add_active_effect_dedup_guard_still_holds_under_multiplicative(self):
        """Regression guard for the multiplicative-composition default
        (2026-09-16): _add_active_effect must still merge same-source_id
        effects into at most one live instance per non-whitelisted skill
        (Greg S1 here) when the same proc re-fires on consecutive turns, and
        must still let Lynn S3 (the one skill _skill_allows_self_stacking
        whitelists) accumulate more than one live instance. Under
        multiplicative composition a dedup regression would compound buffs
        hard (prod(1+x_i) over N "concurrent" copies instead of 1), so this
        guard matters more now than it did under legacy's gamma-compressed
        sum."""
        # Each add's window overlaps the next (expires_after = turn + 2) so a
        # non-deduped skill would have MULTIPLE instances simultaneously live
        # at turn 3 -- a same-turn expiry (e.g. (1,1),(2,2),(3,3)) would make
        # every instance individually "not live" past its own turn and hide
        # a missing self-stacking allowance behind an unrelated short-duration
        # artifact, so the window must outlive the gap between adds.
        book = load_skill_book()
        greg_rows = tuple(row for row in book.for_hero("Greg")
                          if row.source == SkillSource.SKILL_1)
        greg = _make_hero_skill("Greg", SkillSource.SKILL_1, greg_rows,
                                "attacker", "captain", TroopType.INFANTRY, 0)
        active_greg = []
        for turn in (1, 2, 3):
            pvp_turn_engine._add_active_effect(
                active_greg, pvp_turn_engine._ActiveEffect(greg, turn, turn + 2))
        live_at_turn_3 = [e for e in active_greg
                          if e.starts_at <= 3 <= e.expires_after]
        self.assertEqual(
            len(live_at_turn_3), 1,
            "non-whitelisted skill (Greg S1) must dedup to one live "
            "same-source_id instance per turn",
        )

        lynn_rows = tuple(row for row in book.for_hero("Lynn")
                          if row.source == SkillSource.SKILL_3)
        lynn = _make_hero_skill("Lynn", SkillSource.SKILL_3, lynn_rows,
                                "attacker", "captain", TroopType.INFANTRY, 0)
        active_lynn = []
        for turn in (1, 2, 3):
            pvp_turn_engine._add_active_effect(
                active_lynn, pvp_turn_engine._ActiveEffect(lynn, turn, turn + 2))
        live_at_turn_3_lynn = [e for e in active_lynn
                               if e.starts_at <= 3 <= e.expires_after]
        self.assertGreater(
            len(live_at_turn_3_lynn), 1,
            "Lynn S3 is whitelisted via _skill_allows_self_stacking and must "
            "be allowed to accumulate more than one live instance",
        )

    def test_damage_modifier_view_is_floored_at_zero_multiplier(self):
        stack = TypeStack(TroopType.INFANTRY, 12, 100_000, 100_000,
                          {A: 100.0, D: 100.0, L: 100.0, H: 100.0}, 100.0)
        mods = pvp_turn_engine._Mods()
        mods.add_dd("attacker", TroopType.INFANTRY, -1.5)
        view = pvp_turn_engine._stack_view(stack, "attacker", mods)
        self.assertEqual(view.dd, -1.0)

    def test_lynn_skill_1_is_one_shared_damage_dealt_buff_not_damage_packets(self):
        class SeqRng:
            def __init__(self, values):
                self.values = iter(values)

            def random(self):
                return next(self.values)

        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Lynn")
                     if row.source == SkillSource.SKILL_1)
        skill = _make_hero_skill("Lynn", SkillSource.SKILL_1, rows,
                                 "attacker", "captain", TroopType.MARKSMAN, 0)
        stacks = {troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100)
                  for troop in TroopType}
        self.assertFalse(skill.deals_damage)
        self.assertEqual(
            _trigger_count_for_skill(skill, 1, stacks, 0, SeqRng([0.1]), {}),
            [TroopType.MARKSMAN],
        )
        active = [pvp_turn_engine._ActiveEffect(skill, 1, 1)]
        mods = pvp_turn_engine._build_mods(
            pvp_turn_engine._Mods(), active, 1, stacks, stacks)
        self.assertAlmostEqual(
            mods.normal_dd[("attacker", TroopType.INFANTRY)],
            0.50,
        )

    def test_next_attack_damage_taken_rows_are_routed_to_packets(self):
        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Blanchette")
                     if row.source == SkillSource.SKILL_3)
        skill = _make_hero_skill("Blanchette", SkillSource.SKILL_3, rows,
                                 "attacker", "captain", TroopType.MARKSMAN, 0)
        astat = {A: 100.0, D: 100.0, L: 100.0, H: 100.0}
        own = {troop: TypeStack(troop, 12, 100_000, 100_000, dict(astat), 100)
               for troop in TroopType}
        enemy = {troop: TypeStack(troop, 12, 100_000, 100_000, dict(astat), 100)
                 for troop in TroopType}
        packets = pvp_turn_engine._skill_packets(
            skill, [TroopType.MARKSMAN], own, enemy, pvp_turn_engine._Mods(),
            dict(pvp_turn_engine.BEST_PARAMS), 1.0, 1.0, 1.0, 1.0)
        self.assertEqual(
            {pkt.target_types for pkt in packets},
            {(TroopType.LANCER,), (TroopType.MARKSMAN,)},
        )
        self.assertTrue(all(pkt.magnitude > 0 for pkt in packets))

    def test_non_target_next_attack_dt_rows_fold_into_direct_packets(self):
        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Gwen")
                     if row.source == SkillSource.SKILL_2)
        no_dt_rows = tuple(row for row in rows
                           if not pvp_turn_engine._is_next_attack_dt_row(row))
        skill = _make_hero_skill("Gwen", SkillSource.SKILL_2, rows,
                                 "attacker", "captain", TroopType.LANCER, 0)
        no_dt_skill = _make_hero_skill("Gwen", SkillSource.SKILL_2, no_dt_rows,
                                       "attacker", "captain", TroopType.LANCER, 0)
        astat = {A: 100.0, D: 100.0, L: 100.0, H: 100.0}
        own = {troop: TypeStack(troop, 12, 100_000, 100_000, dict(astat), 100)
               for troop in TroopType}
        enemy = {troop: TypeStack(troop, 12, 100_000, 100_000, dict(astat), 100)
                 for troop in TroopType}
        params = dict(pvp_turn_engine.BEST_PARAMS)
        with_dt = pvp_turn_engine._skill_packets(
            skill, [TroopType.INFANTRY], own, enemy, pvp_turn_engine._Mods(),
            params, 1.0, 1.0, 1.0, 1.0)
        without_dt = pvp_turn_engine._skill_packets(
            no_dt_skill, [TroopType.INFANTRY], own, enemy, pvp_turn_engine._Mods(),
            params, 1.0, 1.0, 1.0, 1.0)
        self.assertAlmostEqual(
            sum(pkt.magnitude for pkt in with_dt)
            / sum(pkt.magnitude for pkt in without_dt),
            1.15,
        )

    def test_target_text_rows_are_normalized_to_target_receiver(self):
        book = load_skill_book()
        cases = [
            ("Rufus", SkillSource.SKILL_2),
            ("Mia", SkillSource.SKILL_1),
            ("Dominic", SkillSource.SKILL_2),
        ]
        for hero, source in cases:
            with self.subTest(hero=hero, source=source.value):
                rows = tuple(row for row in book.for_hero(hero) if row.source == source)
                target_rows = [
                    row for row in rows
                    if row.attribute == SkillAttribute.DAMAGE_TAKEN
                    and row.side == AffectingSide.FOE
                    and row.amount_per_proc != 0
                ]
                self.assertEqual(len(target_rows), 1)
                self.assertEqual(target_rows[0].receiver, EffectReceiver.TARGET)

    def test_hector_skill_3_is_discrete_damage_proc_not_passive_ev(self):
        class SeqRng:
            def __init__(self, values):
                self.values = iter(values)

            def random(self):
                return next(self.values)

        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Hector")
                     if row.source == SkillSource.SKILL_3)
        skill = _make_hero_skill("Hector", SkillSource.SKILL_3, rows,
                                 "attacker", "captain", TroopType.INFANTRY, 0)
        stacks = {troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100)
                  for troop in TroopType}
        self.assertFalse(skill.is_passive)
        self.assertTrue(skill.deals_damage)
        self.assertEqual(len(_trigger_count_for_skill(
            skill, 1, stacks, 0, SeqRng([0.1, 0.9, 0.1]), {})), 2)

    def test_raw_widget_rows_are_filtered_by_battle_context(self):
        def widget_slots(role, hero):
            side = SideProfile(
                role=role,
                troops_total=1000,
                panel=_panel(),
                formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
                lead_heroes={"Infantry": hero},
                widgets_in_panel=False,
            )
            foe = SideProfile(
                role="garrison" if role == "rally" else "rally",
                troops_total=1000,
                panel=_panel(),
                formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
                widgets_in_panel=False,
            )
            con = construct.build(Matchup(side, foe), apply_legacy_skills=False)
            return [skill for skill in skill_defs_from_matchup(con, {"engine": "turn"})
                    if skill.owner == hero and skill.slot == "widget"]

        self.assertEqual(widget_slots("rally", "Elif"), [])
        self.assertEqual(len(widget_slots("garrison", "Elif")), 1)
        self.assertEqual(len(widget_slots("rally", "Vulcanus")), 1)
        self.assertEqual(widget_slots("garrison", "Vulcanus"), [])

    def test_next_attack_duration_rows_are_not_whole_turn_mods(self):
        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Vulcanus")
                     if row.source == SkillSource.SKILL_2)
        skill = _make_hero_skill("Vulcanus", SkillSource.SKILL_2, rows,
                                 "attacker", "captain", TroopType.MARKSMAN, 0)
        active = [pvp_turn_engine._ActiveEffect(skill, 1, 1)]
        mods = pvp_turn_engine._build_mods(
            pvp_turn_engine._Mods(), active, 1, {}, {})
        self.assertEqual(mods.skill_dt, {})

        astat = {A: 100.0, D: 100.0, L: 100.0, H: 100.0}
        own = {troop: TypeStack(troop, 12, 100_000, 100_000, dict(astat), 100)
               for troop in TroopType}
        enemy = {troop: TypeStack(troop, 12, 100_000, 100_000, dict(astat), 100)
                 for troop in TroopType}
        params = dict(pvp_turn_engine.BEST_PARAMS)
        with_target = pvp_turn_engine._skill_packets(
            skill, [TroopType.MARKSMAN], own, enemy, pvp_turn_engine._Mods(),
            params, 1.0, 1.0, 1.0, 1.0)[0].magnitude
        no_target_rows = tuple(row for row in rows if row.receiver != EffectReceiver.TARGET)
        no_target_skill = _make_hero_skill(
            "Vulcanus", SkillSource.SKILL_2, no_target_rows,
            "attacker", "captain", TroopType.MARKSMAN, 0)
        without_target = pvp_turn_engine._skill_packets(
            no_target_skill, [TroopType.MARKSMAN], own, enemy,
            pvp_turn_engine._Mods(), params, 1.0, 1.0, 1.0, 1.0)[0].magnitude
        self.assertAlmostEqual(with_target / without_target, 1.15, places=6)

    def test_captain_skill_can_trigger_when_slot_troop_is_absent(self):
        rows = tuple(row for row in load_skill_book().for_hero("Vulcanus")
                     if row.source == SkillSource.SKILL_3)
        skill = _make_hero_skill("Vulcanus", SkillSource.SKILL_3, rows,
                                 "defender", "captain", TroopType.MARKSMAN, 0)
        astat = {A: 100.0, D: 100.0, L: 100.0, H: 100.0}
        stacks = {
            TroopType.INFANTRY: TypeStack(
                TroopType.INFANTRY, 6, 200, 200, dict(astat), 100),
        }
        # Vulcanus S3 fires first at turn 3 (end of its first 3-turn cycle, 2026-09-30)
        triggers = _trigger_count_for_skill(
            skill, 3, stacks, 0, random.Random(0), {})
        self.assertTrue(triggers)


class TestPacketConservation(unittest.TestCase):
    def test_skill_packet_kills_are_real_casualties(self):
        skill = SkillDef("Test Burst", "attacker", "skill_1", "captain",
                         TroopType.INFANTRY, source_id="skill:test",
                         deals_damage=True)
        stacks = {
            TroopType.INFANTRY: TypeStack(TroopType.INFANTRY, 11, 100, 100, {}, 1),
            TroopType.LANCER: TypeStack(TroopType.LANCER, 11, 100, 100, {}, 1),
            TroopType.MARKSMAN: TypeStack(TroopType.MARKSMAN, 11, 100, 100, {}, 1),
        }
        casualties, by_source = apply_packets([
            DamagePacket("auto", "attacker", 120),
            DamagePacket(skill, "attacker", 60),
        ], stacks)
        self.assertEqual(casualties[TroopType.INFANTRY], 100)
        self.assertEqual(casualties[TroopType.LANCER], 80)
        self.assertEqual(by_source["auto"], 120)
        self.assertEqual(by_source["skill:test"], 60)
        self.assertEqual(skill.kills, 60)


class TestTroopSkillRuntime(unittest.TestCase):
    def test_no_proc_crystal_lance_does_not_leak_passive_damage(self):
        attacker = [_unit(TroopType.LANCER)]
        defender = [_silent(TroopType.INFANTRY)]
        params = {"rate": 20.0, "crystal_lance_proc": 0.0}
        base = simulate_turns(attacker, defender, [], params=params,
                              rng=random.Random(1), max_turns=1)
        lance = _make_troop_skill(_troop_skill("Crystal Lance II"), "attacker", 0)
        with_skill = simulate_turns(attacker, defender, [lance], params=params,
                                    rng=random.Random(1), max_turns=1)
        self.assertAlmostEqual(
            base.d_incap[TroopType.INFANTRY],
            with_skill.d_incap[TroopType.INFANTRY],
            places=6,
        )
        self.assertEqual(lance.triggers, 0)
        self.assertEqual(lance.kills, 0)

    def test_ambush_proc_zero_suppresses_ambusher(self):
        attacker = [_unit(TroopType.LANCER)]
        defender = [
            _silent(TroopType.INFANTRY, n=1_000_000),
            _silent(TroopType.MARKSMAN, n=100_000),
        ]
        ambusher = _make_troop_skill(_troop_skill("Ambusher"), "attacker", 0)
        off = simulate_turns(attacker, defender, [ambusher],
                             params={"rate": 100.0, "ambush_proc": 0.0},
                             rng=random.Random(2), max_turns=1)
        self.assertEqual(ambusher.triggers, 0)
        self.assertEqual(off.d_incap[TroopType.MARKSMAN], 0)

        ambusher = _make_troop_skill(_troop_skill("Ambusher"), "attacker", 0)
        on = simulate_turns(attacker, defender, [ambusher],
                            params={"rate": 100.0, "ambush_proc": 1.0},
                            rng=random.Random(2), max_turns=1)
        self.assertEqual(ambusher.triggers, 1)
        self.assertGreater(on.d_incap[TroopType.MARKSMAN], 0)

    def test_volley_records_second_attack_and_rerolls_marksman_procs(self):
        attacker = [_unit(TroopType.MARKSMAN)]
        defender = [_silent(TroopType.INFANTRY, n=1_000_000)]
        volley = _make_troop_skill(_troop_skill("Volley"), "attacker", 0)
        gunpowder = _make_troop_skill(_troop_skill("Crystal Gunpowder II"),
                                      "attacker", 1)
        res = simulate_turns(
            attacker, defender, [volley, gunpowder],
            params={
                "rate": 10.0,
                "volley_proc": 1.0,
                "crystal_gunpowder_proc": 1.0,
            },
            rng=random.Random(3),
            max_turns=1,
        )
        self.assertEqual(volley.triggers, 1)
        self.assertEqual(gunpowder.triggers, 2)
        self.assertEqual(
            res.turn_log[0].attack_events["attacker"][TroopType.MARKSMAN],
            2,
        )


class TestHeroSkillRuntime(unittest.TestCase):
    def test_vulcanus_skill2_uses_direct_damage_cadence(self):
        rows = tuple(e for e in load_skill_book().for_hero("Vulcanus")
                     if e.source == SkillSource.SKILL_2)
        skill = _make_hero_skill("Vulcanus", SkillSource.SKILL_2, rows, "attacker",
                                 "captain", TroopType.MARKSMAN, 0)
        self.assertEqual(_skill_frequency(skill), 5.0)
        self.assertEqual(_skill_trigger_unit(skill), TriggerUnit.STRIKES)

    def test_skill_damage_taken_category_does_not_amplify_base_attacks(self):
        rows = tuple(e for e in load_skill_book().for_hero("Vulcanus")
                     if e.source == SkillSource.SKILL_2)
        vulcanus = _make_hero_skill("Vulcanus", SkillSource.SKILL_2, rows,
                                    "attacker", "captain", TroopType.MARKSMAN, 0)
        attacker = [_unit(TroopType.MARKSMAN, n=100_000)]
        defender = [_silent(TroopType.INFANTRY, n=1_000_000)]
        params = {"rate": 10.0, "K_skill": 0.0}
        base = simulate_turns(attacker, defender, [], params=params,
                              rng=random.Random(4), max_turns=5)
        with_skill = simulate_turns(attacker, defender, [vulcanus], params=params,
                                    rng=random.Random(4), max_turns=5)
        self.assertAlmostEqual(
            base.d_incap[TroopType.INFANTRY],
            with_skill.d_incap[TroopType.INFANTRY],
            places=6,
        )
        self.assertEqual(vulcanus.triggers, 1)

    def test_cara_bypass_rows_hit_marksman_even_behind_lancer(self):
        rows = tuple(e for e in load_skill_book().for_hero("Cara")
                     if e.source == SkillSource.SKILL_3)
        cara = _make_hero_skill("Cara", SkillSource.SKILL_3, rows, "attacker",
                                "captain", TroopType.MARKSMAN, 0)
        attacker = [_unit(TroopType.MARKSMAN)]
        defender = [
            _silent(TroopType.INFANTRY, n=1_000_000),
            _silent(TroopType.LANCER, n=1_000_000),
            _silent(TroopType.MARKSMAN, n=1_000_000),
        ]
        res = simulate_turns(attacker, defender, [cara],
                             params={"rate": 100.0, "cara_burst": 5.0},
                             rng=random.Random(4), max_turns=2)
        self.assertGreater(res.d_incap[TroopType.MARKSMAN], 0)
        self.assertGreater(res.d_survivors[TroopType.LANCER], 0)


class TestTurnEngineIntegration(unittest.TestCase):
    def test_predict_turn_engine_emits_per_slot_and_troop_telemetry(self):
        fc = api.predict(_side("rally", widgets_in_panel=False),
                         _side("garrison", widgets_in_panel=False), n=2, seed=3,
                         params={"engine": "turn", "rate": 50.0})
        self.assertEqual(fc.engine_path, "pvp_turn_engine")
        self.assertIsNotNone(fc.skill_telemetry)
        own = fc.skill_telemetry["own"]
        hero_slots = [s["slot"] for row in own if row["kind"] == "hero"
                      for s in row["skills"]]
        self.assertIn("widget", hero_slots)
        troop_skills = [s for row in own if row["kind"] == "hero"
                        for s in row["skills"] if s.get("source") == "troop"]
        self.assertTrue(troop_skills)
        troop_names = [s["name"] for s in troop_skills]
        self.assertIn("Ambusher", troop_names)

    def test_hero_telemetry_groups_all_captain_slots_into_one_row(self):
        fc = api.predict(_side("rally", widgets_in_panel=False),
                         _side("garrison", widgets_in_panel=False), n=1, seed=3,
                         params={"engine": "turn", "rate": 50.0})
        elif_rows = [row for row in fc.skill_telemetry["own"]
                     if row["kind"] == "hero"
                     and row["hero"] == "Elif"
                     and row["role"] == "captain"]
        self.assertEqual(len(elif_rows), 1)
        slots = {skill["slot"] for skill in elif_rows[0]["skills"]
                 if skill.get("source") == "hero"}
        self.assertGreaterEqual(slots, {"skill_1", "skill_2", "skill_3"})
        self.assertNotIn("widget", slots)
        own_slots = [skill["slot"] for row in fc.skill_telemetry["own"]
                     if row["kind"] == "hero"
                     for skill in row["skills"]]
        self.assertIn("widget", own_slots)

    def test_gen16_trio_captains_emit_named_skill_telemetry(self):
        gen16_leads = {"Infantry": "Seigel", "Lancer": "Ursar", "Marksman": "Aisling"}
        fc = api.predict(
            _side("rally", leads=gen16_leads, widgets_in_panel=False),
            _side("garrison", leads=gen16_leads, widgets_in_panel=False),
            n=2, seed=3, params={"engine": "turn", "rate": 50.0},
        )
        self.assertEqual(fc.engine_path, "pvp_turn_engine")
        own_skill_names = {
            skill["name"]
            for row in fc.skill_telemetry["own"] if row["kind"] == "hero"
            for skill in row["skills"]
        }
        for expected_name in ("Armor of Night", "Poison Tips", "Forest Fury"):
            self.assertIn(expected_name, own_skill_names)

    def test_gen17_trio_captains_emit_named_skill_telemetry(self):
        gen17_leads = {"Infantry": "Aiden", "Lancer": "Bertha", "Marksman": "Eleanor"}
        fc = api.predict(
            _side("rally", leads=gen17_leads, widgets_in_panel=False),
            _side("garrison", leads=gen17_leads, widgets_in_panel=False),
            n=2, seed=3, params={"engine": "turn", "rate": 50.0},
        )
        self.assertEqual(fc.engine_path, "pvp_turn_engine")
        own_skill_names = {
            skill["name"]
            for row in fc.skill_telemetry["own"] if row["kind"] == "hero"
            for skill in row["skills"]
        }
        for expected_name in ("Starfire Wall", "Scarlet Brigade", "Rush",
                              "Dissection", "Vengeance", "Lethal Precision",
                              "Theoretical Advantage", "Pierce Caliber", "Trajectoids"):
            self.assertIn(expected_name, own_skill_names)

    def test_t12_anchor_jsons_are_scoreable_from_report_files(self):
        for filename in ("pvp_t12_report_001.json", "pvp_t12_report_002.json"):
            with self.subTest(filename=filename):
                score = _anchor_score(filename)
                self.assertEqual(score["expected_winner"], "A")
                self.assertIn(score["expected_survivor_troop"], {"Marksman", "Lancer"})
                self.assertIn(score["predicted_winner"], {"A", "D", "mutual"})
                self.assertGreater(score["predicted_turns"], 0)
                self.assertIsInstance(score["predicted_live_survivors"], dict)
                self.assertIsInstance(score["predicted_survivors"], float)


class TestT12AnchorGates(unittest.TestCase):
    def _assert_anchor(self, filename, expected):
        data, res = _anchor_result(filename)
        score = _anchor_score(filename)
        self.assertEqual(score["predicted_winner"], "A")
        self.assertEqual(
            score["predicted_live_survivors"].keys(),
            {expected["survivor_troop"]},
        )
        self.assertEqual(score["predicted_survivor_troop"], expected["survivor_troop"])
        self.assertGreaterEqual(res.turns, expected["turns_min"])
        self.assertLessEqual(res.turns, expected["turns_max"])
        self.assertGreaterEqual(score["predicted_survivors"], expected["survivors_min"])
        self.assertLessEqual(score["predicted_survivors"], expected["survivors_max"])
        self.assertEqual(sum(res.d_survivors.values()), 0)
        for key, want in expected["triggers"].items():
            side, hero, slot = key
            self.assertAlmostEqual(_trigger_count(res, side, hero, slot), want, delta=1)
        for side, wanted_deaths in expected["death_turns"].items():
            actual = _death_turns(res, side)
            for troop, turn in wanted_deaths.items():
                self.assertIn(troop, actual)
                self.assertAlmostEqual(actual[troop], turn, delta=2)
        self.assertEqual(data["attacker"]["survivors"], expected["reported_survivors"])

    @unittest.expectedFailure
    def test_report_001_g1_to_g7_anchor_acceptance(self):
        self._assert_anchor("pvp_t12_report_001.json", {
            "survivor_troop": "Marksman",
            "reported_survivors": 62_364,
            "turns_min": 15,
            "turns_max": 17,
            "survivors_min": 30_000,
            "survivors_max": 110_000,
            "triggers": {
                ("attacker", "Elif", "skill_3"): 12,
                ("defender", "Elif", "skill_3"): 15,
                ("defender", "Cara", "skill_3"): 6,
                ("attacker", "Vulcanus", "skill_2"): 7,
                ("attacker", "Vulcanus", "skill_3"): 6,
            },
            "death_turns": {
                "attacker": {"Infantry": 12, "Lancer": 14},
                "defender": {"Marksman": 12, "Infantry": 15, "Lancer": 16},
            },
        })

    @unittest.expectedFailure
    def test_report_002_g1_to_g7_anchor_acceptance(self):
        self._assert_anchor("pvp_t12_report_002.json", {
            "survivor_troop": "Lancer",
            "reported_survivors": 118_068,
            "turns_min": 23,
            "turns_max": 27,
            "survivors_min": 60_000,
            "survivors_max": 190_000,
            "triggers": {
                ("attacker", "Elif", "skill_3"): 19,
                ("defender", "Elif", "skill_3"): 22,
                ("defender", "Cara", "skill_3"): 9,
                ("attacker", "Vulcanus", "skill_2"): 10,
                ("attacker", "Vulcanus", "skill_3"): 9,
            },
            "death_turns": {
                "attacker": {"Marksman": 14, "Infantry": 19},
                "defender": {"Marksman": 18, "Infantry": 22},
            },
        })


class TestSourceAuditHelpers(unittest.TestCase):
    def test_wiki_token_parser_extracts_max_level_mechanics(self):
        text = ("Alonso grants all troops' attack a 20% chance of reducing damage "
                "dealt by 10%/20%/30%/40%/50% for all enemy troops for 2 turns.")
        tokens = wiki_tokens(text)
        self.assertIn("20% chance", tokens)
        self.assertIn("50%", tokens)
        self.assertIn("for 2 turns", tokens)

    def test_wiki_token_parser_handles_ladders_with_one_percent_sign(self):
        tokens = wiki_tokens("increasing Troops' Attack by 3/6/9/12/15%")
        self.assertIn("15%", tokens)
        self.assertNotIn("5%", tokens)

    def test_wiki_token_parser_reads_every_nth_class_attack_as_a_cadence(self):
        tokens = wiki_tokens("empowers every 2nd Lancer attack, increasing its damage by "
                             "25% / 50% / 75% / 100% / 125%")
        self.assertIn("every 2 attacks", tokens)
        self.assertIn("125%", tokens)
        self.assertIn("every 3 turns", wiki_tokens("every 3rd turn"))

    def test_wiki_token_parser_reads_per_n_attacks_as_a_cadence(self):
        tokens = wiki_tokens("deal 12% / 24% / 36% / 48% / 60% increased damage to enemy "
                             "Marksmen per 2 attacks")
        self.assertIn("every 2 attacks", tokens)
        self.assertIn("60%", tokens)
        bare = wiki_tokens("deal 12% / 24% / 36% / 48% / 60% bonus damage per attack")
        self.assertFalse([t for t in bare if t.startswith("every ")])

    def test_workbook_tokens_extract_runtime_fields(self):
        row = next(e for e in load_skill_book().for_hero("Alonso")
                   if e.source == SkillSource.SKILL_2)
        tokens = workbook_tokens([row])
        self.assertIn("20% chance", tokens)
        self.assertIn("50%", tokens)


# =============================================================================
# Gen-16 encoding pin (Seigel / Ursar / Aisling) -- QA gate MAJOR-2, 2026-09-28.
# The field table below is ported from the independent QA gate's
# qa/qa_rows_audit.py EXPECTED table (35/35 rows verified against the live
# wiki text at level 5); the engine-semantics checks are ported from
# qa/qa_engine_semantics.py B1-B14. Mutation-tested: qa/qa_test_mutation.py's
# 24 in-memory encoding mutants are all KILLED by this section (see the QA
# gate's re-verification kit for the harness).
# =============================================================================
_G16_I, _G16_L, _G16_M = "Infantry", "Lancer", "Marksman"
_G16_ALL3 = (_G16_I, _G16_L, _G16_M)
_G16_CATEGORY = {
    "Attack": "Offensive", "Lethality": "Offensive", "Defense": "Defensive",
    "Health": "Defensive", "Damage Dealt": "Damage Dealt",
    "Damage Taken": "Damage Taken",
}


def _g16_sb(source, side, receiver, attribute, amount, dmg="Both"):
    return dict(source=source, context="All", side=side, receiver=receiver,
                attribute=attribute, specific_target=None, amount=amount,
                mechanic="Stats-based", probability=None, amount_per_proc=None,
                frequency=None, trigger_unit=None, duration=None,
                duration_unit=None, damage_category=dmg,
                category=_G16_CATEGORY[attribute])


def _g16_widget(context, side, receiver, attribute, amount):
    return dict(source="Widget", context=context, side=side, receiver=receiver,
                attribute=attribute, specific_target=None, amount=amount,
                mechanic="Stats-based", probability=None, amount_per_proc=None,
                frequency=None, trigger_unit=None, duration=None,
                duration_unit=None, damage_category="Both",
                category=_G16_CATEGORY[attribute])


def _g16_tb(source, side, receiver, attribute, per_proc, frequency, trigger_unit,
           duration, duration_unit, dmg, target=None):
    ev = per_proc * min(duration / frequency, 1.0)
    return dict(source=source, context="All", side=side, receiver=receiver,
                attribute=attribute, specific_target=target, amount=ev,
                mechanic="Turn-based", probability=1.0, amount_per_proc=per_proc,
                frequency=frequency, trigger_unit=trigger_unit, duration=duration,
                duration_unit=duration_unit, damage_category=dmg,
                category=_G16_CATEGORY[attribute])


# hero -> list of expected row-dicts (one per atomic SkillEffect); see the
# _g16_sb/_g16_widget/_g16_tb builders above for the field meanings.
_G16_EXPECTED = {
    "Seigel": [
        *[_g16_sb("Skill 1", "Friend", c, "Health", 0.25) for c in _G16_ALL3],
        _g16_sb("Skill 2", "Friend", _G16_I, "Attack", -0.20),
        _g16_sb("Skill 2", "Foe", _G16_L, "Attack", -0.35),
        _g16_sb("Skill 2", "Foe", _G16_M, "Attack", -0.35),
        _g16_sb("Skill 3", "Friend", _G16_I, "Damage Taken", -0.25, dmg="Normal"),
        _g16_sb("Skill 3", "Friend", _G16_I, "Damage Taken", -0.30, dmg="Skills"),
        *[_g16_widget("Garrison", "Friend", c, "Lethality", 0.15) for c in _G16_ALL3],
    ],
    "Ursar": [
        *[_g16_sb("Skill 1", "Foe", c, "Attack", -0.25) for c in _G16_ALL3],
        *[_g16_tb("Skill 2", "Friend", c, "Lethality", 0.30, 2.0, "Turns", 2.0,
                 "Turns", "Both") for c in (_G16_L, _G16_M)],
        *[_g16_tb("Skill 2", "Foe", c, "Defense", -0.30, 2.0, "Turns", 1.0,
                 "Turns", "Both") for c in _G16_ALL3],
        _g16_tb("Skill 3", "Friend", _G16_L, "Damage Dealt", 1.0, 2.0, "Strikes",
               1.0, "Turns", "Skills"),
        _g16_tb("Skill 3", "Foe", "Target", "Damage Taken", 0.25, 2.0, "Strikes",
               1.0, "Turns", "Both", target="Target"),
        *[_g16_widget("Rally", "Friend", c, "Attack", 0.15) for c in _G16_ALL3],
    ],
    "Aisling": [
        *[_g16_sb("Skill 1", "Friend", c, "Damage Dealt", 0.20) for c in _G16_ALL3],
        # damage channel Normal since 2026-10-08 (was Skills): the L01-L12 ladder
        # shows a kill dash for S2 (GAME_RULES s.6v) -- an increase on the
        # Marksmen's normal attack, not a skill packet (loader.py comment). The
        # army engine still makes it a packet by duration (numbers unchanged).
        _g16_tb("Skill 2", "Friend", _G16_M, "Damage Dealt", 1.5, 3.0, "Turns",
               1.0, "Turns", "Normal"),
        *[_g16_tb("Skill 2", "Foe", c, "Damage Dealt", -0.30, 3.0, "Turns", 1.0,
                 "Turns", "Both") for c in _G16_ALL3],
        _g16_tb("Skill 3", "Friend", _G16_M, "Damage Dealt", 0.40, 3.0, "Turns",
               1.0, "Turns", "Skills"),
        *[_g16_widget("Garrison", "Friend", c, "Defense", 0.15) for c in _G16_ALL3],
    ],
}
_G16_ROW_COUNTS = {
    ("Seigel", "Skill 1"): 3, ("Seigel", "Skill 2"): 3, ("Seigel", "Skill 3"): 2,
    ("Seigel", "Widget"): 3,
    ("Ursar", "Skill 1"): 3, ("Ursar", "Skill 2"): 5, ("Ursar", "Skill 3"): 2,
    ("Ursar", "Widget"): 3,
    ("Aisling", "Skill 1"): 3, ("Aisling", "Skill 2"): 4, ("Aisling", "Skill 3"): 1,
    ("Aisling", "Widget"): 3,
}
_G16_STATS = {
    "Seigel": (TroopType.INFANTRY, 21.317, 5.325),
    "Ursar": (TroopType.LANCER, 21.317, 5.325),
    "Aisling": (TroopType.MARKSMAN, 21.317, 5.325),
}


def _g16_panel(value=5.0):
    return {(c, s): value for c in _G16_ALL3
            for s in ("Attack", "Defense", "Lethality", "Health")}


def _g16_side(role, leads=None, joiners=None, *, widgets_in_panel=True,
             panel_val=5.0, total=300_000, tier=6, fc=1):
    return SideProfile(
        role=role, troops_total=total, panel=_g16_panel(panel_val),
        formation={"Infantry": 0.4, "Lancer": 0.3, "Marksman": 0.3},
        quality={c: ClassQuality(tier=tier, fc=fc, t12_stack=0) for c in _G16_ALL3},
        lead_heroes=dict(leads or {}), joiners=list(joiners or []),
        widgets_in_panel=widgets_in_panel)


def _g16_build(own, enemy):
    return construct.build(Matchup(own, enemy), apply_legacy_skills=False)


def _g16_defs(con, params=None):
    merged = dict(con.engine_params)
    merged.update(params or {})
    return skill_defs_from_matchup(con, merged), merged


def _g16_passive(con, defs):
    a = pvp_turn_engine._clone_units(con.attacker_units)
    d = pvp_turn_engine._clone_units(con.defender_units)
    return pvp_turn_engine._passive_mods(defs, a, d)


def _g16_run_recorded(con, defs, merged, seed, max_turns=4000):
    """Run the REAL simulate_turns() with _build_mods instrumented to record
    (turn, mods, front-troop-per-side) every turn -- same technique as the QA
    gate's qa/qa_engine_semantics.py run_recorded(), so refresh/re-anchor
    behaviour is exercised through the actual production code path."""
    rec = []
    orig = pvp_turn_engine._build_mods

    def wrapper(base, active, turn, a, d, dependents=None):
        m = orig(base, active, turn, a, d, dependents)
        fronts = {"attacker": pvp_turn_engine._front(a),
                  "defender": pvp_turn_engine._front(d)}
        rec.append((turn, m, {k: (v.troop if v else None)
                              for k, v in fronts.items()}))
        return m

    pvp_turn_engine._build_mods = wrapper
    try:
        res = simulate_turns(con.attacker_units, con.defender_units, defs,
                             params=merged, rng=random.Random(seed),
                             max_turns=max_turns)
    finally:
        pvp_turn_engine._build_mods = orig
    return res, rec


class TestGen16Encoding(unittest.TestCase):
    """Pin every SkillBook field + the roster stat block for the Gen-16 trio,
    so a wrong sign/side/receiver/cadence/magnitude in
    loader._SUPPLEMENTAL_SKILL_ROWS / _SUPPLEMENTAL_HEROES fails here first."""

    def test_row_counts_per_hero_and_source_catch_dropped_rows(self):
        from wos_sim.loader import _SUPPLEMENTAL_SKILL_ROWS
        counts = {}
        for row in _SUPPLEMENTAL_SKILL_ROWS:
            if row[0] in _G16_EXPECTED:
                key = (row[0], row[1])
                counts[key] = counts.get(key, 0) + 1
        self.assertEqual(counts, _G16_ROW_COUNTS)
        for hero, expected_rows in _G16_EXPECTED.items():
            expected_total = sum(n for (h, _s), n in _G16_ROW_COUNTS.items() if h == hero)
            self.assertEqual(len(expected_rows), expected_total, hero)

    def test_all_35_gen16_rows_match_the_expected_table_field_by_field(self):
        from wos_sim.assemble import expected_amount
        book = load_skill_book()
        for hero, expected_rows in _G16_EXPECTED.items():
            with self.subTest(hero=hero):
                unmatched = list(book.for_hero(hero))
                self.assertEqual(
                    len(unmatched), len(expected_rows),
                    f"{hero}: SkillBook has {len(unmatched)} rows, expected {len(expected_rows)}")
                for expected in expected_rows:
                    candidates = [
                        row for row in unmatched
                        if row.source == expected["source"] and row.side == expected["side"]
                        and row.receiver == expected["receiver"]
                        and row.attribute == expected["attribute"]
                        and row.damage_category == expected["damage_category"]
                    ]
                    self.assertEqual(
                        len(candidates), 1,
                        f"{hero} {expected['source']} {expected['side']}/"
                        f"{expected['receiver']}/{expected['attribute']}/"
                        f"{expected['damage_category']}: {len(candidates)} candidate rows")
                    row = candidates[0]
                    unmatched.remove(row)
                    with self.subTest(hero=hero, source=expected["source"],
                                      side=expected["side"], receiver=expected["receiver"],
                                      attribute=expected["attribute"]):
                        self.assertEqual(row.context, expected["context"])
                        self.assertEqual(row.mechanic, expected["mechanic"])
                        self.assertEqual(row.specific_target, expected["specific_target"])
                        self.assertEqual(row.probability, expected["probability"])
                        self.assertEqual(row.frequency, expected["frequency"])
                        self.assertEqual(row.trigger_unit, expected["trigger_unit"])
                        self.assertEqual(row.duration, expected["duration"])
                        self.assertEqual(row.duration_unit, expected["duration_unit"])
                        self.assertEqual(row.category, expected["category"])
                        if expected["amount_per_proc"] is None:
                            self.assertIsNone(row.amount_per_proc)
                            self.assertAlmostEqual(row.amount, expected["amount"], places=6)
                        else:
                            self.assertAlmostEqual(
                                row.amount_per_proc, expected["amount_per_proc"], places=6)
                            # loader.py's `amount` is a display EV rounded to 4dp
                            # (e.g. Aisling S3 0.1333 for the true 0.4/3 = 0.1333...)
                            self.assertAlmostEqual(row.amount, expected["amount"], places=4)
                            self.assertAlmostEqual(
                                expected_amount(row), expected["amount"], places=4)
                self.assertEqual(unmatched, [], f"{hero}: unexpected extra rows {unmatched}")

    def test_gen16_supplemental_hero_stats_and_troop_types(self):
        from wos_sim.loader import _SUPPLEMENTAL_HEROES
        for hero, (troop, atk_def, leth_hp) in _G16_STATS.items():
            with self.subTest(hero=hero):
                actual_troop, gen, values = _SUPPLEMENTAL_HEROES[hero]
                self.assertEqual(actual_troop, troop)
                self.assertEqual(gen, "16")
                self.assertAlmostEqual(values[StatType.ATTACK], atk_def, places=6)
                self.assertAlmostEqual(values[StatType.DEFENSE], atk_def, places=6)
                self.assertAlmostEqual(values[StatType.LETHALITY], leth_hp, places=6)
                self.assertAlmostEqual(values[StatType.HEALTH], leth_hp, places=6)


class TestGen16EngineSemantics(unittest.TestCase):
    """Behavioural (not just data) pin for the Gen-16 timed/proc skills,
    ported from the QA gate's qa/qa_engine_semantics.py B1-B14. Uses the real
    construct.build -> skill_defs_from_matchup -> simulate_turns seam, so a
    wiring bug (wrong owner class, wrong trigger troop, engine refresh
    regression) fails here even if the SkillBook rows are correct."""

    def _ursar_skill2_first_turns(self, upto=5):
        own = _g16_side("rally", {"Lancer": "Ursar"}, total=2_000_000)
        enemy = _g16_side("garrison", {}, panel_val=5.01, total=2_000_000)
        con = _g16_build(own, enemy)
        defs, merged = _g16_defs(con, {"rate": 3.0})
        _res, rec = _g16_run_recorded(con, defs, merged, seed=101)
        first = {turn: mods for turn, mods, _fronts in rec if turn <= upto}
        self.assertEqual(set(first), set(range(1, upto + 1)))
        return first

    def _assert_ursar_skill2_turn(self, mods, turn):
        # Ursar S2: every 2 turns, first fire on turn 2 (end of the first cycle);
        # Lethality +30% for 2 turns (2-3, 4-5, ...), enemy Defense -30% for 1
        # turn (2, 4, ...). Turn 1 carries nothing.
        want_leth = 0.30 if turn >= 2 else 0.0
        for troop in (TroopType.LANCER, TroopType.MARKSMAN):
            self.assertAlmostEqual(
                mods.stat_increment("attacker", troop, L), want_leth, places=9,
                msg=f"turn {turn} {troop} Lethality")
        self.assertAlmostEqual(
            mods.stat_increment("attacker", TroopType.INFANTRY, L), 0.0, places=9)
        want_def = (1.0 / 1.30 - 1.0) if (turn >= 2 and turn % 2 == 0) else 0.0   # a -30 % cut divides
        for troop in (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN):
            self.assertAlmostEqual(
                mods.stat_increment("defender", troop, D), want_def, places=9,
                msg=f"turn {turn} {troop} Defense")

    def test_ursar_skill2_first_window_applies_lethality_and_defense(self):
        """Ursar S2's FIRST window: nothing on turn 1, then on turn 2 (the end of
        the first 2-turn cycle) own Lancer+Marksman Lethality +30% and enemy
        Defense -30%; turn 3 keeps the Lethality (2-turn window) with no
        Defense debuff (1-turn duration). First-fire-at-turn-N rule, 2026-09-30."""
        first = self._ursar_skill2_first_turns()
        for turn in (1, 2, 3):
            self._assert_ursar_skill2_turn(first[turn], turn)

    def test_ursar_skill2_turns_4_and_5_stay_live_after_refresh(self):
        """Ursar S2 re-fires on turn 4 exactly as its previous window (2-3) ends.
        The refreshed window must re-anchor on the newest firing so turns 4 and 5
        carry the rows again: Lethality +30% on both, enemy Defense -30% on turn
        4 only. Before the 2026-09-28 fix _add_active_effect kept the FIRST
        firing's start and the skill went dark after its first window
        (docs/GEN16_QA_GATE.md MAJOR-1; PATCH_NOTES.md)."""
        first = self._ursar_skill2_first_turns()
        for turn in (4, 5):
            self._assert_ursar_skill2_turn(first[turn], turn)

    def test_ursar_skill3_deals_damage_every_two_lancer_strikes_and_debuffs_enemy_front(self):
        own = _g16_side("rally", {"Lancer": "Ursar"}, total=2_000_000)
        enemy = _g16_side("garrison", {}, panel_val=5.01, total=2_000_000)
        con = _g16_build(own, enemy)
        defs, merged = _g16_defs(con, {"rate": 3.0})
        s3 = next(s for s in defs if s.owner == "Ursar" and s.slot == "skill_3")
        self.assertTrue(s3.deals_damage)
        self.assertEqual(_skill_frequency(s3), 2.0)
        self.assertEqual(_skill_trigger_unit(s3), TriggerUnit.STRIKES)
        self.assertEqual(pvp_turn_engine._direct_trigger_troops(s3), [TroopType.LANCER])
        res, rec = _g16_run_recorded(con, defs, merged, seed=103)
        s3_turns = {r.turn for r in res.turn_log
                   if any(p["name"] == "Ursar" and p["slot"] == "skill_3" for p in r.procs)}
        self.assertTrue(s3_turns)
        for turn, mods, fronts in rec:
            front = fronts["defender"]
            with self.subTest(turn=turn):
                want = 1.25 if turn in s3_turns else 1.0
                got = mods.normal_dt_mult.get(("defender", front), 1.0) if front else 1.0
                self.assertAlmostEqual(got, want, places=9)
                for troop in (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN):
                    if troop == front:
                        continue
                    self.assertAlmostEqual(
                        mods.normal_dt_mult.get(("defender", troop), 1.0), 1.0, places=9)
        tel = res.skill_telemetry["attacker"]["heroes"]
        kills = {sk["slot"]: sk["kills"]
                for sk in next(h for h in tel if h["hero"] == "Ursar")["skills"]}
        self.assertGreater(kills.get("skill_3", 0), 0)
        self.assertEqual(kills.get("skill_1", 0), 0)
        self.assertEqual(kills.get("skill_2", 0), 0)

    def test_aisling_skill2_every_three_turns_debuffs_enemy_damage_and_packet_ratio(self):
        own = _g16_side("rally", {"Marksman": "Aisling"}, total=2_000_000)
        enemy = _g16_side("garrison", {}, panel_val=5.01, total=2_000_000)
        con = _g16_build(own, enemy)
        defs, merged = _g16_defs(con, {"rate": 3.0})
        a2 = next(s for s in defs if s.owner == "Aisling" and s.slot == "skill_2")
        a3 = next(s for s in defs if s.owner == "Aisling" and s.slot == "skill_3")
        for skill in (a2, a3):
            self.assertTrue(skill.deals_damage)
            self.assertEqual(_skill_frequency(skill), 3.0)
            self.assertEqual(_skill_trigger_unit(skill), TriggerUnit.TURNS)
            self.assertEqual(pvp_turn_engine._direct_trigger_troops(skill), [TroopType.MARKSMAN])
        res, rec = _g16_run_recorded(con, defs, merged, seed=107)
        a2_turns = {r.turn for r in res.turn_log
                   if any(p["name"] == "Aisling" and p["slot"] == "skill_2" for p in r.procs)}
        self.assertTrue(a2_turns)
        for turn, mods, _fronts in rec:
            # a -30 % damage-dealt CUT divides: 1/(1 + 0.30) (2026-10-02; it was 0.70)
            want = 1.0 / 1.3 if turn in a2_turns else 1.0
            with self.subTest(turn=turn):
                for troop in (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN):
                    for channel in (DamageCategory.NORMAL, DamageCategory.SKILLS):
                        got = mods.dd_factor("defender", troop, channel)
                        self.assertAlmostEqual(got, want, places=9)
        own_units = pvp_turn_engine._clone_units(con.attacker_units)
        enemy_units = pvp_turn_engine._clone_units(con.defender_units)
        mods0 = _g16_passive(con, defs)
        pp = dict(pvp_turn_engine.BEST_PARAMS)
        pp.update(pvp_turn_engine.TURN_PARAMS)
        p2 = pvp_turn_engine._skill_packets(a2, [TroopType.MARKSMAN], own_units, enemy_units,
                                           mods0, pp, 1.0, 1.0, 1.0, 1.0)
        p3 = pvp_turn_engine._skill_packets(a3, [TroopType.MARKSMAN], own_units, enemy_units,
                                           mods0, pp, 1.0, 1.0, 1.0, 1.0)
        self.assertEqual(len(p2), 1)
        self.assertEqual(len(p3), 1)
        self.assertEqual(p2[0].source_troop, TroopType.MARKSMAN)
        self.assertAlmostEqual(p2[0].magnitude / p3[0].magnitude, 1.5 / 0.4, places=6)

    def test_aisling_skill1_is_passive_damage_dealt_buff_on_all_own_classes(self):
        own = _g16_side("rally", {"Marksman": "Aisling"})
        enemy = _g16_side("garrison", {}, panel_val=5.01)
        con = _g16_build(own, enemy)
        defs, _merged = _g16_defs(con)
        a1 = next(s for s in defs if s.owner == "Aisling" and s.slot == "skill_1")
        self.assertTrue(a1.is_passive)
        mods = _g16_passive(con, defs)
        for troop in (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN):
            self.assertAlmostEqual(mods.normal_dd_mult.get(("attacker", troop)), 1.20, places=9)
            self.assertAlmostEqual(mods.skill_dd_mult.get(("attacker", troop)), 1.20, places=9)
            self.assertIsNone(mods.normal_dd_mult.get(("defender", troop)))

    def test_seigel_skill1_buffs_own_health_on_all_classes(self):
        own = _g16_side("rally", {"Infantry": "Seigel"})
        enemy = _g16_side("garrison", {}, panel_val=5.01)
        con = _g16_build(own, enemy)
        defs, _merged = _g16_defs(con)
        mods = _g16_passive(con, defs)
        for troop in (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN):
            # a Friend stat increase: the SKILL pile (a captain's skill is in no panel)
            self.assertAlmostEqual(mods.skill_stat.get(("attacker", troop, H)), 0.25, places=9)
            self.assertAlmostEqual(mods.stat_increment("defender", troop, H), 0.0, places=12)

    def test_seigel_skill2_debuffs_own_infantry_and_enemy_lancer_marksman_only(self):
        own = _g16_side("rally", {"Infantry": "Seigel"})
        enemy = _g16_side("garrison", {}, panel_val=5.01)
        con = _g16_build(own, enemy)
        defs, _merged = _g16_defs(con)
        mods = _g16_passive(con, defs)
        # 2026-10-02: the own penalty and the enemy cuts are CUT-DIVISOR magnitudes now
        self.assertAlmostEqual(mods.cut_stat.get(("attacker", TroopType.INFANTRY, A)), 0.20, places=9)
        self.assertAlmostEqual(mods.cut_stat.get(("defender", TroopType.LANCER, A)), 0.35, places=9)
        self.assertAlmostEqual(mods.cut_stat.get(("defender", TroopType.MARKSMAN, A)), 0.35, places=9)
        self.assertNotIn(("defender", TroopType.INFANTRY, A), mods.cut_stat)
        self.assertNotIn(("attacker", TroopType.LANCER, A), mods.cut_stat)
        self.assertNotIn(("attacker", TroopType.MARKSMAN, A), mods.cut_stat)

    def test_seigel_skill3_splits_damage_taken_by_channel_on_own_infantry_only(self):
        own = _g16_side("rally", {"Infantry": "Seigel"})
        enemy = _g16_side("garrison", {}, panel_val=5.01)
        con = _g16_build(own, enemy)
        defs, _merged = _g16_defs(con)
        mods = _g16_passive(con, defs)
        self.assertAlmostEqual(mods.normal_dt.get(("attacker", TroopType.INFANTRY)), -0.25, places=9)
        self.assertAlmostEqual(mods.skill_dt.get(("attacker", TroopType.INFANTRY)), -0.30, places=9)
        # 2026-10-02: damage-taken CUTS divide - the channels' net factors are
        # 1/(1 + 0.25) and 1/(1 + 0.30) (they were 0.75 and 0.70); the signed sums
        # above are what the legacy modes read, the cut sums what the default reads
        self.assertAlmostEqual(mods.normal_dt_cut.get(("attacker", TroopType.INFANTRY)), 0.25, places=9)
        self.assertAlmostEqual(mods.skill_dt_cut.get(("attacker", TroopType.INFANTRY)), 0.30, places=9)
        self.assertAlmostEqual(
            mods.dt_factor("attacker", TroopType.INFANTRY, DamageCategory.NORMAL), 1.0 / 1.25, places=9)
        self.assertAlmostEqual(
            mods.dt_factor("attacker", TroopType.INFANTRY, DamageCategory.SKILLS), 1.0 / 1.30, places=9)
        for troop in (TroopType.LANCER, TroopType.MARKSMAN):
            self.assertIsNone(mods.normal_dt.get(("attacker", troop)))
            self.assertIsNone(mods.skill_dt.get(("attacker", troop)))

    def test_gen16_widgets_are_scoped_to_the_right_role_and_attribute(self):
        cases = [
            ("Seigel", "Infantry", "garrison", "Lethality", L),
            ("Ursar", "Lancer", "rally", "Attack", A),
            ("Aisling", "Marksman", "garrison", "Defense", D),
        ]
        for hero, cls, own_role, _attr_name, stat_enum in cases:
            with self.subTest(hero=hero):
                other_role = "rally" if own_role == "garrison" else "garrison"
                own = _g16_side(own_role, {cls: hero}, widgets_in_panel=False)
                enemy = _g16_side(other_role, {}, panel_val=5.01, widgets_in_panel=False)
                con = _g16_build(own, enemy)
                defs, _merged = _g16_defs(con)
                widget_defs = [s for s in defs if s.owner == hero and s.slot == "widget"]
                self.assertEqual(len(widget_defs), 1)
                own_side = "attacker" if own_role == "rally" else "defender"
                mods = _g16_passive(con, defs)
                for troop in (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN):
                    # widget rows form the SPECIAL pile (raw profiles only)
                    self.assertAlmostEqual(
                        mods.special_stat.get((own_side, troop, stat_enum)), 0.15, places=9)

                # never appears on the opposite role
                own_wrong = _g16_side(other_role, {cls: hero}, widgets_in_panel=False)
                enemy_wrong = _g16_side(own_role, {}, panel_val=5.01, widgets_in_panel=False)
                con_wrong = _g16_build(own_wrong, enemy_wrong)
                defs_wrong, _ = _g16_defs(con_wrong)
                self.assertEqual(
                    [s for s in defs_wrong if s.owner == hero and s.slot == "widget"], [])

                # never a widget def when the widget is folded into the panel
                own_panel = _g16_side(own_role, {cls: hero}, widgets_in_panel=True)
                con_panel = _g16_build(own_panel, enemy)
                defs_panel, _ = _g16_defs(con_panel)
                self.assertEqual(
                    [s for s in defs_panel if s.owner == hero and s.slot == "widget"], [])

    def test_gen16_trio_as_joiners_only_emit_skill_1(self):
        own = _g16_side("rally", {}, ["Seigel", "Ursar", "Aisling"], widgets_in_panel=False)
        enemy = _g16_side("garrison", {}, panel_val=5.01)
        con = _g16_build(own, enemy)
        defs, _merged = _g16_defs(con)
        joiner_defs = [(s.owner, s.slot) for s in defs if s.role == "joiner"
                      and s.owner in ("Seigel", "Ursar", "Aisling")]
        self.assertEqual(sorted(joiner_defs),
                        [("Aisling", "skill_1"), ("Seigel", "skill_1"), ("Ursar", "skill_1")])
        mods = _g16_passive(con, defs)
        self.assertAlmostEqual(mods.skill_stat.get(("attacker", TroopType.INFANTRY, H)), 0.25, places=9)
        self.assertAlmostEqual(mods.cut_stat.get(("defender", TroopType.LANCER, A)), 0.25, places=9)
        self.assertAlmostEqual(mods.normal_dd_mult.get(("attacker", TroopType.MARKSMAN)), 1.20, places=9)




# =============================================================================
# Gen-17 encoding pin (Aiden / Bertha / Eleanor), 2026-12-09.
# The table below is the wiki text at level 5 (every row a hand-checked
# atomic effect); the behaviour tests run the real construct.build ->
# skill_defs_from_matchup -> simulate_turns seam, so a wiring bug fails here
# even when the SkillBook rows are right. Reuses the _g16_* helpers above.
# =============================================================================
def _g17_ch(source, side, receiver, attribute, probability, per_proc, dmg="Both",
            duration=None, duration_unit=None):
    return {"source": source, "context": "All", "side": side, "receiver": receiver,
            "attribute": attribute, "specific_target": None,
            "amount": probability * per_proc, "mechanic": "Chance-based",
            "probability": probability, "amount_per_proc": per_proc,
            "frequency": None, "trigger_unit": None, "duration": duration,
            "duration_unit": duration_unit, "damage_category": dmg,
            "category": _G16_CATEGORY[attribute]}


_G17_EXPECTED = {
    "Aiden": [
        *[_g17_ch("Skill 1", "Friend", c, "Defense", 0.40, 0.50) for c in _G16_ALL3],
        *[_g16_sb("Skill 2", "Friend", c, "Attack", 0.15) for c in _G16_ALL3],
        *[_g16_sb("Skill 2", "Friend", c, "Defense", 0.10) for c in _G16_ALL3],
        *[_g16_tb("Skill 3", "Friend", c, "Attack", 0.50, 2.0, "Turns", 1.0,
                  "Turns", "Both") for c in _G16_ALL3],
        *[_g16_widget("Garrison", "Friend", c, "Attack", 0.15) for c in _G16_ALL3],
    ],
    "Bertha": [
        *[_g16_sb("Skill 1", "Friend", c, "Lethality", 0.25) for c in _G16_ALL3],
        _g16_tb("Skill 2", "Friend", _G16_L, "Damage Dealt", 1.25, 2.0, "Strikes",
                1.0, "Turns", "Skills"),
        _g16_tb("Skill 2", "Friend", _G16_M, "Attack", 0.30, 2.0, "Strikes",
                1.0, "Turns", "Both"),
        _g16_tb("Skill 3", "Friend", _G16_L, "Damage Dealt", 0.60, 1.0, "Strikes",
                1.0, "Turns", "Both"),
        _g16_tb("Skill 3", "Foe", "Target", "Damage Taken", 0.25, 1.0, "Strikes",
                1.0, "Turns", "Both", target="Target"),
        *[_g16_widget("Garrison", "Friend", c, "Lethality", 0.15) for c in _G16_ALL3],
    ],
    "Eleanor": [
        *[_g16_sb("Skill 1", "Foe", c, "Defense", -0.25) for c in _G16_ALL3],
        _g17_ch("Skill 2", "Friend", _G16_M, "Damage Dealt", 0.50, 1.0, dmg="Skills"),
        _g17_ch("Skill 2", "Friend", _G16_M, "Damage Dealt", 0.50, 0.40, dmg="Both",
                duration=1.0, duration_unit="Turns"),
        _g16_tb("Skill 3", "Friend", _G16_M, "Damage Dealt", 0.60, 2.0, "Strikes",
                1.0, "Turns", "Skills", target="Marksman"),
        *[_g16_widget("Rally", "Friend", c, "Lethality", 0.15) for c in _G16_ALL3],
    ],
}
_G17_ROW_COUNTS = {
    ("Aiden", "Skill 1"): 3, ("Aiden", "Skill 2"): 6, ("Aiden", "Skill 3"): 3,
    ("Aiden", "Widget"): 3,
    ("Bertha", "Skill 1"): 3, ("Bertha", "Skill 2"): 2, ("Bertha", "Skill 3"): 2,
    ("Bertha", "Widget"): 3,
    ("Eleanor", "Skill 1"): 3, ("Eleanor", "Skill 2"): 2, ("Eleanor", "Skill 3"): 1,
    ("Eleanor", "Widget"): 3,
}
_G17_STATS = {
    "Aiden": (TroopType.INFANTRY, 23.0184, 5.75),
    "Bertha": (TroopType.LANCER, 23.0184, 5.75),
    "Eleanor": (TroopType.MARKSMAN, 23.0184, 5.75),
}


def _g17_assert_rows_match(testcase, book, expected_by_hero):
    """Match every expected row to exactly one SkillBook row (source, side,
    receiver, attribute, damage channel are unique for the Gen-17 table) and
    compare every field; nothing may be left over on either side."""
    from wos_sim.assemble import expected_amount
    for hero, expected_rows in expected_by_hero.items():
        with testcase.subTest(hero=hero):
            unmatched = list(book.for_hero(hero))
            testcase.assertEqual(
                len(unmatched), len(expected_rows),
                f"{hero}: SkillBook has {len(unmatched)} rows, expected {len(expected_rows)}")
            for expected in expected_rows:
                candidates = [
                    row for row in unmatched
                    if row.source == expected["source"] and row.side == expected["side"]
                    and row.receiver == expected["receiver"]
                    and row.attribute == expected["attribute"]
                    and row.damage_category == expected["damage_category"]
                ]
                testcase.assertEqual(
                    len(candidates), 1,
                    f"{hero} {expected['source']} {expected['side']}/"
                    f"{expected['receiver']}/{expected['attribute']}/"
                    f"{expected['damage_category']}: {len(candidates)} candidate rows")
                row = candidates[0]
                unmatched.remove(row)
                with testcase.subTest(hero=hero, source=expected["source"],
                                      side=expected["side"], receiver=expected["receiver"],
                                      attribute=expected["attribute"],
                                      channel=expected["damage_category"]):
                    testcase.assertEqual(row.context, expected["context"])
                    testcase.assertEqual(row.mechanic, expected["mechanic"])
                    testcase.assertEqual(row.specific_target, expected["specific_target"])
                    testcase.assertEqual(row.probability, expected["probability"])
                    testcase.assertEqual(row.frequency, expected["frequency"])
                    testcase.assertEqual(row.trigger_unit, expected["trigger_unit"])
                    testcase.assertEqual(row.duration, expected["duration"])
                    testcase.assertEqual(row.duration_unit, expected["duration_unit"])
                    testcase.assertEqual(row.category, expected["category"])
                    # no Gen-17 row names a scaling basis (workbook column Q)
                    testcase.assertIsNone(row.multiplier)
                    if expected["amount_per_proc"] is None:
                        testcase.assertIsNone(row.amount_per_proc)
                    else:
                        testcase.assertAlmostEqual(
                            row.amount_per_proc, expected["amount_per_proc"], places=6)
                    # every Gen-17 average is exact, so the stored amount and the
                    # engine's expected_amount both equal the table to 6 places
                    testcase.assertAlmostEqual(row.amount, expected["amount"], places=6)
                    testcase.assertAlmostEqual(
                        expected_amount(row), expected["amount"], places=6)
            testcase.assertEqual(unmatched, [], f"{hero}: unexpected extra rows {unmatched}")


_G17_TROOPS = (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN)


def _g17_run(lead_class, hero, seed=103, max_turns=4000, own_formation=None,
             enemy_formation=None):
    """Build a 2M-troop rally against a 2M garrison with `hero` leading
    `lead_class`, then run the real simulate_turns with per-turn recording."""
    own = _g16_side("rally", {lead_class: hero}, total=2_000_000)
    enemy = _g16_side("garrison", {}, panel_val=5.01, total=2_000_000)
    if own_formation is not None:
        own.formation = own_formation
    if enemy_formation is not None:
        enemy.formation = enemy_formation
    con = _g16_build(own, enemy)
    defs, merged = _g16_defs(con, {"rate": 3.0})
    res, rec = _g16_run_recorded(con, defs, merged, seed=seed, max_turns=max_turns)
    return con, defs, merged, res, rec


def _g17_skill(defs, hero, slot):
    return next(s for s in defs if s.owner == hero and s.slot == slot)


def _g17_proc_turns(res, hero, slot):
    return {r.turn for r in res.turn_log
            if any(p["name"] == hero and p["slot"] == slot for p in r.procs)}


def _g17_kills(res, hero):
    tel = res.skill_telemetry["attacker"]["heroes"]
    return {sk["slot"]: sk["kills"]
            for sk in next(h for h in tel if h["hero"] == hero)["skills"]}


def _g17_packet_inputs(con, defs):
    own_units = pvp_turn_engine._clone_units(con.attacker_units)
    enemy_units = pvp_turn_engine._clone_units(con.defender_units)
    mods0 = _g16_passive(con, defs)
    pp = dict(pvp_turn_engine.BEST_PARAMS)
    pp.update(pvp_turn_engine.TURN_PARAMS)
    return own_units, enemy_units, mods0, pp


class TestGen17Encoding(unittest.TestCase):
    """Pin every SkillBook field + the roster stat block for the Gen-17 trio,
    so a wrong sign/side/receiver/cadence/channel/magnitude in
    loader._SUPPLEMENTAL_SKILL_ROWS / _SUPPLEMENTAL_HEROES fails here first."""

    def test_row_counts_per_hero_and_source_catch_dropped_rows(self):
        from wos_sim.loader import _SUPPLEMENTAL_SKILL_ROWS
        counts = {}
        for row in _SUPPLEMENTAL_SKILL_ROWS:
            if row[0] in _G17_EXPECTED:
                key = (row[0], row[1])
                counts[key] = counts.get(key, 0) + 1
        self.assertEqual(counts, _G17_ROW_COUNTS)
        for hero, expected_rows in _G17_EXPECTED.items():
            expected_total = sum(n for (h, _s), n in _G17_ROW_COUNTS.items() if h == hero)
            self.assertEqual(len(expected_rows), expected_total, hero)

    def test_all_34_gen17_rows_match_the_expected_table_field_by_field(self):
        self.assertEqual(sum(len(rows) for rows in _G17_EXPECTED.values()), 34)
        _g17_assert_rows_match(self, load_skill_book(), _G17_EXPECTED)

    def test_gen17_supplemental_hero_stats_and_troop_types(self):
        from wos_sim.loader import _SUPPLEMENTAL_HEROES
        for hero, (troop, atk_def, leth_hp) in _G17_STATS.items():
            with self.subTest(hero=hero):
                actual_troop, gen, values = _SUPPLEMENTAL_HEROES[hero]
                self.assertEqual(actual_troop, troop)
                self.assertEqual(gen, "17")
                self.assertAlmostEqual(values[StatType.ATTACK], atk_def, places=6)
                self.assertAlmostEqual(values[StatType.DEFENSE], atk_def, places=6)
                self.assertAlmostEqual(values[StatType.LETHALITY], leth_hp, places=6)
                self.assertAlmostEqual(values[StatType.HEALTH], leth_hp, places=6)

    def test_a_hero_missing_from_the_generations_file_is_noted_with_its_own_generation(self):
        # load_hero_profiles falls back on _SUPPLEMENTAL_HEROES for a hero that
        # hero_generations.json does not list; the fallback's note said "Gen-15" whatever
        # the hero's generation. The avatar folder is a temporary one: nothing tracked is written.
        import tempfile
        from unittest import mock

        from wos_sim import loader
        with (tempfile.TemporaryDirectory() as scratch,
              mock.patch.object(loader, "_catalog_heroes", return_value={})):
            profiles = loader.load_hero_profiles(avatar_dir=Path(scratch))
        for hero, generation in (("Aiden", "17"), ("Bertha", "17"), ("Eleanor", "17"),
                                 ("Seigel", "16"), ("Hank", "15")):
            with self.subTest(hero=hero):
                self.assertEqual(profiles[hero].generation, generation)
                self.assertEqual(profiles[hero].notes,
                                 f"Supplemental Gen-{generation} profile from official wiki.")
                self.assertIsNone(profiles[hero].avatar_path)


class TestGen17EngineSemantics(unittest.TestCase):
    """Behavioural pin for the Gen-17 passive, chance, timed and strike-count
    skills through the real build -> skill defs -> simulate_turns seam."""

    # ---- Aiden -----------------------------------------------------------
    def test_aiden_skill2_is_a_passive_attack_and_defense_buff_on_all_classes(self):
        con, defs, _merged, _res, _rec = _g17_run("Infantry", "Aiden", max_turns=2)
        self.assertTrue(_g17_skill(defs, "Aiden", "skill_2").is_passive)
        mods = _g16_passive(con, defs)
        for troop in _G17_TROOPS:
            self.assertAlmostEqual(mods.skill_stat[("attacker", troop, A)], 0.15, places=9)
            self.assertAlmostEqual(mods.skill_stat[("attacker", troop, D)], 0.10, places=9)
            self.assertAlmostEqual(mods.stat_increment("defender", troop, A), 0.0, places=12)
            self.assertAlmostEqual(mods.stat_increment("defender", troop, D), 0.0, places=12)

    def test_aiden_skill3_fires_on_even_turns_only_for_one_turn(self):
        _con, defs, _merged, res, rec = _g17_run("Infantry", "Aiden")
        s3 = _g17_skill(defs, "Aiden", "skill_3")
        self.assertFalse(s3.is_passive)
        self.assertFalse(s3.deals_damage)
        self.assertEqual(_skill_frequency(s3), 2.0)
        self.assertEqual(_skill_trigger_unit(s3), TriggerUnit.TURNS)
        self.assertEqual(s3.start_turn, 2)
        last = max(turn for turn, _m, _f in rec)
        self.assertGreater(last, 4)
        for turn, mods, _fronts in rec:
            want = 0.65 if turn % 2 == 0 else 0.15
            for troop in _G17_TROOPS:
                with self.subTest(turn=turn, troop=troop):
                    self.assertAlmostEqual(
                        mods.skill_stat.get(("attacker", troop, A), 0.0), want, places=9)
        self.assertEqual(_g17_proc_turns(res, "Aiden", "skill_3"),
                         set(range(2, last + 1, 2)))

    def test_aiden_skill1_is_one_side_wide_40_percent_roll_for_one_turn(self):
        _con, defs, _merged, res, rec = _g17_run("Infantry", "Aiden")
        s1 = _g17_skill(defs, "Aiden", "skill_1")
        self.assertFalse(s1.is_passive)
        self.assertFalse(s1.deals_damage)
        self.assertIsNone(_skill_frequency(s1))
        self.assertAlmostEqual(pvp_turn_engine._skill_probability(s1), 0.4)
        self.assertIs(pvp_turn_engine._is_per_attack_effect(s1), False)
        s1_turns = _g17_proc_turns(res, "Aiden", "skill_1")
        self.assertTrue(s1_turns)
        self.assertLess(len(s1_turns), len(rec))
        for turn, mods, _fronts in rec:
            want = 0.60 if turn in s1_turns else 0.10
            for troop in _G17_TROOPS:
                with self.subTest(turn=turn, troop=troop):
                    self.assertAlmostEqual(
                        mods.skill_stat.get(("attacker", troop, D), 0.0), want, places=9)
            self.assertFalse(any(k[0] == "defender" for k in mods.skill_stat), turn)
        procs = turns = 0
        for seed in range(200, 240):
            _c, _d, _m, res_n, rec_n = _g17_run("Infantry", "Aiden", seed=seed, max_turns=60)
            procs += len(_g17_proc_turns(res_n, "Aiden", "skill_1"))
            turns += len(rec_n)
        self.assertGreater(procs / turns, 0.35)
        self.assertLess(procs / turns, 0.45)

    def test_aiden_skills_1_and_3_go_on_without_infantry(self):
        # A buff with no packet of its own needs some of the side's troops to stand,
        # not the hero's own class: the engine's rule, Gisela S2's as well
        # (PATCH_NOTES 2026-12-09, "reported, not changed")
        _con, _defs, _merged, res, rec = _g17_run(
            "Infantry", "Aiden", max_turns=60,
            own_formation={"Infantry": 0.0, "Lancer": 0.5, "Marksman": 0.5})
        last = max(turn for turn, _m, _f in rec)
        self.assertGreater(last, 4)
        s1_turns = _g17_proc_turns(res, "Aiden", "skill_1")
        self.assertTrue(s1_turns)
        self.assertLess(len(s1_turns), last)
        self.assertEqual(_g17_proc_turns(res, "Aiden", "skill_3"),
                         set(range(2, last + 1, 2)))
        for turn, mods, _fronts in rec:
            for troop in (TroopType.LANCER, TroopType.MARKSMAN):
                with self.subTest(turn=turn, troop=troop):
                    self.assertAlmostEqual(
                        mods.skill_stat.get(("attacker", troop, D), 0.0),
                        0.60 if turn in s1_turns else 0.10, places=9)
                    self.assertAlmostEqual(
                        mods.skill_stat.get(("attacker", troop, A), 0.0),
                        0.65 if turn % 2 == 0 else 0.15, places=9)

    # ---- Bertha ----------------------------------------------------------
    def test_bertha_skill1_is_a_passive_lethality_buff_on_all_classes(self):
        con, defs, _merged, _res, _rec = _g17_run("Lancer", "Bertha", max_turns=2)
        self.assertTrue(_g17_skill(defs, "Bertha", "skill_1").is_passive)
        mods = _g16_passive(con, defs)
        for troop in _G17_TROOPS:
            self.assertAlmostEqual(mods.skill_stat[("attacker", troop, L)], 0.25, places=9)
            self.assertAlmostEqual(mods.stat_increment("defender", troop, L), 0.0, places=12)

    def test_bertha_skill2_packet_every_second_lancer_strike_and_marksman_attack_that_turn(self):
        con, defs, _merged, res, rec = _g17_run("Lancer", "Bertha")
        s2 = _g17_skill(defs, "Bertha", "skill_2")
        self.assertTrue(s2.deals_damage)
        self.assertEqual(_skill_frequency(s2), 2.0)
        self.assertEqual(_skill_trigger_unit(s2), TriggerUnit.STRIKES)
        self.assertEqual(pvp_turn_engine._direct_trigger_troops(s2), [TroopType.LANCER])
        s2_turns = _g17_proc_turns(res, "Bertha", "skill_2")
        self.assertTrue(s2_turns)
        self.assertTrue(all(turn % 2 == 0 for turn in s2_turns))
        self.assertEqual(sorted(s2_turns)[:3], [2, 4, 6])
        for turn, mods, _fronts in rec:
            want = 0.30 if turn in s2_turns else 0.0
            with self.subTest(turn=turn):
                self.assertAlmostEqual(
                    mods.skill_stat.get(("attacker", TroopType.MARKSMAN, A), 0.0), want,
                    places=9)
                for troop in (TroopType.INFANTRY, TroopType.LANCER):
                    self.assertAlmostEqual(
                        mods.skill_stat.get(("attacker", troop, A), 0.0), 0.0, places=9)
        kills = _g17_kills(res, "Bertha")
        self.assertGreater(kills.get("skill_2", 0), 0)
        self.assertEqual(kills.get("skill_1", 0), 0)
        self.assertEqual(kills.get("skill_3", 0), 0)
        own_units, enemy_units, mods0, pp = _g17_packet_inputs(con, defs)
        p2 = pvp_turn_engine._skill_packets(s2, [TroopType.LANCER], own_units, enemy_units,
                                            mods0, pp, 1.0, 1.0, 1.0, 1.0)
        self.assertEqual(len(p2), 1)
        self.assertEqual(p2[0].source_troop, TroopType.LANCER)
        self.assertEqual(p2[0].target_mode, "front")
        base = pvp_turn_engine._base_packets("attacker", own_units, enemy_units, mods0, pp,
                                             1.0, 1.0, 1.0, 1.0)
        lancer_base = next(p for p in base if p.source_troop == TroopType.LANCER)
        self.assertAlmostEqual(p2[0].magnitude / lancer_base.magnitude,
                               1.25 * pp.get("K_skill", 1.0), places=9)

    def test_bertha_skill3_lifts_lancer_damage_on_both_channels_and_weakens_the_enemy_front_every_turn(self):
        con, defs, _merged, res, rec = _g17_run("Lancer", "Bertha")
        s3 = _g17_skill(defs, "Bertha", "skill_3")
        self.assertFalse(s3.deals_damage)
        self.assertFalse(s3.is_passive)
        self.assertEqual(_skill_frequency(s3), 1.0)
        self.assertEqual(_skill_trigger_unit(s3), TriggerUnit.STRIKES)
        own_units, enemy_units, mods0, pp = _g17_packet_inputs(con, defs)
        self.assertEqual(
            pvp_turn_engine._skill_packets(s3, [TroopType.LANCER], own_units, enemy_units,
                                           mods0, pp, 1.0, 1.0, 1.0, 1.0), [])
        fronts_seen = set()
        for turn, mods, fronts in rec:
            with self.subTest(turn=turn):
                lancer = ("attacker", TroopType.LANCER)
                self.assertAlmostEqual(mods.normal_dd_mult.get(lancer, 1.0), 1.6, places=9)
                self.assertAlmostEqual(mods.skill_dd_mult.get(lancer, 1.0), 1.6, places=9)
                for channel in (DamageCategory.NORMAL, DamageCategory.SKILLS):
                    self.assertAlmostEqual(
                        mods.dd_factor("attacker", TroopType.LANCER, channel), 1.6, places=9)
                for troop in (TroopType.INFANTRY, TroopType.MARKSMAN):
                    self.assertEqual(mods.normal_dd_mult.get(("attacker", troop), 1.0), 1.0)
                    self.assertEqual(mods.skill_dd_mult.get(("attacker", troop), 1.0), 1.0)
                front = fronts["defender"]
                if front is None:
                    continue
                fronts_seen.add(front)
                for troop in _G17_TROOPS:
                    want = 1.25 if troop == front else 1.0
                    self.assertAlmostEqual(
                        mods.normal_dt_mult.get(("defender", troop), 1.0), want, places=9)
                    self.assertAlmostEqual(
                        mods.skill_dt_mult.get(("defender", troop), 1.0), want, places=9)
        self.assertGreater(len(fronts_seen), 1)
        self.assertEqual(s3.triggers, len(rec))
        # always on: its triggers are counted, and the replay log never names it
        # (the display rule for always-on skills, as for Ahmose S3)
        self.assertEqual(_g17_proc_turns(res, "Bertha", "skill_3"), set())
        # Skill 3 lifts Skill 2's packet as it lifts the normal attack: under a fire
        # turn's modifiers each is 1.6 (damage dealt, its own channel) x 1.25 (the
        # weakened front) of what it is under the passive modifiers alone
        s2 = _g17_skill(defs, "Bertha", "skill_2")
        mods_turn1 = next(mods for turn, mods, _fronts in rec if turn == 1)

        def lancer_packet_and_strike(mods):
            packets = pvp_turn_engine._skill_packets(
                s2, [TroopType.LANCER], own_units, enemy_units, mods, pp, 1.0, 1.0, 1.0, 1.0)
            strikes = pvp_turn_engine._base_packets(
                "attacker", own_units, enemy_units, mods, pp, 1.0, 1.0, 1.0, 1.0)
            return packets[0].magnitude, next(
                p.magnitude for p in strikes if p.source_troop == TroopType.LANCER)

        lifted_packet, lifted_strike = lancer_packet_and_strike(mods_turn1)
        plain_packet, plain_strike = lancer_packet_and_strike(mods0)
        self.assertAlmostEqual(lifted_packet / plain_packet, 1.6 * 1.25, places=9)
        self.assertAlmostEqual(lifted_strike / plain_strike, 1.6 * 1.25, places=9)

    def test_bertha_skills_2_and_3_need_lancers(self):
        _con, _defs, _merged, res, rec = _g17_run(
            "Lancer", "Bertha", max_turns=60,
            own_formation={"Infantry": 0.5, "Lancer": 0.0, "Marksman": 0.5})
        self.assertTrue(rec)
        self.assertEqual(_g17_proc_turns(res, "Bertha", "skill_2"), set())
        for turn, mods, fronts in rec:
            with self.subTest(turn=turn):
                lancer = ("attacker", TroopType.LANCER)
                self.assertEqual(mods.normal_dd_mult.get(lancer, 1.0), 1.0)
                self.assertEqual(mods.skill_dd_mult.get(lancer, 1.0), 1.0)
                front = fronts["defender"]
                if front is not None:
                    self.assertEqual(mods.normal_dt_mult.get(("defender", front), 1.0), 1.0)
                self.assertAlmostEqual(
                    mods.skill_stat.get(("attacker", TroopType.MARKSMAN, A), 0.0), 0.0,
                    places=9)
                # the passive Skill 1 does not need Lancers
                self.assertAlmostEqual(
                    mods.skill_stat.get(("attacker", TroopType.INFANTRY, L), 0.0), 0.25,
                    places=9)

    # ---- Eleanor ---------------------------------------------------------
    def test_eleanor_skill1_cuts_enemy_defense_on_all_classes(self):
        con, defs, _merged, _res, _rec = _g17_run("Marksman", "Eleanor", max_turns=2)
        self.assertTrue(_g17_skill(defs, "Eleanor", "skill_1").is_passive)
        mods = _g16_passive(con, defs)
        for troop in _G17_TROOPS:
            self.assertAlmostEqual(mods.cut_stat[("defender", troop, D)], 0.25, places=9)
            self.assertAlmostEqual(
                mods.stat_increment("defender", troop, D), 1.0 / 1.25 - 1.0, places=9)
            self.assertNotIn(("attacker", troop, D), mods.cut_stat)

    def test_eleanor_skill2_is_one_50_percent_roll_per_marksman_attack_with_two_packets(self):
        con, defs, _merged, res, rec = _g17_run("Marksman", "Eleanor")
        s2 = _g17_skill(defs, "Eleanor", "skill_2")
        self.assertTrue(s2.deals_damage)
        self.assertIsNone(_skill_frequency(s2))
        self.assertAlmostEqual(pvp_turn_engine._skill_probability(s2), 0.5)
        self.assertEqual(pvp_turn_engine._direct_trigger_troops(s2), [TroopType.MARKSMAN])
        self.assertIs(pvp_turn_engine._is_per_attack_effect(s2), False)
        own_units, enemy_units, mods0, pp = _g17_packet_inputs(con, defs)
        p2 = pvp_turn_engine._skill_packets(s2, [TroopType.MARKSMAN], own_units, enemy_units,
                                            mods0, pp, 1.0, 1.0, 1.0, 1.0)
        self.assertEqual(len(p2), 2)
        for packet in p2:
            self.assertEqual(packet.source_troop, TroopType.MARKSMAN)
            self.assertEqual(packet.target_mode, "front")
        self.assertAlmostEqual(p2[1].magnitude / p2[0].magnitude, 0.4, places=9)
        strike = pvp_turn_engine._damage_for(
            own_units[TroopType.MARKSMAN], pvp_turn_engine._front(enemy_units),
            pvp_turn_engine._front(own_units), "attacker", "defender", mods0, pp, 1.0,
            DamageCategory.SKILLS)
        self.assertAlmostEqual(p2[0].magnitude / strike, 1.0 * pp.get("K_skill", 1.0),
                               places=9)
        marksman = ("attacker", TroopType.MARKSMAN)
        for turn, mods, _fronts in rec:
            with self.subTest(turn=turn):
                # the second row is a packet, not a damage-dealt status
                self.assertEqual(mods.normal_dd_mult.get(marksman, 1.0), 1.0)
                self.assertEqual(mods.skill_dd_mult.get(marksman, 1.0), 1.0)
        self.assertGreater(_g17_kills(res, "Eleanor").get("skill_2", 0), 0)
        procs = turns = 0
        for seed in range(300, 340):
            _c, _d, _m, res_n, rec_n = _g17_run("Marksman", "Eleanor", seed=seed, max_turns=60)
            procs += len(_g17_proc_turns(res_n, "Eleanor", "skill_2"))
            turns += len(rec_n)
        self.assertGreater(procs / turns, 0.45)
        self.assertLess(procs / turns, 0.55)

    def test_eleanor_skill3_strikes_enemy_marksmen_every_second_marksman_strike(self):
        con, defs, _merged, res, rec = _g17_run("Marksman", "Eleanor")
        s3 = _g17_skill(defs, "Eleanor", "skill_3")
        self.assertTrue(s3.deals_damage)
        self.assertEqual(_skill_frequency(s3), 2.0)
        self.assertEqual(_skill_trigger_unit(s3), TriggerUnit.STRIKES)
        self.assertEqual(pvp_turn_engine._direct_trigger_troops(s3), [TroopType.MARKSMAN])
        own_units, enemy_units, mods0, pp = _g17_packet_inputs(con, defs)
        p3 = pvp_turn_engine._skill_packets(s3, [TroopType.MARKSMAN], own_units, enemy_units,
                                            mods0, pp, 1.0, 1.0, 1.0, 1.0)
        self.assertEqual(len(p3), 1)
        self.assertEqual(p3[0].target_mode, "backline")
        self.assertEqual(tuple(p3[0].target_types), (TroopType.MARKSMAN,))
        strike = pvp_turn_engine._damage_for(
            own_units[TroopType.MARKSMAN], enemy_units[TroopType.MARKSMAN],
            pvp_turn_engine._front(own_units), "attacker", "defender", mods0, pp, 1.0,
            DamageCategory.SKILLS)
        self.assertAlmostEqual(p3[0].magnitude / strike, 0.6 * pp.get("K_skill", 1.0),
                               places=9)
        s3_turns = _g17_proc_turns(res, "Eleanor", "skill_3")
        self.assertTrue(s3_turns)
        self.assertTrue(all(turn % 2 == 0 for turn in s3_turns))
        self.assertEqual(sorted(s3_turns)[:3], [2, 4, 6])
        self.assertGreater(_g17_kills(res, "Eleanor").get("skill_3", 0), 0)
        turn2_fronts = [fronts for turn, _m, fronts in rec if turn == 2]
        self.assertEqual(turn2_fronts[0]["defender"], TroopType.INFANTRY)

    def test_eleanor_skill3_deals_nothing_when_the_enemy_has_no_marksmen(self):
        con, defs, _merged, res, _rec = _g17_run(
            "Marksman", "Eleanor",
            enemy_formation={"Infantry": 0.5, "Lancer": 0.5, "Marksman": 0.0})
        kills = _g17_kills(res, "Eleanor")
        self.assertEqual(kills.get("skill_3", 0), 0)
        self.assertGreater(kills.get("skill_2", 0), 0)
        # the skill still triggers on its turns (counted, and logged for the replay);
        # only its packet is empty
        s3_turns = _g17_proc_turns(res, "Eleanor", "skill_3")
        self.assertTrue(s3_turns)
        self.assertTrue(all(turn % 2 == 0 for turn in s3_turns))
        own_units, enemy_units, mods0, pp = _g17_packet_inputs(con, defs)
        s3 = _g17_skill(defs, "Eleanor", "skill_3")
        self.assertEqual(
            pvp_turn_engine._skill_packets(s3, [TroopType.MARKSMAN], own_units, enemy_units,
                                           mods0, pp, 1.0, 1.0, 1.0, 1.0), [])
        self.assertEqual(s3.triggers, len(s3_turns))

    def test_eleanor_without_marksmen_skill3_never_triggers_and_skill2_rolls_for_nothing(self):
        # Skill 3 is counted in Marksman strikes and never triggers without Marksmen.
        # The chance skill still rolls once a turn: a hero's skill is alive while any
        # of the side's troops stand (the engine's rule, Viveca S2's as well;
        # PATCH_NOTES 2026-12-09, "reported, not changed"). Its triggers are counted
        # and logged for the replay, and it kills nothing.
        _con, defs, _merged, res, rec = _g17_run(
            "Marksman", "Eleanor", max_turns=60,
            own_formation={"Infantry": 0.5, "Lancer": 0.5, "Marksman": 0.0})
        self.assertTrue(rec)
        kills = _g17_kills(res, "Eleanor")
        self.assertEqual(_g17_proc_turns(res, "Eleanor", "skill_3"), set())
        self.assertEqual(_g17_skill(defs, "Eleanor", "skill_3").triggers, 0)
        self.assertEqual(kills.get("skill_3", 0), 0)
        s2_turns = _g17_proc_turns(res, "Eleanor", "skill_2")
        self.assertTrue(s2_turns)
        self.assertLess(len(s2_turns), len(rec))
        self.assertEqual(_g17_skill(defs, "Eleanor", "skill_2").triggers, len(s2_turns))
        self.assertEqual(kills.get("skill_2", 0), 0)
        for turn, mods, _fronts in rec:
            for troop in _G17_TROOPS:
                with self.subTest(turn=turn, troop=troop):
                    # the passive Skill 1 does not need Marksmen
                    self.assertAlmostEqual(
                        mods.cut_stat.get(("defender", troop, D), 0.0), 0.25, places=9)

    # ---- widgets and joiners ---------------------------------------------
    def test_gen17_widgets_are_scoped_to_the_right_role_and_attribute(self):
        cases = [
            ("Aiden", "Infantry", "garrison", "Attack", A),
            ("Bertha", "Lancer", "garrison", "Lethality", L),
            ("Eleanor", "Marksman", "rally", "Lethality", L),
        ]
        for hero, cls, own_role, _attr_name, stat_enum in cases:
            with self.subTest(hero=hero):
                other_role = "rally" if own_role == "garrison" else "garrison"
                own = _g16_side(own_role, {cls: hero}, widgets_in_panel=False)
                enemy = _g16_side(other_role, {}, panel_val=5.01, widgets_in_panel=False)
                con = _g16_build(own, enemy)
                defs, _merged = _g16_defs(con)
                widget_defs = [s for s in defs if s.owner == hero and s.slot == "widget"]
                self.assertEqual(len(widget_defs), 1)
                own_side = "attacker" if own_role == "rally" else "defender"
                mods = _g16_passive(con, defs)
                for troop in _G17_TROOPS:
                    # widget rows form the SPECIAL pile (raw profiles only)
                    self.assertAlmostEqual(
                        mods.special_stat.get((own_side, troop, stat_enum)), 0.15, places=9)

                # never appears on the opposite role
                own_wrong = _g16_side(other_role, {cls: hero}, widgets_in_panel=False)
                enemy_wrong = _g16_side(own_role, {}, panel_val=5.01, widgets_in_panel=False)
                con_wrong = _g16_build(own_wrong, enemy_wrong)
                defs_wrong, _ = _g16_defs(con_wrong)
                self.assertEqual(
                    [s for s in defs_wrong if s.owner == hero and s.slot == "widget"], [])

                # never a widget def when the widget is folded into the panel
                own_panel = _g16_side(own_role, {cls: hero}, widgets_in_panel=True)
                con_panel = _g16_build(own_panel, enemy)
                defs_panel, _ = _g16_defs(con_panel)
                self.assertEqual(
                    [s for s in defs_panel if s.owner == hero and s.slot == "widget"], [])

    def test_gen17_trio_as_joiners_only_emit_skill_1(self):
        own = _g16_side("rally", {}, ["Aiden", "Bertha", "Eleanor"], widgets_in_panel=False)
        enemy = _g16_side("garrison", {}, panel_val=5.01)
        con = _g16_build(own, enemy)
        defs, _merged = _g16_defs(con)
        joiner_defs = [(s.owner, s.slot) for s in defs if s.role == "joiner"
                       and s.owner in ("Aiden", "Bertha", "Eleanor")]
        self.assertEqual(sorted(joiner_defs),
                         [("Aiden", "skill_1"), ("Bertha", "skill_1"), ("Eleanor", "skill_1")])
        mods = _g16_passive(con, defs)
        for troop in _G17_TROOPS:
            self.assertAlmostEqual(mods.skill_stat[("attacker", troop, L)], 0.25, places=9)
            self.assertAlmostEqual(mods.cut_stat[("defender", troop, D)], 0.25, places=9)
            # Aiden Skill 1 is a chance skill, never a passive Defense entry
            self.assertNotIn(("attacker", troop, D), mods.skill_stat)

    def test_gen17_skills_act_for_a_garrison_captain_as_for_a_rally_captain(self):
        """Every Gen-17 skill row is stored for both roles (context All); only the
        widgets are tied to one. Leading the garrison against the same troops, a
        captain's three skills hold the rows they hold in a rally, the passive
        piles and stat cuts sit on the mirrored side, and every skill triggers:
        the cadence skills on the same turns, the two chance skills on some turns."""
        mirror = {"attacker": "defender", "defender": "attacker"}
        chance = {("Aiden", "skill_1"), ("Eleanor", "skill_2")}
        slots = ("skill_1", "skill_2", "skill_3")
        for hero, cls in (("Aiden", "Infantry"), ("Bertha", "Lancer"), ("Eleanor", "Marksman")):
            rally = _g16_build(_g16_side("rally", {cls: hero}, total=2_000_000),
                               _g16_side("garrison", {}, panel_val=5.01, total=2_000_000))
            garrison = _g16_build(_g16_side("garrison", {cls: hero}, total=2_000_000),
                                  _g16_side("rally", {}, panel_val=5.01, total=2_000_000))
            rally_defs, rally_merged = _g16_defs(rally, {"rate": 3.0})
            garrison_defs, garrison_merged = _g16_defs(garrison, {"rate": 3.0})
            for slot in slots:
                with self.subTest(hero=hero, slot=slot, check="rows"):
                    attacking = _g17_skill(rally_defs, hero, slot)
                    defending = _g17_skill(garrison_defs, hero, slot)
                    self.assertEqual((attacking.side, defending.side), ("attacker", "defender"))
                    self.assertTrue(attacking.rows)
                    self.assertEqual(defending.rows, attacking.rows)
            as_attacker = _g16_passive(rally, rally_defs)
            as_defender = _g16_passive(garrison, garrison_defs)
            for pile in ("skill_stat", "cut_stat"):
                with self.subTest(hero=hero, pile=pile):
                    self.assertEqual(
                        getattr(as_defender, pile),
                        {(mirror[side], troop, stat): value
                         for (side, troop, stat), value in getattr(as_attacker, pile).items()})
            self.assertTrue(as_defender.skill_stat or as_defender.cut_stat, hero)
            rally_res, _rally_rec = _g16_run_recorded(
                rally, rally_defs, rally_merged, seed=103, max_turns=12)
            garrison_res, garrison_rec = _g16_run_recorded(
                garrison, garrison_defs, garrison_merged, seed=103, max_turns=12)
            self.assertEqual(len(garrison_rec), 12)
            told = next(h for h in garrison_res.skill_telemetry["defender"]["heroes"]
                        if h["hero"] == hero)["skills"]
            self.assertEqual([skill["slot"] for skill in told], list(slots))
            for skill in told:
                slot = skill["slot"]
                with self.subTest(hero=hero, slot=slot, check="triggers"):
                    self.assertGreaterEqual(skill["triggers"], 1)
                    turns = _g17_proc_turns(garrison_res, hero, slot)
                    if (hero, slot) in chance:
                        self.assertTrue(turns)
                        self.assertLess(len(turns), 12)
                    else:
                        self.assertEqual(turns, _g17_proc_turns(rally_res, hero, slot))


class TestAhmoseLadder20260929(unittest.TestCase):
    """Pins the two Ahmose S1 facts measured on 2026-09-29 (Norah_Ahmose ladder,
    Type-1 Gatot-clock battles, wos_sim/data/experiments/Norah_Ahmose_2026-09-29):
    the skill fires every 5 turns starting on turn 5 (673 turns -> 134 fires,
    705 -> 141), and duplicate copies of the skill share ONE status - 1, 2 and
    3 copies all gave 673 turns, a Lv2 captain + 2 Lv1 joiners equalled the Lv2
    captain alone (705) - while every copy still logs its own triggers."""

    def _ahmose_def(self, role, ordinal):
        book = load_skill_book()
        rows = tuple(row for row in book.for_hero("Ahmose")
                     if row.source == SkillSource.SKILL_1)
        return _make_hero_skill("Ahmose", SkillSource.SKILL_1, rows,
                                "defender", role, TroopType.INFANTRY, ordinal)

    def _stacks(self):
        return {troop: TypeStack(troop, 12, 100_000, 100_000, {}, 100)
                for troop in TroopType}

    def test_fires_every_five_turns_from_turn_five(self):
        skill = self._ahmose_def("captain", 0)
        self.assertEqual(_skill_frequency(skill), 5.0)
        self.assertEqual(skill.start_turn, 5)
        stacks = self._stacks()
        rng = random.Random(0)
        for turns, expected in ((673, 134), (705, 141)):
            fired = [t for t in range(1, turns + 1)
                     if _trigger_count_for_skill(skill, t, stacks, 0, rng, {})]
            self.assertEqual(fired[:3], [5, 10, 15])
            self.assertEqual(len(fired), expected, turns)

    def test_duplicate_copies_share_one_status_window(self):
        captain = self._ahmose_def("captain", 0)
        joiner_1 = self._ahmose_def("joiner", 1)
        joiner_2 = self._ahmose_def("joiner", 2)
        stacks = self._stacks()

        def dt_after(copies):
            active = []
            for skill in copies:
                pvp_turn_engine._add_active_effect(
                    active, pvp_turn_engine._ActiveEffect(skill, 6, 7))
            mods = pvp_turn_engine._build_mods(
                pvp_turn_engine._Mods(), active, 6, stacks, stacks)
            return len(active), mods.normal_dt.get(("defender", TroopType.INFANTRY), 0.0)

        n1, dt1 = dt_after([captain])
        n3, dt3 = dt_after([captain, joiner_1, joiner_2])
        self.assertEqual(n1, 1)
        self.assertEqual(n3, 1)                       # one status, not three
        self.assertAlmostEqual(dt3, dt1)              # 1 copy == 3 copies
        self.assertLess(dt1, 0.0)                     # and it is applied
        # a copy from the OTHER side is a different status
        other = _make_hero_skill("Ahmose", SkillSource.SKILL_1, captain.rows,
                                 "attacker", "captain", TroopType.INFANTRY, 0)
        self.assertNotEqual(pvp_turn_engine._status_key(other),
                            pvp_turn_engine._status_key(captain))

    def test_every_copy_still_logs_its_own_triggers(self):
        copies = [self._ahmose_def("captain", 0), self._ahmose_def("joiner", 1),
                  self._ahmose_def("joiner", 2)]
        simulate_turns(
            [_unit(TroopType.INFANTRY)], [_unit(TroopType.INFANTRY)], copies,
            params={"rate": 0.0}, rng=random.Random(0), max_turns=20)
        self.assertEqual([c.triggers for c in copies], [4, 4, 4])   # turns 5,10,15,20 each

if __name__ == "__main__":
    unittest.main()
