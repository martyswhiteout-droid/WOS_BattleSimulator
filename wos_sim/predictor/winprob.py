"""Joiner-aware displayed win probability (2026-07-09, Martin's directive).

The turn engine decides the WINNER and the mechanics. But its raw win% is a
near-deterministic 1.0/0.0 even for a coin flip, and it is blind to JOINERS for
the winner (joiners only move survivor depth, never who wins). Two user-visible
consequences this module fixes:

  1. A genuine coin flip should read ~50%, not 100%.
  2. Joiners must move the odds: 0-vs-4 joiners is not a coin flip, it is an
     underdog (~10%).

Mechanism: fold the joiner skill packets (stat buffs, enemy debuffs, damage-
taken) into an EFFECTIVE strength index per side (the plain `_strength_index`
reads only troop stats, so joiners contribute exactly 0 to it - proven). Then:

  * DECISIVE joiner/strength gap that DISAGREES with the turn-engine winner
    (own is favoured by the sim but is really the strength underdog, e.g. an
    attacker who brought no joiners against a 4-joiner defender) -> override the
    displayed win% with the strength sigmoid (parity 50%, ~10% at a 4-joiner
    deficit).
  * NEAR-EVEN (inside the +-band) -> keep the turn-engine winner but temper the
    number toward 50% (a coin flip reads ~50%, not 100%).
  * DECISIVE but AGREEING with the turn engine -> unchanged (never invents a new
    confident-wrong call; the structural garrison upsets stay exactly as-is).

This shape is FORCED by the back-test guardrail: replacing the win% with the raw
strength sigmoid everywhere scores 5/13 winners (vs the turn engine's 7/13) and
mis-calls real upsets, and would break locked winners whose effective ratio
mildly favours the enemy (they won on dynamics). Overriding only on decisive
DISAGREEMENT leaves all 7 locked winners untouched (they are all near-even) while
still fixing the joiner-gap case.

2026-09-10 (owner directive, Martin, via ENGINE_HANDOFF_winprob_surface_what_varies.md):
"if it's always 25% it looks odd -- I've changed formations, I've used different
joiners, it is still 25%; people will not trust it." At army scale the turn-engine
hold rate `p_turn_own` is near-deterministic (0 or 1), so the near-even branch's
old `0.5 + (p_turn_own - 0.5) * DAMP` could only ever display 25% or 75%, and
crossing the band edge into the decisive-disagree branch was a CLIFF (a same-side
p_sig_own swap with no blend) that could also go NON-MONOTONE once the
`blind_near_even` probe re-demoted a decisive-agree call back to near-even.
`hybrid_win_prob_ex` (below) replaces the collapsed bit with `stability`
(``kernel.call_stability`` -- the fraction of own-strength perturbations across
the SAME +-BAND at which own wins a deterministic sim: 17 points, not a new
constant), blends the disagree branch continuously across one more band-width so
there is no cliff, and makes an agreeing-but-knife-edge call take the MORE
confident of the near-even value and the disagree blend at that same ratio (the
monotonicity guard). `hybrid_win_prob` keeps its old (p, near_even) tuple shape
and, without an explicit `stability`, reproduces the pre-2026-09-10 numbers
on the near-even and disagree branches (decisive-agree is trust-scaled since 2026-09-16) -- the caller (``api.predict``) is what changed, to supply `stability`.
No existing constant (BAND, DAMP, NEAR_EVEN_HIT_RATE) was retuned.

2026-09-10 (continued -- Changes A and C, same handoff, two defects found once
formations/joiners were swept end-to-end rather than eyeballed one at a time).
(A) the `stability` fed above came from a HERO-SKILL-FREE sim
(``kernel.call_stability``), so it never saw joiner stat packets: on a fixture
whose effective ratio stayed inside the near-even band for every joiner
variant, S was bit-identical across own-joiners=saved/none/4x -- the near-even
value was blind to joiners exactly where the headline most needed to move.
``call_stability`` now takes an optional ``side_mults`` (the same per-class
{"off","tough"} dict ``_joiner_mults`` returns below) and folds it onto BOTH
sides as a static multiplier before the own-strength sweep runs, so S reflects
the joiner-aware matchup while the sim's SKILL logic stays off. (C) the
decisive-disagree blend weighted every gap by the same edge-distance `w`
regardless of WHY the sim and the strength sigmoid disagreed -- a joiner-gap
disagreement (the sim is PROVEN blind to joiners for the winner, so its
contrary call carries no information) was diluted exactly like a troop-gap
disagreement (which the sim DID see, so its call is informative and deserves
the blend), which watered the 2026-07-09 0-vs-4-joiners override (~10%) down
to a near-coinflip 44%. ``hybrid_win_prob_ex`` now takes an optional
`r_blind_own` (the troop-only, joiner-blind own-side strength ratio, computed
by the caller from ``kernel._strength_index``) and derives `joiner_share` `j`
-- the fraction of the log strength-gap that disappears once joiners are
removed -- then blends with `w_eff = max(w, j)`: a joiner-driven gap (j near
1) gets close to the full override even right at the band edge, a troop-driven
gap (j near 0) is unchanged from the plain edge-distance blend. Both changes
are additive and fall back to the pre-Change behaviour when the new kwargs are
omitted (`side_mults=None`, `r_blind_own=None`); neither retunes BAND, DAMP,
K_SLOPE, or NEAR_EVEN_HIT_RATE, and neither introduces a new numeric constant.

2026-10-01 (decisive-disagree rework; Martin's follow-up to the 2026-09-28
RAW_05 silent miss). The two real decisive disagreements on record (RAW_04,
RAW_05: the joiner-folded strength index says own wins, the turn engine says
own loses at 0.20 / 0.25, both were real losses) showed the edge-distance blend
trusting the static index over the simulation for TROOP-driven gaps, and the
sign guard's 0.5 anchor let any weight cross to the wrong side (0.976, 0.991,
unflagged). The disagree blend weight is now the joiner share alone (the part
of the gap the sim is blind to); a troop-driven disagreement stays at the
near-even value, and the branch's badge follows the number (inside the near-
even display range 0.5 +- DAMP/2 -> coin flip). Joiner-driven overrides (the
0-vs-4 fixture, 0.162) are unchanged. The two agreeing branches are untouched.

2026-10-02 (Health ladder H01-H11, GAME_RULES.md s.6t; PATCH_NOTES.md). The fold
follows the engine's stat law: hero stat increases ADD per (side, class, stat)
across heroes and across copies (one skill pile; widget rows of a raw profile
another), and the CAPTAINS' stat skills are folded too - hero skills are in no
panel, so the strength index was missing them (joiner_blind_ratio keeps them out
of the "joiner share": the simulation applies captains' skills). hybrid_win_prob_ex,
its constants, the branch rules and the badges are NOT touched. Consequence worth
knowing: with hero stat skills at face value the simulation itself now sees
joiner stat deficits (it used to be blind to them only because mod_gamma shrank a
+25 % skill to +7 %), so the 0-vs-4 fixture falls on the knife-edge branch (0.275,
flagged) instead of the joiner-override branch (0.162, directional) -
PATCH_NOTES.md lists it as an owner decision.
"""
from __future__ import annotations

import math

from wos_sim import tier_steps
from wos_sim.pvp_engine import StatType as S

# offense = Attack x Lethality ; toughness = Defense x Health ; damage-taken folds
# into toughness (a -25% damage-taken ~ x1.333 effective toughness).
# 2026-09-30: Damage Dealt folds into offence the way Damage Taken folds into
# toughness (a +20% damage-dealt row ~ x1.20 effective offence); before this the
# fold ignored every damage-dealt joiner Skill 1 (Jessie, Reina, Aisling, half of
# Nora) - Gen-16 QA gate Round 3 NOTE / Round 5 R5-MINOR-1.
_ATTR = {"Attack": "off", "Lethality": "off", "Damage Dealt": "off",
         "Defense": "tough", "Health": "tough", "Damage Taken": "tough"}
_CLS = ("Infantry", "Lancer", "Marksman")

K_SLOPE = 10.0     # sigmoid steepness: r0.80->~10%, r1.0->50%, r1.2->~86%
BAND = 0.20        # +-20% effective-strength band = "near-even / coin flip"
# Near-even tempering. Until 2026-07-28 this was a CHOSEN constant, DAMP=0.10,
# which pinned every near-even battle to exactly 55%/45% -- and since 20 of the
# 22 labelled battles take the near-even branch, that constant WAS the product.
# It is now MEASURED: on those 20 battles the displayed (sim-sided) call is right
# 15/20 = 0.750, so a near-even battle displays the engine's actual near-even
# accuracy. Gain maps p_turn 1.0/0.0 onto that hit rate: 2*(0.750-0.5) = 0.500.
#   Re-measure with wos_sim/formula_research/calibrate_winprob.py when the
#   labelled set grows; do NOT hand-tune it.
NEAR_EVEN_HIT_RATE = 0.750     # 15/20 labelled near-even battles, 2026-07-28
DAMP = 2.0 * (NEAR_EVEN_HIT_RATE - 0.5)
PARITY = 0.5       # attacker win-prob at equal EFFECTIVE strength (Martin: 50%)


def _fold_amount(row, copies: int) -> float:
    """Combined fractional effect of `copies` joiner copies of one row.

    Passive (stats-based, no runtime fields) rows stack per copy - MEASURED
    (Wu Ming ladder 2026-09-11, Norah ladder 2026-09-29): (1+x)^k - 1.
    Timed / chance rows put ONE status on the troops however many copies fire
    - MEASURED (Ahmose 2026-09-29: 1/2/3 copies = 673 turns; Flora 2026-09-30:
    extra damage tracks turns-with-at-least-one-proc). Their expected value is
    per-proc amount x duty cycle x union uptime, where k independent copies of
    a chance-p skill are up on 1-(1-p)^k of the turns and copies of a fixed-
    cadence skill share the same windows (uptime unchanged by copies)."""
    amt = row.amount or 0.0
    runtime = any(v is not None for v in (row.probability, row.amount_per_proc,
                                          row.frequency, row.duration))
    if row.mechanic.value == "Stats-based" and not runtime:
        return (1.0 + amt) ** copies - 1.0
    per = row.amount_per_proc if row.amount_per_proc is not None else amt
    if amt < 0 < per or amt > 0 > per:          # keep the row's sign (loader convention)
        per = -per
    p = row.probability if row.probability is not None else 1.0
    duty = 1.0
    if row.duration and row.frequency:
        duty = min(float(row.duration) / float(row.frequency), 1.0)
    uptime = 1.0 - (1.0 - p) ** copies if p < 1.0 else 1.0
    return per * duty * uptime


_STAT_ATTRS = ("Attack", "Defense", "Lethality", "Health")


def _stat_pile_amount(row, copies: int) -> float:
    """What `copies` copies of one POSITIVE Friend hero stat row add to that
    (side, class, stat) SKILL PILE. Passive rows ADD per copy (k x amount: the
    pile is a sum, GAME_RULES.md s.6t - two different heroes' +25% make +50%, four
    copies of one +25% joiner +100%); timed / chance rows put ONE status on the
    troops however many copies fire, so they contribute their expected value
    exactly as _fold_amount computes it."""
    runtime = any(v is not None for v in (row.probability, row.amount_per_proc,
                                          row.frequency, row.duration))
    if row.mechanic.value == "Stats-based" and not runtime:
        return copies * (row.amount or 0.0)
    return _fold_amount(row, copies)


def _cut_amount(row, copies: int) -> float:
    """What `copies` copies of one NEGATIVE hero row (a stat cut, a damage-taken
    cut, a damage-dealt cut) add to that channel's CUT DIVISOR, as a magnitude
    >= 0 (a -25 % cut is 0.25). Passive rows ADD per copy (k x magnitude: every
    copy adds its own term to the one divisor, as the engine does); timed /
    chance rows put ONE status on the troops however many copies fire, so they
    contribute their expected value exactly as _fold_amount computes it."""
    return abs(_stat_pile_amount(row, copies))


def item_pools(con) -> dict:
    """{"attacker": {stat: pool}, "defender": {...}}: the own item / pet pool that
    construct.build already multiplied into a RAW profile's unit stats (empty for
    a scouted / final panel) - the same engine params the turn engine reads
    (pvp_turn_engine._item_pools), so the display fold lets a widget ADD to it."""
    params = getattr(con, "engine_params", None) or {}
    return {"attacker": dict(params.get("a_item_pool") or {}),
            "defender": dict(params.get("d_item_pool") or {})}


def _joiner_mults(skill_defs, pools=None):
    """Per-side per-class {'off','tough'} multipliers from the hero skills that
    sit OUTSIDE the displayed panel: every JOINER skill, and (2026-10-02) the
    CAPTAINS' stat skills. Hero expedition skills are never inside any panel
    (GAME_RULES.md s.6g / s.6t), so this is the whole of the hero contribution the
    strength index (which reads only troop stats) is missing.

    2026-09-30: copies of the SAME joiner skill are folded together through
    _fold_amount (passives per copy, timed/chance as one shared status) so the
    display matches the engine's _status_key rule; Damage-Dealt rows fold into
    offence (see _ATTR).

    2026-10-02 (Health ladder H01-H11, GAME_RULES.md s.6t): STAT increases are a
    SUM per (side, class, stat), across heroes and across copies, the way the
    engine's skill pile composes them: every positive hero stat row (captain or
    joiner, any copy) adds into one pile and the pile multiplies the strength index
    once; widget rows (raw profiles only) form the special pile the same way and
    ADD to the profile's own item / pet pool (`pools`, see item_pools), exactly as
    pvp_turn_engine._stat_multiplier does.

    2026-10-02 (owner ruling: "never apply fudge factors ever, use deterministic
    algorithms"): enemy stat cuts and self-penalties (every negative hero stat row)
    ADD inside ONE divisor per (side, class, stat), the form the engine now uses -
    the strength index is divided by 1 + the sum of the cuts. Damage-taken and
    damage-dealt CUTS likewise add inside one divisor per (side, class) in their own
    channel (the stat, DT and DD channels are not merged); damage-taken / damage-
    dealt INCREASES keep composing as a product of (1 + x), unchanged. Captains
    contribute their STAT rows only (their damage-dealt / damage-taken skills were
    never folded and still are not)."""
    from wos_sim.pvp_turn_engine import _row_amount
    pools = pools or {}
    mult = {sd: {c: {"off": 1.0, "tough": 1.0} for c in _CLS}
            for sd in ("attacker", "defender")}
    groups: dict[tuple, list] = {}
    for s in skill_defs:
        if getattr(s, "role", None) in ("joiner", "captain"):
            groups.setdefault((s.side, str(s.owner).casefold(), s.slot), []).append(s)
    skill_pile: dict[tuple, float] = {}      # (side, class, stat) -> summed increase
    special_pile: dict[tuple, float] = {}    # widget rows, same keys
    cut_pile: dict[tuple, float] = {}        # (side, class, stat) -> summed cut magnitude
    dt_cut: dict[tuple, float] = {}          # (side, class) -> summed damage-taken cuts
    dd_cut: dict[tuple, float] = {}          # (side, class) -> summed damage-dealt cuts
    for (owner, _hero, slot), copies in groups.items():
        s = copies[0]
        k_stat = len(copies)                 # captain + joiner copies share the pile
        k = sum(1 for c in copies if c.role == "joiner")   # damage rows: joiners only, as before
        # Damage rows are per DAMAGE CHANNEL (Normal vs Skills). A normal attack
        # -- every troop's default damage every turn -- is affected by any row
        # whose category is Normal OR Both (Both applies to every hit, so within
        # ONE skill it DOES compound with a Normal row); a Skills row only
        # matters as a FALLBACK, when the skill has no Normal/Both row for that
        # (target, class) at all, since skill damage is a minority channel. This
        # mirrors the engine's own channel split (_stack_view/TURN_PARAMS) and
        # the DT experiment's measurement (EXPERIMENT_DT_STACKING.md s.8).
        # 2026-09-16: the previous "keep the strongest |amount| row" rule chose
        # Wu Ming S1's Skills -30% over its Normal -25% (bigger magnitude) even
        # though Wu Ming deals Normal damage every turn, overstating toughness.
        normal_rows: dict[tuple, list] = {}
        skills_rows: dict[tuple, list] = {}
        for r in s.rows:
            bucket = _ATTR.get(r.attribute.value)
            if bucket is None:
                continue
            # Friend rows buff the owner; Foe rows debuff the other side.
            target = owner if r.side.value == "Friend" else (
                "defender" if owner == "attacker" else "attacker")
            classes = _CLS if r.receiver.value == "All" else (r.receiver.value,)
            if r.attribute.value in _STAT_ATTRS:
                for c in classes:
                    if c not in mult[target]:
                        continue
                    key = (target, c, r.attribute.value)
                    amount = _row_amount(r)
                    if slot == "widget":
                        # SPECIAL PILE: a sum, multiplied in once below
                        special_pile[key] = special_pile.get(key, 0.0) + _stat_pile_amount(r, k_stat)
                    elif amount > 0:
                        # SKILL PILE: a sum, multiplied in once below
                        skill_pile[key] = skill_pile.get(key, 0.0) + _stat_pile_amount(r, k_stat)
                    elif amount < 0:
                        # enemy cuts / self-penalties: ONE divisor, divided in below
                        cut_pile[key] = cut_pile.get(key, 0.0) + _cut_amount(r, k_stat)
                continue
            if not k:
                continue          # a captain-only group folds its stat rows, nothing else
            # a CUT (negative row) contributes its magnitude to the channel's one
            # divisor; an INCREASE keeps the product form (unmeasured, unchanged)
            is_cut = _row_amount(r) < 0
            amt = _cut_amount(r, k) if is_cut else _fold_amount(r, k)
            if r.attribute.value in ("Damage Taken", "Damage Dealt"):
                cat = r.damage_category.value
                for c in classes:
                    if c not in mult[target]:
                        continue
                    key = (target, c, r.attribute.value)
                    if cat in ("Normal", "Both"):
                        normal_rows.setdefault(key, []).append((is_cut, amt))
                    else:
                        skills_rows.setdefault(key, []).append((is_cut, amt))
                continue
        for key in set(normal_rows) | set(skills_rows):
            amounts = normal_rows.get(key) or skills_rows.get(key, [])
            target, c, attr = key
            for is_cut, amt in amounts:
                if attr == "Damage Taken":
                    if is_cut:
                        dt_cut[(target, c)] = dt_cut.get((target, c), 0.0) + amt
                    else:
                        mult[target][c]["tough"] *= 1.0 / (1.0 + amt)   # target takes +x more
                else:
                    if is_cut:
                        dd_cut[(target, c)] = dd_cut.get((target, c), 0.0) + amt
                    else:
                        mult[target][c]["off"] *= (1.0 + amt)           # +20% dealt ~ x1.20 offence
    for (target, c), total in dt_cut.items():
        mult[target][c]["tough"] *= (1.0 + total)       # -25% taken = 1/(1.25) taken ~ x1.25 tough
    for (target, c), total in dd_cut.items():
        mult[target][c]["off"] /= (1.0 + total)         # enemy -20% dealt: offence / 1.20
    for (target, c, attr), total in skill_pile.items():
        mult[target][c][_ATTR[attr]] *= (1.0 + total)
    for (target, c, attr), total in special_pile.items():
        item = pools.get(target, {}).get(attr, 0.0)      # widget ADDS to the item pool
        mult[target][c][_ATTR[attr]] *= (1.0 + item + total) / (1.0 + item)
    for (target, c, attr), total in cut_pile.items():
        mult[target][c][_ATTR[attr]] /= (1.0 + total)
    return mult


def _eff_index(units, side_mult) -> float:
    """Per-side strength: n x (offence x toughness)^(1/4) per stack, hero folds applied.

    2026-10-19 (tiers above T10): construct now gives a T11 / T12 stack the T10 base (construct.tier_base), and the turn
    engine multiplies its hits by the MEASURED net tier step (wos_sim/tier_steps.py, pvp_turn_engine._tier_step).
    The index follows: offence x tier_steps.factor(class, tier, "dealer"), toughness x factor(class, tier, "victim").
    Both factors are exactly 1.0 at or below T10, so a T10 matchup is byte-identical."""
    total = 0.0
    for u in units:
        m = side_mult.get(u.troop.value, {"off": 1.0, "tough": 1.0})
        off = u.astat[S.ATTACK] * u.astat[S.LETHALITY] * m["off"]
        tough = u.astat[S.DEFENSE] * u.astat[S.HEALTH] * m["tough"]
        if u.tier > tier_steps.TABLE_TIER:
            off *= tier_steps.factor(u.troop.value, u.tier, "dealer")
            tough *= tier_steps.factor(u.troop.value, u.tier, "victim")
        if off > 0 and tough > 0:
            total += u.n * (off * tough) ** 0.25
    return total


def joiner_blind_ratio(con, skill_defs) -> float:
    """attacker / defender strength with every JOINER removed: the troops plus
    the CAPTAINS' own stat skills (the same fold _joiner_mults applies to
    captains, nothing else). This is the "joiner-blind" ratio the decisive-
    disagree branch measures the joiner share against: the simulation applies
    the captains' skills, so only the joiners count as what it is blind to.
    With no captain stat skill (or before captains were folded, 2026-10-02) it is
    the plain troop-only ratio kernel._strength_index gives."""
    mult = _joiner_mults([s for s in skill_defs if getattr(s, "role", None) == "captain"],
                         item_pools(con))
    a = _eff_index(con.attacker_units, mult["attacker"])
    d = _eff_index(con.defender_units, mult["defender"])
    return (a / d) if d > 0 else 1.0


def effective_ratio(con) -> float:
    """attacker_effective_strength / defender_effective_strength, joiners folded in."""
    from wos_sim.pvp_turn_engine import skill_defs_from_matchup
    mult = _joiner_mults(skill_defs_from_matchup(con), item_pools(con))
    a = _eff_index(con.attacker_units, mult["attacker"])
    d = _eff_index(con.defender_units, mult["defender"])
    return (a / d) if d > 0 else 1.0


def _sigmoid_att(ratio: float) -> float:
    x = K_SLOPE * math.log(ratio) + math.log(PARITY / (1.0 - PARITY))
    return 1.0 / (1.0 + math.exp(-x))


def hybrid_win_prob_ex(con, p_turn_own: float, blind_near_even: bool = False,
                       stability: float | None = None,
                       r_blind_own: float | None = None) -> dict:
    """Full-detail rule behind ``hybrid_win_prob``. See module docstring for the
    branch shape; the 2026-09-10 paragraphs below document the call-stability
    near-even value, the no-cliff blend, the monotonicity guard, and (Changes A
    and C) the joiner-aware stability sweep and the joiner-share blend weight.

    p_turn_own is the turn engine's own-side win fraction (mutual counted the
    same way the summary does). `blind_near_even` is the troop-only strength
    probe's coin-flip flag: a battle it already called a coin flip must not be
    UPGRADED to a confident (silent) call by the effective-strength gap - the
    structural garrison upsets (a weak attacker beating a strong defender) have a
    decisive effective ratio but the sim gets them wrong, so they stay coin flips
    rather than becoming confident-wrong silent misses. `stability` is the
    call-stability S from ``kernel.call_stability`` (fraction of own-strength
    perturbations across the existing band at which own wins); when omitted the
    near-even value falls back to the point sim (byte-identical to the old rule).
    `r_blind_own` is the TROOP-ONLY (joiner-blind) own-side strength ratio; when
    given, a decisive disagreement is weighted toward the full strength override
    in proportion to how much of the log strength-gap is joiner-driven (see
    module docstring); when omitted (None) the blend is unchanged (byte-identical
    to the pre-Change-C rule).

    Returns {"p": float, "near_even": bool, "branch": str, "stability": float,
             "r_own": float, "p_sig_own": float, "near_even_value": float,
             "joiner_share": float, "blend_weight": float}.
    branch in {"near_even", "decisive_disagree", "decisive_agree",
    "decisive_agree_knife_edge"}."""
    ratio = effective_ratio(con)
    r_own = ratio if con.own_is_attacker else (1.0 / ratio if ratio > 0 else 1.0)
    decisive = abs(math.log(ratio)) > math.log(1.0 + BAND) if ratio > 0 else False

    p_att_sig = _sigmoid_att(ratio)
    p_sig_own = p_att_sig if con.own_is_attacker else (1.0 - p_att_sig)

    turn_owner_own = p_turn_own >= 0.5
    strength_owner_own = r_own >= 1.0

    # --- near-even value from call-stability S (falls back to the point sim) ---
    s = p_turn_own if stability is None else stability
    # SIGN GUARD (G12 winner-lock): S may never put the displayed value on the
    # other side of 0.5 from the point sim's call.
    s = max(s, 0.5) if turn_owner_own else min(s, 0.5 - 1e-9)   # strict: the >=0.5 tie-break must never flip a sim-says-lose call
    near_val = 0.5 + (s - 0.5) * DAMP          # robust win -> 0.75, robust loss -> 0.25,
                                               # knife-edge -> ~0.50 (endpoints unchanged)

    base = {"stability": s, "r_own": r_own, "p_sig_own": p_sig_own,
            "near_even_value": near_val}

    if not decisive:
        return {**base, "p": near_val, "near_even": True, "branch": "near_even",
                "joiner_share": 0.0, "blend_weight": 0.0}

    # Joiner share of the decisive gap: the fraction of the log strength-gap that
    # disappears once joiners are removed. The sim is blind to joiners for the
    # winner (module docstring; still measured on the 0-vs-4 fixture, where it
    # calls own the winner at p_turn 1.0), so a joiner-driven disagreement gets
    # the strength override in proportion to j.
    lr = math.log(r_own) if r_own > 0 else 0.0
    if r_blind_own is not None and r_blind_own > 0 and abs(lr) > 1e-9:
        j = min(1.0, max(0.0, abs(lr - math.log(r_blind_own)) / abs(lr)))
    else:
        j = 0.0
    # 2026-10-01 (decisive-disagree rework, the follow-up Martin asked for after
    # the 2026-09-28 RAW_05 miss). Until now the blend weight was max(w, j) with
    # w the edge distance (0 at the band edge, 1 one band-width further out), so
    # a TROOP-driven disagreement (j ~ 0) still drifted all the way to the
    # strength sigmoid as the ratio grew -- and it started from near_val, which
    # the sign guard pins at exactly 0.5 whenever the joiner-folded kernel sweep
    # sides with the index against the turn engine, so ANY weight crossed to the
    # index's side: RAW_04 (real loss, sim 0.20) read 0.976 and RAW_05 (real
    # loss, sim 0.25) read 0.991, unflagged. Those are the two real decisive
    # disagreements on record and the turn engine was right in both. The edge
    # distance is dropped: the weight is the joiner share alone. A troop-driven
    # disagreement now stays at the near-even value (the sim saw the troops; its
    # contrary call is informative) and the joiner-driven 0-vs-4 override is
    # unchanged (w_eff was already j there). Monotone in own strength (flat, then
    # the sim's flip lifts it: no dip at the branch boundary) and continuous at
    # the band edge for j = 0. No new constant.
    w_eff = j
    disagree_val = near_val + (p_sig_own - near_val) * w_eff

    if turn_owner_own != strength_owner_own:
        # strength decisively contradicts the sim: move from the near-even value
        # toward the strength sigmoid by the joiner share. The badge follows the
        # number: a value inside the near-even display range (0.5 +- DAMP/2, the
        # only values the near-even branch can show) carries the coin-flip badge
        # -- a hedged compromise is never labelled "directional" (RAW_04 0.531,
        # RAW_05 0.509: flagged, no longer silent misses) -- while a value beyond
        # it (the 0-vs-4 override, 0.162) stays directional.
        hedged = abs(disagree_val - 0.5) < DAMP / 2.0
        return {**base, "p": disagree_val, "near_even": hedged,
                "branch": "decisive_disagree",
                "joiner_share": j, "blend_weight": w_eff}
    if blind_near_even:
        # both measures agree but the troop-only probe says knife-edge: keep the
        # hedged badge, but two AGREEING signals may never read less confident
        # than the disagree branch does at this same r. REVISED 2026-09-10 after the
        # Brier gate: that "monotonicity guard" (max of near_val and the disagree
        # blend) pushed RAW_05 -- a REAL lost battle -- from 0.75 to 0.991, exactly
        # the confident-wrong silent miss the module docstring forbids. Restored to
        # the original design: the sim's own hold rate tempered by the MEASURED
        # DAMP, so a fragile call never exceeds the 0.75 near-even ceiling. Cost:
        # a <=0.05 dip at the disagree->knife-edge boundary on a synthetic troop
        # ladder (the sim flips lose->win there); honesty on real battles wins.
        p = 0.5 + (p_turn_own - 0.5) * DAMP
        return {**base, "p": p, "near_even": True,
                "branch": "decisive_agree_knife_edge",
                "joiner_share": j, "blend_weight": w_eff}
    # A decisive, AGREEING call earns the sim's raw number only in proportion to its
    # STABILITY: trust = DAMP at s = 0.5 (a knife-edge reads like the near-even
    # ceiling) rising linearly to 1.0 at |s - 0.5| = 0.5 (unanimous across the
    # +-BAND, either side). Only measured quantities (S, DAMP); no new constant.
    # 2026-09-11: the measured DT rule moved Gen15_50_10_40's tipping point so the
    # x1.25-troops rung sat here at a raw 1.00 with S = 0.53 (9/17 perturbations),
    # right beside a knife-edge 0.75 -- a 0.25 DROP as troops rose. Unanimous calls
    # (expX2, RAW_04: S = 1.0) are unchanged, so G12 and the Brier gate do not move.
    trust = DAMP + (1.0 - DAMP) * min(1.0, abs(s - 0.5) / 0.5)
    p = 0.5 + (p_turn_own - 0.5) * trust
    return {**base, "p": p, "near_even": False, "branch": "decisive_agree",
            "joiner_share": j, "blend_weight": w_eff}


def hybrid_win_prob(con, p_turn_own: float, blind_near_even: bool = False) -> tuple[float, bool]:
    """Return (displayed_p_win_own, near_even). Thin wrapper over
    ``hybrid_win_prob_ex`` (stability omitted -> falls back to the point sim).
    The near-even and disagree branches then reproduce the pre-2026-09-10 rule;
    since 2026-09-16 the decisive-agree branch is trust-scaled by |s - 0.5|, so a
    FRACTIONAL p_turn_own reads slightly hedged here too. No live caller uses
    this wrapper (api.py always supplies a real stability). See the module
    docstring for the rule and ``hybrid_win_prob_ex`` for the field detail."""
    res = hybrid_win_prob_ex(con, p_turn_own, blind_near_even=blind_near_even)
    return res["p"], res["near_even"]
