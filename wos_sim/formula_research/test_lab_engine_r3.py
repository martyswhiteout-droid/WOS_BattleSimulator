"""Stage 8R / R3 -- sides with more than one class, and mixed-tier stacks of one class (lab_engine).

  * targeting: every dealer stack hits the enemy FRONT class; the backline is untouched until the front class is dead;
    rates of several dealer stacks onto one target add;
  * overflow (ASSUMED, HP-limited): the damage beyond the front class's last troop flows to the next class in the
    same turn -- no cadence rule and no tanking factor outside the measured duo regime;
  * the duo regime (MEASURED): the stage-5 tanking factors and the mop-up cadence (4/3 turns per unit, latency MM 2 /
    Lan 3) only for the Alpaca duo against <= 5 T1 Infantry or 1 Infantry + <= 10 backliners of one class;
  * mixed tiers (ASSUMED): a class of several stacks is hit one troop at a time, the next troop from the stack with
    the most standing troops (ties: the troop that dies sooner); no overflow dropped;
  * rule C per side: P = sqrt(n_stack x min(N_a0, N_b0)) with the SIDES' starting totals; L stays the diagnostic;
  * the redirect machinery (packets aimed at a named class; flagged R4);
  * pins: R3 changes no single-class row, no router input; the router's domain is unchanged (the widening is empty).
Not wired: nothing here reaches the app.
"""
from __future__ import annotations

import json
import math
import os
from dataclasses import replace

import pytest

from wos_sim import lab_gate
from wos_sim.formula_research import stage5_composition as comp
from wos_sim.formula_research import stage6_lab_kits as lab
from wos_sim.formula_research import stage6_tables as t6
from wos_sim.formula_research import stage8r_scoreboard as sb
from wos_sim.formula_research.lab_engine import Options, adapters, bridge, cells, heroes, simulate
from wos_sim.formula_research.lab_engine import engine as eng
from wos_sim.formula_research.lab_engine import run_battle

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.abspath(os.path.join(HERE, "..", "data", "experiments", "_corpus", "TYPE1_CORPUS.json"))
ONE_WAY = Options(apply_kits=False, directions=("att",))


@pytest.fixture(scope="module")
def rows():
    with open(CORPUS, encoding="utf-8") as fh:
        return json.load(fh)["rows"]


def _row(rows, prefix):
    return next(r for r in rows if r["id"].startswith(prefix))


def unit(cls="Infantry", tier=1, count=1, A=1.0, D=1.0, L=1.0, H=1.0, fc=None):
    return {"cls": cls, "tier": tier, "count": count, "fc": fc, "eff": {"A": A, "D": D, "L": L, "H": H}}


def law_t(dealer, target):
    """The per-unit clock the engine uses (kit-free), from the frozen cells."""
    k, _ = t6.K(dealer["cls"], target["cls"])
    gw, _ = t6.g_w(dealer["cls"], dealer["tier"])
    gl, _ = t6.g_l(target["cls"], target["tier"])
    return cells.t_unit(dealer, target, 1.0, k, gw, gl)


DUO_KIT = {"gatot": "alpaca", "vulcanus": True}              # the Alpaca duo, a KNOWN copy
MUELLER = {"gatot": "mueller", "gatot_state": "aurad"}        # Mueller's aura'd Gatot-led front


def duo():
    return [unit(A=3.0, L=3.0, fc=1), unit("Marksman", A=3.0, L=3.0, fc=1)]


# =========================================================================== targeting and overflow
def test_the_backline_waits_for_the_front_class_and_the_overflow_flows_on_in_the_same_turn():
    dealer = unit(A=2.0, L=2.0)
    inf, mm = unit(D=3.3, H=3.1), unit("Marksman", count=2, D=1.7, H=1.4)
    t_i, t_m = law_t(dealer, inf), law_t(dealer, mm)
    expected = [(lab.ceil_turns(t_i), "Infantry"), (lab.ceil_turns(t_i + t_m), "Marksman"),
                (lab.ceil_turns(t_i + 2 * t_m), "Marksman")]
    # the case discriminates: restarting the Marksmen at the Infantry's whole death turn would be later
    assert lab.ceil_turns(t_i + t_m) < lab.ceil_turns(t_i) + lab.ceil_turns(t_m)
    for army in ([inf, mm], [mm, inf]):                       # the absorption order, not the input order
        res = simulate([dealer], army, options=ONE_WAY)
        assert res.regimes["def"] == "front"
        assert res.def_deaths == expected
    rules = res.provenance.rules
    assert rules["overflow (R3): the damage beyond the front class's last troop flows to the next class in the same "
                 "turn (HP-limited; no mop-up cadence, no tanking factor)"]["status"] == "ASSUMED"
    assert rules["targeting (R3): every dealer stack hits the enemy FRONT class; the backline is untouched until the "
                 "front class is gone"]["status"] == "MEASURED"


def test_three_classes_absorb_in_order_with_the_overflow_crossing_two_class_boundaries_in_one_turn():
    dealer = unit(A=30.0, L=30.0)                             # several troops die each turn
    army = [unit("Marksman", count=3, D=0.4, H=0.5), unit("Lancer", count=2, D=0.6, H=0.5), unit(count=2, D=0.5, H=0.7)]
    clocks = [law_t(dealer, army[2])] * 2 + [law_t(dealer, army[1])] * 2 + [law_t(dealer, army[0])] * 3
    expected, acc = [], 0.0
    for t, cls in zip(clocks, ["Infantry"] * 2 + ["Lancer"] * 2 + ["Marksman"] * 3):
        acc += t
        expected.append((lab.ceil_turns(acc), cls))
    res = simulate([dealer], army, options=ONE_WAY)
    assert res.def_deaths == expected
    assert len({t for t, _ in expected}) < len(expected)     # deaths of different classes share a turn


def test_rates_of_several_dealer_stacks_onto_one_target_add():
    d1, d2 = unit(A=2.0, L=2.0), unit("Marksman", A=1.5, L=1.7)
    target = unit(D=4.0, H=4.2)
    res = simulate([d1, d2], [target], options=ONE_WAY)
    assert res.t_cross["def"] == pytest.approx(1.0 / (1.0 / law_t(d1, target) + 1.0 / law_t(d2, target)), rel=1e-12)


def test_rule_c_takes_the_sides_starting_totals_and_each_classs_live_count():
    # dealer side 3 Infantry + 2 Marksmen (5 troops) against 4 Infantry: each class pools sqrt(n_class x min(5, 4));
    # a stack-scoped min (3 or 2) would give a different clock, and L (P = n) is kept as the diagnostic
    d1, d2 = unit(count=3, A=2.0, L=2.0), unit("Marksman", count=2, A=1.5, L=1.5)
    target = unit(count=4, D=6.0, H=6.0)
    t1, t2 = law_t(d1, target), law_t(d2, target)
    for branch, p1, p2 in (("C", math.sqrt(3 * 4), math.sqrt(2 * 4)), ("L", 3.0, 2.0)):
        rate = p1 / t1 + p2 / t2
        res = simulate([d1, d2], [target], options=replace(ONE_WAY, pooling_branch=branch))
        assert res.def_deaths == [(lab.ceil_turns(k / rate), "Infantry") for k in range(1, 5)], branch
    stack_scoped = math.sqrt(3 * 3) / t1 + math.sqrt(2 * 2) / t2
    assert [lab.ceil_turns(k / stack_scoped) for k in range(1, 5)] != [t for t, _ in simulate(
        [d1, d2], [target], options=ONE_WAY).def_deaths]


# =========================================================================== mixed tiers of one class
def test_a_mixed_tier_class_is_hit_one_troop_at_a_time_and_loses_no_overflow():
    dealer = unit(A=2.0, L=2.0)
    soft, tough = unit(tier=1, D=2.1, H=2.3), unit(tier=3, D=3.0, H=3.4)
    t_s, t_t = law_t(dealer, soft), law_t(dealer, tough)
    assert t_s < t_t
    expected = [(lab.ceil_turns(t_s), "Infantry"), (lab.ceil_turns(t_s + t_t), "Infantry")]
    for army in ([soft, tough], [tough, soft]):               # ties (1 standing each): the troop that dies sooner
        res = simulate([dealer], army, options=ONE_WAY)
        assert res.regimes["def"] == "front" and res.def_deaths == expected
    assert any(k.startswith("mixed tiers (R3)") and v["status"] == "ASSUMED" for k, v in res.provenance.rules.items())
    # the R2 reading (one class = the linear regime on the first stack) dropped the excess at the stack boundary
    r2 = simulate([dealer], [soft, tough], options=replace(ONE_WAY, composition="stage5"))
    assert r2.def_deaths[-1][0] == lab.ceil_turns(t_s) + lab.ceil_turns(t_t) > expected[-1][0]


def test_the_next_troop_comes_from_the_stack_with_the_most_standing_troops():
    dealer = unit(A=2.0, L=2.0)
    soft, tough = unit(tier=1, count=1, D=2.1, H=2.3), unit(tier=3, count=3, D=3.0, H=3.4)
    t_s, t_t = law_t(dealer, soft), law_t(dealer, tough)
    # standing (soft 1, tough 3): tough, tough (2 v 1 -> tough), then 1 v 1 -> the sooner (soft), then tough
    order = [t_t, t_t, t_s, t_t]
    acc, expected = 0.0, []
    for t in order:
        acc += t
        expected.append(lab.ceil_turns(acc))
    res = simulate([dealer], [soft, tough], options=ONE_WAY)
    assert [t for t, _ in res.def_deaths] == expected


def test_two_identical_stacks_are_one_merged_stack():
    dealer = unit(A=2.0, L=2.0)
    one = simulate([dealer], [unit(count=5, D=1.9, H=2.2)], options=ONE_WAY)
    split = simulate([dealer], [unit(count=2, D=1.9, H=2.2), unit(count=3, D=1.9, H=2.2)], options=ONE_WAY)
    assert one.regimes["def"] == "linear" and split.regimes["def"] == "front"
    assert split.def_deaths == one.def_deaths and split.wipe_turn == one.wipe_turn
    # a hair's difference in one stack's stats moves nothing by a whole troop (no rounding cliff)
    near = simulate([dealer], [unit(count=2, D=1.9, H=2.2), unit(count=3, D=1.9, H=2.2 * (1 + 1e-9))], options=ONE_WAY)
    assert [t for t, _ in near.def_deaths] == [t for t, _ in one.def_deaths]


def _key(res):
    return (res.winner, res.turns, res.capped, tuple(sorted(res.survivors.items())), tuple(res.att_deaths),
            tuple(res.def_deaths), (res.abstain or {}).get("flag"))


@pytest.mark.parametrize("scope", ["class", "side"])
def test_the_same_troops_filed_in_different_stacks_give_the_same_battle(scope):
    """eval-R3 condition 1 (split invariance), two-sided: a side split 2 + 3 (or 1 + 4, 1 + 1 + 3) fights exactly as
    the merged 5 -- against its mirror, against another tier, against a multi-class side, against one unit (the
    measured sqrt regime), with both sides split -- under the class scope (R3 default) and the side scope (branch)."""
    opt = Options(apply_kits=False, pool_scope=scope)
    stat_sets = [dict(tier=1, A=1.6, L=1.6, D=2.0, H=2.0), dict(tier=1, A=2.3, L=1.1, D=1.7, H=2.9),
                 dict(tier=3, A=1.4, L=1.9, D=2.6, H=2.2), dict(tier=1, A=1.0, L=1.0, D=1.0, H=1.0)]
    splits = ((2, 3), (1, 4), (1, 1, 3))
    n_cmp = 0
    for st in stat_sets:
        merged = [unit(count=5, **st)]
        opponents = (merged,                                                          # the exact mirror
                     [unit(count=5, **{**st, "tier": 3, "D": st["D"] * 1.1})],         # another tier
                     [unit(count=4, A=1.5, L=1.5, D=2.0, H=2.0), unit("Marksman", count=3, A=1.8, L=1.8, D=1.2,
                                                                       H=1.2)],         # a multi-class side
                     [unit(A=3.0, L=3.0, D=60.0, H=60.0)])                             # one unit: sqrt regime
        for opp in opponents:
            want_att = _key(simulate(merged, opp, options=opt))
            want_def = _key(simulate(opp, merged, options=opt))
            for split in splits:
                parts = [unit(count=n, **st) for n in split]
                assert _key(simulate(parts, opp, options=opt)) == want_att, (scope, st, split, "attacker split")
                assert _key(simulate(opp, parts, options=opt)) == want_def, (scope, st, split, "defender split")
                n_cmp += 2
        for split in splits:                                                          # both sides split
            parts = [unit(count=n, **st) for n in split]
            assert _key(simulate(parts, parts, options=opt)) == _key(simulate(merged, merged, options=opt))
    assert n_cmp == len(stat_sets) * 4 * len(splits) * 2


def test_per_stack_pooling_is_what_broke_the_split_invariance():
    # the R0 / R2 scope (per dealer stack): sqrt(2) + sqrt(3) > sqrt(5), so a 2 + 3 split beats its own mirror
    st = dict(A=1.6, L=1.6, D=2.0, H=2.0)
    opt = Options(apply_kits=False, pool_scope="stack")
    mirror = simulate([unit(count=5, **st)], [unit(count=5, **st)], options=opt)
    split = simulate([unit(count=2, **st), unit(count=3, **st)], [unit(count=5, **st)], options=opt)
    assert mirror.winner == "mutual" and split.winner == "attacker" and split.survivors["attacker"] > 0
    assert _key(simulate([unit(count=2, **st), unit(count=3, **st)], [unit(count=5, **st)],
                         options=Options(apply_kits=False))) == _key(mirror)


def test_class_scope_is_per_stack_scope_on_every_corpus_row(rows):
    """No corpus side files one class in two stacks, so the class scope is the R2 per-stack pooling on every row
    (single-class rows byte-identical): both readings compared on both paths."""
    n = 0
    for r in rows:
        if lab_gate.is_relative_only(r):
            continue
        for path, b in sb._r3_battles(r).items():
            if isinstance(b, str):
                continue
            for comp_ in ("front", "stage5"):
                k_class = _key(simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"],
                                        Options(composition=comp_)))
                k_stack = _key(simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"],
                                        Options(composition=comp_, pool_scope="stack")))
                assert k_class == k_stack, (r["id"], path, comp_)
                n += 1
    assert n > 900


def test_the_stack_choice_levels_the_stacks_and_a_mixed_tier_row_would_decide_it():
    """eval-R3 condition 3(b): "most standing first" LEVELS the stacks -- with 9 T1 + 1 T3 the T3 dies LAST (#10;
    a uniformly random pick averages #5.5) -- a choice, ASSUMED.  The deciding lab row: a mixed-tier class whose
    surviving tier changes the reverse clock; here 6 T1 attack 4 T1 + 2 strong T3 and the three stack choices give
    three different battles (pinned for the default; the alternatives are printed in STAGE8R_R3_REPORT.md 2.4)."""
    tiers = []
    orig = eng._Side.record

    def record(self, turn, stack, k, t_cross=None):
        tiers.extend([stack.tier] * k)
        return orig(self, turn, stack, k, t_cross)
    from _pytest.monkeypatch import MonkeyPatch
    mp = MonkeyPatch()
    mp.setattr(eng._Side, "record", record)
    try:
        simulate([unit(A=2.0, L=2.0)], [unit(count=9, D=2.1, H=2.3), unit(tier=3, D=3.0, H=3.4)], options=ONE_WAY)
    finally:
        mp.undo()
    assert tiers == [1] * 9 + [3]
    att = [unit(count=6, A=1.7, L=1.7, D=2.1, H=2.3)]
    dfn = [unit(count=4, A=1.2, L=1.2, D=2.1, H=2.3), unit(tier=3, count=2, A=4.0, L=4.0, D=3.0, H=3.4)]
    res = simulate(att, dfn, options=Options(apply_kits=False))
    assert (res.winner, res.turns, res.survivors["defender"]) == ("defender", 33, 1)


def test_mixed_tiers_two_sided_and_both_sides():
    # both sides mixed-tier: the battle runs, each side's deaths come in whole troops, HP mode on both sides
    a = [unit(count=2, A=2.0, L=2.0, D=2.0, H=2.0), unit(tier=3, count=1, A=2.0, L=2.0, D=2.5, H=2.5)]
    d = [unit(count=1, A=1.8, L=1.8, D=2.2, H=2.2), unit(tier=3, count=2, A=1.8, L=1.8, D=2.4, H=2.4)]
    res = simulate(a, d, options=Options(apply_kits=False))
    assert res.regimes == {"att": "front", "def": "front"} and res.winner in ("attacker", "defender", "mutual")
    assert len(res.att_deaths) <= 3 and len(res.def_deaths) <= 3
    assert res.survivors["attacker"] + len(res.att_deaths) == 3 and res.survivors["defender"] + len(res.def_deaths) == 3


# =========================================================================== the measured duo regime
def test_the_duo_regime_is_exactly_what_was_measured():
    """eval-R3 condition 2: the Alpaca duo (a KNOWN copy) against MUELLER's AURA'D Gatot-led T1 front, on a measured
    rung (N = 2..5 Infantry; 1 Infantry + k = 1..5, 10 backliners).  Everything else is the "front" reading."""
    def regime(target, kit=MUELLER, dealer=None, dkit=DUO_KIT, comp_="front"):
        res = simulate(target, dealer or duo(), kit, dkit, Options(directions=("def",), composition=comp_))
        return res.regimes["att"]
    for n in eng.DUO_FRONT_RUNGS:
        assert regime([unit(count=n)]) == "tanking"
    assert regime([unit(count=max(eng.DUO_FRONT_RUNGS) + 1)]) == "front"          # beyond the ladder (Gatot-led)
    for cls in ("Marksman", "Lancer"):
        for k in eng.DUO_BACKLINE_RUNGS:
            assert regime([unit(), unit(cls, count=k)]) == "tanking"
        for k in (6, 7, 8, 9, 11):                                                   # between / beyond the rungs
            assert regime([unit(), unit(cls, count=k)]) == "front"
    two = [unit(), unit("Marksman", count=4)]
    assert regime(two, kit=None) == "front"                                          # hero-less front
    assert regime([unit(count=3)], kit=None) == "linear"                             # hero-less, one stack
    assert regime(two, kit={"gatot": "farseer", "gatot_state": "aurad"}) == "front"  # the Far Seer copy
    assert regime(two, kit={"gatot": "mueller", "gatot_state": "inert"}) == "front"  # Mueller's Gatot inert
    assert regime(two, kit={**MUELLER, "seoyoon": 3}) == "front"                     # another hero on the front
    assert regime(two, kit={"gatot": True}) == "front"                               # unknown copy (a profile)
    assert regime(two, dkit={"gatot": True, "vulcanus": True}) == "front"            # unknown dealer copy
    assert regime(two, dkit={"gatot": "mueller", "vulcanus": True}) == "front"       # another duo
    assert regime(two, dkit={"gatot": "alpaca"}) == "front"                          # no Vulcanus
    assert regime(two, dealer=[unit(count=2), unit("Marksman")]) == "front"          # not one unit each
    assert regime([unit(count=2), unit("Marksman")]) == "front"                      # two front units + a backline
    assert regime([unit(), unit("Lancer"), unit("Marksman")]) == "front"             # two backline classes
    assert regime([unit(tier=2), unit("Marksman")]) == "front"                       # not T1
    assert regime(two, comp_="front_hp") == "front"                                  # the HP-limited reading
    assert regime(two, comp_="stage5") == "tanking"                                  # the R2 reading: everywhere
    assert regime(two, kit=None, comp_="stage5") == "tanking"
    # Mueller's state read from the Attack panel, as the corpus rows carry it (eval-R3: 481.0 is aura'd)
    panel = {"Attack": 481.0, "Defense": 481.7, "Lethality": 112.0, "Health": 108.7}
    assert regime([{**unit(), "panel_pct": panel}, unit("Marksman", count=4)], kit={"gatot": "mueller"}) == "tanking"


def test_the_duo_regime_keeps_the_measured_cadence_and_latency():
    # Mueller's aura'd front of 1 Infantry + 4 Marksmen against the duo (one direction: the duo's clock into the
    # Gatot is a shield-free lower bound, the guard only judges two-sided battles): the front dies on the first tank
    # factor, the backline on t_front + max(ceil(4j/3), MOPUP_SINGLE_LATENCY) -- the measured rule, not the law's
    target = [unit(D=6.0, H=6.0), unit("Marksman", count=4, D=2.0, H=2.0)]
    res = simulate(target, duo(), MUELLER, DUO_KIT, Options(directions=("def",)))
    assert res.regimes["att"] == "tanking" and res.naive.get("def") == "needs_fitted_piece"
    t_front = res.att_deaths[0][0]
    lat = comp.MOPUP_SINGLE_LATENCY["Marksman"]
    assert [t for t, c in res.att_deaths if c == "Marksman"] == [
        t_front + max(math.ceil(comp.MOPUP_CADENCE * j), lat) for j in range(1, 5)]
    rule = next(v for k, v in res.provenance.rules.items() if k.startswith("composition (R3): sequential tanking"))
    assert rule["status"] == "MEASURED"
    # outside the regime the same target is HP-limited: no factor, no cadence
    out = simulate(target, duo(), MUELLER, DUO_KIT, Options(directions=("def",), composition="front_hp"))
    assert out.regimes["att"] == "front" and out.att_deaths != res.att_deaths
    # two-sided, both clocks into a Gatot are shield-free lower bounds and one of them decides the battle or the
    # winner's survivors: the battle abstains, as every composition row does in law mode
    both = simulate(target, duo(), MUELLER, DUO_KIT)
    assert both.winner == "uncertain"
    assert both.abstain["flag"] in ("needs_fitted_piece", "gatot_shield_mechanism_unknown")


def test_the_rungs_are_the_measured_ladders(rows):
    comp_rows = [r for r in rows if r["folder"] in ("Meuller_Alpaca_v5_8_Battle", "MuellerAlpaca_Gatot_2v2")
                 or r["id"].startswith(("manual_ladder_n", "manual_mixed_1_infantry"))]
    fronts = {sum(c["count"] for c in r["attacker"]["classes"]) for r in comp_rows
              if {c["cls"] for c in r["attacker"]["classes"]} == {"Infantry"}}
    backs = {sum(c["count"] for c in r["attacker"]["classes"] if c["cls"] != "Infantry") for r in comp_rows
             if sum(c["count"] for c in r["attacker"]["classes"] if c["cls"] == "Infantry") == 1}
    assert fronts - {1} == set(eng.DUO_FRONT_RUNGS) and backs - {0} == set(eng.DUO_BACKLINE_RUNGS)


def test_the_branch_set_prints_both_readings_on_a_duo_regime_battle():
    att, dfn = [unit(D=6.0, H=6.0), unit("Marksman", count=2, D=2.0, H=2.0)], duo()
    out = run_battle(att, dfn, MUELLER, DUO_KIT)
    assert out["result"].regimes["att"] == "tanking"
    assert {"front_hp", "stage5_composition", "closed_form"} <= set(out["branches"])
    assert out["branches"]["front_hp"].regimes["att"] == "front"
    assert out["branches"]["closed_form"].options.composition == "stage5"
    assert out["branches"]["closed_form"].options.pool_scope == "stack"


# =========================================================================== multi-unit Gatot-led fronts (eval-R3 2)
def test_a_multi_unit_gatot_front_gets_the_one_unit_fronts_guard(rows):
    """MuellerAlpaca_2v2 (2 Gatot-led T1 Infantry, aura'd: the 481.0 Attack panel, against the duo) abstains as the
    one-unit front does; the R2 reading answered it from the shield-free plain law (19 against 90)."""
    r = _row(rows, "MuellerAlpaca_2v2_2T1InfvFC1T1Inf")
    b = adapters.battle_from_corpus(r)
    assert comp._gatot_resolve(b["att_kit"], b["att_army"][0])[:2] == ("mueller", "aurad")
    r3 = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
    assert r3.winner == "uncertain" and r3.abstain["flag"] == "needs_fitted_piece"
    assert any(f.startswith("gatot_front_multiunit") for f in r3.provenance.flags)
    r2 = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options(**sb.R2_READING))
    assert r2.winner == "defender" and r2.turns == 19
    one = simulate([{**b["att_army"][0], "count": 1}], b["def_army"], b["att_kit"], b["def_kit"])
    assert one.abstain["flag"] == "needs_fitted_piece"
    # a hero-less dealer into a 3-unit aura'd Gatot front: the naive lower bound, the guard abstains when it decides
    weak = simulate([unit(count=3, A=4.0, L=4.0)], [unit(count=3, D=2.0, H=2.0)], None, MUELLER)
    assert weak.naive.get("att") == "gatot_shield_mechanism_unknown" and weak.winner == "uncertain"
    # the budget / S-curve gates are one-unit models: they abstain on a multi-unit front
    gate = simulate([unit(count=3, A=4.0, L=4.0)], [unit(count=3, D=2.0, H=2.0)], None, MUELLER,
                    Options(gatot_budget="start"))
    assert gate.abstain["flag"] == "gatot_gate_unmodeled" and "one-unit" in gate.abstain["detail"]


# =========================================================================== Gatot-led multi-stack dealers
def test_a_gatot_led_dealer_side_of_several_stacks_races_naively_under_the_guard():
    att = [unit(A=2.0, L=2.0), unit("Marksman", A=2.0, L=2.0)]
    target = [unit(D=30.0, H=30.0)]
    kit_a, kit_d = {"gatot": "mueller"}, {"gatot": "alpaca", "gatot_state": "aurad"}
    r3 = simulate(att, target, kit_a, kit_d, Options(directions=("att",)))
    assert r3.naive.get("att") == "gatot_shield_mechanism_unknown" and r3.abstain is None
    r2 = simulate(att, target, kit_a, kit_d, Options(directions=("att",), composition="stage5"))
    assert (r2.abstain or {}).get("flag") == "gatot_gate_unmodeled"                # the frozen kit's abstain
    frozen = simulate(att, target, kit_a, {"gatot": True}, replace(bridge.router_options(), directions=("att",)))
    assert (frozen.abstain or {}).get("flag") == "gatot_gate_unmodeled"            # the router's rule is unchanged
    lan = simulate([unit(A=2.0, L=2.0), unit("Lancer", A=2.0, L=2.0)], target, kit_a, kit_d,
                   Options(directions=("att",)))
    assert (lan.abstain or {}).get("flag") == "gatot_shield_mechanism_unknown" and "K(Lan->Inf)" in lan.abstain["detail"]


# =========================================================================== the redirect machinery (R4 flagged)
def _cara():
    return {"hero_channels": heroes.SideSpec(role="rally", entries=(
        heroes.HeroEntry("Cara", "captain", "Marksman", (5, 5, 5), (3,)),))}


def test_a_packet_naming_a_backline_class_is_redirected_and_flagged_r4():
    att, dfn = [unit("Marksman", A=3.0, L=3.0)], [unit(D=3.0, H=3.0), unit("Lancer", D=2.0, H=2.0),
                                                  unit("Marksman", D=2.0, H=2.0)]
    r3 = simulate(att, dfn, _cara(), None, Options(directions=("att",)))
    flags = [f for f in r3.provenance.flags if "REDIRECTED" in f]
    assert flags and all("R4" in f for f in flags)
    assert any("REDIRECTED to Lancer (front Infantry)" in f for f in flags)
    assert r3.provenance.rules["redirected packet lands on the class its skill names (R3 machinery)"]["status"] == \
        "ASSUMED"
    # the Lancer dies before its turn under front absorption alone: the redirected packets landed on it
    plain = simulate(att, dfn, _cara(), None, Options(directions=("att",), seed=0))
    assert plain.def_deaths == r3.def_deaths                                       # one run = every run
    no_skill = simulate(att, dfn, None, None, Options(directions=("att",)))
    lan = lambda res: next(t for t, c in res.def_deaths if c == "Lancer")          # noqa: E731
    inf = lambda res: next(t for t, c in res.def_deaths if c == "Infantry")        # noqa: E731
    assert lan(r3) - inf(r3) < lan(no_skill) - inf(no_skill)
    # the R2 reading keeps R2's behaviour: no per-class accumulator, the packet is flagged and not applied
    r2 = simulate(att, dfn, _cara(), None, Options(directions=("att",), composition="stage5"))
    assert any("not applied" in f for f in r2.provenance.flags) and not any("REDIRECTED" in f for f in
                                                                              r2.provenance.flags)


# =========================================================================== one-direction clocks
def test_the_front_regime_jump_equals_stepping(monkeypatch):
    from wos_sim.formula_research.lab_engine import engine as e

    def stepping(d, Y, turn, packet, limit):
        if Y.regime == "front" and packet is not None:
            s = e._focus(Y, packet[0].cls, packet[0].per, {i: 0 for i in packet[0].per})
            return None if s is not None and packet[0].per[s.idx][0] <= 0 else 0
        return 0
    kit = lab.build_kit({"ahmose": (3, None, None)}, "Infantry")
    battles = [
        ([unit(A=0.7, L=0.7)], [unit(count=3, D=4.0, H=4.0), unit("Marksman", count=4, D=2.0, H=2.0)], None),
        ([unit(A=0.7, L=0.7)], [unit(count=2, D=4.0, H=4.0), unit(tier=3, count=3, D=4.0, H=4.0)], None),
        ([unit(A=0.5, L=0.5)], [unit(count=2, D=3.0, H=3.0), unit("Lancer", count=2, D=3.0, H=3.0)], kit),
        ([unit(count=3, A=0.5, L=0.5), unit("Marksman", count=2, A=0.5, L=0.5)],
         [unit(count=2, D=5.0, H=5.0), unit(tier=3, D=5.0, H=5.0), unit("Marksman", count=3, D=3.0, H=3.0)], kit),
    ]
    for att, dfn, dk in battles:
        for opt in (Options(directions=("att",)), Options(directions=("att",), until_wiped=True),
                    Options(directions=("att",), turn_limit=4000)):
            fast = simulate(att, dfn, None, dk, opt)
            with monkeypatch.context() as mp:
                mp.setattr(e, "_fast_forward", lambda d, Y, t, p, lim: 0 if Y.regime != "front" else stepping(
                    d, Y, t, p, lim))
                slow = simulate(att, dfn, None, dk, opt)
            assert fast.regimes["def"] == "front"
            assert (fast.turns, fast.def_deaths, fast.capped) == (slow.turns, slow.def_deaths, slow.capped)


# =========================================================================== pins
def test_r3_changes_no_single_class_row(rows):
    """R3's default against the R2 reading on every row, both paths: only rows with a multi-class (or multi-stack)
    side, or a multi-unit Gatot-led side (R3's shield-free clock guard), may differ."""
    n, same, diff = sb.r3_identity([r for r in rows if not lab_gate.is_relative_only(r)])
    by_id = {r["id"]: r for r in rows}
    # the count guard on the rows R3 was written against: rows of folders registered after R3 (2026-10-07: the L01-L12
    # and V01-V06 ladders, two-class Gatot-led sides) are left out of it, whether or not the corpus holds them; the
    # next assertion still covers every row
    late = {"Lethality_Attack_Joiners_2026-10-07", "Vulcanus_TrueStrike_2026-10-01"}
    n_late = sum(1 for _p, rid in diff if by_id[rid].get("folder") in late)
    assert n > 450 and same >= n - 30 - n_late
    assert diff and all(sb.multi_class(by_id[rid]) or sb.multi_unit_gatot(by_id[rid]) for _p, rid in diff)


def test_r1_identity_every_router_input_is_unchanged_by_r3(monkeypatch):
    from wos_sim.predictor import type1_router as router
    from wos_sim.predictor.tests.test_r1_lab_engine_router import INPUTS, _fields
    new = [_fields(*router._try_deterministic(m)) for _, m in INPUTS]
    monkeypatch.setattr(bridge, "router_options",
                        lambda count_law="linear_unless_gatot": Options(count_law=count_law, gatot_unresolved="frozen",
                                                                       **sb.R2_READING))
    old = [_fields(*router._try_deterministic(m)) for _, m in INPUTS]
    assert new == old and len(INPUTS) > 250


def test_every_router_input_stays_in_the_single_and_linear_regimes():
    from wos_sim.predictor import type1_router as router
    from wos_sim.predictor.tests.test_r1_lab_engine_router import INPUTS
    seen = set()
    for _k, m in INPUTS:
        unit_o, *_ = router._army_for_side(m.own)
        unit_e, *_ = router._army_for_side(m.enemy)
        res = simulate([unit_o], [unit_e], options=bridge.router_options())
        seen |= set(res.regimes.values())
    assert seen <= {"single", "linear"}


def test_the_router_domain_is_unchanged_every_multi_class_row_is_declined(rows):
    from wos_sim.predictor import type1_router as router
    n = 0
    for r in rows:
        if lab_gate.is_relative_only(r) or not sb.multi_class(r):
            continue
        try:
            m, _ = lab_gate.row_matchup(r)
        except lab_gate.NotExpressible:
            continue
        ok, why = router._type1_classifiable(m)
        assert not ok and why.startswith(("multi_class", "count")), (r["id"], why)
        n += 1
    assert n >= 10


def test_the_colonelmuller_2v2_baseline_rows_stay_on_the_army_engine(rows):
    """The two multi-class rows in lab_baseline.json are reproduced by the ARMY engine; lab_engine abstains on both
    (Inf + Lan: no shield-free lower bound for the Lancer stack; Inf + MM: the duo's Vulcanus-led clock into the
    attacker's Gatot needs the FITTED S-curve and decides the battle), so they are not routed to it."""
    base = lab_gate.load_baseline()
    ids = [rid for rid in base["reproduced"] if rid.startswith("ColonelMuller_2v2_T1Inf+T1")]
    assert len(ids) == 2
    for rid in ids:
        assert base["row_tags"][rid]["answered_by"] == "pvp_turn_engine"
        r = next(x for x in rows if x["id"] == rid)
        for path, b in sb._r3_battles(r).items():
            res = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
            assert res.winner == "uncertain", (rid, path)
