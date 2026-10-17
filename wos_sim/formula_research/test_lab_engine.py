"""Stage 8R / R0 -- tests of the lab engine (wos_sim/formula_research/lab_engine).

    py -m pytest wos_sim/formula_research/test_lab_engine.py -q

Accumulator identities (whole-turn deaths by construction), the cap rule, the tie rule, the pooling
regimes and branches, the provenance flags (FITTED off by default, unmodelled, headline suppression), the
closed-form replication, and a sample of corpus rows end to end under the gate's REPRODUCED definition.
"""
import copy
import json
import math
import os

import pytest

from wos_sim import lab_gate
from wos_sim.formula_research import stage5_composition as comp
from wos_sim.formula_research import stage6_lab_kits as lab
from wos_sim.formula_research import stage6_tables as t6
from wos_sim.formula_research.lab_engine import CAP_TURNS, Options, run_battle, simulate
from wos_sim.formula_research.lab_engine import adapters, cells, pooling
from wos_sim.formula_research.lab_engine.provenance import Provenance

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.abspath(os.path.join(HERE, "..", "data", "experiments", "_corpus", "TYPE1_CORPUS.json"))


@pytest.fixture(scope="module")
def rows():
    with open(CORPUS, encoding="utf-8") as fh:
        return {r["id"]: r for r in json.load(fh)["rows"]}


def _row(rows, prefix):
    return next(r for rid, r in rows.items() if rid.startswith(prefix))


def unit(cls="Infantry", tier=1, count=1, A=1.0, D=1.0, L=1.0, H=1.0):
    return {"cls": cls, "tier": tier, "count": count, "eff": {"A": A, "D": D, "L": L, "H": H}}


def law_t(dealer, target):
    """The per-unit clock the engine uses, from the same frozen cells (no kits)."""
    k, _ = t6.K(dealer["cls"], target["cls"])
    gw, _ = t6.g_w(dealer["cls"], dealer["tier"])
    gl, _ = t6.g_l(target["cls"], target["tier"])
    return cells.t_unit(dealer, target, 1.0, k, gw, gl)


ONE_WAY = Options(apply_kits=False, directions=("att",))


# =========================================================================== accumulator identities
@pytest.mark.parametrize("H", [1.0, 2.5, 3.7, 20.0, 41.3, 100.0, 119.0])   # clocks below the 1500 cap
def test_one_vs_one_dies_on_ceil_t_unit(H):
    dealer, target = unit(), unit(H=H)
    t = law_t(dealer, target)
    res = simulate([dealer], [target], options=ONE_WAY)
    assert res.wipe_turn["def"] == lab.ceil_turns(t)
    assert res.t_cross["def"] == pytest.approx(t, rel=1e-12)


@pytest.mark.parametrize("n", [2, 3, 7, 18])
def test_kth_of_n_targets_dies_on_ceil_k_t_unit(n):
    dealer, target = unit(), unit(count=n, H=2.9)
    t = law_t(dealer, unit(H=2.9))
    res = simulate([dealer], [target], options=ONE_WAY)
    turns = [turn for turn, _ in res.def_deaths]
    assert turns == [lab.ceil_turns(k * t) for k in range(1, n + 1)]


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
def test_n_dealers_on_one_target_die_on_ceil_t_over_sqrt_n(n):
    dealer, target = unit(count=n), unit(H=17.3)
    t = law_t(unit(), target)
    res = simulate([dealer], [target], options=ONE_WAY)
    assert res.wipe_turn["def"] == lab.ceil_turns(t / math.sqrt(n))


def test_float_guard_keeps_an_exact_integer_pool_on_its_turn():
    # anchor 6.0 exactly: the one-unit target dies on turn 6, not 7
    res = simulate([unit()], [unit(cls="Marksman")], options=Options(apply_kits=False, directions=("att",),
                                                                        anchor_t_solo=(None, 6.0)))
    assert res.wipe_turn["def"] == 6


def test_damage_taken_schedule_matches_stage6_lab_kits():
    kit = lab.build_kit({"ahmose": (3, None, None)}, "Infantry")
    dealer, target = unit(), unit(H=40.0)
    t = law_t(dealer, target)
    res = simulate([dealer], [target], None, kit, options=Options(directions=("att",)))
    expected = lab.schedule_from_kit(kit).advance(0, t)
    assert res.wipe_turn["def"] == expected


def test_inputs_are_not_mutated():
    a, d = [unit(count=2)], [unit(H=5.0)]
    a0, d0 = copy.deepcopy(a), copy.deepcopy(d)
    simulate(a, d)
    assert a == a0 and d == d0


# =========================================================================== cap and tie
def test_cap_both_alive_after_1500_turns_the_attacker_loses():
    res = simulate([unit(H=5000.0)], [unit(H=5000.0)])
    assert res.capped and res.winner == "defender" and res.turns == CAP_TURNS
    assert res.survivors == {"attacker": 1, "defender": 1}


def test_kill_on_turn_1500_is_not_capped():
    res = simulate([unit()], [unit(cls="Marksman")], options=Options(apply_kits=False, directions=("att",),
                                                                        anchor_t_solo=(None, float(CAP_TURNS))))
    assert not res.capped and res.winner == "attacker" and res.turns == CAP_TURNS


def test_exact_mirror_is_a_mutual_wipe_scored_for_the_attacker():
    res = simulate([unit(H=9.0)], [unit(H=9.0)])
    assert res.winner == "mutual" and res.scored_winner == "attacker"
    assert res.survivors == {"attacker": 0, "defender": 0}
    assert any("mutual" in n for n in res.provenance.rules)


def test_resolution_is_simultaneous():
    # the defender dies on turn 4 and its turn-4 damage still lands (it would have killed the attacker on 4)
    a, d = unit(H=4.0 / 12.524), unit(H=4.0 / 12.524 * 0.999)
    res = simulate([a], [d])
    assert res.wipe_turn["def"] == res.wipe_turn["att"]


# =========================================================================== pooling
def test_pooling_regimes():
    assert pooling.classify(1, 1, 18, gatot_gate=False, target_regime="linear") == "single_dealer"
    assert pooling.classify(5, 5, 1, gatot_gate=False, target_regime="single") == "sqrt_measured"
    assert pooling.classify(6, 6, 1, gatot_gate=False, target_regime="single") == pooling.BEYOND
    assert pooling.classify(2, 2, 2, gatot_gate=False, target_regime="linear") == pooling.BEYOND
    assert pooling.classify(1, 2, 2, gatot_gate=False, target_regime="tanking") == "composition"
    assert pooling.classify(22, 22, 1, gatot_gate=True, target_regime="single") == "gatot_gate"


def test_measured_range_constants_match_their_sources():
    from wos_sim.predictor import type1_router
    from wos_sim.formula_research.lab_engine import kits
    assert pooling.LINEAR_TARGETS_MEASURED_MAX == type1_router.MAX_LINEAR_TARGETS
    assert 1.0 + kits.VULC_S2_BONUS / kits.VULC_S2_PERIOD == pytest.approx(comp.VULC_S2_DMG, abs=1e-12)
    assert 1.0 + kits.VULC_S3_BONUS / kits.VULC_S3_PERIOD == pytest.approx(comp.VULC_S3_OWN_MM_ATK, abs=1e-12)


def test_cadence_folds_average_to_the_frozen_folds():
    """Over whole 6-turn cycles from turn 3 on, the turn-by-turn Vulcanus folds average to the stage-6.7 folds."""
    from wos_sim.formula_research.lab_engine import kits
    dealers, targets = [unit("Marksman")], [unit()]
    avg = kits.fold_plan(dealers, {"vulcanus": True}, targets, None, "average")
    cad = kits.fold_plan(dealers, {"vulcanus": True}, targets, None, "cadence")
    mean = sum(cad.per_turn(t, "Infantry") for t in range(7, 7 + 600)) / 600 * cad.const
    # they differ only where S2 (turns 6k) and the own-Marksman window (turns 3k) coincide: 1.2 x 1.12
    # instead of the product of the two averages -- a 0.25 % difference, and the shred's turns 1-2
    assert mean == pytest.approx(avg.const, rel=0.005)
    assert mean != pytest.approx(avg.const, rel=1e-6)


def test_pooling_values_and_branches():
    assert pooling.pool("sqrt_measured", "C", 4, 4, 1) == 2.0
    assert pooling.pool(pooling.BEYOND, "C", 300, 300, 200) == pytest.approx(math.sqrt(300 * 200))
    assert pooling.pool(pooling.BEYOND, "L", 300, 300, 200) == 300.0
    assert pooling.pool(pooling.BEYOND, "sqrt", 300, 300, 200) == pytest.approx(math.sqrt(300))
    assert pooling.pool(pooling.BEYOND, "C", 0, 300, 200) == 0.0
    assert pooling.regime_rule(pooling.BEYOND)[0] == "ASSUMED"     # exponent SUPPORTED, normalisation ASSUMED


def test_c_is_the_rule_and_l_only_a_diagnostic(rows):
    r = _row(rows, "NanoMart_300_NoHero")
    m, _ = lab_gate.row_matchup(r)
    b = adapters.battle_from_matchup(m)
    ans = run_battle(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], unmodelled=b["unmodelled"])
    res = ans["result"]
    assert res.options.pooling_branch == "C" and res.beyond_measured_pooling
    assert "pool_L_diagnostic" in ans["branches"]
    assert any(v["status"] == "SUPPORTED" for v in ans["provenance"].rules.values())


# =========================================================================== provenance
def test_fitted_s_curve_is_off_by_default_and_flagged_when_on(rows):
    r = _row(rows, "ENIF2_R12_AlpacaFC1T6MMVulcanus")
    b = adapters.battle_from_corpus(r)
    off = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
    assert off.winner == "uncertain" and off.abstain["flag"] == "needs_fitted_piece"
    on = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options(gatot_s_curve=True))
    assert on.winner == "attacker"
    assert on.provenance.fitted() and not on.provenance.confident_headline_allowed
    assert on.provenance.rollup() == "fitted"


def test_extrapolated_cell_suppresses_the_headline():
    res = simulate([unit(tier=9)], [unit(H=50.0)])            # G_w(Inf, 9): cube-root extrapolation
    assert not res.provenance.all_cells_measured
    assert res.provenance.rollup() == "extrapolated"
    clean = simulate([unit()], [unit(H=50.0)])
    assert clean.provenance.all_cells_measured


def test_unmodelled_heroes_leave_the_domain():
    ans = run_battle([unit()], [unit(H=5.0)], unmodelled={"att": ["hero Gordon"]}, branches=False)
    assert ans["provenance"].unmodelled() and ans["provenance"].rollup() == "unmodelled"


def test_provenance_rejects_unknown_status():
    p = Provenance()
    with pytest.raises(ValueError):
        p.cell("K", "x", 1.0, "guessed")
    with pytest.raises(ValueError):
        p.rule("x", "MAYBE")


def test_r6_candidates_are_off_by_default_and_reproduce_probe08():
    assert t6.K("Lancer", "Lancer")[1] == "factorized"
    assert cells.passive_corrected_k("Lancer", "Lancer") == pytest.approx(179.67, abs=0.01)
    assert cells.passive_corrected_k("Marksman", "Lancer") == pytest.approx(193.18, abs=0.01)
    res = simulate([unit("Lancer")], [unit("Lancer", H=3.0)])
    assert res.provenance.cells["K Lan->Lan"]["status"] == "factorized"
    res6 = simulate([unit("Lancer")], [unit("Lancer", H=3.0)], options=Options(cells_mode="derived_r6"))
    assert res6.provenance.cells["K Lan->Lan"]["status"] == "derived_passive_corrected"
    # hidden-base m(tau): G_l(Lancer, 2) from the Infantry column (design: 0.646 vs measured 0.654)
    assert cells.hidden_base_g_l("Lancer", 2) == pytest.approx(0.646, abs=0.001)


# =========================================================================== closed-form replication
def _cf_tuple(cf, att_total, def_total):
    if cf["winner"] == "uncertain":
        return ("uncertain", (cf.get("gatot_abstain") or {}).get("flag"))
    t = cf["turns"]
    return (cf["winner"], t, att_total - sum(1 for x, _ in cf["att_deaths"] if x <= t),
            def_total - sum(1 for x, _ in cf["def_deaths"] if x <= t))


def _res_tuple(res):
    if res.winner == "uncertain":
        return ("uncertain", (res.abstain or {}).get("flag"))
    return (res.scored_winner, res.turns, res.survivors["attacker"], res.survivors["defender"])


@pytest.mark.parametrize("count_law", ["linear_unless_gatot", "legacy"])
def test_closed_form_replication_on_every_validator_path_row(rows, count_law):
    law = t6.law_funcs()
    n = 0
    for r in rows.values():
        try:
            b = adapters.battle_from_corpus(r)
        except adapters.CorpusInputMissing:
            continue
        cf = comp.predict_battle(b["att_army"], b["def_army"], law=law, att_kit=b["att_kit"],
                                 def_kit=b["def_kit"], count_law=count_law)
        rep = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options.closed_form(count_law))
        att_total = sum(u["count"] for u in b["att_army"])
        def_total = sum(u["count"] for u in b["def_army"])
        assert _res_tuple(rep) == _cf_tuple(cf, att_total, def_total), r["id"]
        n += 1
    assert n >= 250


# =========================================================================== corpus rows end to end (gate path)
def _gate(rows, prefix):
    r = _row(rows, prefix)
    m, _ = lab_gate.row_matchup(r)
    b = adapters.battle_from_matchup(m)
    ans = run_battle(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], unmodelled=b["unmodelled"],
                     branches=False)
    res = ans["result"]
    a = lab_gate.Answer(winner=res.scored_winner, turns=float(res.turns),
                        survivors={k: float(v) for k, v in res.survivors.items()}, p_win_own=float("nan"))
    return r, res, lab_gate.score_row(r, a)


@pytest.mark.parametrize("prefix", [
    "FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7D+186.6L+0.0H+0.0_DefInfA+4.0D+5.0L+1.8H+14.4",
    "H11_MatiSparks",
    "H10_MatiSparks",
    "MuellerAlpaca_v5_R05",
    "NanoMart_1v1_T6InfvT1Inf_SeoYoonlvl3_Vulcanus",
    "AV01_minimart",
    "AV03_minimart",
    "NanoMart_2v1_T1InfvT1Inf_SeoYoonlvl3_Vulcanus",
    "NanoMart_300_NoHero",
    "NanoMart_250_NoHero",
])
def test_corpus_rows_reproduce_through_the_gate_converter(rows, prefix):
    _, res, (ok, fails) = _gate(rows, prefix)
    assert ok, fails


# =========================================================================== Gatot budget (eval-R0 conditions 1 and 2)
KNIFE_EDGE = {"LabRat_33v1_T3MMvT1Inf": 186, "LabRat_67v1_T3LanvT1Inf": 310, "MuellerAlpaca_205v1": 575}


@pytest.mark.parametrize("prefix", sorted(KNIFE_EDGE))
def test_budget_branches_on_the_knife_edge_rows(rows, prefix):
    """Default: abstain -- the Gatot shield is a flat absorb once per turn, its size law OPEN (design v2.8; the flag
    keeps its name gatot_shield_mechanism_unknown).  The starting-volley branch (the convention B was solved
    in) gives the attacker's win; the LIVE-volley branch, with a capped gate adding ZERO damage, caps the
    battle: the defender wins -- the observed winner is the attacker, so the budget model is contradicted
    under HP mode on its own solve rows."""
    r = _row(rows, prefix)
    assert r["outcome"]["winner"] == "attacker"
    b = adapters.battle_from_corpus(r)
    args = (b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
    default = simulate(*args)
    assert default.winner == "uncertain" and default.abstain["flag"] == "gatot_shield_mechanism_unknown"
    start = simulate(*args, Options(gatot_budget="start"))
    assert start.winner == "attacker" and start.turns == KNIFE_EDGE[prefix]
    live = simulate(*args, Options(gatot_budget="live"))
    assert live.winner == "defender" and live.capped and live.turns == CAP_TURNS


def test_budget_is_never_measured(rows):
    r = _row(rows, "AlpacaMueller_22v1")
    b = adapters.battle_from_corpus(r)
    res = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"], Options(gatot_budget="start"))
    budget_rules = [v for k, v in res.provenance.rules.items() if "budget" in k.lower()]
    assert budget_rules and all(v["status"] != "MEASURED" for v in budget_rules)
    assert "contradicted under HP mode" in budget_rules[0]["source"]
    assert res.provenance.cells["B mueller.aurad"]["level"] != "measured"
    assert pooling.regime_rule("gatot_gate")[0] != "MEASURED"


def test_capped_gate_adds_zero_damage_even_on_a_tanking_front(rows):
    """stage5_composition's capped-gate rate 1/(CAP+1) is a clock marker; counted as damage it kills a
    capped Gatot front that tanks (33/78 x 1501 -> turn 636).  The engine counts it only in replication.
    R3: a tanking front exists only in the stage-5 composition reading here (the duo as a TARGET is outside R3's
    measured regime), so the test runs that reading; under R3's front absorption the marker cannot kill within the
    cap either (1501 x 1/1501 pools reaches one pool only at turn 1501)."""
    r = _row(rows, "ColonelMuller_1v2_T1MMvFC1T1Inf+FC1T1MM_NoHeroes")
    b = adapters.battle_from_corpus(r)
    args = (b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
    marker = simulate(*args, Options(directions=("att",), gatot_budget="start", cap_sentinel_as_damage=True,
                                     composition="stage5"))
    assert marker.def_deaths[0] == (636, "Infantry")
    zero = simulate(*args, Options(directions=("att",), gatot_budget="start", composition="stage5"))
    assert zero.def_deaths == [] and zero.capped
    r3 = simulate(*args, Options(directions=("att",), gatot_budget="start", cap_sentinel_as_damage=True))
    assert r3.regimes["def"] == "front" and r3.def_deaths == [] and r3.capped


def test_default_never_engages_the_budget_or_the_s_curve(rows):
    n = 0
    for r in rows.values():
        try:
            b = adapters.battle_from_corpus(r)
        except adapters.CorpusInputMissing:
            continue
        res = simulate(b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
        assert not any(k.startswith(("Gatot budget absorb", "gatot_s_curve_fitted")) for k in res.provenance.rules)
        assert "gatot_capped" not in res.provenance.flags
        n += 1
    assert n >= 250


# =========================================================================== headline flag (condition 3)
def test_headline_needs_every_cell_and_rule_measured(rows):
    _, res, (ok, _) = _gate(rows, "NanoMart_SetC_2v2_T1InfvT1Inf")
    assert not ok and not res.provenance.confident_headline_allowed
    assert any(v["status"] == "SUPPORTED" for v in res.provenance.rules.values())
    clean = simulate([unit()], [unit(H=50.0)])          # hero-free 1v1, measured cells, measured rules
    assert clean.provenance.all_rules_measured and clean.provenance.confident_headline_allowed


# =========================================================================== one-direction clocks (eval-R1 condition 1)
def _stepping(d, Y, turn, packet, limit):
    """engine._fast_forward replaced by a turn-by-turn step (the 'never' answer kept so an endless clock ends)."""
    if Y.regime == "tanking" and Y.tank_i >= len(Y.tank_factors):
        return 0
    if Y.regime == "front":                    # R3: the packet is a list of streams; the first is the normal one
        if packet is not None and all(packet[0].per[s.idx][0] <= 0 for s in Y.stacks
                                      if s.cls == packet[0].cls and s.n > 0):
            return None
        return 0
    if packet is not None and packet[1] <= 0:
        return None
    return 0


def _clock_key(res):
    return (res.winner, res.turns, res.capped, tuple(sorted(res.survivors.items())), tuple(res.att_deaths),
            tuple(res.def_deaths), tuple(sorted(res.wipe_turn.items())),
            tuple(sorted((k, round(v, 9) if v is not None else None) for k, v in res.t_cross.items())),
            (res.abstain or {}).get("flag"))


def _lab_kit_battles():
    """Synthetic lab-kit targets (timed damage-taken cuts: periodic per-turn damage) incl. a linear multi-unit
    target, a Gatot-led tanking front and a Vulcanus dealer on the cadence folds."""
    kits = {"ahmose L1": lab.build_kit({"ahmose": (1, None, None)}, "Infantry"),
            "ahmose L3": lab.build_kit({"ahmose": (3, None, None)}, "Infantry"),
            "eleonora 4/4/4 + patrick 1": lab.build_kit({"eleonora": (4, 4, 4), "patrick": (1, None, None)},
                                                        "Infantry")}
    out = []
    for name, kit in kits.items():
        for A in (3.0, 1.0, 0.3, 0.1):
            out.append((f"{name} A={A}", [unit(A=A, L=A)], [unit(tier=7, D=20.0, H=20.0)], None, kit))
        out.append((f"{name} x7 linear", [unit(A=2.0, L=2.0)], [unit(count=7, D=5.0, H=5.0)], None, kit))
        out.append((f"{name} Gatot-led tanking", [unit(count=3, A=2.0, L=2.0)],
                    [unit(D=4.0, H=4.0), unit("Marksman")], None, {**kit, "gatot": True}))
        out.append((f"{name} Vulcanus dealer", [unit(count=2, A=1.5, L=1.5)], [unit(count=3, D=6.0, H=6.0)],
                    {"vulcanus": True}, kit))
    return out


def test_the_one_direction_jump_equals_stepping_on_a_broad_sample(rows, monkeypatch):
    """The exact period jump (engine._fast_forward) against turn-by-turn stepping: every corpus row on both
    paths and the synthetic lab-kit targets, under the router's until_wiped clocks, finite limits, the cadence
    and h6 folds, the closed form and the budget branches.  Clocks longer than 30,000 turns are compared only
    where the lab-kit sample puts them (stepping time)."""
    from dataclasses import replace
    from wos_sim.formula_research.lab_engine import bridge, engine as eng
    battles = []
    for r in rows.values():
        try:
            b = adapters.battle_from_corpus(r)
            battles.append((r["id"], b["att_army"], b["def_army"], b["att_kit"], b["def_kit"]))
        except adapters.CorpusInputMissing:
            pass
    battles += _lab_kit_battles()
    variants = [
        ("router until_wiped", lambda d: replace(bridge.router_options(), directions=(d,), until_wiped=True)),
        ("limit 1500", lambda d: Options(directions=(d,))),
        ("limit 6000", lambda d: Options(directions=(d,), turn_limit=6000)),
        ("cadence", lambda d: Options(directions=(d,), fold_mode="cadence", turn_limit=3000)),
        ("h6_model", lambda d: Options(directions=(d,), fold_mode="h6_model", turn_limit=3000)),
        ("closed form", lambda d: replace(Options.closed_form(), directions=(d,))),
        ("budget start", lambda d: Options(directions=(d,), gatot_budget="start")),
        ("stage5 composition (R2 reading)", lambda d: Options(directions=(d,), composition="stage5")),
    ]
    n_cmp = n_long = n_periodic = 0
    for name, a, dfn, ak, dk in battles:
        for vname, mk in variants:
            for d in ("att", "def"):
                opt = mk(d)
                fast = simulate(a, dfn, ak, dk, opt)
                if fast.turns is not None and fast.turns > 30000:
                    continue
                with monkeypatch.context() as mp:
                    mp.setattr(eng, "_fast_forward", _stepping)
                    slow = simulate(a, dfn, ak, dk, opt)
                assert _clock_key(fast) == _clock_key(slow), (name, vname, d)
                n_cmp += 1
                n_long += bool(fast.turns and fast.turns > CAP_TURNS)
                n_periodic += bool(dk and dk.get("dt_cuts")) or opt.fold_mode != "average"
    assert n_cmp > 3000 and n_long >= 20 and n_periodic >= 200


def test_a_lab_kit_clock_jumps_whole_periods_exactly(monkeypatch):
    # 1 x T1 Infantry into one Ahmose-L3 T7 Infantry with huge Defense / Health: ~24,000 turns, every one of
    # them under a 5-turn damage-taken cycle
    from wos_sim.formula_research.lab_engine import engine as eng
    kit = lab.build_kit({"ahmose": (3, None, None)}, "Infantry")
    args = ([unit(A=0.63, L=0.63)], [unit(tier=7, D=30.0, H=30.0)], None, kit,
            Options(directions=("att",), until_wiped=True))
    calls = []
    orig = eng._fast_forward
    monkeypatch.setattr(eng, "_fast_forward", lambda *a: calls.append(1) or orig(*a))
    fast = simulate(*args)
    monkeypatch.setattr(eng, "_fast_forward", _stepping)
    slow = simulate(*args)
    assert _clock_key(fast) == _clock_key(slow) and fast.turns > 20000
    assert len(calls) < 20                                       # jumped, not stepped


def test_a_one_direction_clock_that_never_lands_damage(rows):
    # the budget branch's capped gate adds zero damage: a limited clock ends AT its limit (as the turn loop
    # would), an until_wiped clock reports no turn (never)
    b = adapters.battle_from_corpus(_row(rows, "AlpacaMueller_21v1_FC1T6MMvT1Inf"))
    args = (b["att_army"], b["def_army"], b["att_kit"], b["def_kit"])
    capped = simulate(*args, Options(directions=("att",), gatot_budget="start"))
    assert capped.capped and capped.turns == CAP_TURNS and capped.winner == "defender"
    longer = simulate(*args, Options(directions=("att",), gatot_budget="start", turn_limit=6000))
    assert longer.capped and longer.turns == 6000
    never = simulate(*args, Options(directions=("att",), gatot_budget="start", until_wiped=True))
    assert never.capped and never.turns is None and never.wipe_turn["def"] is None


@pytest.mark.parametrize("mode", ["average", "cadence", "h6_model"])
def test_fold_plan_periodicity_is_the_per_turn_cycle(mode):
    from wos_sim.formula_research.lab_engine import kits
    plan = kits.fold_plan([unit(count=2), unit("Marksman")], {"vulcanus": True}, [unit()], None, mode)
    start, period = plan.periodicity()
    for cls in ("Infantry", "Marksman"):
        for t in range(start, start + 4 * period):
            assert plan.per_turn(t + period, cls) == plan.per_turn(t, cls)


# =========================================================================== count-rule sources (condition 4)
def test_count_rule_sources_and_c_grading(rows):
    from wos_sim.formula_research.lab_engine import sources
    reg = sources.build(list(rows.values()))
    con = sources.construction(list(rows.values()))
    for prefix, kind in (("NanoMart_300_NoHero", "SOURCE"), ("NanoMart_SetC_2v2_T1InfvT1Inf", "CONSTRUCTION"),
                         ("NanoMart_300_SeoYoonlvl3", None)):
        _, res, _ = _gate(rows, prefix)
        hits = [h for h in sources.sources_hit(res.provenance, _row(rows, prefix)["id"], reg, con)
                if h[0] == "rule pooling C"]
        assert (hits[0][2] if hits else None) == kind, prefix
    assert len(reg["rule pooling C"]) == 4
    assert len(reg["rule pooling sqrt_measured"]) == 6
    assert len(reg["rule target count linear"]) == 5
    grades = {s for _, s, _ in pooling.regime_rules(pooling.BEYOND, "C")}
    assert grades == {"SUPPORTED", "ASSUMED"}
