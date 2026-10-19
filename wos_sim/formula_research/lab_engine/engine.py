"""Stage 8R / R0 -- the lab engine: ONE turn-by-turn simulation whose per-turn damage IS the lab law.

STATE (design 4.1).  Per side, per (class, tier, FC) stack: whole troops alive `n` and an HP accumulator in
units of ONE troop's HP pool (exact `fractions.Fraction` arithmetic, so the whole-turn identities below hold
by construction, not by rounding luck).

TURN (design 4.2, GAME_RULES s.4: simultaneous).  For turn = 1 .. 1500: each side's damage onto the enemy
front unit is computed from the SAME start-of-turn counts; casualties of both sides are removed together at
the end of the turn.  The damage of a dealer stack of n live units onto one target unit is
        P(n) / t_unit                                            target-HP-pools per turn
with t_unit the per-unit clock (cells.py, the frozen stage-6 tables) and P the pooling function
(pooling.py: measured regimes, the C-normalised rule beyond them); rates of several dealer stacks onto one
target ADD.  A partly damaged troop fires at full strength (HP mode, design 4.6): output comes from whole
live troops only.

GATOT TARGETS (design 4.4, applied after eval-R0).  The budget model (linear volley pooling against a per-
copy budget B) was solved with the dealer volley held at its STARTING count; under HP mode it is
contradicted by its own solve rows (F_MM_33, F_Lan_67, 205v1).  By default a hero-less dealer therefore
races the plain law into the Gatot unit (a lower bound on its clock) and the answer abstains
"gatot_shield_mechanism_unknown" whenever that clock decides the battle or kills a unit of the winner.  The
shield's FORM is MEASURED: a flat absorb once per turn (2026-10-10: with no shield on the dying side the clock ratio
equals the burst ratio, E02 / E03 x1.2029; design v2.8, test T9d closed), for the whole shielded class, not per troop,
and its size does not depend on the shielded side's troop count (2026-10-17, "Lab tests for the eight open gaps" 3A /
3B / 3C, B00015 / B00016 / B00018: Colonel Mueller's Gatot L2 on 5,000 T1 Infantry 607 turns, + Hendrik L4 502,
2,500 Infantry 304 = exactly half).  Its SIZE is SUPPORTED (round 3, 2026-10-19, gap_tests_round3_gatot_shield_size.py):
about 0.41-0.45 T1 Infantry a turn at Mueller's level 2 (3A / 3B / 3C) and about 0.50 at Alpaca's level 3 (3D, B00048;
her 3/3/3 never read from a skill page, and her level-3 burst factor sits 3-6 % above face value), applied AFTER Defense
(a number of troops' worth, not damage before the Defense division).  Its GROWTH with level and with Attack is OPEN:
the text-sized step x1.58 from L2 to L3 is disfavoured on one instrument (the L3 / L2 ratio 1.21 +- 0.12 on the share
route), a constant absorb is not excluded.  The text ("a shield with protection equal to Attack x 12 % for 1 turn" at
L2, 30 % at L5) does not convert into the law's
units -- the law fixes only the ratio A x L / (D x H), not an absolute damage scale (Crystal Shield's 36 damage has the
same problem, troops.py) -- and the Crystal Shield conversion (damage / (t_unit x A_d x L_d)) turns Mueller's 12 % x
Attack 5.91 into 0.00003 of a troop per turn against the ten T5 Marksmen, 1 / 18,000 of the measured absorb (bounded
probe 2026-10-17, report only).  With the growth law OPEN no absorb is applied, the flag
"gatot_shield_mechanism_unknown" keeps its name and the abstain stays.  The budget
survives only as the branches gatot_budget="start" (replication) and "live".  A capped gate adds ZERO damage:
stage5_composition's 1/(CAP+1) is a clock marker, counted as damage only in the closed-form replication
(`cap_sentinel_as_damage`).

THE CLOSED FORM AS A SPECIAL CASE.  stage5_composition.predict_battle computes two independent clocks with
every dealer firing at its starting count and literal sqrt(N) pooling.  `Options.closed_form()` runs this
same turn loop with exactly those two shortcuts and reproduces predict_battle's winner, end turn and both
sides' losses on every corpus row (stage8r_scoreboard [1]); the default departs from it only through HP
mode, the pooling rule beyond the measured range, the FITTED S-curve and the Gatot budget being off, and
the capped-gate marker not being damage.

DEATHS ON WHOLE TURNS (design 4.5).  The accumulator reproduces, by construction:
        ceil(t_unit)            1 dealer vs 1 target           (k * r >= 1  <=>  k >= t_unit)
        ceil(k * t_unit)        k-th of N targets, carry-over  (linear target count, MEASURED <= 18)
        ceil(t_unit / sqrt(N))  N <= 5 dealers on one target   (sqrt(N) pooling, MEASURED)
Whole-turn tests carry the law files' own float guard (stage6_lab_kits.EPS = 1e-9 TURNS: "an exact
integer pool is not pushed up one turn by float noise"), expressed in pools as EPS x the turn's rate.

TARGET-SIDE REGIMES (static, decided from the starting armies).  R3 (`composition="front"`, the DEFAULT):
  single       one unit in total
  linear       one class in ONE stack, N > 1 units, not Gatot-led, count_law "linear_unless_gatot" (the
               measured linear target count; > 18 units flagged ASSUMED)
  tanking      ONLY the measured composition regime (`_duo_regime`): the dealer side is the Alpaca duo (a KNOWN
               copy: one T1 Gatot-led Infantry + one T1 Vulcanus-led Marksman) and the target is MUELLER's AURA'D
               Gatot-led T1 front on a measured rung: N = 2..5 Infantry, or one Infantry + k = 1..5 or 10
               backliners of one class.  The i-th front unit dies once it has taken (first 33/78 | middle 54/78
               | last 57/78) x one pool counted from the previous front death turn; backline units die on the
               MEASURED mop-up cadence t_front + max(ceil(4j/3), latency MM 2 / Lan 3) (stage5_composition
               docstring, design L14 / L15).  No app profile carries a Gatot copy, so no app input is in it.
  front        everything else with more than one unit (several classes, several stacks of one class, a
               Gatot-led multi-unit side outside the duo regime): every dealer stack hits the enemy FRONT
               class (absorption order Infantry -> Lancer -> Marksman, MEASURED); per-stack HP accumulators;
               the damage beyond the front class's last troop flows to the next class IN THE SAME TURN
               (HP-limited, ASSUMED at army scale, design 4.5); no cadence rule and no tanking factor.  A class
               of several stacks (mixed tiers) is hit ONE TROOP AT A TIME as one stack is (the measured linear
               count); the next troop comes from the stack with the most standing troops, ties to the troop that
               dies sooner; each troop dies on its own stack's per-unit clock and a death's excess goes to the
               next troop in the same turn (ASSUMED: `_focus`, `_apply_front`; two identical stacks = one merged
               stack).  The rule LEVELS the stacks (9 T1 + 1 T3: the T3 dies last) -- a choice, not the analogue
               of a random pick; a mixed-tier class whose surviving tier changes the reverse clock decides it.
               A hero packet whose skill names another live class is a REDIRECTED stream that starts on that
               class (R3 machinery, flagged R4).
A Gatot-led front of SEVERAL units gets the one-unit front's Gatot handling (R3, eval-R3 condition 2): a dealer
racing it shield-free has a lower-bound clock and the monotonicity guard abstains where that clock decides.
POOLING SCOPE (R3, eval-R3 condition 1): the stacks of one class of a side pool together (regime from the class's
starting total, P from its live total, shared by count), so the same troops filed in different stacks give the
same battle; "side" (the side's total beyond the measured range, the R0 branch) is the printed alternative, and
class vs side scope is ASSUMED; "stack" is R0 / R2's per-stack pooling, kept for the closed form.
The other readings: "front_hp" = "front" everywhere, the duo regime too (the HP-limited reading the owner's
T6b decides against the cadence); "stage5" = the R0 / R2 dispatch, exactly stage5_composition's (tanking +
mop-up for every multi-unit side that is not a one-class non-Gatot side; the closed form's reading);
"hp_limited" = the R0 branch (per-stack overflow in stack order, no class sharing).

CAP (MEASURED, design L16): at the end of turn 1500 with both sides alive the ATTACKER loses.  2026-10-17 (GAME_RULES
s.6v, "The gap tests of 2026-10-17"): B00007 (1C-1, the whale's FC10 T10 Infantry with Gatot against Colonel Mueller's
5,000 T1 Infantry) and B00021 (the same without Gatot) stopped at 1,500 turns with both sides alive, the defender
declared the winner.

ROLES: no attacker / defender term anywhere in the turn loop (MEASURED 2026-10-17: the role-swap pair B00012 / B00014,
Type 1, Alpaca's FC1 and Colonel Mueller's ordinary T1 Infantry, 1,000 each, no heroes, gives identical casualties in
both roles).  The engine gets both winners but keeps 253 of Mueller's troops where the reports keep 164: an
account-level residual, OPEN (ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md section D).

TIE.  Both sides wiped on the same turn is a MUTUAL wipe (GAME_RULES 2026-07-02 rule 2: they exist).  The
closed-form law (and the app) credit it to the attacker; the answer reports "mutual" and SCORES it under
that convention, flagged (no battle pins what the report shows).

Nothing here is wired into the app (R0).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from fractions import Fraction

from wos_sim.formula_research import stage5_composition as comp
from wos_sim.formula_research import stage6_lab_kits as lab
from wos_sim.formula_research import stage6_tables as t6
from wos_sim.models import DamageCategory
from . import cells, kits, pooling, troops
from .provenance import Provenance

CAP_TURNS = t6.CAP_TURNS            # 1500, MEASURED (design L16; again 2026-10-17: B00007, B00021 -- module docstring)
EPS_TURNS = lab.EPS                 # the law files' whole-turn float guard (1e-9 turns)
_EPS = Fraction(EPS_TURNS)
#: Infantry -> Lancer -> Marksman.  As the ABSORPTION order (which class takes the hits) MEASURED, GAME_RULES s.4.  As the
#: order of the ATTACKS inside a turn (the hero channels read it as pvp_turn_engine's ORDER: a TARGET CURSE rolled by an
#: earlier class covers the later classes' hits, heroes.curse_covered; a next-attack rider lands on the next class; the
#: attack counters count in it) ASSUMED: GAME_RULES s.4 says nothing about which class attacks first; 8A 2026-10-17
#: (B00024) supports Infantry before Marksmen only jointly with the cross-class curse coverage; the Lancers' place is
#: untested (round 2: 8D).
CLASS_ORDER = comp.ABSORB_ORDER

COUNT_LAWS = ("linear_unless_gatot", "legacy")
DEALER_OUTPUT = ("live", "start")
COMPOSITIONS = ("front", "front_hp", "stage5", "hp_limited")
R3_COMPOSITIONS = ("front", "front_hp")
POOLING_BRANCHES = ("L", "C", "sqrt")

#: the measured composition regime's rungs (stage5_composition docstring), all fought by Mueller's aura'd Gatot-led
#: front against the Alpaca duo: the N-Infantry ladder's multi-unit rungs N = 2..5 (90/144/198/252; N = 1 is one
#: unit) and the backline mop-up ladders' rungs k = 1..5, 10 (Marksman end-33 = 2/3/4/6/7/14, Lancer 3/3/4/6/7/14).
#: The rungs themselves, not a range: k = 6..9 lie between measured rungs and are NOT in the regime
DUO_FRONT_RUNGS = (2, 3, 4, 5)
DUO_BACKLINE_RUNGS = (1, 2, 3, 4, 5, 10)
#: kit keys the measured sides carried (anything else is another hero: outside the regime)
_DUO_DEALER_KEYS = frozenset({"gatot", "vulcanus", "gatot_state", "gatot_levels", "royal_legion_level"})
_DUO_TARGET_KEYS = frozenset({"gatot", "gatot_state", "gatot_levels", "royal_legion_level"})
POOL_SCOPES = ("class", "side", "stack")


@dataclass(frozen=True)
class Options:
    """Every reading the engine can take.  The defaults are the engine's reading (R0, with R3's multi-class
    composition); `closed_form()` is the exact replication of stage5_composition.predict_battle (used to prove the
    turn loop reproduces the law)."""
    count_law: str = "linear_unless_gatot"   # | "legacy" (every N>1 target tanked, the validators' W6)
    dealer_output: str = "live"              # | "start": every dealer fires at its starting count until
                                             #   the race ends -- the closed form's shortcut
    pooling_branch: str = "C"                # beyond the measured pooling range: "C" (the rule) |
                                             #   "L" (diagnostic) | "sqrt" (closed-form replication)
    fold_mode: str = "average"               # | "cadence" | "h6_model" (kits.FOLD_MODES)
    composition: str = "front"               # R3 default: front-class absorption, HP-limited overflow, the
                                             #   duo's tanking / mop-up only in its measured regime |
                                             #   "front_hp" (HP-limited everywhere, the T6b reading) |
                                             #   "stage5" (the R0 / R2 dispatch = the closed form's) |
                                             #   "hp_limited" (R0 branch, per-stack overflow)
    cells_mode: str = "stage6"               # | "derived_r6" (disabled R6 candidates, branch only)
    gatot_s_curve: bool = False              # the FITTED hero-led S-curve: OFF by default (review 2026-10-02)
    gatot_budget: str = "off"                # the Gatot budget absorb for hero-less dealers: "off" (DEFAULT,
                                             #   design 4.4: the shield is a flat absorb once per turn for
                                             #   the whole class (form MEASURED; size SUPPORTED, ~0.41-0.45 T1
                                             #   Infantry a turn at L2, ~0.50 at L3; growth with level and
                                             #   Attack OPEN) -> naive lower-bound clock + monotonicity
                                             #   guard) | "start" (replication: the
                                             #   volley at its STARTING count, the convention B was solved
                                             #   in) | "live" (the volley at its live count)
    cap_sentinel_as_damage: bool = False     # True ONLY in closed-form replication: stage5_composition's
                                             #   capped-gate clock marker 1/(CAP+1) counted as HP damage
    gatot_unresolved: str = "guard"          # a Gatot target whose copy / aura state is unresolved (always the
                                             #   case from an app profile): "guard" (R0: every hero-less class
                                             #   with a measured K races naively under the guard) | "frozen"
                                             #   (stage-6.5 rule the router has always applied: non-Infantry
                                             #   dealers abstain, an Infantry dealer races naively) -- R1 keeps
                                             #   the router's domain with "frozen" (no widening before R2/R3)
    turn_limit: int | None = None            # None = the 1500-turn cap
    until_wiped: bool = False                # ONE-direction runs only: no cap -- run until the target side is
                                             #   wiped (or provably never is): the INDEPENDENT clocks the
                                             #   router's notes report (no winner is read from them)
    pool_scope: str = "class"                # R3 (eval-R3 condition 1): the stacks of one CLASS of a side are
                                             #   pooled together (regime from the class's starting total, P
                                             #   from its live total) and share the class's P by count, so the
                                             #   same troops filed in different stacks give the same battle |
                                             #   "side": beyond the measured range the side's live total pooled
                                             #   once, shared by count (the R0 branch; class vs side scope is
                                             #   ASSUMED, decided by the pooling-scope ladder) | "stack": per
                                             #   dealer STACK (R0 / R2, the closed form's pooling)
    seed: int = 0                            # R2: the CRN seed of the hero channels' chance rolls (a battle
                                             #   without a chance skill draws nothing: one run = every run)
    apply_kits: bool = True                  # False = the kit-free law of validator sections A6/B6/C6
    directions: tuple = ("att", "def")       # one direction only = a section-mode clock
    anchor_t_solo: tuple = (None, None)      # (att_t_solo, def_t_solo): stage5 anchor mode (E6)
    apply_royal_legion: bool = False
    troop_skills: bool = True                # R4: troop passives, troop procs and T12 skills (lab_engine.troops);
                                             #   False = the R3 engine, troop-skill-free
    ambusher: str = "extra"                  # R4: "extra" (owner rule: an extra whole-stack attack on the
                                             #   Marksmen) | "redirect" (branch: the normal attack goes there)
    ambusher_no_mm: str = "rearmost"         # R4 (eval-R4 condition 1, DECIDED): where an Ambusher strike lands
                                             #   when the enemy has NO Marksmen standing: "rearmost" (the rearmost
                                             #   standing class, ASSUMED: GAME_RULES s.4 "bypassing the front
                                             #   line"; with Marksmen standing it IS the Marksmen) | "front" (branch:
                                             #   the normal target) | "none" (branch: nowhere -- RAW_07 contradicts
                                             #   it: 12,584 Ambusher kills against a side with no Marksmen)
    g_l_hold: tuple = ()                     # REPORT ONLY counterfactual (eval-R4 condition 2): the classes whose
                                             #   G_l above their last MEASURED rung is held at that rung's value
                                             #   instead of the stage-6 extrapolation / the T10 stand-in
    incandescent: str = "half"               # R4, Incandescent Field's "half damage" (design A11): "half" (the
                                             #   text, x 0.5 on the hit) | "divisor" (branch: a 50 % damage-taken
                                             #   cut inside the one pooled divisor, the army engine's 1 / 1.5)
    beyond_table: str = "measured_steps"     # tiers above the law's tables (T1-T10), 2026-10-20: "measured_steps"
                                             #   (DEFAULT: the T10 base of the class and FC, the T10 cell divided
                                             #   (G_w) / multiplied (G_l) by wos_sim.tier_steps' net step -- Infantry
                                             #   dealers MEASURED, 1C B00007-B00009; the rest SUPPORTED on pooling
                                             #   rule C, flagged; cells.py "ABOVE T10") | "refuse" (R4: raise) |
                                             #   "t10_standin" (REPORT ONLY: the T10 rung's cells stand in, flagged
                                             #   extrapolated, design 4.11 T8)
    curse_coverage: str = "cross_class"      # 2026-10-17 (heroes.CURSE_COVERAGES): how far a TARGET CURSE (Mia S1,
                                             #   Flora S1) reaches inside its turn: "cross_class" (DEFAULT, SUPPORTED
                                             #   for Mia by 8A: the struck class is cursed for the rest of the turn,
                                             #   the rolling class's hits and every later-attacking friendly class's) |
                                             #   "own_class" (branch, the 2026-10-10 reading, REJECTED by 8A: only the
                                             #   rolling class's own hits)

    @classmethod
    def closed_form(cls, count_law="linear_unless_gatot", gatot_s_curve=True):
        """stage5_composition.predict_battle exactly: dealers at their starting count, literal sqrt(N),
        the budget gate at the starting volley, the S-curve ON, and its capped-gate clock marker
        1/(CAP+1) counted as damage (the closed form's artifact: a capped front still dies at
        ceil(33/78 x 1501) = 636 when it tanks) -- replication only, never an engine reading."""
        return cls(count_law=count_law, dealer_output="start", pooling_branch="sqrt",
                   gatot_s_curve=gatot_s_curve, gatot_budget="start", cap_sentinel_as_damage=True,
                   composition="stage5", pool_scope="stack")


@dataclass
class Result:
    winner: str                     # attacker | defender | mutual | uncertain
    turns: int | None
    survivors: dict                 # {"attacker": int, "defender": int} at the end turn
    capped: bool = False
    att_deaths: list = field(default_factory=list)     # [(turn, cls)] attacker units dying
    def_deaths: list = field(default_factory=list)
    wipe_turn: dict = field(default_factory=dict)      # {"att": turn|None, "def": turn|None}
    t_cross: dict = field(default_factory=dict)        # {"att": float|None, "def": ...} sub-turn crossing
    abstain: dict | None = None
    provenance: Provenance = field(default_factory=Provenance)
    options: Options = field(default_factory=Options)
    beyond_measured_pooling: bool = False
    gate_engaged: bool = False                         # a Gatot budget / S-curve question arose
    multi_stack_beyond: bool = False                   # a multi-stack dealer side pooled beyond the measured range
    naive: dict = field(default_factory=dict)          # {"att"|"def": abstain flag} of a direction that raced
                                                       #   NAIVELY (shield-free lower bound) into a Gatot target
    hero_triggers: dict = field(default_factory=dict)  # R2: {(side, role, hero, slot): fire events} of the channels
    regimes: dict = field(default_factory=dict)        # R3: {"att"|"def": that side's target regime}
    troop_triggers: dict = field(default_factory=dict)  # R4: {(side, class, troop skill): procs}
    ambush_strikes: dict = field(default_factory=dict)  # R4: {(dealer side, struck class): (Ambusher strikes that
                                                        #   landed, troops' worth delivered to that class's first stack)}
    damage_by_source: dict = field(default_factory=dict)  # R4: {(dealer side, source): troops' worth of damage
                                                        #   delivered to the struck stack} (kill-share diagnostic)

    @property
    def scored_winner(self):
        """The winner under the closed-form / app convention (a mutual wipe counts for the attacker)."""
        return "attacker" if self.winner == "mutual" else self.winner


# =========================================================================== stacks and sides
class _Stack:
    __slots__ = ("idx", "cls", "tier", "fc", "n0", "eff", "panel_pct", "dead", "cum")

    def __init__(self, idx, d):
        self.idx = idx
        self.cls, self.tier, self.fc = d["cls"], d["tier"], d.get("fc")
        self.n0 = d["count"]
        self.eff = d["eff"]
        self.panel_pct = d.get("panel_pct")
        self.dead = 0
        self.cum = Fraction(0)

    @property
    def n(self):
        return self.n0 - self.dead

    def as_dict(self, count=None):
        return {"cls": self.cls, "tier": self.tier, "fc": self.fc, "eff": self.eff,
                "count": self.n0 if count is None else count, "panel_pct": self.panel_pct}


class _Side:
    def __init__(self, name, stacks, kit):
        self.name = name                       # "att" | "def"
        self.stacks = [_Stack(i, s) for i, s in enumerate(stacks)]
        self.kit = kit
        self.n_total0 = sum(s.n0 for s in self.stacks)
        self.front_cls = self.stacks[0].cls
        self.fronts = [s for s in self.stacks if s.cls == self.front_cls]
        self.backs = [s for s in self.stacks if s.cls != self.front_cls]
        self.regime = None
        self.duo_regime = False                # R3: tanking because the side is in the MEASURED duo regime
        self.focus = {}                        # R3 "front" regime: class -> the stack whose troop is being hit
        self.deaths = []                       # [(turn, cls)]
        self.t_cross_last = None
        # tanking state
        self.tank_factors = []
        self.tank_i = 0
        self.phase = Fraction(0)
        self.t_front = None
        self.mopup = []                        # [(turn, stack)] scheduled backline deaths

    @property
    def alive(self):
        return sum(s.n for s in self.stacks)

    @property
    def gatot_led(self):
        return bool(self.kit and self.kit.get("gatot"))

    def record(self, turn, stack, k, t_cross=None):
        for _ in range(k):
            self.deaths.append((turn, stack.cls))
        stack.dead += k
        if t_cross is not None:
            self.t_cross_last = t_cross


def _gatot_copy(kit) -> str | None:
    """The Gatot COPY a kit names ("mueller" / "alpaca" / "farseer"; the 6.5 instrument tokens mapped), None when
    the kit carries no copy (gatot=True, as every app profile does)."""
    token = (kit or {}).get("gatot")
    if not isinstance(token, str):
        return None
    return comp._LEGACY_TOKEN_COPY.get(token, token)


def _duo_regime(dealer: _Side | None, side: _Side) -> bool:
    """R3 (eval-R3 condition 2): is `side`, dealt into by `dealer`, EXACTLY the measured composition regime
    (stage5_composition docstring: Meuller_Alpaca_v5_8_Battle + the 2v2 + the manual ladders)?

    Dealer: the ALPACA duo, a KNOWN copy -- one T1 Gatot-led Infantry and one T1 Vulcanus-led Marksman, one unit each
    (FC1 or FC not recorded: the corpus records the same duo both ways), no other hero.  A profile never carries
    the copy, so no app input is ever in the regime.  Target: MUELLER's AURA'D Gatot-led T1 front (copy and state
    as stage5_composition._gatot_resolve reads them; no other hero), on a measured rung: an Infantry stack of N in
    DUO_FRONT_RUNGS, or ONE Infantry plus one backline stack (Lancer or Marksman) of k in DUO_BACKLINE_RUNGS.
    Anything else -- a hero-less or other-hero front, another Gatot copy, an unknown copy, k = 6..9 -- is outside
    the regime: the "front" reading, ASSUMED, no tanking factor and no cadence.  (The naked pair at N = 2 was
    measured in ANCHOR mode only: the stage-5 dispatch keeps it there.)"""
    if dealer is None or not dealer.kit or not side.kit:
        return False
    dk, tk = dealer.kit, side.kit
    if _gatot_copy(dk) != "alpaca" or not dk.get("vulcanus") or set(dk) - _DUO_DEALER_KEYS:
        return False
    if set(tk) - _DUO_TARGET_KEYS:
        return False
    shape = sorted((s.cls, s.tier, s.n0) for s in dealer.stacks)
    if shape != [("Infantry", 1, 1), ("Marksman", 1, 1)] or any(s.fc not in (None, 1) for s in dealer.stacks):
        return False
    if any(s.tier != 1 for s in side.stacks) or side.front_cls != "Infantry" or len(side.fronts) != 1:
        return False
    copy, state, _flags = comp._gatot_resolve(tk, side.fronts[0].as_dict())
    if (copy, state) != ("mueller", "aurad"):
        return False
    n_front = side.fronts[0].n0
    if not side.backs:
        return n_front in DUO_FRONT_RUNGS
    return (n_front == 1 and len(side.backs) == 1 and side.backs[0].cls in ("Lancer", "Marksman")
            and side.backs[0].n0 in DUO_BACKLINE_RUNGS)


def _target_regime(side: _Side, opt: Options, anchored: bool, dealer: _Side | None = None) -> str:
    """R3 (`composition` "front" / "front_hp", count_law "linear_unless_gatot", not anchored): single | the
    measured duo regime's tanking ("front" only) | linear (one class in one stack, not Gatot-led) | front.
    Otherwise stage5_composition.army_kill_timeline's dispatch, verbatim, plus the R0 hp_limited branch (the
    closed form, the validators' legacy count law and the stage-5 anchor mode keep it)."""
    n_back = sum(s.n0 for s in side.backs)
    if side.n_total0 == 1:
        return "single"
    if opt.composition in R3_COMPOSITIONS and opt.count_law == "linear_unless_gatot" and not anchored:
        if opt.composition == "front" and _duo_regime(dealer, side):
            side.duo_regime = True
            return "tanking"
        if len(side.stacks) == 1 and not side.gatot_led:
            return "linear"
        return "front"
    if (opt.count_law == "linear_unless_gatot" and not anchored and n_back == 0
            and not side.gatot_led):
        return "linear"
    if opt.composition == "hp_limited" and n_back > 0 and not side.gatot_led and not anchored:
        return "hp_limited"
    return "tanking"


def _tank_factors(side: _Side):
    n_front = sum(s.n0 for s in side.fronts)
    n_back = sum(s.n0 for s in side.backs)
    out = []
    for i in range(n_front):
        if i == 0:
            out.append(comp.TANK_FIRST)
        elif i == n_front - 1 and n_back == 0:
            out.append(comp.TANK_LAST)
        else:
            out.append(comp.TANK_MIDDLE)
    return out


def _record_gate_k(prov: Provenance, gflags):
    """The per-edge K(Lan->Inf) a Lancer dealer's budget-gate rate used (stage5_composition._k_laninf_gate)."""
    kl = comp._gatot_kit_frozen()["k_laninf"]
    if "gatot_k_laninf_T6_edge" in gflags:
        prov.cell("K_LanInf_gate", "T6", kl["T6"], "edge_implied", "40/41 T6-FC1-Lancer edge vs Mueller")
    elif "gatot_k_laninf_T3_edge(ordinary-base caveat)" in gflags:
        prov.cell("K_LanInf_gate", "T3", kl["T3_ordinary"], "edge_implied", "66/67 T3-Lancer edge vs FarSeer")
    elif "gatot_k_laninf_span_checked" in gflags:
        prov.cell("K_LanInf_gate", "span", kl["T6"], "extrapolated",
                  "T6 edge value, verdict required invariant across the robustness span")


class _Stream:
    """R3: one part of a turn's damage onto a "front"-regime side -- the class it lands on first, and per live
    target stack idx (undefended rate onto that stack, the damage in that stack's HP pools IF THE WHOLE STREAM
    hit it).  `redirect`: the skill a redirected packet came from (None = the normal stream)."""
    __slots__ = ("cls", "per", "redirect")

    def __init__(self, cls, per, redirect=None):
        self.cls, self.per, self.redirect = cls, per, redirect


# =========================================================================== one race direction
class _Direction:
    """Dealer side X -> target side Y: the per-turn incoming damage (rates cached by X's live counts)."""

    def __init__(self, name, dealer: _Side, target: _Side, plan, opt: Options, prov: Provenance,
                 n_a0, n_b0, anchor):
        self.name, self.X, self.Y, self.plan, self.opt, self.prov = name, dealer, target, plan, opt, prov
        self.n_a0, self.n_b0, self.anchor = n_a0, n_b0, anchor
        self.dealer_kit = dealer.kit if opt.apply_kits else None
        self.target_kit = target.kit if opt.apply_kits else None
        self.cache = {}
        self.parts = {}             # (counts, target idx) -> [(dealer stack, its rate)] (R2 hero channels)
        self.chan = None            # heroes.Channels of the battle (R2), set by simulate
        self.gate = None            # the Gatot copy when the frozen gate function computes the rate
        self.gate_kind = None       # "budget" | "scurve" | "other" (the gate abstains) | None
        self.naive_flag = None      # abstain flag of a naive (shield-free, lower-bound) clock, or None
        self.abstain = None
        self.regimes = {}           # dealer stack idx -> pooling regime
        self.multi_front = False    # R3: the target's Gatot-led front has more than one unit
        self.layer = None           # R4: troops.TroopLayer of the battle (set by simulate)
        self.clock = {}             # R4: (dealer idx, target idx) -> the per-unit clock t_unit used (passives in)
        self.sched = lab.schedule_from_kit(self.target_kit) if anchor is None else None

    # ------------------------------------------------------------------ the Gatot target
    def _gatot_setup(self, copy, state):
        """A Gatot-led Infantry front that is NOT inert (aura'd, or copy / state unresolved): one unit, or -- R3,
        eval-R3 condition 2 -- several units (`self.multi_front`: the same handling; the one-unit gate models abstain).

        Design 4.4 (as applied after eval-R0): the budget model is contradicted under HP mode on its own
        solve rows, so by DEFAULT a hero-less dealer races the plain law into the Gatot unit -- a LOWER
        bound on its clock (any Gatot effect, shield or Royal Legion, can only lengthen it) -- and the
        answer abstains "gatot_shield_mechanism_unknown" whenever that clock decides the battle or kills a
        unit of the winning side (the closed form's own monotonicity guard, stage5_composition part (i)).  The flag
        keeps its name; its meaning since design v2.8 (2026-10-11): the shield is a flat per-turn absorb (MEASURED,
        E02 / E03 2026-10-10), once per turn for the whole shielded class whatever its troop count (MEASURED 2026-10-17,
        3A / 3B / 3C: 607 / 502 / 304 turns); its size SUPPORTED (about 0.41-0.45 T1 Infantry a turn at Mueller's Gatot
        L2, about 0.50 at Alpaca's L3, 3D B00048 2026-10-19 -- her levels unread, her L3 burst factor 3-6 % above face
        value), applied after Defense; its growth with level and Attack OPEN (the text's x1.58 disfavoured on one
        instrument, a constant not excluded; the text's "Attack x 12 %" does not convert into the law's units: module
        docstring) -- so no absorb is applied and the abstain stays.
        A Vulcanus-led dealer does the same with "needs_fitted_piece" (the S-curve is FITTED, off).
        Branches: gatot_budget="start" / "live" and gatot_s_curve=True reproduce the frozen kit exactly
        (stage5_composition._gatot_gate_rate and its abstains)."""
        X, prov, opt = self.X, self.prov, self.opt
        dk = self.dealer_kit or {}
        frozen = comp._gatot_kit_frozen()
        resolved = state == "aurad" and copy is not None
        other_hero = any(v for kk, v in dk.items() if kk not in ("gatot", "vulcanus", "gatot_state"))
        budget_on = opt.gatot_budget in ("start", "live")
        if not resolved and opt.gatot_unresolved == "frozen":
            prov.rule("Gatot target, copy / state unresolved: the frozen stage-6.5 rule (non-Infantry dealers "
                      "abstain; an Infantry dealer races naively, abstain if its clock decides)", "DERIVED",
                      "stage5_composition._dealer_rate / predict_battle part (i); the router's domain (R1)")

        def frozen_unresolved():
            """stage5_composition's unresolved-copy rule: non-Infantry dealers abstain; an Infantry dealer
            without a Gatot of its own races naively under the monotonicity guard."""
            for s in X.stacks:
                if s.cls != "Infantry":
                    self.abstain = {"flag": "gatot_gate_unmodeled",
                                    "detail": f"Gatot target present but copy/state unresolved (copy {copy!r}, "
                                              f"state {state!r})"}
                    return "stop"
            if not dk.get("gatot"):
                self.naive_flag = "gatot_kit_unmeasured_inf_dealer"
                prov.flag("gatot_kit_inf_dealer_naive")
            return None

        def frozen_gate(kind):
            if self.multi_front:
                self.abstain = {"flag": "gatot_gate_unmodeled",
                                "detail": "a multi-unit Gatot-led front: the budget / S-curve gates are one-unit "
                                          "models"}
                return "stop"
            if len(X.stacks) > 1:
                self.abstain = {"flag": "gatot_gate_unmodeled",
                                "detail": "multi-stack dealer side vs an aura'd Gatot target: volley pooling "
                                          "across mixed stacks is unmeasured"}
                return "stop"
            self.gate, self.gate_kind = copy, kind
            return None

        def naive(flag, why):
            # the shield-free clock is a lower bound only if its K cell was measured WITHOUT the Gatot
            # model: K(Lan->Inf) = 90.38 is edge-implied THROUGH the budget model, so a Lancer dealer's
            # "lower bound" would bound the shield with the shield model itself -- abstain instead
            for s in X.stacks:
                if t6.K(s.cls, "Infantry")[1] != "measured":
                    self.abstain = {"flag": flag,
                                    "detail": f"no shield-free lower bound: K({s.cls[:3]}->Inf) is "
                                              f"{t6.K(s.cls, 'Infantry')[1]} (solved through the Gatot budget "
                                              "model)"}
                    return "stop"
            self.naive_flag = flag
            prov.rule(f"Gatot target: naive plain-law clock (a lower bound), abstain '{flag}' if it decides",
                      "DERIVED", why)
            return None

        if not resolved and opt.gatot_unresolved == "frozen":
            return frozen_unresolved()
        if dk.get("vulcanus"):
            if not opt.gatot_s_curve:
                return naive("needs_fitted_piece",
                             "the hero-led S-curve is FITTED and off by default (review 2026-10-02); the "
                             "suppression S >= 1 can only lengthen the Vulcanus-led dealer's clock")
            if not resolved:
                return frozen_unresolved()
            if frozen_gate("scurve") == "stop":
                return "stop"
            prov.rule("gatot_s_curve_fitted: S(d) = 1 + a exp(-d/d0) (2 params from 2 rows)", "FITTED",
                      "stage6_gatot enumerate_families, frozen in stage6_tables.json (NOT law)")
            prov.cell("S_curve", copy, (frozen["scurve_a"], frozen["scurve_d0"]), "fitted",
                      "solved from T1_102 + T3_R11 (stage6_gatot.SINGLE_IDS)")
            return None
        if dk.get("gatot"):
            if (len(X.stacks) > 1 and opt.composition in R3_COMPOSITIONS and opt.gatot_unresolved == "guard"
                    and not budget_on):
                # R3: a Gatot-led dealer side of several stacks (the frozen kit abstains, "volley pooling across
                # mixed stacks is unmeasured").  Every stack races the plain law into the Gatot unit: the Gatot-led
                # Infantry stack's plain law is MEASURED for a lone dealer, and any Gatot effect on the other
                # stacks can only lengthen the side's clock -- the hero-less dealer's lower-bound rule
                return naive("gatot_shield_mechanism_unknown",
                             "R3: a Gatot-led dealer side of several stacks races the plain law with every stack "
                             "(a lower bound: the shield -- a flat absorb once per turn for the whole class, form "
                             "MEASURED, size SUPPORTED, growth with level and Attack OPEN -- on the stacks without "
                             "the Gatot lead can only lengthen the "
                             "clock); the router's frozen rule is unchanged")
            if not resolved:
                return frozen_unresolved()
            if len(X.stacks) > 1:                          # the frozen kit's mixed-stack abstain
                return frozen_gate("gatot_led")
            prov.rule("Gatot-led dealer into an aura'd Gatot: plain law", "MEASURED",
                      "the Lab-Rat Gatot-mirror battery (the K(Inf->Inf) source), stage5_composition")
            return None                                    # plain law, computed by the ordinary path
        if other_hero:
            if not resolved:
                return frozen_unresolved()
            return frozen_gate("other")                    # the frozen gate abstains: unmodeled
        # ---- hero-less dealers: the budget model ----
        if not budget_on:
            return naive("gatot_shield_mechanism_unknown",
                         "design 4.4: the budget model (linear volley pooling against B) is model-conditional "
                         "and contradicted under HP mode on F_MM_33, F_Lan_67, 205v1 (eval-R0 M2); no shield "
                         "is applied -- the shield is a flat absorb once per turn for the whole class (form MEASURED: "
                         "E02 / E03 2026-10-10, 3A / 3B / 3C 2026-10-17), its size SUPPORTED (about 0.41-0.45 T1 "
                         "Infantry a turn at L2, 0.50 at L3: 3D 2026-10-19, applied after Defense), its growth with "
                         "level and Attack OPEN -- and it can only "
                         "lengthen the dealer's clock")
        if not resolved:
            return frozen_unresolved()
        if frozen_gate("budget") == "stop":
            return "stop"
        prov.rule(f"Gatot budget absorb, LINEAR volley pooling at the {opt.gatot_budget.upper()} count (branch)",
                  "ASSUMED", "model-conditional; contradicted under HP mode on F_MM_33, F_Lan_67, 205v1 "
                             "(eval-R0 M2); B solved from ONE battle for this copy only, never transferred")
        prov.cell("B", f"{copy}.aurad", frozen["B"][copy], "solved_model_conditional",
                  "stage6_tables.json hero_state.B_by_copy_state")
        return None

    # ------------------------------------------------------------------ static set-up
    def setup(self):
        X, Y, prov, opt = self.X, self.Y, self.prov, self.opt
        front = Y.fronts[0]
        n_front_cls = sum(s.n0 for s in Y.fronts)          # R3: the front CLASS (all its stacks)
        tk = self.target_kit
        gatot_front = bool(front.cls == "Infantry" and tk and tk.get("gatot") and self.anchor is None)
        # R3 (eval-R3 condition 2): a MULTI-unit Gatot-led front goes through the same Gatot handling as a one-unit
        # front -- the dealer's shield-free clock is a lower bound under the monotonicity guard -- instead of the
        # R0 / R2 plain law; the budget and S-curve gates (one-unit models) abstain on it
        self.multi_front = gatot_front and n_front_cls > 1
        gatot_target = gatot_front and (n_front_cls == 1 or opt.composition in R3_COMPOSITIONS)
        if self.multi_front:
            if opt.composition in R3_COMPOSITIONS:
                prov.flag("gatot_front_multiunit: the dealer's shield-free clock is a lower bound under the "
                          "monotonicity guard (R3)")
            else:
                prov.flag("gatot_kit_multiunit_unmodeled (plain law on a multi-unit Gatot-led front)")
        if gatot_target:
            copy, state, det = comp._gatot_resolve(tk, front.as_dict())
            for f in det:
                prov.flag(f)
            if state == "inert":
                prov.rule("Gatot inert (un-aura'd): no kit, plain law", "MEASURED",
                          "12 MuellerAlpaca T1 rows, D4 (stage6_hero_state)")
            elif self._gatot_setup(copy, state) == "stop":
                return
        # R3 (eval-R3 condition 1): with the class / side scope a stack's pooling regime is read from its CLASS's
        # starting total, so the same troops filed in different stacks classify alike
        cls_n0: dict = {}
        for s in X.stacks:
            cls_n0[s.cls] = cls_n0.get(s.cls, 0) + s.n0
        for s in X.stacks:
            n0 = s.n0 if opt.pool_scope == "stack" else cls_n0[s.cls]
            reg = pooling.classify(n0, X.n_total0, Y.n_total0,
                                   gatot_gate=self.gate_kind in ("budget", "scurve"),
                                   target_regime=Y.regime)
            self.regimes[s.idx] = reg
            for name, status, src in pooling.regime_rules(reg, opt.pooling_branch):
                prov.rule(name, status, src)
            if reg == pooling.BEYOND:
                prov.flag(f"pooling_beyond_measured: {X.name} {s.cls} x{n0} -> {Y.name} ({Y.n_total0} units)")
        # the scope is an assumption only where it changes P: a class filed in several stacks, or a side of several
        # classes pooled beyond the measured range (class vs side scope)
        split_cls = len(cls_n0) < len(X.stacks)
        beyond_mixed = len(cls_n0) > 1 and pooling.BEYOND in self.regimes.values()
        if opt.pool_scope != "stack" and (split_cls or beyond_mixed):
            if opt.pool_scope == "class":
                prov.rule("pooling scope (R3): the stacks of one class pool together and share the class's P by "
                          "count; classes pool separately", "ASSUMED",
                          "split invariance (eval-R3 condition 1); class against side scope is decided by the "
                          "pooling-scope ladder (round-2 red team: 300 hero-less T1 Inf+MM vs 480 T1 Inf)")
            else:
                prov.rule("pooling scope (branch): beyond the measured range the side's live total pools once, "
                          "shared by count", "ASSUMED",
                          "the R0 pool_C_side_scope branch; decided by the pooling-scope ladder (round-2 red team: "
                          "300 hero-less T1 Inf+MM vs 480 T1 Inf)")
        # first evaluation: records the cells, surfaces a gate abstain before turn 1
        if self.anchor is None:
            _, ab = self.rate_onto(front, start=True)
            if ab is not None:
                self.abstain = ab

    # ------------------------------------------------------------------ rates
    def _counts(self, start):
        if start or self.opt.dealer_output == "start":
            return tuple(s.n0 for s in self.X.stacks)
        return tuple(s.n for s in self.X.stacks)

    def rate_onto(self, target: _Stack, start=False):
        """(rate in target pools per turn -- undefended, no per-turn fold --, abstain|None)."""
        counts = self._counts(start)
        key = (counts, target.idx)
        hit = self.cache.get(key)
        if hit is not None:
            return hit
        X, prov, opt = self.X, self.prov, self.opt
        is_front = target is self.Y.fronts[0]
        use_gate = self.gate is not None and is_front
        # the closed form passes the kits only for the FRONT unit's rate; backline rates are plain law
        dkit = self.dealer_kit if is_front else None
        tdict = target.as_dict()
        rate, abstain = 0.0, None
        parts = []
        n_side = sum(counts)
        n_cls: dict = {}                       # R3: each class's live total (class / side scope)
        for s, n in zip(X.stacks, counts):
            n_cls[s.cls] = n_cls.get(s.cls, 0) + n
        for s, n in zip(X.stacks, counts):
            if n <= 0:
                continue
            k, k_status = cells.k_cell(s.cls, target.cls, prov, opt.cells_mode)
            gw, _ = cells.g_w_cell(s.as_dict(), tdict, dkit, prov, opt.cells_mode, opt.beyond_table)
            gl, _ = cells.g_l_cell(tdict, prov, opt.cells_mode, opt.beyond_table, opt.g_l_hold)
            if use_gate:
                # the budget and the S-curve were solved with the volley at its starting count; only the
                # gatot_budget="live" branch counts live dealers
                n_gate = n if opt.gatot_budget == "live" else s.n0
                r, gflags, ab = comp._gatot_gate_rate(s.as_dict(n_gate), k, k_status, gw, gl, tdict,
                                                      self.plan.const, self.gate, dkit)
                for f in gflags:
                    prov.flag(f)
                _record_gate_k(prov, gflags)
                if ab is not None:
                    abstain = ab
                    break
                if "gatot_capped" in gflags and not opt.cap_sentinel_as_damage:
                    # 1/(CAP+1) is the closed form's CLOCK MARKER for "never within the cap", not damage
                    prov.flag("gatot_capped: zero damage (the 1/(CAP+1) marker is not counted)")
                    r = 0.0
                rate += r
                parts.append((s, r))
                continue
            t1 = cells.t_unit(s.as_dict(), tdict, self.plan.const, k, gw, gl)
            if self.layer is not None:
                # R4: the troop PASSIVES the clock's cells do not already carry (ratchet rule 2)
                pf = self.layer.passive_clock_factor(
                    X.name, s, target, (f"K {s.cls[:3]}->{target.cls[:3]}", f"G_w {s.cls} T{s.tier}",
                                        f"G_l {target.cls} T{target.tier}"))
                if pf != 1.0:
                    t1 *= pf
            self.clock[(s.idx, target.idx)] = t1
            reg = self.regimes[s.idx]
            nc = n_cls[s.cls]
            if opt.pool_scope == "side" and reg == pooling.BEYOND and len(X.stacks) > 1:
                # BRANCH: the side's live total pooled once, shared among its stacks by count
                p = pooling.pool(reg, opt.pooling_branch, n_side, self.n_a0, self.n_b0) * n / n_side
            elif opt.pool_scope != "stack" and nc != n:
                # R3 class scope (also the side branch's measured regimes): the class's live total pooled once,
                # the stack taking its share by count -- a class filed in several stacks pools as one stack
                p = pooling.pool(reg, opt.pooling_branch, nc, self.n_a0, self.n_b0) * n / nc
            else:
                # one stack in its class (or the R0 / R2 per-stack scope): the R0 expression, bit for bit
                p = pooling.pool(reg, opt.pooling_branch, n, self.n_a0, self.n_b0)
            rate += p / t1
            parts.append((s, p / t1))
        out = (None, abstain) if abstain is not None else (rate, None)
        self.cache[key] = out
        self.parts[key] = parts
        return out

    def rate_parts(self, target: _Stack):
        """[(dealer stack, its rate onto `target`)] at the live counts -- the terms `rate_onto` sums (R2)."""
        self.rate_onto(target)
        return self.parts.get((self._counts(False), target.idx), [])

    def anchored_rate(self):
        return 1.0 / self.anchor

    # ------------------------------------------------------------------ one turn
    def incoming(self, turn):
        """(target stack, undefended rate, effective incoming as Fraction) or None (no HP damage)."""
        Y = self.Y
        if Y.alive == 0 or self.X.alive == 0:
            return None
        if Y.regime == "front":
            return self._front_streams(turn)
        if Y.regime == "tanking":
            if Y.tank_i >= len(Y.tank_factors):
                if self.chan is not None and self.chan.packets(self.X.name):
                    # R2 (eval-R2 minor): flagged, never dropped silently
                    self.prov.flag(f"{self.X.name}: a damage packet fired in the mop-up phase: not applied (the "
                                   "backline dies on the measured mop-up cadence, stage5_composition)")
                return None                                    # mop-up phase: scheduled deaths only
            target = Y.fronts[0]
        else:
            target = next(s for s in Y.stacks if s.n > 0)
        if self.anchor is not None:
            rate = self.anchored_rate()
        else:
            rate, ab = self.rate_onto(target)
            if ab is not None:
                self.abstain = ab
                return None
        if self.dynamic and self.anchor is None:
            # R4: per attack event; an Ambusher strike lands here only when its target class is the struck class
            # (one class standing: the Marksmen, or, with none, that class under the rearmost / front readings)
            inc = self._troop_inc(turn, target, record=True)
            if self.layer.ambush_target(self.X.name) == target.cls:
                inc += self._troop_inc(turn, target, ambush=True, record=True)
            return target, rate, inc
        if self.chan is not None and self.anchor is None:
            return target, rate, self._channel_inc(turn, target)
        return target, rate, self.inc_at(turn, target.cls, rate)

    @property
    def dynamic(self) -> bool:
        """R4: the troop layer moves turn by turn (a troop proc unlocked, a T12 window)."""
        return self.layer is not None and self.layer.dynamic

    def _front_streams(self, turn):
        """R3: the turn's damage onto a "front"-regime side, as [_Stream] (None = an abstain).  The NORMAL stream
        starts on the FRONT class -- the first class in absorption order with a live troop (Y.stacks are in that
        order, stage5_composition._norm_army) -- and carries every dealer stack's law damage (rates of several
        dealer stacks onto one target ADD) plus the hero packets aimed at the struck class.  It is evaluated onto
        EVERY live stack, so the part beyond the front class's last troop can flow on (`_apply_front`).  A hero
        packet whose skill names another live class is a separate REDIRECTED stream (`_redirects`)."""
        Y = self.Y
        live = [s for s in Y.stacks if s.n > 0]
        front_cls = live[0].cls
        normal = {}
        for s in live:
            rate, ab = self.rate_onto(s)
            if ab is not None:
                self.abstain = ab
                return None
            if self.dynamic:
                inc = self._troop_inc(turn, s, struck_cls=front_cls, redirect=True, record=s is live[0])
            elif self.chan is not None:
                inc = self._channel_inc(turn, s, struck_cls=front_cls, redirect=True)
            else:
                inc = self.inc_at(turn, s.cls, rate)
            normal[s.idx] = (rate, inc)
        streams = [_Stream(front_cls, normal)]
        if self.chan is not None:
            streams += self._redirects(turn, live, front_cls)
        amb_cls = self.layer.ambush_target(self.X.name) if self.dynamic else None
        if amb_cls is not None and any(self.layer.ambush_mult(self.X.name, d) for d in self.X.stacks):
            # R4 (owner rule): the Ambusher strike is a stream that starts on its target class -- the Marksmen while
            # any stand, else the rearmost standing class (eval-R4, ASSUMED) -- through R3's redirect machinery
            first = next(s for s in live if s.cls == amb_cls)
            amb = {s.idx: (normal[s.idx][0], self._troop_inc(turn, s, struck_cls=amb_cls, ambush=True,
                                                             record=s is first)) for s in live}
            streams.append(_Stream(amb_cls, amb, redirect="Ambusher"))
        return streams

    def _redirects(self, turn, live, front_cls):
        """R3 redirect machinery: a damage packet whose skill names a live class other than the struck front class
        ("the target" rows, Cara S3; the Ambusher extra attack is a TROOP skill, R4) lands on THAT class -- one troop
        at a time like any stream (`_apply_front`), its excess flowing on in absorption order.  Every redirected
        packet is flagged: the redirect rules themselves are validated in R4."""
        chan, X, Y = self.chan, self.X, self.Y
        out = []
        alive_cls = {s.cls for s in live}
        for src_cls, amount, t_cls, nxt, sk in chan.packets(X.name):
            if t_cls not in CLASS_ORDER or t_cls == front_cls or t_cls not in alive_cls:
                continue
            mult_rows = {}
            for s in live:
                r_src = sum(r for d, r in self.rate_parts(s) if d.cls == src_cls)
                if r_src <= 0:
                    mult_rows[s.idx] = (0.0, Fraction(0))
                    continue
                inst = chan.instant_dt(nxt, s.cls)
                mag = amount * chan.factor(X.name, src_cls, s.cls, DamageCategory.SKILLS)
                if inst:
                    mag *= max(0.0, 1.0 + inst)
                term = Fraction(r_src) * Fraction(mag)
                c = chan.curse(X.name, src_cls, s.cls, DamageCategory.SKILLS)   # 2026-10-10: a target curse
                if c != 1.0:
                    term *= Fraction(c)
                mult = self.plan.per_turn(turn, s.cls)
                if mult != 1.0:
                    term *= Fraction(mult)
                lift = chan.lift(X.name, src_cls, sk)    # 2026-10-09: the extra-damage pile's lift on a burst
                if lift != 1.0:
                    term *= Fraction(lift)
                pf = chan.pet_fed(X.name, src_cls)       # 2026-10-11: the pet-fed factor (Sonya S1) on the packet
                if pf != 1:
                    term *= pf
                mult_rows[s.idx] = (r_src, term)
            self.prov.flag(f"{X.name}: {sk.owner} {sk.slot} packet REDIRECTED to {t_cls} (front {front_cls}): applied "
                           f"by the R3 redirect machinery -- the redirect rules are R4")
            self.prov.rule("redirected packet lands on the class its skill names (R3 machinery)", "ASSUMED",
                           "design 4.2 ('the target', Cara S3, the Ambusher extra attack); validated in R4")
            out.append(_Stream(t_cls, mult_rows, redirect=f"{sk.owner} {sk.slot}"))
        return out

    def _channel_inc(self, turn, target: _Stack, struck_cls=None, redirect=False):
        """R2: the turn's incoming damage with the hero channels -- per dealer stack (a stack's channel factor
        depends on its class): its law rate x the fold plan x the damage-taken schedule x the channel factor,
        a paused class adding nothing; plus the damage packets of the skills that fired (skill % x that
        stack's law rate onto the target, the SKILLS channel, the 'next attack' curse), with NO K_skill.
        R3: `struck_cls` = the class the turn strikes (default: the target's own); a packet aimed at another
        class is left to `_redirects` when `redirect` (the "front" regime), else flagged and not applied (R2).
        2026-10-09: the normal term is x (1 + the class's extra-damage pile) and, on an extra attack's turn, + X of
        the same term; 2026-10-10 (M09 / G07, MEASURED) the extra attack carries the pile's kill-dash members too, so
        the term is x (1 + P) x (1 + X) (`heroes.Channels.event_weight`: exact; 1 when neither applies).  2026-10-10: x
        the TARGET CURSE that covers the class on the struck class (`heroes.Channels.curse`, heroes.TARGET_CURSES:
        Mia S1, and Flora S1 since the wording sweep; 2026-10-17: covered when the class rolled one or, cross-class,
        a class attacking before it did -- heroes.curse_covered; exact; 1 otherwise), on the normal term and the
        packets alike --
        the same factor carries a NEXT-ATTACK RIDER on the class's attack event (the wording sweep, FAMILY 1:
        Gwen S2, Vulcanus S2, heroes.Channels._resolve_riders).  2026-10-11: x the class's PET-FED factor (1 + p + the
        pile) / (1 + p) (`heroes.Channels.pet_fed`, heroes.PET_FED_DAMAGE_ROWS: Sonya S1; exact; 1 otherwise), on the
        normal term, the extra attack and the packets alike."""
        chan, X, Y = self.chan, self.X, self.Y
        struck_cls = target.cls if struck_cls is None else struck_cls
        parts = self.rate_parts(target)
        mult = self.plan.per_turn(turn, target.cls)
        sched = Fraction(self.sched.pass_at(turn)) if self.sched is not None else None
        inc = Fraction(0)
        for s, r in parts:
            if chan.is_paused(X.name, s.cls):
                continue
            term = Fraction(r)
            if mult != 1.0:
                term *= Fraction(mult)
            if sched is not None:
                term *= sched
            f = chan.factor(X.name, s.cls, target.cls)
            if f != 1.0:
                term *= Fraction(f)
            c = chan.curse(X.name, s.cls, target.cls)    # 2026-10-10: a target curse / next-attack rider (Mia S1 ...)
            if c != 1.0:
                term *= Fraction(c)
            w = chan.event_weight(X.name, s.cls)     # 2026-10-09: extra-damage pile + extra attack
            if w != 1:
                term *= w
            pf = chan.pet_fed(X.name, s.cls)         # 2026-10-11: the pet-fed pile (Sonya S1), the whole event
            if pf != 1:
                term *= pf
            inc += term
        return inc + self._channel_packets(target, struck_cls, redirect, parts, mult)

    def _channel_packets(self, target: _Stack, struck_cls, redirect, parts, mult):
        """R2: the damage packets of the skills that fired this turn onto `target` (exact Fractions, so the split from
        `_channel_inc` changes no sum).  A packet = the skill % x the source class's LAW rate onto the target (the
        clock: the dealer's A x L over the target's D x H) x the SKILLS-channel factor (timed stats, damage dealt,
        damage taken) x the fold plan -- the normal hit's own terms, the TARGET CURSE covering the source class included
        (2026-10-10, heroes.TARGET_CURSES: Mia S1 reaches the burst, MEASURED on M06 / M07) and the source class's
        PET-FED factor (2026-10-11, heroes.PET_FED_DAMAGE_ROWS: Sonya S1 through the credit rule, ASSUMED; her burst's
        ~4 % lag under her clock OPEN) -- and, for an extra-damage burst, x (1 + the class's other extra-damage rows
        active that turn) (2026-10-09, heroes.EXTRA_DAMAGE_ROWS: S2 lifting S3 MEASURED, other members ADOPTED by
        wording); no other factor.  Dealer side MEASURED for own-event bursts (L01-L12, heroes.MEASURED_BURSTS); target
        side ADOPTED until test T4d (design v2.3)."""
        chan, X, Y = self.chan, self.X, self.Y
        inc = Fraction(0)
        for src_cls, amount, t_cls, nxt, sk in chan.packets(X.name):
            if t_cls is not None and t_cls != struck_cls:
                if redirect and t_cls in CLASS_ORDER:
                    continue                                   # R3: `_redirects` lands it on its class
                if any(st.cls == t_cls and st.n > 0 for st in Y.stacks):
                    self.prov.flag(f"{X.name}: {sk.owner} {sk.slot} packet aimed at {t_cls}, not the struck front "
                                   f"{struck_cls}: not applied (the {Y.regime} regime has no per-class "
                                   f"accumulator to land it on)")
                continue
            r_src = sum(r for s, r in parts if s.cls == src_cls)
            if r_src <= 0:
                continue
            inst = chan.instant_dt(nxt, target.cls)
            mag = amount * chan.factor(X.name, src_cls, target.cls, DamageCategory.SKILLS)
            if inst:
                mag *= max(0.0, 1.0 + inst)
            term = Fraction(r_src) * Fraction(mag)
            c = chan.curse(X.name, src_cls, target.cls, DamageCategory.SKILLS)   # 2026-10-10: a target curse reaches
            if c != 1.0:                                                          # the burst (MEASURED, M06 / M07)
                term *= Fraction(c)
            if mult != 1.0:
                term *= Fraction(mult)
            lift = chan.lift(X.name, src_cls, sk)        # 2026-10-09: the extra-damage pile's lift on a burst
            if lift != 1.0:
                term *= Fraction(lift)
            pf = chan.pet_fed(X.name, src_cls)           # 2026-10-11: the pet-fed factor reaches the burst (credit
            if pf != 1:                                  # rule; ASSUMED, the ~4 % lag OPEN)
                term *= pf
            inc += term
        return inc

    def _troop_inc(self, turn, target: _Stack, struck_cls=None, redirect=False, ambush=False, record=False):
        """R4: the turn's incoming onto `target` (pools, exact Fraction) when the troop layer moves turn by turn (a
        troop proc unlocked, a T12 window).  Per ATTACK EVENT of each dealer CLASS (its stacks share the event and its
        rolls, troops.TroopLayer: Crystal Lance / Gunpowder (+ Flame Charge's extra) multiply the event, Volley adds a
        second event; `ambush` takes the class's Ambusher strike instead), each stack's part = its law rate (passives
        inside, R4) x the fold plan x the hero channel factor (T12 rows pooled inside it, R2) -- or, without
        channels, the T12 sums formed the same way.  The event's received-hit procs are rolled for the class it
        strikes (`struck_cls`; the overflow into the next class rolls none): ONE damage-taken divisor 1 / (1 + the
        lab-kit cuts + the T12 cut + the hit's own cut (Body of Light while Crystal Shield fires)) -- with the
        channels, the hit's cut pooled with theirs --, Incandescent Field's half, then Crystal Shield's offset off
        the event (never below 0).  Hero packets as R2 (`_channel_packets`), never rolled as received hits
        (simplification, flagged)."""
        chan, layer, X, Y = self.chan, self.layer, self.X, self.Y
        struck_cls = target.cls if struck_cls is None else struck_cls
        parts = self.rate_parts(target)
        mult = self.plan.per_turn(turn, target.cls)
        sums = layer.t12_sums(turn) if chan is None else None
        sched_x = Fraction(self.sched.x_at(turn)) if self.sched is not None else Fraction(0)
        sched_pass = Fraction(self.sched.pass_at(turn)) if self.sched is not None else None
        t12_cut = Fraction(sums.get((Y.name, target.cls), (1.0, 0.0, 0.0))[2]) if sums else Fraction(0)
        chan_cut = Fraction(chan.dt_cut(Y.name, target.cls)) if chan is not None else None
        groups: dict = {}                      # an attack event is the dealer CLASS's (troops.TroopLayer)
        for s, r in parts:
            groups.setdefault(s.cls, []).append((s, r))
        inc = Fraction(0)
        for d_cls, members in groups.items():
            if chan is not None and chan.is_paused(X.name, d_cls):
                continue
            for e in range(layer.n_events(X.name, d_cls, ambush)):
                hits = []
                for s, r in members:
                    ev = layer.stack_event(X.name, s, e, ambush)
                    if ev is None:
                        continue
                    per = Fraction(r)
                    if mult != 1.0:
                        per *= Fraction(mult)
                    if chan is not None:
                        f = chan.factor(X.name, s.cls, target.cls)
                        if f != 1.0:
                            per *= Fraction(f)
                        c = chan.curse(X.name, s.cls, target.cls)    # 2026-10-10: the target curse covering the
                        if c != 1.0:                                 # class rides on its every attack event
                            per *= Fraction(c)
                        p = chan.pile(X.name, s.cls)     # 2026-10-09: the extra-damage pile rides on every
                        if p != 1.0:                     # attack event of the class (Volley's, the Ambusher's:
                            per *= Fraction(p)           # ASSUMED; the normal attack's MEASURED)
                        pf = chan.pet_fed(X.name, s.cls)     # 2026-10-11: the pet-fed factor on every attack event
                        if pf != 1:                          # of the class (Volley's, the Ambusher's: ASSUMED)
                            per *= pf
                    elif sums:
                        prod, ddc, _dtc = sums.get((X.name, s.cls), (1.0, 0.0, 0.0))
                        if prod != 1.0 or ddc:
                            per *= Fraction(prod) / (1 + Fraction(ddc))
                    hits.append([s, per * Fraction(ev[0]), ev[0], ev[1]])
                if not hits:
                    continue
                # the received-hit procs of the class this event strikes (the overflow beyond it rolls none)
                rec = (layer.received(Y.name, target.cls, X.name, d_cls, "ambush" if ambush else e)
                       if target.cls == struck_cls else troops.NO_PROC)
                cut = Fraction(rec["cut"])
                if rec["half"] and self.opt.incandescent == "divisor":
                    cut += -Fraction(rec["half"])    # BRANCH (A11): the catalog's -50 % as a damage-taken cut
                if chan is None:
                    extra = t12_cut + cut
                    f = (1 / (1 + sched_x + extra) if extra       # ONE pooled divisor (SUPPORTED, s.6u)
                         else sched_pass if sched_pass is not None else None)
                else:
                    f = sched_pass                                # R2's form: the lab-kit schedule apart ...
                    if cut:                                       # ... the hit's cut pooled with the channels'
                        g = (1 + chan_cut) / (1 + chan_cut + cut)
                        f = g if f is None else f * g
                if rec["half"] and self.opt.incandescent == "half":
                    g = 1 + Fraction(rec["half"])            # "half damage": x (1 - 0.5), the catalog's amount
                    f = g if f is None else f * g
                if f is not None:
                    for h in hits:
                        h[1] *= f
                if rec["offset"]:
                    # Crystal Shield: 36 damage off the EVENT (once, however the class is filed), each dealer
                    # stack's part converted at its own clock (ASSUMED conversion, troops.py)
                    tot = sum((h[1] for h in hits), Fraction(0))
                    if tot > 0:
                        off = sum((h[1] / tot * Fraction(rec["offset"])
                                   / (Fraction(self.clock[(h[0].idx, target.idx)]) * Fraction(h[0].eff["A"])
                                      * Fraction(h[0].eff["L"])) for h in hits), Fraction(0))
                        keep = max(Fraction(0), tot - off) / tot
                        for h in hits:
                            h[1] *= keep
                for s, hit, m, tags in hits:
                    inc += hit
                    if record:
                        self._record_sources(hit, m, tags, ambush, e, struck_cls)
            x = chan.extra_attack(X.name, d_cls) if (chan is not None and not ambush) else 0.0
            if x:
                # 2026-10-09 (heroes.EXTRA_ATTACK_SKILLS): the class's extra attack, X of its normal event -- law rate x
                # fold plan x channel factor x the lab-kit damage-taken schedule x (2026-10-10, MEASURED on M09 / G07)
                # the extra-damage pile's kill-dash members active that turn; no troop proc of its own (no Crystal
                # Lance / Gunpowder, no received-hit roll: ASSUMED), credited to the normal attack
                for s, r in members:
                    w = Fraction(r)
                    if mult != 1.0:
                        w *= Fraction(mult)
                    f = chan.factor(X.name, s.cls, target.cls)
                    if f != 1.0:
                        w *= Fraction(f)
                    c = chan.curse(X.name, s.cls, target.cls)    # 2026-10-10: the turn's curse, not re-rolled
                    if c != 1.0:
                        w *= Fraction(c)
                    p = chan.pile(X.name, s.cls)
                    if p != 1.0:
                        w *= Fraction(p)
                    pf = chan.pet_fed(X.name, s.cls)             # 2026-10-11: the pet-fed factor rides on it (ASSUMED)
                    if pf != 1:
                        w *= pf
                    w *= Fraction(x)
                    if sched_pass is not None:
                        w *= sched_pass
                    inc += w
                    if record:
                        layer.deliver(X.name, "normal", w)
        if chan is not None and not ambush:
            pk = self._channel_packets(target, struck_cls, redirect, parts, mult)
            inc += pk
            if record and pk:
                layer.deliver(X.name, "hero packets", pk)
        return inc

    def _record_sources(self, hit, m, tags, ambush, e, struck_cls=None):
        """R4 diagnostics: split one hit into the source that dealt it (Ambusher strike, Volley's second event, the
        extra part of Crystal Lance / Gunpowder / Flame Charge, the normal attack); an Ambusher strike also by the
        class it struck (`TroopLayer.ambush_hits`)."""
        layer, name = self.layer, self.X.name
        if ambush:
            layer.deliver(name, "Ambusher", hit)
            if (name, struck_cls) in layer.ambush_hits:
                layer.ambush_hits[(name, struck_cls)][1] += hit
            return
        if e > 0:
            layer.deliver(name, "Volley", hit)
            return
        plain = hit / Fraction(m) if m else Fraction(0)
        layer.deliver(name, "normal", plain)
        done = Fraction(1)
        for fam, amount in tags:
            part = plain * done * Fraction(amount)
            layer.deliver(name, fam, part)
            done *= 1 + Fraction(amount)

    def inc_at(self, turn, target_cls, rate):
        """The effective incoming damage of `turn` (target pools, exact Fraction): the undefended rate times
        the turn's fold multiplier and the target's damage-taken pass fraction."""
        mult = self.plan.per_turn(turn, target_cls)
        inc = Fraction(rate)
        if mult != 1.0:
            inc *= Fraction(mult)
        if self.sched is not None:
            inc *= Fraction(self.sched.pass_at(turn))
        return inc

    def periodicity(self):
        """(start, period): from turn `start` on, the per-turn factor of `inc_at` repeats every `period` turns
        -- the fold plan's cadences (kits.FoldPlan.periodicity) and the damage-taken schedule's timed cuts
        (stage6_lab_kits.DamageTakenSchedule.x_at: a cut is active on turn t >= first iff
        (t - first) % period < length, so it repeats every `period` turns once t >= first)."""
        start, period = self.plan.periodicity()
        if self.sched is not None:
            for c in self.sched.cuts:
                if c.get("first") is None:
                    continue                                   # an always-on cut: constant
                start = max(start, c["first"])
                period = math.lcm(period, c["period"])
        return start, period


# =========================================================================== damage application
def _apply(Y: _Side, d: _Direction, turn: int, packet, dealer_alive_at_start: bool) -> bool:
    """Apply one direction's incoming damage to target side Y at the end of `turn`.  Returns True when
    this turn killed the LAST front unit of a tanking side (its mop-up is scheduled after both sides'
    casualties are removed)."""
    # scheduled mop-up deaths first (tanking regime, backline): they happen only if the dealer side
    # was alive at the start of the turn (simultaneous resolution)
    if Y.regime == "tanking" and Y.mopup:
        due = [(t, s) for (t, s) in Y.mopup if t == turn]
        if due and dealer_alive_at_start:
            for t, s in due:
                Y.record(turn, s, 1, float(turn))
        Y.mopup = [(t, s) for (t, s) in Y.mopup if t != turn]
    if packet is None:
        return False
    if Y.regime == "front":
        _apply_front(Y, packet, turn)
        return False
    target, rate, inc = packet
    guard = _EPS * Fraction(rate)
    if Y.regime in ("single", "linear"):
        before = target.cum
        target.cum += inc
        k_total = min(target.n0, math.floor(target.cum + guard))
        new = k_total - target.dead
        if new > 0:
            # sub-turn crossing of the LAST death this turn (diagnostic: equals t_unit for a constant rate)
            tc = (turn - 1) + (Fraction(k_total) - before) / inc
            Y.record(turn, target, new, float(tc))
        return False
    if Y.regime == "tanking":
        fac = Fraction(Y.tank_factors[Y.tank_i])
        before = Y.phase
        Y.phase += inc
        if Y.phase + guard >= fac:
            tc = (turn - 1) + (fac - before) / inc
            Y.record(turn, target, 1, float(tc))
            Y.phase = Fraction(0)                              # the closed form restarts each phase
            Y.tank_i += 1
            return Y.tank_i == len(Y.tank_factors) and bool(Y.backs)
        return False
    if Y.regime == "hp_limited":
        _apply_hp_limited(Y, d, turn, target, rate, inc)
        return False
    raise ValueError(Y.regime)                                 # pragma: no cover


def _schedule_mopup(Y: _Side, d: _Direction, t_front: int):
    """stage5_composition's backline mop-up: death j at t_front + max(ceil(4j/3), latency).  The latency is the
    MEASURED one (MM 2 / Lan 3) in anchor mode and in R3's measured duo regime; elsewhere (the closed form's law
    mode, `composition="stage5"`) the law's single-unit clock ceil(1/r) onto the backliner."""
    Y.t_front = t_front
    j = 0
    for u in Y.backs:
        if d.anchor is not None or Y.duo_regime:
            latency = comp.MOPUP_SINGLE_LATENCY[u.cls]
        else:
            r_u, _ = d.rate_onto(u)
            latency = math.ceil(1.0 / r_u) if r_u and r_u > 0 else CAP_TURNS
        for _ in range(u.n0):
            j += 1
            Y.mopup.append((t_front + max(math.ceil(comp.MOPUP_CADENCE * j), latency), u))


def _apply_hp_limited(Y, d, turn, target, rate, inc):
    """BRANCH: per-class HP accumulators; the part of the turn's damage left after a class is wiped
    cascades to the next class (ASSUMED, GAME_RULES 2026-07-02 rule 4)."""
    stacks = [s for s in Y.stacks if s.n > 0]
    i = stacks.index(target)
    while True:
        s = stacks[i]
        guard = _EPS * Fraction(rate)
        before = s.cum
        s.cum += inc
        k_total = min(s.n0, math.floor(s.cum + guard))
        new = k_total - s.dead
        if new > 0:
            Y.record(turn, s, new, float((turn - 1) + (Fraction(k_total) - before) / inc))
        if s.n > 0 or i + 1 >= len(stacks):
            return
        leftover = s.cum - s.n0
        if leftover <= 0:
            return
        frac = leftover / inc
        i += 1
        nxt = stacks[i]
        r2, ab = d.rate_onto(nxt)
        if ab is not None or not r2:
            return
        mult = d.plan.per_turn(turn, nxt.cls)
        inc = frac * Fraction(r2) * Fraction(mult)
        if d.sched is not None:
            inc *= Fraction(d.sched.pass_at(turn))
        rate = r2


def _standing(s: _Stack, guard) -> int:
    """Troops of stack s not yet killed by the damage landed so far (this turn's included)."""
    return s.n0 - min(s.n0, math.floor(s.cum + guard.get(s.idx, 0)))


def _focus(Y: _Side, cls: str, normal: dict, guard):
    """R3: the stack of class `cls` whose troop the class's incoming is on.  The current focus while its troop
    stands (one troop at a time, as within one stack: the measured linear count); else the stack with the MOST
    STANDING TROOPS, ties to the troop that dies sooner (the larger undefended rate onto it), then the stack order
    (only identical stacks can tie there, and they give identical deaths).  None = the class is gone.
    ASSUMED, and a CHOICE (eval-R3): it LEVELS the stacks' standing counts -- with 9 T1 + 1 T3 the T3 dies last
    (#10 of 10; a uniformly random pick averages #5.5) -- so a stronger minority tier survives longest.  Weakest-
    first / strongest-first are the alternatives; the deciding lab row is a mixed-tier class whose surviving tier
    changes the reverse clock (STAGE8R_R3_REPORT.md 2.4)."""
    cur = Y.focus.get(cls)
    if cur is not None and cur.idx in normal and _standing(cur, guard) > 0:
        return cur
    cands = [s for s in Y.stacks if s.cls == cls and s.idx in normal and _standing(s, guard) > 0]
    if not cands:
        Y.focus[cls] = None
        return None
    best = max(cands, key=lambda s: (_standing(s, guard), normal[s.idx][0], -s.idx))
    Y.focus[cls] = best
    return best


def _land_one(Y: _Side, cls: str, st, left, normal: dict, guard):
    """One step of R3's per-troop landing: the part `left` of stream `st` goes onto the troop class `cls` is on
    (`_focus`) until that troop dies (its whole-troop mark) or the stream is spent.  (left, stop)."""
    s = _focus(Y, cls, normal, guard)
    if s is None:
        return left, True
    inc = st.per[s.idx][1]
    if inc <= 0:                                   # nothing of this stream lands on the troop it is on
        return Fraction(0), True
    mark = (s.n0 - _standing(s, guard)) + 1        # the whole-troop mark of the troop it is on
    if s.cum + left * inc + guard[s.idx] >= mark:
        used = min(left, (mark - s.cum) / inc)
        s.cum += used * inc
        left -= used
        Y.focus[cls] = None                        # that troop is dead: the next one is chosen
    else:
        s.cum += left * inc
        left = Fraction(0)
    return left, False


def _land_class_ref(Y: _Side, cls: str, st, left, normal: dict, guard):
    """R3's landing of a stream on one class, one troop at a time (the reference `_land_class` must equal)."""
    while left > 0:
        left, stop = _land_one(Y, cls, st, left, normal, guard)
        if stop:
            break
    return left


def _bulk_cycles(Y: _Side, cls: str, st, left, normal: dict, guard):
    """R4 (army scale): (c, group, top, need) -- c whole cycles of `_land_one` steps that can be taken at once.
    With no troop in focus, `_focus` picks the stack with the most standing troops; the stacks tied at the top
    (`group`, `top` standing each) are then hit one troop each per cycle, in a fixed order, until they come down to
    the next stack's standing (`top - rest` cycles).  A cycle in which the stream outlasts every death is a run of
    exact crossings (each troop's accumulator ends ON its whole-troop mark), so c cycles move each group stack from
    `cum` to `dead + c` and spend  need = sum (dead + c - cum) / inc  of the stream -- the very sum the per-troop
    steps subtract, in exact Fractions.  c is the largest count that leaves the stream strictly positive (so every
    crossing in it is a full one) and never passes the next stack's standing."""
    cands = [(s, _standing(s, guard)) for s in Y.stacks if s.cls == cls and s.idx in normal]
    cands = [(s, n) for s, n in cands if n > 0]
    if not cands:
        return 0, None, 0, None
    top = max(n for _, n in cands)
    group = [s for s, n in cands if n == top]
    rest = max((n for _, n in cands if n < top), default=0)
    incs = [st.per[s.idx][1] for s in group]
    if any(i <= 0 for i in incs):
        return 0, None, 0, None
    a0 = sum(((s.n0 - top) - s.cum) / i for s, i in zip(group, incs))
    b = sum(1 / i for i in incs)
    c = min(top - rest, math.ceil((left - a0) / b) - 1)
    if c <= 0:
        return 0, None, 0, None
    return c, group, top, a0 + c * b


def _land_class(Y: _Side, cls: str, st, left, normal: dict, guard):
    """R4: `_land_class_ref` in bulk, EXACTLY (same Fractions, same focus state; test_lab_engine_r4 checks the two on
    random states): whole cycles of the per-troop steps are jumped at once (`_bulk_cycles`); the troop in focus, the
    group changes and the last partial cycle are stepped one troop at a time.  Army-scale sides (10^5 - 10^6 troops,
    scoreboard [11]) would otherwise step every death."""
    while left > 0:
        cur = Y.focus.get(cls)
        if not (cur is not None and cur.idx in normal and _standing(cur, guard) > 0):
            c, group, top, need = _bulk_cycles(Y, cls, st, left, normal, guard)
            if c > 0:
                for s in group:
                    s.cum = Fraction(s.n0 - top + c)
                left -= need
                Y.focus[cls] = None
                continue
        left, stop = _land_one(Y, cls, st, left, normal, guard)
        if stop:
            break
    return left


def _apply_front(Y: _Side, streams, turn: int):
    """R3, the "front" regime: land the turn's streams on Y's per-stack HP accumulators, then record the deaths.

    A stream is a whole turn's damage: a fraction f of it puts f x inc pools on the troop it hits (inc = the
    stream's damage in that stack's pools).  It lands on its first class (the front, or a redirected packet's
    named class), then flows on in absorption order:
      * within a class it is on ONE troop at a time (`_focus`): a troop dies once it has taken one pool of its own
        stack (its own per-unit clock); the rest of the stream goes to the next troop IN THE SAME TURN, so nothing
        is dropped at a troop or stack boundary (one stack = the measured linear count, ceil(k x t_unit); two
        identical stacks = one merged stack);
      * what is left once the whole class is dead flows to the next class IN THE SAME TURN (HP-limited, the
        ASSUMED army-scale reading of design 4.5); beyond the last class it has nothing to hit.
    Exact Fractions.  A troop dies when acc + f x inc + guard >= its whole-troop mark (the whole-turn float guard of
    `_apply`, EPS x the normal stream's undefended rate onto that stack).  Casualties are recorded after every
    stream has landed (simultaneous resolution)."""
    normal = streams[0].per
    guard = {idx: _EPS * Fraction(rate) for idx, (rate, _inc) in normal.items()}
    before = {s.idx: s.cum for s in Y.stacks}
    for st in streams:
        order = [st.cls] + [c for c in CLASS_ORDER if c != st.cls]
        left = Fraction(1)
        for cls in order:
            left = _land_class(Y, cls, st, left, normal, guard)
            if left <= 0:
                break
    for s in Y.stacks:
        if s.n <= 0:
            continue
        k_total = min(s.n0, math.floor(s.cum + guard.get(s.idx, 0)))
        new = k_total - s.dead
        if new > 0:
            added = s.cum - before[s.idx]
            # sub-turn crossing of the stack's last death this turn (diagnostic, as `_apply`)
            tc = (turn - 1) + (Fraction(k_total) - before[s.idx]) / added if added > 0 else Fraction(turn)
            Y.record(turn, s, new, float(tc))


def _fast_forward(d: _Direction, Y: _Side, turn: int, packet, limit):
    """ONE-direction runs only (the dealer side takes no damage, so its output never changes): the number of
    turns that can be added at once before the next event, None when the target can never die.

    Exact, not an approximation.  From turn `start` on the per-turn damage repeats every P turns
    (`_Direction.periodicity`: the fold cadences and the timed damage-taken cuts; P = 1 when both are
    constant), so one whole period adds the same exact Fraction  inc_P = sum of `inc_at` over P consecutive
    turns.  Every turn's damage is positive, so the accumulator only grows and no death can fall inside k
    whole periods iff  acc + k x inc_P + guard < threshold  -- the very test `_apply` makes turn by turn, at
    the last turn of the k-th period.  The largest such k is jumped in one step (k x P turns); the turn after
    the jump has the same packet as the current one (periodicity), and is applied normally.  Before `start`
    the loop steps turn by turn (at most the first trigger turn of a cut, or turn 3 of a fold)."""
    if d.chan is not None or d.dynamic:
        return 0                     # R2 hero channels / R4 troop procs and T12 windows: every turn is stepped
    if Y.regime == "tanking" and Y.tank_i >= len(Y.tank_factors):        # mop-up phase: scheduled deaths
        if not Y.mopup:
            return 0
        skip = max(0, min(t for t, _ in Y.mopup) - turn)
        return skip if limit is None else min(skip, max(0, limit - turn))
    if packet is None:
        return 0
    if Y.regime == "front":
        return _fast_forward_front(d, Y, turn, packet, limit)
    target, rate, inc = packet
    if rate <= 0:
        return None                                                         # nothing ever lands
    start, period = d.periodicity()
    if turn < start:
        return 0                                                            # before the cycle: step
    inc_p = inc if period == 1 else sum((d.inc_at(turn + j, target.cls, rate) for j in range(period)),
                                        Fraction(0))
    guard = _EPS * Fraction(rate)
    if Y.regime == "tanking":
        need = Fraction(Y.tank_factors[Y.tank_i]) - Y.phase - guard
    else:
        need = Fraction(target.dead + 1) - target.cum - guard
    k = max(1, math.ceil(need / inc_p)) - 1
    if limit is not None:
        k = min(k, max(0, (limit - turn) // period))
    if k > 0:
        if Y.regime == "tanking":
            Y.phase += k * inc_p
        else:
            target.cum += k * inc_p
    return k * period


def _fast_forward_front(d: _Direction, Y: _Side, turn: int, streams, limit):
    """`_fast_forward` for the "front" regime (one direction, no hero channels: the normal stream only).  Until the
    troop the front class is on dies, the whole per-turn damage (repeating every P turns) lands on that one troop of
    stack s, so no death falls inside k whole periods iff acc_s + k x inc_P + guard_s < its whole-troop mark -- the
    test `_apply_front` makes turn by turn (no death means no change of focus and no overflow).  The largest such k
    is jumped; a troop that never takes damage (rate 0) never dies (None)."""
    st = streams[0]
    guard = {idx: _EPS * Fraction(rate) for idx, (rate, _inc) in st.per.items()}
    s = _focus(Y, st.cls, st.per, guard)              # the same deterministic choice `_apply_front` makes
    if s is None:
        return 0
    rate, inc = st.per[s.idx]
    if rate <= 0:
        return None                                   # the troop the front is on never takes damage
    start, period = d.periodicity()
    if turn < start:
        return 0
    inc_p = inc if period == 1 else sum((d.inc_at(turn + j, s.cls, rate) for j in range(period)), Fraction(0))
    if inc_p <= 0:
        return None
    need = Fraction(s.n0 - _standing(s, guard) + 1) - s.cum - guard[s.idx]
    k = max(1, math.ceil(need / inc_p)) - 1
    if limit is not None:
        k = min(k, max(0, (limit - turn) // period))
    if k > 0:
        s.cum += k * inc_p
    return k * period


# =========================================================================== R2: hero channels
def _class_counts(side: _Side) -> dict:
    out: dict = {}
    for s in side.stacks:
        out[s.cls] = out.get(s.cls, 0) + s.n
    return out


def _hero_channels(A, D, att_kit, def_kit, opt: Options, prov: Provenance):
    """The battle's heroes.Channels when a kit carries `hero_channels` (R2; never on the router's path), with
    the PASSIVE rows' stat factors folded into the effective stats (as the lab kits' Health pile is)."""
    if not opt.apply_kits:
        return None
    specs = {"att": (att_kit or {}).get("hero_channels"), "def": (def_kit or {}).get("hero_channels")}
    if not any(specs.values()):
        return None
    if opt.until_wiped:
        raise ValueError("hero channels: an until_wiped clock cannot jump over windows, procs and packets")
    from . import heroes
    counts = []
    for army in (A, D):
        c: dict = {}
        for s in army:
            c[s["cls"]] = c.get(s["cls"], 0) + s["count"]
        counts.append(c)
    chan = heroes.Channels(specs, counts[0], counts[1], prov, seed=opt.seed, curse_coverage=opt.curse_coverage)
    for side, army in (("att", A), ("def", D)):
        for stack in army:
            eff = dict(stack["eff"])
            for letter in "ADLH":
                m = chan.static_multiplier(side, stack["cls"], letter)
                if m != 1.0:
                    eff[letter] = eff[letter] * m
            stack["eff"] = eff
    return chan


# =========================================================================== R4: troop skills and T12
def _troop_layer(att: _Side, dfn: _Side, att_kit, def_kit, opt: Options, prov: Provenance, chan):
    """R4: the battle's troops.TroopLayer -- None when no stack has a troop skill beyond the T1 counters (which the
    K cells already carry) and no side has a T12 level, so every R0-R3 battle runs exactly as before."""
    if not opt.troop_skills:
        return None
    t12 = {"att": (att_kit or {}).get("t12_levels") if opt.apply_kits else None,
           "def": (def_kit or {}).get("t12_levels") if opt.apply_kits else None}
    counters = {name for name, _prey in troops.COUNTERS.values()}
    extra = any(troops.family(sk.name) not in counters for side in (att, dfn) for s in side.stacks
                for sk in troops.stack_skills(s.cls, s.tier, s.fc))
    if not extra and not any(v for lv in t12.values() for v in (lv or {}).values()):
        return None
    layer = troops.TroopLayer({"att": att, "def": dfn}, t12, prov, seed=opt.seed, ambusher=opt.ambusher,
                              incandescent=opt.incandescent, no_mm=opt.ambusher_no_mm)
    if chan is not None and layer.t12_on:
        chan.extra_rows = layer.inject
    if chan is not None and any(troops.family(sk.name) in ("Crystal Shield", "Incandescent Field")
                                for sks in layer.skills.values() for sk in sks):
        prov.flag("hero damage packets are not rolled as received hits (Crystal Shield / Incandescent Field roll on "
                  "the troops' attack events only): simplification")
    if chan is not None and chan.has_pile() and any(troops.family(sk.name) in ("Volley", "Ambusher")
                                                    for sks in layer.skills.values() for sk in sks):
        prov.rule("the extra-damage pile rides on Volley's second event and the Ambusher strike as on the normal "
                  "attack (2026-10-09)", "ASSUMED", "measured on the normal attack (heroes.EXTRA_DAMAGE_ROWS) and, "
                                                    "2026-10-10, on a Wayne extra attack (M09 / G07, "
                                                    "EXTRA_ATTACK_SKILLS); Volley / Ambusher unmeasured")
    if chan is not None and chan.has_pet_fed() and any(troops.family(sk.name) in ("Volley", "Ambusher")
                                                       for sks in layer.skills.values() for sk in sks):
        prov.rule("the pet-fed factor (Sonya S1) rides on Volley's second event and the Ambusher strike as on the "
                  "normal attack (2026-10-11)", "ASSUMED", "a factor on the class's damage (heroes.PET_FED_DAMAGE_ROWS, "
                                                           "SUPPORTED on the normal hits); Volley / Ambusher unmeasured")
    return layer


# =========================================================================== the simulation
def _rules_static(prov: Provenance, att: _Side, dfn: _Side, opt: Options):
    prov.rule("cap: 1500 turns, the attacker loses at the cap", "MEASURED",
              "capped rows end at exactly 1500 Gatot triggers (design L16); 2026-10-17 B00007 and B00021 stopped at "
              "1,500 turns with both sides alive, the defender declared the winner (GAME_RULES s.6v)")
    prov.rule("simultaneous resolution, casualties removed together", "MEASURED",
              "GAME_RULES s.4 (owner rule, confirmed 2026-07-09)")
    prov.rule("absorption order Infantry -> Lancer -> Marksman", "MEASURED", "GAME_RULES s.4; design G8")
    if opt.dealer_output == "live":
        prov.rule("HP mode: output from whole live troops; a damaged troop fires at full strength",
                  "MEASURED", "1v1 Gatot clocks + the linear target rule (design 4.6)")
    else:
        prov.rule("dealers fire at their STARTING count until the race ends (closed-form shortcut)",
                  "ASSUMED", "stage5_composition.predict_battle (two independent clocks)")
    for side in (att, dfn):
        if side.regime == "linear":
            n = side.n_total0
            if n <= pooling.LINEAR_TARGETS_MEASURED_MAX:
                prov.rule("target count: linear, ceil(k x t_unit) with carry-over", "MEASURED",
                          "FarSeer 1v18 x3, A04, N01, AV01-AV03 (design L13)")
            else:
                prov.rule(f"target count: linear beyond {pooling.LINEAR_TARGETS_MEASURED_MAX} units",
                          "ASSUMED", "design L13 measures <= 18")
        elif side.regime == "tanking":
            other = dfn if side is att else att
            duo = (other.kit and other.kit.get("gatot") and other.kit.get("vulcanus")
                   and {s.cls for s in other.stacks} == {"Infantry", "Marksman"})
            if side.duo_regime:
                prov.rule("composition (R3): sequential tanking 33/54/57 of 78 + mop-up 4/3 turns/unit, latency "
                          "MM 2 / Lan 3 -- inside its measured regime only", "MEASURED",
                          f"the Alpaca duo against Mueller's aura'd Gatot-led T1 front: Infantry x{DUO_FRONT_RUNGS} "
                          f"or 1 Infantry + {DUO_BACKLINE_RUNGS} backliners of one class (stage5_composition "
                          f"docstring: the N-Infantry ladder and the MM / Lancer mop-up ladders; design L14 / L15)")
            elif side.gatot_led and duo:
                prov.rule("composition: sequential tanking 33/54/57 of 78 + mop-up 4/3 turns/unit",
                          "MEASURED", "Gatot-led front vs the Alpaca duo only (stage5_composition, "
                                      "design L14/L15)")
            else:
                prov.rule("composition: sequential tanking + mop-up OUTSIDE its measured regime",
                          "ASSUMED", "stage5_composition algorithm applied as the closed form does "
                                     "(measured only for a Gatot-led front vs the Alpaca duo)")
        elif side.regime == "hp_limited":
            prov.rule("composition: per-class HP accumulators, overflow cascades within the turn",
                      "ASSUMED", "GAME_RULES 2026-07-02 rule 4; design 4.5 (army-scale reading)")
        elif side.regime == "front":
            prov.rule("targeting (R3): every dealer stack hits the enemy FRONT class; the backline is untouched "
                      "until the front class is gone", "MEASURED",
                      "GAME_RULES s.4; design G8 / 4.5 (the absorption order, measured in the duo regime)")
            if side.backs:
                prov.rule("overflow (R3): the damage beyond the front class's last troop flows to the next class in "
                          "the same turn (HP-limited; no mop-up cadence, no tanking factor)", "ASSUMED",
                          "design 4.5: the army-scale reading until T6b; GAME_RULES 2026-07-02 rule 4 ('mid-turn "
                          "retargeting is immediate when a class falls'); the cadence is measured in the duo "
                          "regime only")
            if side.gatot_led and not side.backs and len(side.stacks) == 1:
                prov.rule("target count (R3): a Gatot-led multi-unit side outside the duo regime takes N x t_unit "
                          "(no tanking factor)", "ASSUMED",
                          "the tanking factors are measured against the Alpaca duo only (stage5_composition); the "
                          "linear count is measured on non-Gatot targets (design L13)")
            if len({s.cls for s in side.stacks}) < len(side.stacks):
                prov.rule("mixed tiers (R3): a class of several stacks is hit one troop at a time; the next troop "
                          "comes from the stack with the most standing troops (ties: the troop that dies sooner); "
                          "each troop dies on its own stack's per-unit clock, a death's excess goes to the next "
                          "troop in the same turn", "ASSUMED",
                          "one troop at a time = the measured linear count of one stack (design L13); the stack "
                          "choice LEVELS the stacks (a stronger minority tier dies last) -- a choice, decided by a "
                          "lab row whose surviving tier changes the reverse clock; two identical stacks give one "
                          "merged stack; no tier order within a class is measured")


def _hold_t10_base(army):
    """A stack above the law's table given by its panel only gets its effective stats from the T10 base of its class
    and Fire Crystal level (adapters.eff_above_table; cells.py "ABOVE T10": the measured tier step is in the cells).
    Stacks with `eff`, and stacks at T10 or below, pass unchanged (the list is copied, never mutated)."""
    from .adapters import eff_above_table
    out = []
    for u in army or []:
        if not u.get("eff") and u.get("tier") is not None and u["tier"] > cells.TABLE_TOP_TIER:
            u = {**u, "eff": eff_above_table(u["cls"], u["tier"], u.get("fc"), u.get("panel_pct") or u.get("panel"))}
        out.append(u)
    return out


def simulate(att_army, def_army, att_kit=None, def_kit=None, options: Options | None = None) -> Result:
    """Run one battle (one reading of every branch).  Armies: lists of stage5_composition unit dicts
    {"cls", "tier", "fc", "count", "eff" | "panel", "panel_pct"}; kits: stage5_composition kit dicts
    (+ the stage6_lab_kits keys).  Never mutates its inputs."""
    opt = options or Options()
    if len(opt.directions) == 2 and ((opt.turn_limit and opt.turn_limit > CAP_TURNS) or opt.until_wiped):
        raise ValueError("running past the 1500-turn cap is for one-direction clocks only")
    prov = Provenance()
    A = comp._norm_army(_hold_t10_base(att_army))
    D = comp._norm_army(_hold_t10_base(def_army))
    if not opt.apply_kits:
        att_kit = def_kit = None
    for stack in A:
        stack["eff"] = lab.apply_health_pile(stack["eff"], att_kit)
    for stack in D:
        stack["eff"] = lab.apply_health_pile(stack["eff"], def_kit)
    chan = _hero_channels(A, D, att_kit, def_kit, opt, prov)
    att, dfn = _Side("att", A, att_kit), _Side("def", D, def_kit)
    n_a0, n_b0 = att.n_total0, dfn.n_total0
    anchor_att, anchor_def = opt.anchor_t_solo
    att.regime = _target_regime(att, opt, anchor_att is not None, dealer=dfn)
    dfn.regime = _target_regime(dfn, opt, anchor_def is not None, dealer=att)
    regimes = {"att": att.regime, "def": dfn.regime}
    for side in (att, dfn):
        if side.regime == "tanking":
            side.tank_factors = _tank_factors(side)
    _rules_static(prov, att, dfn, opt)
    if opt.apply_kits:
        kits.fold_rules(prov, att_kit, def_kit, opt.fold_mode)
        kits.lab_kit_rules(prov, att_kit)
        kits.lab_kit_rules(prov, def_kit)
    plan_att = kits.fold_plan(A, att_kit, D, def_kit, opt.fold_mode, opt.apply_royal_legion)
    plan_def = kits.fold_plan(D, def_kit, A, att_kit, opt.fold_mode, opt.apply_royal_legion)
    for f in plan_att.flags:
        prov.flag(f"att:{f}")
    for f in plan_def.flags:
        prov.flag(f"def:{f}")
    layer = _troop_layer(att, dfn, att_kit, def_kit, opt, prov, chan)
    dirs = {}
    if "att" in opt.directions:          # the attacker deals: anchor = the DEFENDER's solo anchor
        dirs["att"] = _Direction("att", att, dfn, plan_att, opt, prov, n_a0, n_b0, anchor_def)
    if "def" in opt.directions:
        dirs["def"] = _Direction("def", dfn, att, plan_def, opt, prov, n_a0, n_b0, anchor_att)
    for d in dirs.values():
        d.chan = chan
        d.layer = layer
        d.setup()
    ab = next((d.abstain for d in dirs.values() if d.abstain is not None), None)
    beyond = any(r == pooling.BEYOND for d in dirs.values() for r in d.regimes.values())
    flags_ = dict(beyond_measured_pooling=beyond,
                  gate_engaged=any(d.gate_kind in ("budget", "scurve") or d.naive_flag in (
                      "gatot_shield_mechanism_unknown", "needs_fitted_piece") for d in dirs.values()),
                  multi_stack_beyond=any(len(d.X.stacks) > 1 and pooling.BEYOND in d.regimes.values()
                                         for d in dirs.values()),
                  naive={name: d.naive_flag for name, d in dirs.items() if d.naive_flag},
                  regimes=regimes)
    if ab is not None:
        return Result("uncertain", None, {"attacker": None, "defender": None}, abstain=ab,
                      provenance=prov, options=opt, **flags_)

    turn, capped = 0, False
    one_way = len(dirs) == 1
    limit = None if (opt.until_wiped and one_way) else (opt.turn_limit or CAP_TURNS)
    while True:
        turn += 1
        if limit is not None and turn > limit:
            turn, capped = limit, True
            break
        alive_start = {"att": att.alive > 0, "def": dfn.alive > 0}
        if chan is not None:
            live = {"att": _class_counts(att), "def": _class_counts(dfn)}
            chan.begin_turn(turn, live)
        if layer is not None and layer.dynamic:
            layer.begin_turn(turn, chan.is_paused if chan is not None else None)
        packets = {name: d.incoming(turn) for name, d in dirs.items()}
        ab = next((d.abstain for d in dirs.values() if d.abstain is not None), None)
        if ab is not None:
            prov.flag("gate abstained mid-battle (live dealer count)")
            return Result("uncertain", turn, {"attacker": att.alive, "defender": dfn.alive},
                          abstain=ab, provenance=prov, options=opt, **flags_)
        if one_way:
            name = next(iter(dirs))
            skip = _fast_forward(dirs[name], dirs[name].Y, turn, packets[name], limit)
            if skip is None:                   # no damage and nothing scheduled: the target never dies --
                capped = True                  # the turn loop would run to its limit (an until_wiped clock
                turn = limit                   # has none: turns None = never)
                break
            turn += skip
        cleared = []
        if "att" in dirs and _apply(dfn, dirs["att"], turn, packets["att"], alive_start["att"]):
            cleared.append((dfn, dirs["att"]))
        if "def" in dirs and _apply(att, dirs["def"], turn, packets["def"], alive_start["def"]):
            cleared.append((att, dirs["def"]))
        for Y, d in cleared:                   # after BOTH sides' casualties of this turn are removed
            _schedule_mopup(Y, d, turn)
        if chan is not None:
            if layer is not None and layer.dynamic:
                chan.end_turn(live, layer.extra_events())          # R4: Volley's second events count
            else:
                chan.end_turn(live)
        if att.alive == 0 or dfn.alive == 0:
            break

    a_dead, d_dead = att.alive == 0, dfn.alive == 0
    if capped:
        winner = "defender"
    elif a_dead and d_dead:
        winner = "mutual"
        prov.rule("mutual wipe scored for the attacker (closed-form / app convention)", "ASSUMED",
                  "GAME_RULES 2026-07-02 rule 2 (mutual wipes exist); stage5_composition tie -> attacker")
    elif d_dead:
        winner = "attacker"
    else:
        winner = "defender"
    res = Result(winner, turn, {"attacker": att.alive, "defender": dfn.alive}, capped=capped,
                 hero_triggers=dict(chan.triggers) if chan is not None else {},
                 troop_triggers=dict(layer.triggers) if layer is not None else {},
                 damage_by_source={k: float(v) for k, v in layer.by_source.items()} if layer is not None else {},
                 ambush_strikes={k: (v[0], float(v[1])) for k, v in layer.ambush_hits.items()}
                 if layer is not None else {},
                 att_deaths=list(att.deaths), def_deaths=list(dfn.deaths),
                 wipe_turn={"att": turn if a_dead else None, "def": turn if d_dead else None},
                 t_cross={"att": att.t_cross_last if a_dead else None,
                          "def": dfn.t_cross_last if d_dead else None},
                 provenance=prov, options=opt, **flags_)
    # the monotonicity guard (stage5_composition part (i)): a dealer racing NAIVELY (shield-free) into a
    # Gatot target has a LOWER-bound clock -- any Gatot effect can only lengthen it.  The answer stands
    # only if that clock is not the decisive one.  The engine's own flags (shield unknown / needs a fitted
    # piece) also abstain when the naive clock killed a unit of the side that still won: its survivor
    # count would rest on the unknown shield.  The closed form's flag keeps the closed form's rule.
    for name, d in dirs.items():
        if not d.naive_flag or len(dirs) != 2:
            continue
        target_name = "def" if name == "att" else "att"
        target_side = dfn if name == "att" else att
        decisive = res.wipe_turn.get(target_name) is not None
        survivor_dependent = (d.naive_flag != "gatot_kit_unmeasured_inf_dealer" and not decisive
                              and len(target_side.deaths) > 0)
        if decisive or survivor_dependent:
            other = simulate(att_army, def_army, att_kit, def_kit,
                             replace(opt, directions=("def",) if name == "att" else ("att",)))
            t_naive = turn
            t_other = other.turns if not other.capped else CAP_TURNS + 1
            res.abstain = {"flag": d.naive_flag,
                           "direction": "attacker_kills_defender" if name == "att"
                           else "defender_kills_attacker",
                           "M_bound_ge": (t_other / t_naive) if t_naive else float("inf"),
                           "why": "decisive" if decisive else "survivors depend on the unknown Gatot effect"}
            res.winner = "uncertain"
            break
    return res
