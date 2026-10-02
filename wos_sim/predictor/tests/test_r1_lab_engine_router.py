"""Stage 8R / R1 (2026-10-02): the Type-1 router answers with the LAB ENGINE.

  * the router's law call is api.predict_lab_battle (the turn-by-turn simulation of the measured law); the closed
    form api.predict_deterministic_battle is not on the router's path any more;
  * PARITY: on every input the router handled at master -- the 99-row snapshot and its new count-domain rows, the 14
    lab-law battles, every Type-1 corpus row the router classifies -- the router's output (winner p, confidence,
    note, rounds, losses, near-even) is IDENTICAL to what it gives with the closed form patched back in;
  * the lab engine's provenance summary rides on the Forecast (also on an abstain's fall-through Forecast), is not
    serialized (no change the UI sees), records the router's own guards as rules, and stores
    confident_headline_allowed without using it.
  * eval-R1 conditions (2026-10-02): CLASS (a) HP-mode attrition -- the router reads every reason from the clocks
    its note quotes (rule A), so its output stays master's and the battle's verdict is a provenance flag; CLASS
    (b) a lab-kit clock past 20,000 turns is the true clock (the closed form prints 20001); every router input,
    the +4000 % Ahmose one included, returns in under a second.
"""
from __future__ import annotations

import pytest

from wos_sim import lab_gate
from wos_sim.predictor import api, serialize
from wos_sim.predictor import type1_router as router
from wos_sim.predictor.profiles import Matchup
from wos_sim.predictor.tests import test_lab_law as tl
from wos_sim.predictor.tests import test_type1_router as tr


def _fields(fc, note):
    if fc is None:
        return ("abstain", note)
    r = fc.rounds
    return ("forecast", fc.p_win.p, fc.confidence, fc.engine_note, fc.near_even,
            r["win"].median if r.get("win") else None, r["loss"].median if r.get("loss") else None,
            fc.army_losses["own"].median, fc.army_losses["enemy"].median)


def _inputs():
    out = []
    snap = tl._snapshot()
    for rec in snap["rows"] + snap["new_count_domain"]:
        out.append(("snapshot " + rec["id"][:50], Matchup(tl._side_from_snapshot("rally", rec["attacker"]),
                                                          tl._side_from_snapshot("garrison", rec["defender"]))))
    for p in tl.H_PATHS + tl.AV_PATHS:
        _d, own, enemy = tl._load(p)
        out.append(("lab_law " + p.name[:4], Matchup(own, enemy)))
    for row in lab_gate.load_corpus()["rows"]:
        try:
            m, _ = lab_gate.row_matchup(row)
        except lab_gate.NotExpressible:
            continue
        out.append(("gate " + row["id"][:50], m))
    return [(k, m) for k, m in out if router._type1_classifiable(m)[0]]


INPUTS = _inputs()


def test_there_are_router_inputs_of_every_kind():
    kinds = {k.split()[0] for k, _ in INPUTS}
    assert kinds == {"snapshot", "lab_law", "gate"} and len(INPUTS) > 250


def test_the_router_output_is_identical_to_the_closed_forms_on_every_router_input(monkeypatch):
    new = [_fields(*router._try_deterministic(m)) for _, m in INPUTS]
    closed = api.predict_deterministic_battle
    monkeypatch.setattr(api, "predict_lab_battle", lambda a, d, **kw: closed(a, d, **kw))
    old = [_fields(*router._try_deterministic(m)) for _, m in INPUTS]
    diffs = [(k, o, n) for (k, _), o, n in zip(INPUTS, old, new) if o != n]
    assert not diffs, diffs[:3]
    assert sum(1 for f in new if f[0] == "forecast") >= 46


def test_the_closed_form_is_not_on_the_routers_path(monkeypatch):
    def boom(*_a, **_k):
        raise AssertionError("the router must not call the closed form in R1")
    monkeypatch.setattr(api, "predict_deterministic_battle", boom)
    att, dfn = tr._farseer_confident()
    fc = api.predict(att, dfn, n=1, seed=0, params={"engine": "turn"})
    assert fc.engine_path == "deterministic_law" and fc.engine_note.endswith("attacker wins at turn 105.")


def test_provenance_rides_on_the_forecast_and_is_not_serialized():
    _d, own, enemy = tl._load([p for p in tl.H_PATHS if p.name.startswith("H11")][0])
    fc = api.predict(own, enemy, n=3, seed=0, params={"engine": "turn"})
    p = fc.provenance
    assert fc.engine_path == "deterministic_law" and p["engine"].startswith("lab_engine")
    assert p["cells_by_level"]["measured"] and "G_w_pair Inf T10FC2->Inf T9" in p["cells"]
    pair_rows = p["sources"]["G_w_pair Inf T10FC2->Inf T9"]
    assert len(pair_rows) == 1 and pair_rows[0].startswith("H11_")             # the cell was solved from H11 alone
    assert "confident_headline_allowed" in p and p["confident_headline_allowed"] is False   # stored, not displayed
    d = serialize.forecast_to_dict(fc)
    assert "provenance" not in d and "provenance" not in str(d.keys())


def test_an_abstain_carries_the_router_guard_as_a_provenance_rule():
    _d, own, enemy = tl._load(tl.AV_PATHS[0])
    fc = api.predict(own, enemy, n=3, seed=0, params={"engine": "turn"})
    assert fc.engine_path != "deterministic_law" and "loser_clock_unsupported" in fc.engine_note
    rules = fc.provenance["rules"]
    assert rules["router validity guard: loser_clock_unsupported (no validated winner)"] == "ASSUMED"
    assert fc.provenance["all_rules_measured"] is False


def test_off_the_routers_domain_there_is_no_provenance():
    att, dfn = tr._farseer_confident()
    fc = api.predict(att, dfn, n=3, seed=0, params={"engine": "turn", "deterministic_router": False})
    assert fc.provenance is None


# ----------------------------------------------------------------------------------------------- eval-R1 conditions
def _plain(role, tier, n, panel, hero=None):
    """An Infantry-only scouted profile (the eval-R1 sweep's builder)."""
    from wos_sim.predictor.profiles import ClassQuality, SideProfile
    cls3 = ("Infantry", "Lancer", "Marksman")
    kw = dict(role=role, troops_total=n, stats_mode="scouted",
              formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
              formation_counts={"Infantry": float(n), "Lancer": 0.0, "Marksman": 0.0},
              quality={c: ClassQuality(tier=tier, fc=1) for c in cls3},
              panel={("Infantry", s): v for s, v in panel.items()}, panel_is_final=True)
    if hero:
        kw["lead_heroes"] = {"Infantry": hero}
    return SideProfile(**kw)


_BASE = {"Attack": 1.0, "Defense": 1.0, "Lethality": 0.5, "Health": 0.5}
_ONE = {"Attack": 1.8, "Defense": 1.0, "Lethality": 1.8, "Health": 0.5}
#: CLASS (a), HP-mode attrition: N Infantry against ONE unit -- three members of the 329 the eval-R1 sweep
#: found (163 count_dealer_clock_unvalidated + 166 gatot_kit_unmeasured_inf_dealer at master)
CLASS_A = [
    ("N2 v 1 no hero", Matchup(_plain("rally", 1, 2, _BASE), _plain("garrison", 1, 1, _ONE)),
     "count_dealer_clock_unvalidated"),
    ("1 v N2 no hero", Matchup(_plain("rally", 1, 1, _ONE), _plain("garrison", 1, 2, _BASE)),
     "count_dealer_clock_unvalidated"),
    ("N2 v 1 Gatot", Matchup(_plain("rally", 1, 2, _BASE), _plain("garrison", 1, 1, _ONE, hero="Gatot")),
     "gatot_kit_unmeasured_inf_dealer"),
]


@pytest.mark.parametrize("name,m,flag", CLASS_A, ids=[c[0] for c in CLASS_A])
def test_class_a_the_reason_is_read_from_the_clocks_the_note_quotes(name, m, flag, monkeypatch):
    """RULE A: the two-sided HP-mode battle is won by the ONE unit (the N side loses output as its troops die),
    but the independent clocks the note quotes make the N side the faster one -- the reason names the side
    those clocks make the winner / the naive clock that decides, exactly as at master; the battle's verdict
    is a provenance flag only."""
    fc, note, prov = router._try_deterministic_ex(m)
    assert fc is None and f"abstained: {flag}" in note
    flips = [f for f in prov["flags"] if f.startswith("router reads the clocks (R1 rule A)")]
    assert len(flips) == 1
    att_n = sum(u for u in m.own.formation_counts.values()) if m.own_is_attacker else \
        sum(u for u in m.enemy.formation_counts.values())
    n_side = "attacker" if att_n > 1 else "defender"
    one_side = "defender" if n_side == "attacker" else "attacker"
    assert f"battle gives {one_side}" in flips[0]                     # HP mode: the one unit wins the battle
    t_def = int(note.split("defender army dead at turn ")[1].split(",")[0])
    t_att = int(note.split("attacker army dead at turn ")[1].split(" ")[0])
    assert (t_def <= t_att) == (n_side == "attacker")                  # the quoted clocks: the N side is faster
    closed = api.predict_deterministic_battle
    monkeypatch.setattr(api, "predict_lab_battle", lambda a, d, **kw: closed(a, d, **kw))
    assert router._try_deterministic(m) == (None, note)                # identical to master's output


def _ahmose_tank(dh):
    """eval-R1 perf_check3: 1 x T1 Infantry (no hero) into ONE T7 Infantry with Ahmose (AV01's levels) and a
    +dh x 100 % Defense / Health panel: a lab-kit target, a 5-turn damage-taken cycle."""
    import dataclasses
    from wos_sim.predictor.profiles import ClassQuality
    _d, own, enemy = tl._load(tl.AV_PATHS[0])
    cls3 = ("Infantry", "Lancer", "Marksman")
    tank = dataclasses.replace(enemy, troops_total=1, formation_counts={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
                               quality={c: ClassQuality(tier=7, fc=1) for c in cls3},
                               panel={("Infantry", "Attack"): 1.0, ("Infantry", "Defense"): dh,
                                      ("Infantry", "Lethality"): 1.0, ("Infantry", "Health"): dh})
    weak = dataclasses.replace(own, lead_heroes={}, quality={c: ClassQuality(tier=1, fc=1) for c in cls3},
                               panel={("Infantry", s): 0.0 for s in ("Attack", "Defense", "Lethality", "Health")})
    return Matchup(weak, tank)


def test_class_b_a_lab_kit_clock_past_20000_turns_is_the_true_clock(monkeypatch):
    """CLASS (b): the closed form's DamageTakenSchedule.advance stops at 20,000 turns and prints 20001; the lab
    engine jumps whole damage-taken periods exactly and quotes the true clock (here 49,645 turns, equal to
    turn-by-turn stepping).  Only that number in the abstain note differs."""
    from wos_sim.formula_research.lab_engine import engine as eng
    m = _ahmose_tank(5.0)
    _fc, note = router._try_deterministic(m)
    assert "defender army dead at turn 49645," in note
    with monkeypatch.context() as mp:
        mp.setattr(eng, "_fast_forward", lambda d, Y, turn, packet, limit:
                   None if packet is not None and packet[1] <= 0 else 0)
        assert router._try_deterministic(m)[1] == note                 # stepping every turn: the same clock
    closed = api.predict_deterministic_battle
    monkeypatch.setattr(api, "predict_lab_battle", lambda a, d, **kw: closed(a, d, **kw))
    _fc2, note_cf = router._try_deterministic(m)
    assert "defender army dead at turn 20001," in note_cf
    assert note_cf.replace("turn 20001,", "turn 49645,") == note


def test_the_plus_4000_percent_ahmose_input_returns_in_under_a_second():
    import time
    m = _ahmose_tank(40.0)
    t0 = time.perf_counter()
    _fc, note = router._try_deterministic(m)
    assert time.perf_counter() - t0 < 1.0
    assert "defender army dead at turn 2318129," in note                # eval-R1 stepped it: 2,318,129 turns


def test_every_router_input_returns_in_under_a_second():
    import time
    slow = []
    for k, m in INPUTS:
        t0 = time.perf_counter()
        router._try_deterministic(m)
        dt = time.perf_counter() - t0
        if dt >= 1.0:
            slow.append((k, round(dt, 2)))
    assert not slow, slow


def test_an_independent_clock_past_any_loop_limit_is_exact():
    # 1 weak T1 Infantry against 4 strong T6: the 4-unit side wins at once; the weak unit's clock on them is the
    # closed form's 49,055 turns -- the lab engine's one-direction clock jumps exactly over constant-damage turns
    T = tl.TestRouterDomain
    att = router._army_for_side(T._plain_side("rally", 1, 1, T.WEAK))
    dfn = router._army_for_side(T._plain_side("garrison", 6, 4, T.STRONG))
    lab = api.predict_lab_battle([att[0]], [dfn[0]])
    cf = api.predict_deterministic_battle([att[0]], [dfn[0]], count_law="linear_unless_gatot")
    assert lab["def_deaths"] == cf["def_deaths"] and lab["def_deaths"][-1][0] == 49055
    assert lab["att_deaths"] == cf["att_deaths"]
    assert lab["winner"] == cf["winner"] == "defender"
