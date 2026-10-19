"""Stage 8R -- More_Joiner_Tests_2026-10-09 (M01-M11) through lab_engine: Wayne's extra attack carries the
extra-damage pile's kill-dash members, Wayne copies, Mia S1's target curse, the eleven replays (2026-10-10; data
wos_sim/data/experiments/More_Joiner_Tests_2026-10-09/, analysis more_joiners_fit.py in that folder).

The instrument is the 1,033-turn one of test_lab_engine_extra_damage.py (Gwen_Joiners G01-G08), fought again: attacker
5,000 T1 Infantry + Gatot 2/2/2 (none in M05); defender Mr Garvey, Gatot 5/5/5 + Aisling 1/1/4, three T1 Infantry
(FC8 / FC6 / FC5: Crystal Shield, so the files declare Type 2 and stay out of the corpus; four in M03) and ten T5
Marksmen that make every kill.  The defender takes no damage, so clock and burst are deterministic apart from Mia's
chance.  M04 is the control: 1,027 turns, Aisling S3 206 kills over 342 firings.

What it measured (ratios to M04; clock = the Gatot S2 count, burst = Aisling S3 kills per firing):
  * Wayne L4 alone (M09): clock x1.1928, burst x0.995 -> 0.216 of a normal Marksman event per turn, against 0.200 for
    a plain normal attack and 0.220 when the extra attack also carries Aisling S2's +30 % on the burst turns it lands
    on (every third); Wayne L3 (G07) 0.161 against 0.150 / 0.165.  So the extra attack carries the KILL-DASH members
    of the extra-damage pile and fires no Kills-row burst: MEASURED (two battles), the packet is now
    (1 + P) x (1 + X) of the normal event (`heroes.Channels.event_weight`);
  * Wayne + Rufus L5 (M10): clock x1.5103, burst x1.2415 -- the extra attack carries the Attack buff (already so);
  * two Wayne L4 copies (M08): clock x1.3372, the second copy adding 0.749 of the first (and 0.725 on 8C, 2026-10-17);
    three copies (8E, 2026-10-19) 2.96 x one; the engine ADDS copies by level (ASSUMED; additive by level with the
    copies at L4 / L3 / L5 fits all five battles, two levels unread: OPEN; nothing fitted);
  * Mia S1 L3 (M06 beside Gwen L4, M07 beside Wayne L4): x1.18 on the burst and ~x1.19 on the clock; Gwen and Mia
    MULTIPLY (x1.419 = 1.20 x 1.18; one pile x1.35).  2026-10-10: the engine reads it by its text, a TARGET CURSE
    (heroes.TARGET_CURSES): a class that rolled it (p = 0.5 per turn) curses the struck class for the rest of the turn,
    and the hits on it are x (1 + 0.30), a damage-taken factor of its own, normal attack, extra attack, bursts alike
    (was: the army guardrail's +30 % on the normal attack only, x1.000 on the burst).  2026-10-17 (8A): the coverage is
    CROSS-CLASS -- the hits of the class that rolled and of every friendly class attacking after it, so the Marksmen
    behind the three Infantry are cursed on 3 turns in 4, x1.225 (SUPPORTED by 8A; the own-class x1.15 rejected, a
    branch).  The 9 October x1.18 sits between the two readings: OPEN, flagged, not fitted; the CRN replays of M06 / M07
    and 8A are test_lab_engine_mia_curse.py;
  * Hendrik L4 (M02) burst x1.1994 (the divisor's x1.20); two Rufus L5 (M11) x1.4957 (x1.50).

  (a) synthetic, exact under Fractions: the Wayne L4 extra attack = X x the turn's normal attack, the extra-damage pile
      included (x (1 + e2) on the turns it shares with S2) and, beside a Sonya row, her PET-FED factor on every turn
      (2026-10-11: (1 + p + x) / (1 + p), ASSUMED to ride on the extra attack; was the extra-damage pile), on the
      channel path and on the troop layer's per-event path; two copies add fully;
  (b) M01-M11 replayed from the folder's JSON files (build_corpus.parse_v2_file, as G01-G08; skipped without the
      folder; every report abstains on the Gatot shield, so the shield-free one-direction run -- the defender's side
      dealing -- gives the clock and the burst): ASSERTED the burst ratios of M02 (1.20), M11 (1.50), M10 (1.25), M09
      (1.00) and M08 (1.00) within 1 % of the observed, and Mia's target curse on the seed-0 run (every S3 firing the
      base credit or x 1.30 of it); PRINTED every clock and burst next to the observed, M01 (Sonya) and M03 (Dominic, a
      fourth defender Infantry) under each reading, and M05 (no attacker Gatot).
Not wired: nothing here reaches the app.
"""
from __future__ import annotations

import math
from dataclasses import replace
from fractions import Fraction
from types import SimpleNamespace

import pytest

from wos_sim.formula_research import test_lab_engine_extra_damage as xd
from wos_sim.formula_research.lab_engine import Options, adapters, heroes, simulate
from wos_sim.formula_research.lab_engine import engine as eng
from wos_sim.loader import load_skill_book
from wos_sim.models import SkillSource

FOLDER = "More_Joiner_Tests_2026-10-09"
KEYS = [f"M{i:02d}" for i in range(1, 12)]
LABEL = {"M01": "Sonya L4 (+16 % Damage)", "M02": "Hendrik L4 (-20 % enemy Defense)",
         "M03": "Dominic L5 (+20 % damage dealt), 14 troops", "M04": "no joiners (control)",
         "M05": "no joiners, NO attacker Gatot", "M06": "Gwen L4 + Mia L3", "M07": "Wayne L4 + Mia L3",
         "M08": "2 x Wayne L4", "M09": "Wayne L4", "M10": "Wayne L4 + Rufus L5", "M11": "2 x Rufus L5"}
#: the observed ratios against M04 (more_joiners_fit.py / the brief), (clock, burst per firing) -- recomputed from the
#: files below and checked against these four-decimal values
OBS = {"M01": (1.1488, 1.1532), "M02": (1.2154, 1.1994), "M03": (1.2359, 1.1807), "M05": (2.7169, 2.4903),
       "M06": (1.4630, 1.4190), "M07": (1.4756, 1.1807), "M08": (1.3372, 1.0052), "M09": (1.1928, 0.9950),
       "M10": (1.5103, 1.2415), "M11": (1.5420, 1.4957)}


@pytest.fixture
def e():
    """The values the synthetic tests read off the skill texts (levels as on the M-series)."""
    return SimpleNamespace(
        e2=xd.value("Aisling", SkillSource.SKILL_2, 1),               # +30 % (L1)
        wayne4=xd.value("Wayne", SkillSource.SKILL_1, 4),             # 80 % (L4)
        sonya4=xd.value("Sonya", SkillSource.SKILL_1, 4),             # +16 % "Damage" (L4)
    )


# =========================================================================== (a) synthetic
def _diff(a, b):
    return {k: (a[k][0] - b[k][0], a[k][1] - b[k][1]) for k in a}


def test_the_wayne_l4_extra_attack_carries_s2_on_the_turns_it_shares_with_it(monkeypatch, e):
    burst, inc = xd.stepped(monkeypatch)
    base = xd.turns_of(burst, inc, xd.run_dealer())
    burst.clear()
    inc.clear()
    res = xd.run_dealer((xd.joiner("Wayne", 4),))
    way = xd.turns_of(burst, inc, res)
    normal = base[1][0]
    x, lift = Fraction(e.wayne4), Fraction(1.0 + e.e2)
    for k, (extra, credit) in _diff(way, base).items():
        assert credit == 0                                             # no Kills-row burst of its own, no lift
        assert extra == (x * (base[k][0] - base[k][1]) if k % 4 == 0 else 0)   # X x the turn's normal attack
        if k % 4 == 0:
            assert extra == x * normal * (lift if k % 3 == 0 else 1)  # x (1 + e2) on turns 12 and 24
    added = sum((way[k][0] - base[k][0] for k in way), Fraction(0))
    assert added / xd.HORIZON == x / 4 * normal * (2 + lift) / 3
    # per turn 0.8 / 4 x (1 + 0.30 / 3) = 0.220 of a normal event (M09 implied 0.216; a plain normal attack 0.200)
    assert float(added / xd.HORIZON / normal) == pytest.approx(e.wayne4 / 4 * (1 + e.e2 / 3), rel=1e-12)
    assert float(added / xd.HORIZON / normal) == pytest.approx(0.220, abs=1e-12)
    rules = res.provenance.rules
    key = next(k for k in rules if k.startswith("attacker Wayne skill_1: an EXTRA ATTACK"))
    assert rules[key]["status"] == "MEASURED" and "level 4" in key and "80%" in key   # level 4 now MEASURED (M09)
    carry = next(k for k in rules if k.startswith("an extra attack carries the extra-damage pile's kill-dash"))
    assert rules[carry]["status"] == "MEASURED"
    assert "M09" in rules[carry]["source"] and "G07" in rules[carry]["source"]
    assert heroes.EXTRA_ATTACK_SKILLS[("wayne", "skill_1")]["measured_levels"] == (3, 4)


def test_the_extra_attack_carries_a_sonya_row_on_every_turn(monkeypatch, e):
    """2026-10-11: Sonya's row is the PET-FED pile (heroes.PET_FED_DAMAGE_ROWS), a factor of its own on the class's whole
    event; the extra attack carries it (ASSUMED: no battle has Sonya beside an extra attack) beside the kill-dash members
    of the extra-damage pile (S2 on its turns).  No pile base declared: p = 0, the upper bound x(1 + 0.16)."""
    burst, inc = xd.stepped(monkeypatch)
    son = xd.turns_of(burst, inc, xd.run_dealer((xd.joiner("Sonya", 4),)))
    burst.clear()
    inc.clear()
    res = xd.run_dealer((xd.joiner("Sonya", 4), xd.joiner("Wayne", 4)))
    both = xd.turns_of(burst, inc, res)
    f = 1 + Fraction(e.sonya4)                                         # the pet-fed factor at p = 0
    base = son[1][0] / f                                               # the normal event without it
    x = Fraction(e.wayne4)
    for k, (extra, credit) in _diff(both, son).items():
        assert credit == 0
        if k % 4:
            assert extra == 0
            continue
        assert extra == x * (son[k][0] - son[k][1])                    # X x the turn's normal attack, factors included
        pile = Fraction(1.0 + e.e2) if k % 3 == 0 else Fraction(1)     # S2's kill dash on its turns
        assert extra == x * base * pile * f
    rules = res.provenance.rules
    assert rules["the pet-fed factor rides on an extra attack (a factor on the class's damage)"]["status"] == "ASSUMED"


def test_the_troop_layer_extra_attack_carries_the_pile(monkeypatch, e):
    """The R4 per-attack-event path (`_troop_inc`, a T12 level on the dealer): the extra attack is X x the turn's
    normal attack, the extra-damage pile included -- on turn 12 (S2 + S3 + Wayne) too."""
    burst, inc = xd.stepped(monkeypatch)

    def run(extra=()):
        kit = {"hero_channels": heroes.SideSpec(role="rally", entries=(xd.aisling((None, 1, 4), (2, 3)),) + tuple(extra)),
               "t12_levels": {"starfire": 1}}
        return simulate([xd.unit("Marksman")], [xd.unit("Infantry", count=xd.TARGET_COUNT)], kit, None,
                        Options(directions=("att",)))
    base = run()
    assert base.provenance.rules.get("T12 Marksman damage-dealt increases (Meridian Phalanx, Starfire) add in the one "
                                     "damage-dealt pile")                  # the layer is on: the dynamic path
    b0 = xd.turns_of(burst, inc, base)
    burst.clear()
    inc.clear()
    w = xd.turns_of(burst, inc, run((xd.joiner("Wayne", 4),)))
    x = Fraction(e.wayne4)
    for k in w:
        assert w[k][1] == b0[k][1]
        assert w[k][0] - b0[k][0] == (x * (b0[k][0] - b0[k][1]) if k % 4 == 0 else 0)
    assert b0[12][1] and w[12][0] - b0[12][0] == x * (b0[12][0] - b0[12][1])   # the S2 / S3 / Wayne turn


def test_two_wayne_copies_add_fully_in_the_engine_assumed(monkeypatch, e):
    """The engine's CURRENT reading of two copies: each launches its extra attack at its own level, so two EQUAL-level
    copies add twice one -- ASSUMED.  Measured: the second copy adds 0.749 (M08) / 0.725 (8C, 2026-10-17, B00026
    against B00025 and S0) of the first, three copies 2.96 x one (8E, B00049, 2026-10-19); the one reading that fits
    all five battles is additive BY LEVEL with the copies at L4 / L3 / L5 (two levels never read from a skill page):
    OPEN, NOT fitted."""
    burst, inc = xd.stepped(monkeypatch)
    base = xd.turns_of(burst, inc, xd.run_dealer())
    burst.clear()
    inc.clear()
    one = xd.turns_of(burst, inc, xd.run_dealer((xd.joiner("Wayne", 4),)))
    burst.clear()
    inc.clear()
    res = xd.run_dealer((xd.joiner("Wayne", 4), xd.joiner("Wayne", 4)))
    two = xd.turns_of(burst, inc, res)
    for k in two:
        assert two[k][1] == base[k][1]
        assert two[k][0] - base[k][0] == 2 * (one[k][0] - base[k][0])  # additive, exactly
    rules = res.provenance.rules
    key = next(k for k in rules if k.startswith("attacker Wayne skill_1: its 2 copies each launch their extra attack"))
    assert rules[key]["status"] == "ASSUMED"
    assert rules[key]["source"].startswith("Wayne copies: additive BY LEVEL (the engine's rule, unchanged), OPEN")
    assert "0.725 of the first on 8C" in rules[key]["source"] and "0.749 on M08" in rules[key]["source"]
    assert "B00026" in rules[key]["source"] and "B00049" in rules[key]["source"]
    assert "never fitted" in rules[key]["source"] and "CONTRADICTED" not in rules[key]["source"]
    # the 8C share from the three clocks the evidence quotes (S0 231, one Wayne 197, two 178): 1.725 x one copy
    assert (231 / 178 - 1) / (231 / 197 - 1) == pytest.approx(1.725, abs=5e-4)
    # the copies are not one shared status (the timed-skill rule of _rules_static skips an extra attack)
    assert not any(k.lower().startswith("attacker wayne skill_1") and "share ONE status" in k for k in rules)


# =========================================================================== (b) M01-M11
def _run(row, opts, edit=None, dealer="def"):
    """(Result, {turn: the dealer's packets}) of one run, every turn stepped (test_lab_engine_extra_damage._replay's
    spy); `edit(b)` may change the built battle first (a reading printed, never the default)."""
    burst = {}
    orig_cp = eng._Direction._channel_packets

    def spy_cp(self, target, struck_cls, redirect, parts, mult):
        v = orig_cp(self, target, struck_cls, redirect, parts, mult)
        if self.X.name == dealer:
            burst.setdefault(self.chan.turn, v)
        return v
    eng._Direction._channel_packets = spy_cp
    try:
        b = adapters.battle_from_corpus(row, channels=True)
        if edit is not None:
            edit(b)
        res = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], opts)
    finally:
        eng._Direction._channel_packets = orig_cp
    return res, burst


def _full(res, burst):
    """The S3 credit per FULL firing (the firings before the attacker's wipe), averaged."""
    end = res.wipe_turn["att"] or res.turns
    full = [v for t, v in sorted(burst.items()) if v and t < end]
    return sum(full, Fraction(0)) / len(full), full


def _observed(row):
    """(turns, Aisling S3 firings, Aisling S3 kills) of a report."""
    s3 = next(h for h in row["defender"]["heroes"] if h["hero"] == "Aisling" and h["slot"] == "Skill 3")
    return row["outcome"]["turns"], s3["triggers"], s3["kills"]


@pytest.fixture(scope="module")
def more():
    """{"M01": SimpleNamespace(row, both, one, burst, full)}: the default run (both directions, as fought) and the
    shield-free diagnostic -- the defender's side dealing only -- with the S3 credit per full firing."""
    out = {}
    for row in xd._rows(FOLDER, "M[01][0-9]_*.json"):
        both, _b = _run(row, Options())
        one, burst = _run(row, Options(directions=("def",)))
        mean, full = _full(one, burst)
        out[row["id"][:3]] = SimpleNamespace(row=row, both=both, one=one, burst=mean, full=full)
    return out


def _ratios(more):
    """{key: (engine clock, engine burst, observed clock, observed burst)} against M04."""
    t0 = more["M04"].one.wipe_turn["att"]
    T0, F0, K0 = _observed(more["M04"].row)
    out = {}
    for k, m in more.items():
        T, F, K = _observed(m.row)
        out[k] = (t0 / m.one.wipe_turn["att"], float(m.burst / more["M04"].burst), T0 / T, (K / F) / (K0 / F0))
    return out


def test_the_m_rows_abstain_on_the_gatot_shield_and_the_observed_ratios_are_the_briefs(more):
    assert sorted(more) == KEYS
    for k, m in more.items():
        assert m.row["outcome"]["winner"] == "defender", k
        assert m.both.winner == "uncertain" and m.both.abstain["flag"] == "gatot_shield_mechanism_unknown", k
        assert m.one.wipe_turn["att"] is not None, k
    r = _ratios(more)
    for k, (oc, ob) in OBS.items():
        assert r[k][2] == pytest.approx(oc, abs=5e-5) and r[k][3] == pytest.approx(ob, abs=5e-5), k


def test_the_m_burst_ratios_hendrik_rufus_wayne(more):
    """ASSERTED: M02 (Hendrik's divisor), M11 (two Rufus), M10 (Rufus beside Wayne), M09 / M08 (Wayne leaves the burst
    alone) -- the engine's reading exactly, and the observed within 1 %."""
    r = _ratios(more)
    hen = -xd.value("Hendrik", SkillSource.SKILL_1, 4, side="Foe", receiver="Infantry", attribute="Defense")
    rufus = xd.value("Rufus", SkillSource.SKILL_1, 5, attribute="Attack")
    want = {"M02": 1 + hen, "M11": 1 + 2 * rufus, "M10": 1 + rufus, "M09": 1.0, "M08": 1.0}
    assert [round(v, 9) for v in want.values()] == [1.20, 1.50, 1.25, 1.00, 1.00]
    for k, w in want.items():
        assert r[k][1] == pytest.approx(w, rel=1e-9), k                # the engine's reading
        assert r[k][1] == pytest.approx(r[k][3], rel=0.01), k          # ... within 1 % of the observed
    assert more["M09"].burst == more["M04"].burst == more["M08"].burst  # Wayne: no burst of its own, exactly
    for k in ("M02", "M08", "M09", "M10", "M11"):
        assert len(set(more[k].full)) == 1, k                           # every full firing equal


def test_mia_s1_is_a_target_curse_that_reaches_the_burst(more):
    """Mia S1 L3 ("all troops' attack a 50 % chance of cursing the target, increasing their damage taken by 30 %") read by
    its text (2026-10-10, heroes.TARGET_CURSES): on the seed-0 run every full Aisling S3 firing is M04's credit (x Gwen's
    x1.20 in M06) or that x (1 + 0.30) -- the curse reaches the burst, where the army guardrail's reading (4fcce0d) gave
    x1.000 / Gwen alone.  Labels: the form MEASURED (M06 / M07); the cross-class coverage SUPPORTED (8A 2026-10-17: the
    defender attacks with two classes, so the Marksmen are covered on 3 turns in 4); the attack order inside a turn
    ASSUMED; the face value ASSUMED (the 9 October x1.18 fits neither coverage: OPEN, not fitted); the extra attack
    carries the turn's curse (ASSUMED).  Mean and band over CRN seeds: test_lab_engine_mia_curse.py."""
    r = _ratios(more)
    gwen = xd.value("Gwen", SkillSource.SKILL_1, 4, side="Foe", receiver="Infantry", attribute="Damage Taken")
    mia = xd.value("Mia", SkillSource.SKILL_1, 3, side="Foe", receiver="Target", attribute="Damage Taken")
    p = next(r_.probability for r_ in load_skill_book().for_hero("Mia") if r_.source == SkillSource.SKILL_1)
    assert (p, round(mia, 12)) == (0.5, 0.30)
    c = Fraction(1.0 + mia)
    b04 = more["M04"].burst
    assert set(more["M07"].full) == {b04, b04 * c}                     # Wayne leaves the burst alone; Mia does not
    plain6 = min(more["M06"].full)
    assert set(more["M06"].full) == {plain6, plain6 * c}
    assert float(plain6 / b04) == pytest.approx(1 + gwen, rel=1e-12)    # Gwen x Mia: the product on the cursed firings
    for k in ("M06", "M07"):
        assert 1.0 < r[k][1] / (1 + gwen if k == "M06" else 1.0) < 1.0 + mia
    rules = more["M07"].one.provenance.rules
    assert rules["defender Mia skill_1: chance rolled per attacking class (the army engine's reading), CRN-seeded"][
        "status"] == "ADOPTED"
    form = next(k for k in rules if k.startswith("defender Mia skill_1: a TARGET CURSE"))
    assert rules[form]["status"] == "MEASURED"
    cov = next(k for k in rules if k.startswith("defender Mia skill_1: a rolled curse curses the struck class for the "
                                                "rest of the turn"))
    assert rules[cov]["status"] == "SUPPORTED" and "8A" in rules[cov]["source"]
    order = next(k for k in rules if k.startswith("the attacks inside a turn go Infantry -> Lancer -> Marksman"))
    assert rules[order]["status"] == "ASSUMED"
    face = next(k for k in rules if k.startswith("defender Mia skill_1: the chance arithmetic at face value"))
    assert rules[face]["status"] == "ASSUMED"
    assert rules[face]["source"] == heroes.CHANCE_FACE_VALUE_OPEN[("mia", "skill_1")]
    label = [k for k in rules if k.startswith("defender joiner Mia skill_1 L3:")]
    assert label and all("target curse (per attack)" in k and rules[k]["status"] == "SUPPORTED" for k in label)
    reroll = rules["an extra attack does not re-roll a per-attack chance skill: it carries the class's roll of the "
                   "turn (the channel factor, a target curse)"]
    assert reroll["status"] == "ASSUMED" and "M07" in reroll["source"]
    cross = 1 + (1 - (1 - p) ** 2) * mia                               # the Marksmen behind the Infantry: x1.225
    print(f"\nMia S1 L3, the engine (seed 0): burst M06 x{r['M06'][1]:.4f} (observed x{r['M06'][3]:.4f}; expectation "
          f"x{(1 + gwen) * cross:.4f}), M07 x{r['M07'][1]:.4f} (observed x{r['M07'][3]:.4f}; expectation "
          f"x{cross:.4f}; the own-class branch x{1 + p * mia:.4f})")
    print(f"  clock M06 x{r['M06'][0]:.4f} (observed x{r['M06'][2]:.4f}), M07 x{r['M07'][0]:.4f} (observed "
          f"x{r['M07'][2]:.4f}; Wayne x Mia independent 1.4255-1.4383; the engine's extra attack does not re-roll)")


def test_the_m_rows_clock_and_burst_printed(more):
    """Every row: the engine's shield-free wipe and S3 credit per full firing, the ratios to M04 next to the observed.
    The engine has no Gatot shield: every damage multiplier's clock ratio sits at its burst ratio, where the observed
    clock runs ~1.5 % ahead per x1.2 (STRUCTURAL, OPEN, test T9d)."""
    r = _ratios(more)
    print(f"\nMore_Joiner_Tests M01-M11 (engine shield-free, the defender's side dealing; observed = the report):")
    print(f"  {'':4s}{'joiners':42s}{'turns':>6s}{'S3/firing':>11s}   clock eng / obs     burst eng / obs")
    for k in KEYS:
        m = more[k]
        print(f"  {k}  {LABEL[k]:42s}{m.one.wipe_turn['att']:5d}{float(m.burst):11.4f}   x{r[k][0]:.4f} / "
              f"x{r[k][2]:.4f}   x{r[k][1]:.4f} / x{r[k][3]:.4f}")
    ex1, ex2 = r["M09"][0] - 1, r["M08"][0] - 1
    print(f"  two Wayne copies: the engine's clock gain (M08 - 1) / (M09 - 1) = {ex2 / ex1:.3f} (copies ADD: ASSUMED); "
          f"observed {(r['M08'][2] - 1) / (r['M09'][2] - 1):.3f}")
    assert all(r[k][0] > 1 for k in KEYS if k != "M04")                 # every joiner speeds the clock up
    assert r["M09"][0] < r["M08"][0]


def test_m05_without_the_attacker_gatot_printed(more):
    """M05: the attacker without Gatot (panel Infantry Attack 491.0 -> 189.1 %, Defense 491.7 -> 189.7 %; no Golden
    Guard +12 %, no Royal Legion -10 %, no shield).  The engine reads the panel only: Gatot is a FROZEN kit whose
    Golden Guard and Royal Legion are absorbed in the measured cells (heroes.FROZEN_CAPTAINS), so its burst ratio is
    the Defense ratio (1 + 4.917) / (1 + 1.897) = x2.0425 against the observed x2.4903 (x2.5163 with the two rows
    dropped), and with no shield its clock ratio sits at its burst ratio, against the observed clock x2.7169."""
    r = _ratios(more)
    print(f"\nM05 (no attacker Gatot): engine burst x{r['M05'][1]:.4f} / observed x{r['M05'][3]:.4f}; engine clock "
          f"x{r['M05'][0]:.4f} / observed x{r['M05'][2]:.4f} (engine clock / burst {r['M05'][0] / r['M05'][1]:.4f}, "
          f"observed {r['M05'][2] / r['M05'][3]:.4f})")
    assert r["M05"][1] > 2


def test_m01_sonya_and_m03_dominic_under_each_reading_printed(monkeypatch, more):
    """NOT asserted: M01 (Sonya L4 alone, 2026-10-09) under the engine's reading since 2026-10-11 -- the PET-FED pile
    (heroes.PET_FED_DAMAGE_ROWS) at the 9 October pile base p = 0.075 (GAME_RULES s.6v: one pile base per day; what p is
    stays OPEN since 2026-10-17), and at p unknown (the default run: p = 0, the upper bound) -- beside the two REJECTED
    readings (A: the damage-dealt pile; B: the extra-damage pile, this engine 3791ac4 .. 2026-10-10); information only:
    the M-series attacker carries Gatot L2's shield (a flat absorb once per turn, not modelled).  M03 has a fourth
    defender Infantry (the C pooling gives the Marksmen sqrt(14 / 13) = x1.038).  Printed: the engine under each
    reading."""
    r = _ratios(more)
    b04 = more["M04"].burst

    def run_of(key, edit=None):
        res, burst = _run(more[key].row, Options(directions=("def",)), edit)
        return res, float(_full(res, burst)[0] / b04)

    def burst_of(key, edit=None):
        return run_of(key, edit)[1]

    def thirteen(b):
        for u in b["def_army"]:
            if u["cls"] == "Infantry":
                u["count"] = 3                                         # the fixed three-Infantry set-up

    def pet(p):
        def edit(b):
            spec = b["def_kit"]["hero_channels"]
            b["def_kit"]["hero_channels"] = replace(spec, pet_component={"Marksman": p})
        return edit

    dom_13 = burst_of("M03", thirteen)
    p09 = Fraction(3, 40)          # Mr Garvey's Marksman pile base on 2026-10-09 (measured input, GAME_RULES s.6v)
    res09, son09 = run_of("M01", pet(p09))
    clock09 = more["M04"].one.wipe_turn["att"] / res09.wipe_turn["att"]
    with monkeypatch.context() as mp:                                  # reading B (rejected): the extra-damage pile
        mp.setitem(heroes.EXTRA_DAMAGE_ROWS, ("sonya", "skill_1"), ("ASSUMED", "reading B (REJECTED), printed only"))
        mp.delitem(heroes.PET_FED_DAMAGE_ROWS, ("sonya", "skill_1"))
        sonya_b = burst_of("M01")
    with monkeypatch.context() as mp:                                  # reading A (rejected): the damage-dealt pile
        mp.delitem(heroes.PET_FED_DAMAGE_ROWS, ("sonya", "skill_1"))
        sonya_a = burst_of("M01")
    with monkeypatch.context() as mp:
        mp.delitem(heroes.RETAGGED_BOTH, ("dominic", "skill_1"))
        dom_normal, dom_normal_13 = burst_of("M03"), burst_of("M03", thirteen)
    print(f"\nM01 Sonya L4 burst (observed x{r['M01'][3]:.4f}): engine, the pet-fed pile at p = 0.075 x{son09:.4f}, at p "
          f"unknown (the upper bound) x{r['M01'][1]:.4f}; rejected readings: A (damage-dealt pile) x{sonya_a:.4f}, B "
          f"(extra-damage pile) x{sonya_b:.4f}")
    print(f"  clock: engine at p = 0.075 x{clock09:.4f}, at p unknown x{r['M01'][0]:.4f} / observed x{r['M01'][2]:.4f} "
          f"(the attacker's Gatot shield: not modelled)")
    print(f"M03 Dominic L5 burst (observed x{r['M03'][3]:.4f}): engine as coded (both channels, ADOPTED; 14 troops) "
          f"x{r['M03'][1]:.4f}; both channels, 13 troops x{dom_13:.4f}; normal-only, 14 troops x{dom_normal:.4f}; "
          f"normal-only, 13 troops x{dom_normal_13:.4f}; the 14th troop's C factor {r['M03'][1] / dom_13:.4f} "
          f"(sqrt(14 / 13) = {math.sqrt(14 / 13):.4f})")
    print(f"  clock: engine x{r['M03'][0]:.4f} / observed x{r['M03'][2]:.4f}")
    assert ("sonya", "skill_1") in heroes.PET_FED_DAMAGE_ROWS and ("sonya", "skill_1") not in heroes.EXTRA_DAMAGE_ROWS
    assert ("dominic", "skill_1") in heroes.RETAGGED_BOTH
    # the default run (no pile base declared) is the upper bound x(1 + 0.16), flagged; p = 0.075 reads less
    assert r["M01"][1] > son09 > 1.0
    assert any(f.startswith("pile base unknown: Sonya S1 upper bound x(1 + 0.16); unvalidated")
               for f in more["M01"].one.provenance.flags)
