"""Tiers above T10 in the production army engine (pvp_turn_engine, engine="turn"), and Wayne S1 copies.

Owner approval 2026-10-19 to carry the MEASURED tier steps (`wos_sim/tier_steps.py`, committed 1887129) in production.
Above T10 a troop fights on the T10 base of its class and Fire Crystal level (construct.tier_base), the tier-power
divisor is held at T10 (troop_catalog.held_tier_power), and every hit is x the dealer's net step and / the struck
stack's net step (pvp_turn_engine._tier_step, applied in _damage_for). Labels and sources are in tier_steps.STEPS:
Infantry dealers MEASURED (1C, B00007-B00009); every other cell SUPPORTED on the lab engine's rule C
(tier_steps.CONDITION). Nothing here is fitted to a real army battle.

Wayne S1 ("all troops launch an extra attack every 4 turns"): copies ADD. MEASURED 2026-10-17 (8C, B00026) and
2026-10-09 (M08): a second copy adds 0.725 / 0.749 of the first, so one shared status (x1.0) is REJECTED; the measured
shortfall below 2 x is read as copies of different skill levels (SUPPORTED, the levels are unread). Production has no
joiner skill levels (catalog level 5), so its copies add equally: each copy fires its own packets.
"""
from __future__ import annotations

import math
import random

import pytest

from wos_sim import pvp_turn_engine as te
from wos_sim import tier_steps
from wos_sim.models import StatType, TroopType
from wos_sim.predictor import construct, winprob
from wos_sim.predictor.profiles import ClassQuality, Matchup, SideProfile
from wos_sim.troop_catalog import TIER_POWER, held_tier_power, interpolated_tier_power, troop_base_stats

INF, LAN, MAR = TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN
CLASSES = ("Infantry", "Lancer", "Marksman")
STATS = ("Attack", "Defense", "Lethality", "Health")


def _profile(role, *, tier=10, fc=0, formation=None, n=300_000, panel=5.0, panel_over=None,
             leads=None, joiners=(), tiers=None):
    formation = formation or {"Infantry": 0.4, "Lancer": 0.3, "Marksman": 0.3}
    tiers = tiers or {}
    pan = {(c, s): panel for c in CLASSES for s in STATS}
    pan.update(panel_over or {})
    return SideProfile(
        role=role, troops_total=n, panel=pan, formation=formation,
        quality={c: ClassQuality(tier=tiers.get(c, tier), fc=fc, t12_stack=0) for c in CLASSES},
        lead_heroes=dict(leads or {}), joiners=list(joiners), widgets_in_panel=True)


def _battle(rally, garrison, *, max_turns=1500, seed=11):
    con = construct.build(Matchup(rally, garrison), apply_legacy_skills=False)
    defs = te.skill_defs_from_matchup(con)
    return con, te.simulate_turns(con.attacker_units, con.defender_units, defs,
                                  rng=random.Random(seed), max_turns=max_turns)


def _turn1_kills(res, side="defender"):
    return sum(res.turn_log[0].casualties[side].values())


# =========================================================================== the base and the held power
@pytest.mark.parametrize("troop", [INF, LAN, MAR])
@pytest.mark.parametrize("fc", [0, 5, 10])
def test_tier_base_holds_at_the_t10_base_above_t10(troop, fc):
    t10 = troop_base_stats(10, fc, troop)
    for tier in (10.5, 11, 11.5, 12):
        assert construct.tier_base(tier, fc, troop) == t10
    # at and below T10 nothing moved: T10 exact, 9.5 the old linear interpolation of T9 / T10
    assert construct.tier_base(10, fc, troop) == t10
    t9 = troop_base_stats(9, fc, troop)
    assert construct.tier_base(9.5, fc, troop) == {s: t9[s] * 0.5 + t10[s] * 0.5 for s in t10}


def test_tier_power_is_held_at_t10_above_t10():
    # what the unheld divisor read: T10.5 = 73, T11 = T11.5 = T12 = 80 (the interpolation clamps at 11, so
    # TIER_POWER[12] = 178 was never reached); held: 66 for all of them
    assert TIER_POWER[10] == 66 and TIER_POWER[11] == 80 and TIER_POWER[12] == 178
    assert [interpolated_tier_power(t) for t in (10.5, 11, 11.5, 12)] == [73.0, 80.0, 80.0, 80.0]
    assert [held_tier_power(t) for t in (10.5, 11, 11.5, 12)] == [66.0, 66.0, 66.0, 66.0]
    for t in (1, 3.5, 6, 7.5, 9, 9.5, 10):
        assert held_tier_power(t) == interpolated_tier_power(t)


# =========================================================================== dealers
def _dealer_pair(cls, lo, hi, fc=0):
    """Same panels, same enemy, same seed; only the dealer side's tier changes. The dealer side is one class."""
    form = {c: (1.0 if c == cls else 0.0) for c in CLASSES}
    enemy = _profile("garrison", tier=10, fc=fc, formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0},
                     n=10_000_000)
    _c, r_lo = _battle(_profile("rally", tier=lo, fc=fc, formation=form, n=100_000), enemy, max_turns=3)
    _c, r_hi = _battle(_profile("rally", tier=hi, fc=fc, formation=form, n=100_000), enemy, max_turns=3)
    return _turn1_kills(r_hi) / _turn1_kills(r_lo)


@pytest.mark.parametrize("cls,lo,hi,step", [
    ("Infantry", 11, 12, 1.183), ("Infantry", 10, 11, 1.172),     # MEASURED (1C)
    ("Lancer", 10, 11, 1.180), ("Lancer", 11, 12, 1.172),         # SUPPORTED (1H)
    ("Marksman", 10, 11, 1.168), ("Marksman", 11, 12, 1.169),     # SUPPORTED (1F)
])
def test_a_dealer_tier_step_multiplies_kills_per_turn_by_the_measured_step(cls, lo, hi, step):
    ratio = _dealer_pair(cls, lo, hi)
    assert ratio == pytest.approx(step, rel=0.01)          # the spec: within 1 %
    assert ratio == pytest.approx(step, rel=1e-9)          # and in fact exactly the table value


def test_a_dealer_half_tier_sits_at_the_geometric_mean():
    assert _dealer_pair("Infantry", 10, 10.5) == pytest.approx(math.sqrt(1.172), rel=1e-9)
    assert _dealer_pair("Infantry", 11, 11.5) == pytest.approx(math.sqrt(1.183), rel=1e-9)


def test_a_dealer_at_fire_crystal_10_steps_the_same_way():
    """The FC-gated troop skills are the same at T11 and T12 for one FC level, so the step is still the only change."""
    assert _dealer_pair("Infantry", 11, 12, fc=10) == pytest.approx(1.183, rel=0.01)


# =========================================================================== victims
_WEAK = {(c, s): -0.99 for c in CLASSES for s in ("Attack", "Lethality")}


def _victim_turns(cls, tier, n_victim):
    """Turns a single-class victim side (tier `tier`) lasts against a small Infantry T10 dealer that it barely hurts."""
    victim = _profile("garrison", tier=tier, formation={c: (1.0 if c == cls else 0.0) for c in CLASSES},
                      n=n_victim, panel_over=_WEAK)
    dealer = _profile("rally", tier=10, formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0}, n=2_000)
    _c, res = _battle(dealer, victim)
    assert res.winner == "A" and res.turns < 1500
    return res.turns


@pytest.mark.parametrize("cls,lo,hi,step,n_victim", [
    ("Infantry", 10, 11, 1.180, 40_000), ("Infantry", 11, 12, 1.174, 40_000),   # SUPPORTED (1G)
    ("Marksman", 10, 11, 1.172, 40_000),                                        # SUPPORTED (1E)
])
def test_a_victim_tier_step_multiplies_its_turns_by_the_measured_step(cls, lo, hi, step, n_victim):
    t_lo, t_hi = _victim_turns(cls, lo, n_victim), _victim_turns(cls, hi, n_victim)
    assert t_lo > 300                                      # long enough that one turn of rounding is < 0.4 %
    assert t_hi / t_lo == pytest.approx(step, rel=0.01)


@pytest.mark.parametrize("cls,lo,hi,step", [
    ("Infantry", 10, 11, 1.180), ("Infantry", 11, 12, 1.174), ("Marksman", 10, 11, 1.172),
    ("Lancer", 10, 11, 1.179), ("Lancer", 11, 12, 1.185), ("Marksman", 11, 12, 1.182),
])
def test_a_victim_tier_step_divides_the_damage_it_takes(cls, lo, hi, step):
    form = {c: (1.0 if c == cls else 0.0) for c in CLASSES}
    dealer = _profile("rally", tier=10, formation={"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0}, n=100_000)
    _c, r_lo = _battle(dealer, _profile("garrison", tier=lo, formation=form, n=10_000_000), max_turns=3)
    _c, r_hi = _battle(dealer, _profile("garrison", tier=hi, formation=form, n=10_000_000), max_turns=3)
    assert _turn1_kills(r_lo) / _turn1_kills(r_hi) == pytest.approx(step, rel=1e-9)


def test_a_victim_half_tier_sits_at_the_geometric_mean():
    form = {"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0}
    dealer = _profile("rally", tier=10, formation=form, n=100_000)
    _c, r10 = _battle(dealer, _profile("garrison", tier=10, formation=form, n=10_000_000), max_turns=3)
    _c, r105 = _battle(dealer, _profile("garrison", tier=10.5, formation=form, n=10_000_000), max_turns=3)
    assert _turn1_kills(r10) / _turn1_kills(r105) == pytest.approx(math.sqrt(1.180), rel=1e-9)


# =========================================================================== nothing moves at or below T10
def _golden_matchup():
    rally = _profile("rally", fc=5, tiers={"Infantry": 10, "Lancer": 10, "Marksman": 9.5},
                     leads={"Infantry": "Gatot", "Lancer": "Jessie", "Marksman": "Cara"}, joiners=["Wayne", "Jessie"])
    garrison = _profile("garrison", fc=5, panel=5.3, tiers={"Infantry": 10, "Lancer": 9.5, "Marksman": 10},
                        leads={"Infantry": "Elif", "Lancer": "Dominic", "Marksman": "Vulcanus"}, joiners=["Wayne"])
    return rally, garrison


def test_a_t10_battle_is_byte_identical_to_the_engine_before_the_tier_steps():
    """Pinned on 3cb737d (before this change), seed 7: winner, turns and every casualty float, exactly."""
    rally, garrison = _golden_matchup()
    con, res = _battle(rally, garrison, seed=7)
    assert (res.winner, res.turns) == ("D", 7)
    assert {t.value: v for t, v in res.a_incap.items()} == {
        "Infantry": 119999.99999999997, "Lancer": 90000.0, "Marksman": 90000.0}
    assert {t.value: v for t, v in res.d_incap.items()} == {
        "Infantry": 104416.84091455211, "Lancer": 1627.720266628362, "Marksman": 42399.42898149968}
    defs = te.skill_defs_from_matchup(con)
    assert winprob.effective_ratio(con) == 0.9497377309102787
    assert winprob.joiner_blind_ratio(con, defs) == 0.8982064897621124


def test_the_step_is_one_at_or_below_t10():
    for cls in CLASSES:
        for role in ("dealer", "victim"):
            for t in (1, 6, 9.5, 10):
                assert tier_steps.factor(cls, t, role) == 1.0
    assert te._tier_step(INF, 10.0, MAR, 9.5) == 1.0


# =========================================================================== the display fold follows
def test_the_strength_index_carries_the_steps_above_t10():
    """winprob._eff_index: offence x the dealer factor, toughness x the victim factor (n x (off x tough)^(1/4))."""
    form = {"Infantry": 1.0, "Lancer": 0.0, "Marksman": 0.0}
    enemy = _profile("garrison", tier=10, formation=form)
    r10 = winprob.effective_ratio(construct.build(Matchup(_profile("rally", tier=10, formation=form), enemy),
                                                  apply_legacy_skills=False))
    r12 = winprob.effective_ratio(construct.build(Matchup(_profile("rally", tier=12, formation=form), enemy),
                                                  apply_legacy_skills=False))
    expected = ((1.172 * 1.183) * (1.180 * 1.174)) ** 0.25
    assert r12 / r10 == pytest.approx(expected, rel=1e-9)


# =========================================================================== Wayne S1 copies add
def _wayne_turn4(k):
    # T6 troops: no tier-gated troop proc (Ambusher T7+, Volley, Crystal Lance). Every skill draws from the one seeded
    # stream in skill order (a Wayne copy draws even at p = 1), so with procs present an extra Wayne would shift the
    # later rolls and the turn-4 difference would carry a proc, not just the copies.
    rally = _profile("rally", tier=6, joiners=["Wayne"] * k)
    garrison = _profile("garrison", tier=10, n=10_000_000, panel_over=_WEAK)
    _c, res = _battle(rally, garrison, max_turns=4)
    assert len(res.turn_log) == 4
    return _turn1_kills(res), sum(res.turn_log[3].casualties["defender"].values()), res


def test_wayne_s1_copies_add_two_copies_twice_one_three_copies_three_times():
    base1, t4_0, _r = _wayne_turn4(0)
    added = []
    for k in (1, 2, 3):
        b1, t4, res = _wayne_turn4(k)
        assert b1 == pytest.approx(base1, rel=1e-12)       # turns 1-3: Wayne has not fired, nothing differs
        added.append(t4 - t4_0)
    assert added[0] > 0.0
    assert added[1] == pytest.approx(2.0 * added[0], rel=1e-9)
    assert added[2] == pytest.approx(3.0 * added[0], rel=1e-9)
    # the same as added fractions of the attacker's normal damage on turn 4
    frac = [a / t4_0 for a in added]
    assert frac[1] == pytest.approx(2.0 * frac[0], rel=1e-9) and frac[2] == pytest.approx(3.0 * frac[0], rel=1e-9)


def test_each_wayne_copy_is_its_own_skill_and_fires_at_turns_4_and_8():
    rally = _profile("rally", tier=6, joiners=["Wayne"] * 3)
    con = construct.build(Matchup(rally, _profile("garrison", tier=10, n=10_000_000, panel_over=_WEAK)),
                          apply_legacy_skills=False)
    defs = te.skill_defs_from_matchup(con)
    res = te.simulate_turns(con.attacker_units, con.defender_units, defs, rng=random.Random(11), max_turns=8)
    assert len(res.turn_log) == 8
    waynes = [s for s in defs if s.owner == "Wayne"]
    assert len(waynes) == 3 and len({s.ordinal for s in waynes}) == 3
    for s in waynes:
        assert s.deals_damage and not s.is_passive
        # every row is a direct-damage row, so no copy ever enters the shared-status merge (_status_key)
        assert not te._skill_has_modifier_rows(s)
        assert not te._should_track_active_effect(s, {})
        # turns 4 and 8, one trigger per living class each time (each class fires its own row): 2 x 3
        assert s.triggers == 6
        assert s.kills > 0.0
    kills = [s.kills for s in waynes]
    assert kills[1] == pytest.approx(kills[0], rel=1e-12) and kills[2] == pytest.approx(kills[0], rel=1e-12)


# =========================================================================== Gatot S1 (check only)
def test_gatot_s1_raises_the_infantry_defense_on_top_of_the_panel():
    rally = _profile("rally", tier=10, leads={"Infantry": "Gatot"})
    con = construct.build(Matchup(rally, _profile("garrison", tier=10)), apply_legacy_skills=False)
    defs = te.skill_defs_from_matchup(con)
    a, d = te._clone_units(con.attacker_units), te._clone_units(con.defender_units)
    mods = te._passive_mods(defs, a, d)
    view = te._stack_view(a[INF], "attacker", mods, modifier_stacking="multiplicative")
    panel_def = a[INF].astat[StatType.DEFENSE]
    assert panel_def == pytest.approx(troop_base_stats(10, 0, INF)[StatType.DEFENSE] * 6.0, rel=1e-12)
    assert view.astat[StatType.DEFENSE] == pytest.approx(panel_def * 1.30, rel=1e-12)
    assert view.astat[StatType.ATTACK] == pytest.approx(a[INF].astat[StatType.ATTACK], rel=1e-12)
