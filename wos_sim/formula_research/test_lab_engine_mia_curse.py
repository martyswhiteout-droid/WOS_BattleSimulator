"""Stage 8R -- Mia S1 "Bad Luck Streak" read by its text in lab_engine: a TARGET CURSE (2026-10-10; GAME_RULES s.6v "The
second 1,027-turn batch"; data wos_sim/data/experiments/More_Joiner_Tests_2026-10-09/, analysis more_joiners_fit.py [6]).

Text: "Grants all troops' attack a 50% chance of cursing the target, increasing their damage taken by 10%/20%/30%/40%/50%".
Measured on the 1,027-turn Mr Garvey instrument (the defender's ten T5 Marksmen make every kill; Aisling 1/1/4, her S3
Kills row): M07 (Wayne L4 + Mia L3) Aisling S3 kills per firing x1.181 against M04 -- Wayne leaves the burst alone, so the
curse MULTIPLIES BURSTS; M06 (Gwen L4 + Mia L3) x1.419 = Gwen's x1.20 x 1.18 -- Gwen and Mia MULTIPLY (the same-pile
reading gives x1.35).  Mia's measured size at L3: x1.18 on the burst, ~x1.19 on the clock, above the face expectation
1 + 0.5 x 0.30 = 1.15.

The engine before (4fcce0d): the army engine's per-attack guardrail -- +30 % on the NORMAL attack of a class that rolled
it, in the damage-dealt pile, the bursts untouched (M07 burst x1.000, M06 x1.20 = Gwen alone).  Now (heroes.TARGET_CURSES,
the army engine unchanged): each attacking class rolls p = 0.5 on its attack event (once per turn); a class that rolled
curses the struck class for the rest of the turn; ITS hits on it that turn -- normal attack, extra attack, bursts (the
Kills-row credit) -- are x (1 + x), a damage-taken factor of its own (Gwen S1's kind: a product with the damage-dealt pile
and the other damage-taken factors), applied by the turn loop as an exact Fraction; copies share ONE status (a class is
cursed when any copy rolled for it: 1 - (1 - p)^k), levels by the text (L3: +30 %).  Labels: the form MEASURED (M06 /
M07); the own-class coverage ADOPTED; cross-class coverage (an earlier-attacking class's curse also covering a later
class's hits that turn: x1.225 with two attacking classes) OPEN, the engine's "not" ASSUMED; the face-value size ASSUMED --
the measured x1.18 is never fitted.

  (a) forced-proc synthetic, exact under Fractions: with the curse forced on, the normal hit and Aisling S3's credit both
      rise by (1 + 0.30), Gwen's x1.20 multiplies on top (the product, not one pile); forced off, Mia changes nothing;
  (b) copies: two Mias forced on = one (still +30 %); the four per-copy roll outcomes give a class the curse in three
      (1 - 0.5^2 = 0.75, exact), and the real CRN rolls curse a class on ~3/4 of the turns with two copies, ~1/2 with one;
  (c) M06 / M07 replayed from the folder's JSON files (build_corpus.parse_v2_file; skipped without the folder) over CRN
      seeds, the shield-free one-direction run (the defender dealing): every full firing is M04's credit (x Gwen) or that
      x (1 + 0.30) exactly; the mean burst ratio and its 5-95 % band, the mean asserted within the band of the engine's
      own expectation (Gwen x 1.15 for M06, 1.15 for M07), the observed 1.419 / 1.181 printed beside it;
  (d) catalog sweep: TARGET_CURSES are exactly the per-attack chance skills whose FOE damage-taken increase the text
      words as the target's or an enemy's ("its" / "their" / "the target's" / "enemies'" damage taken): Mia S1 and,
      since the 2026-10-10 wording sweep, Flora S1 (its own forced-curse test: test_lab_engine_wording_families.py).
Not wired: nothing here reaches the app.
"""
from __future__ import annotations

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
#: CRN seeds of the M06 / M07 replays (Options.seed, the hero channels' rolls): the sample size of the band, not a model
#: value
SEEDS = range(40)


@pytest.fixture
def e():
    """The values the tests read off the catalog and the skill texts (levels as on the M-series)."""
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
    own = next(k for k in rules if k.startswith("attacker Mia skill_1: a rolled curse covers the rolling class's own"))
    assert rules[own]["status"] == "ADOPTED"
    face = next(k for k in rules if k.startswith("attacker Mia skill_1: the chance arithmetic at face value"))
    assert rules[face]["status"] == "ASSUMED" and "30%" in face and "level 3" in face
    assert rules[face]["source"] == heroes.CHANCE_FACE_VALUE_OPEN[MIA]
    label = [k for k in rules if k.startswith("attacker joiner Mia skill_1 L3:")]
    assert label and all("target curse (per attack)" in k and rules[k]["status"] == "ADOPTED" for k in label)
    # one class on the dealer's side: the cross-class item does not arise
    assert not any(k.startswith("attacker Mia skill_1: a curse does not cover another class's hits") for k in rules)


def test_the_curse_covers_the_rolling_class_only_and_the_struck_class_only(monkeypatch, e):
    """Own-class coverage (ADOPTED): a class that did not roll gets no curse; the curse sits on the struck (front)
    class, not on the class behind it.  Cross-class coverage is OPEN: the engine's 'not' is ASSUMED, with the item."""
    prov = Provenance()
    spec = heroes.SideSpec(role="garrison", entries=(xd.joiner("Mia", 3),))
    ch = heroes.Channels({"att": None, "def": spec}, {"Infantry": 2, "Marksman": 2},
                         {"Infantry": 3, "Marksman": 10}, prov)
    outcomes = [True]
    force(monkeypatch, outcomes)
    live = {"att": {"Infantry": 2, "Marksman": 2}, "def": {"Infantry": 3, "Marksman": 10}}
    ch.begin_turn(1, live)
    for d_cls in ("Infantry", "Marksman"):
        assert ch.curse("def", d_cls, "Infantry") == pytest.approx(1 + e.mia3, abs=1e-15)          # the struck front
        assert ch.curse("def", d_cls, "Infantry", DamageCategory.SKILLS) == pytest.approx(1 + e.mia3, abs=1e-15)
        assert ch.curse("def", d_cls, "Marksman") == 1.0                                          # not the backline
        assert ch.factor("def", d_cls, "Infantry") == 1.0              # not inside the channel factor (its own)
    assert ch.curse("att", "Infantry", "Infantry") == 1.0              # the other side: nothing
    # only the Marksmen rolled: their hits are cursed, the Infantry's are not (no cross-class coverage)
    ch2 = heroes.Channels({"att": None, "def": spec}, {"Infantry": 2}, {"Infantry": 3, "Marksman": 10}, Provenance())
    monkeypatch.setattr(heroes.Channels, "_triggers",
                        lambda self, skill, turn: ([TroopType.MARKSMAN]
                                                   if (skill.owner.casefold(), skill.slot) == MIA else []))
    ch2.begin_turn(1, {"att": {"Infantry": 2}, "def": {"Infantry": 3, "Marksman": 10}})
    assert ch2.curse("def", "Marksman", "Infantry") == pytest.approx(1 + e.mia3, abs=1e-15)
    assert ch2.curse("def", "Infantry", "Infantry") == 1.0
    rules = prov.rules
    cross = rules["defender Mia skill_1: a curse does not cover another class's hits on the cursed class that turn (no "
                  "cross-class coverage)"]
    assert cross["status"] == "ASSUMED" and cross["source"].startswith("OPEN:")
    assert "1 - (1 - p)^2" in cross["source"] and "with and without the three defender Infantry" in cross["source"]
    stream = rules["defender Mia skill_1: chance rolled per attacking class (the army engine's reading), CRN-seeded"]
    assert stream["status"] == "ADOPTED" and "STAGE7A_REPORT.md s.4.2" in stream["source"]


# =========================================================================== (b) copies
def test_two_mia_copies_share_one_curse_and_combine_their_chances(monkeypatch, e):
    """Copies share ONE status: two Mias forced on = one (x1.30, not x1.30^2); per class the four per-copy roll outcomes
    give the curse in three -- P = 1 - (1 - p)^2 = 0.75 exactly; the real CRN rolls agree (~3/4 of the turns with two
    copies, ~1/2 with one)."""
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
    the curse reaches the burst (x1.000 under the army guardrail); the cursed share sits near p = 0.5."""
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
        assert statistics.fmean(shares) == pytest.approx(e.p, abs=0.02), key


def test_m06_m07_mean_burst_ratio_sits_at_the_engines_face_value_printed_against_the_observed(replays, e):
    """The mean burst ratio to M04 over the CRN seeds and its 5-95 % band (one run = one battle): the engine's own
    expectation (Gwen x (1 + p x) for M06, (1 + p x) = x1.15 for M07) lies inside the band and within the band's half
    width of the mean.  Printed beside it: the observed x1.419 / x1.181 -- the game runs ~3 points above the engine's
    face value (OPEN: cross-class coverage would give x1.225; never fitted)."""
    _res4, base = replays["M04"]
    t04 = replays["M04"][0].wipe_turn["att"]
    T0, F0, K0 = mj._observed(replays["rows"]["M04"])
    face = 1 + e.p * e.mia3
    assert face == pytest.approx(1.15, abs=1e-12)
    want = {"M06": (1 + e.gwen4) * face, "M07": face}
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
              f"expectation x{want[key]:.4f}; observed x{obs_b:.4f} (+{obs_b / want[key] - 1:.1%} on the face value)")
        print(f"  {'':23s} clock: engine mean x{cm:.4f}, 5-95 % [{clo:.4f}, {chi:.4f}]; observed x{obs_c:.4f}")
        assert lo <= want[key] <= hi, key
        assert abs(mean - want[key]) <= (hi - lo) / 2, key
    print("  the game runs ~3 points above the engine's face value: Mia x1.18 measured against x1.15 -- OPEN (cross-class "
          "coverage x1.225, a re-roll on Wayne's extra attack, curse persistence); not fitted")


# =========================================================================== (d) catalog sweep
#: the target's / an enemy's damage taken (2026-10-10 sweep: "enemies' Damage Taken" joins -- Flora S1, FAMILY 1)
_TARGET_DT = re.compile(r"(?:\bthe target'?s?|\bits|\btheir|\benemies'?)\s+damage taken", re.I)
FLORA = ("flora", "skill_1")


def test_the_target_curses_are_exactly_the_listed_rows():
    """Every per-attack chance skill (pvp_turn_engine._is_per_attack_effect) with a FOE damage-taken increase whose text
    names the target's or an enemy's damage taken ("cursing the target, increasing their damage taken"; "a 50 % chance of
    increasing enemies' Damage Taken") is in TARGET_CURSES, and nothing else is.  A new such skill fails here until it
    is listed.  2026-10-10 (the wording sweep, FAMILY 1): Flora S1 is read as Mia S1 is -- until then it kept the army
    engine's per-attack guardrail."""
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
