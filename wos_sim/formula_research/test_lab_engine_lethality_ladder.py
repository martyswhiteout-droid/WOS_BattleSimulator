"""Stage 8R -- the Lethality / Attack / damage joiner ladder (L01-L12, 2026-10-07/08, GAME_RULES s.6v) in lab_engine.

What the ladder MEASURED (dealer side): Attack, Lethality and damage dealt enter one product, exponent 1 each, for
the normal hit AND for an own-event burst (Aisling S3's Kills row); the +5 % / +10 % twins are byte-identical.  It
also showed a KILL DASH for Aisling S2 in every report.  Here:
  (a) a burst is the skill % of its event's LAW damage -- the dealer's A x L x damage dealt over the target's D x H,
      no other factor (dealer side MEASURED; the target side ADOPTED until design test T4d);
  (i) twins: +x % Attack, +x % Lethality, +x % damage dealt on the dealer give identical turns, deaths and bursts;
  (ii) the burst per FULL firing scales with m, exponent 1;
  (iii) the twelve ladder rows replayed (they abstain on the Gatot shield; the shield-free result is the diagnostic),
      built from the experiment folder's own JSON files by the corpus builder's parser + corrections.json, so the
      replay does not depend on whether TYPE1_CORPUS.json has been rebuilt;
  (iv) Aisling S2 credits no kills (the kill dash): its extra damage is in the EXTRA-DAMAGE pile on its turns -- x 1.30
      on the Marksmen's normal attack, credited to it, and the lift of the S3 burst fired that turn (MEASURED
      2026-10-09 on two instruments; lab_engine.heroes.EXTRA_DAMAGE_ROWS, test_lab_engine_extra_damage.py);
  (v) damage-dealt increases ADD in one pile (heroes.LabMods): MEASURED for copies of one joiner skill (R09 / R10),
      ADOPTED across heroes (Aisling S1 beside the Jassers).
Not wired: nothing here reaches the app.
"""
from __future__ import annotations

import glob
import importlib.util
import json
import math
import os
from fractions import Fraction
from pathlib import Path

import pytest

from wos_sim import pvp_turn_engine as pte
from wos_sim.formula_research.lab_engine import Options, adapters, heroes, simulate
from wos_sim.formula_research.lab_engine import engine as eng
from wos_sim.formula_research.lab_engine.provenance import Provenance
from wos_sim.loader import load_skill_book
from wos_sim.models import (AffectingSide, CombatContext, DamageCategory, EffectReceiver, SkillAttribute, SkillBook,
                            SkillCategory, SkillEffect, SkillMechanic, SkillSource, TroopType)

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.abspath(os.path.join(HERE, "..", "data", "experiments"))
CORPUS = os.path.join(EXPERIMENTS, "_corpus", "TYPE1_CORPUS.json")
BUILD_CORPUS = os.path.join(EXPERIMENTS, "_corpus", "build_corpus.py")
FOLDER = "Lethality_Attack_Joiners_2026-10-07"
MM = TroopType.MARKSMAN
CLASSES = ("Infantry", "Lancer", "Marksman")
_CATEGORY = {"Attack": SkillCategory.OFFENSIVE, "Lethality": SkillCategory.OFFENSIVE,
             "Damage Dealt": SkillCategory.DAMAGE_DEALT}


def unit(cls="Infantry", tier=1, count=1, A=1.0, D=1.0, L=1.0, H=1.0):
    return {"cls": cls, "tier": tier, "count": count, "fc": None, "eff": {"A": A, "D": D, "L": L, "H": H}}


def aisling(levels=(None, None, 5), slots=(3,)):
    return heroes.HeroEntry("Aisling", "captain", "Marksman", tuple(levels), tuple(slots))


def twin_book(monkeypatch, stat, x):
    """The catalog plus ONE synthetic joiner "Twin" whose Skill 1 is a passive +x on one stat (every class, damage
    channel Both) and nothing else -- a bare +x buff.  x = 1 (+100 %) keeps every float exact: the stat route halves
    the clock and the damage-dealt route doubles the rate, both exact in binary, so the twins compare as Fractions."""
    real = load_skill_book()
    extra = [SkillEffect(hero="Twin", source=SkillSource.SKILL_1, context=CombatContext.ALL, side=AffectingSide.FRIEND,
                         receiver=EffectReceiver(c), attribute=SkillAttribute(stat), amount=x,
                         mechanic=SkillMechanic.STATS_BASED, damage_category=DamageCategory.BOTH,
                         category=_CATEGORY[stat]) for c in CLASSES]
    monkeypatch.setattr(heroes, "load_skill_book", lambda: SkillBook(list(real) + extra))


def stepped(monkeypatch):
    """Every turn stepped (no exact jump); returns ({turn: the burst Fraction of the turn}, {turn: incoming Fraction})
    of the next one-direction simulate call(s) -- the burst = what `_channel_packets` adds to the turn."""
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


def run_dealer(extra=(), target=None, levels=(None, None, 5)):
    """N = 1 T1 Marksman led by Aisling (Skill 3 only) against six T1 Infantry, attacker -> defender only."""
    kit = {"hero_channels": heroes.SideSpec(role="rally", entries=(aisling(levels),) + tuple(extra))}
    return simulate([unit("Marksman")], [target or unit("Infantry", count=6)], kit, None,
                    Options(directions=("att",)))


def full_firings(burst, res, name="att"):
    """The burst of every firing on a turn BEFORE the target's last turn (a firing on the dying turn is partial in the
    game report: the ladder's 57 / 53 against 56)."""
    end = res.wipe_turn["def" if name == "att" else "att"] or res.turns
    return [v for (n, t), v in sorted(burst.items()) if n == name and v and t < end]


def outcome(res):
    return (res.winner, res.turns, res.capped, tuple(res.att_deaths), tuple(res.def_deaths),
            tuple(sorted(res.wipe_turn.items())))


# =========================================================================== (a) the burst is the law's own damage
def test_an_own_event_burst_is_its_percent_of_the_events_law_damage_with_no_other_factor(monkeypatch):
    burst, inc = stepped(monkeypatch)
    res = run_dealer()
    s3 = next(r for r in load_skill_book().for_hero("Aisling") if r.source == SkillSource.SKILL_3)
    fired = [t for (n, t), v in burst.items() if v]
    assert fired and all(t % int(s3.frequency) == 0 for t in fired)    # every N turns, first at N (catalog cadence)
    pct = Fraction(pte._row_amount(heroes.level_row("Aisling", "skill_3", s3, heroes.DEFAULT_LEVEL)[0]))
    normal = inc[("att", 1)]                                            # a turn with no burst: the law hit alone
    for t in fired[:-1]:
        assert burst[("att", t)] == pct * normal                        # exactly X % of the event's law damage
        assert inc[("att", t)] == normal + burst[("att", t)]
    # the TARGET's Defense x Health divides the burst exactly as it divides the hit (ADOPTED until T4d)
    burst.clear()
    inc.clear()
    run_dealer(target=unit("Infantry", count=6, D=2.0))
    t0 = next(t for (n, t), v in sorted(burst.items()) if v)
    assert burst[("att", t0)] == pct * inc[("att", 1)] and inc[("att", 1)] == normal / 2
    rules = res.provenance.rules
    assert rules["attacker Aisling skill_3: the burst is its % of the event's law damage and moves with the dealer's "
                 "Attack x Lethality x damage dealt, exponent 1 (no other factor)"]["status"] == "MEASURED"
    assert rules["an own-event burst is divided by the target's Defense x Health (in the clock) and its damage-taken "
                 "channel exactly like the normal hit"]["status"] == "ADOPTED"
    assert any(v["status"] == "MEASURED" and "own-event burst" in k for k, v in rules.items())


# =========================================================================== (i) twins
@pytest.mark.parametrize("stat", ["Lethality", "Damage Dealt"])
def test_twins_attack_lethality_and_damage_dealt_give_identical_battles_exactly(monkeypatch, stat):
    burst, _ = stepped(monkeypatch)
    twin = (heroes.HeroEntry("Twin", "joiner", None, (heroes.DEFAULT_LEVEL, None, None), (1,)),)
    twin_book(monkeypatch, "Attack", 1.0)
    attack = run_dealer(twin)
    b_attack = dict(burst)
    burst.clear()
    twin_book(monkeypatch, stat, 1.0)
    other = run_dealer(twin)
    assert outcome(other) == outcome(attack)                            # turns and every death, exactly
    assert burst == b_attack                                            # every burst, as exact Fractions
    burst.clear()
    plain = run_dealer()
    assert full_firings(b_attack, attack)[0] == 2 * full_firings(burst, plain)[0]      # and it IS the +100 %
    assert attack.turns < plain.turns


def test_the_real_level_1_joiners_are_twins_too(monkeypatch):
    # Seo-yoon / Hervor / Jasser Skill 1 at level 1 (+5 % Attack / Lethality / damage dealt, the ladder's joiners).
    # Attack and Lethality enter the clock as one product A x L: identical.  Damage dealt multiplies the RATE as its own
    # exact factor while the stats enter the clock as floats, so its burst agrees to float rounding of the rate only.
    burst, _ = stepped(monkeypatch)
    out = {}
    for hero in ("Seo-yoon", "Hervor", "Jasser"):
        burst.clear()
        res = run_dealer((heroes.HeroEntry(hero, "joiner", None, (1, None, None), (1,)),))
        out[hero] = (res, full_firings(burst, res))
    (ra, ba), (rl, bl), (rd, bd) = out["Seo-yoon"], out["Hervor"], out["Jasser"]
    assert outcome(ra) == outcome(rl) == outcome(rd)
    assert ba == bl
    assert all(math.isclose(a, d, rel_tol=1e-12) for a, d in zip(ba, bd))


# =========================================================================== (ii) exponent 1
@pytest.mark.parametrize("stat", ["Attack", "Lethality", "Damage Dealt"])
def test_the_burst_per_full_firing_scales_with_m_with_exponent_one(monkeypatch, stat):
    burst, _ = stepped(monkeypatch)
    base = run_dealer()
    b1 = full_firings(burst, base)
    assert len(b1) >= 3 and len(set(b1)) == 1                           # a steady burst, several full firings
    twin = (heroes.HeroEntry("Twin", "joiner", None, (heroes.DEFAULT_LEVEL, None, None), (1,)),)
    for x in (0.15, 0.25):
        burst.clear()
        twin_book(monkeypatch, stat, x)
        res = run_dealer(twin)
        bm = full_firings(burst, res)
        assert len(bm) >= 3 and res.turns < base.turns
        exponent = math.log(bm[0] / b1[0]) / math.log(1 + x)
        assert exponent == pytest.approx(1.0, abs=1e-12)


# =========================================================================== (iii) the twelve ladder rows
def _ladder_rows():
    """The twelve rows built from the experiment folder's own JSON files by the corpus builder's parser
    (`build_corpus.parse_v2_file`), with `_corpus/corrections.json` applied (the L07 joiner level) -- exactly what a
    rebuild puts in TYPE1_CORPUS.json, whether or not the corpus file has been rebuilt.  Skipped without the folder."""
    files = sorted(glob.glob(os.path.join(EXPERIMENTS, FOLDER, "L[0-9][0-9]_*.json")))
    if not files:
        pytest.skip(f"{FOLDER} is not in this checkout")
    spec = importlib.util.spec_from_file_location("_build_corpus_for_ladder_tests", BUILD_CORPUS)
    bc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bc)
    bc.BASE_TABLE = bc.load_json(bc.TROOP_STATS_PATH)
    rows = [bc.parse_v2_file(Path(f), FOLDER, bc.BASE_TABLE) for f in files]
    bc.apply_corrections(rows, bc.load_json(bc.CORRECTIONS_PATH))       # the other entries match none of these rows
    for r in rows:
        r["attacker"].pop("_stats_pct_full", None)
        r["defender"].pop("_stats_pct_full", None)
    return sorted(rows, key=lambda r: r["id"])


@pytest.fixture(scope="module")
def ladder():
    """{"L01": (row, Result, [burst Fraction per FULL firing], {skills that fired a packet})} for L01-L12, both
    directions as the reports fought them (the engine's default reading)."""
    rows = _ladder_rows()
    out = {}
    orig_cp, orig_pk = eng._Direction._channel_packets, heroes.Channels.packets
    for row in rows:
        burst, fired = {}, set()

        def spy_cp(self, target, struck_cls, redirect, parts, mult, _b=burst):
            v = orig_cp(self, target, struck_cls, redirect, parts, mult)
            if self.X.name == "def":
                _b[self.chan.turn] = v
            return v

        def spy_pk(self, side, _f=fired):
            v = orig_pk(self, side)
            _f.update((side, sk.owner, sk.slot) for *_x, sk in v)
            return v
        eng._Direction._channel_packets, heroes.Channels.packets = spy_cp, spy_pk
        try:
            b = adapters.battle_from_corpus(row, channels=True)
            res = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options())
        finally:
            eng._Direction._channel_packets, heroes.Channels.packets = orig_cp, orig_pk
        out[row["id"][:3]] = (row, res, [v for t, v in sorted(burst.items()) if v and t < res.turns], fired)
    return out


def _pile(row, stat, joiners_only=True):
    """The defender's summed Skill-1 value on `stat` for its Marksmen at the recorded levels (the skill text's ladder):
    the joiners', and with joiners_only=False the captains' Skill 1 too (Aisling S1's damage dealt)."""
    book = load_skill_book()
    total = 0.0
    for h in row["defender"]["heroes"]:
        joiner = "joiner" in h["slot"].lower()
        if (joiners_only and not joiner) or not (joiner or h["slot"] == "Skill 1"):
            continue
        r = next((r for r in book.for_hero(h["hero"]) if r.source == SkillSource.SKILL_1
                  and r.receiver.value == "Marksman"), None)
        if r is not None and r.attribute.value == stat:
            total += pte._row_amount(heroes.level_row(h["hero"], "skill_1", r, h["level"])[0])
    return total


def test_the_ladder_rows_built_from_the_folder_are_the_corpus_rows():
    """The fixture's rows equal TYPE1_CORPUS.json's when the corpus has been rebuilt with the folder (else skipped)."""
    built = {r["id"]: r for r in _ladder_rows()}
    with open(CORPUS, encoding="utf-8") as fh:
        corpus = {r["id"]: r for r in json.load(fh)["rows"] if r["folder"] == FOLDER}
    if not corpus:
        pytest.skip("TYPE1_CORPUS.json has not been rebuilt with the ladder")
    assert built == corpus


def test_the_ladder_rows_abstain_on_the_gatot_shield_and_the_diagnostic_clock_runs(ladder):
    assert sorted(ladder) == [f"L{i:02d}" for i in range(1, 13)]
    for key, (row, res, bursts, fired) in ladder.items():
        assert res.winner == "uncertain" and res.abstain["flag"] == "gatot_shield_mechanism_unknown", key
        assert res.turns is not None and bursts, key                    # the shield-free clock, with full firings
        assert row["outcome"]["winner"] == "defender"


def test_the_twin_rows_are_identical(ladder):
    # +5 %: Hervor (Lethality) / Seo-yoon (Attack); +10 %: two Hervors / two Seo-yoons.  Turns and every attacker death
    # exactly; the burst to float rounding (the stats enter the clock as floats).
    for group in (("L02", "L05"), ("L03", "L06")):
        first = ladder[group[0]]
        for key in group[1:]:
            other = ladder[key]
            assert other[1].turns == first[1].turns and other[1].att_deaths == first[1].att_deaths, key
            assert len(other[2]) == len(first[2]) and all(
                math.isclose(a, b, rel_tol=1e-12) for a, b in zip(other[2], first[2])), key
    # the damage-dealt rungs (one / two / three Jassers) keep their stat twin's clock; their burst is not the stat
    # twin's to the last digit because Aisling S1's +4 % damage dealt is in the same pile (next test)
    for a, b in (("L02", "L08"), ("L03", "L09"), ("L04", "L10")):
        assert ladder[a][1].turns == ladder[b][1].turns, b


def test_damage_dealt_copies_add_in_one_pile_on_the_ladder(ladder):
    # MEASURED for the copies (R09 / R10 = R03 / R04 in the game); Aisling S1 in the same pile ADOPTED (heroes.LabMods).
    # The burst per full firing against L01 is (1 + S1 + the Jassers) / (1 + S1), not the product of (1 + 5 %).
    base = ladder["L01"][2][0]
    s1 = _pile(ladder["L01"][0], "Damage Dealt", joiners_only=False)
    assert s1 > 0
    for key, k in (("L08", 1), ("L09", 2), ("L10", 3)):
        jassers = _pile(ladder[key][0], "Damage Dealt")
        one_pile = (1 + s1 + jassers) / (1 + s1)
        assert float(ladder[key][2][0] / base) == pytest.approx(one_pile, rel=1e-12), key
        if k > 1:
            assert abs(one_pile - (1 + jassers / k) ** k) > 1e-6       # the product reading is distinct here


def test_the_damage_dealt_pile_adds_increases_and_divides_by_the_cuts():
    m = heroes.LabMods()
    for x in (0.05, 0.05, 0.04):
        m.add_dd("defender", MM, x)
    m.add_dd("defender", MM, -0.06)
    assert m.dd_factor("defender", MM) == (1.0 + (0.05 + 0.05 + 0.04)) / (1.0 + 0.06)
    assert m.dd_factor("defender", MM, DamageCategory.SKILLS) == m.dd_factor("defender", MM)    # "Both" rows
    m.add_dd("defender", MM, 0.30, DamageCategory.NORMAL)        # a NORMAL-channel increase (Reina S1's kind)
    assert m.dd_factor("defender", MM) == (1.0 + (0.05 + 0.05 + 0.04 + 0.30)) / (1.0 + 0.06)
    assert m.dd_factor("defender", MM, DamageCategory.SKILLS) == (1.0 + (0.05 + 0.05 + 0.04)) / (1.0 + 0.06)
    m.add_dd("defender", MM, -1.0)                                                           # a negation still zeroes
    assert m.dd_factor("defender", MM) == 0.0
    # the channels build their passives into it: two Jasser joiners at level 1 beside Aisling S1 at level 1
    joiner = heroes.HeroEntry("Jasser", "joiner", None, (1, None, None), (1,))
    ch = heroes.Channels({"att": None, "def": heroes.SideSpec(role="garrison", entries=(
        aisling((1, None, None), (1,)), joiner, joiner))}, {"Infantry": 1}, {"Marksman": 1}, Provenance())
    book = load_skill_book()
    s1 = pte._row_amount(heroes.level_row("Aisling", "skill_1", next(r for r in book.for_hero("Aisling")
                                                                    if r.source == SkillSource.SKILL_1), 1)[0])
    j1 = pte._row_amount(heroes.level_row("Jasser", "skill_1", next(r for r in book.for_hero("Jasser")
                                                                   if r.source == SkillSource.SKILL_1), 1)[0])
    assert isinstance(ch.base, heroes.LabMods)
    assert ch.base.dd_factor("defender", MM) == pytest.approx(1.0 + s1 + 2 * j1, rel=1e-15)


def test_r07_is_plus_25_percent_attack_and_faster_than_r04(ladder):
    r04, r07 = ladder["L04"], ladder["L07"]
    assert _pile(r07[0], "Attack") == pytest.approx(0.25) and _pile(r04[0], "Lethality") == pytest.approx(0.15)
    assert r07[0]["corrections_applied"] and r07[0]["corrections_applied"][0]["verified_by"].startswith("Martin 2026-10-08")
    assert r07[1].turns < r04[1].turns                                  # 18 v 20 in the game; 17 v 18 shield-free
    # the burst per full firing moves with the pile, exponent 1: (1 + 0.25) / (1 + 0.15)
    ratio = r07[2][0] / r04[2][0]
    assert float(ratio) == pytest.approx((1 + _pile(r07[0], "Attack")) / (1 + _pile(r04[0], "Lethality")), rel=1e-12)
    base = ladder["L01"][2][0]
    for key, stat in (("L02", "Lethality"), ("L03", "Lethality"), ("L04", "Lethality"), ("L05", "Attack"),
                      ("L06", "Attack"), ("L07", "Attack")):
        assert float(ladder[key][2][0] / base) == pytest.approx(1 + _pile(ladder[key][0], stat), rel=1e-12), key


# =========================================================================== (iv) Aisling S2 credits no kills
def test_aisling_s2_credits_no_kills_in_the_ladder(ladder):
    for key, (row, res, _b, fired) in ladder.items():
        assert ("def", "Aisling", "skill_2") not in fired, key
        assert ("def", "Aisling", "skill_3") in fired, key
        s2 = next(h for h in row["defender"]["heroes"] if h["hero"] == "Aisling" and h["slot"] == "Skill 2")
        assert s2["kills"] == 0 and s2["triggers"] > 0                  # the report: a kill dash, normalised to 0
        assert res.hero_triggers[("defender", "captain", "Aisling", "skill_2")] > 0     # it still fires


def test_aisling_s2_is_in_the_extra_damage_pile_on_its_turns_and_lifts_s3():
    # 2026-10-09 (GAME_RULES s.6v, heroes.EXTRA_DAMAGE_ROWS): S2's +30 % is no longer a NORMAL-channel damage-dealt
    # increase whose burst lift was ASSUMED absent -- it is in the EXTRA-DAMAGE pile on its turns (x (1 + 0.30) on the
    # Marksmen's normal attack, credited to it) and lifts the S3 burst fired that turn x1.30 (MEASURED on two
    # instruments); the arithmetic is test_lab_engine_extra_damage.py's
    prov = Provenance()
    ch = heroes.Channels({"att": None, "def": heroes.SideSpec(role="garrison", entries=(aisling((1, 1, 3), (2, 3)),))},
                         {"Infantry": 1}, {"Marksman": 1}, prov)
    s2 = next(r for r in load_skill_book().for_hero("Aisling")
              if r.source == SkillSource.SKILL_2 and r.side.value == "Friend")
    lv1 = heroes.level_row("Aisling", "skill_2", s2, 1)[0]                # the text's level-1 value (+30 %)
    period, horizon = int(s2.frequency), 3 * int(s2.frequency)
    on = []
    for t in range(1, horizon + 1):
        live = {"att": {"Infantry": 1}, "def": {"Marksman": 1}}
        ch.begin_turn(t, live)
        fired = {sk.slot: sk for *_x, sk in ch.packets("def")}
        assert "skill_2" not in fired                                   # never its own packet
        assert ch.mods.dd_factor("defender", MM, DamageCategory.NORMAL) == 1.0      # not the damage-dealt pile
        assert ch.mods.dd_factor("defender", MM, DamageCategory.SKILLS) == 1.0
        pile = ch.pile("def", "Marksman")
        if pile != 1.0:
            on.append(t)
            assert pile == 1.0 + pte._row_amount(lv1) and "skill_3" in fired
            assert ch.lift("def", "Marksman", fired["skill_3"]) == pile               # the burst is lifted (MEASURED)
        ch.end_turn(live)
    assert on == [t for t in range(1, horizon + 1) if t % period == 0]
    name = ("defender Aisling skill_2: in the EXTRA-DAMAGE pile of the Marksman: adds with the class's other "
            "extra-damage rows while active; the normal attack x (1 + the pile), credited to it (no packet of its own)")
    assert prov.rules[name]["status"] == "MEASURED" and "KILL DASH" in prov.rules[name]["source"]
    assert prov.rules["defender Aisling skill_2 lifts Aisling skill_3: x (1 + its value) on the turns both are "
                      "active"]["status"] == "MEASURED"
    assert not any("does not lift a burst" in k for k in prov.rules)


def test_the_normal_channel_reading_moves_exactly_the_listed_catalog_rows():
    """Catalog sweep: the rows the army engine makes packets and the lab engine reads as NORMAL-channel increases are
    exactly NORMAL_CHANNEL_ROWS (Aisling S2, re-encoded 2026-10-08 on the L01-L12 kill dash; Ligeia S3, coded Normal in
    the workbook).  A new catalog row on this path fails here until it is listed with its evidence."""
    book = load_skill_book()
    moved, reread = set(), set()
    for hero in book.heroes():
        for source in (SkillSource.SKILL_1, SkillSource.SKILL_2, SkillSource.SKILL_3):
            raw = tuple(r for r in book.for_hero(hero) if r.source == source)
            # the rows as the lab reads them (2026-10-10, heroes.lab_rows: Sonya S2's proxy rebuilt with a NORMAL row)
            rows, _notes = heroes.lab_rows(hero, pte._slot_from_source(source), raw)
            for r in rows:
                if pte._row_is_direct_damage_for_skill(r, rows) and not heroes.is_packet_row(r, rows):
                    key = (hero.casefold(), pte._slot_from_source(source))
                    (moved if r.damage_category == DamageCategory.NORMAL else reread).add(key)
    assert moved == set(heroes.NORMAL_CHANNEL_ROWS)
    # 2026-10-10 (the wording sweep, FAMILY 2): "increasing ... Damage Dealt by" rows the army engine makes packets are
    # read in the damage-dealt pile on both channels instead -- DAMAGE_DEALT_REREAD's packets
    assert reread == {("gordon", "skill_2"), ("flint", "skill_1")} and reread <= set(heroes.DAMAGE_DEALT_REREAD)
    s2 = [r for r in book.for_hero("Aisling") if r.source == SkillSource.SKILL_2 and r.side.value == "Friend"]
    s3 = [r for r in book.for_hero("Aisling") if r.source == SkillSource.SKILL_3]
    assert [r.damage_category for r in s2] == [DamageCategory.NORMAL]
    assert [r.damage_category for r in s3] == [DamageCategory.SKILLS] and heroes.is_packet_row(s3[0], tuple(s3))
