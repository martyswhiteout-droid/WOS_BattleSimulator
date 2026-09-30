"""Decisive-disagree branch of the displayed win% (winprob.hybrid_win_prob_ex),
reworked 2026-10-01 after the two real decisive disagreements on record
(RAW_04, RAW_05: joiner-folded strength index says own wins, the turn engine
says own loses, both were real losses) read 0.976 / 0.991 unflagged.

Locks three properties:
  1. A troop-driven disagreement (small joiner share) never drifts to the
     strength sigmoid: the displayed value stays inside the near-even display
     range and carries the coin-flip badge (badge follows the number).
  2. A joiner-driven disagreement keeps its override: 0-vs-4 joiners is an
     unflagged underdog (test_winprob_joiners locks the < 0.25 value).
  3. The badge rule is exact on every decisive-disagree battle: near_even is
     True iff |p - 0.5| < DAMP / 2.
"""
import json
import os

import pytest

from wos_sim.normalize_reports import golden_anchors
from wos_sim.predictor import api, winprob
from wos_sim.predictor.serialize import profile_from_dict

_SCEN = os.path.join(os.path.dirname(__file__), "..", "..", "..", "Scenarios", "Scenario_1.json")


def _predict(own_d, enemy_d):
    return api.predict(profile_from_dict(own_d), profile_from_dict(enemy_d),
                       n=40, seed=4471, params={"engine": "turn"})


def _anchor(aid):
    for bid, sides, exp in golden_anchors():
        if bid == aid:
            return sides, exp
    pytest.skip(f"golden anchor {aid} absent")


@pytest.mark.parametrize("aid", ["RAW_04", "RAW_05"])
def test_real_troop_driven_disagreement_is_hedged_not_confident_wrong(aid):
    """RAW_04 / RAW_05 are real losses the turn engine calls (0.20 / 0.25) while
    the strength index says own wins decisively with a joiner share <= 0.08.
    Before 2026-10-01 they displayed 0.976 / 0.991 unflagged (silent misses).
    They must now sit inside the near-even display range and be flagged."""
    sides, exp = _anchor(aid)
    assert exp["real_winner"] == "enemy"
    fc = _predict(sides["own"], sides["enemy"])
    assert fc.display_branch == "decisive_disagree", fc.display_branch
    assert fc.near_even and fc.confidence == "coin_flip"
    assert abs(fc.p_win.p - 0.5) < winprob.DAMP / 2.0, fc.p_win.p
    assert fc.p_win.p < 0.75, f"{aid} must never read confident-wrong again: {fc.p_win.p:.3f}"


@pytest.mark.skipif(not os.path.exists(_SCEN), reason="Scenario_1 fixture absent")
def test_joiner_driven_disagreement_keeps_the_override():
    """0 vs 4 joiners: the gap is ~87% joiner-driven, the sim is blind to it
    (calls own the winner), so the strength override stands and the value is
    OUTSIDE the near-even display range -> directional, not a coin flip."""
    with open(_SCEN) as f:
        d = json.load(f)
    fc = _predict(d["own"], d["enemy"])
    assert fc.display_branch == "decisive_disagree", fc.display_branch
    assert not fc.near_even and fc.confidence == "directional"
    assert abs(fc.p_win.p - 0.5) >= winprob.DAMP / 2.0
    assert fc.p_win.p < 0.25


def test_badge_follows_the_number_on_every_disagree_anchor():
    """On every golden anchor that takes the decisive-disagree branch the badge
    is exactly the display-range rule: near_even iff |p - 0.5| < DAMP / 2."""
    seen = 0
    for bid, sides, exp in golden_anchors():
        fc = _predict(sides["own"], sides["enemy"])
        if fc.display_branch != "decisive_disagree":
            continue
        seen += 1
        hedged = abs(fc.p_win.p - 0.5) < winprob.DAMP / 2.0
        assert fc.near_even == hedged, (bid, fc.p_win.p, fc.near_even)
    assert seen >= 2, "expected RAW_04 and RAW_05 on the disagree branch"
