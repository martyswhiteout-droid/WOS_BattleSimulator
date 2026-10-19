"""Stage 8R -- Mia S1 "Bad Luck Streak" read by its text in lab_engine: a TARGET CURSE (2026-10-10; GAME_RULES s.6v "The
second 1,027-turn batch"; data wos_sim/data/experiments/More_Joiner_Tests_2026-10-09/, analysis more_joiners_fit.py [6]);
its coverage switched to CROSS-CLASS on 2026-10-17 (GAME_RULES s.6v "The gap tests of 2026-10-17"; data
wos_sim/data/experiments/Lab tests for the eight open gaps/, test 8A = B00024).

Text: "Grants all troops' attack a 50% chance of cursing the target, increasing their damage taken by 10%/20%/30%/40%/50%".
TaMouThee's Mia is level 3 (the owner's skill page, 2026-10-17: "Bad Luck Streak Lv. 3", 50 %, +30 %).

Measured on the Mr Garvey instrument (the defender's three T1 Infantry attack before its ten T5 Marksmen, which make 98
of every 100 kills; Aisling 1/1/4, her S3 Kills row):
  * 9 October (More_Joiner_Tests, the attacker's Gatot on): M07 (Wayne L4 + Mia L3) Aisling S3 kills per firing x1.181
    against M04 -- Wayne leaves the burst alone, so the curse MULTIPLIES BURSTS; M06 (Gwen L4 + Mia L3) x1.419 = Gwen's
    x1.20 x 1.18 -- Gwen and Mia MULTIPLY (the same-pile reading gives x1.35).  The form: MEASURED.
  * 17 October 8A (Mia alone, no attacker Gatot, against the standard battle S0 B00003): turns 231 -> 186 (x1.242),
    Aisling S3 kills per firing 3.078 -> 3.774 (x1.226).  Own-class coverage (only the Marksmen's own roll counts for
    their hits: x1.15) is REJECTED -- 4 sigma on the bursts, about 8 on the clock (binomial noise on the cursed share
    0.3 x sqrt(p (1 - p) / n), n = 62 firings / 186 turns); cross-class coverage (the Infantry's roll earlier in the
    turn curses the struck class for the rest of the turn, so the Marksmen's hits are cursed on 1 - 0.5^2 = 3 turns in
    4: x1.225) fits the bursts and the clock within 1.9 sigma.  The 9 October x1.18 fits neither: OPEN, flagged, not
    fitted (heroes.CHANCE_FACE_VALUE_OPEN: a hit fully blocked by the attacker's Gatot shield may not roll or not curse;
    Wayne's extra attacks add rolls and can only raise M07's clock); not tested further (sheet version 10: a class whose
    every hit is blocked happens only in the small lab set-up).

The engine (heroes.TARGET_CURSES, heroes.curse_covered; the army engine unchanged): each attacking class rolls p = 0.5 on
its attack event (once per turn); a class that rolled curses the struck class for the REST of the turn -- every later hit
on it that turn, by that class and by every friendly class attacking after it (Infantry -> Lancer -> Marksman), normal
attack, extra attack, bursts (the Kills-row credit) -- x (1 + x) once, a damage-taken factor of its own (Gwen S1's kind:
a product with the damage-dealt pile and the other damage-taken factors), applied by the turn loop as an exact Fraction;
copies share ONE status (their rolls are unioned), levels by the text (L3: +30 %).  Labels: the form MEASURED (M06 / M07);
the cross-class coverage SUPPORTED (8A); the order of the attacks inside a turn ASSUMED; the face-value size ASSUMED --
no measured factor is ever fitted.  `Options(curse_coverage="own_class")` keeps the rejected reading as a branch.

  (a) forced-proc synthetic, exact under Fractions: with the curse forced on, the normal hit and Aisling S3's credit both
      rise by (1 + 0.30), Gwen's x1.20 multiplies on top (the product, not one pile); forced off, Mia changes nothing;
      the coverage: a later-attacking class is covered by an earlier class's roll, an earlier one is not; the curse sits
      on the struck class only; the own-class branch covers the rolling class only;
  (b) the expected factor, exact: two attacking classes (Infantry, Marksmen; p = 0.5, x = 0.30) -> the Marksmen x1.225,
      the Infantry x1.15; three (Infantry, Lancers, Marksmen) -> x1.2625 / x1.225 / x1.15; the own-class branch x1.15
      for every class; copies: two Mias forced on = one, a class's four per-copy roll outcomes give the curse in three,
      and the real CRN rolls agree;
  (c) M06 / M07 replayed from the folder's JSON files (build_corpus.parse_v2_file; skipped without the folder) over CRN
      seeds, the shield-free one-direction run (the defender dealing): every full firing is M04's credit (x Gwen) or that
      x (1 + 0.30) exactly; the cursed share sits at 1 - (1 - p)^2; the mean burst ratio and its 5-95 % band hold the
      engine's own expectation (Gwen x 1.225 for M06, 1.225 for M07), the observed 1.419 / 1.181 printed beside it;
  (c2) 8A replayed the same way against S0 (Mia from the folder's JOINERS.csv, level 3 owner-confirmed): every full
      firing is S0's credit or that x 1.30 exactly, the cursed share near 3 / 4; PRINTED: the engine's burst and clock
      factors (default and the own-class branch) beside the observed x1.226 / x1.242 -- no assertion on the observed (a
      chance battle, one sample);
  (d) catalog sweep: TARGET_CURSES are exactly the per-attack chance skills whose FOE damage-taken increase the text
      words as the target's or an enemy's ("its" / "their" / "the target's" / "enemies'" damage taken): Mia S1 and,
      since the 2026-10-10 wording sweep, Flora S1 (its own forced-curse test: test_lab_engine_wording_families.py).
Not wired: nothing here reaches the app.
"""
from __future__ import annotations

import csv
import io
import itertools
import os
import re
import statistics
from fractions import Fraction
from types import SimpleNamespace

import pytest

from wos_sim import pvp_turn_engine as pte
from wos_sim.formula_research import test_lab_engine_extra_damage as xd
from wos_sim.formula_research import test_lab_engine_more_joiners as mj
from wos_sim.formula_research.lab_engine import Options, heroes
from wos_sim.formula_research.lab_engine.provenance import Provenance
from wos_sim.loader import load_skill_book
from wos_sim.models import CombatContext, DamageCategory, SkillSource, TroopType

MIA = ("mia", "skill_1")
#: CRN seeds of the M06 / M07 / 8A replays (Options.seed, the hero channels' rolls): the sample size of the band, not a
#: model value
SEEDS = range(40)
GAPS = "Lab tests for the eight open gaps"
ORDER = ("Infantry", "Lancer", "Marksman")
COVERAGE = "defender Mia skill_1: a rolled curse curses the struck class for the rest of the turn"
ATTACK_ORDER = "the attacks inside a turn go Infantry -> Lancer -> Marksman"


@pytest.fixture
def e():
    """The values the tests read off the catalog and the skill texts (levels as on the M-series and 8A)."""
    p = next(r.probability for r in load_skill_book().for_hero("Mia") if r.source == SkillSource.SKILL_1)
    return SimpleNamespace(
        p=p,                                                                            # 0.5 (fixed, not a ladder)
        mia3=xd.value("Mia", SkillSource.SKILL_1, 3, side="Foe", receiver="Target", attribute="Damage Taken"),
        gwen4=xd.value("Gwen", SkillSource.SKILL_1, 4, side="Foe", receiver="Infantry", attribute="Damage Taken"),
    )


def _alive(ch, skill):
    own = ch.shadow[skill.side]
    return [t for t in pte.ORDER if own.get(t) is not None and own[t].n > pte.EPS]


def force(monkeypatch, outcomes):
    """Channels._triggers with every TARGET-CURSE roll forced: the i-th curse copy (build order) rolled for every alive
    class of its side iff outcomes[i]; every other skill rolls as usual.  `outcomes` is a list the caller may change."""
    orig = heroes.Channels._triggers

    def forced(self, skill, turn):
        if (skill.owner.casefold(), skill.slot) not in heroes.TARGET_CURSES:
            return orig(self, skill, turn)
        copies = [b.skill for b in self.built if (b.skill.owner.casefold(), b.skill.slot) in heroes.TARGET_CURSES]
        i = next(j for j, s in enumerate(copies) if s is skill)
        return _alive(self, skill) if outcomes[i] else []
    monkeypatch.setattr(heroes.Channels, "_triggers", forced)


def rolled_only(monkeypatch, classes):
    """Channels._triggers with Mia S1 rolled by exactly `classes` (class names) this turn; nothing else fires."""
    want = [heroes.CLS[c] for c in classes]
    monkeypatch.setattr(heroes.Channels, "_triggers",
                        lambda self, skill, turn: list(want) if (skill.owner.casefold(), skill.slot) == MIA else [])


def _defender_mia(classes, coverage="cross_class", prov=None):
    """Channels of a garrison whose classes (one troop each) carry one Mia L3 joiner, against two T1 Infantry; turn 1
    begun (the struck class is the attacker's Infantry)."""
    spec = heroes.SideSpec(role="garrison", entries=(xd.joiner("Mia", 3),))
    mine = {c: 1 for c in classes}
    ch = heroes.Channels({"att": None, "def": spec}, {"Infantry": 2}, mine, prov or Provenance(),
                         curse_coverage=coverage)
    ch.begin_turn(1, {"att": {"Infantry": 2}, "def": dict(mine)})
    return ch


# =========================================================================== (a) forced-proc synthetic
def test_a_forced_curse_lifts_the_normal_hit_and_the_burst_and_gwen_multiplies_on_top(monkeypatch, e):
    """The synthetic dealer of test_lab_engine_extra_damage (one T1 Marksman led by Aisling S2 L1 / S3 L4 against a long
    T1 Infantry line): with Mia L3's curse forced on, every turn's normal part and S3's credit are x (1 + 0.30) EXACTLY;
    beside Gwen L4 the turn is Gwen's turn x (1 + 0.30) exactly -- x1.56 of the base, the product (one pile: x1.50)."""
    burst, inc = xd.stepped(monkeypatch)
    outcomes = [True, True]
    force(monkeypatch, outcomes)
    c = Fraction(1.0 + e.mia3)                                         # the curse at L3: x1.30
    assert float(c) == pytest.approx(1.30, abs=1e-15)

    def turns(extra=()):
        burst.clear()
        inc.clear()
        res = xd.run_dealer(tuple(extra))
        return xd.turns_of(burst, inc, res), res
    base, _ = turns()
    mia, res = turns((xd.joiner("Mia", 3),))
    gwen, _ = turns((xd.joiner("Gwen", 4),))
    both, _ = turns((xd.joiner("Gwen", 4), xd.joiner("Mia", 3)))
    for k in base:
        assert bool(base[k][1]) == (k % 3 == 0)                         # S3 every third turn
        assert mia[k][1] == base[k][1] * c                              # the burst (the Kills-row credit) x 1.30
        assert mia[k][0] - mia[k][1] == (base[k][0] - base[k][1]) * c   # the normal hit (S2's pile inside) x 1.30
        assert both[k][1] == gwen[k][1] * c and both[k][0] == gwen[k][0] * c         # Gwen x Mia: the product
        assert float(gwen[k][0] / base[k][0]) == pytest.approx(1 + e.gwen4, rel=1e-12)
        assert float(both[k][0] / base[k][0]) == pytest.approx((1 + e.gwen4) * (1 + e.mia3), rel=1e-12)   # x1.56
        # the cross term gwen x mia (0.06) is there: the product, not one pile (x1.50)
        assert float(both[k][0] / base[k][0]) - (1 + e.gwen4 + e.mia3) == pytest.approx(e.gwen4 * e.mia3, rel=1e-9)
    # forced OFF, Mia's skill 1 changes nothing: the curse is all it does
    outcomes[:] = [False, False]
    off, _ = turns((xd.joiner("Mia", 3),))
    assert off == base
    rules = res.provenance.rules
    form = next(k for k in rules if k.startswith("attacker Mia skill_1: a TARGET CURSE"))
    assert rules[form]["status"] == "MEASURED" and "M07" in rules[form]["source"] and "M06" in rules[form]["source"]
    cov = next(k for k in rules if k.startswith("attacker Mia skill_1: a rolled curse curses the struck class for the "
                                                "rest of the turn"))
    assert rules[cov]["status"] == "SUPPORTED" and "B00024" in rules[cov]["source"] and "8A" in rules[cov]["source"]
    face = next(k for k in rules if k.startswith("attacker Mia skill_1: the chance arithmetic at face value"))
    assert rules[face]["status"] == "ASSUMED" and "30%" in face and "level 3" in face
    assert rules[face]["source"] == heroes.CHANCE_FACE_VALUE_OPEN[MIA]
    label = [k for k in rules if k.startswith("attacker joiner Mia skill_1 L3:")]
    assert label and all("target curse (per attack)" in k and rules[k]["status"] == "SUPPORTED" for k in label)
    # one class on the dealer's side: the attack order does not arise
    assert not any(k.startswith(ATTACK_ORDER) for k in rules)


def test_the_curse_covers_the_classes_attacking_after_the_roll_and_the_struck_class_only(monkeypatch, e):
    """Cross-class coverage (2026-10-17, SUPPORTED by 8A): a class that rolled curses the struck (front) class for the rest
    of the turn -- its own hits and every later-attacking class's (Infantry -> Lancer -> Marksman); a class that attacks
    EARLIER is not covered; the curse sits on the struck class, not on the class behind it; it is applied once however
    many classes rolled.  The own-class branch covers the rolling class only."""
    c = 1 + e.mia3
    prov = Provenance()
    outcomes = [True]
    force(monkeypatch, outcomes)
    ch = _defender_mia(("Infantry", "Marksman"), prov=prov)
    for d_cls in ("Infantry", "Marksman"):                             # both rolled: each covered ONCE (not x1.30^2)
        assert ch.curse("def", d_cls, "Infantry") == pytest.approx(c, abs=1e-15)                 # the struck front
        assert ch.curse("def", d_cls, "Infantry", DamageCategory.SKILLS) == pytest.approx(c, abs=1e-15)
        assert ch.curse("def", d_cls, "Marksman") == 1.0                                         # not the backline
        assert ch.factor("def", d_cls, "Infantry") == 1.0              # not inside the channel factor (its own)
    assert ch.curse("att", "Infantry", "Infantry") == 1.0              # the other side: nothing
    # only the Infantry rolled: the Marksmen attack after them, so their hits are cursed too (cross-class)
    rolled_only(monkeypatch, ("Infantry",))
    ch2 = _defender_mia(("Infantry", "Marksman"))
    assert ch2.curse("def", "Infantry", "Infantry") == pytest.approx(c, abs=1e-15)
    assert ch2.curse("def", "Marksman", "Infantry") == pytest.approx(c, abs=1e-15)
    assert ch2.curse("def", "Marksman", "Infantry", DamageCategory.SKILLS) == pytest.approx(c, abs=1e-15)
    # only the Marksmen rolled: the Infantry attacked before the roll, their hits are not cursed
    rolled_only(monkeypatch, ("Marksman",))
    ch3 = _defender_mia(("Infantry", "Marksman"))
    assert ch3.curse("def", "Marksman", "Infantry") == pytest.approx(c, abs=1e-15)
    assert ch3.curse("def", "Infantry", "Infantry") == 1.0
    # the branch: only the Infantry rolled -> the Marksmen are NOT covered
    rolled_only(monkeypatch, ("Infantry",))
    own_prov = Provenance()
    ch4 = _defender_mia(("Infantry", "Marksman"), coverage="own_class", prov=own_prov)
    assert ch4.curse("def", "Infantry", "Infantry") == pytest.approx(c, abs=1e-15)
    assert ch4.curse("def", "Marksman", "Infantry") == 1.0
    rules = prov.rules
    cov = next(k for k in rules if k.startswith(COVERAGE))
    assert rules[cov]["status"] == "SUPPORTED"
    assert "1 - 0.5^2 = 3 turns in 4" in rules[cov]["source"] and "own_class" in rules[cov]["source"]
    order = next(k for k in rules if k.startswith(ATTACK_ORDER))
    assert rules[order]["status"] == "ASSUMED"
    assert "GAME_RULES s.4" in rules[order]["source"] and "round 2: 8D" in rules[order]["source"]
    assert not any("branch own_class" in k for k in rules)
    stream = rules["defender Mia skill_1: chance rolled per attacking class (the army engine's reading), CRN-seeded"]
    assert stream["status"] == "ADOPTED" and "STAGE7A_REPORT.md s.4.2" in stream["source"]
    branch = next(k for k in own_prov.rules if k.startswith("defender Mia skill_1: (branch own_class)"))
    assert own_prov.rules[branch]["status"] == "ASSUMED" and "REJECTED" in own_prov.rules[branch]["source"]
    assert not any(k.startswith(COVERAGE) for k in own_prov.rules)
    with pytest.raises(ValueError):
        _defender_mia(("Infantry",), coverage="both")
    assert Options().curse_coverage == "cross_class" == heroes.CURSE_COVERAGES[0]


# =========================================================================== (b) the expected factor, exact
def _expected(monkeypatch, e, classes, coverage="cross_class"):
    """{class: E[the curse factor on its hits on the struck Infantry]} over every roll outcome of the attacking classes
    (each rolls p independently: weight p^rolled (1 - p)^not), read through Channels.curse -- exact Fractions."""
    p = Fraction(e.p)
    out = {cls: Fraction(0) for cls in classes}
    for outcome in itertools.product((False, True), repeat=len(classes)):
        rolled_only(monkeypatch, [cls for cls, on in zip(classes, outcome) if on])
        ch = _defender_mia(classes, coverage)
        w = Fraction(1)
        for on in outcome:
            w *= p if on else 1 - p
        for cls in classes:
            out[cls] += w * Fraction(ch.curse("def", cls, "Infantry"))
    return out


def test_the_expected_cross_class_factor_is_exact_two_and_three_classes(monkeypatch, e):
    """Two attacking classes (Infantry, then Marksmen), p = 0.5, x = 0.30: the Marksmen are covered when either class
    rolled -- 1 - (1 - p)^2 = 3/4 of the turns -- so their expected factor is 1 + 0.75 x 0.30 = x1.225, the Infantry's
    1 + 0.5 x 0.30 = x1.15.  Three (Infantry, Lancers, Marksmen): x1.2625 (7/8 of the turns) / x1.225 / x1.15.  The
    own-class branch: x1.15 for every class.  Exact under Fractions (the curse's float (1 + x) carried as a Fraction)."""
    p = Fraction(e.p)
    c = Fraction(1.0 + e.mia3)
    assert (p, round(e.mia3, 12)) == (Fraction(1, 2), 0.30)

    def covered(k):                                                    # 1 + (1 - (1 - p)^k) (c - 1), exactly
        return 1 + (1 - (1 - p) ** k) * (c - 1)
    two = _expected(monkeypatch, e, ("Infantry", "Marksman"))
    assert two == {"Infantry": covered(1), "Marksman": covered(2)}
    assert float(two["Marksman"]) == pytest.approx(1.225, abs=1e-12)
    assert float(two["Infantry"]) == pytest.approx(1.15, abs=1e-12)
    three = _expected(monkeypatch, e, ORDER)
    assert three == {"Infantry": covered(1), "Lancer": covered(2), "Marksman": covered(3)}
    assert [round(float(three[cls]), 12) for cls in ORDER] == [1.15, 1.225, 1.2625]
    own = _expected(monkeypatch, e, ORDER, coverage="own_class")
    assert own == {cls: covered(1) for cls in ORDER}
    # the coverage function itself: the first class that rolled and every class after it, among the attacking ones
    inf, lan, mm = heroes.CLS["Infantry"], heroes.CLS["Lancer"], heroes.CLS["Marksman"]
    assert heroes.curse_covered({lan}) == [lan, mm]
    assert heroes.curse_covered({lan, mm}, coverage="own_class") == [lan, mm]
    assert heroes.curse_covered({inf}, attacking=[inf, mm]) == [inf, mm]
    assert heroes.curse_covered({lan}, attacking=[inf, mm]) == []      # a class that does not attack makes no roll
    assert heroes.curse_covered(set()) == []


def test_two_mia_copies_share_one_curse_and_combine_their_chances(monkeypatch, e):
    """Copies share ONE status: two Mias forced on = one (x1.30, not x1.30^2); per class the four per-copy roll outcomes
    give the curse in three -- P = 1 - (1 - p)^2 = 0.75 exactly; the real CRN rolls agree (~3/4 of the turns with two
    copies, ~1/2 with one).  One attacking class here, so the coverage question does not arise."""
    burst, inc = xd.stepped(monkeypatch)
    outcomes = [True, True]
    force(monkeypatch, outcomes)
    one = xd.turns_of(burst, inc, xd.run_dealer((xd.joiner("Mia", 3),)))
    burst.clear()
    inc.clear()
    res = xd.run_dealer((xd.joiner("Mia", 3), xd.joiner("Mia", 3)))
    two = xd.turns_of(burst, inc, res)
    assert two == one                                                  # still +30 %, exactly
    rules = res.provenance.rules
    copies = rules["attacker Mia skill_1: its 2 copies roll independently for each attacking class and share one status "
                   "-- a class is cursed when any copy rolled for it (1 - (1 - p)^k), the curse applied once"]
    assert copies["status"] == "ADOPTED" and "Flora" in copies["source"]
    # the four outcomes of the two copies' rolls for the Marksmen, each weighted p^on (1 - p)^off
    p = Fraction(e.p)
    c = Fraction(1.0 + e.mia3)
    spec = heroes.SideSpec(role="rally", entries=(xd.joiner("Mia", 3), xd.joiner("Mia", 3)))
    cursed, ev = Fraction(0), Fraction(0)
    for a in (False, True):
        for b in (False, True):
            outcomes[:] = [a, b]
            ch = heroes.Channels({"att": spec, "def": None}, {"Marksman": 1}, {"Infantry": 1}, Provenance())
            ch.begin_turn(1, {"att": {"Marksman": 1}, "def": {"Infantry": 1}})
            f = Fraction(ch.curse("att", "Marksman", "Infantry"))
            assert f == (c if (a or b) else 1)                         # applied once however many copies rolled
            w = (p if a else 1 - p) * (p if b else 1 - p)
            cursed += w * (f != 1)
            ev += w * f
    assert cursed == 1 - (1 - p) ** 2 == Fraction(3, 4)
    assert ev == 1 + (1 - (1 - p) ** 2) * (c - 1)                       # x1.225 with two copies (x1.15 with one)
    # the real rolls (CRN seed 0): the share of turns a class is cursed
    monkeypatch.undo()
    n_turns = 4000
    for k, want in ((1, 1 - (1 - p)), (2, 1 - (1 - p) ** 2)):
        spec_k = heroes.SideSpec(role="rally", entries=tuple(xd.joiner("Mia", 3) for _ in range(k)))
        ch = heroes.Channels({"att": spec_k, "def": None}, {"Marksman": 1}, {"Infantry": 1}, Provenance(), seed=0)
        live = {"att": {"Marksman": 1}, "def": {"Infantry": 1}}
        hits = 0
        for t in range(1, n_turns + 1):
            ch.begin_turn(t, live)
            hits += ch.curse("att", "Marksman", "Infantry") != 1.0
            ch.end_turn(live)
        sd = (float(want) * (1 - float(want)) / n_turns) ** 0.5
        print(f"\n{k} Mia cop{'y' if k == 1 else 'ies'}: the Marksmen cursed on {hits / n_turns:.4f} of {n_turns} turns "
              f"(1 - (1 - p)^{k} = {float(want):.4f})")
        assert abs(hits / n_turns - float(want)) < 4 * sd


# =========================================================================== (c) M06 / M07 over CRN seeds
@pytest.fixture(scope="module")
def replays():
    """{"M04": (Result, credit per full firing), "M06" / "M07": [(Result, mean credit per full firing, full firings)]
    over SEEDS} -- the shield-free one-direction run (the defender's side dealing), as test_lab_engine_more_joiners."""
    rows = {r["id"][:3]: r for r in xd._rows(mj.FOLDER, "M0[467]_*.json")}
    assert sorted(rows) == ["M04", "M06", "M07"]
    res4, b4 = mj._run(rows["M04"], Options(directions=("def",)))
    base, full4 = mj._full(res4, b4)
    assert len(set(full4)) == 1                                        # no chance skill: every firing equal
    out = {"M04": (res4, base), "rows": rows}
    for key in ("M06", "M07"):
        runs = []
        for s in SEEDS:
            res, burst = mj._run(rows[key], Options(directions=("def",), seed=s))
            mean, full = mj._full(res, burst)
            runs.append((res, mean, full))
        out[key] = runs
    return out


def _band(values):
    """(mean, 5 %, 95 %) of a sample (the nearest-rank percentiles)."""
    v = sorted(values)
    n = len(v)
    return statistics.fmean(v), v[max(0, -(-5 * n // 100) - 1)], v[min(n - 1, -(-95 * n // 100) - 1)]


def test_m06_m07_over_crn_seeds_every_firing_is_the_base_or_the_cursed_credit(replays, e):
    """Per run, every full Aisling S3 firing is M04's credit (x Gwen's factor in M06) or that x (1 + 0.30) EXACTLY --
    the curse reaches the burst (x1.000 under the army guardrail); the defender's Infantry attack before its Marksmen,
    so the cursed share sits near 1 - (1 - p)^2 = 0.75 (cross-class coverage)."""
    _res4, base = replays["M04"]
    c = Fraction(1.0 + e.mia3)
    for key in ("M06", "M07"):
        shares = []
        for res, _mean, full in replays[key]:
            plain = min(full)
            assert set(full) == {plain, plain * c}, key                 # two values: uncursed, cursed
            shares.append(sum(v != plain for v in full) / len(full))
            if key == "M07":
                assert plain == base                                    # Wayne leaves the burst alone, exactly
            else:
                assert float(plain / base) == pytest.approx(1 + e.gwen4, rel=1e-12)
        assert statistics.fmean(shares) == pytest.approx(1 - (1 - e.p) ** 2, abs=0.02), key


def test_m06_m07_mean_burst_ratio_sits_at_the_engines_cross_class_value_printed_against_the_observed(replays, e):
    """The mean burst ratio to M04 over the CRN seeds and its 5-95 % band (one run = one battle): the engine's own
    expectation (Gwen x 1.225 for M06, 1.225 for M07: cross-class coverage) lies inside the band and within the band's
    half width of the mean.  Printed beside it: the observed x1.419 / x1.181 -- the 9 October readings sit BELOW the
    engine (x1.18 against x1.225; the own-class branch's x1.15 below them): they fit neither coverage, OPEN, flagged,
    never fitted (heroes.CHANCE_FACE_VALUE_OPEN; not tested further: sheet version 10)."""
    _res4, base = replays["M04"]
    t04 = replays["M04"][0].wipe_turn["att"]
    T0, F0, K0 = mj._observed(replays["rows"]["M04"])
    cross = 1 + (1 - (1 - e.p) ** 2) * e.mia3
    assert cross == pytest.approx(1.225, abs=1e-12)
    want = {"M06": (1 + e.gwen4) * cross, "M07": cross}
    print(f"\nMia S1 L3 (p = {e.p:g}, +{e.mia3:.0%}) on the 1,027-turn instrument, {len(SEEDS)} CRN seeds, the engine "
          "shield-free (the defender dealing):")
    for key in ("M06", "M07"):
        ratios = [float(mean / base) for _res, mean, _full in replays[key]]
        clocks = [t04 / res.wipe_turn["att"] for res, _mean, _full in replays[key]]
        mean, lo, hi = _band(ratios)
        cm, clo, chi = _band(clocks)
        T, F, K = mj._observed(replays["rows"][key])
        obs_b, obs_c = (K / F) / (K0 / F0), T0 / T
        print(f"  {key} {mj.LABEL[key]:18s} burst: engine mean x{mean:.4f}, 5-95 % [{lo:.4f}, {hi:.4f}], the engine's "
              f"expectation x{want[key]:.4f}; observed x{obs_b:.4f} ({obs_b / want[key] - 1:+.1%} on it)")
        print(f"  {'':23s} clock: engine mean x{cm:.4f}, 5-95 % [{clo:.4f}, {chi:.4f}]; observed x{obs_c:.4f}")
        assert lo <= want[key] <= hi, key
        assert abs(mean - want[key]) <= (hi - lo) / 2, key
    print("  9 October (the attacker's Gatot on): Mia x1.18 measured against the engine's cross-class x1.225 and the "
          "own-class x1.15 -- fits neither, OPEN (a hit blocked by the attacker's Gatot shield not rolling / not cursing; "
          "Wayne's extra attacks rolling too); not fitted")


# =========================================================================== (c2) 8A (2026-10-17) over CRN seeds
def _joiners_csv(report_id):
    """The folder's JOINERS.csv rows of one report (the canonical v2 JSON of the gap tests records a joiner only as a
    participant's flag hero; JOINERS.csv carries its skill level)."""
    path = os.path.join(xd.EXPERIMENTS, GAPS, "JOINERS.csv")
    with io.open(path, encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f) if r["report_id"] == report_id]


@pytest.fixture(scope="module")
def eight_a():
    """S0 (B00003) and 8A (B00024) from the folder's JSON files (build_corpus.parse_v2_file; skipped without the folder),
    Mia added to 8A's defender as TaMouThee's joiner at the level JOINERS.csv records (3: the sheet's, confirmed on the
    owner's skill page 2026-10-17); the shield-free one-direction runs (the defender dealing; no attacker Gatot in
    either) over SEEDS, default and own-class branch."""
    s0 = xd._rows(GAPS, "S0-1_*.json")[0]
    a8 = xd._rows(GAPS, "8A_*.json")[0]
    assert "B00003" in s0["id"] and "B00024" in a8["id"]
    joiner = _joiners_csv("B00024")
    assert [(j["hero"], j["skill_level"]) for j in joiner] == [("Mia", "3")]
    for j in joiner:
        a8["defender"]["heroes"].append({"hero": j["hero"], "slot": f"Joiner {j['player']} Skill 1",
                                         "name": j["skill_name"], "level": int(j["skill_level"]),
                                         "triggers": None, "kills": None})
    res0, b0 = mj._run(s0, Options(directions=("def",)))
    base, full0 = mj._full(res0, b0)
    assert len(set(full0)) == 1                                        # no chance skill: every firing equal
    out = {"S0": (s0, res0, base), "8A": a8}
    for cov in ("cross_class", "own_class"):
        runs = []
        for s in SEEDS:
            res, burst = mj._run(a8, Options(directions=("def",), seed=s, curse_coverage=cov))
            mean, full = mj._full(res, burst)
            runs.append((res, mean, full))
        out[cov] = runs
    return out


def test_8a_replayed_every_firing_is_the_base_or_the_cursed_credit_and_the_factor_is_printed(eight_a, e):
    """8A against S0, the engine's default (cross-class): every full Aisling S3 firing is S0's credit or that x (1 + 0.30)
    EXACTLY (the panels are S0's), the cursed share near 3/4 over the seeds; the own-class branch's share near 1/2.
    PRINTED, not asserted against the report (a chance battle, one sample): the engine's mean burst and clock factors
    (default and branch) beside the observed x1.226 (bursts) and x1.242 (clock)."""
    s0, res0, base = eight_a["S0"]
    c = Fraction(1.0 + e.mia3)
    shares = {}
    for cov in ("cross_class", "own_class"):
        sh = []
        for res, _mean, full in eight_a[cov]:
            plain = min(full)
            assert plain == base and set(full) <= {base, base * c}, cov
            sh.append(sum(v != plain for v in full) / len(full))
        shares[cov] = statistics.fmean(sh)
    assert shares["cross_class"] == pytest.approx(1 - (1 - e.p) ** 2, abs=0.03)
    assert shares["own_class"] == pytest.approx(e.p, abs=0.03)
    T0, F0, K0 = mj._observed(s0)
    T, F, K = mj._observed(eight_a["8A"])
    obs_b, obs_c = (K / F) / (K0 / F0), T0 / T
    print(f"\n8A (B00024, Mia L3) against S0 (B00003): observed clock x{obs_c:.4f} ({T0} -> {T} turns), bursts "
          f"x{obs_b:.4f} ({K0 / F0:.3f} -> {K / F:.3f} per firing); engine shield-free, {len(SEEDS)} CRN seeds:")
    for cov, label in (("cross_class", "default, cross-class"), ("own_class", "branch, own-class")):
        ratios = [float(mean / base) for _res, mean, _full in eight_a[cov]]
        clocks = [res0.wipe_turn["att"] / res.wipe_turn["att"] for res, _mean, _full in eight_a[cov]]
        mean, lo, hi = _band(ratios)
        cm, clo, chi = _band(clocks)
        print(f"  {label:22s} bursts x{mean:.4f} [{lo:.4f}, {hi:.4f}]  clock x{cm:.4f} [{clo:.4f}, {chi:.4f}]  cursed "
              f"share {shares[cov]:.3f}")
    print("  expectations: cross-class x1.225 (bursts), x1.224 (clock, the Infantry's 1.9 % at x1.15); own-class x1.15")


# =========================================================================== (d) catalog sweep
#: the target's / an enemy's damage taken (2026-10-10 sweep: "enemies' Damage Taken" joins -- Flora S1, FAMILY 1)
_TARGET_DT = re.compile(r"(?:\bthe target'?s?|\bits|\btheir|\benemies'?)\s+damage taken", re.I)
FLORA = ("flora", "skill_1")


def test_the_target_curses_are_exactly_the_listed_rows():
    """Every per-attack chance skill (pvp_turn_engine._is_per_attack_effect) with a FOE damage-taken increase whose text
    names the target's or an enemy's damage taken ("cursing the target, increasing their damage taken"; "a 50 % chance of
    increasing enemies' Damage Taken") is in TARGET_CURSES, and nothing else is.  A new such skill fails here until it
    is listed.  2026-10-10 (the wording sweep, FAMILY 1): Flora S1 is read as Mia S1 is -- until then it kept the army
    engine's per-attack guardrail.  2026-10-17: the coverage is cross-class, SUPPORTED for Mia, ADOPTED for Flora."""
    book = load_skill_book()
    texts = pte._display_skill_effects()
    found, per_attack_dt = set(), set()
    for hero in book.heroes():
        for source in (SkillSource.SKILL_1, SkillSource.SKILL_2, SkillSource.SKILL_3):
            for ctx in (CombatContext.RALLY, CombatContext.GARRISON):
                rows = pte._hero_rows(book, hero, source, ctx)
                if not rows:
                    continue
                for role in ("captain", "joiner"):
                    sk = pte._make_hero_skill(hero, source, rows, "defender", role, None, 0)
                    if not pte._is_per_attack_effect(sk):
                        continue
                    dt = [r for r in sk.rows if r.side.value == "Foe" and r.attribute.value == "Damage Taken"
                          and pte._row_amount(r) > 0]
                    if not dt:
                        continue
                    key = (hero.casefold(), sk.slot)
                    per_attack_dt.add(key)
                    if _TARGET_DT.search(texts.get(key, "")):
                        found.add(key)
                        assert all(heroes.is_target_curse(sk, r) for r in dt), key
                    else:
                        assert not any(heroes.is_target_curse(sk, r) for r in dt), key
    assert found == set(heroes.TARGET_CURSES) == {MIA, FLORA}
    assert per_attack_dt == {MIA, FLORA}
    assert "enemies' Damage Taken" in texts[FLORA]
    # every chance text naming the target's / an enemy's damage taken is a listed curse (none rolled once per turn, none
    # passive)
    chance_target = {k for k, t in texts.items() if "chance" in t.lower() and _TARGET_DT.search(t)}
    assert chance_target == {MIA, FLORA}
    assert set(heroes.CHANCE_FACE_VALUE_OPEN) <= set(heroes.TARGET_CURSES)
    assert heroes.TARGET_CURSES[MIA]["status"] == "MEASURED" and heroes.TARGET_CURSES[FLORA]["status"] == "ADOPTED"
    assert heroes.TARGET_CURSES[MIA]["coverage"][0] == "SUPPORTED" and "B00024" in heroes.TARGET_CURSES[MIA]["coverage"][1]
    assert heroes.TARGET_CURSES[FLORA]["coverage"][0] == "ADOPTED"
    assert heroes.CURSE_COVERAGES == ("cross_class", "own_class")
    assert "REJECTED by 8A" in heroes.CHANCE_FACE_VALUE_OPEN[MIA] and "OPEN" in heroes.CHANCE_FACE_VALUE_OPEN[MIA]
