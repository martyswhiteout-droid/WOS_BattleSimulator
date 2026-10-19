"""Stage 8R / R0 -- the dealer-pooling function P(N), one definition per regime (design 4.4, as amended by
the 2026-10-02 independent design review).

A dealer stack of n live units onto ONE target unit fires P(n) / t_unit target-HP-pools per turn; rates
from several dealer stacks onto one target ADD (stage5_law.kill_rate docstring, simultaneous fire).

MEASURED regimes (each decided once, from the STARTING configuration -- a regime is a property of the
battle, not of the live state; P is evaluated at the live count every turn):
  single_dealer   the dealer SIDE starts with one unit: P = 1.  Every 1v1 row, and 1 dealer against
                  N <= 18 targets (FarSeer 1v18 x3, A04, N01, AV01-AV03: linear target count, L13).
  sqrt_measured   the TARGET side starts with one unit and the dealer stack with 2..5: P = sqrt(n).
                  NanoMart 2v1 / 3v1 / 1v2 / 1v3 / 1v5 and ENIF1b R03 (STAGE3_REPORT s.5; design L12).
  gatot_gate      the target is ONE aura'd Gatot-led Infantry of a measured copy: the frozen
                  stage6_gatot / stage6_hero_state kit owns the pooling -- LINEAR volley pooling against
                  that copy's budget B for hero-less dealers (only where stage6 uses it; model-
                  conditional, flagged); per-dealer S-curve then sqrt(n) for a Vulcanus-led Marksman
                  stack (FITTED, off by default); plain sqrt(n) for a Gatot-led dealer.
  composition     the target side is in the stage-5 composition regime (sequential tanking + mop-up) and
                  the dealer stack has ONE unit: P = 1 -- the regime was measured with the one-unit
                  Alpaca-duo dealers (stage5_composition docstring).

Beyond the measured range (n > 5 dealers on one non-Gatot target, n >= 2 dealers against a multi-unit
side, n >= 2 dealers into the composition regime) the rule is
  C   P = sqrt(n * min(N_a0, N_b0))     N_a0, N_b0 = the two armies' INITIAL counts, n = live count.
      Rule constructed 2026-10-02 (design s.3; review rv04 on SetC 2v2 / 10v10; pvp_ladder_v9 slopes).
      Graded in two parts after eval-R0: the EXPONENT (sqrt of the own live count, with HP mode) is
      SUPPORTED by 6 out-of-sample rows; the NORMALISATION min(N_a0, N_b0) is ASSUMED (no in-corpus row
      tests it).  It reduces to sqrt(n) against one target.
      OPEN (2026-10-19, round 3 of the gap tests): the normalisation is the SIDE-SIZE term -- a side of 14
      troops hits sqrt(14 / 13) = x1.0377 harder per class than one of 13 -- and it is untested against the data.
      It is CONFOUNDED where it matters: in 8D-R (B00032: the engine's x1.3243 for Mia over three classes comes
      only through it) and 8E (B00049: the three Waynes' levels L5 or L4 for JayKwalynn depend on it), and in the
      whale's two-troop marches 1F / 1H (B00036-B00038, B00042-B00044: the Infantry's share 5.87 a turn under
      rule C against 4.15 as alone -- the SUPPORTED dealer steps of wos_sim/tier_steps.py rest on it).  The two
      settling battles: (1) the whale's T12 Infantry + one T10 Infantry, Gatot 5/5/5, a normal attack on Colonel
      Mueller's 5,000 with no hero -- about 495 turns if the second troop lifts both, about 700 if each hits as
      alone (tier_steps.CONDITION names the same test with a plain T1 Infantry: about 849 / 1,199); (2) the
      whale's T10 Lancer alone against Mueller's 2,500 with Gatot 2/2/2 -- about 440 turns under the square-root
      law, about 620 linear.  Nothing is fitted; the rule stays.
Diagnostics only (printed by the scoreboard, never an answer):
  L     P = n          linear pooling -- REFUTED by the same rows (v9 slopes vs 2.0 / -1.0; SetC 2v2 397,
                       10v10 775)
  sqrt  P = sqrt(n)    stage5_composition's literal sqrt(N) everywhere -- the closed-form replication
                       reading (refuted at scale, design s.3)
"""
from __future__ import annotations

import math

#: largest dealer stack of the measured sqrt(N) regime: NanoMart_1v5 (STAGE3_REPORT s.5, design L12)
SQRT_MEASURED_MAX_DEALERS = 5
#: largest target count of the measured linear target rule: the FarSeer 1v18 beast rows
#: (stage6_tables.json count_law, type1_router.MAX_LINEAR_TARGETS, design L13)
LINEAR_TARGETS_MEASURED_MAX = 18

MEASURED_REGIMES = ("single_dealer", "sqrt_measured", "gatot_gate", "composition")
BEYOND = "beyond_measured"
PRIMARY = "C"
DIAGNOSTIC = "L"
REFERENCE = "sqrt"
BRANCHES = (PRIMARY, DIAGNOSTIC, REFERENCE)

_SOURCES = {
    "single_dealer": ("MEASURED", "every 1v1 row; 1 dealer vs N<=18 targets (FarSeer 1v18 x3, A04, N01, "
                                  "AV01-AV03) -- design L13"),
    "sqrt_measured": ("MEASURED", "NanoMart 2v1/3v1/1v2/1v3/1v5 + ENIF1b R03 (STAGE3_REPORT s.5) -- design L12"),
    "gatot_gate": ("ASSUMED", "stage6_gatot kit for this copy (BRANCH only): linear volley pooling against the "
                              "budget B -- model-conditional; contradicted under HP mode on F_MM_33, F_Lan_67, "
                              "205v1 (eval-R0 M2); the S-curve's per-dealer sqrt(n) is FITTED"),
    "composition": ("MEASURED", "stage5_composition sequential-tanking / mop-up regime, measured with "
                                "one-unit dealers (the Alpaca duo)"),
}


def classify(dealer_n0: int, dealer_side_n0: int, target_side_n0: int, *, gatot_gate: bool,
             target_regime: str) -> str:
    """The pooling regime of ONE dealer stack against the target side (static)."""
    if gatot_gate:
        return "gatot_gate"
    if dealer_side_n0 == 1:
        return "single_dealer"
    if target_regime == "tanking":
        return "composition" if dealer_n0 == 1 else BEYOND
    if target_side_n0 == 1 and dealer_n0 <= SQRT_MEASURED_MAX_DEALERS:
        return "sqrt_measured"
    return BEYOND


def regime_rules(regime: str, branch: str = PRIMARY) -> list:
    """[(rule name, status, source)] for the provenance record.  Rule C is graded in two parts (eval-R0 M4):
    its exponent (sqrt of the dealer's OWN live count, with HP mode) is SUPPORTED by six out-of-sample
    rows (the Seo-yoon N v 200 rows: 100 at L1/L2/L3, 200/250/300 at L3; the four NoHero N v 200 rows chose it by best fit and are its SOURCE,
    SetC 2v2 and 10v10 its construction rows); its normalisation min(N_a0, N_b0) is ASSUMED -- no in-corpus
    row tests it (T1' and the v9 rows after R4b will)."""
    if regime in _SOURCES:
        status, src = _SOURCES[regime]
        return [(f"pooling: {regime}", status, src)]
    if branch == PRIMARY:
        return [("pooling: beyond_measured (C) exponent: sqrt of the dealer's own live count", "SUPPORTED",
                 "6 out-of-sample rows (NanoMart N v 200 with Seo-yoon); mechanism unknown; the 4 NoHero "
                 "N v 200 rows are its fit SOURCE (probe03), SetC 2v2 / 10v10 its construction rows (rv04)"),
                ("pooling: beyond_measured (C) normalisation min(N_a0, N_b0)", "ASSUMED",
                 "no in-corpus row tests it (c = 20, 50 or min(N0) give the same survivors on the gained rows, "
                 "eval-R0 M4); T1' and the v9 rows after R4b will.  OPEN 2026-10-19: this side-size term (14 vs 13 "
                 "troops = x1.0377 per class) is untested against the data and confounded in 8D-R / 8E (B00032 / "
                 "B00049) and the whale's two-troop marches 1F / 1H (the Infantry's share 5.87 a turn under rule C "
                 "against 4.15 as alone); settling battles: the whale's T12 + one T10 Infantry, Gatot 5/5/5, on "
                 "Mueller's 5,000 (about 495 turns vs 700) and the whale's T10 Lancer alone on Mueller's 2,500 with "
                 "Gatot 2/2/2 (about 440 sqrt vs 620 linear)")]
    if branch == DIAGNOSTIC:
        return [("pooling: beyond_measured (L, diagnostic)", "ASSUMED",
                 "linear pooling P = n: DIAGNOSTIC only (refuted by pvp_ladder_v9 / NanoMart SetC / 10v10)")]
    return [("pooling: beyond_measured (literal sqrt, replication)", "ASSUMED",
             "literal sqrt(n): closed-form replication reading only (refuted at scale, design s.3)")]


def regime_rule(regime: str, branch: str = PRIMARY):
    """(worst status, joined source) -- a one-line summary of regime_rules."""
    rules = regime_rules(regime, branch)
    order = ("MEASURED", "DERIVED", "ADOPTED", "PRESUMED", "SUPPORTED", "ASSUMED", "FITTED", "UNMODELLED")
    worst = max((s for _, s, _ in rules), key=order.index)
    return worst, " | ".join(src for _, _, src in rules)


def pool(regime: str, branch: str, n_live: int, n_a0: int, n_b0: int) -> float:
    """P for one dealer stack.  `branch` matters only beyond the measured range; "sqrt" everywhere is the
    closed-form replication (stage5_composition pools every stack by math.sqrt(count))."""
    if n_live <= 0:
        return 0.0
    if branch == REFERENCE or regime in MEASURED_REGIMES:
        # measured regimes: P = 1 for one unit, sqrt(n) for 2..5 on one target -- both are math.sqrt(n),
        # written this way so the float is bit-identical to the closed form's math.sqrt(count)
        return math.sqrt(n_live)
    if branch == PRIMARY:
        return math.sqrt(n_live * min(n_a0, n_b0))
    if branch == DIAGNOSTIC:
        return float(n_live)
    raise ValueError(f"unknown pooling branch {branch!r}")
