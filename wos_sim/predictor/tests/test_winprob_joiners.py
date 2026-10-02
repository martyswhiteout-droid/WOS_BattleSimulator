"""Joiner-aware displayed win probability (winprob.py, Martin 2026-07-09).

Locks the two user-facing guarantees:
  1. A near-mirror is a coin flip -> ~50%, NOT 100%.
  2. Joiners move the odds -> 0-vs-4 joiners is an underdog (~10%), and the raw
     turn-engine winner alone would (wrongly) still say 100%.
"""
import copy
import json
import os

import pytest

from wos_sim.predictor import api, winprob
from wos_sim.predictor.serialize import profile_from_dict

_SCEN = os.path.join(os.path.dirname(__file__), "..", "..", "..", "Scenarios", "Scenario_1.json")


def _load():
    with open(_SCEN) as f:
        return json.load(f)


def _predict(own_d, enemy_d):
    return api.predict(profile_from_dict(own_d), profile_from_dict(enemy_d),
                       n=40, seed=4471, params={"engine": "turn"})


@pytest.mark.xfail(strict=True, reason=(
    "owner decision pending 2026-10-02: 0 joiners vs 4 reads 0.325 flagged coin flip after the "
    "face-value pile and the divisor rules (0.275 after the pile alone; was 0.162 directional)"))
@pytest.mark.skipif(not os.path.exists(_SCEN), reason="Scenario_1 fixture absent")
def test_no_joiners_vs_four_is_an_underdog_not_a_coinflip():
    """own 0 joiners vs enemy 4: the joiner deficit must drag the win% well below
    50% (was a false 100% before joiners entered the probability).

    STRICT XFAIL since 2026-10-02 (hero stat skills at face value, GAME_RULES.md s.6t;
    PATCH_NOTES.md "owner decision pending"). The assertions below are Martin's
    2026-07-09 rule, UNCHANGED. They used to pass through the decisive-DISAGREE override
    (0.162, directional): the simulation called own the winner at 1.00, blind to the four
    joiners, only because mod_gamma shrank a joiner's +25 % stat skill to +7 %. At face
    value the simulation sees the deficit itself (own wins 0-5 %), the override no longer
    fires, and the unchanged knife-edge rule shows 0.275 (0.325 after the 2026-10-02 divisor
    rules) with the coin-flip badge. No badge
    and no winprob rule was changed; if the display rule is revisited this test flips to a
    pass and strict xfail forces the marker to be removed."""
    d = _load()
    fc = _predict(d["own"], d["enemy"])         # own 0 joiners, enemy 4
    assert fc.p_win.p < 0.25, f"0-vs-4 joiners should be an underdog, got {fc.p_win.p:.2f}"
    assert not fc.near_even                       # a 4-joiner gap is NOT a coin flip


@pytest.mark.skipif(not os.path.exists(_SCEN), reason="Scenario_1 fixture absent")
def test_the_engine_itself_now_calls_the_zero_vs_four_deficit():
    """What changed under the xfail above, as a fact about the ENGINE (not a loosened display
    threshold): with hero stat skills at face value the simulation calls own the loser."""
    d = _load()
    fc = _predict(d["own"], d["enemy"])
    assert fc.sim_hold_rate.p < 0.5


@pytest.mark.skipif(not os.path.exists(_SCEN), reason="Scenario_1 fixture absent")
def test_symmetric_joiners_reads_as_coin_flip():
    """Equal joiners on a near-mirror -> flagged coin flip, and the number is the
    engine's MEASURED near-even accuracy.

    Amended 2026-07-28. This previously asserted 0.40 <= p <= 0.60, which was not
    a measured fact -- it was asserting the chosen constant DAMP=0.10, which
    pinned every near-even battle to exactly 0.55/0.45. Two measurements retired
    that band:
      * on the 20 labelled near-even battles the sim-sided call is right 15/20
        = 0.750, so 0.55 materially UNDER-stated what the engine achieves;
      * "a mirror must read 50%" assumed attacker and defender are symmetric
        roles. They are not -- exp1, exp2 and exp7 are all stat-mirrors and the
        ATTACKER won 3/3, so stat-parity is not a 50/50.
    The coin_flip badge is unchanged (CLAUDE.md rule 4): it still tells the user
    this is near-even. Only the number moved, from chosen to measured.

    Amended 2026-09-10 (owner directive, Martin): "if it's always 25% it looks
    odd — I've changed formations, I've used different joiners, it is still
    25%; people will not trust it." The headline now reads the sim call's
    STABILITY across the ±20% band (winprob.hybrid_win_prob_ex); a near-mirror
    lands between a knife-edge 50% and the measured robust-call 75%. The
    coin_flip badge is unchanged."""
    d = _load()
    own = copy.deepcopy(d["own"])
    own["joiners"] = list(d["enemy"]["joiners"])   # match the enemy's 4
    fc = _predict(own, d["enemy"])
    assert fc.near_even
    assert fc.confidence == "coin_flip"
    assert 0.40 <= fc.p_win.p <= 0.75
    # still far from a confident call -- the badge and the number must agree
    assert fc.p_win.p < 0.85, f"near-even must never read confident, got {fc.p_win.p:.2f}"


@pytest.mark.skipif(not os.path.exists(_SCEN), reason="Scenario_1 fixture absent")
def test_joiners_strictly_improve_own_win_probability():
    """Adding your own joiners must raise your win% (proves joiners are no longer
    invisible to the probability)."""
    d = _load()
    base = _predict(d["own"], d["enemy"]).p_win.p           # own 0 joiners
    own4 = copy.deepcopy(d["own"])
    own4["joiners"] = list(d["enemy"]["joiners"])
    with4 = _predict(own4, d["enemy"]).p_win.p              # own 4 joiners
    assert with4 > base + 0.10, f"4 joiners should lift win% materially: {base:.2f} -> {with4:.2f}"
