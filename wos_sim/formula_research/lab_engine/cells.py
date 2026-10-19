"""Stage 8R / R0 -- the per-unit clock's table lookups, in the design-4.3 order, always with provenance.

    t_unit(d -> t) = K(c_d, c_t) * D_t*H_t / (A_d*L_d*offense) * G_w(c_d, tau_d) * G_l(c_t, tau_t)

Every value comes from the FROZEN stage-6 tables (`stage6_tables.K / g_w / g_l / g_w_pair`, which read
`K_CELLS`, `_G_W_MEASURED` + geometric fill, `_G_L_MEASURED` + geometric fill, `PAIR_CELLS`).  This module
adds NO value of its own on the default path ("stage6"); it only records which cell answered and its status:

    1. a MEASURED cell (or a measured PAIR cell)                       -> exact
    2. a DERIVED stage-6 reading: factorized K, geometrically
       interpolated G (between measured rungs), edge-implied K          -> flagged
    3. the stage-6 extrapolation (cube-root / last-ratio / Infantry
       fallback / Marksman bounded)                                     -> flagged, answer demoted

R6 CANDIDATES (design section 2), DISABLED by default -- `cells_mode="derived_r6"` switches them on as a
separate, reported branch, never as the default:
  * passive-corrected factorisation for the two never-measured K cells (Lan->Lan, MM->Lan):
        K(d,t) = f(d) * g(t) / 1.10^[d counters t]
    with g(t) = K(Inf->t) * 1.10^[Inf counters t] and f(d) = geometric mean of the dealer's two measured
    cells, each corrected the same way (design L5, probe08).  The 1.10 and the counter triangle are the
    game's troop passives (run-stage SKILL.md "Confirmed mechanics": Master Brawler Inf->Lan, Charge
    Lan->MM, Ranged Strike MM->Inf, always-on x1.10 damage).
  * hidden-base m(tau) for a G cell the tables do not measure:
        m(tau)          = [D*H_Inf(tau) / D*H_Inf(T1)] * G_l(Infantry, tau)       (measured Infantry column)
        G_l(c, tau)     = m(tau) / [D*H_c(tau) / D*H_c(T1)]
        G_w(c, tau)     = [A*L_c(tau) / A*L_c(T1)] / m(tau)
    (design section 2 point 2, probe09 T4; approximate to +-12 %).  Base stats: docs/TroopStats FC1.
"""
from __future__ import annotations

import math

from wos_sim.formula_research import stage6_tables as t6
from wos_sim.formula_research.stage4_common import base_stats

#: the game's directional counter passives (run-stage SKILL.md "Confirmed mechanics"): dealer -> target
COUNTER_PAIRS = frozenset({("Infantry", "Lancer"), ("Lancer", "Marksman"), ("Marksman", "Infantry")})
#: their damage multiplier, same source ("always-on x1.10 damage")
COUNTER_PASSIVE = 1.10

CELLS_MODES = ("stage6", "derived_r6")
_MEASURED_G = ("measured", "measured_pair")


def _short(cls):
    return cls[:3]


# --------------------------------------------------------------------------- the R6 candidate readings
def passive_corrected_k(dealer_cls: str, target_cls: str) -> float:
    """design L5 / probe08: f(d) * g(t) / 1.10^[d counters t], from the measured K cells only."""
    meas = {k: v["value"] for k, v in t6.K_CELLS.items()}

    def pas(d, t):
        return COUNTER_PASSIVE if (d, t) in COUNTER_PAIRS else 1.0

    g = {t: meas[("Infantry", t)] * pas("Infantry", t) for t in t6.CLASSES}
    ests = [meas[(dealer_cls, t)] * pas(dealer_cls, t) / g[t]
            for t in t6.CLASSES if (dealer_cls, t) in meas]
    if dealer_cls == "Infantry":
        f = 1.0
    elif len(ests) == 2:
        f = math.sqrt(ests[0] * ests[1])
    else:                                                              # pragma: no cover
        raise ValueError(f"passive-corrected f({dealer_cls}) needs two measured cells, got {len(ests)}")
    return f * g[target_cls] / pas(dealer_cls, target_cls)


def _al(cls, tier):
    a, _, l, _ = base_stats(cls, tier, 1)
    return a * l


def _dh(cls, tier):
    _, d, _, h = base_stats(cls, tier, 1)
    return d * h


def hidden_base_m(tier: int) -> float:
    """m(tau) from the MEASURED Infantry toughness column (G_l Infantry T1-T10, v5 ladder)."""
    cell = t6.G_L["Infantry"].get(tier)
    if cell is None or cell["status"] != "measured":
        raise ValueError(f"m(tau) needs a measured Infantry G_l cell at T{tier}")
    return _dh("Infantry", tier) / _dh("Infantry", 1) * cell["value"]


def hidden_base_g_l(cls: str, tier: int) -> float:
    return hidden_base_m(tier) / (_dh(cls, tier) / _dh(cls, 1))


def hidden_base_g_w(cls: str, tier: int) -> float:
    return (_al(cls, tier) / _al(cls, 1)) / hidden_base_m(tier)


# --------------------------------------------------------------------------- the lookup chain
def k_cell(dealer_cls: str, target_cls: str, prov, cells_mode: str = "stage6"):
    """(value, status) of K(dealer -> target)."""
    value, status = t6.K(dealer_cls, target_cls)
    key = f"{_short(dealer_cls)}->{_short(target_cls)}"
    if cells_mode == "derived_r6" and status == "factorized":
        value, status = passive_corrected_k(dealer_cls, target_cls), "derived_passive_corrected"
        prov.cell("K", key, value, status, "design L5 / probe08 (R6 candidate branch)")
        return value, status
    src = (t6.K_CELLS.get((dealer_cls, target_cls)) or {}).get("sources") or [
        "stage6_tables K_F x K_G factorization"]
    prov.cell("K", key, value, status, src[0])
    return value, status


#: the law's tables end at T10 (docs/TroopStats, stage6_tables): a higher tier has no cell and no base
TABLE_TOP_TIER = max(t6.G_L["Infantry"])

#: ABOVE T10 -- WIRED 2026-10-20 from `wos_sim.tier_steps` (the one table both engines read; frozen there, never
#: edited here).  Until that date this block only recorded the first rungs (2026-10-17: B00007-B00009 Infantry dealers,
#: B00005 / B00006 Marksman dealers, B00027 / B00002 and B00028 / B00029 Marksman victims) and nothing read them.  Now:
#:   * the BASE of a stack above T10 is held at the T10 base of its class and Fire Crystal level
#:     (`adapters.eff_above_table`: stage4_common.base_stats(cls, 10, fc) x (1 + panel)); the displayed T11 / T12 bases
#:     (troop_catalog: the T11 Fire Crystal ladder, T12 = T11 + 3) over-promise the battle by 4-14 % (tier_steps
#:     docstring), so no engine path reads them any more;
#:   * the TIER enters through the cells only, `beyond_table="measured_steps"` (the DEFAULT of engine.Options):
#:         G_w(cls, T) = G_w(cls, 10) / tier_steps.factor(cls, T, "dealer")
#:         G_l(cls, T) = G_l(cls, 10) x tier_steps.factor(cls, T, "victim")
#:     t_unit is proportional to G_w x G_l (`t_unit` below), so a dealer that hits x1.172 harder has G_w DIVIDED by
#:     1.172 (fewer turns) and a victim x1.180 tougher has G_l MULTIPLIED by 1.180 (more turns).  The T10 cell is looked
#:     up exactly as a T10 stack's (a PAIR cell, the derived_r6 branch, its own status and source, all recorded); a half
#:     tier (10.5, 11.5) takes tier_steps.factor's geometric mean of the step it sits in;
#:   * status: "measured_step" where every tier_steps cell used is MEASURED (Infantry dealers: 1C-1 / 1C-2 / 1C-3,
#:     B00007 / B00008 / B00009), "supported_step" otherwise; the provenance cell carries the step cells (value,
#:     status, alt, source) and a SUPPORTED one raises a flag (a flag, not an abstain).  The flag names
#:     `tier_steps.CONDITION` (rule C of pooling.py, the one unsettled assumption) for the Marksman and Lancer cells,
#:     dealers (the Infantry's share in a two-troop march) and victims (Mueller's output falling as the square root of
#:     his standing count); the Infantry VICTIM cells (1G, B00039-B00041) do not rest on it -- Mr Garvey's garrison
#:     loses nothing there -- and are SUPPORTED for the chance element on the instrument (Crystal Shield), which their
#:     flag says instead;
#:   * the other readings stay as branches: "refuse" (raise) and "t10_standin" (REPORT ONLY: the T10 rung itself).
BEYOND_MODES = ("measured_steps", "refuse", "t10_standin")
#: the (class, role) cells whose SUPPORTED status rests on tier_steps.CONDITION (tier_steps docstring, "SUPPORTED")
ON_CONDITION = frozenset({("Marksman", "dealer"), ("Lancer", "dealer"), ("Marksman", "victim"), ("Lancer", "victim")})


def _step_cell(cls: str, tier, which: str, prov, t10_value: float, t10_status: str):
    """(value, status) of a cell above T10 under "measured_steps": the T10 cell moved by tier_steps' cumulative step
    (G_w divided by the dealer factor, G_l multiplied by the victim factor)."""
    from wos_sim import tier_steps
    role = "dealer" if which == "G_w" else "victim"
    f = tier_steps.factor(cls, tier, role)
    value = t10_value / f if which == "G_w" else t10_value * f
    used = [dict(tier_steps.provenance(cls, t, role), tier=t)
            for t in range(TABLE_TOP_TIER + 1, math.ceil(tier) + 1)]
    supported = [c for c in used if c["status"] != "MEASURED"]
    status = "supported_step" if supported else "measured_step"
    src = "; ".join(f"tier_steps {cls} {role} T{c['tier']}: x{c['value']} {c['status']}"
                    + (f" (alt {c['alt']})" if c.get("alt") is not None else "") + f" -- {c['source']}"
                    for c in used)
    prov.cell(which, f"{cls} T{tier}", value, status,
              f"{which}({cls}, T{TABLE_TOP_TIER}) = {t10_value:.6g} ({t10_status}) "
              f"{'/' if which == 'G_w' else 'x'} tier_steps.factor {f:.6f}; {src}")
    if supported and (cls, role) in ON_CONDITION:
        prov.flag(f"tier step SUPPORTED, not MEASURED: {which} {cls} T{tier} ({role}) rests on tier_steps.CONDITION: "
                  f"{tier_steps.CONDITION}")
    elif supported:
        prov.flag(f"tier step SUPPORTED, not MEASURED: {which} {cls} T{tier} ({role}) -- not on tier_steps.CONDITION "
                  "(1G: Mr Garvey's garrison loses nothing, so no attrition or pooling reading enters); a chance "
                  "element on the instrument (Crystal Shield on the whale's FC10 Infantry; T12: its 36-damage block "
                  "read small, alt 1.119 if it swallows whole hits, OPEN)")
    return value, status


def _beyond(cls: str, tier: int, which: str, prov, beyond: str):
    """R4: a tier above the law's tables under the two branches.  "refuse" raises; "t10_standin" (REPORT ONLY) answers
    the top rung's value, status "extrapolated", flagged (design 4.11, test T8).  "measured_steps" (the default since
    2026-10-20) is handled by the callers, `g_w_cell` / `g_l_cell`."""
    if beyond not in BEYOND_MODES:
        raise ValueError(f"unknown beyond_table mode {beyond!r} (one of {BEYOND_MODES})")
    if beyond != "t10_standin":
        raise ValueError(f"{which} {cls} T{tier}: above the law's tables (T1-T{TABLE_TOP_TIER}); "
                         f"Options(beyond_table='measured_steps') carries the measured tier steps, "
                         f"'t10_standin' is the report-only stand-in")
    value, _status = (t6.g_w if which == "G_w" else t6.g_l)(cls, TABLE_TOP_TIER)
    prov.cell(which, f"{cls} T{tier}", value, "extrapolated",
              f"the T{TABLE_TOP_TIER} rung stands in (report only; m(tau) above T{TABLE_TOP_TIER} unmeasured)")
    prov.flag(f"tier above the law's tables: {which} {cls} T{tier} = the T{TABLE_TOP_TIER} rung (report only)")
    return value, "extrapolated"


def g_w_cell(stack: dict, target: dict, dealer_kit, prov, cells_mode: str = "stage6", beyond: str = "refuse"):
    """(value, status) of the dealer-tier factor: a measured PAIR cell when its whole key matches
    (stage6_tables.g_w_pair -- dealer kit must declare Gatot 3/2/2, one unit each side), else G_w.  Above T10:
    `beyond` ("measured_steps" = the T10 cell / tier_steps' dealer factor; the branches in `_beyond`)."""
    if stack["tier"] > TABLE_TOP_TIER:
        if beyond == "measured_steps":
            v10, st10 = g_w_cell({**stack, "tier": TABLE_TOP_TIER}, target, dealer_kit, prov, cells_mode, beyond)
            return _step_cell(stack["cls"], stack["tier"], "G_w", prov, v10, st10)
        return _beyond(stack["cls"], stack["tier"], "G_w", prov, beyond)
    pair = t6.g_w_pair(stack, target, dealer_kit)
    if pair is not None:
        value, status = pair
        prov.cell("G_w_pair", f"{_short(stack['cls'])} T{stack['tier']}FC{stack.get('fc') or 1}->"
                              f"{_short(target['cls'])} T{target['tier']}", value, status,
                  "stage6_tables.PAIR_CELLS (H11)")
        return value, status
    value, status = t6.g_w(stack["cls"], stack["tier"])
    key = f"{stack['cls']} T{stack['tier']}"
    if cells_mode == "derived_r6" and status not in _MEASURED_G:
        value, status = hidden_base_g_w(stack["cls"], stack["tier"]), "derived_hidden_base"
        prov.cell("G_w", key, value, status, "design s.2 hidden-base m(tau) (R6 candidate branch)")
        return value, status
    src = (t6.G_W.get(stack["cls"], {}).get(stack["tier"]) or {}).get("sources") or [
        "stage6_tables.g_w extrapolation"]
    prov.cell("G_w", key, value, status, src[0])
    return value, status


def last_measured_g_l(cls: str) -> int:
    """The highest tier whose G_l cell of class `cls` is MEASURED (stage6_tables.G_L)."""
    return max(t for t, v in t6.G_L[cls].items() if v.get("status") == "measured")


def g_l_cell(target: dict, prov, cells_mode: str = "stage6", beyond: str = "refuse", hold: tuple = ()):
    """(value, status) of the target-tier factor.  `hold` (REPORT ONLY counterfactual, eval-R4): for a class in it,
    a tier above its last MEASURED rung takes that rung's value instead of the extrapolation / the T10 stand-in."""
    cls = target["cls"]
    if cls in hold and target["tier"] > last_measured_g_l(cls):
        top = last_measured_g_l(cls)
        value = t6.g_l(cls, top)[0]
        prov.cell("G_l", f"{cls} T{target['tier']}", value, "extrapolated",
                  f"held at the last measured rung T{top} (report-only counterfactual)")
        prov.flag(f"G_l {cls} T{target['tier']} held at its T{top} value (counterfactual, report only)")
        return value, "extrapolated"
    if target["tier"] > TABLE_TOP_TIER:
        if beyond == "measured_steps":
            v10, st10 = g_l_cell({**target, "tier": TABLE_TOP_TIER}, prov, cells_mode, beyond)
            return _step_cell(target["cls"], target["tier"], "G_l", prov, v10, st10)
        return _beyond(target["cls"], target["tier"], "G_l", prov, beyond)
    value, status = t6.g_l(target["cls"], target["tier"])
    key = f"{target['cls']} T{target['tier']}"
    if cells_mode == "derived_r6" and status not in _MEASURED_G:
        value, status = hidden_base_g_l(target["cls"], target["tier"]), "derived_hidden_base"
        prov.cell("G_l", key, value, status, "design s.2 hidden-base m(tau) (R6 candidate branch)")
        return value, status
    src = (t6.G_L.get(target["cls"], {}).get(target["tier"]) or {}).get("sources") or [
        "stage6_tables.g_l fallback/extrapolation"]
    prov.cell("G_l", key, value, status, src[0])
    return value, status


def t_unit(stack: dict, target: dict, offense_mult: float, k: float, gw: float, gl: float) -> float:
    """The per-unit clock with the SAME float expression order as stage5_composition._dealer_rate
    (so the turn loop and the closed form start from bit-identical numbers).

    The product law A x L / (D x H) it carries is MEASURED in the lab (L01-L12 2026-10-07/08, register row 1) and, on
    2026-10-17, at whale panels: the whale's FC10 T10 Infantry without Gatot (Attack 1,598.7 % / Lethality 1,537.5 %,
    B00021) killed 2,747 of Colonel Mueller's T1 Infantry in 1,500 turns against 4,496 with Gatot (2,379.3 / 1,735.8 %,
    B00007): 0.611 = the panels' (1 + A)(1 + L) ratio 0.611 (GAME_RULES s.6v)."""
    return (k * target["eff"]["D"] * target["eff"]["H"]
            / (stack["eff"]["A"] * stack["eff"]["L"] * offense_mult)
            * gw * gl)
