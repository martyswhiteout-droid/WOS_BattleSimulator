"""Stage 8R -- the EXTRA-DAMAGE pile, Sonya S1, Dominic's damage-dealt rows and Wayne's extra attack in lab_engine
(2026-10-09; GAME_RULES s.6v "The 1033-turn instrument"; data wos_sim/data/experiments/Gwen_Joiners_2026-10-09/, its
analysis joiners_0909_fit.py).

What the 1,033-turn instrument measured (defender Gatot 5/5/5 + Aisling 1/1/4, 10 T5 Marksmen make every kill; one
turn is 0.1 % of the baseline clock):
  * Aisling S2's +30 % (a kill dash) LIFTS S3's credited kills x1.30 on two instruments (L01: S3 per firing = 24 % x
    1.30 of the normal-turn kills; G01: 44 % against 32 % x 1.30) -> the EXTRA-DAMAGE pile (heroes.EXTRA_DAMAGE_ROWS):
    the members credited to the normal attack (S2) ADD into P, the normal attack is x (1 + P), a Kills-row member (S3)
    is credited e x (1 + P);
  * Jasser L5 reads x1.24 on the burst (= (1.04 + 0.25) / 1.04: the damage-dealt pile multiplies the credit);
  * Gwen L4 reads x1.20 (a factor of its own: Gwen + Jasser = the PRODUCT, one pile off by 3.6 %);
  * Sonya L5 ("increasing Damage by 20 %") reads x1.14 on the burst after Hendrik's x1.20 -- read on 2026-10-09 as her
    20 % ADDING into the extra-damage pile (reading B); 2026-10-11: REJECTED -- Sonya S1 is the PET-FED pile
    (heroes.PET_FED_DAMAGE_ROWS, test_lab_engine_joiner_controls.py), (1 + p + 0.20) / (1 + p) with the captain's pet
    component p = 0.075 on 2026-10-09 (G06 printed with it, information only: its attacker carries Gatot L2's shield);
  * Wayne L3 (an extra attack every 4 turns dealing 60 %) moves the clock x1.14 and leaves the burst alone (x0.988).
Every damage multiplier over-delivers on the CLOCK by ~1.5 % at x1.2: STRUCTURAL, settled 2026-10-10 (Test E, E02 / E03:
with no shield on the dying side the clock ratio equals the burst ratio) -- the attacker's Gatot L2 shield, a flat
absorb once per turn (its size law OPEN), which the engine does not model; the clock ratios are printed next to the
observed ones, never asserted; the burst ratios are what the tests hit.

  (a) synthetic, exact under Fractions where the arithmetic allows: S3's credit per firing = e3 x (1 + e2) x the normal
      event; Sonya (outside the pile since 2026-10-11), Jasser, Gwen, Reina, Wayne each move it (or not) as measured, on
      the channel path and on the troop layer's per-event path; Dominic's (and Hervor S3's) rows on both channels; the
      pile's members, the pet-fed pile's, the extra attacks and the re-tagged rows are exactly the listed ones (catalog
      sweeps);
  (b) G01-G08 (2026-10-09) replayed (built from the folder's own JSON files with build_corpus.parse_v2_file -- the
      files declare type 2 and are never in the corpus): they abstain on the Gatot shield; the shield-free diagnostic
      (the defender's side dealing, as in the reports where the defender takes no damage) gives the burst ratios;
  (c) L01: the engine's S3 credit per firing / the Marksmen's normal-turn damage = 0.24 x 1.30;
  (d) the 2026-10-08 Gwen rows G01-G05 keep their burst ratios (x1.100 / x1.155 / x1.000 / x1.2058).
Not wired: nothing here reaches the app.
"""
from __future__ import annotations

import glob
import importlib.util
import os
import re
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

import pytest

from wos_sim import pvp_turn_engine as pte
from wos_sim.formula_research.lab_engine import Options, adapters, heroes, simulate
from wos_sim.formula_research.lab_engine import engine as eng
from wos_sim.formula_research.lab_engine.provenance import Provenance
from wos_sim.loader import load_skill_book
from wos_sim.models import DamageCategory, SkillSource, TroopType

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.abspath(os.path.join(HERE, "..", "data", "experiments"))
BUILD_CORPUS = os.path.join(EXPERIMENTS, "_corpus", "build_corpus.py")
JOINERS = "Gwen_Joiners_2026-10-09"
LADDER = "Lethality_Attack_Joiners_2026-10-07"
GWEN_0810 = "Gwen_TargetDT_2026-10-08"
MM, LAN, INF = TroopType.MARKSMAN, TroopType.LANCER, TroopType.INFANTRY
#: the observed clocks / burst readings of the 1,033-turn instrument (README / joiners_0909_fit.py), printed only
OBS_TURNS = {"G01": 1033, "G02": 850, "G03": 671, "G04": 813, "G05": 659, "G06": 717, "G07": 903, "G08": 712}


# =========================================================================== helpers
def unit(cls="Infantry", tier=1, count=1, A=1.0, D=1.0, L=1.0, H=1.0):
    return {"cls": cls, "tier": tier, "count": count, "fc": None, "eff": {"A": A, "D": D, "L": L, "H": H}}


def aisling(levels, slots):
    return heroes.HeroEntry("Aisling", "captain", "Marksman", tuple(levels), tuple(slots))


def joiner(hero, level):
    return heroes.HeroEntry(hero, "joiner", None, (level, None, None), (1,))


def value(hero, source, level, side="Friend", receiver="Marksman", attribute="Damage Dealt"):
    """The skill text's level-`level` value of the hero's catalog row (heroes.level_row)."""
    row = next(r for r in load_skill_book().for_hero(hero) if r.source == source and r.side.value == side
               and r.receiver.value == receiver and r.attribute.value == attribute)
    return pte._row_amount(heroes.level_row(hero, pte._slot_from_source(source), row, level)[0])


def stepped(monkeypatch):
    """Every turn stepped; returns ({(side, turn): the packets' Fraction}, {(side, turn): the turn's incoming})."""
    burst, inc = {}, {}
    monkeypatch.setattr(eng, "_fast_forward", lambda d, Y, turn, packet, limit: 0)
    orig_cp, orig_apply = eng._Direction._channel_packets, eng._apply

    def spy_cp(self, target, struck_cls, redirect, parts, mult):
        out = orig_cp(self, target, struck_cls, redirect, parts, mult)
        burst[(self.X.name, self.chan.turn)] = out
        return out

    def spy_apply(Y, d, turn, packet, alive):
        if packet is not None and not isinstance(packet, list):
            inc[(d.name, turn)] = packet[2]
        return orig_apply(Y, d, turn, packet, alive)
    monkeypatch.setattr(eng._Direction, "_channel_packets", spy_cp)
    monkeypatch.setattr(eng, "_apply", spy_apply)
    return burst, inc


#: the synthetic dealer: one T1 Marksman led by Aisling against a long T1 Infantry line (attacker -> defender only)
TARGET_COUNT = 40
HORIZON = 24                       # turns compared (S2 / S3 every 3, Wayne every 4: two common cycles of 12)


def run_dealer(extra=(), levels=(None, 1, 4), slots=(2, 3)):
    kit = {"hero_channels": heroes.SideSpec(role="rally", entries=(aisling(levels, slots),) + tuple(extra))}
    return simulate([unit("Marksman")], [unit("Infantry", count=TARGET_COUNT)], kit, None,
                    Options(directions=("att",)))


def turns_of(burst, inc, res):
    """{turn: (incoming, burst)} for the turns before the target's last (all full)."""
    end = res.wipe_turn["def"] or res.turns
    assert end > HORIZON, "the synthetic line must outlive the compared turns"
    return {t: (inc[("att", t)], burst.get(("att", t), Fraction(0))) for t in range(1, HORIZON + 1)}


@pytest.fixture
def e():
    """The values the synthetic tests read off the skill texts (levels as on the 1,033-turn instrument)."""
    return SimpleNamespace(
        e2=value("Aisling", SkillSource.SKILL_2, 1),               # +30 % (L1)
        e3=value("Aisling", SkillSource.SKILL_3, 4),               # 32 % (L4)
        s1=value("Aisling", SkillSource.SKILL_1, 1),               # +4 % damage dealt (L1)
        sonya=value("Sonya", SkillSource.SKILL_1, 5),              # +20 % "Damage" (L5)
        jasser=value("Jasser", SkillSource.SKILL_1, 5),            # +25 % damage dealt (L5)
        gwen=value("Gwen", SkillSource.SKILL_1, 4, side="Foe", receiver="Infantry", attribute="Damage Taken"),
        reina=value("Reina", SkillSource.SKILL_1, 5),              # +30 % normal-attack damage (L5)
        wayne3=value("Wayne", SkillSource.SKILL_1, 3),             # 60 % (L3)
        wayne5=value("Wayne", SkillSource.SKILL_1, 5),             # 100 % (L5)
    )


# =========================================================================== (a) synthetic
def test_s3_is_credited_e3_times_one_plus_e2_of_the_normal_event(monkeypatch, e):
    burst, inc = stepped(monkeypatch)
    res = run_dealer()
    t = turns_of(burst, inc, res)
    normal = t[1][0]                                                   # turn 1: no S2, no S3
    lift = Fraction(1.0 + e.e2)
    fired = [k for k, (_i, b) in t.items() if b]
    assert fired == [k for k in t if k % 3 == 0]                       # S3 every 3 turns, first at 3
    for k, (i, b) in t.items():
        if k % 3:
            assert i == normal and b == 0                              # a normal turn: the law hit alone
        else:
            assert b == Fraction(e.e3) * lift * normal                 # e3 x (1 + e2) x the normal event, exactly
            assert i == normal * lift + b                              # S2 credited to the normal attack, S3 on top
    rules = res.provenance.rules
    assert rules["attacker Aisling skill_2 lifts Aisling skill_3: x (1 + its value) on the turns both are active"][
        "status"] == "MEASURED"
    assert rules["the extra-damage pile lifts a burst as a factor of its own, multiplying the damage-dealt pile"][
        "status"] == "MEASURED"
    assert any(k.startswith("attacker Aisling skill_2: in the EXTRA-DAMAGE pile") and v["status"] == "MEASURED"
               for k, v in rules.items())


def test_sonya_is_outside_the_extra_damage_pile_and_multiplies_beside_s2(monkeypatch, e):
    """2026-10-11 (heroes.PET_FED_DAMAGE_ROWS; reading B -- Sonya adding into the extra-damage pile, 3791ac4 -- REJECTED by
    the Sonya battles of 2026-10-10): Sonya's row is the PET-FED pile, a factor of its own on the class's whole event.
    With no pile base declared it is read at p = 0, the upper bound x(1 + e_sonya): the normal turns AND the S2 / S3
    turns move by that one factor (reading B moved the S3 credit by (1 + e2 + e_sonya) / (1 + e2) instead).  The pile
    itself: test_lab_engine_joiner_controls.py (what its base p is: OPEN since 2026-10-17)."""
    burst, inc = stepped(monkeypatch)
    base = turns_of(burst, inc, run_dealer())
    burst.clear()
    inc.clear()
    res = run_dealer((joiner("Sonya", 5),))
    son = turns_of(burst, inc, res)
    normal = base[1][0]
    f = 1 + Fraction(e.sonya)                                          # p unknown: 0, the upper bound
    for k in son:
        assert son[k][0] == base[k][0] * f and son[k][1] == base[k][1] * f
        if k % 3 == 0:
            assert son[k][1] == Fraction(e.e3) * Fraction(1.0 + e.e2) * normal * f   # S2's lift untouched
            assert son[k][1] / base[k][1] != Fraction(1.0 + (e.sonya + e.e2)) / Fraction(1.0 + e.e2)   # not reading B
    rules = res.provenance.rules
    assert any(k.startswith("attacker Sonya skill_1: in the PET-FED pile") and v["status"] == "SUPPORTED"
               for k, v in rules.items())
    assert not any(k.startswith("attacker Sonya skill_1: in the EXTRA-DAMAGE pile") for k in rules)
    assert "attacker Sonya skill_1 lifts Aisling skill_3: x (1 + its value) on the turns both are active" not in rules
    # Sonya's row is in neither the damage-dealt pile nor the extra-damage pile
    assert not any("Sonya skill_1" in k and ("damage-dealt increase" in k or "extra-damage pile:" in k) for k in rules)
    assert "pile base unknown: Sonya S1 upper bound x(1 + 0.2); unvalidated (attacker Marksman)" in \
        res.provenance.flags


def test_jasser_multiplies_the_normal_event_and_the_credit_by_the_damage_dealt_pile(monkeypatch, e):
    burst, inc = stepped(monkeypatch)
    base = turns_of(burst, inc, run_dealer(levels=(1, 1, 4), slots=(1, 2, 3)))
    burst.clear()
    inc.clear()
    jas = turns_of(burst, inc, run_dealer((joiner("Jasser", 5),), levels=(1, 1, 4), slots=(1, 2, 3)))
    pile = (1 + e.s1 + e.jasser) / (1 + e.s1)                        # (1.04 + 0.25) / 1.04 = x1.2404
    assert pile == pytest.approx(1.2404, abs=5e-5)
    for k in jas:
        assert float(jas[k][0] / base[k][0]) == pytest.approx(pile, rel=1e-12)
        if k % 3 == 0:
            assert float(jas[k][1] / base[k][1]) == pytest.approx(pile, rel=1e-12)
            # still e3 x (1 + e2) of ITS normal event: the damage-dealt pile multiplies the credit
            assert float(jas[k][1] / jas[1][0]) == pytest.approx(e.e3 * (1 + e.e2), rel=1e-12)


def test_gwen_multiplies_everything(monkeypatch, e):
    burst, inc = stepped(monkeypatch)
    base = turns_of(burst, inc, run_dealer())
    burst.clear()
    inc.clear()
    res = run_dealer((joiner("Gwen", 4),))
    gwen = turns_of(burst, inc, res)
    for k in gwen:
        assert float(gwen[k][0] / base[k][0]) == pytest.approx(1 + e.gwen, rel=1e-12)
        if k % 3 == 0:
            assert float(gwen[k][1] / base[k][1]) == pytest.approx(1 + e.gwen, rel=1e-12)
    assert any("Gwen skill_1" in k and "damage-taken increase" in k and v["status"] == "MEASURED"
               for k, v in res.provenance.rules.items())


def test_reina_is_normal_only_and_leaves_the_credit_alone(monkeypatch, e):
    burst, inc = stepped(monkeypatch)
    base = turns_of(burst, inc, run_dealer())
    burst.clear()
    inc.clear()
    rei = turns_of(burst, inc, run_dealer((joiner("Reina", 5),)))
    normal = base[1][0]
    for k in rei:
        assert rei[k][1] == base[k][1]                                 # the burst is untouched, exactly
        if k % 3:
            assert rei[k][0] == normal * Fraction(1.0 + e.reina)       # the normal turns x (1 + 0.30), exactly
        else:                                                          # S2's turn: the two piles multiply
            assert rei[k][0] == normal * Fraction(1.0 + e.reina) * Fraction(1.0 + e.e2) + rei[k][1]


def test_wayne_adds_x_of_a_normal_event_every_4_turns_and_leaves_the_credit_alone(monkeypatch, e):
    burst, inc = stepped(monkeypatch)
    base = turns_of(burst, inc, run_dealer())
    burst.clear()
    inc.clear()
    res = run_dealer((joiner("Wayne", 3),))
    way = turns_of(burst, inc, res)
    normal = base[1][0]
    x = Fraction(e.wayne3)
    lift = Fraction(1.0 + e.e2)
    for k in way:
        assert way[k][1] == base[k][1]                                 # the credit is untouched, exactly
        if k % 4:
            assert way[k][0] == base[k][0]
        else:                                                          # X of the normal event, x (1 + e2) on an S2
            assert way[k][0] == base[k][0] + x * normal * (lift if k % 3 == 0 else 1)     # turn (2026-10-10)
    # on average: X / 4 x (2 + (1 + e2)) / 3 of a normal event per turn (two whole 12-turn cycles: Wayne on 4, 8, 12,
    # 16, 20, 24, S2 on 12 and 24)
    added = sum((way[k][0] - base[k][0] for k in way), Fraction(0))
    assert added / HORIZON == x / 4 * normal * (2 + lift) / 3
    rules = res.provenance.rules
    key = next(k for k in rules if k.startswith("attacker Wayne skill_1: an EXTRA ATTACK"))
    assert rules[key]["status"] == "MEASURED" and "level 3" in key and "60%" in key
    assert rules["an extra attack leaves the extra-damage bursts alone (no burst of its own, no lift)"][
        "status"] == "MEASURED"
    # 2026-10-10 (M09 / G07): the extra attack carries the kill-dash members (was "does not carry", ADOPTED)
    carry = next(k for k in rules if k.startswith("an extra attack carries the extra-damage pile's kill-dash"))
    assert rules[carry]["status"] == "MEASURED"
    assert "an extra attack does not carry the extra-damage pile" not in rules
    assert res.hero_triggers[("attacker", "joiner", "Wayne", "skill_1")] > 0
    # another level is the text's ladder, ADOPTED
    burst.clear()
    inc.clear()
    res5 = run_dealer((joiner("Wayne", 5),))
    way5 = turns_of(burst, inc, res5)
    assert way5[4][0] == base[4][0] + Fraction(e.wayne5) * normal
    key5 = next(k for k in res5.provenance.rules if k.startswith("attacker Wayne skill_1: an EXTRA ATTACK"))
    assert res5.provenance.rules[key5]["status"] == "ADOPTED"


def test_the_troop_layer_path_carries_the_pile_and_the_extra_attack(monkeypatch, e):
    """The R4 per-attack-event path (`_troop_inc`, used whenever the troop layer moves turn by turn -- here a T12 level
    on the dealer) applies the same two rules as `_channel_inc`: the pile on the normal attack (so S3's credit is e3 of
    the turn's normal part, both x (1 + e2)), the extra attack as X of the normal event."""
    burst, inc = stepped(monkeypatch)

    def run(extra=()):
        kit = {"hero_channels": heroes.SideSpec(role="rally", entries=(aisling((None, 1, 4), (2, 3)),) + tuple(extra)),
               "t12_levels": {"starfire": 1}}
        return simulate([unit("Marksman")], [unit("Infantry", count=TARGET_COUNT)], kit, None,
                        Options(directions=("att",)))
    base = run()
    assert base.provenance.rules.get("T12 Marksman damage-dealt increases (Meridian Phalanx, Starfire) add in the one "
                                     "damage-dealt pile")                  # the layer is on: the dynamic path
    b0 = turns_of(burst, inc, base)
    for k in (3, 6):
        normal_part = b0[k][0] - b0[k][1]
        assert float(b0[k][1] / normal_part) == pytest.approx(e.e3, rel=1e-12)     # both carry (1 + e2)
    burst.clear()
    inc.clear()
    w = turns_of(burst, inc, run((joiner("Wayne", 3),)))
    for k in (4, 8):
        assert w[k][0] == b0[k][0] * (1 + Fraction(e.wayne3))         # X of the normal event, exactly
    assert all(w[k][1] == b0[k][1] for k in w)


def test_dominic_damage_dealt_rows_read_on_both_channels(monkeypatch):
    # Dominic S1 (all classes) and S3 (Infantry, Marksmen) say "increasing damage dealt by", as Jasser: Both
    prov = Provenance()
    ch = heroes.Channels({"att": None, "def": heroes.SideSpec(role="garrison", entries=(
        heroes.HeroEntry("Dominic", "captain", "Lancer", (5, 5, 5), (1, 2, 3)),))},
        {"Infantry": 1}, {"Infantry": 1, "Lancer": 1, "Marksman": 1}, prov)
    s1, s3 = value("Dominic", SkillSource.SKILL_1, 5), value("Dominic", SkillSource.SKILL_3, 5)
    for troop, inc in ((INF, s1 + s3), (LAN, s1), (MM, s1 + s3)):
        assert ch.base.dd_factor("defender", troop, DamageCategory.SKILLS) == pytest.approx(1 + inc, rel=1e-15)
        assert ch.base.dd_factor("defender", troop, DamageCategory.NORMAL) == pytest.approx(1 + inc, rel=1e-15)
    s2 = next(b for b in ch.built if b.skill.slot == "skill_2")
    # 2026-10-10 sweep (FAMILY 2, heroes.DAMAGE_DEALT_REREAD): S2's "damage dealt per attack" Lancer row, inert before
    # (it lasted '1 Attacks'), is a damage-dealt pile row on both channels on its fire turns
    assert {r.damage_category for r in s2.skill.rows if r.side.value == "Friend"} == {DamageCategory.BOTH}
    assert {r.duration_unit.value for r in s2.skill.rows if r.side.value == "Friend"} == {"Turns"}
    for slot in ("skill_1", "skill_3"):
        rule = prov.rules[f"defender captain Dominic {slot}: its damage-dealt increases read on BOTH channels (the "
                          "catalog tags them Normal)"]
        assert rule["status"] == "ADOPTED" and rule["source"].startswith("by wording")
    # Hervor S3 ("increasing their damage dealt by", found by the catalog sweep): the same reading
    prov_h = Provenance()
    ch_h = heroes.Channels({"att": None, "def": heroes.SideSpec(role="garrison", entries=(
        heroes.HeroEntry("Hervor", "captain", "Infantry", (5, 5, 5), (3,)),))}, {"Infantry": 1}, {"Infantry": 1}, prov_h)
    h3 = value("Hervor", SkillSource.SKILL_3, 5, receiver="Infantry")
    assert ch_h.base.dd_factor("defender", INF, DamageCategory.SKILLS) == pytest.approx(1 + h3, rel=1e-15)
    assert prov_h.rules["defender captain Hervor skill_3: its damage-dealt increases read on BOTH channels (the "
                        "catalog tags them Normal)"]["status"] == "ADOPTED"
    # on a Kills row: a Dominic joiner now reaches Aisling's burst (x1.20 at level 5; x1.00 while it was Normal-only)
    burst, _inc = stepped(monkeypatch)
    base = run_dealer(levels=(None, None, 4), slots=(3,))
    b0 = next(v for (n, t), v in sorted(burst.items()) if v)
    burst.clear()
    run_dealer((joiner("Dominic", 5),), levels=(None, None, 4), slots=(3,))
    b1 = next(v for (n, t), v in sorted(burst.items()) if v)
    assert float(b1 / b0) == pytest.approx(1 + s1, rel=1e-12)
    assert base.turns


#: 2026-10-10 sweep (heroes FAMILY 3): "additional" / "more" for "extra" (Fred S3, Xura S2, Sonya S2) and "for each
#: attack" for "every N" (Rufus S2) were missed by the 2026-10-09 form
_FORM = re.compile(r"(?:extra|additional|more) damage", re.I)
_EVERY = re.compile(r"\bevery\b|\bfor each attack\b", re.I)
_TARGET_CLASS = re.compile(r"extra damage to enemy (?:infantry|lancers?|marksmen)", re.I)
_DAMAGE_BY = re.compile(r"increasing Damage by")                       # capital D: not "damage dealt"


def test_the_extra_damage_members_are_exactly_the_listed_rows():
    """Catalog sweep: the texts of the member form -- an own-event "X % extra / additional / more damage ... every N" (or
    "for each attack"; not the target-class bonuses "X % extra damage to enemy Lancers ...") -- are exactly
    EXTRA_DAMAGE_ROWS, and each listed skill has a FRIEND +Damage Dealt row as the lab reads its rows (heroes.lab_rows:
    Rufus S2 / Sonya S2 rebuilt from the catalog's Attack proxies, 2026-10-10); "increasing Damage by X %" is exactly
    PET_FED_DAMAGE_ROWS (2026-10-11: Sonya S1 left the extra-damage pile), each with a FRIEND +Damage Dealt row the pet-fed
    pile reads.  A new text of either form fails here until listed."""
    texts = pte._display_skill_effects()
    found, pet = set(), set()
    for (hero, slot), text in texts.items():
        if slot not in ("skill_1", "skill_2", "skill_3"):
            continue
        for clause in re.split(r"(?<!\d)[.;](?!\d)", text):
            if _FORM.search(clause) and _EVERY.search(clause) and not _TARGET_CLASS.search(clause):
                found.add((hero, slot))
            if _DAMAGE_BY.search(clause):
                pet.add((hero, slot))
    assert found == set(heroes.EXTRA_DAMAGE_ROWS)
    assert pet == set(heroes.PET_FED_DAMAGE_ROWS) == {("sonya", "skill_1")}
    assert not set(heroes.PET_FED_DAMAGE_ROWS) & set(heroes.EXTRA_DAMAGE_ROWS)
    book = load_skill_book()
    names = {h.casefold(): h for h in book.heroes()}
    for hero, slot in heroes.EXTRA_DAMAGE_ROWS:
        raw = [r for r in book.for_hero(names[hero]) if pte._slot_from_source(r.source) == slot]
        rows, _notes = heroes.lab_rows(names[hero], slot, raw)
        assert any(heroes.extra_row(SimpleNamespace(owner=names[hero], slot=slot), r) for r in rows), (hero, slot)
        assert heroes.EXTRA_DAMAGE_ROWS[(hero, slot)][0] in ("MEASURED", "SUPPORTED", "ADOPTED")
    for hero, slot in heroes.PET_FED_DAMAGE_ROWS:
        raw = [r for r in book.for_hero(names[hero]) if pte._slot_from_source(r.source) == slot]
        rows, _notes = heroes.lab_rows(names[hero], slot, raw)
        sk = SimpleNamespace(owner=names[hero], slot=slot)
        assert any(heroes.pet_fed_row(sk, r) for r in rows) and not any(heroes.extra_row(sk, r) for r in rows)
        assert heroes.PET_FED_DAMAGE_ROWS[(hero, slot)][0] == "SUPPORTED"
    # the near misses stay out, as documented
    for key in (("blanchette", "skill_3"), ("cara", "skill_3"), ("wayne", "skill_2"), ("ligeia", "skill_3"),
                ("magnus", "skill_3"), ("cara", "skill_2"), ("reina", "skill_1")):
        assert key not in heroes.EXTRA_DAMAGE_ROWS
    # the extra attacks: Wayne S1 and (2026-10-10 sweep, FAMILY 5) Reina S3; "increasing (their) damage dealt by" passive
    # rows tagged Normal: Dominic S1 / S3 (the brief) and Hervor S3 (found by this sweep: the joiner red team's same OPEN
    # item)
    assert set(heroes.EXTRA_ATTACK_SKILLS) == {("wayne", "skill_1"), ("reina", "skill_3")}
    retag = set()
    for (hero, slot), text in texts.items():
        if hero not in names or slot not in ("skill_1", "skill_2", "skill_3") or "damage dealt by" not in text:
            continue
        rows = [r for r in book.for_hero(names[hero]) if pte._slot_from_source(r.source) == slot]
        if any(r.side.value == "Friend" and r.attribute.value == "Damage Dealt" and pte._row_amount(r) > 0
               and r.damage_category == DamageCategory.NORMAL and pte._is_static_passive([r]) for r in rows):
            retag.add((hero, slot))
    assert retag == set(heroes.RETAGGED_BOTH)


# =========================================================================== (b) the 1,033-turn instrument
def _rows(folder, pattern):
    """Rows built from the folder's own JSON files by the corpus builder's parser (+ corrections.json), never through
    TYPE1_CORPUS.json -- the Gwen_Joiners files declare type 2.  Skipped without the folder."""
    files = sorted(glob.glob(os.path.join(EXPERIMENTS, folder, pattern)))
    if not files:
        pytest.skip(f"{folder} is not in this checkout")
    spec = importlib.util.spec_from_file_location("_build_corpus_for_extra_damage_tests", BUILD_CORPUS)
    bc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bc)
    bc.BASE_TABLE = bc.load_json(bc.TROOP_STATS_PATH)
    rows = [bc.parse_v2_file(Path(f), folder, bc.BASE_TABLE) for f in files]
    bc.apply_corrections(rows, bc.load_json(bc.CORRECTIONS_PATH))
    for r in rows:
        r["attacker"].pop("_stats_pct_full", None)
        r["defender"].pop("_stats_pct_full", None)
    return sorted(rows, key=lambda r: r["id"])


def _replay(row, opts, dealer="def"):
    """(Result, {turn: the dealer's packets}, {turn: the dealer's whole incoming}) of one run, every turn stepped.
    Both are read where `_channel_inc` forms them on the struck stack (a "front"-regime side evaluates the stream onto
    each live stack: the first evaluation of the turn is the one on the struck front stack)."""
    burst, inc = {}, {}
    orig_cp, orig_ci = eng._Direction._channel_packets, eng._Direction._channel_inc

    def spy_cp(self, target, struck_cls, redirect, parts, mult):
        v = orig_cp(self, target, struck_cls, redirect, parts, mult)
        if self.X.name == dealer:
            burst.setdefault(self.chan.turn, v)
        return v

    def spy_ci(self, turn, target, struck_cls=None, redirect=False):
        v = orig_ci(self, turn, target, struck_cls, redirect)
        if self.X.name == dealer:
            inc.setdefault(turn, v)
        return v
    eng._Direction._channel_packets, eng._Direction._channel_inc = spy_cp, spy_ci
    try:
        b = adapters.battle_from_corpus(row, channels=True)
        res = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], opts)
    finally:
        eng._Direction._channel_packets, eng._Direction._channel_inc = orig_cp, orig_ci
    return res, burst, inc


@pytest.fixture(scope="module")
def joiners0909():
    """{"G01": (row, default Result, one-direction Result, [the S3 burst per FULL firing])} for G01-G08: the default
    run (both directions, as fought) and the shield-free diagnostic of the observed clock -- the defender's side
    dealing only (in the reports the defender takes no damage), every firing full until the attacker's wipe."""
    out = {}
    for row in _rows(JOINERS, "G0[1-8]_*.json"):
        both, _b, _i = _replay(row, Options())
        one, burst, _i = _replay(row, Options(directions=("def",)))
        end = one.wipe_turn["att"] or one.turns
        out[row["id"][:3]] = (row, both, one, [v for t, v in sorted(burst.items()) if v and t < end])
    return out


def test_the_1033_turn_rows_abstain_on_the_gatot_shield(joiners0909):
    assert sorted(joiners0909) == [f"G0{i}" for i in range(1, 9)]
    for key, (row, both, one, bursts) in joiners0909.items():
        assert row["outcome"]["winner"] == "defender" and row["outcome"]["turns"] == OBS_TURNS[key], key
        assert both.winner == "uncertain" and both.abstain["flag"] == "gatot_shield_mechanism_unknown", key
        assert one.wipe_turn["att"] is not None and len(set(bursts)) == 1, key     # every firing full and equal


def test_the_1033_turn_burst_ratios(joiners0909):
    burst = {k: v[3][0] for k, v in joiners0909.items()}
    q = {k: burst[k] / burst["G01"] for k in burst}
    e2 = value("Aisling", SkillSource.SKILL_2, 1)
    s1 = value("Aisling", SkillSource.SKILL_1, 1)
    gwen = value("Gwen", SkillSource.SKILL_1, 4, side="Foe", receiver="Infantry", attribute="Damage Taken")
    jas = value("Jasser", SkillSource.SKILL_1, 5)
    son = value("Sonya", SkillSource.SKILL_1, 5)
    hen = -value("Hendrik", SkillSource.SKILL_1, 4, side="Foe", receiver="Infantry", attribute="Defense")
    assert float(q["G02"]) == pytest.approx(1 + gwen, rel=1e-9) and 1 + gwen == pytest.approx(1.20)
    assert float(q["G04"]) == pytest.approx((1 + s1 + jas) / (1 + s1), rel=1e-9)
    assert float(q["G04"]) == pytest.approx(1.2404, abs=5e-5)
    assert float(q["G03"]) == pytest.approx(float(q["G02"] * q["G04"]), rel=1e-9)
    # Sonya + Hendrik (2026-10-11): the divisor x Sonya's PET-FED factor (1 + p + 0.20) / (1 + p) on the burst too.  The
    # default run declares no pile base: p = 0, the upper bound x1.20 (reading B's (1 + e2 + 0.20) / (1 + e2) is
    # REJECTED); with the 9 October p = 0.075 (one pile size per day, GAME_RULES s.6v) see the print below
    assert float(q["G06"]) == pytest.approx((1 + hen) * (1 + son), rel=1e-9)
    assert float(q["G06"]) != pytest.approx((1 + hen) * (1 + e2 + son) / (1 + e2), rel=1e-6)
    assert q["G07"] == 1                                               # Wayne leaves the burst alone, exactly
    assert burst["G08"] == burst["G04"]                                # ... beside Jasser too
    obs = {"G02": 1.1978, "G03": 1.4977, "G04": 1.2386, "G05": 1.4869, "G06": 1.3695, "G07": 0.9875, "G08": 1.2401}
    print("\n1,033-turn instrument, S3 burst per full firing against G01 (engine / observed; G05 FLAGGED):")
    for k in sorted(obs):
        print(f"  {k}: engine x{float(q[k]):.4f}   observed x{obs[k]:.4f}")


def test_the_1033_turn_clock_ratios_are_printed_not_asserted(joiners0909):
    """The engine's own clock ratios (the shield-free one-direction wipe) next to the observed ones.  Every damage
    multiplier over-delivers on the observed clock by ~1.5 % at x1.2 (shield vs exponent: STRUCTURAL, OPEN) and G05 is
    FLAGGED, so nothing here is asserted beyond the order of the rows."""
    one = {k: v[2].wipe_turn["att"] for k, v in joiners0909.items()}
    print("\n1,033-turn instrument, clock against G01 (engine shield-free wipe / observed Gatot S2 count):")
    for k in sorted(one):
        print(f"  {k}: engine {one[k]:4d} turns x{one['G01'] / one[k]:.4f}   observed {OBS_TURNS[k]:4d} turns "
              f"x{OBS_TURNS['G01'] / OBS_TURNS[k]:.4f}")
    assert all(one[k] < one["G01"] for k in one if k != "G01")         # every joiner speeds the clock up


# =========================================================================== (c) the Lethality instrument
def test_l01_s3_credit_per_firing_is_24_percent_times_1_30_of_the_normal_turn():
    """L01 (2026-10-07): S3 per firing = 24 % x (1 + 0.30) = 31.2 % of the normal-turn kills.  The engine's credit per
    full firing against ITS normal-turn damage of the Marksmen (the burst's own class) is that, to float rounding; the
    whole side's normal turn also carries the defender's Infantry (1.4 % of it in the engine; the report's three joiner
    Infantry made 3 of the 700 kills), so that ratio is printed."""
    row = _rows(LADDER, "L01_*.json")[0]
    terms: dict = {}
    orig = eng._Direction._channel_inc

    def spy(self, turn, target, struck_cls=None, redirect=False):
        out = orig(self, turn, target, struck_cls, redirect)
        if self.X.name == "def" and turn == 1:
            mult = Fraction(self.plan.per_turn(turn, target.cls))
            for s, r in self.rate_parts(target):
                t = (Fraction(r) * mult * Fraction(self.chan.factor(self.X.name, s.cls, target.cls))
                     * self.chan.event_weight(self.X.name, s.cls))
                terms[s.cls] = terms.get(s.cls, Fraction(0)) + t
        return out
    eng._Direction._channel_inc = spy
    try:
        res, burst, inc = _replay(row, Options(directions=("def",)))
    finally:
        eng._Direction._channel_inc = orig
    e2, e3 = value("Aisling", SkillSource.SKILL_2, 1), value("Aisling", SkillSource.SKILL_3, 3)
    assert e3 * (1 + e2) == pytest.approx(0.312)
    first = next(v for t, v in sorted(burst.items()) if v)
    assert inc[1] == sum(terms.values(), Fraction(0))                  # the spy's terms are the turn's normal damage
    ratio_mm = first / terms["Marksman"]
    assert float(ratio_mm) == pytest.approx(0.312, rel=0.01)
    assert float(ratio_mm) == pytest.approx(e3 * (1 + e2), rel=1e-12)
    whole = first / inc[1]
    print(f"\nL01: S3 credit per firing / the Marksmen's normal turn = {float(ratio_mm):.4f}; / the whole side's normal "
          f"turn = {float(whole):.4f} (the Infantry's share {float(1 - terms['Marksman'] / inc[1]):.4f})")
    assert res.wipe_turn["att"] is not None


# =========================================================================== (d) the 2026-10-08 Gwen rows
def test_the_2026_10_08_gwen_rows_keep_their_burst_ratios():
    """GAME_RULES s.6v (Gwen rung, G04 / G05): burst per full firing against G01 = x1.100 (Gwen L2), x1.155 (+ Hervor
    L1), x1.000 (two Reina copies, normal-only), x1.2058 (Jessie L1 + Jasser L1 + Gwen L2) -- unchanged by the pile
    (S2 lifts every burst of the ladder alike)."""
    rows = [r for r in _rows(GWEN_0810, "G0[1-5]_*.json")]
    first = {}
    for row in rows:
        res, burst, _inc = _replay(row, Options())
        assert res.abstain["flag"] == "gatot_shield_mechanism_unknown", row["id"]
        first[row["id"][:3]] = next(v for t, v in sorted(burst.items()) if v and t < res.turns)
    q = {k: float(v / first["G01"]) for k, v in first.items()}
    s1, jessie = value("Aisling", SkillSource.SKILL_1, 1), value("Jessie", SkillSource.SKILL_1, 1)
    jasser = value("Jasser", SkillSource.SKILL_1, 1)
    gwen = value("Gwen", SkillSource.SKILL_1, 2, side="Foe", receiver="Infantry", attribute="Damage Taken")
    hervor = value("Hervor", SkillSource.SKILL_1, 1, attribute="Lethality")
    assert q["G02"] == pytest.approx(1 + gwen, rel=1e-9) and q["G02"] == pytest.approx(1.100)
    assert q["G03"] == pytest.approx((1 + gwen) * (1 + hervor), rel=1e-9) and q["G03"] == pytest.approx(1.155)
    assert first["G04"] == first["G01"]
    assert q["G05"] == pytest.approx((1 + gwen) * (1 + s1 + jessie + jasser) / (1 + s1), rel=1e-9)
    assert q["G05"] == pytest.approx(1.2058, abs=5e-5)
