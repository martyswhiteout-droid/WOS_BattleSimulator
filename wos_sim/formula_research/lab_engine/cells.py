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

#: ABOVE T10, RECORD ONLY (2026-10-17, wos_sim/data/experiments/Lab tests for the eight open gaps/; GAME_RULES s.6v "The
#: gap tests of 2026-10-17", gap 1; nothing below reads these numbers, no cell is moved):
#:   * dealers, Infantry: the whale's single FC10 Infantry with Gatot against Colonel Mueller's 5,000 T1 Infantry (no
#:     hero), the same panel (B00007-B00009): kills per turn T10 2.997 (4,496 in the 1,500-turn cap), T11 3.514 (5,000 in
#:     1,423), T12 4.156 (5,000 in 1,203).  T11 / T10 = 1.172 against the base Attack x Lethality ratio 1.1875 (FC10:
#:     19 x 18 over 18 x 16); T12 / T11 = 1.183 against 1.351 -- wos_sim.troop_catalog.troop_base_stats makes T12 = T11
#:     + 3 on every stat (22 x 21 over 19 x 18), so T12's displayed stats over-promise its damage by about 1.14: a
#:     CONTRADICTION for anything that uses troop_base_stats at T12 (the production engine included, and this package's
#:     report-only real-battle adapter `adapters.battle_from_real`; recorded in
#:     ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md section D, nothing changed);
#:   * dealers, Marksmen: ten FC7 Marksmen in A A Ron's encampment (Mr Garvey's panel and heroes lead it, the three FC
#:     Infantry beside them) against Mueller's 5,000 with no attacker Gatot, so no shield on the dying side (B00005 T11
#:     / B00006 T10): T11 / T10 = 1.235 on the clock (63 / 51 turns) and 1.167 on Aisling's bursts per firing, against
#:     the base ratio 1.186 (25 x 24 over 23 x 22);
#:   * victims, Marksmen (round 2, 2026-10-17 / 18; register row 32): A A Ron's 5 FC7 Marksmen against Mueller's
#:     5,000 with Gatot 2/2/2: T11 / T10 = x1.174 (B00027 / B00002) against Defense x Health x1.360 (Defense + Health
#:     x1.167); the whale's single FC10 Marksman: T12 / T11 = x1.02 to x1.08 (B00029 / B00028, attrition-dependent)
#:     against x1.314 (x1.146);
#:   * NOT WIRED: no tier law above T10 is adopted from these single rungs (Lancers and Infantry toughness above T10
#:     are unmeasured); `beyond="t10_standin"` stays the report-only stand-in.


def _beyond(cls: str, tier: int, which: str, prov, beyond: str):
    """R4: a tier above the law's tables.  "refuse" raises; "t10_standin" (REPORT ONLY) answers the top rung's value,
    status "extrapolated", flagged -- m(tau) above T10 is unmeasured (design 4.11, test T8)."""
    if beyond != "t10_standin":
        raise ValueError(f"{which} {cls} T{tier}: above the law's tables (T1-T{TABLE_TOP_TIER}); "
                         f"Options(beyond_table='t10_standin') is the report-only stand-in")
    value, _status = (t6.g_w if which == "G_w" else t6.g_l)(cls, TABLE_TOP_TIER)
    prov.cell(which, f"{cls} T{tier}", value, "extrapolated",
              f"the T{TABLE_TOP_TIER} rung stands in (report only; m(tau) above T{TABLE_TOP_TIER} unmeasured)")
    prov.flag(f"tier above the law's tables: {which} {cls} T{tier} = the T{TABLE_TOP_TIER} rung (report only)")
    return value, "extrapolated"


def g_w_cell(stack: dict, target: dict, dealer_kit, prov, cells_mode: str = "stage6", beyond: str = "refuse"):
    """(value, status) of the dealer-tier factor: a measured PAIR cell when its whole key matches
    (stage6_tables.g_w_pair -- dealer kit must declare Gatot 3/2/2, one unit each side), else G_w."""
    if stack["tier"] > TABLE_TOP_TIER:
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
