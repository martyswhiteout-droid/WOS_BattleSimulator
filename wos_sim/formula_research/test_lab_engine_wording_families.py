"""Stage 8R -- the WORDING FAMILIES sweep of lab_engine (2026-10-10; GAME_RULES s.6v; commits ca7b7f8, 3791ac4, 4fcce0d,
2181a8b).  The owner's lab tests established how six skill WORDINGS behave; every hero row with the same wording is now
read the same way (`heroes.lab_rows` and the family tables; the catalog and the army engine are unchanged):

  (1) a TARGET damage-taken increase ("increasing target's / enemies' Damage Taken by", "the target takes / receives X %
      more damage", "extra damage to the next attack") is the struck target's OWN product factor on every hit, bursts
      and Kills-row credits included -- permanent (Gwen S1, MEASURED), chance-gated (Mia S1 MEASURED form; Flora S1),
      timed for its stated duration, or on the side's NEXT attack event (Gwen S2, Vulcanus S2);
  (2) a damage-dealt increase ("increasing (their) damage dealt by X %") is in the damage-dealt pile, additive across
      sources, on both channels (MEASURED Jasser) -- Gordon S2 / Flint S1 (packets), Dominic S2 (inert) and Bradley S2 /
      Karol S2 (enemy damage-taken rows) re-read;
  (3) "X % extra / additional / more damage every N" is in the extra-damage pile (3791ac4's rule): Fred S3 and Xura S2
      (packets) and Rufus S2 / Sonya S2 (Attack proxies, rebuilt) join;
  (4) "normal attack damage +X %" is normal-only (MEASURED Reina): Cara S2's Attack proxy rebuilt;
  (5) "an extra attack ... dealing X %" is the extra-attack packet (MEASURED Wayne S1): Reina S3 joins;
  (6) an enemy stat cut is one divisor (MEASURED Hendrik S1): every such row already was;
  (7) (2026-10-11) "increasing Damage by X %" (capital D, not "damage dealt": Sonya S1, left as it was on 2026-10-10) is
      the PET-FED pile (heroes.PET_FED_DAMAGE_ROWS, SUPPORTED; the pile itself: test_lab_engine_joiner_controls.py).

  (a) the catalog sweep: each family's membership is pinned by its wording over data/skill_display/hero_skills.json --
      a new hero row with a family's wording fails here until it is listed (heroes.WORDING_LEFT: the deliberate
      exceptions, each with its reason) and its rows read as the family says;
  (b) one synthetic test per family on exact Fractions (the dealer of test_lab_engine_extra_damage.py: one T1 stack
      against a long T1 Infantry line, attacker -> defender only).
Not wired: nothing here reaches the app.
"""
from __future__ import annotations

import re
from fractions import Fraction
from types import SimpleNamespace

import pytest

from wos_sim import pvp_turn_engine as pte
from wos_sim.formula_research import test_lab_engine_extra_damage as xd
from wos_sim.formula_research import test_lab_engine_mia_curse as mc
from wos_sim.formula_research.lab_engine import Options, heroes, simulate
from wos_sim.formula_research.lab_engine.provenance import Provenance
from wos_sim.loader import load_skill_book
from wos_sim.models import (AffectingSide, CombatContext, DamageCategory, EffectReceiver, SkillAttribute, SkillSource,
                            TriggerUnit, TroopType)

INF, LAN = TroopType.INFANTRY, TroopType.LANCER
SLOTS = ("skill_1", "skill_2", "skill_3")
SOURCE = {"skill_1": SkillSource.SKILL_1, "skill_2": SkillSource.SKILL_2, "skill_3": SkillSource.SKILL_3}

# =========================================================================== (a) the wordings
#: FAMILY 1: an INCREASE of the target's / an enemy's damage taken (cuts -- "reducing damage taken" -- never match)
F1 = tuple(re.compile(p, re.I) for p in (
    r"(?:increas\w*|amplif\w*)\s+(?:\S+\s+){0,3}damage taken",    # Gwen S1, Mia S1, Flora S1 / S3, Fred S2, Gordon S3,
                                                                  # Rufus S2, Vulcanus S2
    r"the target'?s damage taken",                                # Ahmose S3
    r"damage taken by enemy \w+ is increased",                    # Hank S3
    r"(?:increas\w*|amplif\w*)\s+(?:\S+\s+){0,2}damage received",  # Ursar S3, Ligeia S2
    r"(?:receive|take)\s+\S+\s+more damage",                      # Dominic S2, Xura S2
    r"extra damage to the next attack",                           # Gwen S2
    r"targets take\s+(?:\S+\s+){1,9}increased damage",            # Bertha S3 (Gen-17: the ladder is spaced)
))
#: FAMILY 2: "increasing ... damage dealt by" (and Hank S2's "the damage dealt by ... is increased")
F2 = tuple(re.compile(p, re.I) for p in (
    r"(?:increas\w*|boost\w*)\s+(?:\S+\s+){0,3}damage dealt",
    r"damage dealt by all allied troops is increased",
))
#: FAMILY 3: an own-event "X % extra / additional / more damage every N (attacks / strikes / turns)" or "for each attack"
#: -- not the target-class bonuses ("extra damage to enemy Lancers")
F3_FORM = re.compile(r"(?:extra|additional|more) damage", re.I)
F3_EVERY = re.compile(r"\bevery\b|\bfor each attack\b", re.I)
F3_TARGET_CLASS = re.compile(r"extra damage to enemy (?:infantry|lancers?|marksmen)", re.I)
#: FAMILY 4 / 5
F4 = re.compile(r"normal attack damage", re.I)
F5 = re.compile(r"extra attack", re.I)
#: FAMILY 6: a cut of an enemy's (or the hero's own troops') Defense / Attack / Lethality
F6 = re.compile(r"(?:reduc\w*|decreas\w*)\s+(?:\S+\s+){0,4}(?:defense|attack|lethality)\b", re.I)
#: FAMILY 7 (2026-10-11): Sonya S1's "increasing Damage by" -- capital D: not "damage dealt" (in FAMILY 3 until 2026-10-10)
F7 = re.compile(r"increasing Damage by")


def _clauses(text: str) -> list:
    """The text cut at sentence marks that are not a decimal point (7.5 % stays whole)."""
    return [c for c in re.split(r"(?<!\d)[.;](?!\d)", text) if c.strip()]


def _f3(clause: str) -> bool:
    return bool(F3_FORM.search(clause) and F3_EVERY.search(clause) and not F3_TARGET_CLASS.search(clause))


WORDING = {1: lambda c: any(p.search(c) for p in F1), 2: lambda c: any(p.search(c) for p in F2), 3: _f3,
           4: lambda c: bool(F4.search(c)), 5: lambda c: bool(F5.search(c)), 6: lambda c: bool(F6.search(c)),
           7: lambda c: bool(F7.search(c))}


def by_wording(family: int) -> set:
    """{(hero, slot)} whose text carries the family's wording (skills 1-3)."""
    texts = pte._display_skill_effects()
    return {k for k, t in texts.items() if k[1] in SLOTS and any(WORDING[family](c) for c in _clauses(t))}


def left(family: int) -> set:
    return {k for k, (f, _why) in heroes.WORDING_LEFT.items() if f == family}


def lab_skill(hero_key, ctx=CombatContext.RALLY, side="defender", role="captain"):
    """(SkillDef on the lab's rows, the re-encoding notes) of one catalog skill, or (None, []) without catalog rows."""
    book = load_skill_book()
    names = {h.casefold(): h for h in book.heroes()}
    hero, slot = hero_key
    if hero not in names:
        return None, []
    raw = pte._hero_rows(book, names[hero], SOURCE[slot], ctx)
    if not raw:
        return None, []
    rows, notes = heroes.lab_rows(names[hero], slot, raw)
    return pte._make_hero_skill(names[hero], SOURCE[slot], rows, side, role, None, 0), notes


def _status_row(r) -> bool:
    """A row the lab applies as a status while its skill is active (not a 'next attack' row)."""
    return r.duration_unit not in (TriggerUnit.ATTACKS, TriggerUnit.STRIKES, TriggerUnit.RECEIVED)


def test_family_1_target_damage_taken_increases_are_one_factor_path():
    """Every text with a target / enemy damage-taken INCREASE is in TARGET_DT_ROWS and nothing else is; each such row the
    lab reads is a FOE damage-taken increase on BOTH channels, its own product factor (never in a damage-dealt pile),
    applied by its kind: a status (permanent / timed), a target curse (chance) or a next-attack rider."""
    assert by_wording(1) == set(heroes.TARGET_DT_ROWS)
    assert {k for k, v in heroes.TARGET_DT_ROWS.items() if v["kind"] == "chance"} == set(heroes.TARGET_CURSES)
    for key, spec in heroes.TARGET_DT_ROWS.items():
        assert spec["status"] in ("MEASURED", "ADOPTED"), key
        sk, _notes = lab_skill(key)
        dt = [r for r in sk.rows if heroes._is_foe_dt_increase(r)]
        assert dt, key
        for r in dt:
            assert r.damage_category == DamageCategory.BOTH, key             # every hit: normal and bursts
            assert not heroes.dd_to_class(sk, r) and not heroes.is_packet_row(r, tuple(sk.rows)), key
            kind = ("chance" if heroes.is_target_curse(sk, r) else "next_attack" if heroes.is_next_attack_rider(sk, r)
                    else "permanent" if sk.is_passive else "timed" if _status_row(r) else None)
            assert kind == spec["kind"], (key, kind)
            if spec.get("retarget"):
                assert r.receiver == EffectReceiver.TARGET, key              # "the target" = the struck class
    # the target curses read through the curse path, not the army engine's per-attack guardrail
    for key in heroes.TARGET_CURSES:
        sk, _n = lab_skill(key)
        assert pte._is_per_attack_effect(sk) and all(heroes.is_target_curse(sk, r) for r in sk.rows
                                                     if heroes._is_foe_dt_increase(r)), key
    # the other enemy damage-taken increases of the catalog are not this family's wording (Bradley S2 / Karol S2:
    # "Damage Dealt to Lancer", FAMILY 2; Blanchette S3: "extra damage to enemy Lancers"; Renee S3: "damage dealt to
    # marked targets") and are read accordingly
    book = load_skill_book()
    other = set()
    for hero in book.heroes():
        for slot in SLOTS:
            sk, _n = lab_skill((hero.casefold(), slot))
            if sk is not None and any(heroes._is_foe_dt_increase(r) for r in sk.rows):
                other.add((hero.casefold(), slot))
    assert other - set(heroes.TARGET_DT_ROWS) == {("bradley", "skill_2"), ("karol", "skill_2"), ("blanchette", "skill_3"),
                                                  ("renee", "skill_3")}


def test_family_2_damage_dealt_increases_are_the_pile_on_both_channels():
    """Every text with "increasing ... damage dealt by" whose catalog has a Friend Damage Dealt increase is read in the
    damage-dealt pile on BOTH channels, as a status (never a packet, never inert) -- or, worded against a class (Bradley S2,
    Karol S2), in the per-target part of the pile; the exceptions are WORDING_LEFT with their reason."""
    members = by_wording(2)
    assert left(2) <= members | {("renee", "skill_2"), ("wu ming", "skill_3")}   # their texts misspell "increasing"
    assert set(heroes.DAMAGE_DEALT_REREAD) <= members and set(heroes.DAMAGE_DEALT_TO_CLASS) <= members
    assert set(heroes.RETAGGED_BOTH) <= members
    checked = set()
    for key in sorted(members - left(2)):
        sk, _n = lab_skill(key)
        if key in heroes.DAMAGE_DEALT_TO_CLASS:
            rows = [r for r in sk.rows if heroes._is_foe_dt_increase(r)]
            assert rows and all(heroes.dd_to_class(sk, r) for r in rows), key
            checked.add(key)
            continue
        rows = [r for r in sk.rows if heroes._is_dd_increase(r)]
        assert rows, key
        for r in rows:
            assert r.damage_category == DamageCategory.BOTH, key
            assert not heroes.is_packet_row(r, tuple(sk.rows)) and not heroes.extra_row(sk, r), key
            assert sk.is_passive or _status_row(r), key                   # active while its skill is
        checked.add(key)
    assert checked == members - left(2)
    # the re-read rows were packets / inert in the catalog's encoding
    for key in ("gordon", "skill_2"), ("flint", "skill_1"):
        raw = [r for r in load_skill_book().for_hero(key[0].title()) if pte._slot_from_source(r.source) == key[1]]
        assert any(pte._row_is_direct_damage_for_skill(r, tuple(raw)) for r in raw if heroes._is_dd_increase(r)), key
    raw = [r for r in load_skill_book().for_hero("Dominic") if r.source == SkillSource.SKILL_2]
    assert [r.duration_unit for r in raw if heroes._is_dd_increase(r)] == [TriggerUnit.ATTACKS]   # inert before


def test_family_3_the_extra_damage_form_is_exactly_the_pile():
    """The own-event "X % extra / additional / more damage every N" texts are exactly EXTRA_DAMAGE_ROWS (Sonya S1's
    "increasing Damage by" left on 2026-10-11: FAMILY 7); every member's lab rows carry a Friend Damage Dealt row of the
    pile (`extra_row`)."""
    assert by_wording(3) == set(heroes.EXTRA_DAMAGE_ROWS)
    assert ("sonya", "skill_1") not in heroes.EXTRA_DAMAGE_ROWS
    for key in heroes.EXTRA_DAMAGE_ROWS:
        sk, _n = lab_skill(key)
        assert any(heroes.extra_row(sk, r) for r in sk.rows), key
    # Rufus S2 / Sonya S2: rebuilt from the Attack proxy; Fred S3 / Xura S2: Kills-row bursts lifted by the pile
    for key in (("rufus", "skill_2"), ("sonya", "skill_2")):
        sk, notes = lab_skill(key)
        assert not heroes.is_extra_burst(sk), key                           # credited to the normal attack
        assert any("rebuilt from the text (FAMILY 3)" in n[0] for n in notes), key
        assert key not in heroes.MISENCODED
    for key in (("fred", "skill_3"), ("xura", "skill_2")):
        sk, _n = lab_skill(key)
        assert heroes.is_extra_burst(sk), key
    # the near misses stay out: chance bursts, target-class bonuses, "joint attacks"
    for key in (("viveca", "skill_2"), ("nora", "skill_2"), ("flora", "skill_2"), ("blanchette", "skill_3"),
                ("cara", "skill_3"), ("wayne", "skill_2"), ("alonso", "skill_3"), ("mia", "skill_2")):
        assert key not in heroes.EXTRA_DAMAGE_ROWS and key not in by_wording(3)


def test_families_4_and_5_normal_attack_and_extra_attack_wordings():
    assert by_wording(4) == set(heroes.NORMAL_ATTACK_ROWS)
    for key in heroes.NORMAL_ATTACK_ROWS:
        sk, _n = lab_skill(key)
        rows = [r for r in sk.rows if r.side == AffectingSide.FRIEND]
        assert rows and all(r.attribute == SkillAttribute.DAMAGE_DEALT and r.damage_category == DamageCategory.NORMAL
                            for r in rows), key                           # never a stat, never a burst
    assert by_wording(5) == set(heroes.EXTRA_ATTACK_SKILLS)
    for key in heroes.EXTRA_ATTACK_SKILLS:
        sk, _n = lab_skill(key)
        assert heroes.is_extra_attack(sk) and not heroes.deals_damage(sk), key
    # "launch an attack" / "performing Reap" / "dealing X % damage on attack" are not "an extra attack"
    for key in (("hendrik", "skill_3"), ("freya", "skill_2"), ("hector", "skill_3"), ("sonya", "skill_3")):
        assert key in heroes.WORDING_LEFT and key not in heroes.EXTRA_ATTACK_SKILLS


def test_family_6_every_enemy_stat_cut_is_one_divisor():
    """Every catalog row with a stat-cut wording is applied as a cut in the one divisor (pvp_turn_engine._Mods.cut_stat:
    1 / (1 + sum)); Hendrik S1's label is MEASURED (M02), every other ADOPTED (Lloyd S2: the skill's proxy label)."""
    cut_keys = set()
    for key in sorted(by_wording(6)):
        sk, _n = lab_skill(key, side="attacker")
        if sk is None:
            continue                                                       # Sergey S2: no catalog row
        rows = [r for r in sk.rows if r.attribute in pte.STAT_ATTRS and pte._row_amount(r) < 0]
        assert rows, key
        for r in rows:
            mods = heroes.LabMods()
            a = {t: pte.TypeStack(troop=t, tier=1.0, n=1.0, n0=1.0, astat={}, base_atk=0.0) for t in pte.ORDER}
            pte._apply_row_to_mods(mods, r, sk, a, dict(a))
            assert mods.cut_stat and not mods.skill_stat and all(v == -pte._row_amount(r) for v in mods.cut_stat.values())
            name, status = heroes.channel_of(sk, r)
            if key in heroes.MISENCODED:
                assert status == "MISENCODED" and key == ("lloyd", "skill_2")
            else:
                assert name.startswith("stat cut") and status == ("MEASURED" if key in heroes.STAT_CUT_MEASURED
                                                                  and r.side == AffectingSide.FOE else "ADOPTED"), key
        cut_keys.add(key)
    assert set(heroes.STAT_CUT_MEASURED) <= cut_keys


def test_family_7_increasing_damage_by_is_exactly_the_pet_fed_pile():
    """(2026-10-11) "increasing Damage by X %" (Sonya S1) is exactly PET_FED_DAMAGE_ROWS: its lab rows are pet-fed rows on
    the three classes -- never the damage-dealt pile, never the extra-damage pile, never a packet -- passive, SUPPORTED
    (the Sonya battles of 2026-10-09 / 10; readings A and B REJECTED)."""
    assert by_wording(7) == set(heroes.PET_FED_DAMAGE_ROWS) == {("sonya", "skill_1")}
    assert not set(heroes.PET_FED_DAMAGE_ROWS) & (set(heroes.EXTRA_DAMAGE_ROWS) | set(heroes.WORDING_LEFT)
                                                  | set(heroes.RETAGGED_BOTH))
    for key in heroes.PET_FED_DAMAGE_ROWS:
        sk, notes = lab_skill(key)
        rows = [r for r in sk.rows if heroes.pet_fed_row(sk, r)]
        assert {r.receiver for r in rows} == {EffectReceiver.INFANTRY, EffectReceiver.LANCER, EffectReceiver.MARKSMAN}
        assert sk.is_passive and not notes, key                            # the catalog's rows, re-read only by family
        for r in rows:
            assert not heroes.extra_row(sk, r) and not heroes.is_packet_row(r, tuple(sk.rows)), key
            name, status = heroes.channel_of(sk, r)
            assert name.startswith("pet-fed pile (FAMILY 7)") and status == "SUPPORTED", key


def test_the_lists_hold_together():
    """Each table names catalog skills with text; the proxies left MISENCODED; WORDING_LEFT has a reason each."""
    texts = pte._display_skill_effects()
    for table in (heroes.TARGET_DT_ROWS, heroes.DAMAGE_DEALT_REREAD, heroes.DAMAGE_DEALT_TO_CLASS, heroes.PROXY_REENCODED,
                  heroes.NORMAL_ATTACK_ROWS, heroes.STAT_CUT_MEASURED, heroes.WORDING_LEFT, heroes.EXTRA_DAMAGE_ROWS,
                  heroes.EXTRA_ATTACK_SKILLS, heroes.TARGET_CURSES, heroes.PET_FED_DAMAGE_ROWS):
        assert all(k in texts for k in table), [k for k in table if k not in texts]
    assert not set(heroes.PROXY_REENCODED) & set(heroes.MISENCODED)
    assert set(heroes.MISENCODED) == {("gatot", "skill_2"), ("elif", "skill_3"), ("lloyd", "skill_2")}
    assert all(f in (1, 2, 3, 4, 5, 6) and why for f, why in heroes.WORDING_LEFT.values())
    # a left row is not re-encoded by any family (2026-10-11: Sonya S1, the one exception on 2026-10-10, is FAMILY 7)
    assert not set(heroes.WORDING_LEFT) & (set(heroes.TARGET_DT_ROWS) | set(heroes.DAMAGE_DEALT_REREAD)
                                           | set(heroes.EXTRA_DAMAGE_ROWS) | set(heroes.EXTRA_ATTACK_SKILLS)
                                           | set(heroes.PROXY_REENCODED) | set(heroes.PET_FED_DAMAGE_ROWS))


# =========================================================================== (b) synthetic, exact
def unit(cls, count=1):
    return xd.unit(cls, count=count)


def lab_value(hero, source, level, side="Friend", receiver="Marksman", attribute="Damage Dealt"):
    """test_lab_engine_extra_damage.value on the rows the LAB reads (heroes.lab_rows: the rebuilt proxies of Rufus S2,
    Sonya S2, Cara S2): the skill text's level-`level` value of the row."""
    slot = pte._slot_from_source(source)
    raw = [r for r in load_skill_book().for_hero(hero) if r.source == source]
    rows, _notes = heroes.lab_rows(hero, slot, raw)
    row = next(r for r in rows if r.side.value == side and r.receiver.value == receiver
               and r.attribute.value == attribute)
    return pte._row_amount(heroes.level_row(hero, slot, row, level)[0])


def captain(hero, cls, slots, level=5):
    levels = [None, None, None]
    for s in slots:
        levels[s - 1] = level
    return heroes.HeroEntry(hero, "captain", cls, tuple(levels), tuple(slots))


def run(dealer_cls, entries, horizon=xd.HORIZON):
    """(Result, {turn: incoming}, {turn: packets}) of the dealer side (attacker) on a long T1 Infantry line."""
    kit = {"hero_channels": heroes.SideSpec(role="rally", entries=tuple(entries))}
    return simulate([unit(dealer_cls)], [unit("Infantry", count=xd.TARGET_COUNT)], kit, None,
                    Options(directions=("att",)))


def turns(monkeypatch, dealer_cls, entries):
    burst, inc = xd.stepped(monkeypatch)
    res = run(dealer_cls, entries)
    end = res.wipe_turn["def"] or res.turns
    assert end > xd.HORIZON
    return {t: (inc[("att", t)], burst.get(("att", t), Fraction(0))) for t in range(1, xd.HORIZON + 1)}, res


@pytest.fixture
def v():
    """The values the synthetic tests read off the skill texts (heroes.level_row; no constant of their own)."""
    return SimpleNamespace(
        flora3=xd.value("Flora", SkillSource.SKILL_1, 3, side="Foe", receiver="Infantry", attribute="Damage Taken"),
        gwen4=xd.value("Gwen", SkillSource.SKILL_1, 4, side="Foe", receiver="Infantry", attribute="Damage Taken"),
        gwen2_burst=xd.value("Gwen", SkillSource.SKILL_2, 3, receiver="Marksman"),
        gwen2_rider=xd.value("Gwen", SkillSource.SKILL_2, 3, side="Foe", receiver="Infantry", attribute="Damage Taken"),
        gordon2=xd.value("Gordon", SkillSource.SKILL_2, 5, receiver="Lancer"),
        gordon1=xd.value("Gordon", SkillSource.SKILL_1, 5, receiver="Lancer"),
        jasser=xd.value("Jasser", SkillSource.SKILL_1, 5),
        flint=xd.value("Flint", SkillSource.SKILL_1, 5, receiver="Infantry"),
        bradley_inf=xd.value("Bradley", SkillSource.SKILL_2, 5, side="Foe", receiver="Infantry",
                             attribute="Damage Taken"),
        fred3=xd.value("Fred", SkillSource.SKILL_3, 5, receiver="Lancer"),
        e2=xd.value("Aisling", SkillSource.SKILL_2, 1),
        e3=xd.value("Aisling", SkillSource.SKILL_3, 4),
        reina3=xd.value("Reina", SkillSource.SKILL_3, 5, receiver="Lancer"),
        wayne1=xd.value("Wayne", SkillSource.SKILL_1, 1, receiver="Lancer"),
    )


# --------------------------------------------------------------------------- FAMILY 1
def test_f1_flora_s1_is_a_target_curse_that_multiplies_the_burst_and_gwen(monkeypatch, v):
    """Flora S1 forced on: the normal hit AND Aisling S3's credit x (1 + x) exactly; beside Gwen S1 the product (x1.20 x
    1.30), not one pile; forced off it changes nothing.  Two copies forced = one (one shared status, MEASURED for Flora)."""
    burst, inc = xd.stepped(monkeypatch)
    outcomes = [True, True]
    mc.force(monkeypatch, outcomes)
    c = Fraction(1.0 + v.flora3)

    def go(extra=()):
        burst.clear()
        inc.clear()
        res = xd.run_dealer(tuple(extra))
        return xd.turns_of(burst, inc, res), res
    base, _ = go()
    flora, res = go((xd.joiner("Flora", 3),))
    gwen, _ = go((xd.joiner("Gwen", 4),))
    both, _ = go((xd.joiner("Gwen", 4), xd.joiner("Flora", 3)))
    two, res2 = go((xd.joiner("Flora", 3), xd.joiner("Flora", 3)))
    for k in base:
        assert flora[k][1] == base[k][1] * c                              # the burst (the Kills-row credit) x 1.30
        assert flora[k][0] - flora[k][1] == (base[k][0] - base[k][1]) * c   # the normal hit x 1.30
        assert both[k][0] == gwen[k][0] * c and both[k][1] == gwen[k][1] * c         # Gwen x Flora: the product
        assert two[k] == flora[k]                                         # two copies: one status, still x 1.30
    rules = res.provenance.rules
    form = next(k for k in rules if k.startswith("attacker Flora skill_1: a TARGET CURSE"))
    assert rules[form]["status"] == "ADOPTED" and "by wording" in rules[form]["source"]
    copies = next(k for k in res2.provenance.rules if k.startswith("attacker Flora skill_1: its 2 copies"))
    assert res2.provenance.rules[copies]["status"] == "MEASURED"
    outcomes[:] = [False, False]
    off, _ = go((xd.joiner("Flora", 3),))
    assert off == base


def test_f1_gwen_s2_rider_lands_on_the_next_attack_not_on_its_own_burst(monkeypatch, v):
    """One class of dealers (Marksmen) led by Gwen S2 (L3: 60 % burst once every five attacks, the next attack +10 %):
    on the firing turns (5, 10, ...) the turn is the normal hit + the burst, the burst NOT multiplied by the rider (the
    army engine multiplied it); the next attack is the next turn's: its hit x (1 + 10 %) exactly."""
    t, res = turns(monkeypatch, "Marksman", (captain("Gwen", "Marksman", (2,), 3),))
    normal = t[1][0]
    e, r = Fraction(v.gwen2_burst), Fraction(1.0 + v.gwen2_rider)
    for k, (i, b) in t.items():
        if k % 5 == 0:
            assert b == e * normal and i == normal + b                     # own burst, no rider on it
        elif k % 5 == 1 and k > 1:
            assert b == 0 and i == normal * r                              # the next attack, x (1 + rider)
        else:
            assert b == 0 and i == normal
    rules = res.provenance.rules
    rider = next(k for k in rules if k.startswith("attacker Gwen skill_2: its 'next attack' rider"))
    assert rules[rider]["status"] == "ADOPTED"
    assert rules["the next attack event is the next class in the side's attack order (Infantry, Lancer, Marksman) that "
                 "attacks this turn, else the first class that attacks next turn"]["status"] == "ASSUMED"


def test_f1_the_rider_goes_to_the_next_class_this_turn_or_the_first_class_next_turn(v):
    """Two attacking classes (Infantry, Marksmen): Gwen S2 counts the side's attack events (2 a turn); the 5th is the
    Infantry's on turn 3 -> the rider rides the Marksmen's attack that turn; the 10th is the Marksmen's on turn 5 -> the
    rider rides the Infantry's attack on turn 6; the 15th, the Infantry's on turn 8 -> the Marksmen's that turn.  No
    other turn of the eight carries it."""
    spec = heroes.SideSpec(role="rally", entries=(captain("Gwen", "Marksman", (2,), 3),))
    ch = heroes.Channels({"att": spec, "def": None}, {"Infantry": 1, "Marksman": 1}, {"Infantry": 1}, Provenance())
    live = {"att": {"Infantry": 1, "Marksman": 1}, "def": {"Infantry": 1}}
    r = 1.0 + v.gwen2_rider
    seen = {}
    for turn in range(1, 9):
        ch.begin_turn(turn, live)
        seen[turn] = (ch.curse("att", "Infantry", "Infantry"), ch.curse("att", "Marksman", "Infantry"),
                      ch.curse("att", "Marksman", "Infantry", DamageCategory.SKILLS))
        ch.end_turn(live)
    # side events: turn t holds 2t - 1 (Infantry) and 2t (Marksmen); the 5th / 15th are Infantry's (turns 3, 8), the 10th
    # the Marksmen's (turn 5, the side's last attacker -> the next attack is the Infantry's on turn 6)
    assert seen[3] == seen[8] == (1.0, r, r) and seen[6] == (r, 1.0, 1.0)
    assert all(seen[k] == (1.0, 1.0, 1.0) for k in seen if k not in (3, 6, 8))


def test_f1_timed_riders_read_on_both_channels_and_on_the_struck_class(v):
    """Dominic S2's poisoned-target rider (catalog: Normal only) multiplies the skill channel too; Ahmose S3's "the
    target's damage taken" (catalog: the enemy Infantry) lands on the struck class when the enemy front is Lancers; Flora
    S3 (catalog: Normal only) multiplies the skill channel on its turns."""
    def chan(entries, enemy):
        spec = heroes.SideSpec(role="garrison", entries=entries)
        return heroes.Channels({"att": None, "def": spec}, enemy, {"Infantry": 1, "Lancer": 1, "Marksman": 1},
                               Provenance())
    live_def = {"Infantry": 1, "Lancer": 1, "Marksman": 1}
    dom = chan((captain("Dominic", "Lancer", (2,)),), {"Infantry": 1})
    dom.begin_turn(1, {"att": {"Infantry": 1}, "def": live_def})
    x = 1.0 + xd.value("Dominic", SkillSource.SKILL_2, 5, side="Foe", receiver="Target", attribute="Damage Taken")
    for channel in (DamageCategory.NORMAL, DamageCategory.SKILLS):
        assert dom.mods.dt_factor("attacker", INF, channel) == pytest.approx(x, abs=1e-15)
    # FAMILY 2 on the same skill: the Lancers' "damage dealt per attack" (inert before) in the pile, both channels
    lan = 1.0 + xd.value("Dominic", SkillSource.SKILL_2, 5, receiver="Lancer")
    for channel in (DamageCategory.NORMAL, DamageCategory.SKILLS):
        assert dom.mods.dd_factor("defender", LAN, channel) == pytest.approx(lan, abs=1e-15)
    ahm = chan((captain("Ahmose", "Infantry", (3,)),), {"Lancer": 1})
    ahm.begin_turn(1, {"att": {"Lancer": 1}, "def": live_def})
    y = 1.0 + xd.value("Ahmose", SkillSource.SKILL_3, 5, side="Foe", receiver="Infantry", attribute="Damage Taken")
    assert ahm.mods.dt_factor("attacker", LAN) == pytest.approx(y, abs=1e-15)       # the struck class: Lancers
    flo = chan((captain("Flora", "Lancer", (3,)),), {"Infantry": 1})
    z = 1.0 + xd.value("Flora", SkillSource.SKILL_3, 5, side="Foe", receiver="Infantry", attribute="Damage Taken")
    on = []
    for turn in range(1, 9):
        flo.begin_turn(turn, {"att": {"Infantry": 1}, "def": live_def})
        f = flo.mods.dt_factor("attacker", INF, DamageCategory.SKILLS)
        if f != 1.0:
            assert f == pytest.approx(z, abs=1e-15)
            assert flo.mods.dt_factor("attacker", INF, DamageCategory.NORMAL) == f
            on.append(turn)
        flo.end_turn({"att": {"Infantry": 1}, "def": live_def})
    assert on == [4, 5, 8]                                               # 2 turns every 4, first at 4


# --------------------------------------------------------------------------- FAMILY 2
def test_f2_gordon_s2_adds_with_jasser_on_both_channels_and_lifts_the_burst(monkeypatch, v):
    """Gordon S2 ("increasing Lancer's Damage Dealt by 150 %" at L5, 1 turn every 3) beside Jasser L5: on its turns the
    Lancers' normal hit AND Gordon S1's burst are x (1 + 1.5 + 0.25) / (1 + 0.25) -- they ADD in one pile (the product
    would be x 2.5) -- and S2 fires no packet of its own (it did before)."""
    t, res = turns(monkeypatch, "Lancer", (captain("Gordon", "Lancer", (1, 2)), xd.joiner("Jasser", 5)))
    t0, _ = turns(monkeypatch, "Lancer", (captain("Gordon", "Lancer", (1,)), xd.joiner("Jasser", 5)))
    add = Fraction(1.0 + v.gordon2 + v.jasser) / Fraction(1.0 + v.jasser)
    for k in t:
        ratio = (t[k][0] - t[k][1]) / (t0[k][0] - t0[k][1])
        assert ratio == (add if k % 3 == 0 else 1)                       # the normal hit
        if t0[k][1]:
            assert t[k][1] / t0[k][1] == (add if k % 3 == 0 else 1)       # Gordon S1's burst, on the SKILLS channel
    assert any(t0[k][1] for k in t if k % 3 == 0)                       # some S1 burst shares an S2 turn
    rules = res.provenance.rules
    assert any("Gordon skill_2" in k and "FAMILY 2" in k and v_["status"] == "ADOPTED" for k, v_ in rules.items())


def test_f2_flint_s1_and_bradley_s2_add_in_the_pile(monkeypatch, v):
    """Flint S1 (every turn: Infantry damage dealt +100 % at L5; was a packet) adds with Jasser: x (1 + 1.0 + 0.25) /
    (1 + 0.25), no packet; Bradley S2 ("Damage Dealt to Infantry +25 %"; was an enemy damage-taken factor) adds with
    Jasser against the Infantry line: x (1 + 0.25 + 0.25) / (1 + 0.25) -- 1.20, not the product 1.25 -- on the normal hit
    and Aisling S3's credit alike."""
    t, _ = turns(monkeypatch, "Infantry", (captain("Flint", "Infantry", (1,)), xd.joiner("Jasser", 5)))
    t0, _ = turns(monkeypatch, "Infantry", (xd.joiner("Jasser", 5),))
    add = Fraction(1.0 + v.flint + v.jasser) / Fraction(1.0 + v.jasser)
    assert all(t[k][1] == 0 and t[k][0] / t0[k][0] == add for k in t)
    burst, inc = xd.stepped(monkeypatch)

    def go(extra):
        burst.clear()
        inc.clear()
        return xd.turns_of(burst, inc, xd.run_dealer(tuple(extra)))
    base = go((xd.joiner("Jasser", 5),))
    bra = go((captain("Bradley", "Infantry", (2,)), xd.joiner("Jasser", 5)))
    vs = 1.0 + v.bradley_inf + v.jasser
    for k in base:
        assert float(bra[k][0] / base[k][0]) == pytest.approx(vs / (1.0 + v.jasser), rel=1e-12)
        if base[k][1]:
            assert float(bra[k][1] / base[k][1]) == pytest.approx(vs / (1.0 + v.jasser), rel=1e-12)


# --------------------------------------------------------------------------- FAMILY 3
def test_f3_fred_s3_is_lifted_by_the_lancers_pile_and_rufus_s2_is_credited_to_the_normal_attack(monkeypatch, v):
    """Fred S3 (a Kills-row burst every 4 Lancer strikes) beside Sonya S2 (the Lancers' credited +75 % every 2 attacks, a
    pile member rebuilt from the Attack proxy, with its Attack +25 % for all troops on those turns; Sonya in the
    Infantry slot, Fred holding the Lancers'): its credit is e x 1.25 x (1 + 0.75) on the shared turns -- the pile's lift
    (x1.000 before, as a plain packet).  (Until 2026-10-10 the lifter here was a Sonya S1 joiner, which left the pile
    for the pet-fed pile on 2026-10-11.)  Rufus S2 (60 % extra damage for each attack, rebuilt from the Attack proxy)
    puts +60 % into the Marksmen's pile: their normal hit x (1 + 0.60) and Aisling S3's credit lifted by the same, with
    its own rider (the target x 1.25 for the turn) on both."""
    f, _ = turns(monkeypatch, "Lancer", (captain("Fred", "Lancer", (3,)),))
    fs, _ = turns(monkeypatch, "Lancer", (captain("Fred", "Lancer", (3,)), captain("Sonya", "Infantry", (2,))))
    att = Fraction(1.0 + xd.value("Sonya", SkillSource.SKILL_2, 5, receiver="Infantry", attribute="Attack"))
    lift = Fraction(1.0 + lab_value("Sonya", SkillSource.SKILL_2, 5, receiver="Lancer", attribute="Damage Dealt"))
    normal = f[1][0]
    for k in f:
        if k % 4 == 0:
            assert f[k][1] == Fraction(v.fred3) * normal                    # e x the normal event
            assert fs[k][1] == f[k][1] * att * lift                         # lifted by the pile (and the Attack row)
        on = att * lift if k % 2 == 0 else 1                                # Sonya S2's turns
        assert fs[k][0] - fs[k][1] == (f[k][0] - f[k][1]) * on              # the normal hit x 1.25 x (1 + 0.75)
    burst, inc = xd.stepped(monkeypatch)

    def go(extra):
        burst.clear()
        inc.clear()
        res = xd.run_dealer(tuple(extra))
        return xd.turns_of(burst, inc, res), res
    base, _ = go(())
    ruf, res = go((captain("Rufus", "Marksman", (2,)),))
    rider = 1.0 + xd.value("Rufus", SkillSource.SKILL_2, 5, side="Foe", receiver="Target", attribute="Damage Taken")
    pile = lab_value("Rufus", SkillSource.SKILL_2, 5, receiver="Marksman", attribute="Damage Dealt")
    for k in base:
        p0 = 1.0 + (v.e2 if k % 3 == 0 else 0.0)
        p1 = 1.0 + (pile + (v.e2 if k % 3 == 0 else 0.0))
        assert float((ruf[k][0] - ruf[k][1]) / (base[k][0] - base[k][1])) == pytest.approx(rider * p1 / p0, rel=1e-12)
        if base[k][1]:
            assert float(ruf[k][1] / base[k][1]) == pytest.approx(rider * p1 / p0, rel=1e-12)
    assert not any(v_["status"] == "MISENCODED" for v_ in res.provenance.rules.values())


def test_f3_sonya_s2_is_attack_plus_a_credited_extra_damage_row(monkeypatch, v):
    """Sonya S2 at L5 on its turns (every 2 Lancer strikes): Attack +25 % x the pile's +75 % on the Lancers' normal hit,
    x 1.25 x 1.75 exactly (the proxy's Lancer Attack +100 % gave x 2.0)."""
    t, res = turns(monkeypatch, "Lancer", (captain("Sonya", "Lancer", (2,)),))
    normal = t[1][0]
    att = Fraction(1.0 + xd.value("Sonya", SkillSource.SKILL_2, 5, receiver="Infantry", attribute="Attack"))
    more = Fraction(1.0 + lab_value("Sonya", SkillSource.SKILL_2, 5, receiver="Lancer", attribute="Damage Dealt"))
    for k, (i, b) in t.items():
        assert b == 0
        assert i == (normal * att * more if k % 2 == 0 else normal)
    assert float(att * more) == pytest.approx(1.25 * 1.75, abs=1e-15)


# --------------------------------------------------------------------------- FAMILY 4
def test_f4_cara_s2_is_normal_only_and_leaves_the_burst_alone(monkeypatch):
    """Cara S2 ("increasing normal attack damage by 30 %" at L5; the catalog's Attack +30 % proxy reached every burst):
    the normal hit x 1.30 exactly, Aisling S3's credit untouched exactly (Reina S1's MEASURED reading)."""
    burst, inc = xd.stepped(monkeypatch)
    base = xd.turns_of(burst, inc, xd.run_dealer())
    burst.clear()
    inc.clear()
    res = xd.run_dealer((captain("Cara", "Infantry", (2,)),))
    cara = xd.turns_of(burst, inc, res)
    x = Fraction(1.0 + lab_value("Cara", SkillSource.SKILL_2, 5))
    for k in base:
        assert cara[k][1] == base[k][1]                                     # the burst: exactly as before
        assert cara[k][0] - cara[k][1] == (base[k][0] - base[k][1]) * x     # the normal hit x 1.30 (with S2's pile)
    rules = res.provenance.rules
    assert rules["attacker Cara skill_2: 'normal attack damage' -- the NORMAL channel of the damage-dealt pile, never a "
                 "burst (FAMILY 4)"]["status"] == "ADOPTED"


# --------------------------------------------------------------------------- FAMILY 5
def test_f5_reina_s3_is_an_extra_attack_carrying_the_pile_and_copies_add(monkeypatch, v):
    """Reina S3 forced on every turn (25 % chance at L5: 200 %): the Lancers' turn is (1 + P)(1 + X) of the normal event
    beside Sonya S2 (P = +75 %, with Attack +25 %, on its turns: every 2 Lancer attacks; Sonya in the Infantry slot), no
    packet of its own; beside Wayne S1 (L1, 20 %, every 4 turns) the two extra attacks ADD on the shared turns:
    (1 + P)(1 + X_reina + X_wayne).  (Until 2026-10-10 P was a Sonya S1 joiner's +20 %, which left the pile for the
    pet-fed pile on 2026-10-11.)"""
    orig = heroes.Channels._triggers

    def forced(self, skill, turn):
        if (skill.owner.casefold(), skill.slot) == ("reina", "skill_3"):
            return [LAN]
        return orig(self, skill, turn)
    monkeypatch.setattr(heroes.Channels, "_triggers", forced)
    sonya2 = captain("Sonya", "Infantry", (2,))
    t, res = turns(monkeypatch, "Lancer", (captain("Reina", "Lancer", (3,)), sonya2))
    t0, _ = turns(monkeypatch, "Lancer", (sonya2,))
    x = Fraction(v.reina3)
    att = Fraction(1.0 + xd.value("Sonya", SkillSource.SKILL_2, 5, receiver="Infantry", attribute="Attack"))
    p = Fraction(1.0 + lab_value("Sonya", SkillSource.SKILL_2, 5, receiver="Lancer", attribute="Damage Dealt"))
    for k in t:
        assert t[k][1] == 0 and t0[k][1] == 0                                # never a packet of its own
        assert t[k][0] == t0[k][0] * (1 + x)                               # t0 already carries (1 + P)
        assert t0[k][0] == t0[1][0] * (att * p if k % 2 == 0 else 1)       # P (and the Attack row) on S2's turns
    w, _ = turns(monkeypatch, "Lancer", (captain("Reina", "Lancer", (3,)), sonya2, xd.joiner("Wayne", 1)))
    for k in w:
        # the two extra attacks ADD (summed in build order, Reina's then Wayne's, as the engine sums them)
        assert w[k][0] == t0[k][0] * (1 + (Fraction(v.reina3 + v.wayne1) if k % 4 == 0 else x))
    rules = res.provenance.rules
    key = next(k for k in rules if k.startswith("attacker Reina skill_3: an EXTRA ATTACK"))
    assert rules[key]["status"] == "ADOPTED" and "25% chance" in key and "200%" in key
    assert rules["attacker Reina skill_3: its extra attack carries the extra-damage pile's kill-dash members active that "
                 "turn, x (1 + P), and fires no Kills-row burst of its own (Wayne S1's extra-attack form)"][
        "status"] == "ADOPTED"


# --------------------------------------------------------------------------- FAMILY 6
def test_f6_two_enemy_defense_cuts_are_one_divisor_and_hendrik_is_measured(monkeypatch):
    """Hendrik S1 and Ligeia S1 joiners (each "-25 % enemy Defense" at L5): the struck class's Defense / (1 + 0.25 +
    0.25), so the hit is x 1.50 (two divisors would give x 1.5625)."""
    t0, _ = turns(monkeypatch, "Marksman", ())
    t, res = turns(monkeypatch, "Marksman", (xd.joiner("Hendrik", 5), xd.joiner("Ligeia", 5)))
    cut = -xd.value("Hendrik", SkillSource.SKILL_1, 5, side="Foe", receiver="Infantry", attribute="Defense") \
        - xd.value("Ligeia", SkillSource.SKILL_1, 5, side="Foe", receiver="Infantry", attribute="Defense")
    for k in t:
        assert float(t[k][0] / t0[k][0]) == pytest.approx(1.0 + cut, rel=1e-12)
    rules = res.provenance.rules
    hen = [k for k in rules if k.startswith("attacker joiner Hendrik skill_1 L5: Foe") and "stat cut" in k]
    lig = [k for k in rules if k.startswith("attacker joiner Ligeia skill_1 L5: Foe") and "stat cut" in k]
    assert hen and all(rules[k]["status"] == "MEASURED" for k in hen)
    assert lig and all(rules[k]["status"] == "ADOPTED" for k in lig)
