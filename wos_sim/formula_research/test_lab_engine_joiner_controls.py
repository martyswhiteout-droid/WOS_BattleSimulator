"""Stage 8R -- the owner's joiner controls of 2026-10-10 through lab_engine (design v2.8, 2026-10-11;
ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md rows 9, 10, 13 and 15-18; GAME_RULES s.6v, the blocks dated 2026-10-10).

The instrument is Test E's (wos_sim/data/experiments/TestE_Hendrik_2026-10-10/): attacker Colonel Mueller, 5,000 T1
Infantry WITHOUT Gatot (no shield on the dying side, so the engine's shield-free clock is the right observable);
defender Mr Garvey, Gatot 5/5/5 + Aisling 1/1/4, 3 FC T1 Infantry and 10 T5 Marksmen that make every kill.  E02 is the
baseline (249 turns, Aisling S3 83 firings / 236 kills); E03 adds Hendrik L4 (207 / 69 / 236: clock = burst = x1.2029).
The controls C01-C06 are wos_sim/data/experiments/Joiner_Controls_2026-10-10/ (cfe4dcf; Type-2 records, never in the
corpus; C01-C03 carry the E02 panel on the owner's statement, C06 its own panel with the widget's x1.05).

  * Sonya S1 "increasing Damage by 4/8/12/16/20 %" is the PET-FED pile (heroes.PET_FED_DAMAGE_ROWS): her points add to a
    per-class pile that holds a base p, the class's damage x (1 + p + x) / (1 + p).  One p per day explains every Sonya
    clock: 0.075 on 2026-10-09 (G06, M01), about 0.60 on 2026-10-10 (C01-C03, C06).  SUPPORTED.  What p IS: OPEN -- read
    on 2026-10-10 / 11 as one component of the captain's pet Lethality bonus (hence the names), reopened 2026-10-17 (the
    10 -> 17 October step of the same +53 Marksman Lethality points moved the standard battle exactly as the stat panel
    predicts; the 9 -> 10 October jump has a cause the panel does not show).  Her credited burst runs ~4 % under her
    clock (C01 1.084 against 1.122): OPEN, printed, never fitted.  Readings A (the damage-dealt pile) and B (the
    extra-damage pile, this engine until 2026-10-10) are REJECTED.
  * A captain's widget is a factor on the WHOLE stat (C06: every defender Lethality row = the E02 row x 1.05, the widget
    shown as a Special Bonus), diluting nothing: the engine's widget rows (SkillSource.WIDGET, the special pile) on a
    panel that is NOT final give exactly what the panel shows.

  (a) synthetic, exact under Fractions (the dealer of test_lab_engine_extra_damage.py: one Aisling-led T1 Marksman, S2 +30
      % every 3 turns and S3 32 %, against a long T1 Infantry line): Sonya's factor on the normal hit AND the S3 credit,
      outside the extra-damage pile; p unknown = the upper bound, flagged; a captain's row = a joiner's, two rows add;
      the troop layer's per-event path;
  (b) the widget: a Lethality widget on a side whose panel is not final = the panel that carries it (normal hits and
      bursts, exactly), x(1 + w), and a hero Lethality row beside it multiplies (no dilution);
  (c) C01-C06 replayed from the folder's own JSON files (build_corpus.parse_v2_file, as the G / M / E rows; skipped
      without the folder) with the E03 control: the engine's clock ratios to E02 within 0.5 % of the observed with
      p = 0.60 on the Marksmen (the Infantry's p is not declared: their share carries the upper bound, flagged); the
      burst ratios are the engine's reading exactly and are PRINTED beside the observed, not fitted; C06's Sonya S2 /
      S3 (Lancer-tied, no Lancers deployed) count 0 as the report does (register row 22);
  (c2) class-tied skills, synthetic: a Lancer-tied cadence skill (Sonya S3) on a 5-0-5 side counts 0 and deals nothing,
      with one Lancer it counts floor(turns / 5); a turn-cadenced buff without a packet (Gordon S2) is not tied and
      still counts floor(turns / 3), a Lancer strike counter (Gordon S1) counts 0 -- as the recorded reports read;
  (d) the 9 October Sonya battles G06 / M01 with p = 0.075: information only (their attacker carries Gatot L2, whose
      shield -- a flat absorb once per turn, its size law OPEN -- the engine does not model).
Not wired: nothing here reaches the app.
"""
from __future__ import annotations

import copy
from dataclasses import replace
from fractions import Fraction
from types import SimpleNamespace

import pytest

from wos_sim import pvp_turn_engine as pte
from wos_sim.formula_research import test_lab_engine_extra_damage as xd
from wos_sim.formula_research import test_lab_engine_more_joiners as mj
from wos_sim.formula_research.lab_engine import Options, heroes, simulate
from wos_sim.loader import load_skill_book
from wos_sim.models import CombatContext, SkillSource, TroopType

#: the pile base p of Mr Garvey's Marksmen, one per day (GAME_RULES s.6v, the 2026-10-10 blocks: Sonya adds her points
#: into a pile that held 0.075 on 2026-10-09 -- G06 L5 and M01 L4 -- and about 0.60 on 2026-10-10 -- C01-C03, C06; the
#: growth was read as the +53.2 Marksman Lethality points of the pet upgrade, an identity REOPENED 2026-10-17): measured
#: INPUTS of these tests, declared on the side (heroes.SideSpec.pet_component); the engine's code holds no value of p
PET = {"2026-10-09": Fraction(3, 40), "2026-10-10": Fraction(3, 5)}

TESTE = "TestE_Hendrik_2026-10-10"
CONTROLS = "Joiner_Controls_2026-10-10"
#: (turns, Aisling S3 firings, Aisling S3 kills) of each control as the 2026-10-11 brief states them (GAME_RULES s.6v,
#: the blocks dated 2026-10-10) -- checked against the folder's records
OBSERVED = {"C01": (222, 74, 228), "C02": (185, 61, 227), "C03": (226, 75, 232), "C04": (207, 69, 236),
            "C05": (166, 55, 238), "C06": (141, 47, 227)}
#: the defender's heroes each record adds to E02 (C06: Sonya L5 as Mr Garvey's Lancer captain with no Lancers deployed,
#: her S2 / S3 recorded with 0 triggers and no level, and her garrison widget "Defender Troops' Lethality +5.00 %" shown
#: as a Special Bonus, every Lethality row of the panel = the E02 row x 1.05: the panel carries it, `widgets_in_panel`
#: as the corpus side spec sets it -- the catalog's widget row is the full +15 %, not the owner's +5 %)
LABEL = {"E03": "Hendrik L4 (A A Ron)", "C01": "Sonya L5 (A A Ron)", "C02": "Sonya L5 + Hendrik L4",
         "C03": "Sonya L4 (TaMouThee)", "C04": "Gwen L4 (A A Ron)", "C05": "Gwen L4 + Blanchette L5",
         "C06": "C05 + Sonya L5 captain + widget +5 %"}
KEYS = ["E03"] + sorted(OBSERVED)
#: the observed ratios to E02 the brief states (clock, burst per firing), checked against OBSERVED
BRIEF = {"C01": (1.122, 1.084), "C02": (1.346, 1.309), "C03": (1.102, 1.088), "C04": (1.203, 1.203),
         "C05": (1.500, 1.522), "C06": (1.766, 1.699)}
#: the brief's acceptance: the engine's clock ratio within 0.5 % of the observed one
CLOCK_TOLERANCE = 0.005


@pytest.fixture
def v():
    """The values the tests read off the skill texts (heroes.level_row; no constant of their own)."""
    return SimpleNamespace(
        sonya5=xd.value("Sonya", SkillSource.SKILL_1, 5),            # +20 % "Damage" (L5)
        sonya4=xd.value("Sonya", SkillSource.SKILL_1, 4),            # +16 % (L4)
        e2=xd.value("Aisling", SkillSource.SKILL_2, 1),              # +30 % (L1)
        e3=xd.value("Aisling", SkillSource.SKILL_3, 4),              # 32 % (L4)
        gwen4=xd.value("Gwen", SkillSource.SKILL_1, 4, side="Foe", receiver="Infantry", attribute="Damage Taken"),
        hendrik4=-xd.value("Hendrik", SkillSource.SKILL_1, 4, side="Foe", receiver="Infantry", attribute="Defense"),
        blanchette5=xd.value("Blanchette", SkillSource.SKILL_1, 5, attribute="Lethality"),
    )


def pet_factor(p, *rows):
    """(1 + p + the rows) / (1 + p), the rows as the engine adds them (exact Fractions of the catalog's floats)."""
    return (1 + p + sum((Fraction(r) for r in rows), Fraction(0))) / (1 + p)


def captain(hero, cls, slots, level=5):
    levels = [None, None, None]
    for s in slots:
        levels[s - 1] = level
    return heroes.HeroEntry(hero, "captain", cls, tuple(levels), tuple(slots))


def run(extra=(), pet=None, role="rally", widgets_in_panel=True, dealer=None, t12=None):
    """One synthetic run of the Aisling-led Marksman (S2 / S3, levels 1 / 4) on the long T1 Infantry line."""
    spec = heroes.SideSpec(role=role, entries=(xd.aisling((None, 1, 4), (2, 3)),) + tuple(extra),
                           widgets_in_panel=widgets_in_panel, pet_component=pet)
    kit = {"hero_channels": spec}
    if t12:
        kit["t12_levels"] = t12
    return simulate([dealer or xd.unit("Marksman")], [xd.unit("Infantry", count=xd.TARGET_COUNT)], kit, None,
                    Options(directions=("att",)))


# =========================================================================== (a) the pet-fed pile, synthetic
def test_sonya_s1_is_the_pet_fed_pile_on_the_normal_hit_and_the_burst(monkeypatch, v):
    """With the pile base declared, a Sonya L5 joiner moves every turn -- the normal hit and Aisling S3's credit alike
    -- by (1 + p + 0.20) / (1 + p), exactly: x1.125 at p = 0.60 (2026-10-10), x1.186 at p = 0.075 (2026-10-09).  On S2's
    turns the same factor: Sonya multiplies the extra-damage pile, she is not in it (reading B gave the credit (1 + 0.30 +
    0.20) / 1.30 = x1.154 on both days).  What p is: OPEN (since 2026-10-17 not shown to be a pet number)."""
    burst, inc = xd.stepped(monkeypatch)
    base = xd.turns_of(burst, inc, run())
    expected = {"2026-10-10": 1.125, "2026-10-09": 1.275 / 1.075}
    for day, p in PET.items():
        burst.clear()
        inc.clear()
        res = run((xd.joiner("Sonya", 5),), pet={"Marksman": p})
        son = xd.turns_of(burst, inc, res)
        f = pet_factor(p, v.sonya5)
        assert float(f) == pytest.approx(expected[day], rel=1e-12)
        for k in son:
            assert son[k][0] == base[k][0] * f                               # the turn's whole damage
            assert son[k][1] == base[k][1] * f                               # the Kills-row credit (the credit rule)
        k = 3                                                                # an S2 / S3 turn
        assert son[k][1] == Fraction(v.e3) * Fraction(1.0 + v.e2) * base[1][0] * f
        assert float(son[k][1] / base[k][1]) != pytest.approx((1 + v.e2 + v.sonya5) / (1 + v.e2), rel=1e-6)
        prov = res.provenance
        member = next(k_ for k_ in prov.rules if k_.startswith("attacker Sonya skill_1: in the PET-FED pile of the "
                                                               "Infantry/Lancer/Marksman"))
        assert prov.rules[member]["status"] == "SUPPORTED" and "register row 13" in prov.rules[member]["source"]
        declared = prov.rules[f"attacker Marksman: the pet-fed pile holds the declared base p = {float(p):g}"]
        assert declared["status"] == "SUPPORTED" and "identity OPEN" in declared["source"]
        clock = prov.rules["the pet-fed factor is on the class's normal hits (the clock)"]
        assert clock["status"] == "SUPPORTED" and "reopened 2026-10-17" in clock["source"]
        assert "REOPENED 2026-10-17" in heroes.PET_FED_DAMAGE_ROWS[("sonya", "skill_1")][1]
        lag = prov.rules["the pet-fed factor reaches the class's Kills-row bursts through the credit rule (a burst is its "
                         "% of the event's law damage)"]
        assert lag["status"] == "ASSUMED" and "OPEN, not fitted" in lag["source"]
        assert not any(f_.startswith("pile base unknown") for f_ in prov.flags)   # Marksmen only on this side
        assert not any("Sonya skill_1" in k_ and ("extra-damage pile:" in k_ or "damage-dealt increase" in k_)
                       for k_ in prov.rules)


def test_an_unknown_pet_component_is_read_at_p_0_the_upper_bound_and_flagged(monkeypatch, v):
    """No pile base for the class (none declared, or one for another class only): p = 0 -- Sonya at her full face
    value x(1 + 0.20), an UPPER bound -- ASSUMED, flagged "pile base unknown ... unvalidated"; no confident headline."""
    burst, inc = xd.stepped(monkeypatch)
    base = xd.turns_of(burst, inc, run())
    for pet in (None, {"Infantry": PET["2026-10-10"]}):
        burst.clear()
        inc.clear()
        res = run((xd.joiner("Sonya", 5),), pet=pet)
        son = xd.turns_of(burst, inc, res)
        f = 1 + Fraction(v.sonya5)
        for k in son:
            assert son[k] == (base[k][0] * f, base[k][1] * f)
        prov = res.provenance
        assert "pile base unknown: Sonya S1 upper bound x(1 + 0.2); unvalidated (attacker Marksman)" in prov.flags
        rule = prov.rules["attacker Marksman: pile base unknown -- p = 0, Sonya S1 at full face value (an UPPER "
                          "bound, x(1 + 0.2))"]
        assert rule["status"] == "ASSUMED" and "identity OPEN" in rule["source"]
        assert not prov.confident_headline_allowed


def test_a_captain_sonya_and_a_joiner_sonya_land_in_one_pile(monkeypatch, v):
    """C06 = C01 (Sonya as Mr Garvey's captain gave the 1.125 she gave as a joiner): one rule, no captain special case --
    a captain's S1 (in the Lancer slot, no Lancers) gives exactly the joiner's turns; both together ADD in the one pile,
    (1 + p + 2 x 0.20) / (1 + p)."""
    p = PET["2026-10-10"]
    burst, inc = xd.stepped(monkeypatch)
    base = xd.turns_of(burst, inc, run())
    burst.clear()
    inc.clear()
    joined = xd.turns_of(burst, inc, run((xd.joiner("Sonya", 5),), pet={"Marksman": p}))
    burst.clear()
    inc.clear()
    res = run((captain("Sonya", "Lancer", (1,)),), pet={"Marksman": p})
    led = xd.turns_of(burst, inc, res)
    assert led == joined
    burst.clear()
    inc.clear()
    both = xd.turns_of(burst, inc, run((captain("Sonya", "Lancer", (1,)), xd.joiner("Sonya", 5)), pet={"Marksman": p}))
    f2 = pet_factor(p, v.sonya5, v.sonya5)
    for k in both:
        assert both[k] == (base[k][0] * f2, base[k][1] * f2)
    rules = res.provenance.rules
    assert rules["a captain's and a joiner's pet-fed rows land in the same pile (one rule, no captain special case)"][
        "status"] == "MEASURED"


def test_the_troop_layer_path_carries_the_pet_fed_factor(monkeypatch, v):
    """The R4 per-attack-event path (`_troop_inc`, a T12 level on the dealer): the same factor on every turn, the normal
    hit and the credit exactly."""
    p = PET["2026-10-10"]
    burst, inc = xd.stepped(monkeypatch)
    t12 = {"starfire": 1}
    base_res = run(t12=t12)
    assert base_res.provenance.rules.get("T12 Marksman damage-dealt increases (Meridian Phalanx, Starfire) add in the one "
                                         "damage-dealt pile")                 # the layer is on: the dynamic path
    base = xd.turns_of(burst, inc, base_res)
    burst.clear()
    inc.clear()
    son = xd.turns_of(burst, inc, run((xd.joiner("Sonya", 5),), pet={"Marksman": p}, t12=t12))
    f = pet_factor(p, v.sonya5)
    for k in son:
        assert son[k] == (base[k][0] * f, base[k][1] * f)


# =========================================================================== (b) the widget
def _widget_value(hero, attribute):
    """The catalog's garrison widget row of `hero` on the Marksmen (the widget's catalog level)."""
    return next(r.amount for r in load_skill_book().for_hero(hero) if r.source == SkillSource.WIDGET
                and r.receiver.value == "Marksman" and r.attribute.value == attribute)


def test_a_lethality_widget_is_a_factor_on_the_whole_stat_exactly(monkeypatch, v):
    """Register row 15 (C06 2026-10-10): the panel shows every Lethality row = the E02 row x (1 + widget), the widget as a
    Special Bonus, and the battle delivered that factor, diluting nothing.  The engine: a captain's widget on a side whose
    panel is NOT final (widgets_in_panel False) is the special pile, its own factor on the panel (SkillSource.WIDGET) --
    the run equals, exactly, the run whose panel carries the widgets (Lethality x (1 + w); Aisling's Defense widget x
    (1 + d) beside it), on the normal hits and the bursts; x(1 + w) against no widget; a hero Lethality row (Blanchette L5,
    +25 %) beside it multiplies (x1.25), it does not add into one pile (x(1 + w + 0.25) / (1 + w))."""
    w = _widget_value("Sonya", "Lethality")                          # Sonya's garrison widget, Lethality
    d = _widget_value("Aisling", "Defense")                          # Aisling's garrison widget, Defense
    sonya = captain("Sonya", "Lancer", ())                           # a captain with no skill slot: her widget only
    burst, inc = xd.stepped(monkeypatch)

    def go(**kw):
        burst.clear()
        inc.clear()
        res = run(role="garrison", **kw)
        return xd.turns_of(burst, inc, res), res
    plain, _ = go()
    widget, res = go(extra=(sonya,), widgets_in_panel=False)
    panel, _ = go(extra=(sonya,), dealer=xd.unit("Marksman", D=1.0 + d, L=1.0 + w))
    assert widget == panel                                           # the widget = the panel that carries it, exactly
    for k in widget:
        assert float(widget[k][0] / plain[k][0]) == pytest.approx(1 + w, rel=1e-12)
        if plain[k][1]:
            assert float(widget[k][1] / plain[k][1]) == pytest.approx(1 + w, rel=1e-12)     # the burst too
    with_b, _ = go(extra=(sonya, xd.joiner("Blanchette", 5)), widgets_in_panel=False)
    for k in widget:
        ratio = float(with_b[k][0] / widget[k][0])
        assert ratio == pytest.approx(1 + v.blanchette5, rel=1e-12)
        assert ratio != pytest.approx((1 + w + v.blanchette5) / (1 + w), rel=1e-6)
    label = [k for k in res.provenance.rules if k.startswith("attacker captain Sonya widget L5: Friend Marksman Lethality")]
    assert label and all(res.provenance.rules[k]["status"] == "MEASURED" and "widget: special pile" in k for k in label)


# =========================================================================== (c) the C01-C06 replays
def _with_pet(p):
    def edit(b):
        spec = b["def_kit"]["hero_channels"]
        b["def_kit"]["hero_channels"] = replace(spec, pet_component={"Marksman": p})
    return edit


def _rows_by_key():
    """{"E02" | "E03" | "C01" ..: the row} from the two folders' own JSON files (skipped without a folder)."""
    rows = {r["id"][:3]: r for r in xd._rows(TESTE, "E0[23]_*.json")}
    rows.update({r["id"][:3]: r for r in xd._rows(CONTROLS, "C0[1-6]_*.json")})
    return rows


@pytest.fixture(scope="module")
def controls():
    """{"E02" | "E03" | "C01" ..: SimpleNamespace(row, both, one, burst, full)}: the default run (both directions) and the
    shield-free one-direction run (the defender's side dealing) with p = 0.60 declared on the Marksmen."""
    out = {}
    for key, row in _rows_by_key().items():
        both, _b = mj._run(row, Options(), _with_pet(PET["2026-10-10"]))
        one, burst = mj._run(row, Options(directions=("def",)), _with_pet(PET["2026-10-10"]))
        mean, full = mj._full(one, burst)
        out[key] = SimpleNamespace(row=row, both=both, one=one, burst=mean, full=full)
    return out


def _ratios(c):
    """{key: (engine clock, engine burst, observed clock, observed burst)} against E02."""
    t0, b0 = c["E02"].one.wipe_turn["att"], c["E02"].burst
    T0, F0, K0 = mj._observed(c["E02"].row)
    out = {}
    for k in KEYS:
        T, F, K = mj._observed(c[k].row)
        out[k] = (t0 / c[k].one.wipe_turn["att"], float(c[k].burst / b0), T0 / T, (K / F) / (K0 / F0))
    return out


def test_the_controls_abstain_on_the_gatot_shield_and_the_observed_ratios_are_the_briefs(controls):
    """Both directions: the attacker's naive race into the Gatot-led front abstains (the shield: a flat absorb once per
    turn, its size law OPEN -- design v2.8 and the 2026-10-17 tests 3A / 3B / 3C); the one-direction runs have every S3
    firing equal.  The observed ratios are the brief's to its three printed decimals."""
    assert mj._observed(controls["E02"].row) == (249, 83, 236) and mj._observed(controls["E03"].row) == (207, 69, 236)
    assert {k: mj._observed(controls[k].row) for k in OBSERVED} == OBSERVED          # the folder = the brief's numbers
    for k, c in controls.items():
        assert c.both.winner == "uncertain" and c.both.abstain["flag"] == "gatot_shield_mechanism_unknown", k
        assert c.one.wipe_turn["att"] is not None and len(set(c.full)) == 1, k
    r = _ratios(controls)
    for k, (clock, burst) in BRIEF.items():
        assert r[k][2] == pytest.approx(clock, abs=5e-4) and r[k][3] == pytest.approx(burst, abs=5e-4), k


def test_the_engine_bursts_are_its_reading(controls, v):
    """The S3 credit per full firing against E02: the engine's reading exactly (float rounding only) -- Hendrik's divisor,
    Gwen's own factor, Blanchette's hero Lethality pile, Sonya's pet-fed factor at p = 0.60 and the C06 panel's widget
    (the record's own Marksman Lethality row, 612.6 % against E02's 578.6 %: x1.05 to the panel's print), one product.
    The observed bursts are PRINTED beside them (test_the_c_rows_printed): never fitted."""
    r = _ratios(controls)
    son5, son4 = pet_factor(PET["2026-10-10"], v.sonya5), pet_factor(PET["2026-10-10"], v.sonya4)

    def marksman_l(key):
        return next(c["eff"]["L"] for c in controls[key].row["defender"]["classes"] if c["cls"] == "Marksman")
    widget = marksman_l("C06") / marksman_l("E02")
    assert widget == pytest.approx(1.05, abs=2e-4)                    # the widget's +5 % on the whole stat
    want = {"E03": 1 + v.hendrik4, "C01": float(son5), "C02": (1 + v.hendrik4) * float(son5), "C03": float(son4),
            "C04": 1 + v.gwen4, "C05": (1 + v.gwen4) * (1 + v.blanchette5),
            "C06": (1 + v.gwen4) * (1 + v.blanchette5) * float(son5) * widget}
    assert [round(want[k], 3) for k in sorted(want)] == [1.125, 1.35, 1.1, 1.2, 1.5, 1.772, 1.2]
    for k, x in want.items():
        assert r[k][1] == pytest.approx(x, rel=1e-9), k


def test_the_engine_clocks_come_within_half_a_percent_of_the_observed(controls):
    """The brief's acceptance: with p = 0.60 on the Marksmen the engine's clock ratio to E02 (its shield-free wipe turn;
    these battles have no Gatot on the attacker, so no shield on the dying side) is within 0.5 % of the observed one --
    1.122, 1.346, 1.102 (C01-C03), 1.203 (C04), 1.500 (C05), 1.766 (C06), and E03's 1.2029.  The defender's three
    Infantry carry no declared p: their share runs at Sonya's upper bound, flagged."""
    r = _ratios(controls)
    for k in KEYS:
        assert abs(r[k][0] / r[k][2] - 1) <= CLOCK_TOLERANCE, (k, r[k][0], r[k][2])
    for k in ("C01", "C02", "C03", "C06"):
        flags = controls[k].one.provenance.flags
        assert "pile base unknown: Sonya S1 upper bound x(1 + %g); unvalidated (defender Infantry)" % (
            0.16 if k == "C03" else 0.2) in flags, k
        assert not any(f.endswith("(defender Marksman)") for f in flags if f.startswith("pile base unknown")), k


def test_the_c_rows_printed(controls):
    """Engine against observed, clock and burst, every control; the burst-over-clock column shows Sonya's ~4 % lag
    (OPEN, never fitted) and none for the others."""
    r = _ratios(controls)
    print("\nJoiner controls 2026-10-10 against E02 (engine: shield-free, the defender dealing, p = 0.60 on the "
          "Marksmen; observed = the owner's report):")
    print(f"  {'':4s}{'joiners':40s}{'turns':>6s}   clock eng / obs           burst eng / obs     obs burst / clock")
    for k in KEYS:
        eng_clock, eng_burst, obs_clock, obs_burst = r[k]
        print(f"  {k}  {LABEL[k]:40s}{controls[k].one.wipe_turn['att']:5d}   x{eng_clock:.4f} / x{obs_clock:.4f} "
              f"({eng_clock / obs_clock - 1:+.2%})   x{eng_burst:.4f} / x{obs_burst:.4f}   {obs_burst / obs_clock:.3f}")
    print(f"  E02 engine wipe turn {controls['E02'].one.wipe_turn['att']} (observed 249)")
    assert all(r[k][0] > 1 for k in KEYS)


def test_c06_sonya_captains_in_the_lancer_slot_and_her_s2_s3_deal_nothing(controls):
    """C06's Sonya captain sits in the Lancer slot with no Lancers deployed: her S1 lands in the same pile as a joiner's
    (C01's factor inside C06's product, test_the_engine_bursts_are_its_reading); her Lancer-based S2 / S3 (recorded with 0
    triggers and no level: level 5, ASSUMED) deal nothing -- the replay without them gives the same wipe turn and the same
    burst, exactly."""
    row = controls["C06"].row
    trimmed = copy.deepcopy(row)
    trimmed["defender"]["heroes"] = [h for h in row["defender"]["heroes"]
                                     if not (h["hero"] == "Sonya" and h["slot"] in ("Skill 2", "Skill 3"))]
    res, burst = mj._run(trimmed, Options(directions=("def",)), _with_pet(PET["2026-10-10"]))
    assert res.wipe_turn == controls["C06"].one.wipe_turn
    assert mj._full(res, burst)[0] == controls["C06"].burst
    rules = controls["C06"].one.provenance.rules
    assert any(k.startswith("defender captain Sonya skill_1 L5:") and "pet-fed pile (FAMILY 7)" in k for k in rules)
    assert rules["defender captain Sonya skill_3: level not recorded, level 5 used (the catalog's rows)"]["status"] == \
        "ASSUMED"


def test_c06_sonya_s2_s3_show_no_trigger_with_no_lancers(controls):
    """The C06 report shows Sonya's S2 / S3 with 0 triggers (no Lancer troops fielded): class-tied skills need troops of
    that class (heroes.CLASS_TIED_MEASURED, register row 22) -- the engine counts none (it counted S3's 5-turn cadence 37
    times through the army engine's fallback to the captain's class slot until 2026-10-11).  MEASURED, both rows."""
    trig = controls["C06"].one.hero_triggers
    assert trig.get(("defender", "captain", "Sonya", "skill_2"), 0) == 0
    assert trig.get(("defender", "captain", "Sonya", "skill_3"), 0) == 0
    recorded = {h["slot"]: h["triggers"] for h in controls["C06"].row["defender"]["heroes"] if h["hero"] == "Sonya"}
    assert (recorded["Skill 2"], recorded["Skill 3"]) == (0, 0)                       # the report's zeros
    rules = controls["C06"].one.provenance.rules
    for slot in ("skill_2", "skill_3"):
        rule = rules[f"defender Sonya {slot}: tied to the Lancer (its own damage packet or its attack / strike counter) "
                     "and the side deploys no Lancer: it never triggers and is not counted"]
        assert rule["status"] == "MEASURED" and rule["source"].startswith("C06 2026-10-10"), slot


# =========================================================================== (c2) class-tied skills, synthetic
def _sides(lancers):
    """A 5-0-5 dealer side (five T1 Infantry, five T1 Marksmen) -- with one T1 Lancer when `lancers`."""
    army = [xd.unit("Infantry", count=5), xd.unit("Marksman", count=5)]
    return army + [xd.unit("Lancer", count=1)] if lancers else army


def _run_side(entries, lancers):
    """The dealer side (attacker) against a long T1 Infantry line, one direction, every turn stepped by the caller."""
    kit = {"hero_channels": heroes.SideSpec(role="rally", entries=tuple(entries))}
    return simulate(_sides(lancers), [xd.unit("Infantry", count=xd.TARGET_COUNT)], kit, None,
                    Options(directions=("att",)))


def test_a_lancer_tied_cadence_skill_needs_lancers(monkeypatch):
    """Sonya S3 ("Her Lancers deal 50..250 % damage every 5 turns", a Lancer damage packet on a 5-turn cadence) as the
    Lancer captain: on a 5-0-5 side (no Lancer) it counts 0 and deals nothing -- every turn equals, exactly, the same side
    with a captain who builds no skill; with one Lancer on the side it counts floor(turns / 5) and its packet lands.  The
    rule's label: MEASURED for Sonya S3 (C06)."""
    burst, inc = xd.stepped(monkeypatch)
    sonya3 = captain("Sonya", "Lancer", (3,))
    nobody = captain("Sonya", "Lancer", ())                       # the channel path, no skill built

    def go(entries, lancers):
        burst.clear()
        inc.clear()
        res = _run_side(entries, lancers)
        return res, {t: inc[("att", t)] for t in range(1, res.turns + 1)}
    tied, tied_inc = go((sonya3,), False)
    plain, plain_inc = go((nobody,), False)
    assert tied.hero_triggers.get(("attacker", "captain", "Sonya", "skill_3"), 0) == 0
    assert tied.turns == plain.turns and tied_inc == plain_inc                   # deals nothing, exactly
    rule = tied.provenance.rules["attacker Sonya skill_3: tied to the Lancer (its own damage packet or its attack / "
                                 "strike counter) and the side deploys no Lancer: it never triggers and is not counted"]
    assert rule["status"] == "MEASURED"
    with_lancer, lancer_inc = go((sonya3,), True)
    base, base_inc = go((nobody,), True)
    sk = pte._make_hero_skill("Sonya", SkillSource.SKILL_3, pte._hero_rows(load_skill_book(), "Sonya", SkillSource.SKILL_3,
                                                                          CombatContext.RALLY), "attacker", "captain",
                              TroopType.LANCER, 0)
    cadence = int(pte._skill_frequency(sk))                        # the catalog's cadence ("every 5 turns")
    assert sk.start_turn == cadence and heroes.tied_classes(sk) == [TroopType.LANCER]
    assert with_lancer.hero_triggers[("attacker", "captain", "Sonya", "skill_3")] == with_lancer.turns // cadence > 0
    assert lancer_inc[cadence] > base_inc[cadence] and lancer_inc[1] == base_inc[1]   # the packet lands on its turn
    assert not any(k.startswith("attacker Sonya skill_3: tied to the") for k in with_lancer.provenance.rules)


def test_a_turn_cadenced_buff_is_not_tied_and_a_strike_counter_is():
    """The reports delimit the rule.  Gordon S2 ("increasing Lancer's Damage Dealt ... for 1 turn, every 3 turns", no
    damage packet of its own) fires with no Lancers deployed in 15 reports (2 to 95 triggers): on the 5-0-5 side it still
    counts floor(turns / 3).  Gordon S1 ("Every 2 attacks, Lancers deal 20..100 % extra damage", a Lancer strike counter
    and packet) reads 0 in seven Gordon-led reports with no Lancers: here 0, labelled MEASURED."""
    res = _run_side((captain("Gordon", "Lancer", (1, 2)),), False)
    trig = res.hero_triggers
    assert trig.get(("attacker", "captain", "Gordon", "skill_1"), 0) == 0
    assert trig[("attacker", "captain", "Gordon", "skill_2")] == res.turns // 3 > 0
    rules = res.provenance.rules
    s1 = rules["attacker Gordon skill_1: tied to the Lancer (its own damage packet or its attack / strike counter) and "
               "the side deploys no Lancer: it never triggers and is not counted"]
    assert s1["status"] == "MEASURED" and "seven Gordon-led reports" in s1["source"]
    assert not any(k.startswith("attacker Gordon skill_2: tied to the") for k in rules)
    assert heroes.tied_classes(pte._make_hero_skill(
        "Gordon", SkillSource.SKILL_2, heroes.lab_rows("Gordon", "skill_2", pte._hero_rows(
            load_skill_book(), "Gordon", SkillSource.SKILL_2, CombatContext.RALLY))[0], "attacker", "captain",
        TroopType.LANCER, 0)) == []


# =========================================================================== (d) the 9 October Sonya battles
def test_the_9_october_sonya_battles_at_p_0_075_printed():
    """G06 (Sonya L5 + Hendrik L4, against G01) and M01 (Sonya L4 alone, against M04) with the 9 October pile base
    p = 0.075 (GAME_RULES s.6v): information only -- their attacker carries Gatot L2, whose shield (a flat absorb once
    per turn, its size law OPEN) the engine does not model, so the observed clocks run ~1.5 % ahead of any engine
    clock at x1.2.  The burst is (1 + 0.20 x [G06]) Hendrik x the pet-fed factor; observed G06 1.3695 / clock 1.441, M01
    1.1532 / clock 1.1488."""
    p = PET["2026-10-09"]
    out = {}
    for folder, pattern, base_key, key in (("Gwen_Joiners_2026-10-09", "G0[16]_*.json", "G01", "G06"),
                                            ("More_Joiner_Tests_2026-10-09", "M0[14]_*.json", "M04", "M01")):
        rows = {r["id"][:3]: r for r in xd._rows(folder, pattern)}
        runs = {}
        for k in (base_key, key):
            res, burst = mj._run(rows[k], Options(directions=("def",)), _with_pet(p))
            runs[k] = (res, mj._full(res, burst)[0])
        T0, F0, K0 = mj._observed(rows[base_key])
        T, F, K = mj._observed(rows[key])
        out[key] = (runs[base_key][0].wipe_turn["att"] / runs[key][0].wipe_turn["att"],
                    float(runs[key][1] / runs[base_key][1]), T0 / T, (K / F) / (K0 / F0))
    print("\nThe 9 October Sonya battles with p = 0.075 (information only; the attacker's Gatot shield not modelled):")
    for k, (ec, eb, oc, ob) in out.items():
        print(f"  {k}: clock engine x{ec:.4f} / observed x{oc:.4f}   burst engine x{eb:.4f} / observed x{ob:.4f}")
    assert out["G06"][1] > out["M01"][1] > 1.0
