"""Hero stat skills add in ONE pile per stat and sit OUTSIDE every panel; the stat channel has
no squeeze and no floor (Health ladder H01-H11, 2026-10-01 / 10-02; GAME_RULES.md s.6t / s.6u;
PATCH_NOTES.md 2026-10-02).

    effective stat = TierBase x (1 + standard pile)                    [in the displayed panel]
                              x (1 + widget + items)                    special pile
                              x (1 + SUM of hero skill increases)       skill pile
                              x (1 + SUM of troop-skill rows)           troop pile
                              / (1 + SUM of enemy cuts + self-penalties) cut divisor

The displayed panel (scout report, battle report, the browser's Final Stats) carries the
first factor. Hero expedition skills - captains' included - are in no panel, so the turn
engine adds the rest in battle. Owner ruling 2026-10-02: "never apply fudge factors ever, use
deterministic algorithms" - no mod_gamma exponent, no stat floor.

WHAT IS MEASURED AND WHAT IS ADOPTED. MEASURED: the Health ladder (Health only, two different
CAPTAINS' passive skills, one widget, one buff item): skills add and multiply the panel at face
value, are in no panel, and the widget ADDS to the item pool. ADOPTED, not measured: joiners,
copies of one skill, timed rows, Attack / Defense / Lethality; stat cuts and self-penalties as
one divisor (every cut measured so far is a divisor); troop-skill rows as their own face-value
factor. Damage-taken cuts as one divisor are MEASURED (Ahmose ladder, Wu Ming recheck,
Eleonora's pair); damage-dealt cuts the same way are ADOPTED; increases keep the product.

These tests drive the real code path (skill_defs_from_matchup -> _passive_mods ->
_stat_multiplier / _stack_view):

  * pile arithmetic: two heroes' +25 % make +50 %, four copies +100 % (adopted), widget x
    skill whatever the row order, order independence with a troop-skill row present;
  * the law's factor: the engine's stat multiplier returns the law's effective-Health factor
    at the recorded skill levels, and that factor fits the eleven recorded clocks. This is NOT
    a replay of the battles: the engine does not yet reproduce H01-H11 end to end - the strict
    xfail at the end of the ladder section says why;
  * the new stat rules: one cut, two cuts, a buff with a cut, a self-penalty, widget + item,
    troop rows, no floor, order independence, a timed cut over a permanent one;
  * the damage channels: two damage-taken cuts, a damage-dealt cut, increases unchanged, the
    net factor, a negation (a -100 % dodge) is not a cut, mod_gamma unused by the default mode;
  * captains: a final panel no longer hides a captain's stat skill;
  * the displayed-win% fold counts the same pile and the same divisors (winprob._joiner_mults).
"""
import itertools
import json
import math
import random
from pathlib import Path

import pytest

from wos_sim import pvp_turn_engine as te
from wos_sim.loader import load_skill_book
from wos_sim.models import DamageCategory, SkillSource, StatType, TroopType
from wos_sim.predictor import construct, winprob
from wos_sim.predictor.profiles import ClassQuality, Matchup, SideProfile
from wos_sim.pvp_engine import A, D, H, L

EXPERIMENT = (Path(__file__).resolve().parents[2] / "data" / "experiments"
              / "Health_Eleanora_Patrick_2026-10-01")
CLASSES = ("Infantry", "Lancer", "Marksman")
STATS = ("Attack", "Defense", "Lethality", "Health")
ALL3 = (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN)
INF, LAN, MAR = TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN


# ------------------------------------------------------------------------- helpers
def _side(role, *, leads=None, joiners=None, panel=5.0, tier=6, fc=1, final=True,
          widgets_in_panel=True, total=300_000, stats_mode="scouted", own_buffs=None):
    return SideProfile(
        role=role, troops_total=total,
        panel={(c, s): panel for c in CLASSES for s in STATS},
        formation={"Infantry": 0.4, "Lancer": 0.3, "Marksman": 0.3},
        quality={c: ClassQuality(tier=tier, fc=fc, t12_stack=0) for c in CLASSES},
        panel_is_final=final, widgets_in_panel=widgets_in_panel,
        stats_mode=stats_mode, own_buffs=dict(own_buffs or {}),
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
    """The factor the engine really multiplies a stat by (no exponent, no floor)."""
    return te._stat_multiplier(mods, side, troop, stat)


def _increments(mods):
    keys = (set(mods.skill_stat) | set(mods.special_stat) | set(mods.cut_stat)
            | set(mods.troop_stat))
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
            # nothing leaked into the other piles or onto the enemy
            assert ("attacker", troop, H) not in mods.cut_stat
            assert ("attacker", troop, H) not in mods.troop_stat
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
        # Steel: the TROOP pile). Whatever the order the skills arrive in, the result
        # must be the same.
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
        # and the troop-skill rows still ADD among themselves, outside the hero pile
        # (their own factor): Infantry Defense = (1 + Gatot's 0.30) x (1 + what the
        # troop skills give alone)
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
    """(1 + displayed Health panel) x the engine's delivered stat multiplier (the
    skill pile alone is populated here, at face value)."""
    mods = _health_mods(row["eleonora"], row["patrick"])
    return (1.0 + row["panel"]) * _delivered(mods, "defender", TroopType.INFANTRY, H)


class TestStatMultiplierMatchesTheLawsHealthFactor:
    """What this checks, exactly: the engine's stat multiplier (_stat_multiplier), fed two catalog rows that THIS TEST rescales by hand from level 5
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


# ------------------------------- 3. increases are unchanged: pinned against the pre-change engine
def _unchanged_fixtures():
    return {
        # damage dealt INCREASES only (+x rows multiply, unmeasured, Test C)
        "dd_only": (_side("rally", joiners=["Jessie", "Jasser", "Jessie", "Reina"]),
                    _side("garrison", panel=5.2, joiners=["Sonya", "Jeronimo"])),
        "plain": (_side("rally"), _side("garrison", panel=5.1)),
    }


# Recorded from the engine at HEAD a73a517 (before ANY of this work), seeds 0 / 1 / 2:
#   fixture -> [(winner, turns, att Inf, att Lan, att Mar, def Inf, def Lan, def Mar)]
# Lineups with only increases and no stat / cut rows were bit-identical to it until 2026-10-18.
# RE-RECORDED 2026-10-18 (PATCH_NOTES.md, the production engine's four measured rules): def_k is
# deleted, so the defender fires at the attacker's scale (no role term, MEASURED B00012 / B00014);
# that is the only one of the four rules these lineups reach (no Gatot / Elif / Mia / Flora, five
# turns at most). The cut-rule property this class pins is unchanged: the increases still compose
# as before and no stat pile or cut is populated (test_no_stat_pile_and_no_cut_is_populated).
_HEAD_BATTLES = {
    "dd_only": [
        ("A", 3, 0.0, 13962.771678462559, 90000.0, 0.0, 0.0, 0.0),
        ("A", 3, 0.0, 13962.771678462559, 90000.0, 0.0, 0.0, 0.0),
        ("A", 3, 0.0, 13962.771678462559, 90000.0, 0.0, 0.0, 0.0),
    ],
    "plain": [
        ("D", 5, 0.0, 0.0, 0.0, 0.0, 0.0, 67563.8742110628),
        ("D", 5, 0.0, 0.0, 0.0, 0.0, 0.0, 67563.8742110628),
        ("D", 5, 0.0, 0.0, 0.0, 0.0, 0.0, 67563.8742110628),
    ],
}


@pytest.mark.parametrize("name", sorted(_HEAD_BATTLES))
class TestIncreasesAreUnchanged:
    """Lineups whose only rows are INCREASES (damage dealt +x) or nothing must behave exactly
    as the engine did before the cut rules changed: the product of the increases is unmeasured
    and was left alone."""

    def test_no_stat_pile_and_no_cut_is_populated(self, name):
        own, enemy = _unchanged_fixtures()[name]
        _con, _defs_, mods = _passive(own, enemy)
        for table in (mods.skill_stat, mods.special_stat, mods.cut_stat, mods.troop_stat):
            assert table == {}
        # the increases are recorded in the *_mult products, and no cut magnitude is non-zero
        for table in (mods.normal_dd_cut, mods.skill_dd_cut, mods.normal_dt_cut, mods.skill_dt_cut,
                      mods.normal_dd_target_cut, mods.skill_dd_target_cut):
            assert all(v == 0.0 for v in table.values())

    def test_whole_battles_match_head(self, name):
        own, enemy = _unchanged_fixtures()[name]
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


# ------------------------------------------- 4. the stat channel: no squeeze, no floor
class TestStatCutsAreOneDivisor:
    """Enemy stat cuts and self-penalties (every negative hero stat row) on one (side, class,
    stat) ADD inside ONE divisor: factor 1 / (1 + sum of the cuts). ADOPTED, not measured for
    hero stat cuts (every cut measured so far is a divisor). They used to compose as a product
    of (1 - x), then be squeezed by mod_gamma 0.30 and floored at 0.4."""

    def test_one_enemy_cut_divides_by_one_plus_x(self):
        # Elif S1 (joiner): Foe Infantry Attack -25 %
        own = _side("rally", joiners=["Elif"])
        _con, _defs_, mods = _passive(own, _side("garrison", panel=5.1))
        key = ("defender", INF, A)
        assert mods.cut_stat[key] == pytest.approx(0.25)
        assert _delivered(mods, *key) == pytest.approx(1.0 / 1.25)          # x0.80
        assert _delivered(mods, *key) != pytest.approx(0.75 ** 0.30)         # the old squeeze, x0.917
        assert key not in mods.skill_stat

    def test_two_cuts_on_one_stat_add_inside_one_divisor(self):
        own = _side("rally", joiners=["Elif", "Elif"])
        _con, _defs_, mods = _passive(own, _side("garrison", panel=5.1))
        key = ("defender", INF, A)
        assert mods.cut_stat[key] == pytest.approx(0.50)
        assert _delivered(mods, *key) == pytest.approx(1.0 / 1.50)
        assert _delivered(mods, *key) != pytest.approx(0.75 * 0.75)          # the product form

    def test_a_self_penalty_is_one_term_of_the_same_divisor(self):
        # Seigel S2 (captain): own Infantry Attack -20 %; the enemy's Elif joiner cuts the same
        # stat -25 %: one divisor, 1 + 0.20 + 0.25.
        own = _side("rally", leads={"Infantry": "Seigel"})
        enemy = _side("garrison", panel=5.1, joiners=["Elif"])
        _con, _defs_, mods = _passive(own, enemy)
        key = ("attacker", INF, A)
        assert mods.cut_stat[key] == pytest.approx(0.45)
        assert _delivered(mods, *key) == pytest.approx(1.0 / 1.45)
        # his +25 % Health is a pile row, not a cut
        assert mods.skill_stat[("attacker", INF, H)] == pytest.approx(0.25)
        assert ("attacker", INF, H) not in mods.cut_stat

    def test_a_buff_and_a_cut_together_are_pile_over_divisor(self):
        # Hendrik S1 (ours) cuts the enemy Infantry Defense -25 %; the enemy's own Gatot joiner
        # adds +30 % Infantry Defense: (1 + 0.30) / (1 + 0.25).
        own = _side("rally", joiners=["Hendrik"])
        enemy = _side("garrison", panel=5.1, joiners=["Gatot"])
        _con, _defs_, mods = _passive(own, enemy)
        key = ("defender", INF, D)
        assert mods.skill_stat[key] == pytest.approx(0.30)
        assert mods.cut_stat[key] == pytest.approx(0.25)
        assert _delivered(mods, *key) == pytest.approx(1.30 / 1.25)

    def test_a_buff_and_an_equal_cut_cancel_exactly_the_asymmetry_is_gone(self):
        key = ("defender", INF, D)
        mods = te._Mods()
        mods.add_skill_stat(*key, 0.25)
        mods.add_cut_stat(*key, 0.25)
        assert _delivered(mods, *key) == 1.0
        # and a +25 % buff is x1.25 while a -25 % cut is x0.80, reciprocals (not x0.917)
        buff, cut = te._Mods(), te._Mods()
        buff.add_skill_stat(*key, 0.25)
        cut.add_cut_stat(*key, 0.25)
        assert _delivered(buff, *key) * _delivered(cut, *key) == pytest.approx(1.0)

    def test_there_is_no_floor_and_the_factor_stays_positive(self):
        key = ("defender", INF, A)
        two = te._Mods()
        two.add_cut_stat(*key, 0.99)
        two.add_cut_stat(*key, 0.99)
        assert _delivered(two, *key) == pytest.approx(1.0 / 2.98)
        assert _delivered(two, *key) < 0.4                  # the old floor would have held it at 0.4
        huge = te._Mods()
        huge.add_cut_stat(*key, 1e9)
        assert 0.0 < _delivered(huge, *key) < 1e-8

    def test_cuts_do_not_depend_on_the_order_rows_arrive_in(self):
        own = _side("rally", leads={"Infantry": "Seigel"},
                    joiners=["Elif", "Hendrik", "Ursar", "Elif"], tier=11, fc=10)
        enemy = _side("garrison", panel=5.1, tier=11, fc=10, joiners=["Elif", "Gatot", "Cara"])
        con = _build(own, enemy)
        defs = _defs(con)
        a, d = _stacks(con)
        reference = _increments(te._passive_mods(defs, a, d))
        assert any(k in te._passive_mods(defs, a, d).cut_stat for k in reference)
        rng = random.Random(20261003)
        for _ in range(40):
            shuffled = list(defs)
            rng.shuffle(shuffled)
            got = _increments(te._passive_mods(shuffled, a, d))
            assert got.keys() == reference.keys()
            for key, value in reference.items():
                assert got[key] == pytest.approx(value, abs=1e-12), key

    def test_a_timed_stat_cut_adds_to_a_permanent_one_while_it_is_up(self):
        # Hendrik S1 (joiner): enemy Defense -25 %, permanent. Ursar S2 (captain): enemy Defense
        # -30 % for ONE turn every 2 turns (first on turn 2) - they share the one divisor.
        own = _side("rally", leads={"Lancer": "Ursar"}, joiners=["Hendrik"])
        con = _build(own, _side("garrison", panel=5.1))
        defs = _defs(con)
        a, d = _stacks(con)
        base = te._passive_mods(defs, a, d)
        ursar_s2 = next(s for s in defs if s.owner == "Ursar" and s.slot == "skill_2")
        active = [te._ActiveEffect(ursar_s2, 2, 3)]
        quiet = te._build_mods(base, active, 1, a, d)         # turn 1: only the permanent cut
        live = te._build_mods(base, active, 2, a, d)          # turn 2: both
        after = te._build_mods(base, active, 3, a, d)         # turn 3: the 1-turn Defense cut has ended
        for troop in ALL3:
            key = ("defender", troop, D)
            assert _delivered(quiet, *key) == pytest.approx(1.0 / 1.25)
            assert _delivered(live, *key) == pytest.approx(1.0 / 1.55)
            assert _delivered(after, *key) == pytest.approx(1.0 / 1.25)
            assert base.cut_stat[key] == pytest.approx(0.25), "base mods must not be mutated"


class TestTroopSkillRowsAreTheirOwnFaceValueFactor:
    """Troop-skill stat rows (Bands of Steel, Body of Light, Flame Charge) act at face value as
    their own factor (ADOPTED: no experiment separates this pile). They used to share the
    old accumulator and be squeezed by mod_gamma (+6 % Defense became +1.8 %)."""

    def test_the_rows_are_face_value(self):
        own = _side("rally", tier=11, fc=10)
        _con, _defs_, mods = _passive(own, _side("garrison", tier=11, fc=10, panel=5.3))
        # T11 FC10: Body of Light II (+6 % Defense), Bands of Steel (+10 %, as the engine
        # assigns it), Flame Charge II (+6 % Attack) - recorded from the catalog rows
        assert mods.troop_stat[("attacker", INF, D)] == pytest.approx(0.06)
        assert mods.troop_stat[("attacker", LAN, D)] == pytest.approx(0.16)
        assert mods.troop_stat[("attacker", MAR, A)] == pytest.approx(0.06)
        assert _delivered(mods, "attacker", INF, D) == pytest.approx(1.06)
        assert _delivered(mods, "attacker", LAN, D) == pytest.approx(1.16)
        assert _delivered(mods, "attacker", INF, D) != pytest.approx(1.06 ** 0.30)
        assert not mods.skill_stat and not mods.cut_stat

    def test_the_per_turn_rebuild_keeps_every_pile(self):
        # _build_mods starts every turn from a copy of the base mods: no pile may be lost
        own = _side("rally", leads={"Infantry": "Seigel"}, joiners=["Gatot", "Elif"], tier=11, fc=10)
        con = _build(own, _side("garrison", tier=11, fc=10, panel=5.3, joiners=["Hendrik"]))
        defs = _defs(con)
        a, d = _stacks(con)
        base = te._passive_mods(defs, a, d)
        rebuilt = te._build_mods(base, [], 1, a, d)
        for name in ("skill_stat", "special_stat", "cut_stat", "troop_stat", "item_stat"):
            assert getattr(rebuilt, name) == getattr(base, name), name
            assert getattr(rebuilt, name) is not getattr(base, name), name   # a copy, not an alias
        assert base.troop_stat and base.cut_stat and base.skill_stat

    def test_the_troop_pile_multiplies_the_hero_pile_it_does_not_join_it(self):
        own = _side("rally", joiners=["Gatot"], tier=11, fc=10)     # Gatot S1: Infantry Defense +30 %
        _con, _defs_, mods = _passive(own, _side("garrison", tier=11, fc=10, panel=5.3))
        key = ("attacker", INF, D)
        assert mods.skill_stat[key] == pytest.approx(0.30)
        assert mods.troop_stat[key] == pytest.approx(0.06)
        assert _delivered(mods, *key) == pytest.approx(1.30 * 1.06)
        assert _delivered(mods, *key) != pytest.approx(1.36)


class TestWidgetAddsToTheItemPool:
    """MEASURED (Health ladder, GAME_RULES.md s.6t): a widget and a buff item ADD to each
    other inside one pile. In a RAW ("pools") profile construct multiplies (1 + item) into the
    unit stats, so the engine multiplies by (1 + item + widget) / (1 + item) on top - the
    widget now ADDS to the item pool instead of multiplying it (+3 % at 15 % and 20 %)."""

    def _pair(self, item):
        own = _side("rally", panel=5.0, final=False, widgets_in_panel=False, stats_mode="pools",
                    own_buffs={"Attack": 0.20})
        enemy = _side("garrison", panel=5.0, final=False, widgets_in_panel=False,
                      stats_mode="pools", leads={"Infantry": "Eleonora"},
                      own_buffs={"Health": item} if item else None)
        return _build(own, enemy)

    def test_the_item_pool_reaches_the_engine_only_for_a_raw_profile(self):
        con = self._pair(0.10)
        assert te._item_pools(con.engine_params) == {("attacker", A): pytest.approx(0.20),
                                                     ("defender", H): pytest.approx(0.10)}
        assert construct.build(Matchup(_side("rally"), _side("garrison", own_buffs={"Health": 0.2})),
                               apply_legacy_skills=False).engine_params["d_item_pool"] == {}

    def test_widget_plus_item_add_and_the_skill_multiplies(self):
        con = self._pair(0.10)
        mods = te._passive_mods(_defs(con), *_stacks(con))
        mods.item_stat = te._item_pools(con.engine_params)
        unit = next(u for u in con.defender_units if u.troop == INF)
        base_h = construct.tier_base(6, 1, INF)[StatType.HEALTH]
        # Eleonora (captain): S1 Health +25 % (skill pile), garrison widget Health +15 % (special pile)
        want = base_h * (1.0 + 5.0) * (1.0 + 0.10 + 0.15) * (1.0 + 0.25)
        got = unit.astat[StatType.HEALTH] * _delivered(mods, "defender", INF, H)
        assert got == pytest.approx(want)
        # the product reading (1.10 x 1.15) would be 1.265 instead of 1.25
        assert got != pytest.approx(base_h * 6.0 * (1.10 * 1.15) * 1.25)

    def test_without_an_item_the_widget_is_just_its_own_factor(self):
        con = self._pair(0.0)
        mods = te._passive_mods(_defs(con), *_stacks(con))
        mods.item_stat = te._item_pools(con.engine_params)
        assert ("defender", H) not in mods.item_stat                 # no item on the widget's side
        assert _delivered(mods, "defender", INF, H) == pytest.approx(1.15 * 1.25)

    def test_simulate_turns_hands_the_item_pool_to_every_mods_object(self, monkeypatch):
        con = self._pair(0.10)
        seen = []
        real = te._damage_for

        def spy(src, target, own_front, src_side, target_side, mods, p, marks_dd, channel=None):
            seen.append(dict(mods.item_stat))
            return real(src, target, own_front, src_side, target_side, mods, p, marks_dd,
                        te.DamageCategory.NORMAL if channel is None else channel)

        monkeypatch.setattr(te, "_damage_for", spy)
        te.run_construct(con, random.Random(0), params={"engine": "turn", **con.engine_params})
        want = {("attacker", A): pytest.approx(0.20), ("defender", H): pytest.approx(0.10)}
        assert seen and all(s == want for s in seen)


class TestNoSqueezeParametersRemain:
    """The default mode never reads mod_gamma and nothing reads stat_floor."""

    def test_stat_floor_is_deleted_and_the_stat_multiplier_has_no_squeeze_parameter(self):
        import inspect
        assert "stat_floor" not in te.TURN_PARAMS and "stat_floor" not in te.BEST_PARAMS
        assert set(inspect.signature(te._stat_multiplier).parameters) == {"mods", "side", "troop", "stat"}
        assert "stat_floor" not in inspect.signature(te._stack_view).parameters

    def test_the_default_mode_ignores_mod_gamma_and_the_legacy_modes_still_read_it(self):
        stack = te.TypeStack(INF, 12, 100_000, 100_000, {A: 100.0, D: 100.0, L: 100.0, H: 100.0}, 100.0)
        mods = te._Mods()
        mods.add_cut_stat("attacker", INF, A, 0.25)
        mods.add_skill_stat("attacker", INF, A, 0.10)
        mods.add_dt("attacker", INF, -0.20, DamageCategory.NORMAL)
        mods.add_dd("attacker", INF, 0.20, DamageCategory.NORMAL)
        mods.add_dd("attacker", INF, -0.10, DamageCategory.NORMAL)
        a = te._stack_view(stack, "attacker", mods, mod_gamma=0.30, modifier_stacking="multiplicative")
        b = te._stack_view(stack, "attacker", mods, mod_gamma=1.0, modifier_stacking="multiplicative")
        assert (a.astat, a.dd, a.dt) == (b.astat, b.dd, b.dt)
        legacy_a = te._stack_view(stack, "attacker", mods, mod_gamma=0.30, modifier_stacking="legacy")
        legacy_b = te._stack_view(stack, "attacker", mods, mod_gamma=1.0, modifier_stacking="legacy")
        assert (legacy_a.dd, legacy_a.dt) != (legacy_b.dd, legacy_b.dt)


# ------------------------------------------- 5. the damage channels: cuts divide, increases multiply
class TestDamageCutsAreOneDivisorPerChannel:
    """Damage-taken cuts active on one (side, class) add inside ONE divisor: 1 / (1 + sum x) -
    MEASURED (Ahmose ladder AV01-AV03, Wu Ming recheck, Eleonora's pair; GAME_RULES.md s.6u).
    Cuts to the enemy's damage dealt: the same form in their own channel (ADOPTED). Increases
    (damage dealt +x, "target takes +x more") keep the product (unmeasured, Test C). Net factor
    of a channel = (product of the increases) / (1 + sum of the cuts)."""

    def test_two_20_percent_damage_taken_cuts_pool_to_0_714_not_0_64(self):
        mods = te._Mods()
        mods.add_dt("defender", INF, -0.20, DamageCategory.NORMAL)
        mods.add_dt("defender", INF, -0.20, DamageCategory.NORMAL)
        assert mods.dt_factor("defender", INF, DamageCategory.NORMAL) == pytest.approx(1.0 / 1.4)
        assert mods.dt_factor("defender", INF, DamageCategory.NORMAL) != pytest.approx(0.8 * 0.8)
        stack = te.TypeStack(INF, 12, 1, 1, {A: 1.0, D: 1.0, L: 1.0, H: 1.0}, 1.0)
        view = te._stack_view(stack, "defender", mods, modifier_stacking="multiplicative")
        assert 1.0 + view.dt == pytest.approx(0.7142857142857143)

    def test_ahmose_level_5_cut_is_0_588_not_0_30(self):
        # Ahmose S1 level 5: Infantry damage taken -70 % (the catalog row)
        mods = te._Mods()
        mods.add_dt("defender", INF, -0.70, DamageCategory.BOTH)
        assert mods.dt_factor("defender", INF, DamageCategory.NORMAL) == pytest.approx(1.0 / 1.7)
        assert mods.dt_factor("defender", INF, DamageCategory.SKILLS) == pytest.approx(1.0 / 1.7)
        assert mods.dt_factor("defender", INF) != pytest.approx(0.30)

    def test_measured_ladder_cuts_pass_one_over_one_plus_x(self):
        # Ahmose levels 1 / 2 / 3: Infantry cuts 10 / 25 / 40 % -> 1/1.10, 1/1.25, 1/1.40 (AV01-AV03)
        for x in (0.10, 0.25, 0.40):
            mods = te._Mods()
            mods.add_dt("defender", INF, -x)
            assert mods.dt_factor("defender", INF) == pytest.approx(1.0 / (1.0 + x))

    def test_increases_still_multiply_and_a_cut_divides_the_product(self):
        mods = te._Mods()
        mods.add_dt("defender", INF, 0.25, DamageCategory.NORMAL)        # target takes +25 % more
        mods.add_dt("defender", INF, 0.25, DamageCategory.NORMAL)
        assert mods.dt_factor("defender", INF) == pytest.approx(1.25 * 1.25)      # product, unchanged
        mods.add_dt("defender", INF, -0.20, DamageCategory.NORMAL)
        assert mods.dt_factor("defender", INF) == pytest.approx(1.25 * 1.25 / 1.20)
        dd = te._Mods()
        dd.add_dd("attacker", INF, 0.25, DamageCategory.NORMAL)
        dd.add_dd("attacker", INF, 0.25, DamageCategory.NORMAL)
        assert dd.dd_factor("attacker", INF) == pytest.approx(1.25 * 1.25)
        dd.add_dd("attacker", INF, -0.20, DamageCategory.NORMAL)
        assert dd.dd_factor("attacker", INF) == pytest.approx(1.25 * 1.25 / 1.20)

    def test_a_damage_dealt_cut_is_its_own_channel_never_merged_with_damage_taken(self):
        mods = te._Mods()
        mods.add_dd("attacker", INF, -0.20, DamageCategory.NORMAL)
        mods.add_dd("attacker", INF, -0.20, DamageCategory.NORMAL)
        mods.add_dt("attacker", INF, -0.30, DamageCategory.NORMAL)
        assert mods.dd_factor("attacker", INF) == pytest.approx(1.0 / 1.4)
        assert mods.dt_factor("attacker", INF) == pytest.approx(1.0 / 1.3)       # not 1/1.7
        assert mods.dd_factor("attacker", INF, DamageCategory.SKILLS) == 1.0     # NORMAL-only rows
        assert mods.dt_factor("attacker", INF, DamageCategory.SKILLS) == 1.0

    def test_a_both_row_lands_in_both_channels_and_a_target_row_stays_with_its_target(self):
        mods = te._Mods()
        mods.add_dt("defender", INF, -0.25, DamageCategory.BOTH)
        mods.add_dt("defender", INF, -0.10, DamageCategory.NORMAL)
        assert mods.dt_factor("defender", INF, DamageCategory.NORMAL) == pytest.approx(1.0 / 1.35)
        assert mods.dt_factor("defender", INF, DamageCategory.SKILLS) == pytest.approx(1.0 / 1.25)
        mods.add_dd("attacker", INF, -0.20, DamageCategory.NORMAL, target_troop=LAN)
        assert mods.dd_factor("attacker", INF, DamageCategory.NORMAL, target_troop=LAN) == pytest.approx(1.0 / 1.2)
        assert mods.dd_factor("attacker", INF, DamageCategory.NORMAL, target_troop=MAR) == 1.0
        assert mods.dd_factor("attacker", INF, DamageCategory.NORMAL) == 1.0

    def test_a_negation_is_not_a_cut(self):
        # Reina S2's dodge is stored as Damage Taken -100 % per proc: it takes the hit away.
        # The divisor was measured only up to x = 0.40 and would turn a dodged hit into a half
        # hit; a row of -100 % or more zeroes its channel instead, anything below it divides.
        dodge = te._Mods()
        dodge.add_dt("defender", INF, -1.0, DamageCategory.NORMAL)
        assert dodge.dt_factor("defender", INF, DamageCategory.NORMAL) == 0.0
        assert dodge.dt_factor("defender", INF, DamageCategory.SKILLS) == 1.0
        stack = te.TypeStack(INF, 12, 1, 1, {A: 1.0, D: 1.0, L: 1.0, H: 1.0}, 1.0)
        assert te._stack_view(stack, "defender", dodge, modifier_stacking="multiplicative").dt == -1.0
        almost = te._Mods()
        almost.add_dt("defender", INF, -0.99, DamageCategory.NORMAL)
        assert almost.dt_factor("defender", INF) == pytest.approx(1.0 / 1.99)

    def test_the_net_factor_never_reaches_zero_for_a_cut(self):
        mods = te._Mods()
        for _ in range(50):
            mods.add_dt("defender", INF, -0.99)
        assert 0.0 < mods.dt_factor("defender", INF) < 0.03

    def test_real_catalog_cuts_pool_through_the_real_path_in_any_order(self):
        # Wu Ming + Karol joiners: Normal -25 % / Skills -30 % and Both -20 % on Infantry
        own = _side("garrison", joiners=["Wu Ming", "Karol", "Wu Ming"])
        con = _build(own, _side("rally", panel=5.1))
        defs = _defs(con)
        a, d = _stacks(con)
        ref = te._passive_mods(defs, a, d)
        assert ref.dt_factor("defender", INF, DamageCategory.NORMAL) == pytest.approx(1.0 / (1 + 0.25 * 2 + 0.20))
        assert ref.dt_factor("defender", INF, DamageCategory.SKILLS) == pytest.approx(1.0 / (1 + 0.30 * 2 + 0.20))
        rng = random.Random(77)
        for _ in range(20):
            shuffled = list(defs)
            rng.shuffle(shuffled)
            got = te._passive_mods(shuffled, a, d)
            for ch in (DamageCategory.NORMAL, DamageCategory.SKILLS):
                assert got.dt_factor("defender", INF, ch) == pytest.approx(ref.dt_factor("defender", INF, ch))

    def test_a_timed_cut_overlapping_a_permanent_one_pools_while_it_is_up(self):
        # Seigel S3 (captain): own Infantry damage taken -25 % Normal / -30 % Skills, permanent;
        # Ahmose S1 level 5 (joiner): Infantry -70 % for 2 turns every 5 (a window 4-5 here).
        book = load_skill_book()
        own = _side("rally", leads={"Infantry": "Seigel"})
        con = _build(own, _side("garrison", panel=5.1))
        defs = _defs(con)
        a, d = _stacks(con)
        base = te._passive_mods(defs, a, d)
        rows = tuple(r for r in book.for_hero("Ahmose") if r.source == SkillSource.SKILL_1)
        ahmose = te._make_hero_skill("Ahmose", SkillSource.SKILL_1, rows, "attacker", "joiner", None, 9)
        active = [te._ActiveEffect(ahmose, 4, 5)]
        before = te._build_mods(base, active, 3, a, d)
        during = te._build_mods(base, active, 4, a, d)
        after = te._build_mods(base, active, 6, a, d)
        for ch, perm in ((DamageCategory.NORMAL, 0.25), (DamageCategory.SKILLS, 0.30)):
            assert before.dt_factor("attacker", INF, ch) == pytest.approx(1.0 / (1.0 + perm))
            assert during.dt_factor("attacker", INF, ch) == pytest.approx(1.0 / (1.0 + perm + 0.70))
            assert after.dt_factor("attacker", INF, ch) == pytest.approx(1.0 / (1.0 + perm))
        assert base.dt_factor("attacker", INF) == pytest.approx(1.0 / 1.25), "base mods must not be mutated"


class TestNegativeRowsKeepTheirSides:
    def test_a_captain_penalty_still_lands_on_a_final_panel_in_the_cut_divisor(self):
        # Seigel S2 (captain, final panel): own Infantry Attack -20 % applies (it was suppressed
        # until 2026-10-02) and is a cut-divisor magnitude, not a skill-pile row.
        own = _side("rally", leads={"Infantry": "Seigel"})
        _con, _defs_, mods = _passive(own, _side("garrison", panel=5.1))
        key = ("attacker", INF, A)
        assert mods.cut_stat[key] == pytest.approx(0.20)
        assert key not in mods.skill_stat
        assert mods.skill_stat[("attacker", INF, H)] == pytest.approx(0.25)


# --------------------------------------------------------- 6. captains are outside the panel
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


# ------------------------------------------------------------- 7. the displayed-win% fold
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
        # Seigel S2: own Infantry Attack -20 % (a penalty) and enemy Lancer / Marksman
        # Attack -35 % on the other side: cuts divide (2026-10-02; they were 0.80 / 0.65)
        assert mult["attacker"]["Infantry"]["off"] == pytest.approx(1.0 / 1.20)
        assert mult["defender"]["Lancer"]["off"] == pytest.approx(1.0 / 1.35)
        assert mult["defender"]["Marksman"]["off"] == pytest.approx(1.0 / 1.35)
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

    def test_negative_stat_rows_of_joiners_add_inside_one_divisor(self):
        # 2026-10-02: two -25 % Attack cuts are 1 / (1 + 0.5), the engine's form (they
        # used to multiply, 0.75 x 0.75)
        mult = _fold(_side("rally", joiners=["Elif", "Elif"]), _side("garrison", panel=5.1))
        assert mult["defender"]["Infantry"]["off"] == pytest.approx(1.0 / 1.5)
        assert mult["defender"]["Infantry"]["off"] != pytest.approx(0.75 * 0.75)

    def test_a_self_penalty_and_an_enemy_cut_share_one_divisor_in_the_fold(self):
        mult = _fold(_side("rally", leads={"Infantry": "Seigel"}),
                     _side("garrison", panel=5.1, joiners=["Elif"]))
        assert mult["attacker"]["Infantry"]["off"] == pytest.approx(1.0 / 1.45)

    def test_a_buff_and_a_cut_on_one_stat_are_pile_over_divisor_in_the_fold(self):
        # the enemy's Gatot joiner +30 % Infantry Defense, our Hendrik joiner -25 % on it
        mult = _fold(_side("rally", joiners=["Hendrik"]),
                     _side("garrison", panel=5.1, joiners=["Gatot"]))
        assert mult["defender"]["Infantry"]["tough"] == pytest.approx(1.30 / 1.25)

    def test_damage_taken_cuts_add_inside_one_divisor_and_increases_stay_a_product(self):
        # Karol S1: own damage taken -20 % (Both) x2 -> toughness 1 + 0.40, not 1/0.64
        mult = _fold(_side("rally", joiners=["Karol", "Karol"]), _side("garrison", panel=5.1))
        for cls in CLASSES:
            assert mult["attacker"][cls]["tough"] == pytest.approx(1.40)
        # Gwen S1: foe damage taken +25 % (an INCREASE) x2 -> the enemy is 1/(1.25 x 1.25) as tough
        mult = _fold(_side("rally", joiners=["Gwen", "Gwen"]), _side("garrison", panel=5.1))
        for cls in CLASSES:
            assert mult["defender"][cls]["tough"] == pytest.approx(1.0 / (1.25 * 1.25))

    def test_damage_dealt_cuts_add_inside_one_divisor_in_their_own_channel(self):
        # Xura S1: foe damage dealt -20 % x2 -> the enemy offence is divided by 1 + 0.40 and
        # nobody's toughness moves (the channels are not merged)
        mult = _fold(_side("rally", joiners=["Xura", "Xura"]), _side("garrison", panel=5.1))
        for cls in CLASSES:
            assert mult["defender"][cls]["off"] == pytest.approx(1.0 / 1.40)
            assert mult["defender"][cls]["tough"] == pytest.approx(1.0)
            assert mult["attacker"][cls]["tough"] == pytest.approx(1.0)

    def test_the_widget_adds_to_the_item_pool_in_the_fold_as_in_the_engine(self):
        own = _side("garrison", leads={"Infantry": "Eleonora"}, final=False,
                    widgets_in_panel=False, stats_mode="pools", own_buffs={"Health": 0.10})
        con = _build(own, _side("rally", panel=5.1, final=False, stats_mode="pools"))
        mult = winprob._joiner_mults(_defs(con), winprob.item_pools(con))
        for cls in CLASSES:
            assert mult["defender"][cls]["tough"] == pytest.approx(1.25 * (1.0 + 0.10 + 0.15) / 1.10)
        # the browser path hands the same pools: effective_ratio reads them from the construct
        assert winprob.item_pools(con) == {"attacker": {}, "defender": {"Health": 0.10}}
