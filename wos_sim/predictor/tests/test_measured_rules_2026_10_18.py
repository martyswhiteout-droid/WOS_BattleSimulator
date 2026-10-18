"""The four lab-MEASURED rules the production army engine (pvp_turn_engine, engine="turn") carries since 2026-10-18.

Owner approval 2026-10-18 ("Yes make the production changes now"); PATCH_NOTES.md 2026-10-18; register
ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md rows 7, 10, 28, 30; GAME_RULES.md s.6v "The gap tests of 2026-10-17".
No fitted number is added by any of them.

  1. NO ROLE TERM (row 30; the role swap 2-1 / 2-2 = B00012 / B00014, Type 1, identical casualties in both roles):
     TURN_PARAMS has no def_k; a perfect mirror loses the same troops on both sides, and an army loses the same troops
     whether it attacks or defends.
  2. GATOT S2 / ELIF S3 SHIELDS (row 10; 3A / 3B / 3C = B00015 / B00016 / B00018: a flat absorb once per turn for the
     whole class, independent of the shielded side's troop count, about 0.47 T1 Infantry a turn at Gatot L2):
     negligible at army size, so on the army path the two rows carry NO stat effect (no Defense bonus, no absorb); the
     skills keep their trigger cadence; Gatot S1 and S3 are unchanged; the catalog rows are untouched.
  3. THE 1,500-TURN CAP (row 28; B00007, B00021): both sides alive at the end of turn 1,500 -> the DEFENDER wins; a
     side wiped ON turn 1,500 is not capped.
  4. MIA S1 / FLORA S1 TARGET CURSES (row 7; form M06 / M07, coverage 8A = B00024 against S0 = B00003): a class whose
     attack rolled the curse curses the struck class for the REST of the turn; every later hit on it that turn by any
     friendly class (normal attack, extra attacks, troop and hero skill packets) is x (1 + x), once.  With Mia L3
     (p = 0.5, x = 0.30): a lone class x1.15; Infantry then Marksmen -> the Marksmen x1.225; three classes x1.2625.
"""
from __future__ import annotations

import itertools
import random
from dataclasses import replace
from fractions import Fraction

import pytest

from wos_sim import pvp_turn_engine as te
from wos_sim.loader import load_skill_book
from wos_sim.models import AffectingSide, DamageCategory, SkillAttribute, SkillSource, StatType, TriggerUnit, TroopType
from wos_sim.predictor import construct, summary, winprob
from wos_sim.predictor.profiles import ClassQuality, Matchup, SideProfile
from wos_sim.pvp_engine import A, D, H, L, Unit

INF, LAN, MAR = TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN
CLASSES = (INF, LAN, MAR)
NORMAL, SKILLS = DamageCategory.NORMAL, DamageCategory.SKILLS
OTHER = {"attacker": "defender", "defender": "attacker"}

_PARAMS = dict(te.BEST_PARAMS)
_PARAMS.update(te.TURN_PARAMS)


def _unit(troop, n=100_000, tier=11.0, attack=100.0, defense=100.0):
    return Unit(troop, tier, float(n), {A: attack, D: defense, L: 100.0, H: 100.0}, 100.0)


def _stacks(classes, n=100_000.0):
    return {t: te.TypeStack(t, 11, n, n, {A: 100.0, D: 100.0, L: 100.0, H: 100.0}, 100.0) for t in classes}


def _profile(role, leads, joiners=()):
    classes = ("Infantry", "Lancer", "Marksman")
    stats = ("Attack", "Defense", "Lethality", "Health")
    return SideProfile(
        role=role, troops_total=300_000, panel={(c, s): 5.0 for c in classes for s in stats},
        formation={"Infantry": 0.4, "Lancer": 0.3, "Marksman": 0.3},
        quality={c: ClassQuality(tier=10, fc=5, t12_stack=0) for c in classes},
        lead_heroes=dict(leads), joiners=list(joiners), widgets_in_panel=True)


# =========================================================================== 1. no role term
def test_turn_params_carry_no_role_term():
    """def_k (the defender's x0.45, fitted 2026-07-08) is gone; def_ed stays inert at 1.0."""
    assert "def_k" not in te.TURN_PARAMS
    assert te.TURN_PARAMS.get("def_ed", 1.0) == 1.0


def test_a_perfect_mirror_loses_the_same_troops_on_both_sides():
    res = te.simulate_turns([_unit(t) for t in CLASSES], [_unit(t) for t in CLASSES], [],
                            params={"rate": 1.0}, rng=random.Random(0), max_turns=5)
    for t in CLASSES:
        assert res.a_incap[t] == pytest.approx(res.d_incap[t], rel=1e-12)
    assert sum(res.a_incap.values()) > 0.0


def test_an_army_loses_the_same_troops_whether_it_attacks_or_defends():
    """The role swap (2-1 / 2-2): the same two armies, roles exchanged, give identical casualties."""
    x = [_unit(INF, 120_000), _unit(LAN, 60_000), _unit(MAR, 90_000)]
    y = [_unit(INF, 150_000, attack=130.0), _unit(MAR, 40_000, defense=80.0)]
    x_attacks = te.simulate_turns(x, y, [], params={"rate": 1.0}, rng=random.Random(0), max_turns=4)
    y_attacks = te.simulate_turns(y, x, [], params={"rate": 1.0}, rng=random.Random(0), max_turns=4)
    for t in (INF, LAN, MAR):
        assert x_attacks.a_incap[t] == pytest.approx(y_attacks.d_incap[t], rel=1e-12)
    for t in (INF, MAR):
        assert x_attacks.d_incap[t] == pytest.approx(y_attacks.a_incap[t], rel=1e-12)


# =========================================================================== 2. the shields
def _shield_construct():
    rally = _profile("rally", {"Infantry": "Elif", "Lancer": "Dominic", "Marksman": "Vulcanus"})
    garrison = _profile("garrison", {"Infantry": "Gatot", "Lancer": "Jessie", "Marksman": "Cara"})
    con = construct.build(Matchup(rally, garrison), apply_legacy_skills=False)
    return con, te.skill_defs_from_matchup(con)


def _def(defs, side, hero, slot):
    found = [s for s in defs if s.side == side and s.owner == hero and s.slot == slot]
    assert len(found) == 1, (side, hero, slot)
    return found[0]


def test_the_shield_skills_keep_their_cadence_and_carry_no_stat_row():
    _con, defs = _shield_construct()
    assert te.SHIELD_SKILLS == {("gatot", "skill_2"), ("elif", "skill_3")}
    gatot2 = _def(defs, "defender", "Gatot", "skill_2")
    elif3 = _def(defs, "attacker", "Elif", "skill_3")
    for skill in (gatot2, elif3):
        assert skill.rows == ()
        assert len(skill.cadence_rows) == 1
        row = skill.cadence_rows[0]
        # the catalog still codes the proxy (+30 % Infantry Defense): the data is untouched, the engine ignores it
        assert (row.side, row.receiver.value, row.attribute, row.amount) == (
            AffectingSide.FRIEND, "Infantry", SkillAttribute.DEFENSE, 0.3)
        assert not skill.deals_damage
    assert gatot2.is_passive                                # a static row in the catalog: one trigger, as before
    assert not elif3.is_passive                             # per Infantry strike, as before
    assert te._skill_frequency(elif3) == 1.0 and te._skill_trigger_unit(elif3) == TriggerUnit.STRIKES
    assert not te._should_track_active_effect(elif3, {})
    # S1 and S3 keep their rows
    gatot1 = _def(defs, "defender", "Gatot", "skill_1")
    gatot3 = _def(defs, "defender", "Gatot", "skill_3")
    assert [(r.attribute, r.amount) for r in gatot1.rows] == [(SkillAttribute.DEFENSE, 0.3)]
    assert {(r.side, r.attribute, r.amount) for r in gatot3.rows} == {
        (AffectingSide.FOE, SkillAttribute.ATTACK, -0.25)}
    raw = [r for r in load_skill_book().for_hero("Gatot") if r.source == SkillSource.SKILL_2]
    assert [(r.attribute, r.amount) for r in raw] == [(SkillAttribute.DEFENSE, 0.3)]


def test_gatot_s2_adds_no_infantry_defense_on_the_army_path():
    con, defs = _shield_construct()
    a, d = te._clone_units(con.attacker_units), te._clone_units(con.defender_units)
    mods = te._passive_mods(defs, a, d)
    # Gatot S1 +30 % only (it was +60 % with the S2 proxy)
    assert mods.skill_stat[("defender", INF, StatType.DEFENSE)] == pytest.approx(0.30, abs=1e-12)
    # the display fold reads the same skill defs: S1's x1.30 on the Infantry's toughness, nothing for S2
    gatot = [s for s in defs if s.side == "defender" and s.owner == "Gatot"]
    mult = winprob._joiner_mults(gatot)
    assert mult["defender"]["Infantry"]["tough"] == pytest.approx(1.30, abs=1e-12)


def test_elif_s3_counts_its_triggers_and_never_lifts_defense():
    con, defs = _shield_construct()
    seen = []
    orig = te._build_mods

    def build(*args, **kwargs):
        mods = orig(*args, **kwargs)
        seen.append(mods.skill_stat.get(("attacker", INF, StatType.DEFENSE), 0.0))
        return mods
    te._build_mods = build
    try:
        res = te.simulate_turns(con.attacker_units, con.defender_units, defs, params={"rate": 0.0},
                                rng=random.Random(0), max_turns=12)
    finally:
        te._build_mods = orig
    elif3 = _def(defs, "attacker", "Elif", "skill_3")
    assert elif3.triggers == 12                             # one per Infantry strike, nothing dies at rate 0
    assert res.turns == 12
    # Elif S2's passive +10 % Defense is all the attacker's Infantry Defense pile ever holds
    assert seen and all(v == pytest.approx(0.10, abs=1e-12) for v in seen)


# =========================================================================== 3. the 1,500-turn cap
def test_both_sides_alive_after_turn_1500_the_defender_wins():
    """Nobody can die (rate 0); the attacker outnumbers the defender ten to one and still loses at the cap."""
    assert te.CAP_TURNS == 1500
    res = te.simulate_turns([_unit(INF, 1_000_000)], [_unit(INF, 100_000)], [], params={"rate": 0.0},
                            rng=random.Random(0))
    assert (res.turns, res.winner) == (1500, "D")
    assert res.a_survivors[INF] > res.d_survivors[INF] > 0.0


def _per_turn_damage():
    one = te.simulate_turns([_unit(INF)], [_unit(INF, 10**12, attack=0.0)], [], params={"rate": 1.0},
                            rng=random.Random(0), max_turns=1)
    return one.d_incap[INF]


def test_a_side_wiped_on_turn_1500_is_not_capped():
    """The defender deals nothing; the attacker removes the same X a turn (fire_mode start). A defender of 1,499.5 X
    dies ON turn 1,500 -> the attacker wins at 1,500; one of 1,500.5 X is alive after it -> the defender wins."""
    x = _per_turn_damage()
    assert x > 0.0
    wiped = te.simulate_turns([_unit(INF)], [_unit(INF, 1499.5 * x, attack=0.0)], [], params={"rate": 1.0},
                              rng=random.Random(0))
    assert (wiped.turns, wiped.winner) == (1500, "A")
    held = te.simulate_turns([_unit(INF)], [_unit(INF, 1500.5 * x, attack=0.0)], [], params={"rate": 1.0},
                             rng=random.Random(0))
    assert (held.turns, held.winner) == (1500, "D")
    assert held.d_survivors[INF] > 0.0 and held.a_survivors[INF] > 0.0


def test_a_capped_battle_is_a_defender_win_downstream():
    """The batch records carry winner "D" at 1,500 turns, and the forecast counts them as the defender's wins."""
    rally = _profile("rally", {"Infantry": "Jessie"})
    garrison = _profile("garrison", {"Infantry": "Jessie"})
    con = construct.build(Matchup(rally, garrison), apply_legacy_skills=False)
    records = te.run_batch_construct(con, n=3, seed=0, params={"rate": 0.0})
    assert {(r.winner, r.turns) for r in records} == {("D", 1500)}
    own_attacks = summary.summarize(records, own_is_attacker=True)
    own_defends = summary.summarize(records, own_is_attacker=False)
    assert own_attacks.p_win.p == 0.0 and own_defends.p_win.p == 1.0


# =========================================================================== 4. the target curses
def _curse_skill(hero="Mia", x=0.30, side="defender", role="joiner", ordinal=0):
    """The hero's skill 1 with its per-proc size set to x (Mia L3 = 0.30; the catalog row is level 5, 0.50)."""
    rows = tuple(replace(r, amount_per_proc=x) for r in load_skill_book().for_hero(hero)
                 if r.source == SkillSource.SKILL_1)
    return te._make_hero_skill(hero, SkillSource.SKILL_1, rows, side, role, None, ordinal)


def _turn_mods(active, own_classes, attacking, enemy_classes=(INF,), side="defender", base=None):
    """One turn's mods for `side` holding own_classes against enemy_classes: the statuses, then the turn's curses."""
    own, enemy = _stacks(own_classes), _stacks(enemy_classes)
    a, d = (own, enemy) if side == "attacker" else (enemy, own)
    mods = te._build_mods(base or te._Mods(), active, 1, a, d)
    te._apply_target_curses(mods, active, 1, a, d, {side: list(attacking), OTHER[side]: list(enemy_classes)})
    return mods, a, d


def _expected(classes, skill=None, p=Fraction(1, 2)):
    """{class: E[the curse factor on its hits on the struck Infantry]} over every roll outcome of the attacking
    classes (each rolls p): exact over the outcomes."""
    skill = skill or _curse_skill()
    out = {c: Fraction(0) for c in classes}
    for outcome in itertools.product((False, True), repeat=len(classes)):
        rolled = frozenset(c for c, on in zip(classes, outcome) if on)
        active = [te._ActiveEffect(skill, 1, 1, rolled)] if rolled else []
        mods, _a, _d = _turn_mods(active, classes, classes)
        w = Fraction(1)
        for on in outcome:
            w *= p if on else 1 - p
        for c in classes:
            normal = mods.curse_factor("defender", c, INF, NORMAL)
            assert mods.curse_factor("defender", c, INF, SKILLS) == normal      # bursts carry it too
            out[c] += w * Fraction(normal)
    return out


def test_the_expected_curse_factor_a_lone_class_two_classes_three_classes():
    """Mia L3 (p = 0.5, x = 0.30): a lone class x1.15; Infantry then Marksmen -> the Marksmen x1.225 (covered on
    1 - (1 - p)^2 = 3 turns in 4), the Infantry x1.15; Infantry, Lancers, Marksmen -> x1.15 / x1.225 / x1.2625."""
    skill = _curse_skill()
    assert te._is_per_attack_effect(skill) and te._skill_probability(skill) == 0.5
    lone = _expected((MAR,))
    assert float(lone[MAR]) == pytest.approx(1.15, abs=1e-12)
    two = _expected((INF, MAR))
    assert float(two[MAR]) == pytest.approx(1.225, abs=1e-12)
    assert float(two[INF]) == pytest.approx(1.15, abs=1e-12)
    three = _expected(CLASSES)
    assert [round(float(three[c]), 12) for c in CLASSES] == [1.15, 1.225, 1.2625]


def test_the_curse_covers_the_classes_attacking_after_the_roll_and_the_struck_class_only():
    skill = _curse_skill()
    c = 1.30
    # only the Infantry rolled: the Marksmen attack after them, their hits on the struck Infantry are cursed too
    mods, a, d = _turn_mods([te._ActiveEffect(skill, 1, 1, frozenset({INF}))], (INF, MAR), (INF, MAR),
                            enemy_classes=(INF, MAR))
    assert mods.curse_factor("defender", INF, INF) == pytest.approx(c)
    assert mods.curse_factor("defender", MAR, INF) == pytest.approx(c)
    assert mods.curse_factor("defender", MAR, INF, SKILLS) == pytest.approx(c)
    assert mods.curse_factor("defender", MAR, MAR) == 1.0                    # not the class behind the struck one
    assert mods.curse_factor("attacker", INF, INF) == 1.0                    # the other side: nothing
    # only the Marksmen rolled: the Infantry attacked before the roll
    mods, _a, _d = _turn_mods([te._ActiveEffect(skill, 1, 1, frozenset({MAR}))], (INF, MAR), (INF, MAR))
    assert mods.curse_factor("defender", MAR, INF) == pytest.approx(c)
    assert mods.curse_factor("defender", INF, INF) == 1.0
    # both rolled: still x1.30 once, never x1.69
    mods, _a, _d = _turn_mods([te._ActiveEffect(skill, 1, 1, frozenset({INF, MAR}))], (INF, MAR), (INF, MAR))
    assert mods.curse_factor("defender", MAR, INF) == pytest.approx(c)
    # the old per-attack guardrail is gone for the curses: nothing in the damage-dealt pile, no enemy status
    assert not mods.normal_dd_target and not mods.skill_dd_target
    assert not [k for k in mods.normal_dt_mult if k[0] == "attacker"]


def test_a_class_that_does_not_attack_this_turn_makes_no_roll():
    """A paused class (Ahmose S1) is not in the turn's attack order: its roll covers nobody."""
    skill = _curse_skill()
    mods, _a, _d = _turn_mods([te._ActiveEffect(skill, 1, 1, frozenset({INF}))], (INF, MAR), (MAR,))
    assert mods.curse_factor("defender", MAR, INF) == 1.0
    assert mods.curse_factor("defender", INF, INF) == 1.0


def test_the_curse_multiplies_every_hit_on_the_struck_class_and_other_damage_taken_factors():
    """Through the engine's own _damage_for: the normal hit and the skill channel of a covered class on the struck
    class x1.30; a hit on another class x1.00; beside a +20 % damage-taken status the product x1.56."""
    skill = _curse_skill(side="attacker")
    base = te._Mods()
    base.add_dt("defender", INF, 0.20)                                      # the target takes +20 % (Gwen's kind)
    for mods_base, want in ((te._Mods(), 1.30), (base, 1.20 * 1.30)):
        mods, a, d = _turn_mods([te._ActiveEffect(skill, 1, 1, frozenset({LAN}))], CLASSES, CLASSES,
                                enemy_classes=CLASSES, side="attacker", base=mods_base)
        for src, factor in ((INF, mods_base.dt_factor("defender", INF)), (LAN, want), (MAR, want)):
            for channel in (NORMAL, SKILLS):
                plain = te._damage_for(a[src], d[INF], a[INF], "attacker", "defender", te._Mods(), _PARAMS, 1.0,
                                       channel)
                got = te._damage_for(a[src], d[INF], a[INF], "attacker", "defender", mods, _PARAMS, 1.0, channel)
                assert got / plain == pytest.approx(factor, rel=1e-12), (src, channel)
        # the Marksmen's hit on the enemy Marksmen (not the struck class): only the damage-taken status, no curse
        plain = te._damage_for(a[MAR], d[MAR], a[INF], "attacker", "defender", te._Mods(), _PARAMS, 1.0, NORMAL)
        got = te._damage_for(a[MAR], d[MAR], a[INF], "attacker", "defender", mods, _PARAMS, 1.0, NORMAL)
        assert got / plain == pytest.approx(1.0, rel=1e-12)


def test_two_copies_share_one_curse():
    one = _curse_skill(ordinal=0)
    two = _curse_skill(ordinal=1)
    active = []
    te._add_active_effect(active, te._ActiveEffect(one, 1, 1, frozenset({INF})))
    te._add_active_effect(active, te._ActiveEffect(two, 1, 1, frozenset({MAR})))
    assert len(active) == 1
    mods, _a, _d = _turn_mods(active, (INF, MAR), (INF, MAR))
    assert mods.curse_factor("defender", INF, INF) == pytest.approx(1.30)
    assert mods.curse_factor("defender", MAR, INF) == pytest.approx(1.30)


def test_flora_curses_every_enemy_class_her_rows_name():
    skill = _curse_skill("Flora")
    mods, _a, _d = _turn_mods([te._ActiveEffect(skill, 1, 1, frozenset({LAN}))], CLASSES, CLASSES,
                              enemy_classes=CLASSES)
    for target in CLASSES:
        assert mods.curse_factor("defender", INF, target) == 1.0           # attacked before the Lancers' roll
        assert mods.curse_factor("defender", LAN, target) == pytest.approx(1.30)
        assert mods.curse_factor("defender", MAR, target) == pytest.approx(1.30)


def test_the_target_curses_are_exactly_the_per_attack_enemy_damage_taken_skills():
    """Every per-attack chance skill with a FOE damage-taken increase is a listed target curse (Mia S1, Flora S1);
    Reina S2 (a FRIEND dodge) keeps the per-attack guardrail."""
    book = load_skill_book()
    found = set()
    for hero in book.heroes():
        for source in (SkillSource.SKILL_1, SkillSource.SKILL_2, SkillSource.SKILL_3):
            rows = tuple(r for r in book.for_hero(hero) if r.source == source)
            if not rows:
                continue
            skill = te._make_hero_skill(hero, source, rows, "attacker", "captain", None, 0)
            if not te._is_per_attack_effect(skill):
                continue
            if any(r.side == AffectingSide.FOE and r.attribute == SkillAttribute.DAMAGE_TAKEN
                   and te._row_amount(r) > 0 for r in skill.rows):
                found.add((hero.casefold(), skill.slot))
                assert all(te._is_target_curse(skill, r) for r in skill.rows)
            else:
                assert not any(te._is_target_curse(skill, r) for r in skill.rows), hero
    assert found == set(te.TARGET_CURSE_SKILLS) == {("mia", "skill_1"), ("flora", "skill_1")}


def test_the_real_rolls_give_the_marksmen_x1_225_and_the_infantry_x1_15_over_a_battle():
    """End to end through simulate_turns with the engine's own CRN rolls: a defender of Infantry and Marksmen with a
    Mia L3 joiner against an attacker that cannot kill (Attack 0) and cannot be wiped; every turn the Marksmen's kills
    on the struck Infantry are the no-Mia turn's or that x1.30 exactly, cursed on ~3 turns in 4 (the Infantry ~1 in
    2): mean x1.225 / x1.15 within 4 standard deviations of the 1,500 turns."""
    att = [_unit(INF, 10**12, attack=0.0)]
    dfn = [_unit(INF, 1_000), _unit(MAR, 1_000)]
    base = te.simulate_turns(att, dfn, [], params={"rate": 1.0}, rng=random.Random(7))
    skill = _curse_skill()
    res = te.simulate_turns(att, dfn, [skill], params={"rate": 1.0}, rng=random.Random(7))
    assert res.turns == base.turns == 1500 and res.winner == "D"
    k0 = {c: base.turn_log[0].kills_matrix["defender"][(c, INF)] for c in (INF, MAR)}
    ratios = {INF: [], MAR: []}
    for tr in res.turn_log:
        for c in (INF, MAR):
            r = tr.kills_matrix["defender"][(c, INF)] / k0[c]
            assert r == pytest.approx(1.0, rel=1e-9) or r == pytest.approx(1.3, rel=1e-9)
            ratios[c].append(r)
    for c, (share, want) in ((INF, (0.5, 1.15)), (MAR, (0.75, 1.225))):
        mean = sum(ratios[c]) / len(ratios[c])
        sd = 0.30 * (share * (1 - share) / len(ratios[c])) ** 0.5
        assert abs(mean - want) < 4 * sd, (c, mean)
    # a Marksmen-cursed turn is a turn on which some attacking class rolled: never a turn the Infantry alone missed
    for i, tr in enumerate(res.turn_log):
        if ratios[INF][i] > 1.0:
            assert ratios[MAR][i] > 1.0
