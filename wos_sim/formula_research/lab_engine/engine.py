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
"gatot_shield_mechanism_unknown" whenever that clock decides the battle or kills a unit of the winner;
the budget survives only as the branches gatot_budget="start" (replication) and "live".  A capped gate
adds ZERO damage: stage5_composition's 1/(CAP+1) is a clock marker, counted as damage only in the closed-
form replication (`cap_sentinel_as_damage`).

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

TARGET-SIDE REGIMES (static, decided from the starting armies exactly as stage5_composition decides them):
  single       one unit in total
  linear       one class, N > 1 units, not Gatot-led, count_law "linear_unless_gatot" (the measured
               linear target count; > 18 units flagged extrapolated)
  tanking      everything else: the stage-5 composition algorithm -- the i-th front unit dies once it has
               taken (first 33/78 | middle 54/78 | last 57/78) x one pool counted from the previous front
               death turn (the closed form restarts each phase at the integer death turn, so damage beyond a
               front death in its turn is NOT carried); backline units die on the MEASURED mop-up cadence
               t_front + max(ceil(4j/3), latency).  Measured only for a Gatot-led front against the Alpaca
               duo -- flagged elsewhere.
  hp_limited   (BRANCH, ASSUMED) a multi-class target that is not Gatot-led: per-class HP accumulators in
               absorption order, overflow cascading to the next class inside the turn (GAME_RULES
               2026-07-02 rule 4, "mid-turn retargeting is immediate when a class falls").

CAP (MEASURED, design L16): at the end of turn 1500 with both sides alive the ATTACKER loses.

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
from . import cells, kits, pooling
from .provenance import Provenance

CAP_TURNS = t6.CAP_TURNS            # 1500, MEASURED (design L16)
EPS_TURNS = lab.EPS                 # the law files' whole-turn float guard (1e-9 turns)
_EPS = Fraction(EPS_TURNS)

COUNT_LAWS = ("linear_unless_gatot", "legacy")
DEALER_OUTPUT = ("live", "start")
COMPOSITIONS = ("stage5", "hp_limited")
POOLING_BRANCHES = ("L", "C", "sqrt")


@dataclass(frozen=True)
class Options:
    """Every reading the engine can take.  The defaults are the R0 engine; `closed_form()` is the exact
    replication of stage5_composition.predict_battle (used to prove the turn loop reproduces the law)."""
    count_law: str = "linear_unless_gatot"   # | "legacy" (every N>1 target tanked, the validators' W6)
    dealer_output: str = "live"              # | "start": every dealer fires at its starting count until
                                             #   the race ends -- the closed form's shortcut
    pooling_branch: str = "C"                # beyond the measured pooling range: "C" (the rule) |
                                             #   "L" (diagnostic) | "sqrt" (closed-form replication)
    fold_mode: str = "average"               # | "cadence" | "h6_model" (kits.FOLD_MODES)
    composition: str = "stage5"              # | "hp_limited" (branch, ASSUMED)
    cells_mode: str = "stage6"               # | "derived_r6" (disabled R6 candidates, branch only)
    gatot_s_curve: bool = False              # the FITTED hero-led S-curve: OFF by default (review 2026-10-02)
    gatot_budget: str = "off"                # the Gatot budget absorb for hero-less dealers: "off" (DEFAULT,
                                             #   design 4.4: shield mechanism unknown -> naive lower-bound
                                             #   clock + monotonicity guard) | "start" (replication: the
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
    pool_scope: str = "stack"                # beyond-measured pooling per dealer STACK (as the closed form
                                             #   pools) | "side": the side's live total, shared by count
    seed: int = 0                            # R2: the CRN seed of the hero channels' chance rolls (a battle
                                             #   without a chance skill draws nothing: one run = every run)
    apply_kits: bool = True                  # False = the kit-free law of validator sections A6/B6/C6
    directions: tuple = ("att", "def")       # one direction only = a section-mode clock
    anchor_t_solo: tuple = (None, None)      # (att_t_solo, def_t_solo): stage5 anchor mode (E6)
    apply_royal_legion: bool = False

    @classmethod
    def closed_form(cls, count_law="linear_unless_gatot", gatot_s_curve=True):
        """stage5_composition.predict_battle exactly: dealers at their starting count, literal sqrt(N),
        the budget gate at the starting volley, the S-curve ON, and its capped-gate clock marker
        1/(CAP+1) counted as damage (the closed form's artifact: a capped front still dies at
        ceil(33/78 x 1501) = 636 when it tanks) -- replication only, never an engine reading."""
        return cls(count_law=count_law, dealer_output="start", pooling_branch="sqrt",
                   gatot_s_curve=gatot_s_curve, gatot_budget="start", cap_sentinel_as_damage=True)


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


def _target_regime(side: _Side, opt: Options, anchored: bool) -> str:
    """stage5_composition.army_kill_timeline's dispatch, verbatim, plus the hp_limited branch."""
    n_back = sum(s.n0 for s in side.backs)
    if side.n_total0 == 1:
        return "single"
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
        self.sched = lab.schedule_from_kit(self.target_kit) if anchor is None else None

    # ------------------------------------------------------------------ the Gatot target
    def _gatot_setup(self, copy, state):
        """A Gatot-led single-unit Infantry front that is NOT inert (aura'd, or copy / state unresolved).

        Design 4.4 (as applied after eval-R0): the budget model is contradicted under HP mode on its own
        solve rows, so by DEFAULT a hero-less dealer races the plain law into the Gatot unit -- a LOWER
        bound on its clock (any Gatot effect, shield or Royal Legion, can only lengthen it) -- and the
        answer abstains "gatot_shield_mechanism_unknown" whenever that clock decides the battle or kills a
        unit of the winning side (the closed form's own monotonicity guard, stage5_composition part (i)).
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
                         "is assumed, and the shield can only lengthen the dealer's clock")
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
        X, Y, prov = self.X, self.Y, self.prov
        front = Y.fronts[0]
        tk = self.target_kit
        gatot_target = bool(front.cls == "Infantry" and front.n0 == 1 and tk and tk.get("gatot")
                            and self.anchor is None)
        if (front.cls == "Infantry" and front.n0 > 1 and tk and tk.get("gatot")):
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
        for s in X.stacks:
            reg = pooling.classify(s.n0, X.n_total0, Y.n_total0,
                                   gatot_gate=self.gate_kind in ("budget", "scurve"),
                                   target_regime=Y.regime)
            self.regimes[s.idx] = reg
            for name, status, src in pooling.regime_rules(reg, self.opt.pooling_branch):
                prov.rule(name, status, src)
            if reg == pooling.BEYOND:
                prov.flag(f"pooling_beyond_measured: {X.name} {s.cls} x{s.n0} -> {Y.name} ({Y.n_total0} units)")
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
        for s, n in zip(X.stacks, counts):
            if n <= 0:
                continue
            k, k_status = cells.k_cell(s.cls, target.cls, prov, opt.cells_mode)
            gw, _ = cells.g_w_cell(s.as_dict(), tdict, dkit, prov, opt.cells_mode)
            gl, _ = cells.g_l_cell(tdict, prov, opt.cells_mode)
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
            reg = self.regimes[s.idx]
            if opt.pool_scope == "side" and reg == pooling.BEYOND and len(X.stacks) > 1:
                # BRANCH: the side's live total pooled once, shared among its stacks by count
                p = pooling.pool(reg, opt.pooling_branch, n_side, self.n_a0, self.n_b0) * n / n_side
            else:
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
        if self.chan is not None and self.anchor is None:
            return target, rate, self._channel_inc(turn, target)
        return target, rate, self.inc_at(turn, target.cls, rate)

    def _channel_inc(self, turn, target: _Stack):
        """R2: the turn's incoming damage with the hero channels -- per dealer stack (a stack's channel factor
        depends on its class): its law rate x the fold plan x the damage-taken schedule x the channel factor,
        a paused class adding nothing; plus the damage packets of the skills that fired (skill % x that
        stack's law rate onto the target, the SKILLS channel, the 'next attack' curse), with NO K_skill."""
        chan, X, Y = self.chan, self.X, self.Y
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
            inc += term
        for src_cls, amount, t_cls, nxt, sk in chan.packets(X.name):
            if t_cls is not None and t_cls != target.cls:
                if any(st.cls == t_cls and st.n > 0 for st in Y.stacks):
                    self.prov.flag(f"{X.name}: {sk.owner} {sk.slot} packet aimed at {t_cls}, not the struck front "
                                   f"{target.cls}: not applied (multi-class targeting is R3)")
                continue
            r_src = sum(r for s, r in parts if s.cls == src_cls)
            if r_src <= 0:
                continue
            inst = chan.instant_dt(nxt, target.cls)
            mag = amount * chan.factor(X.name, src_cls, target.cls, DamageCategory.SKILLS)
            if inst:
                mag *= max(0.0, 1.0 + inst)
            term = Fraction(r_src) * Fraction(mag)
            if mult != 1.0:
                term *= Fraction(mult)
            inc += term
        return inc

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
    """stage5_composition's backline mop-up: death j at t_front + max(ceil(4j/3), latency)."""
    Y.t_front = t_front
    j = 0
    for u in Y.backs:
        if d.anchor is not None:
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
    if d.chan is not None:
        return 0                     # R2 hero channels: every turn is stepped (windows, procs, packets, triggers)
    if Y.regime == "tanking" and Y.tank_i >= len(Y.tank_factors):        # mop-up phase: scheduled deaths
        if not Y.mopup:
            return 0
        skip = max(0, min(t for t, _ in Y.mopup) - turn)
        return skip if limit is None else min(skip, max(0, limit - turn))
    if packet is None:
        return 0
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
    chan = heroes.Channels(specs, counts[0], counts[1], prov, seed=opt.seed)
    for side, army in (("att", A), ("def", D)):
        for stack in army:
            eff = dict(stack["eff"])
            for letter in "ADLH":
                m = chan.static_multiplier(side, stack["cls"], letter)
                if m != 1.0:
                    eff[letter] = eff[letter] * m
            stack["eff"] = eff
    return chan


# =========================================================================== the simulation
def _rules_static(prov: Provenance, att: _Side, dfn: _Side, opt: Options):
    prov.rule("cap: 1500 turns, the attacker loses at the cap", "MEASURED",
              "capped rows end at exactly 1500 Gatot triggers (design L16)")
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
            if side.gatot_led and duo:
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


def simulate(att_army, def_army, att_kit=None, def_kit=None, options: Options | None = None) -> Result:
    """Run one battle (one reading of every branch).  Armies: lists of stage5_composition unit dicts
    {"cls", "tier", "fc", "count", "eff" | "panel", "panel_pct"}; kits: stage5_composition kit dicts
    (+ the stage6_lab_kits keys).  Never mutates its inputs."""
    opt = options or Options()
    if len(opt.directions) == 2 and ((opt.turn_limit and opt.turn_limit > CAP_TURNS) or opt.until_wiped):
        raise ValueError("running past the 1500-turn cap is for one-direction clocks only")
    prov = Provenance()
    A = comp._norm_army(att_army)
    D = comp._norm_army(def_army)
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
    att.regime = _target_regime(att, opt, anchor_att is not None)
    dfn.regime = _target_regime(dfn, opt, anchor_def is not None)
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
    dirs = {}
    if "att" in opt.directions:          # the attacker deals: anchor = the DEFENDER's solo anchor
        dirs["att"] = _Direction("att", att, dfn, plan_att, opt, prov, n_a0, n_b0, anchor_def)
    if "def" in opt.directions:
        dirs["def"] = _Direction("def", dfn, att, plan_def, opt, prov, n_a0, n_b0, anchor_att)
    for d in dirs.values():
        d.chan = chan
        d.setup()
    ab = next((d.abstain for d in dirs.values() if d.abstain is not None), None)
    beyond = any(r == pooling.BEYOND for d in dirs.values() for r in d.regimes.values())
    flags_ = dict(beyond_measured_pooling=beyond,
                  gate_engaged=any(d.gate_kind in ("budget", "scurve") or d.naive_flag in (
                      "gatot_shield_mechanism_unknown", "needs_fitted_piece") for d in dirs.values()),
                  multi_stack_beyond=any(len(d.X.stacks) > 1 and pooling.BEYOND in d.regimes.values()
                                         for d in dirs.values()),
                  naive={name: d.naive_flag for name, d in dirs.items() if d.naive_flag})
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
