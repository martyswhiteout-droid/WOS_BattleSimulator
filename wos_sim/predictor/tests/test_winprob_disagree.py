"""Decisive-disagree branch of the displayed win% (winprob.hybrid_win_prob_ex),
reworked 2026-10-01 after the two real decisive disagreements on record
(RAW_04, RAW_05: joiner-folded strength index says own wins, the turn engine
says own loses, both were real losses) read 0.976 / 0.991 unflagged.

Locks three properties:
  1. A troop-driven disagreement (small joiner share) never drifts to the
     strength sigmoid: the displayed value stays inside the near-even display
     range and carries the coin-flip badge (badge follows the number).
  2. A joiner-driven disagreement keeps its override: a deficit the simulation
     is blind to is an unflagged underdog (< 0.25).
  3. The badge rule is exact on every decisive-disagree outcome: near_even is
     True iff |p - 0.5| < DAMP / 2.

REWRITTEN 2026-10-02 (hero stat skills add in one pile, outside every panel,
at face value - GAME_RULES.md s.6t; PATCH_NOTES.md). The three properties were
pinned on the engine's own outputs: RAW_04 / RAW_05 as the real "troop-driven"
disagreements and Scenario_1 (0 vs 4 joiners) as the "joiner-driven" one. Both
premises moved with the engine:
  * the display now folds the CAPTAINS' stat skills (hero skills are in no
    panel), the strength index and the simulation agree on RAW_04 / RAW_05, and
    neither is a disagreement any more (they are flagged coin flips, below 0.5);
  * the simulation is no longer blind to joiners: it was only because mod_gamma
    compressed a joiner's +25 % stat skill to +7 %. At face value it calls the
    0-vs-4 deficit itself (own wins 0-5 %), so that fixture leaves this branch.
NOTE: none of the 13 real anchors and not Scenario_1 reach decisive_disagree any more (only
the synthetic own-troop sweep of Gen15_50_10_40 in test_winprob_stability does), so the
rule is exercised by monkeypatching winprob.effective_ratio (tests 1-3 below); the branch
has no real-battle witness.
The branch rules themselves are untouched, so properties 1-3 are now tested on
the rule (hybrid_win_prob_ex with a controlled strength ratio) instead of on
whichever scenario happens to land on the branch, and the two real anchors keep
the guard that matters: never a confident-wrong silent call.
"""
import types

import pytest

from wos_sim.normalize_reports import golden_anchors
from wos_sim.predictor import api, winprob
from wos_sim.predictor.serialize import profile_from_dict


def _predict(own_d, enemy_d):
    return api.predict(profile_from_dict(own_d), profile_from_dict(enemy_d),
                       n=40, seed=4471, params={"engine": "turn"})


def _anchor(aid):
    for bid, sides, exp in golden_anchors():
        if bid == aid:
            return sides, exp
    pytest.skip(f"golden anchor {aid} absent")


def _hybrid(monkeypatch, ratio, p_turn, stability, r_blind, blind_near_even=False):
    """hybrid_win_prob_ex with a controlled own/enemy strength ratio (attacker = own)."""
    monkeypatch.setattr(winprob, "effective_ratio", lambda con: ratio)
    con = types.SimpleNamespace(own_is_attacker=True)
    return winprob.hybrid_win_prob_ex(con, p_turn, blind_near_even=blind_near_even,
                                      stability=stability, r_blind_own=r_blind)


def test_troop_driven_disagreement_is_hedged_not_confident_wrong(monkeypatch):
    """The index says own wins decisively (x1.40) while the simulation says own
    loses (hold 0.20); almost all of the gap is troops (joiner-blind x1.38), which
    the simulation DID see, so its contrary call is informative: the displayed
    value stays inside the near-even display range and carries the badge."""
    res = _hybrid(monkeypatch, ratio=1.40, p_turn=0.20, stability=0.50, r_blind=1.38)
    assert res["branch"] == "decisive_disagree"
    assert res["joiner_share"] < 0.1
    assert res["near_even"]
    assert abs(res["p"] - 0.5) < winprob.DAMP / 2.0, res["p"]
    assert res["p"] < 0.75


def test_joiner_driven_disagreement_keeps_the_override(monkeypatch):
    """The index says own is the underdog (x0.80) while the simulation calls own
    the winner (hold 1.00); the gap is ~87 % joiners (joiner-blind x0.97), the part
    the simulation is blind to, so the strength override stands: an unflagged
    underdog, OUTSIDE the near-even display range."""
    res = _hybrid(monkeypatch, ratio=0.80, p_turn=1.00, stability=0.50, r_blind=0.97)
    assert res["branch"] == "decisive_disagree"
    assert res["joiner_share"] > 0.8
    assert not res["near_even"]
    assert abs(res["p"] - 0.5) >= winprob.DAMP / 2.0
    assert res["p"] < 0.25


def test_badge_follows_the_number_on_every_disagree_outcome(monkeypatch):
    """Over a grid of ratios, hold rates, stabilities and joiner-blind ratios, every
    outcome on the decisive-disagree branch has the badge the display range implies:
    near_even iff |p - 0.5| < DAMP / 2."""
    seen = 0
    for ratio in (0.55, 0.65, 0.75, 0.80, 1.25, 1.40, 1.60, 1.90):
        for p_turn in (0.0, 0.2, 0.8, 1.0):
            for stability in (0.0, 0.3, 0.5, 0.7, 1.0):
                for r_blind in (0.70, 0.97, 1.00, 1.30):
                    res = _hybrid(monkeypatch, ratio, p_turn, stability, r_blind)
                    if res["branch"] != "decisive_disagree":
                        continue
                    seen += 1
                    hedged = abs(res["p"] - 0.5) < winprob.DAMP / 2.0
                    assert res["near_even"] == hedged, (ratio, p_turn, stability, r_blind, res["p"])
    assert seen >= 100, f"the grid must exercise the branch, saw {seen}"


@pytest.mark.parametrize("aid", ["RAW_04", "RAW_05"])
def test_real_losses_never_read_confident_wrong(aid):
    """RAW_04 / RAW_05 are real losses. Until 2026-10-02 they were the two real
    decisive disagreements (displayed 0.976 / 0.991 unflagged in 2026-09, 0.532 /
    0.511 flagged after the 2026-10-01 rework). With the captains' stat skills in the
    display fold the strength index and the simulation agree that own loses: no
    disagreement, a flagged coin flip well below the confident range."""
    sides, exp = _anchor(aid)
    assert exp["real_winner"] == "enemy"
    fc = _predict(sides["own"], sides["enemy"])
    assert fc.display_branch != "decisive_disagree", fc.display_branch
    assert fc.near_even and fc.confidence == "coin_flip"
    assert fc.p_win.p < 0.75, f"{aid} must never read confident-wrong again: {fc.p_win.p:.3f}"
