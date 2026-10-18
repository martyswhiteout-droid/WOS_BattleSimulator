"""Per-attack chance skills affect THAT ATTACK ONLY (owner rule, Martin, 2026-10-01).

A hero skill worded "all troops' attack has an X% chance of ..." (or "grants all
troops an X% chance of ...") is ATTACK based, not turn based: when it procs it
affects that attack only. Until 2026-10-01 the turn engine rolled such skills per
attacking class (correct, matches the measured trigger counts) but turned ANY
class's proc of a modifier-row skill with no multi-turn duration into ONE
side-wide status for the whole turn: with three classes alive Mia S1 and S2 were
live on 83-84 % of turns, Flora S1 on 79 %, and Reina S2 (20 % chance to dodge
normal attacks) made her whole side immune to ALL damage on 46 % of turns.
See PATCH_NOTES.md 2026-10-01 and the guardrail above
``pvp_turn_engine._is_per_attack_effect``.

What is pinned here
  1. the catalog sweep: exactly Mia S1, Flora S1 and Reina S2 are per-attack
     effects; Mia S2 is stored as direct damage exactly like Molly S2; the
     multi-turn per-attack statuses (Greg S2, Alonso S2, Rufus S3: "for 2
     turns") are not touched;
  2. Mia S1 / Flora S1: since 2026-10-18 TARGET CURSES (pvp_turn_engine.
     TARGET_CURSE_SKILLS, MEASURED form, cross-class coverage SUPPORTED by 8A):
     a class that rolled curses the struck class for the rest of the turn, so
     its hits and those of every class attacking after it carry the +50 % on
     both damage channels; no damage-taken status is ever put on the enemy and
     nothing goes into the damage-dealt pile. (2026-10-01 to 2026-10-17: the
     rolling class's own normal attack only, never because ANOTHER class rolled.)
  3. Reina S2: only a class that rolled the dodge takes no NORMAL damage; the
     skill channel still lands; the front class takes ~80 % of the no-skill
     normal damage;
  4. duplicate copies (several joiners of one hero) share one status per turn:
     the classes that rolled are UNIONED, a class's attack is affected once;
  5. no-change proof: lineups without Mia / Flora / Reina (including the
     multi-turn per-attack statuses and the per-attack bursts) reproduce numbers
     captured from the engine exactly (re-recorded after each deliberate change,
     last 2026-10-18; see the comment above the fingerprints);
  6. the displayed-win% joiner fold of Flora S1: unchanged; since 2026-10-18 it
     sits below the engine's cross-class expectation (a display gap, recorded).

The dice are NOT touched by the fix: the proc rolls below are checked against
the raw random stream, so same seed => same rolls => same trigger counters.
"""
import random
import unittest
from collections import Counter, defaultdict
from dataclasses import replace
from functools import lru_cache

from wos_sim import pvp_turn_engine as te
from wos_sim.loader import load_hero_roster, load_skill_book
from wos_sim.models import DamageCategory, SkillAttribute, SkillSource, TroopType
from wos_sim.predictor import construct, winprob
from wos_sim.predictor.profiles import ClassQuality, Matchup, SideProfile
from wos_sim.pvp_engine import A, D, H, L, Unit

INF, LAN, MAR = TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN
CLASSES = (INF, LAN, MAR)
SLOTS = {"skill_1": SkillSource.SKILL_1, "skill_2": SkillSource.SKILL_2,
         "skill_3": SkillSource.SKILL_3, "widget": SkillSource.WIDGET}
NORMAL, SKILLS = DamageCategory.NORMAL, DamageCategory.SKILLS
SEED = 20261001
TURNS = 2000

_PARAMS = dict(te.BEST_PARAMS)
_PARAMS.update(te.TURN_PARAMS)


@lru_cache(maxsize=1)
def _roster():
    return load_hero_roster()


def _hero_class(hero):
    entry = _roster().get(hero)
    return entry.troop_type if entry is not None else INF


def _unit(troop, n=100_000, tier=11.0):
    return Unit(troop, tier, float(n), {A: 100.0, D: 100.0, L: 100.0, H: 100.0}, 100.0)


def _skill(hero, slot, side="attacker", role="captain", ordinal=0):
    source = SLOTS[slot]
    rows = tuple(r for r in load_skill_book().for_hero(hero) if r.source == source)
    assert rows, (hero, slot)
    troop = _hero_class(hero) if role == "captain" else None
    return te._make_hero_skill(hero, source, rows, side, role, troop, ordinal)


def _run_recorded(skills, turns, seed):
    """Run the REAL simulate_turns with rate=0 (nobody dies: all three classes
    stay alive and every skill rolls for all three every turn), recording the
    mods of every turn and the classes each skill's roll returned."""
    mods_by_turn, rolled = {}, defaultdict(dict)
    orig_build, orig_trigger = te._build_mods, te._trigger_count_for_skill

    def build(base, active, turn, a, d, dependents=None):
        mods = orig_build(base, active, turn, a, d, dependents)
        mods_by_turn[turn] = mods
        return mods

    def trigger(skill, turn, *args, **kwargs):
        out = orig_trigger(skill, turn, *args, **kwargs)
        rolled[turn][skill.source_id] = frozenset(t for t in out if t is not None)
        return out

    te._build_mods, te._trigger_count_for_skill = build, trigger
    try:
        res = te.simulate_turns([_unit(t) for t in CLASSES], [_unit(t) for t in CLASSES],
                                skills, params={"rate": 0.0}, rng=random.Random(seed),
                                max_turns=turns)
    finally:
        te._build_mods, te._trigger_count_for_skill = orig_build, orig_trigger
    assert res.turns == turns and len(mods_by_turn) == turns
    return res, mods_by_turn, rolled


class _Damage:
    """Per-class damage multiplier of a turn's mods, computed with the engine's
    own _damage_for against a no-skill baseline (all stacks alive, rate-free)."""

    def __init__(self):
        self.a = te._clone_units([_unit(t) for t in CLASSES])
        self.d = te._clone_units([_unit(t) for t in CLASSES])
        self._base = {}

    def ratio(self, mods, src_side, src_troop, channel):
        if src_side == "attacker":
            src_stacks, tgt_stacks, tgt_side = self.a, self.d, "defender"
        else:
            src_stacks, tgt_stacks, tgt_side = self.d, self.a, "attacker"
        front, own_front = te._front(tgt_stacks), te._front(src_stacks)
        src = src_stacks[src_troop]
        key = (src_side, src_troop, channel)
        if key not in self._base:
            self._base[key] = te._damage_for(src, front, own_front, src_side, tgt_side,
                                             te._Mods(), _PARAMS, 1.0, channel)
        got = te._damage_for(src, front, own_front, src_side, tgt_side, mods, _PARAMS,
                             1.0, channel)
        return got / self._base[key]


def _enemy_dt_status_keys(mods):
    """Every damage-taken entry keyed on the DEFENDER side (an enemy-wide
    status would live here)."""
    return [k for table in (mods.normal_dt, mods.skill_dt, mods.normal_dt_mult,
                            mods.skill_dt_mult) for k in table if k[0] == "defender"]


class TestCatalogSweep(unittest.TestCase):
    def _all_skills(self, role):
        book = load_skill_book()
        for hero in sorted(book.heroes()):
            for slot, source in SLOTS.items():
                rows = tuple(r for r in book.for_hero(hero) if r.source == source)
                if not rows:
                    continue
                troop = _hero_class(hero) if role == "captain" else None
                yield hero, slot, te._make_hero_skill(hero, source, rows, "attacker",
                                                      role, troop, 0)

    def test_per_attack_effect_set_is_exactly_mia_s1_flora_s1_reina_s2(self):
        hits = {(hero, slot) for hero, slot, skill in self._all_skills("captain")
                if te._is_per_attack_effect(skill)}
        self.assertEqual(
            hits, {("Mia", "skill_1"), ("Flora", "skill_1"), ("Reina", "skill_2")},
            "a NEW per-attack effect appeared (or one vanished): decide its scope "
            "deliberately (_apply_per_attack_row_to_mods) before updating this set")

    def test_joiner_role_classifies_the_same_way(self):
        # a joiner only brings Skill 1; the classification must not depend on the role
        hits = {(hero, slot) for hero, slot, skill in self._all_skills("joiner")
                if slot == "skill_1" and te._is_per_attack_effect(skill)}
        self.assertEqual(hits, {("Mia", "skill_1"), ("Flora", "skill_1")})

    def test_multi_turn_per_attack_statuses_are_not_per_attack_effects(self):
        # still ROLLED per attacking class, but the text gives a duration: genuine
        # multi-turn statuses, unchanged by the 2026-10-01 fix.
        for hero, slot in (("Greg", "skill_2"), ("Alonso", "skill_2"), ("Rufus", "skill_3")):
            with self.subTest(hero=hero, slot=slot):
                skill = _skill(hero, slot)
                prob = te._skill_probability(skill)
                self.assertLess(prob, 1.0)
                self.assertTrue(te._uses_per_attack_probability(skill, prob))
                self.assertTrue(te._skill_has_modifier_rows(skill))
                self.assertEqual(te._skill_duration(skill), 2)       # "for 2 turns"
                self.assertFalse(te._is_per_attack_effect(skill))
                self.assertEqual(
                    te._effect_procced_classes(skill, list(CLASSES)), frozenset())

    def test_same_wording_direct_damage_skills_are_not_per_attack_effects(self):
        for hero, slot in (("Molly", "skill_2"), ("Alonso", "skill_3"),
                           ("Philly", "skill_2"), ("Gregory", "skill_2"),
                           ("Mia", "skill_2")):
            with self.subTest(hero=hero, slot=slot):
                skill = _skill(hero, slot)
                self.assertTrue(skill.deals_damage)
                self.assertFalse(te._skill_has_modifier_rows(skill))
                self.assertFalse(te._is_per_attack_effect(skill))

    def test_mia_skill_2_is_a_direct_damage_proc_exactly_like_molly_skill_2(self):
        mia, molly = _skill("Mia", "skill_2"), _skill("Molly", "skill_2")

        def shape(skill):
            return sorted((replace(r, hero="X") for r in skill.rows),
                          key=lambda r: r.receiver.value)

        # field for field identical (only the hero differs): Friend / Damage Dealt /
        # Chance-based p 0.5, +50 % per proc, category Both, on all three classes
        self.assertEqual(shape(mia), shape(molly))
        self.assertEqual(
            {(r.attribute, r.side.value, r.probability, r.amount_per_proc,
              r.damage_category) for r in mia.rows},
            {(SkillAttribute.DAMAGE_DEALT, "Friend", 0.5, 0.5, DamageCategory.BOTH)})
        for skill in (mia, molly):
            self.assertTrue(skill.deals_damage)
            self.assertFalse(te._skill_has_modifier_rows(skill))
            self.assertEqual(te._direct_trigger_troops(skill), list(CLASSES))
            self.assertTrue(all(te._row_is_direct_damage_for_skill(r, skill.rows)
                                for r in skill.rows))
        # real-report evidence it is a direct-damage proc: pvp_t12_report_005
        # skill_kill_oracle lists Mia's 2nd skill with 23 triggers and 32,814 kills.

    def test_reina_skill_2_dodge_is_normal_channel_only(self):
        rows = _skill("Reina", "skill_2", side="defender").rows
        self.assertEqual({r.receiver.value for r in rows}, {"Infantry", "Lancer", "Marksman"})
        for r in rows:
            self.assertEqual(r.attribute, SkillAttribute.DAMAGE_TAKEN)
            self.assertEqual(r.side.value, "Friend")
            self.assertEqual(r.damage_category, NORMAL)
            self.assertEqual(r.probability, 0.2)
            self.assertEqual(r.amount_per_proc, -1.0)


class TestCurseSkills(unittest.TestCase):
    """Mia S1 (TARGET receiver) and Flora S1 (class receivers) are TARGET CURSES since
    2026-10-18 (pvp_turn_engine.TARGET_CURSE_SKILLS; the form MEASURED on M06 / M07, the
    cross-class coverage SUPPORTED by 8A = B00024; register row 7): a class that rolled curses
    the struck class for the REST of the turn - its own hits and those of every class attacking
    after it (Infantry -> Lancer -> Marksman, ASSUMED) on that class are x1.5 (the catalog's
    level-5 row), on the normal AND the skill channel, once. Nothing goes into the damage-dealt
    pile and no status is put on the enemy. Until 2026-10-18 the per-attack guardrail gave +50 %
    to the rolling class's own NORMAL attack only (bursts untouched); the dice are unchanged.
    More: test_measured_rules_2026_10_18.py (the L3 factors x1.15 / x1.225 / x1.2625)."""

    def _check(self, hero, targets_of):
        skill = _skill(hero, "skill_1")
        self.assertTrue(te._is_per_attack_effect(skill))
        prob = te._skill_probability(skill)
        self.assertEqual(prob, 0.5)
        _res, mods_by_turn, rolled = _run_recorded([skill], TURNS, SEED)
        dmg, raw = _Damage(), random.Random(SEED)
        boosted, partial, expected_triggers = Counter(), 0, 0
        for turn in range(1, TURNS + 1):
            mods = mods_by_turn[turn]
            # the dice are the raw stream, one draw per alive class in class order
            expected = frozenset(c for c in CLASSES if raw.random() < prob)
            rolled_now = rolled[turn][skill.source_id]
            self.assertEqual(rolled_now, expected, f"turn {turn}: dice moved")
            expected_triggers += len(expected)
            # every class attacks (rate 0): the first class that rolled and every class after it
            covered = set(te._curse_covered(rolled_now, CLASSES))
            ups = set()
            for cls in CLASSES:
                r_norm = dmg.ratio(mods, "attacker", cls, NORMAL)
                r_skill = dmg.ratio(mods, "attacker", cls, SKILLS)
                self.assertAlmostEqual(r_skill, r_norm, places=9)    # the bursts carry it too
                if abs(r_norm - 1.5) < 1e-9:
                    ups.add(cls)
                else:
                    self.assertAlmostEqual(r_norm, 1.0, places=9, msg=f"turn {turn} {cls}")
            self.assertEqual(ups, covered, f"turn {turn}")
            for cls in ups:
                boosted[cls] += 1
            partial += 0 < len(ups) < len(CLASSES)
            # nothing is put on the enemy (the old whole-side status lived here) and nothing
            # goes into the damage-dealt pile (the 2026-10-01 guardrail's reading)
            self.assertEqual(_enemy_dt_status_keys(mods), [], f"turn {turn}")
            self.assertEqual(dict(mods.normal_dd_target), {}, f"turn {turn}")
            self.assertEqual(dict(mods.skill_dd_target), {}, f"turn {turn}")
            # the curse is keyed on the covered classes and the row's receiver(s) only
            curses = {(k[1], k[2]) for k in mods.normal_curse if k[0] == "attacker"}
            self.assertEqual(curses, {(c, t) for c in covered for t in targets_of(mods)})
            self.assertEqual(set(mods.skill_curse), set(mods.normal_curse))
        self.assertEqual(skill.triggers, expected_triggers)
        # the k-th class in the attack order is covered on 1 - (1 - p)^k of the turns
        for k, cls in enumerate(CLASSES, start=1):
            self.assertAlmostEqual(boosted[cls] / TURNS, 1 - 0.5 ** k, delta=0.05, msg=str(cls))
        self.assertGreater(partial / TURNS, 0.30)     # P({M} or {L, M} covered) = 0.375

    def test_mia_skill_1_curses_the_enemy_front_from_the_first_rolling_class_on(self):
        # TARGET receiver -> the enemy front class (Infantry while it lives)
        self._check("Mia", lambda mods: (INF,))

    def test_flora_skill_1_curses_every_enemy_class_from_the_first_rolling_class_on(self):
        self._check("Flora", lambda mods: CLASSES)

    @staticmethod
    def _stacks():
        astat = {A: 100.0, D: 100.0, L: 100.0, H: 100.0}
        own = {t: te.TypeStack(t, 11, 100_000, 100_000, dict(astat), 100.0) for t in CLASSES}
        enemy = {t: te.TypeStack(t, 11, 100_000, 100_000, dict(astat), 100.0) for t in CLASSES}
        return own, enemy

    @staticmethod
    def _turn(effects, own, enemy, base=None):
        """One turn's mods as simulate_turns builds them: the statuses, then the curses (every
        alive class attacks)."""
        mods = te._build_mods(base or te._Mods(), effects, 1, own, enemy)
        te._apply_target_curses(mods, effects, 1, own, enemy, {
            "attacker": te._attacking_classes(own, set()),
            "defender": te._attacking_classes(enemy, set())})
        return mods

    def test_mia_skill_1_target_follows_the_enemy_front_when_infantry_is_dead(self):
        skill = _skill("Mia", "skill_1")
        own, enemy = self._stacks()
        enemy[INF].n = 0.0
        effect = te._ActiveEffect(skill, 1, 1, frozenset({MAR}))
        statuses = te._build_mods(te._Mods(), [effect], 1, own, enemy)
        self.assertEqual(dict(statuses.normal_curse), {})       # the statuses leave the curse alone
        mods = self._turn([effect], own, enemy)
        self.assertEqual(set(mods.normal_curse), {("attacker", MAR, LAN)})
        self.assertAlmostEqual(mods.normal_curse[("attacker", MAR, LAN)], 1.5)
        self.assertEqual(dict(mods.normal_dd_target), {})
        self.assertEqual(_enemy_dt_status_keys(mods), [])

    def test_the_curse_composes_multiplicatively_with_other_damage_dealt(self):
        skill = _skill("Mia", "skill_1")
        own, enemy = self._stacks()
        base = te._Mods()
        base.add_dd("attacker", LAN, 0.20)            # a passive +20 % damage dealt
        with_proc = self._turn([te._ActiveEffect(skill, 1, 1, frozenset({LAN}))], own, enemy, base)
        probe = _Damage()
        self.assertAlmostEqual(probe.ratio(base, "attacker", LAN, NORMAL), 1.20, places=9)
        self.assertAlmostEqual(probe.ratio(with_proc, "attacker", LAN, NORMAL),
                               1.20 * 1.50, places=9)
        self.assertAlmostEqual(probe.ratio(with_proc, "attacker", LAN, SKILLS),
                               1.20 * 1.50, places=9)

    def test_a_class_attacking_before_the_roll_is_not_cursed_one_after_it_is(self):
        skill = _skill("Flora", "skill_1")
        own, enemy = self._stacks()
        mods = self._turn([te._ActiveEffect(skill, 1, 1, frozenset({LAN}))], own, enemy)
        probe = _Damage()
        self.assertAlmostEqual(probe.ratio(mods, "attacker", LAN, NORMAL), 1.5, places=9)
        self.assertAlmostEqual(probe.ratio(mods, "attacker", INF, NORMAL), 1.0, places=9)
        self.assertAlmostEqual(probe.ratio(mods, "attacker", MAR, NORMAL), 1.5, places=9)


class TestReinaDodge(unittest.TestCase):
    """Reina S2: 20 % chance to dodge NORMAL attacks, stored as Friend Damage
    Taken -100 % per proc on all three classes."""

    def setUp(self):
        self.skill = _skill("Reina", "skill_2", side="defender")
        self.assertTrue(te._is_per_attack_effect(self.skill))

    def test_only_a_class_that_rolled_the_dodge_takes_no_normal_damage(self):
        _res, mods_by_turn, rolled = _run_recorded([self.skill], TURNS, SEED)
        dmg, raw = _Damage(), random.Random(SEED)
        immune, whole_side, some_not_all, front_ratio = Counter(), 0, 0, 0.0
        for turn in range(1, TURNS + 1):
            mods = mods_by_turn[turn]
            expected = frozenset(c for c in CLASSES if raw.random() < 0.2)
            rolled_now = rolled[turn][self.skill.source_id]
            self.assertEqual(rolled_now, expected, f"turn {turn}: dice moved")
            dodging = {c for c in CLASSES
                       if mods.normal_dt_mult.get(("defender", c), 1.0) == 0.0}
            self.assertEqual(dodging, set(rolled_now), f"turn {turn}")
            for c in dodging:
                immune[c] += 1
            whole_side += len(dodging) == len(CLASSES)
            some_not_all += 0 < len(dodging) < len(CLASSES)
            # the SKILL channel is never touched: a dodge is for normal attacks only
            for c in CLASSES:
                self.assertEqual(mods.skill_dt_mult.get(("defender", c), 1.0), 1.0)
            for src in CLASSES:
                self.assertAlmostEqual(dmg.ratio(mods, "attacker", src, SKILLS), 1.0, places=9)
            # damage into the defender FRONT class (Infantry): 0 iff Infantry rolled
            front = dmg.ratio(mods, "attacker", INF, NORMAL)
            self.assertAlmostEqual(front, 0.0 if INF in dodging else 1.0, places=9)
            front_ratio += front
        for c in CLASSES:
            self.assertAlmostEqual(immune[c] / TURNS, 0.20, delta=0.04, msg=str(c))
        # the front class takes ~80 % of its no-skill normal damage (expected)
        self.assertAlmostEqual(front_ratio / TURNS, 0.80, delta=0.04)
        # the old bug: the WHOLE side immune on ~46-50 % of turns; now 0.2^3 = 0.8 %
        self.assertLess(whole_side / TURNS, 0.03)
        self.assertGreater(some_not_all / TURNS, 0.40)
        self.assertEqual(self.skill.triggers, sum(immune.values()))

    def test_packets_into_a_dodging_front_are_zero_and_into_a_non_dodging_front_land(self):
        astat = {A: 100.0, D: 100.0, L: 100.0, H: 100.0}
        a = {t: te.TypeStack(t, 11, 100_000, 100_000, dict(astat), 100.0) for t in CLASSES}
        d = {t: te.TypeStack(t, 11, 100_000, 100_000, dict(astat), 100.0) for t in CLASSES}
        # (an effect with NO rolled class would be the side-wide fallback, so "nobody
        # dodged" is the absence of an effect: the engine never adds an empty one)
        for dodging, front_lands in ((frozenset({INF}), False), (frozenset({LAN, MAR}), True),
                                     (None, True)):
            with self.subTest(dodging=sorted(c.value for c in dodging or ())):
                effects = ([] if dodging is None
                           else [te._ActiveEffect(self.skill, 1, 1, dodging)])
                mods = te._build_mods(te._Mods(), effects, 1, a, d)
                packets = te._base_packets("attacker", a, d, mods, _PARAMS, 1.0, 1.0, 1.0, 1.0)
                self.assertEqual(len(packets), 3)
                for pkt in packets:
                    if front_lands:
                        self.assertGreater(pkt.magnitude, 0.0)
                    else:
                        self.assertEqual(pkt.magnitude, 0.0)


class TestDuplicateCopies(unittest.TestCase):
    """Several joiners of one hero share ONE status per turn (measured rule,
    Flora ladder 2026-09-30): the classes that rolled are unioned, so per class
    the chance of a roll is 1-(1-p)^k and the effect is never applied twice.
    Since 2026-10-18 Flora S1 is a target curse (TARGET_CURSE_SKILLS): the union
    is what the cross-class coverage reads (the first class in it and every class
    after it are covered)."""

    def _run(self, copies):
        skills = [_skill("Flora", "skill_1", role="joiner", ordinal=i) for i in range(copies)]
        self.assertEqual(len({te._status_key(s) for s in skills}), 1)    # one shared status
        _res, mods_by_turn, rolled = _run_recorded(skills, TURNS, SEED)
        dmg, raw = _Damage(), random.Random(SEED)
        boosted, rolled_any, per_copy_triggers = Counter(), Counter(), [0] * copies
        for turn in range(1, TURNS + 1):
            mods = mods_by_turn[turn]
            union = set()
            for i, skill in enumerate(skills):
                expected = frozenset(c for c in CLASSES if raw.random() < 0.5)
                self.assertEqual(rolled[turn][skill.source_id], expected, f"turn {turn} copy {i}")
                per_copy_triggers[i] += len(expected)
                union |= expected
            for cls in union:
                rolled_any[cls] += 1
            ups = set()
            for cls in CLASSES:
                r = dmg.ratio(mods, "attacker", cls, NORMAL)
                # +50 % once or not at all - NEVER twice (1.5 x 1.5 = 2.25)
                self.assertTrue(abs(r - 1.5) < 1e-9 or abs(r - 1.0) < 1e-9,
                                f"turn {turn} {cls}: ratio {r}")
                if r > 1.25:
                    ups.add(cls)
            self.assertEqual(ups, set(te._curse_covered(union, CLASSES)), f"turn {turn}")
            for cls in ups:
                boosted[cls] += 1
            self.assertEqual(_enemy_dt_status_keys(mods), [], f"turn {turn}")
        # every copy still logs its own triggers
        self.assertEqual([s.triggers for s in skills], per_copy_triggers)
        return ({c: rolled_any[c] / TURNS for c in CLASSES},
                {c: boosted[c] / TURNS for c in CLASSES})

    def test_two_flora_joiners_give_each_class_a_75_percent_chance_never_twice(self):
        rolls, covered = self._run(2)
        u = 1 - 0.5 ** 2                                    # a class's roll: either copy, 75 %
        for k, cls in enumerate(CLASSES, start=1):
            self.assertAlmostEqual(rolls[cls], u, delta=0.05, msg=str(cls))
            # covered when it or a class attacking before it rolled: 1 - (1 - u)^k
            self.assertAlmostEqual(covered[cls], 1 - (1 - u) ** k, delta=0.05, msg=str(cls))

    def test_captain_plus_two_flora_joiners_share_one_status(self):
        # the captain's Skill 1 and the joiners' Skill 1 are the same status key
        skills = [_skill("Flora", "skill_1", role="captain", ordinal=0),
                  _skill("Flora", "skill_1", role="joiner", ordinal=1),
                  _skill("Flora", "skill_1", role="joiner", ordinal=2)]
        self.assertEqual(len({te._status_key(s) for s in skills}), 1)

    def test_add_active_effect_unions_copies_that_fire_on_the_same_turn(self):
        c1 = _skill("Flora", "skill_1", role="joiner", ordinal=0)
        c2 = _skill("Flora", "skill_1", role="joiner", ordinal=1)
        active = []
        te._add_active_effect(active, te._ActiveEffect(c1, 4, 4, frozenset({INF})))
        te._add_active_effect(active, te._ActiveEffect(c2, 4, 4, frozenset({LAN, MAR})))
        self.assertEqual(len(active), 1)
        self.assertEqual(active[0].procced_classes, frozenset({INF, LAN, MAR}))
        self.assertEqual((active[0].starts_at, active[0].expires_after), (4, 4))

    def test_add_active_effect_never_leaks_classes_from_an_earlier_turn(self):
        c1 = _skill("Flora", "skill_1", role="joiner", ordinal=0)
        c2 = _skill("Flora", "skill_1", role="joiner", ordinal=1)
        active = []
        te._add_active_effect(active, te._ActiveEffect(c1, 4, 4, frozenset({INF})))
        # the next turn the copy rolls a DIFFERENT class: the stale entry is replaced
        te._add_active_effect(active, te._ActiveEffect(c1, 5, 5, frozenset({MAR})))
        self.assertEqual(len(active), 1)
        self.assertEqual(active[0].procced_classes, frozenset({MAR}))
        self.assertEqual(active[0].starts_at, 5)
        te._add_active_effect(active, te._ActiveEffect(c2, 5, 5, frozenset({LAN})))
        self.assertEqual(len(active), 1)
        self.assertEqual(active[0].procced_classes, frozenset({MAR, LAN}))

    def test_a_copy_from_the_other_side_is_a_separate_status(self):
        mine = _skill("Flora", "skill_1", side="attacker", role="joiner", ordinal=0)
        theirs = _skill("Flora", "skill_1", side="defender", role="joiner", ordinal=0)
        active = []
        te._add_active_effect(active, te._ActiveEffect(mine, 4, 4, frozenset({INF})))
        te._add_active_effect(active, te._ActiveEffect(theirs, 4, 4, frozenset({LAN})))
        self.assertEqual(len(active), 2)

    def test_multi_turn_statuses_still_refresh_through_the_generic_path(self):
        # Greg S2 ("for 2 turns") is NOT a per-attack effect: unchanged merge rule
        greg = _skill("Greg", "skill_2")
        active = []
        te._add_active_effect(active, te._ActiveEffect(greg, 1, 2))
        te._add_active_effect(active, te._ActiveEffect(greg, 2, 3))
        self.assertEqual(len(active), 1)
        self.assertEqual((active[0].starts_at, active[0].expires_after), (2, 3))
        self.assertEqual(active[0].procced_classes, frozenset())


class TestDiceAndProcDisplayUnchanged(unittest.TestCase):
    """The fix moves the SCOPE of the effect, never the dice: same seed => same
    rolls => same trigger counters and the same per-turn proc display."""

    def test_trigger_counters_and_proc_display_are_unchanged(self):
        # rate=0 -> no casualties, so the per-turn proc list is exactly "this skill fired
        # (any class rolled) this turn", as before the fix
        for hero, slot, prob, side in (("Mia", "skill_1", 0.5, "attacker"),
                                       ("Flora", "skill_1", 0.5, "attacker"),
                                       ("Reina", "skill_2", 0.2, "defender")):
            with self.subTest(hero=hero, slot=slot):
                skill = _skill(hero, slot, side=side)
                self.assertTrue(te._is_proc_display(skill))
                res, _mods, _rolled = _run_recorded([skill], 300, SEED)
                raw, fired_turns, triggers = random.Random(SEED), 0, 0
                for record in res.turn_log:
                    rolls = [raw.random() < prob for _ in CLASSES]
                    fired_turns += any(rolls)
                    triggers += sum(rolls)
                    expected = ([{"name": hero, "troop": "Lancer", "slot": slot,
                                  "role": "captain", "side": side, "kills": 0.0}]
                                if any(rolls) else [])
                    self.assertEqual(record.procs, expected, f"turn {record.turn}")
                self.assertGreater(fired_turns, 0)
                self.assertEqual(skill.triggers, triggers)


# Numbers captured from the PRE-change engine (git c41b128, 2026-10-01) with
# run_batch_construct(construct, n=6, seed=2026, params={"rate": 10.0}) on the
# lineups below. None of them contains Mia, Flora or Reina, so the post-change
# engine must reproduce them exactly (the dice, the statuses, the casualties).
# If an UNRELATED, deliberate engine change later moves them, regenerate them from
# the engine as it stands and say why in PATCH_NOTES.md - do not loosen the test.
# RE-RECORDED 2026-10-02 (PATCH_NOTES.md, hero stat skills in one pile at face
# value, captains' stat skills no longer hidden by a final panel): all three
# lineups carry captains / joiners with positive stat skills (Gatot, Dominic,
# Vulcanus, Rufus, Gregory, Hector ...), which the pile change legitimately moves.
# RE-RECORDED AGAIN 2026-10-02 (PATCH_NOTES.md, owner ruling "never apply fudge
# factors ever, use deterministic algorithms"): the stat channel lost its
# mod_gamma exponent and its floor, enemy stat cuts and self-penalties add inside
# one divisor, and damage-taken / damage-dealt cuts add inside one divisor per
# channel. All three lineups carry such cuts (Greg, Alonso, Rufus, Gregory,
# Vulcanus ...), so the batch results move; the dice, statuses and triggers are
# the same stream, only the damage arithmetic differs.
# The values below are the engine as of that change; the per-attack no-change
# property itself is still pinned by the catalog sweep and the other tests here.
# RE-RECORDED 2026-10-18 (PATCH_NOTES.md, the production engine's four measured
# rules): def_k is deleted (the defender now fires at the attacker's scale - no
# role term, MEASURED B00012 / B00014), Gatot S2 and Elif S3 carry no stat effect
# (a flat shield, negligible at army size, MEASURED 3A / 3B / 3C) and the cap is
# 1,500 turns with the defender winning. All three lineups move through the first
# rule (every battle has a defender firing), "statuses_and_bursts_B" and "joiners"
# also through the second (Gatot, Elif); no run comes near the cap. None of them
# contains Mia or Flora, so the target-curse rule moves nothing here; the dice,
# statuses and trigger rules are unchanged (the counts follow the shorter battles).
_NO_CHANGE_N, _NO_CHANGE_SEED, _NO_CHANGE_RATE = 6, 2026, 10.0
_ORIGINAL_ENGINE_FINGERPRINTS = {
    "statuses_and_bursts_A": {
        "wins": {"D": 6}, "turns": 542, "a_incap": 3600000.0, "d_incap": 722583.7412,
        "triggers": {
            "attacker:Greg:captain:skill_1": 106, "attacker:Greg:captain:skill_2": 347,
            "attacker:Greg:captain:skill_3": 6, "attacker:Gregory:captain:skill_1": 6,
            "attacker:Gregory:captain:skill_2": 380, "attacker:Gregory:captain:skill_3": 6,
            "attacker:Molly:captain:skill_1": 228, "attacker:Molly:captain:skill_2": 807,
            "attacker:Molly:captain:skill_3": 6, "defender:Alonso:captain:skill_1": 236,
            "defender:Alonso:captain:skill_2": 305, "defender:Alonso:captain:skill_3": 861,
            "defender:Hector:captain:skill_1": 196, "defender:Hector:captain:skill_2": 6,
            "defender:Hector:captain:skill_3": 405, "defender:Philly:captain:skill_1": 6,
            "defender:Philly:captain:skill_2": 417, "defender:Philly:captain:skill_3": 204}},
    "statuses_and_bursts_B": {
        "wins": {"A": 6}, "turns": 96, "a_incap": 2449272.7121, "d_incap": 3600000.0,
        "triggers": {
            "attacker:Jessie:captain:skill_1": 6, "attacker:Natalia:captain:skill_1": 44,
            "attacker:Natalia:captain:skill_2": 6, "attacker:Natalia:captain:skill_3": 6,
            "attacker:Rufus:captain:skill_1": 6, "attacker:Rufus:captain:skill_2": 96,
            "attacker:Rufus:captain:skill_3": 42, "defender:Dominic:captain:skill_1": 6,
            "defender:Dominic:captain:skill_2": 60, "defender:Dominic:captain:skill_3": 6,
            "defender:Gatot:captain:skill_1": 6, "defender:Gatot:captain:skill_2": 6,
            "defender:Gatot:captain:skill_3": 6, "defender:Vulcanus:captain:skill_1": 6,
            "defender:Vulcanus:captain:skill_2": 31, "defender:Vulcanus:captain:skill_3": 32}},
    "joiners": {
        "wins": {"D": 6}, "turns": 128, "a_incap": 3600000.0, "d_incap": 758036.6425,
        "triggers": {
            "attacker:Dominic:captain:skill_1": 6, "attacker:Dominic:captain:skill_2": 92,
            "attacker:Dominic:captain:skill_3": 6, "attacker:Gatot:captain:skill_1": 6,
            "attacker:Gatot:captain:skill_2": 6, "attacker:Gatot:captain:skill_3": 6,
            "attacker:Greg:joiner:skill_1": 26, "attacker:Gregory:joiner:skill_1": 6,
            "attacker:Molly:joiner:skill_1": 51, "attacker:Philly:joiner:skill_1": 6,
            "attacker:Vulcanus:captain:skill_1": 6, "attacker:Vulcanus:captain:skill_2": 41,
            "attacker:Vulcanus:captain:skill_3": 40, "defender:Alonso:joiner:skill_1": 54,
            "defender:Cara:captain:skill_1": 6, "defender:Cara:captain:skill_2": 6,
            "defender:Cara:captain:skill_3": 63, "defender:Elif:captain:skill_1": 6,
            "defender:Elif:captain:skill_2": 6, "defender:Elif:captain:skill_3": 128,
            "defender:Hector:joiner:skill_1": 48, "defender:Jessie:captain:skill_1": 6,
            "defender:Natalia:joiner:skill_1": 55, "defender:Rufus:joiner:skill_1": 6}},
}


def _side(role, leads, joiners, total=600_000, panel=5.0):
    classes = ("Infantry", "Lancer", "Marksman")
    stats = ("Attack", "Defense", "Lethality", "Health")
    return SideProfile(
        role=role, troops_total=total, panel={(c, s): panel for c in classes for s in stats},
        formation={"Infantry": 0.4, "Lancer": 0.3, "Marksman": 0.3},
        quality={c: ClassQuality(tier=6, fc=1, t12_stack=0) for c in classes},
        lead_heroes=dict(leads), joiners=list(joiners), widgets_in_panel=True)


_NO_CHANGE_LINEUPS = {
    # multi-turn per-attack statuses (Greg S2 own, Alonso S2 enemy, Rufus S3) and
    # per-attack bursts (Molly S2, Philly S2, Gregory S2) as captains
    "statuses_and_bursts_A": (
        _side("rally", {"Infantry": "Gregory", "Lancer": "Molly", "Marksman": "Greg"}, []),
        _side("garrison", {"Infantry": "Hector", "Lancer": "Philly", "Marksman": "Alonso"}, [])),
    "statuses_and_bursts_B": (
        _side("rally", {"Infantry": "Natalia", "Lancer": "Jessie", "Marksman": "Rufus"}, []),
        _side("garrison", {"Infantry": "Gatot", "Lancer": "Dominic", "Marksman": "Vulcanus"}, [])),
    # joiner flags with chance / passive Skill 1s
    "joiners": (
        _side("rally", {"Infantry": "Gatot", "Lancer": "Dominic", "Marksman": "Vulcanus"},
              ["Molly", "Philly", "Gregory", "Greg"]),
        _side("garrison", {"Infantry": "Elif", "Lancer": "Jessie", "Marksman": "Cara"},
              ["Alonso", "Rufus", "Hector", "Natalia"])),
}


class TestNoChangeWithoutMiaFloraReina(unittest.TestCase):
    """Skills that are not per-attack effects must behave bit-for-bit as before."""

    def test_lineups_contain_none_of_the_three_heroes(self):
        names = set()
        for own, enemy in _NO_CHANGE_LINEUPS.values():
            for profile in (own, enemy):
                names.update(h for h in profile.lead_heroes.values() if h)
                names.update(h for h in profile.joiners if h)
        self.assertFalse(names & {"Mia", "Flora", "Reina"})
        # ... and they do carry the multi-turn per-attack statuses and the bursts
        self.assertGreaterEqual(names, {"Greg", "Alonso", "Rufus", "Molly", "Philly", "Gregory"})

    def test_run_batch_results_match_the_pre_change_engine(self):
        for name, (own, enemy) in _NO_CHANGE_LINEUPS.items():
            with self.subTest(lineup=name):
                con = construct.build(Matchup(own, enemy), apply_legacy_skills=False)
                records = te.run_batch_construct(
                    con, n=_NO_CHANGE_N, seed=_NO_CHANGE_SEED,
                    params={"rate": _NO_CHANGE_RATE})
                got_triggers = Counter()
                for rec in records:
                    for side in ("attacker", "defender"):
                        for hero in rec.skill_telemetry[side]["heroes"]:
                            for skill in hero["skills"]:
                                got_triggers[f"{side}:{hero['hero']}:{hero['role']}:"
                                             f"{skill['slot']}"] += skill["triggers"]
                ref = _ORIGINAL_ENGINE_FINGERPRINTS[name]
                self.assertEqual(dict(Counter(r.winner for r in records)), ref["wins"])
                self.assertEqual(sum(r.turns for r in records), ref["turns"])
                self.assertAlmostEqual(
                    sum(sum(r.attacker_incap.values()) for r in records), ref["a_incap"],
                    delta=0.01)
                self.assertAlmostEqual(
                    sum(sum(r.defender_incap.values()) for r in records), ref["d_incap"],
                    delta=0.01)
                self.assertEqual(dict(got_triggers), ref["triggers"])


class TestDisplayFoldAgreesWithEngine(unittest.TestCase):
    """winprob._joiner_mults folds a chance joiner row as per-proc amount x union
    uptime 1-(1-p)^k on every class. From 2026-10-01 to 2026-10-17 that WAS the
    engine's expectation for Flora S1 (a class's normal attack carried +50 % with
    chance 1-(0.5)^k). (Mia S1's TARGET-receiver row is skipped by the fold - a
    pre-existing display gap, reported in PATCH_NOTES.md, not changed here.)

    2026-10-18 (PATCH_NOTES.md): the engine now carries the MEASURED target curse
    (TARGET_CURSE_SKILLS, cross-class coverage): a class attacking later in the
    turn is covered more often (with u = 1-(0.5)^k: the Infantry u, the Lancers
    1-(1-u)^2, the Marksmen 1-(1-u)^3), on both damage channels. The display fold
    is NOT changed (winprob's display logic was outside that change), so the
    engine's mean boost now sits ABOVE the fold - a display gap recorded for the
    owner. Pinned here: the fold's unchanged value, the engine's exact
    expectation, and the direction of the gap (the test keeps its old name)."""

    def test_flora_skill_1_joiner_fold_equals_the_engines_expected_normal_attack_boost(self):
        for k in (1, 2):
            with self.subTest(copies=k):
                skills = [_skill("Flora", "skill_1", role="joiner", ordinal=i)
                          for i in range(k)]
                mult = winprob._joiner_mults(skills)
                tough = [mult["defender"][c.value]["tough"] for c in CLASSES]
                self.assertEqual(len(set(round(t, 12) for t in tough)), 1)
                display_boost = 1.0 / tough[0]           # enemy toughness x1/(1+x) == our offence x(1+x)
                _res, mods_by_turn, _rolled = _run_recorded(skills, TURNS, SEED)
                dmg = _Damage()
                total = sum(dmg.ratio(mods_by_turn[t], "attacker", c, NORMAL)
                            for t in range(1, TURNS + 1) for c in CLASSES)
                engine_boost = total / (TURNS * len(CLASSES))
                u = 1 - 0.5 ** k
                self.assertAlmostEqual(display_boost, 1.0 + 0.5 * u, places=9)      # the fold, unchanged
                engine_expected = sum(1.0 + 0.5 * (1 - (1 - u) ** i) for i in (1, 2, 3)) / 3
                self.assertAlmostEqual(engine_boost, engine_expected, delta=0.02)
                self.assertGreater(engine_boost, display_boost)                     # the display gap


if __name__ == "__main__":
    unittest.main()
