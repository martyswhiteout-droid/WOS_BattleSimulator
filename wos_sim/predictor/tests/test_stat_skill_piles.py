"""Hero stat skills add in ONE pile per stat and sit OUTSIDE every panel
(Health ladder H01-H11, 2026-10-01 / 10-02; GAME_RULES.md s.6t; PATCH_NOTES.md 2026-10-02).

    effective stat = TierBase x (1 + standard pile) x (1 + widget + items) x (1 + SUM of hero skill increases)

The displayed panel (scout report, battle report, the browser's Final Stats) carries the
first two factors. Hero expedition skills - captains' included - are in no panel, so the
turn engine adds the third factor in battle: every hero's positive increase on a stat ADDS
into one pile, the pile multiplies the panel at face value, and widget rows of a raw
profile form a second pile that multiplies in as well.

WHAT IS MEASURED AND WHAT IS ADOPTED. The Health ladder measured Health only, with two
different CAPTAINS' passive skills (Eleonora S1, Patrick S1), one widget and one buff item.
Joiners, copies of one skill, timed rows and Attack / Defense / Lethality are ADOPTED by the
engine on the same rule, not measured.

These tests drive the real code path (skill_defs_from_matchup -> _passive_mods ->
_stat_multiplier):

  * pile arithmetic: two heroes' +25 % make +50 %, four copies +100 % (adopted), widget x
    skill whatever the row order, order independence with a troop-skill row present;
  * the law's factor: the engine's stat multiplier returns the law's effective-Health factor
    at the recorded skill levels, and that factor fits the eleven recorded clocks. This is NOT
    a replay of the battles: the engine does not yet reproduce H01-H11 end to end - the strict
    xfail at the end of the ladder section says why;
  * what the Health ladder did NOT measure keeps its arithmetic: enemy stat cuts, troop-skill
    stat rows and damage dealt / taken rows (reference values recorded from the engine as it
    was at HEAD a73a517, before this change). A hero's own penalty (Seigel S2) keeps its
    product form too, but a captain's now APPLIES on a final panel (it was suppressed);
  * captains: a final panel no longer hides a captain's stat skill;
  * the displayed-win% fold counts the same pile (winprob._joiner_mults).
"""
import itertools
import json
import math
import random
from pathlib import Path

import pytest

from wos_sim import pvp_turn_engine as te
from wos_sim.loader import load_skill_book
from wos_sim.models import SkillSource, StatType, TroopType
from wos_sim.predictor import construct, winprob
from wos_sim.predictor.profiles import ClassQuality, Matchup, SideProfile
from wos_sim.pvp_engine import A, D, H, L

EXPERIMENT = (Path(__file__).resolve().parents[2] / "data" / "experiments"
              / "Health_Eleanora_Patrick_2026-10-01")
CLASSES = ("Infantry", "Lancer", "Marksman")
STATS = ("Attack", "Defense", "Lethality", "Health")
ALL3 = (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN)
PROD = {**te.BEST_PARAMS, **te.TURN_PARAMS}          # what simulate_turns runs with
GAMMA, FLOOR = PROD["mod_gamma"], PROD["stat_floor"]


# ------------------------------------------------------------------------- helpers
def _side(role, *, leads=None, joiners=None, panel=5.0, tier=6, fc=1, final=True,
          widgets_in_panel=True, total=300_000):
    return SideProfile(
        role=role, troops_total=total,
        panel={(c, s): panel for c in CLASSES for s in STATS},
        formation={"Infantry": 0.4, "Lancer": 0.3, "Marksman": 0.3},
        quality={c: ClassQuality(tier=tier, fc=fc, t12_stack=0) for c in CLASSES},
        panel_is_final=final, widgets_in_panel=widgets_in_panel,
        lead_heroes=dict(leads or {}), joiners=list(joiners or []))


def _build(own, enemy):
    return construct.build(Matchup(own, enemy), apply_legacy_skills=False)


def _defs(con):
    return te.skill_defs_from_matchup(con, dict(con.engine_params))


def _stacks(con):
    return (te._clone_units(con.attacker_units), te._clone_units(con.defender_units))


def _passive(own, enemy):
    con = _build(own, enemy)
    defs = _defs(con)
    a, d = _stacks(con)
    return con, defs, te._passive_mods(defs, a, d)


def _delivered(mods, side, troop, stat):
    """The factor the engine really multiplies a stat by (production mod_gamma / floor)."""
    return te._stat_multiplier(mods, side, troop, stat, mod_gamma=GAMMA, stat_floor=FLOOR)


def _increments(mods):
    keys = set(mods.stat) | set(mods.skill_stat) | set(mods.special_stat)
    return {k: mods.stat_increment(*k) for k in keys}


# -------------------------------------------------------------- 1. the pile arithmetic
class TestSkillPileArithmetic:
    def test_two_different_heroes_health_25_add_to_150_not_156(self):
        # Eleonora S1 (captain) and Patrick S1 (joiner): both Health +25 % on all troops.
        own = _side("rally", leads={"Infantry": "Eleonora"}, joiners=["Patrick"])
        _con, _defs_, mods = _passive(own, _side("garrison", panel=5.1))
        for troop in ALL3:
            assert mods.skill_stat[("attacker", troop, H)] == pytest.approx(0.50)
            assert 1.0 + mods.stat_increment("attacker", troop, H) == pytest.approx(1.50)
            assert 1.0 + mods.stat_increment("attacker", troop, H) != pytest.approx(1.5625)
            assert _delivered(mods, "attacker", troop, H) == pytest.approx(1.50)
            # nothing leaked into the other accumulators or onto the enemy
            assert ("attacker", troop, H) not in mods.stat
            assert ("attacker", troop, H) not in mods.special_stat
            assert ("defender", troop, H) not in mods.skill_stat

    def test_four_copies_of_one_joiner_add_to_100_percent(self):
        own = _side("rally", joiners=["Patrick"] * 4)
        _con, _defs_, mods = _passive(own, _side("garrison", panel=5.1))
        for troop in ALL3:
            assert mods.skill_stat[("attacker", troop, H)] == pytest.approx(1.00)
            assert _delivered(mods, "attacker", troop, H) == pytest.approx(2.00)
            assert _delivered(mods, "attacker", troop, H) != pytest.approx(1.25 ** 4)

    def test_a_widget_row_and_a_skill_row_multiply_whatever_the_row_order(self):
        # Raw profile (the widget is NOT in the panel): Eleonora's garrison widget
        # (Health +15 %, special pile) and her S1 (Health +25 %, skill pile) must give
        # (1 + 0.15)(1 + 0.25) however the skill list happens to be ordered.
        own = _side("garrison", leads={"Infantry": "Eleonora"}, final=False,
                    widgets_in_panel=False)
        enemy = _side("rally", panel=5.1, final=False)
        con = _build(own, enemy)
        defs = _defs(con)
        assert any(s.is_widget for s in defs), "the raw profile must carry the widget def"
        a, d = _stacks(con)
        want = 1.15 * 1.25
        hero = [s for s in defs if s.owner == "Eleonora"]
        rest = [s for s in defs if s.owner != "Eleonora"]
        assert len(hero) == 4                       # S1, S2, S3 and the widget
        orders = [list(perm) + rest for perm in itertools.permutations(hero)]     # all 24
        rng = random.Random(1002)
        for _ in range(30):                          # and the whole list shuffled
            shuffled = list(defs)
            rng.shuffle(shuffled)
            orders.append(shuffled)
        for order in orders:
            mods = te._passive_mods(order, a, d)
            for troop in ALL3:
                assert 1.0 + mods.stat_increment("defender", troop, H) == pytest.approx(want)
                assert mods.special_stat[("defender", troop, H)] == pytest.approx(0.15)
                assert mods.skill_stat[("defender", troop, H)] == pytest.approx(0.25)

    def test_order_independence_with_a_troop_skill_row_present(self):
        # T11 FC10 troops carry stat troop skills (Body of Light, Flame Charge, Bands of
        # Steel: ADDITIVE rows in the old accumulator). With every hero stat row positive
        # the result must not depend on the order the skills arrive in.
        own = _side("garrison", leads={"Infantry": "Eleonora"},
                    joiners=["Patrick", "Gatot", "Seo-yoon", "Hank"],
                    tier=11, fc=10, final=False, widgets_in_panel=False)
        enemy = _side("rally", panel=5.1, tier=11, fc=10)
        con = _build(own, enemy)
        defs = _defs(con)
        assert any(s.role == "troop_skill" for s in defs)
        a, d = _stacks(con)
        reference = _increments(te._passive_mods(defs, a, d))
        assert reference, "the lineup must produce stat rows"
        rng = random.Random(20261002)
        for _ in range(40):
            shuffled = list(defs)
            rng.shuffle(shuffled)
            got = _increments(te._passive_mods(shuffled, a, d))
            assert got.keys() == reference.keys()
            for key, value in reference.items():
                assert got[key] == pytest.approx(value, abs=1e-12), key
        # and the troop-skill rows still ADD among themselves, outside the hero pile:
        # Infantry Defense = (1 + Gatot's 0.30) x (1 + what the troop skills give alone)
        troops_only = _increments(te._passive_mods(
            [s for s in defs if s.role == "troop_skill"], a, d))
        key = ("defender", TroopType.INFANTRY, D)
        assert 1.0 + reference[key] == pytest.approx(1.30 * (1.0 + troops_only[key]))

    def test_a_timed_hero_stat_row_adds_into_the_pile_while_it_is_up(self):
        # Ursar S2: Lethality +30 % for 2 turns (Lancer, Marksman). With a passive
        # +25 % Lethality joiner (Hank S1) the pile reads 0.25 + 0.30 on those turns.
        own = _side("rally", leads={"Lancer": "Ursar"}, joiners=["Hank"])
        con = _build(own, _side("garrison", panel=5.1))
        defs = _defs(con)
        a, d = _stacks(con)
        base = te._passive_mods(defs, a, d)
        ursar_s2 = next(s for s in defs if s.owner == "Ursar" and s.slot == "skill_2")
        active = [te._ActiveEffect(ursar_s2, 2, 3)]
        quiet = te._build_mods(base, active, 1, a, d)      # turn 1: nothing yet
        live = te._build_mods(base, active, 2, a, d)       # turn 2: the window is up
        for troop in (TroopType.LANCER, TroopType.MARKSMAN):
            key = ("attacker", troop, L)
            assert quiet.skill_stat[key] == pytest.approx(0.25)
            assert live.skill_stat[key] == pytest.approx(0.55)
            assert base.skill_stat[key] == pytest.approx(0.25), "base mods must not be mutated"
        assert live.skill_stat[("attacker", TroopType.INFANTRY, L)] == pytest.approx(0.25)

    def test_copies_of_a_joiner_still_stack_but_now_additively(self):
        # test_duplicate_joiners_stack's guardrail, pinned to the new arithmetic:
        # Gatot S1 = Infantry Defense +30 %; 1 / 2 / 4 copies -> +30 / +60 / +120 %.
        for copies in (1, 2, 4):
            own = _side("rally", joiners=["Gatot"] * copies)
            _con, _defs_, mods = _passive(own, _side("garrison", panel=5.1))
            assert mods.skill_stat[("attacker", TroopType.INFANTRY, D)] == \
                pytest.approx(0.30 * copies)


# ------------------------------------------------------- 2. the Health ladder itself
def _ladder():
    rows = []
    for path in sorted(EXPERIMENT.glob("H[0-9][0-9]_*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        levels = {(s["hero"], s["slot"]): s["level"]
                  for s in data["defender"].get("hero_skills", [])}
        rows.append({
            "id": path.name[:3],
            "turns": data["turn_inference"]["turns"],
            "panel": data["defender"]["stats_pct"]["Infantry"]["Health"] / 100.0,
            "eleonora": levels.get(("Eleonora", "Skill 1"), 0),
            "patrick": levels.get(("Patrick", "Skill 1"), 0),
        })
    return rows


def _health_mods(eleonora_level, patrick_level):
    """The defender's passive mods built from the REAL catalog rows of Eleonora S1 and
    Patrick S1, each scaled from the catalog's level-5 value (+25 %) to the recorded
    level (+5 % per level: Eleonora L4 = +20 %, Patrick L1 = +5 %, L2 = +10 %)."""
    book = load_skill_book()
    mods = te._Mods()
    for hero, level in (("Eleonora", eleonora_level), ("Patrick", patrick_level)):
        if not level:
            continue
        rows = tuple(r for r in book.for_hero(hero) if r.source == SkillSource.SKILL_1)
        skill = te._make_hero_skill(hero, SkillSource.SKILL_1, rows, "defender", "captain",
                                    TroopType.INFANTRY, 0)
        for row in rows:
            te._apply_row_to_mods(mods, row, skill, {}, {},
                                  scale=level * 0.05 / abs(te._row_amount(row)))
    return mods


def _effective_health(row):
    """(1 + displayed Health panel) x the engine's delivered stat multiplier. The
    non-skill part of the multiplier is empty here, so mod_gamma and the floor leave
    the face-value pile untouched BY CONSTRUCTION; production parameters are used."""
    mods = _health_mods(row["eleonora"], row["patrick"])
    return (1.0 + row["panel"]) * _delivered(mods, "defender", TroopType.INFANTRY, H)


class TestStatMultiplierMatchesTheLawsHealthFactor:
    """What this checks, exactly: the engine's stat multiplier (_stat_multiplier, production
    mod_gamma and floor), fed two catalog rows that THIS TEST rescales by hand from level 5
    to the recorded levels, returns the law's effective-Health factor
    (1 + panel) x (1 + sum of skill increases), and that factor fits the eleven recorded
    Gatot-S2 clocks with one fitted constant. It checks the law's factor and the pile
    arithmetic. It does NOT check that the engine replays the battles - it does not (see
    TestEndToEndReplayOfTheHealthLadder)."""

    def test_the_eleven_reports_are_all_there(self):
        assert [r["id"] for r in _ladder()] == [f"H{i:02d}" for i in range(1, 12)]

    def test_the_factor_fits_every_ladder_clock_within_one_turn(self):
        # One constant (turns per unit of effective Health) is fitted by least squares on
        # H01-H09; every count must land within ONE turn of what was observed.
        ladder = [r for r in _ladder() if r["eleonora"]]
        assert len(ladder) == 9
        x = [_effective_health(r) for r in ladder]
        c = sum(a * r["turns"] for a, r in zip(x, ladder)) / sum(a * a for a in x)
        for a, r in zip(x, ladder):
            assert abs(c * a - r["turns"]) <= 1.0, (r["id"], c * a, r["turns"])
        assert c == pytest.approx(207.83, abs=0.05)          # the script's constant

    def test_each_skill_as_its_own_multiplier_would_miss(self):
        # The rejected reading: Eleonora x1.20 and Patrick x(1 + p) as separate factors
        # misses H09 by ~10 turns - far outside the one-turn tolerance above.
        ladder = [r for r in _ladder() if r["eleonora"]]
        x = [(1.0 + r["panel"]) * (1 + 0.05 * r["eleonora"]) * (1 + 0.05 * r["patrick"])
             for r in ladder]
        c = sum(a * r["turns"] for a, r in zip(x, ladder)) / sum(a * a for a in x)
        assert max(abs(c * a - r["turns"]) for a, r in zip(x, ladder)) > 5.0

    def test_patrick_alone_h11_to_h10_is_inside_the_interval_the_counts_allow(self):
        by_id = {r["id"]: r for r in _ladder()}
        h10, h11 = by_id["H10"], by_id["H11"]
        assert h10["eleonora"] == 0 and h11["patrick"] == 0       # no Eleonora, no hero
        lo = (h10["turns"] - 1) / h11["turns"]                     # whole-turn counts
        hi = h10["turns"] / (h11["turns"] - 1)
        assert (round(lo, 4), round(hi, 4)) == (1.0855, 1.1034)
        ratio = _effective_health(h10) / _effective_health(h11)
        assert lo < ratio < hi
        assert ratio == pytest.approx(1.10)                        # Patrick L2 = +10 %, alone
        # the rival readings are outside: Patrick in the widget + item pile, or level 1
        assert not lo < (1.20 + 0.10) / 1.20 < hi
        assert not lo < 1.05 < hi


def _replay_side(block, role, tier, fc):
    panel = {(c, s): block["stats_pct"][c][s] / 100.0 for c in CLASSES for s in STATS}
    leads = {c: hero["name"] for c, hero in (block.get("lead_heroes") or {}).items()}
    return SideProfile(
        role=role, troops_total=1,
        formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
        formation_counts={"Infantry": 1, "Lancer": 0, "Marksman": 0},
        quality={c: ClassQuality(tier=tier, fc=fc, t12_stack=0) for c in CLASSES},
        stats_mode="scouted", panel=panel, panel_is_final=True,
        lead_heroes=leads, joiners=[])


class TestEndToEndReplayOfTheHealthLadder:
    """The engine does NOT yet mirror the lab battles. Replaying H01-H11 through the real
    path (construct.build -> skill_defs_from_matchup -> simulate_turns) gives battles of
    9-96 turns against 117-1035 observed, and the defender wins H04-H09 where the
    attacker won all eleven (QA, 2026-10-02). Kept as a strict expected failure so the
    day it passes somebody removes the marker on purpose.

    SINCE 2026-10-02 the lab domain is answered by the Type-1 ROUTER, not by this engine:
    `test_lab_law.py` replays H10 / H11 (winner and turns within 1) and AV01-AV03 through
    `api.predict`, and gives H01-H09's loser clock within 2 turns (their winner is a strict xfail there:
    the Gatot shield ladder is not fought). This class tests the ARMY engine, which still does not
    replay them and still ignores `SideProfile.hero_levels`."""

    @pytest.mark.xfail(strict=True, reason=(
        "ARMY ENGINE, NOT YET: pvp_turn_engine does not replay H01-H11 end to end (9-96 turns vs 117-1035 observed; "
        "defender wins H04-H09, attacker won all). The lab domain is now ANSWERED BY THE TYPE-1 ROUTER "
        "(type1_router + stage6_lab_kits; test_lab_law.py replays H10 / H11 / AV01-AV03 through api.predict) - "
        "this test replays through the army engine, which still needs: (a) skill levels - the engine ignores "
        "SideProfile.hero_levels and its catalog rows are level 5 (+25 % where the lab has +5..+20 %); "
        "(b) Gatot S2, the clock instrument, is a shield coded as Infantry Defense +30 %, no absorb mechanic; "
        "(c) Patrick S2 is missing from the catalog; (d) the turn engine's single-troop clock is about 9-13x "
        "too fast."))
    def test_the_engine_replays_h01_to_h11(self):
        paths = sorted(EXPERIMENT.glob("H[0-9][0-9]_*.json"))
        assert len(paths) == 11
        for path in paths:
            data = json.loads(path.read_text(encoding="utf-8"))
            observed = data["turn_inference"]["turns"]
            own = _replay_side(data["attacker"], "rally", 10, 2)      # 1 x FC2 T10 Infantry
            enemy = _replay_side(data["defender"], "garrison", 9, 0)  # 1 x ordinary T9 Infantry
            con = _build(own, enemy)
            res = te.run_construct(con, random.Random(0),
                                   params={"engine": "turn", **con.engine_params})
            assert res.winner == "A", (path.name[:3], res.winner, res.turns, observed)
            assert abs(res.turns - observed) <= 0.10 * observed, (path.name[:3], res.turns, observed)


# ------------------------------------------- 3. what the ladder did NOT measure: keeps its arithmetic
def _unmeasured_fixtures():
    return {
        # enemy stat CUTS only (Foe stat rows of Skill 1; joiners fire Skill 1 only)
        "cuts_only": (_side("rally", joiners=["Elif", "Ligeia", "Hendrik", "Ursar"]),
                      _side("garrison", panel=5.4, joiners=["Cara", "Vulcanus", "Elif", "Freya"])),
        # troop-skill stat rows only (T11 FC10: Bands of Steel, Body of Light, Flame Charge)
        "troop_stat_only": (_side("rally", tier=11, fc=10),
                            _side("garrison", tier=11, fc=10, panel=5.3)),
        # damage dealt only
        "dd_only": (_side("rally", joiners=["Jessie", "Jasser", "Jessie", "Reina"]),
                    _side("garrison", panel=5.2, joiners=["Sonya", "Jeronimo"])),
        # damage taken only
        "dt_only": (_side("rally", joiners=["Wu Ming", "Karol", "Wu Ming"]),
                    _side("garrison", panel=5.2, joiners=["Bahiti", "Sergey"])),
        # cuts and troop-skill rows together: the one place the old single accumulator
        # mixed a running product (cuts) with a running sum (troop rows) in arrival order
        "cuts_and_troop_stat": (_side("rally", tier=11, fc=10, joiners=["Elif", "Ligeia"]),
                                _side("garrison", tier=11, fc=10, panel=5.2,
                                      joiners=["Hendrik", "Ursar"])),
        "plain": (_side("rally"), _side("garrison", panel=5.1)),
    }


# Recorded from the engine at HEAD a73a517 (before the pile change), seeds 0 / 1 / 2:
#   fixture -> [(winner, turns, att Inf, att Lan, att Mar, def Inf, def Lan, def Mar)]
_HEAD_BATTLES = {
    "cuts_only": [
        ("A", 6, 15271.344981179245, 90000.0, 90000.0, 0.0, 0.0, 0.0),
        ("A", 6, 15271.344981179245, 90000.0, 90000.0, 0.0, 0.0, 0.0),
        ("A", 6, 15271.344981179245, 90000.0, 90000.0, 0.0, 0.0, 0.0),
    ],
    "troop_stat_only": [
        ("A", 12, 29513.85779667731, 90000.0, 81128.0446006841, 0.0, 0.0, 0.0),
        ("A", 13, 17423.21011813439, 90000.0, 64993.50651148819, 0.0, 0.0, 0.0),
        ("A", 13, 16057.795107637332, 90000.0, 73901.4619108041, 0.0, 0.0, 0.0),
    ],
    "dd_only": [
        ("A", 3, 40057.960291003255, 90000.0, 90000.0, 0.0, 0.0, 0.0),
        ("A", 3, 40057.960291003255, 90000.0, 90000.0, 0.0, 0.0, 0.0),
        ("A", 3, 40057.960291003255, 90000.0, 90000.0, 0.0, 0.0, 0.0),
    ],
    "dt_only": [
        ("A", 8, 49229.33427660386, 90000.0, 90000.0, 0.0, 0.0, 0.0),
        ("A", 8, 49229.33427660386, 90000.0, 90000.0, 0.0, 0.0, 0.0),
        ("A", 8, 49229.33427660386, 90000.0, 90000.0, 0.0, 0.0, 0.0),
    ],
    "cuts_and_troop_stat": [
        ("A", 12, 30392.388409613006, 90000.0, 81273.67907376368, 0.0, 0.0, 0.0),
        ("A", 12, 23135.87446567321, 90000.0, 65403.9918373103, 0.0, 0.0, 0.0),
        ("A", 13, 17160.170539420527, 90000.0, 74166.31276354662, 0.0, 0.0, 0.0),
    ],
    "plain": [
        ("A", 5, 29239.8123500563, 90000.0, 90000.0, 0.0, 0.0, 0.0),
        ("A", 5, 29239.8123500563, 90000.0, 90000.0, 0.0, 0.0, 0.0),
        ("A", 5, 29239.8123500563, 90000.0, 90000.0, 0.0, 0.0, 0.0),
    ],
}

# `mods.stat` (the accumulator for everything the ladder did not measure) of each fixture at
# HEAD: "side|Class|Stat" -> composed increment. The new engine must reproduce it bit for bit.
_HEAD_STAT_ACCUMULATORS = {
    "cuts_only": {
        "attacker|Infantry|Attack": -0.5199999999999999,
        "attacker|Infantry|Lethality": -0.19999999999999996,
        "attacker|Lancer|Attack": -0.5199999999999999,
        "attacker|Lancer|Lethality": -0.19999999999999996,
        "attacker|Marksman|Attack": -0.5199999999999999,
        "attacker|Marksman|Lethality": -0.19999999999999996,
        "defender|Infantry|Attack": -0.4375,
        "defender|Infantry|Defense": -0.4375,
        "defender|Lancer|Attack": -0.4375,
        "defender|Lancer|Defense": -0.4375,
        "defender|Marksman|Attack": -0.4375,
        "defender|Marksman|Defense": -0.4375,
    },
    "troop_stat_only": {
        "attacker|Infantry|Defense": 0.06,
        "attacker|Lancer|Defense": 0.16,
        "attacker|Marksman|Attack": 0.06,
        "attacker|Marksman|Defense": 0.06,
        "defender|Infantry|Defense": 0.06,
        "defender|Lancer|Defense": 0.16,
        "defender|Marksman|Attack": 0.06,
        "defender|Marksman|Defense": 0.06,
    },
    "dd_only": {},
    "dt_only": {},
    "cuts_and_troop_stat": {
        "attacker|Infantry|Attack": -0.25,
        "attacker|Infantry|Defense": -0.20499999999999996,
        "attacker|Lancer|Attack": -0.25,
        "attacker|Lancer|Defense": -0.13000000000000012,
        "attacker|Marksman|Attack": -0.20499999999999996,
        "attacker|Marksman|Defense": -0.20499999999999996,
        "defender|Infantry|Attack": -0.25,
        "defender|Infantry|Defense": -0.19,
        "defender|Lancer|Attack": -0.25,
        "defender|Lancer|Defense": -0.09,
        "defender|Marksman|Attack": -0.19,
        "defender|Marksman|Defense": -0.19,
    },
    "plain": {},
}


def _acc(mapping):
    return {f"{k[0]}|{k[1].value}|{k[2].value}": v for k, v in mapping.items()}


@pytest.mark.parametrize("name", sorted(_HEAD_BATTLES))
class TestUnmeasuredKindsAreUnchanged:
    """Lineups whose only stat / damage rows are of kinds the Health ladder did not
    measure must behave exactly as the engine did before the pile change."""

    def test_the_stat_accumulator_is_bit_identical_to_head_and_the_piles_stay_empty(self, name):
        own, enemy = _unmeasured_fixtures()[name]
        _con, _defs_, mods = _passive(own, enemy)
        assert _acc(mods.stat) == _HEAD_STAT_ACCUMULATORS[name]      # same numbers, same order
        assert mods.skill_stat == {} and mods.special_stat == {}

    def test_the_delivered_multiplier_is_head_s_formula(self, name):
        # HEAD: mult = max(stat_floor, (1 + x) ** mod_gamma) with x the single accumulator
        own, enemy = _unmeasured_fixtures()[name]
        _con, _defs_, mods = _passive(own, enemy)
        for key, x in mods.stat.items():
            raw = 1.0 + x
            head = max(FLOOR, raw ** GAMMA if raw > 0.0 else 0.0)
            assert _delivered(mods, *key) == head, key

    def test_whole_battles_match_head(self, name):
        own, enemy = _unmeasured_fixtures()[name]
        con = _build(own, enemy)
        for seed, want in zip((0, 1, 2), _HEAD_BATTLES[name]):
            res = te.run_construct(con, random.Random(seed),
                                   params={"engine": "turn", **con.engine_params})
            got = (res.winner, res.turns,
                   res.a_survivors[TroopType.INFANTRY], res.a_survivors[TroopType.LANCER],
                   res.a_survivors[TroopType.MARKSMAN],
                   res.d_survivors[TroopType.INFANTRY], res.d_survivors[TroopType.LANCER],
                   res.d_survivors[TroopType.MARKSMAN])
            assert got[:2] == want[:2], (name, seed)
            for g, w in zip(got[2:], want[2:]):
                assert math.isclose(g, w, rel_tol=1e-12, abs_tol=1e-9), (name, seed, got, want)


class TestNegativeRowsKeepTheirProductForm:
    def test_enemy_cuts_still_compose_as_a_product(self):
        # Ursar S1 -25 % and Ligeia-style cuts: two cuts on one enemy stat -> (1-a)(1-b)
        own = _side("rally", joiners=["Elif", "Elif"])            # Foe Infantry Attack -25 % each
        _con, _defs_, mods = _passive(own, _side("garrison", panel=5.1))
        key = ("defender", TroopType.INFANTRY, A)
        assert mods.stat[key] == pytest.approx(0.75 * 0.75 - 1.0)
        assert key not in mods.skill_stat

    def test_a_self_penalty_is_not_in_the_skill_pile(self):
        # Seigel S2: own Infantry Attack -20 % (Friend, negative) stays in the product slot
        own = _side("rally", leads={"Infantry": "Seigel"})
        _con, _defs_, mods = _passive(own, _side("garrison", panel=5.1))
        key = ("attacker", TroopType.INFANTRY, A)
        assert mods.stat[key] == pytest.approx(-0.20)
        assert key not in mods.skill_stat
        # ... while his +25 % Health (Friend, positive) is
        assert mods.skill_stat[("attacker", TroopType.INFANTRY, H)] == pytest.approx(0.25)

    def test_the_floor_still_protects_against_stacked_cuts_and_the_skill_pile_sits_outside_it(self):
        # Stacked cuts that would crush a stat (here x0.01) are held at stat_floor after
        # mod_gamma, exactly as at HEAD - and the face-value skill pile multiplies on top
        # of that floor instead of being swallowed by it.
        key = ("defender", TroopType.INFANTRY, A)
        cut_only = te._Mods()
        cut_only.mul_stat(*key, -0.99)
        assert 0.01 ** GAMMA < FLOOR                              # the floor really binds
        head = max(FLOOR, (1.0 - 0.99) ** GAMMA)
        assert te._stat_multiplier(cut_only, *key, mod_gamma=GAMMA, stat_floor=FLOOR) == head == FLOOR
        boosted = te._Mods()
        boosted.mul_stat(*key, -0.99)
        boosted.add_skill_stat(*key, 0.25)
        assert te._stat_multiplier(boosted, *key, mod_gamma=GAMMA, stat_floor=FLOOR) == \
            pytest.approx(1.25 * FLOOR)

    def test_a_cut_and_a_boost_on_the_same_stat_compose_as_pile_times_cut(self):
        # Hendrik S1 cuts the enemy Infantry Defense -25 %; the enemy's own Gatot joiner adds
        # +30 % Infantry Defense: the delivered stat is (1 + 0.30) x (1 - 0.25), in either order.
        own = _side("rally", joiners=["Hendrik"])
        enemy = _side("garrison", panel=5.1, joiners=["Gatot"])
        _con, _defs_, mods = _passive(own, enemy)
        key = ("defender", TroopType.INFANTRY, D)
        assert 1.0 + mods.stat_increment(*key) == pytest.approx(1.30 * 0.75)


# --------------------------------------------------------- 4. captains are outside the panel
class TestCaptainsAreOutsideThePanel:
    def test_a_final_panel_no_longer_hides_a_captain_stat_skill(self):
        for final in (True, False):
            own = _side("rally", leads={"Infantry": "Seigel"}, final=final)
            enemy = _side("garrison", panel=5.1, final=final)
            _con, _defs_, mods = _passive(own, enemy)
            for troop in ALL3:
                assert mods.skill_stat[("attacker", troop, H)] == pytest.approx(0.25), final

    def test_captain_and_joiner_stat_skills_land_in_the_same_pile(self):
        own = _side("rally", leads={"Infantry": "Seigel"}, joiners=["Patrick"])
        _con, defs, mods = _passive(own, _side("garrison", panel=5.1))
        assert {s.role for s in defs if s.owner in ("Seigel", "Patrick")} >= {"captain", "joiner"}
        for troop in ALL3:
            assert mods.skill_stat[("attacker", troop, H)] == pytest.approx(0.50)

    def test_a_captain_stat_skill_changes_the_simulated_battle(self):
        # Same final panel, same troops; only the captain differs. Eleonora's S1 (Health
        # +25 % for all troops) must keep more of the attacker's troops alive.
        def survivors(captain):
            own = _side("rally", leads=captain, tier=10, fc=1)
            enemy = _side("garrison", panel=5.3, tier=10, fc=1)
            con = _build(own, enemy)
            res = te.run_construct(con, random.Random(7), params={"engine": "turn", **con.engine_params})
            return sum(res.a_survivors.values()), res
        with_captain, _res_with = survivors({"Infantry": "Eleonora"})
        without, _res_without = survivors({})
        assert with_captain != without
        assert with_captain > without

    def test_the_engine_has_no_panel_suppression_left(self):
        own = _side("rally", leads={"Infantry": "Seigel"})
        _con, defs, _mods = _passive(own, _side("garrison", panel=5.1))
        assert all(not hasattr(s, "suppress_own_stat_passives") for s in defs)


# ------------------------------------------------------------- 5. the displayed-win% fold
def _fold(own, enemy):
    con = _build(own, enemy)
    return winprob._joiner_mults(_defs(con))


class TestDisplayFoldCountsTheSamePile:
    def test_joiner_stat_increases_add_across_heroes_and_copies(self):
        two = _fold(_side("rally", joiners=["Patrick", "Seigel"]), _side("garrison", panel=5.1))
        four = _fold(_side("rally", joiners=["Patrick"] * 4), _side("garrison", panel=5.1))
        for cls in CLASSES:
            assert two["attacker"][cls]["tough"] == pytest.approx(1.50)      # not 1.5625
            assert four["attacker"][cls]["tough"] == pytest.approx(2.00)     # not 1.25 ** 4
            assert two["attacker"][cls]["off"] == pytest.approx(1.0)

    def test_captains_stat_skills_are_folded_with_the_joiners(self):
        mult = _fold(_side("rally", leads={"Infantry": "Seigel"}, joiners=["Patrick"]),
                     _side("garrison", panel=5.1))
        for cls in CLASSES:
            assert mult["attacker"][cls]["tough"] == pytest.approx(1.50)     # 0.25 + 0.25
        # Seigel S2: own Infantry Attack -20 % (a penalty, product form) and enemy
        # Lancer / Marksman Attack -35 % on the other side
        assert mult["attacker"]["Infantry"]["off"] == pytest.approx(0.80)
        assert mult["defender"]["Lancer"]["off"] == pytest.approx(0.65)
        assert mult["defender"]["Marksman"]["off"] == pytest.approx(0.65)
        assert mult["defender"]["Infantry"]["off"] == pytest.approx(1.0)

    def test_a_captains_damage_taken_skills_are_still_not_folded(self):
        # Seigel S3 is Damage Taken on his Infantry: the fold ignores captains' DD/DT rows
        mult = _fold(_side("rally", leads={"Infantry": "Seigel"}), _side("garrison", panel=5.1))
        assert mult["attacker"]["Infantry"]["tough"] == pytest.approx(1.25)

    def test_widget_rows_of_a_raw_profile_form_the_special_pile(self):
        own = _side("garrison", leads={"Infantry": "Eleonora"}, final=False, widgets_in_panel=False)
        mult = _fold(own, _side("rally", panel=5.1, final=False))
        for cls in CLASSES:
            assert mult["defender"][cls]["tough"] == pytest.approx(1.25 * 1.15)

    def test_damage_dealt_joiners_still_multiply_per_copy(self):
        # unchanged by this fix: Jessie S1 (+25 % damage dealt) x3 -> 1.25 ** 3 offence
        mult = _fold(_side("rally", joiners=["Jessie"] * 3), _side("garrison", panel=5.1))
        for cls in CLASSES:
            assert mult["attacker"][cls]["off"] == pytest.approx(1.25 ** 3)

    def test_negative_stat_rows_of_joiners_still_multiply(self):
        mult = _fold(_side("rally", joiners=["Elif", "Elif"]), _side("garrison", panel=5.1))
        assert mult["defender"]["Infantry"]["off"] == pytest.approx(0.75 * 0.75)
