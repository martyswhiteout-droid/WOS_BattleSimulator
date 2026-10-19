"""Stage 8R -- tiers above T10 carry the measured tier steps (2026-10-20; wos_sim/tier_steps.py, cells.py "ABOVE T10").

  (a) synthetic exact checks through the engine (one dealer, one target, one direction, the clock read at its sub-turn
      crossing `Result.t_cross`; troop skills off so no proc touches the clock; the same effective stats at every tier,
      as the adapters hold the base at T10):
        * a T11 Infantry DEALER finishes in 1 / 1.172 of the T10 dealer's turns, T12 in 1 / (1.172 x 1.183) (MEASURED,
          1C B00007-B00009);
        * a T11 / T12 Marksman VICTIM lasts x1.172 / x1.172 x 1.182 of the T10 one, a Lancer victim x1.179 / x1.179 x
          1.185 (SUPPORTED on pooling rule C);
        * a half tier (10.5) sits at the geometric mean of T10 and T11;
        * the provenance carries the step cells' statuses and, for SUPPORTED cells, the tier_steps.CONDITION flag;
        * "refuse" still raises and "t10_standin" still answers the T10 rung.
  (b) the adapters hold the base at T10 above the table (army_from_profile / real_army; the stack's note says so).
  (c) REPLAYS, printed only (they are Type 2 or rest on the shield-free one-direction diagnostic; nothing is asserted
      on the observed numbers): 1C-1 / 1C-2 / 1C-3 (B00007-B00009, the whale's single FC10 Infantry with Gatot against
      Colonel Mueller's 5,000 T1 Infantry; observed kills per turn 2.997 / 3.514 / 4.156) and 1G-1..3 (B00039-B00041, the
      whale's single Infantry against Mr Garvey's standard garrison; 122 / 144 / 169 turns), the engine's ratios beside
      the observed ones.  The absolute clocks may be off: the engine's one-direction run is known to miss absolute T10
      clocks (the G_w Infantry T10 cell is the stage-6 extrapolation 20.69; the H11 pair cell reads 16.66 at FC2).

Run:  PYTHONIOENCODING=utf-8 py -m pytest wos_sim/formula_research/test_lab_engine_tier_steps.py -q -s
"""
from __future__ import annotations

import math

import pytest

from wos_sim import tier_steps
from wos_sim.formula_research import test_lab_engine_extra_damage as xd
from wos_sim.formula_research.lab_engine import Options, adapters, cells, simulate
from wos_sim.formula_research.lab_engine.provenance import Provenance
from wos_sim.formula_research.stage4_common import base_stats

GAPS = "Lab tests for the eight open gaps"
ONE = {"A": 1.0, "D": 1.0, "L": 1.0, "H": 1.0}
#: the clocks below are read at the sub-turn crossing; the brief's tolerance
TOL = 0.002


def _clock(dealer, target, beyond="measured_steps") -> tuple:
    """(sub-turn crossing of the target's wipe, Result) of ONE dealer stack on ONE target, the attacker dealing, no cap,
    troop skills off (synthetic: no Fire Crystal proc, no T12 level), no kits."""
    res = simulate([dealer], [target], None, None,
                   Options(directions=("att",), until_wiped=True, troop_skills=False, beyond_table=beyond))
    return res.t_cross["def"], res


def _unit(cls, tier, count=1, **eff):
    return {"cls": cls, "tier": tier, "fc": 10, "count": count, "eff": {**ONE, **eff}}


# =========================================================================== (a) synthetic exact checks
def test_an_infantry_dealer_above_t10_finishes_by_the_measured_steps():
    target = _unit("Infantry", 1, H=50.0)                       # a long clock: whole-turn rounding is far below TOL
    t10, _ = _clock(_unit("Infantry", 10), target)
    t11, r11 = _clock(_unit("Infantry", 11), target)
    t12, r12 = _clock(_unit("Infantry", 12), target)
    print(f"\n  Infantry dealer: T10 {t10:.2f}, T11 {t11:.2f} (x{t10 / t11:.4f}), T12 {t12:.2f} (x{t10 / t12:.4f}) turns")
    assert t11 / t10 == pytest.approx(1 / 1.172, rel=TOL)
    assert t12 / t10 == pytest.approx(1 / (1.172 * 1.183), rel=TOL)
    for res, tier in ((r11, 11), (r12, 12)):
        cell = res.provenance.cells[f"G_w Infantry T{tier}"]
        assert cell["status"] == "measured_step" and cell["level"] == "measured"
        assert "MEASURED" in cell["source"] and "B00007" in cell["source"]
        assert res.provenance.cells["G_w Infantry T10"]["status"] == "extrapolated"   # the T10 cell, recorded as is
        assert not any("tier step SUPPORTED" in f for f in res.provenance.flags)      # every step cell MEASURED


@pytest.mark.parametrize("cls, s11, s12", [("Marksman", 1.172, 1.182), ("Lancer", 1.179, 1.185)])
def test_a_victim_above_t10_lasts_by_the_measured_steps(cls, s11, s12):
    dealer = _unit("Infantry", 10, A=0.05)
    t10, _ = _clock(dealer, _unit(cls, 10))
    t11, r11 = _clock(dealer, _unit(cls, 11))
    t12, r12 = _clock(dealer, _unit(cls, 12))
    print(f"\n  {cls} victim: T10 {t10:.2f}, T11 {t11:.2f} (x{t11 / t10:.4f}), T12 {t12:.2f} (x{t12 / t10:.4f}) turns")
    assert t11 / t10 == pytest.approx(s11, rel=TOL)
    assert t12 / t10 == pytest.approx(s11 * s12, rel=TOL)
    for res, tier in ((r11, 11), (r12, 12)):
        cell = res.provenance.cells[f"G_l {cls} T{tier}"]
        assert cell["status"] == "supported_step" and cell["level"] == "measured_model_conditional"
        assert "SUPPORTED" in cell["source"] and "alt" in cell["source"]
        assert any("tier step SUPPORTED" in f and tier_steps.CONDITION in f for f in res.provenance.flags)
        assert res.abstain is None                                                      # a flag, not an abstain


def test_an_infantry_victim_above_t10_is_supported_but_not_on_the_condition():
    dealer = _unit("Infantry", 10, A=0.05)
    t10, _ = _clock(dealer, _unit("Infantry", 10))
    t12, res = _clock(dealer, _unit("Infantry", 12))
    assert t12 / t10 == pytest.approx(1.180 * 1.174, rel=TOL)
    assert res.provenance.cells["G_l Infantry T12"]["status"] == "supported_step"
    assert not any(tier_steps.CONDITION in f for f in res.provenance.flags)
    assert any("not on tier_steps.CONDITION" in f for f in res.provenance.flags)


def test_a_half_tier_sits_at_the_geometric_mean():
    target = _unit("Infantry", 1, H=50.0)
    t10, _ = _clock(_unit("Infantry", 10), target)
    t11, _ = _clock(_unit("Infantry", 11), target)
    t105, _ = _clock(_unit("Infantry", 10.5), target)
    print(f"\n  Infantry dealer T10.5: {t105:.2f} turns against sqrt(T10 x T11) {math.sqrt(t10 * t11):.2f}")
    assert t105 == pytest.approx(math.sqrt(t10 * t11), rel=TOL)
    dealer = _unit("Infantry", 10, A=0.05)
    v10, _ = _clock(dealer, _unit("Lancer", 11))
    v115, _ = _clock(dealer, _unit("Lancer", 11.5))
    v12, _ = _clock(dealer, _unit("Lancer", 12))
    assert v115 == pytest.approx(math.sqrt(v10 * v12), rel=TOL)


def test_the_cells_move_the_t10_cell_in_the_right_direction():
    prov = Provenance()
    for cls in tier_steps.CLASSES:
        for tier in (11, 12):
            gw10 = cells.g_w_cell(_unit(cls, 10), _unit("Infantry", 1), None, Provenance(), beyond="measured_steps")[0]
            gl10 = cells.g_l_cell(_unit(cls, 10), Provenance(), beyond="measured_steps")[0]
            gw, _ = cells.g_w_cell(_unit(cls, tier), _unit("Infantry", 1), None, prov, beyond="measured_steps")
            gl, _ = cells.g_l_cell(_unit(cls, tier), prov, beyond="measured_steps")
            assert gw == pytest.approx(gw10 / tier_steps.factor(cls, tier, "dealer"), rel=1e-12)   # hits harder: fewer
            assert gl == pytest.approx(gl10 * tier_steps.factor(cls, tier, "victim"), rel=1e-12)   # tougher: more
            assert gw < gw10 and gl > gl10
    assert Options().beyond_table == "measured_steps"


def test_refuse_still_raises_and_the_t10_standin_still_answers_the_t10_rung():
    target = _unit("Infantry", 1, H=50.0)
    with pytest.raises(ValueError):
        _clock(_unit("Infantry", 11), target, beyond="refuse")
    with pytest.raises(ValueError):
        cells.g_w_cell(_unit("Infantry", 12), target, None, Provenance(), beyond="no_such_mode")
    t10, _ = _clock(_unit("Infantry", 10), target)
    t11s, res = _clock(_unit("Infantry", 11), target, beyond="t10_standin")
    assert t11s == pytest.approx(t10, rel=1e-12)
    assert res.provenance.cells["G_w Infantry T11"]["status"] == "extrapolated"
    assert any("above the law's tables" in f for f in res.provenance.flags)


# =========================================================================== (b) the base is held at T10
def test_the_base_above_t10_is_the_t10_base_of_the_class_and_fire_crystal():
    panel = {"Attack": 2379.3, "Defense": 2441.8, "Lethality": 1735.8, "Health": 1785.5}
    for cls in tier_steps.CLASSES:
        for fc in (1, 7, 10):
            eff = adapters.eff_above_table(cls, 12, fc, panel)
            b = base_stats(cls, 10, fc)
            assert eff == pytest.approx({"A": b[0] * 24.793, "D": b[1] * 25.418, "L": b[2] * 18.358,
                                         "H": b[3] * 18.855})
    # a panel-only stack above T10 handed to the engine gets the same effective stats
    t_eff, _ = _clock(_unit("Infantry", 12), _unit("Infantry", 1, H=50.0))
    stack = {"cls": "Infantry", "tier": 12, "fc": 10, "count": 1, "panel": {s: 0.0 for s in panel}}
    res = simulate([stack], [_unit("Infantry", 1, H=50.0)], None, None,
                   Options(directions=("att",), until_wiped=True, troop_skills=False))
    b = base_stats("Infantry", 10, 10)
    assert res.t_cross["def"] == pytest.approx(t_eff / (b[0] * b[2]), rel=1e-9)


def _anchor(aid):
    from wos_sim.normalize_reports import golden_anchors
    from wos_sim.predictor import serialize
    from wos_sim.predictor.profiles import Matchup
    for a, scen, _exp in golden_anchors():
        if a == aid:
            return Matchup(serialize.profile_from_dict(scen["own"]), serialize.profile_from_dict(scen["enemy"]))
    raise KeyError(aid)


def test_the_real_battle_adapter_holds_the_base_at_t10_and_notes_it():
    m = _anchor("T12_05")
    b = adapters.battle_from_real(m)
    above = [u for k in ("att_army", "def_army") for u in b[k] if u["tier"] > cells.TABLE_TOP_TIER]
    assert above
    for u in above:
        base = base_stats(u["cls"], 10, u.get("fc") or 1)
        assert u["eff"]["A"] == pytest.approx(base[0] * (1 + u["panel_pct"]["Attack"] / 100.0))
        assert u["note"] == f"T{u['tier']}: base held at T10, the measured step carries the tier"
    assert any("base held at T10" in n for n in b["notes"])


# =========================================================================== (c) replays (printed, Type 2)
def _gap_rows(pattern):
    rows = xd._rows(GAPS, pattern)
    for r in rows:
        for side in ("attacker", "defender"):
            for c in r[side]["classes"]:
                if not c.get("eff") and c.get("tier", 0) > cells.TABLE_TOP_TIER:
                    # the corpus parser has no base above T10; the engine's rule: base held at T10 (never invented:
                    # the report's own panel x the T10 base of its class and FC)
                    c["eff"] = adapters.eff_above_table(c["cls"], c["tier"], c.get("fc"), c["panel_pct"])
    return rows


def test_replay_1c_the_whales_infantry_dealer_ladder():
    rows = [_gap_rows(f"1C-{k}_*.json")[0] for k in (1, 2, 3)]
    assert [r["id"][-6:] for r in rows] == ["B00007", "B00008", "B00009"]
    observed = (2.997, 3.514, 4.156)                   # kills per turn (B00007 capped: 4,496 in 1,500)
    rates = []
    for r in rows:
        b = adapters.battle_from_corpus(r, channels=True)
        res = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"],
                       Options(directions=("att",), until_wiped=True))
        n = sum(u["count"] for u in b["def_army"])
        rates.append(n / res.t_cross["def"])
    print("\n  1C (B00007-B00009): the whale's FC10 Infantry with Gatot vs Mueller's 5,000 T1 Infantry, one direction")
    print(f"    {'tier':5} {'engine kills/turn':>18} {'observed':>9} {'engine step':>12} {'observed step':>14}")
    for i, tier in enumerate((10, 11, 12)):
        es = f"x{rates[i] / rates[i - 1]:.4f}" if i else "-"
        os_ = f"x{observed[i] / observed[i - 1]:.4f}" if i else "-"
        print(f"    T{tier:<4} {rates[i]:18.4f} {observed[i]:9.3f} {es:>12} {os_:>14}")
    print(f"    engine / observed at T10: x{rates[0] / observed[0]:.4f} (absolute clocks: report only)")
    assert rates[1] / rates[0] == pytest.approx(1.172, rel=TOL)          # the table's own step, through the engine
    assert rates[2] / rates[1] == pytest.approx(1.183, rel=TOL)


def test_gatot_s1_is_absorbed_by_default_and_applied_on_top_only_in_the_branch():
    """heroes.GATOT_S1 (2026-10-20): S1 sits outside the panel (MEASURED 2026-10-19), but the frozen Gatot kit's cells
    absorb it (double-count guard): by default it is not applied; `gatot_s1=True` sends skill 1 alone through the
    channels' stat-skill rule.  1C-1 (B00007): Colonel Mueller's 5,000 dealing onto the whale's Gatot-led Infantry (S1
    level not recorded -> level 5, +30 %); the whale's clock grows by exactly x(1 + S1)."""
    from wos_sim.formula_research.lab_engine import heroes
    row = _gap_rows("1C-1_*.json")[0]
    opt = Options(directions=("def",), troop_skills=False)
    b0 = adapters.battle_from_corpus(row, channels=True)
    b1 = adapters.battle_from_corpus(row, channels=True, gatot_s1=True)
    assert b0["att_kit"].get("hero_channels") is None
    entry = [e for e in b1["att_kit"]["hero_channels"].entries if heroes.norm(e.hero) == "gatot"]
    assert len(entry) == 1 and entry[0].slots == (1,) and entry[0].role == "captain"
    for b in (b0, b1):              # Mueller's T1 Infantry never kill the whale inside the cap: a synthetic x200 Attack
        b["def_army"] = [{**u, "eff": {**u["eff"], "A": u["eff"]["A"] * 200}} for u in b["def_army"]]
    r0 = simulate(b0["att_army"], b0["def_army"], b0["att_kit"], b0["def_kit"], opt)
    r1 = simulate(b1["att_army"], b1["def_army"], b1["att_kit"], b1["def_kit"], opt)
    s1 = r1.t_cross["att"] / r0.t_cross["att"]
    print(f"\n  Gatot S1 branch on 1C-1: the whale's clock x{s1:.4f} (level 5 text value +30 %)")
    assert s1 == pytest.approx(1.30, rel=1e-6)
    assert "Gatot S1 (Infantry Defense +x %) absorbed in the measured cells, not applied" in r0.provenance.rules
    assert "Gatot S1 applied through the channels on top of the frozen kit (branch)" in r1.provenance.rules
    assert "Gatot S1 (Infantry Defense +x %) absorbed in the measured cells, not applied" not in r1.provenance.rules


def test_replay_1g_the_whales_infantry_victim_ladder():
    rows = [_gap_rows(f"1G-{k}_*.json")[0] for k in (1, 2, 3)]
    assert [r["id"][-6:] for r in rows] == ["B00039", "B00040", "B00041"]
    observed = (122, 144, 169)
    seeds = range(8)                                   # Crystal Shield rolls on the whale's FC10 Infantry (Type 2)
    clocks = []
    for r in rows:
        b = adapters.battle_from_corpus(r, channels=True)
        runs = [simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"],
                         Options(directions=("def",), seed=s)) for s in seeds]
        ts = [x.wipe_turn["att"] or x.turns for x in runs]
        clocks.append(sum(ts) / len(ts))
    print("\n  1G (B00039-B00041): the whale's single FC10 Infantry (no hero) vs Mr Garvey's garrison, Garvey dealing "
          f"(one direction, {len(seeds)} CRN seeds)")
    print(f"    {'tier':5} {'engine turns':>13} {'observed':>9} {'engine step':>12} {'observed step':>14}")
    for i, tier in enumerate((10, 11, 12)):
        es = f"x{clocks[i] / clocks[i - 1]:.4f}" if i else "-"
        os_ = f"x{observed[i] / observed[i - 1]:.4f}" if i else "-"
        print(f"    T{tier:<4} {clocks[i]:13.2f} {observed[i]:9d} {es:>12} {os_:>14}")
    print(f"    engine / observed at T10: x{clocks[0] / observed[0]:.4f} (absolute clocks: report only)")
    assert clocks[0] < clocks[1] < clocks[2]
