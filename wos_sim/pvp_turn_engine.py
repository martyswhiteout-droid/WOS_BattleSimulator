"""Turn-by-turn PvP engine with catalog-driven skill telemetry.

This engine is intentionally separate from ``pvp_engine`` while the rebuild is
being validated.  It consumes the same constructed Units, but rebuilds active
skill effects from the workbook/catalog instead of using averaged DD/DT pools.
Telemetry is written from the same packet applications that remove troops.
"""
from __future__ import annotations

import json
import random
import re
from collections import defaultdict
from dataclasses import dataclass, field, replace
from functools import lru_cache
from pathlib import Path
from typing import Iterable

from wos_sim.loader import load_skill_book
from wos_sim.models import (
    AffectingSide,
    CombatContext,
    DamageCategory,
    EffectReceiver,
    SkillAttribute,
    SkillEffect,
    SkillMechanic,
    SkillSource,
    StatType,
    TriggerUnit,
    TroopSkill,
    TroopType,
)
from wos_sim.pvp_engine import (
    A,
    BEST_PARAMS,
    COUNTERS,
    D,
    H,
    L,
    ORDER,
    Unit,
    base_strike_damage,
)
from wos_sim import tier_steps
from wos_sim.t12 import side_mods as t12_mods
from wos_sim.troop_catalog import active_troop_skills, gate_chance_for, held_tier_power

EPS = 1e-9
SIDE_LABEL = {"attacker": "A", "defender": "D"}
SIDE_NAME = {"A": "attacker", "D": "defender"}
SLOT = {
    SkillSource.SKILL_1: "skill_1",
    SkillSource.SKILL_2: "skill_2",
    SkillSource.SKILL_3: "skill_3",
    SkillSource.WIDGET: "widget",
}
STAT_ATTRS = {
    SkillAttribute.ATTACK: StatType.ATTACK,
    SkillAttribute.DEFENSE: StatType.DEFENSE,
    SkillAttribute.LETHALITY: StatType.LETHALITY,
    SkillAttribute.HEALTH: StatType.HEALTH,
}
TROOP_BY_NAME = {t.value: t for t in TroopType}
TURN_PARAMS = {
    # Locked 2026-07-08 (second pass) against FOUR real anchors
    # (pvp_t12_report_001/002 + Calibration_Amanda_Omar + Calibration_Amanda_Ramp)
    # via wos_sim.anchor_eval / fit sweeps. Result: ALL FOUR winners correct;
    # A3 survivors 75% (real 34%), A4 46% (real 58%, in band); durations
    # 15/20/18/24 (real 16/25/19-20/~16). KNOWN, DECLARED trade-off: near-even
    # rally survivor DEPTH is sacrificed (A1/A2 predict ~65-73% survivors vs
    # real 3.45%/6.54%) - the near-even flag + coin_flip labeling carries the
    # honesty. The A2-vs-A4 tension (marks-heavy sides) is the open mechanic:
    # see ENGINE_REBUILD/QA_REPORT.md 2026-07-08 second pass.
    # NOTE 2026-07-08 (fourth pass): the third-pass SIZE-DEPENDENT defender
    # scale (def_k=0.0183/def_ed=1.28) was REVERTED. It was motivated by anchor
    # 5's "defender needs x1.35-1.45" cliff, which was itself computed from a
    # MISTRANSLATED comp (Martin's 676k were MARKSMAN, not lancers). With the
    # corrected comp that cliff dissolves, and the flat lock below ranks all
    # four decisive anchors with equal/better gates. Kept flat.
    "rate": 168.0,
    # NO ROLE TERM (2026-10-18, owner approval "Yes make the production changes
    # now"): the defender's output factor def_k = 0.45 (FITTED 2026-07-08 to the
    # A4 lock, never measured) is DELETED - both sides fire at the same scale.
    # MEASURED: the role swap 2-1 / 2-2 (B00012 / B00014, Type 1, in the corpus;
    # `wos_sim/data/experiments/Lab tests for the eight open gaps/`) gives
    # identical casualties in both roles, so the game has no attacker / defender
    # term (GAME_RULES.md s.6v "The gap tests of 2026-10-17", "Role"; register
    # row 30). def_ed below is a defender-only exponent that is INERT at 1.0.
    "def_ed": 1.0,
    # Wounded-keep-fighting: stacks fire at STARTING strength until broken
    # (the anchors show constant-in-time absolute casualty rates, not
    # Lanchester taper).
    "fire_mode": "start",
    # Diminishing-returns exponent of the LEGACY DD/DT modes ("legacy" below), an
    # army-scale FIT (2026-07), not a measurement. UNUSED on the production path
    # since 2026-10-02 (owner ruling: "never apply fudge factors ever, use
    # deterministic algorithms"): the STAT channel has no exponent and no floor
    # any more (_stat_multiplier: every stat row is a sum in its own pile, cuts
    # are one divisor, nothing is compressed), and the shipped modifier_stacking
    # "multiplicative" never reads it. It is kept ONLY because the non-default
    # "legacy" / "dt_multiplicative" modes (test_modifier_stacking.py) still do.
    # The former "stat_floor" (0.4) is deleted: a divisor cannot reach zero.
    "mod_gamma": 0.30,
    # How DD/DT modifiers from multiple sources compose in a channel.
    #   legacy            additive sum, then (1+sum)**mod_gamma - 1   (the fitted 2026-07 form)
    #   dt_multiplicative Damage-Taken composes as (product of the increases) / (1 + sum of the
    #                     cuts), NO gamma; Damage-Dealt stays legacy
    #   multiplicative    both DD and DT compose that way, NO gamma
    # 2026-10-02 (owner ruling "never apply fudge factors ever, use deterministic algorithms"):
    # in the two non-legacy modes the CUTS of a channel (negative rows) add inside ONE divisor,
    # 1/(1 + sum x), instead of multiplying as (1 - x_i); the INCREASES (positive rows: damage
    # dealt +x, "target takes +x more") still multiply, unmeasured. MEASURED for damage taken
    # (Ahmose ladder AV01-AV03, Wu Ming recheck, Eleonora's pair: GAME_RULES.md s.6u; the 09-11
    # verdict below that chose prod(1 - x) is superseded); ADOPTED for damage dealt. A row of
    # -100 % or more (Reina S2's dodge) is a negation, not a cut (_cut_split).
    # History: MEASURED 2026-09-11 (EXPERIMENT_DT_STACKING.md s.8, six Type-1 battles): DT is
    # not additive and the gamma compression on DT is rejected; the +-5 % rule of that pass could
    # not tell prod(1 - x) from the pooled divisor. DEFAULT = multiplicative since 2026-09-16
    # (owner decision, Martin); DD is adopted by SYMMETRY. The legacy hazard this retires: an
    # additive DD/DT sum reaching exactly -100% floors at -1.0 and zeroes damage
    # (Gen15_Rally_WM: Estrella S3 + 3x Wu Ming = -100% DT -> Infantry immune -> 99/100 "hold");
    # in the default mode those four quarter cuts are now a x0.5, never zero.
    "modifier_stacking": "multiplicative",
    # Skill packets scaled to the A4 report's per-skill kill columns: real
    # skill-attributed kills are ~7% of casualties; K_skill=1.0 produced 38-50%
    # (def Ligeia 99k engine kills vs 8.6k real).
    # STILL FITTED, NOT MEASURED (2026-10-02, PATCH_NOTES.md "still fitted"): that basis
    # compares the skill Kills with ALL casualties, while a report's Kills are Losses +
    # Injured (about 35 % of casualties), so the basis has to be re-derived before this
    # value can be called measured. Value unchanged.
    "K_skill": 0.15,
    # Mild compression of the defense-side stat denominator (beast-fitted
    # H^1.45 over-rewards health-stacked panels; anchor A4). FITTED, not measured.
    "q_def": 0.7,
    # km REMOVED 2026-07-09: the km=2.41 override was a FUDGE tuned to force-fit
    # the counter magnitude to Type-2/composition data. Per the calibration rule
    # (fit Type-1 exactly, no fudge - ENGINE_CHANGE_CHECKLIST.md), it is deleted;
    # the counter comes from the real +10% troop passive (via cm). The real gap
    # is the core attrition formula under-rewarding edges, to be fixed against
    # the deterministic mirror/counter Type-1 reports - NOT with a km knob.
    "ambush_proc": 0.20,
    "ambush_frac": 1.0,
    "cara_burst": 1.0,
}
# Valid values for TURN_PARAMS["modifier_stacking"] / params["modifier_stacking"].
# _damage_for validates against this once per damage computation (QA fix,
# 2026-09-16): an unrecognized string used to silently fall through to the
# "else" (additive/legacy) branches in _stack_view, which would mask a typo
# (e.g. "multiplicitive") as a silent revert to legacy behavior instead of a
# loud failure.
MODIFIER_STACKING_MODES = ("legacy", "dt_multiplicative", "multiplicative")
SKILL_DISPLAY_PATH = Path(__file__).resolve().parent / "data" / "skill_display" / "hero_skills.json"
_ALL_TROOP_ATTACK_RE = re.compile(r"\ball\s+troops?\s+(?:normal\s+)?attacks?\b")
_ALL_TROOPS_HAVE_CHANCE_RE = re.compile(
    r"\b(?:grant(?:s|ing)?|give|gives)\s+all\s+troops?\s+a\s+(?:\d+\s+)*\d+\s+chance\b"
    r"|\ball\s+troops?\s+have\s+a\s+(?:\d+\s+)*\d+\s+chance\b"
)


@dataclass
class TypeStack:
    troop: TroopType
    tier: float
    n: float
    n0: float
    astat: dict
    base_atk: float
    dd: float = 0.0
    dt: float = 0.0
    incap: float = 0.0
    attacks_made: int = 0


@dataclass
class SkillDef:
    owner: str
    side: str                      # "attacker" | "defender"
    slot: str                      # skill_1/2/3, widget, troop, t12
    role: str                      # captain, joiner, troop_skill, t12
    troop: TroopType | None
    rows: tuple[SkillEffect, ...] = ()
    troop_skill: TroopSkill | None = None
    source_id: str = ""
    ordinal: int = 0
    is_widget: bool = False
    is_passive: bool = False
    deals_damage: bool = False
    is_bypass: bool = False
    bypass_targets: tuple[TroopType, ...] = ()
    special: str | None = None
    start_turn: int = 1
    triggers: int = 0
    kills: float = 0.0
    # A SHIELD skill (SHIELD_SKILLS, army path only) keeps its catalog rows HERE,
    # read only for its trigger cadence (_skill_cadence_rows); its `rows` are empty,
    # so it has no stat effect anywhere (engine mods, display fold). Empty for
    # every other skill.
    cadence_rows: tuple[SkillEffect, ...] = ()


# =============================================================================
# SHIELDS - Gatot S2 and Elif S3 have NO stat effect on the army path
# (2026-10-18, owner approval "Yes make the production changes now").
# Text: "a Shield with protection equal to Attack x 6/12/18/24/30 % each time
# they attack, for 1 turn". The catalog codes both as a proxy row, Infantry
# Defense +30 % (the workbook is NOT edited; lab_engine labels it MISENCODED).
# shield: flat per-turn absorb, negligible at army size; MEASURED 2026-10-17
# 3A/3B/3C (B00015 / B00016 / B00018 against the standard battle S0 B00003:
# 607 / 502 / 304 turns; GAME_RULES.md s.6v "The gap tests of 2026-10-17";
# register row 10): the shield blocks a FIXED amount ONCE PER TURN for the
# whole shielded class, and that amount does not grow with the shielded side's
# troop count (2,500 Infantry instead of 5,000 gave exactly half the turns); at
# Colonel Mueller's Gatot L2 it is about 0.47 T1 Infantry a turn. At army size
# (thousands of troops a turn) that is negligible, so the army engine applies NO
# Defense bonus and NO absorb for these two rows. The skills still exist: their
# trigger counters and telemetry are unchanged (cadence_rows). Gatot S1
# (Infantry Defense +30 %, a real stat skill) and S3 (enemy Attack -25 %) stay.
# Applied in skill_defs_from_matchup only (the army engine's skill handling);
# the lab engine and the deterministic router keep their own Gatot handling.
# =============================================================================
SHIELD_SKILLS = frozenset({("gatot", "skill_2"), ("elif", "skill_3")})


def _army_shield(skill: "SkillDef") -> "SkillDef":
    """A shield skill (SHIELD_SKILLS) on the army path: no stat rows, its catalog
    rows kept for the trigger cadence only. Every other skill is returned as is."""
    if (skill.owner.casefold(), skill.slot) not in SHIELD_SKILLS:
        return skill
    return replace(skill, rows=(), cadence_rows=tuple(skill.rows))


@dataclass
class DamagePacket:
    source: SkillDef | str
    side: str
    magnitude: float
    target_mode: str = "front"      # "front" | "backline"
    target_types: tuple[TroopType, ...] = ()
    source_troop: TroopType | None = None


@dataclass
class TurnRecord:
    turn: int
    start_counts: dict
    casualties: dict
    kills_by_source: dict
    attack_events: dict = field(default_factory=dict)
    procs: list = field(default_factory=list)   # chance/turn-based skills that fired this turn
    kills_by_troop: dict = field(default_factory=dict)
    # {"attacker": {(atk_class, victim_class): n}, "defender": {...}} - the joint
    # kill matrix whose row/col sums are kills_by_troop / casualties.
    kills_matrix: dict = field(default_factory=dict)


@dataclass
class TurnEngineResult:
    winner: str
    turns: int
    a_survivors: dict
    d_survivors: dict
    a_incap: dict
    d_incap: dict
    skill_telemetry: dict | None
    turn_log: list[TurnRecord] = field(default_factory=list)


def _cut_split(value: float) -> tuple[float, float]:
    """How one damage-dealt / damage-taken row enters a channel, by its sign:
    (factor on the channel's PRODUCT of increases, magnitude added to its CUT sum).

        value > 0         an INCREASE: (1 + value, 0)             product, unmeasured
        -1 < value < 0    a CUT:       (1, |value|)               one divisor 1/(1 + sum)
        value <= -1       a NEGATION:  (0, 0)                     the channel is zero

    A row of -100 % or more says "takes no damage" / "deals no damage" - Reina S2's
    dodge, stored as Damage Taken -100 % per proc, is the only such row in the
    catalog - and the pooled divisor 1/(1 + x) was measured only up to x = 0.40
    (GAME_RULES.md s.6u): read at x = 1 it would turn a dodged hit into a half hit.
    Negation is the meaning of the row, not a fudge; no other row comes near it
    (the largest cut is Ahmose S1 at -70 %)."""
    if value > 0.0:
        return 1.0 + value, 0.0
    if value <= -1.0:
        return 0.0, 0.0
    if value < 0.0:
        return 1.0, -value
    return 1.0, 0.0


@dataclass
class _Mods:
    # STAT ROWS are held as FOUR running SUMS per (side, troop, stat), each its own
    # factor on the displayed panel (_stat_multiplier):
    #     effective stat = TierBase x (1 + standard pile)               [in the panel]
    #                        x (1 + widget + items)                      special pile
    #                        x (1 + SUM of hero skill increases)         skill pile
    #                        x (1 + SUM of troop-skill rows)             troop pile
    #                        / (1 + SUM of enemy cuts and self-penalties) cut divisor
    # The displayed panel already carries the first factor (and the browser's panel
    # folds widget + items additively); hero expedition skills are NEVER in any
    # panel, captains' included. This object carries what the panel does not:
    #   special_stat  SPECIAL PILE - the SUM of widget stat rows (only present when
    #                 the widget is not already in the panel, i.e. raw profiles);
    #                 it ADDS to the item / pet pool `item_stat` below.
    #                 MEASURED (Health ladder H01-H11, GAME_RULES.md s.6t).
    #   skill_stat    SKILL PILE   - the SUM of every positive hero stat row
    #                 (captain + joiner, every copy: two heroes' +25% make +50%, not
    #                 +56%). MEASURED: Health, two different CAPTAINS' passive
    #                 skills. ADOPTED, not measured: joiners, copies of one skill
    #                 (four copies of a +25% joiner make +100%), timed rows, and
    #                 Attack / Defense / Lethality.
    #   cut_stat      CUT DIVISOR  - the SUM of the magnitudes of every negative
    #                 hero stat row (enemy stat cuts; self-penalties such as Seigel
    #                 S2): the stat is DIVIDED by (1 + sum), so it never reaches
    #                 zero and nothing needs a floor. ADOPTED, not measured for hero
    #                 stat cuts: every cut measured so far is a divisor (the panel's
    #                 enemy penalties, STAT_PANELS_FORMULA.md; damage-taken cuts,
    #                 GAME_RULES.md s.6u). Test E of EXPERIMENT_SKILL_POOLS.md decides
    #                 the form and whether a cut nets against the target's own buff.
    #   troop_stat    TROOP PILE   - the SUM of troop-skill stat rows (Bands of Steel,
    #                 Body of Light, Flame Charge) at face value. ADOPTED, not
    #                 measured: no experiment separates this pile.
    #   item_stat     the own item / pet pool a RAW ("pools") profile already
    #                 multiplied into the units' stats in construct.effective_stats;
    #                 the engine only needs it to make the widget ADD to it
    #                 ((1 + item + widget) / (1 + item), _stat_multiplier). Empty
    #                 for every other profile.
    # Every one of these is a SUM, so nothing depends on the order rows arrive in.
    skill_stat: dict[tuple[str, TroopType, StatType], float] = field(default_factory=dict)
    special_stat: dict[tuple[str, TroopType, StatType], float] = field(default_factory=dict)
    cut_stat: dict[tuple[str, TroopType, StatType], float] = field(default_factory=dict)
    troop_stat: dict[tuple[str, TroopType, StatType], float] = field(default_factory=dict)
    item_stat: dict[tuple[str, StatType], float] = field(default_factory=dict)
    normal_dd: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    normal_dt: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    skill_dd: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    skill_dt: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    normal_dd_target: dict[tuple[str, TroopType, TroopType], float] = field(default_factory=dict)
    skill_dd_target: dict[tuple[str, TroopType, TroopType], float] = field(default_factory=dict)
    # The DD / DT channels split every row BY SIGN (2026-10-02, owner ruling
    # "never apply fudge factors ever, use deterministic algorithms"); net factor
    # of a channel = (product of the INCREASES) / (1 + sum of the CUTS):
    #   *_mult   running PRODUCT prod(1 + x_i) over the INCREASES only (x_i > 0:
    #            damage dealt +x, "target takes +x more"), initialised to 1.0.
    #            Unmeasured (Test C); unchanged.
    #   *_cut    running SUM of the cut magnitudes (x_i < 0 -> |x_i|): the cuts
    #            active on the same turn on one (side, class) ADD inside ONE
    #            divisor 1/(1 + sum). DT cuts: MEASURED (Ahmose ladder AV01-AV03,
    #            Wu Ming recheck, Eleonora's pair - GAME_RULES.md s.6u). DD cuts:
    #            ADOPTED by the same reasoning, unmeasured; its own channel,
    #            never merged with DT.
    # Only read by _stack_view when TURN_PARAMS["modifier_stacking"] is
    # "multiplicative"/"dt_multiplicative"; the legacy mode reads the signed
    # additive sums above and never looks at these.
    normal_dd_mult: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    normal_dt_mult: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    skill_dd_mult: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    skill_dt_mult: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    normal_dd_target_mult: dict[tuple[str, TroopType, TroopType], float] = field(default_factory=dict)
    skill_dd_target_mult: dict[tuple[str, TroopType, TroopType], float] = field(default_factory=dict)
    normal_dd_cut: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    normal_dt_cut: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    skill_dd_cut: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    skill_dt_cut: dict[tuple[str, TroopType], float] = field(default_factory=dict)
    normal_dd_target_cut: dict[tuple[str, TroopType, TroopType], float] = field(default_factory=dict)
    skill_dd_target_cut: dict[tuple[str, TroopType, TroopType], float] = field(default_factory=dict)
    # TARGET CURSES (Mia S1, Flora S1; see TARGET_CURSE_SKILLS, 2026-10-18): per
    # (dealer side, dealer class, struck class) the product of (1 + x) of the
    # curses that cover that class's hits on the struck class THIS turn, one
    # dict per damage channel; read by _damage_for as a factor of its own (a
    # damage-taken factor, a product with every other one). Empty = no curse.
    # The same fields and methods as lab_engine's LabMods (which overrides them
    # with identical code).
    normal_curse: dict[tuple[str, TroopType, TroopType], float] = field(default_factory=dict)
    skill_curse: dict[tuple[str, TroopType, TroopType], float] = field(default_factory=dict)

    def add_curse(self, side: str, troop: TroopType, target_troop: TroopType, value: float,
                  category: DamageCategory = DamageCategory.BOTH):
        """One target curse covering (side, troop)'s hits on target_troop this
        turn: x (1 + value) on the row's channels."""
        key = (side, troop, target_troop)
        for pre, cats in (("normal", (DamageCategory.BOTH, DamageCategory.NORMAL)),
                          ("skill", (DamageCategory.BOTH, DamageCategory.SKILLS))):
            if category in cats:
                table = getattr(self, f"{pre}_curse")
                table[key] = table.get(key, 1.0) * (1.0 + value)

    def curse_factor(self, side: str, troop: TroopType, target_troop: TroopType,
                     channel: DamageCategory = DamageCategory.NORMAL) -> float:
        """The target curses' factor on (side, troop)'s hits on target_troop in
        one channel this turn (1.0: none)."""
        pre = "skill" if channel == DamageCategory.SKILLS else "normal"
        return getattr(self, f"{pre}_curse").get((side, troop, target_troop), 1.0)

    def add_skill_stat(self, side: str, troop: TroopType, stat: StatType, value: float):
        key = (side, troop, stat)
        self.skill_stat[key] = self.skill_stat.get(key, 0.0) + value

    def add_special_stat(self, side: str, troop: TroopType, stat: StatType, value: float):
        key = (side, troop, stat)
        self.special_stat[key] = self.special_stat.get(key, 0.0) + value

    def add_cut_stat(self, side: str, troop: TroopType, stat: StatType, cut: float):
        """`cut` is the MAGNITUDE of a negative row (a -25 % cut is passed as 0.25)."""
        key = (side, troop, stat)
        self.cut_stat[key] = self.cut_stat.get(key, 0.0) + cut

    def add_troop_stat(self, side: str, troop: TroopType, stat: StatType, value: float):
        key = (side, troop, stat)
        self.troop_stat[key] = self.troop_stat.get(key, 0.0) + value

    def stat_increment(self, side: str, troop: TroopType, stat: StatType) -> float:
        """The composed increment x of one stat on top of the panel: the factor
        _stat_multiplier returns, minus 1."""
        return _stat_multiplier(self, side, troop, stat) - 1.0

    def dd_factor(self, side: str, troop: TroopType,
                  channel: DamageCategory = DamageCategory.NORMAL,
                  target_troop: TroopType | None = None) -> float:
        """Net damage-dealt factor of one (side, class) in one channel:
        (product of the increases) / (1 + sum of the cuts)."""
        pre = "skill" if channel == DamageCategory.SKILLS else "normal"
        key = (side, troop)
        grow = getattr(self, f"{pre}_dd_mult").get(key, 1.0)
        cut = getattr(self, f"{pre}_dd_cut").get(key, 0.0)
        if target_troop is not None:
            tkey = (side, troop, target_troop)
            grow *= getattr(self, f"{pre}_dd_target_mult").get(tkey, 1.0)
            cut += getattr(self, f"{pre}_dd_target_cut").get(tkey, 0.0)
        return grow / (1.0 + cut)

    def dt_factor(self, side: str, troop: TroopType,
                  channel: DamageCategory = DamageCategory.NORMAL) -> float:
        """Net damage-taken factor of one (side, class) in one channel:
        (product of the increases) / (1 + sum of the cuts)."""
        pre = "skill" if channel == DamageCategory.SKILLS else "normal"
        key = (side, troop)
        return (getattr(self, f"{pre}_dt_mult").get(key, 1.0)
                / (1.0 + getattr(self, f"{pre}_dt_cut").get(key, 0.0)))

    def add_dd(self, side: str, troop: TroopType, value: float,
               category: DamageCategory = DamageCategory.BOTH,
               target_troop: TroopType | None = None):
        # increases multiply (product of 1 + x); cuts ADD into one divisor; a row
        # of -100 % or more is a NEGATION (factor 0), not a cut (see _cut_split)
        factor, cut = _cut_split(value)
        if category in (DamageCategory.BOTH, DamageCategory.NORMAL):
            if target_troop is None:
                key = (side, troop)
                self.normal_dd[key] = self.normal_dd.get(key, 0.0) + value
                self.normal_dd_mult[key] = self.normal_dd_mult.get(key, 1.0) * factor
                self.normal_dd_cut[key] = self.normal_dd_cut.get(key, 0.0) + cut
            else:
                key = (side, troop, target_troop)
                self.normal_dd_target[key] = self.normal_dd_target.get(key, 0.0) + value
                self.normal_dd_target_mult[key] = self.normal_dd_target_mult.get(key, 1.0) * factor
                self.normal_dd_target_cut[key] = self.normal_dd_target_cut.get(key, 0.0) + cut
        if category in (DamageCategory.BOTH, DamageCategory.SKILLS):
            if target_troop is None:
                key = (side, troop)
                self.skill_dd[key] = self.skill_dd.get(key, 0.0) + value
                self.skill_dd_mult[key] = self.skill_dd_mult.get(key, 1.0) * factor
                self.skill_dd_cut[key] = self.skill_dd_cut.get(key, 0.0) + cut
            else:
                key = (side, troop, target_troop)
                self.skill_dd_target[key] = self.skill_dd_target.get(key, 0.0) + value
                self.skill_dd_target_mult[key] = self.skill_dd_target_mult.get(key, 1.0) * factor
                self.skill_dd_target_cut[key] = self.skill_dd_target_cut.get(key, 0.0) + cut

    def add_dt(self, side: str, troop: TroopType, value: float,
               category: DamageCategory = DamageCategory.BOTH):
        # increases multiply (product of 1 + x); cuts ADD into one divisor; a row
        # of -100 % or more is a NEGATION (factor 0), not a cut (see _cut_split)
        factor, cut = _cut_split(value)
        if category in (DamageCategory.BOTH, DamageCategory.NORMAL):
            key = (side, troop)
            self.normal_dt[key] = self.normal_dt.get(key, 0.0) + value
            self.normal_dt_mult[key] = self.normal_dt_mult.get(key, 1.0) * factor
            self.normal_dt_cut[key] = self.normal_dt_cut.get(key, 0.0) + cut
        if category in (DamageCategory.BOTH, DamageCategory.SKILLS):
            key = (side, troop)
            self.skill_dt[key] = self.skill_dt.get(key, 0.0) + value
            self.skill_dt_mult[key] = self.skill_dt_mult.get(key, 1.0) * factor
            self.skill_dt_cut[key] = self.skill_dt_cut.get(key, 0.0) + cut


@dataclass
class _ActiveEffect:
    skill: SkillDef
    starts_at: int
    expires_after: int
    # PER-ATTACK chance effects only (see _is_per_attack_effect; owner rule
    # 2026-10-01): the attacker classes whose attack rolled the proc this turn.
    # Empty - the default, and ALWAYS the case for every other skill - means a
    # side-wide status, exactly as before.
    procced_classes: frozenset = frozenset()


def _clone_units(units: Iterable[Unit]) -> dict[TroopType, TypeStack]:
    out = {}
    for u in units:
        out[u.troop] = TypeStack(
            troop=u.troop,
            tier=float(u.tier),
            n=float(u.n),
            n0=float(u.n),
            astat=dict(u.astat),
            base_atk=float(u.base_atk),
            # Do not copy averaged DD/DT from the legacy construct; the turn
            # engine replays passive and firing skill rows to avoid double count.
            dd=0.0,
            dt=0.0,
        )
    return out


def _front(stacks: dict[TroopType, TypeStack]) -> TypeStack | None:
    for troop in ORDER:
        st = stacks.get(troop)
        if st and st.n > EPS:
            return st
    return None


def _total(stacks: dict[TroopType, TypeStack]) -> float:
    return sum(st.n for st in stacks.values())


def _snapshot(a: dict[TroopType, TypeStack], d: dict[TroopType, TypeStack]) -> dict:
    return {
        "attacker": {t: st.n for t, st in a.items()},
        "defender": {t: st.n for t, st in d.items()},
    }


def _row_amount(row: SkillEffect) -> float:
    if row.amount_per_proc is not None:
        amount = float(row.amount)
        per_proc = float(row.amount_per_proc)
        if amount < 0 < per_proc:
            return -per_proc
        if amount > 0 > per_proc:
            return abs(per_proc)
        return per_proc
    return float(row.amount)


def _row_probability(row: SkillEffect) -> float:
    return 1.0 if row.probability is None else float(row.probability)


def _has_runtime_fields(row: SkillEffect) -> bool:
    return any(v is not None for v in (
        row.probability, row.amount_per_proc, row.frequency, row.trigger_unit,
        row.duration, row.duration_unit,
    ))


def _is_static_passive(rows: Iterable[SkillEffect]) -> bool:
    rows = tuple(rows)
    return all(r.mechanic == SkillMechanic.STATS_BASED and not _has_runtime_fields(r)
               for r in rows)


def _row_is_direct_damage(row: SkillEffect) -> bool:
    """True when a workbook row should emit a casualty packet, not a DD buff."""
    amount = _row_amount(row)
    if row.side != AffectingSide.FRIEND or amount <= 0:
        return False
    if row.attribute == SkillAttribute.CRIT_RATE:
        return True
    if row.attribute != SkillAttribute.DAMAGE_DEALT:
        return False
    if _is_static_passive([row]):
        return False
    if row.damage_category == DamageCategory.SKILLS:
        return True
    if row.duration is None:
        return True
    if row.duration <= 1:
        return True
    if row.duration_unit in (TriggerUnit.ATTACKS, TriggerUnit.STRIKES):
        return True
    if row.amount_per_proc is not None and row.amount_per_proc >= 1.0:
        return True
    return False


def _row_is_direct_damage_for_skill(row: SkillEffect,
                                    rows: Iterable[SkillEffect]) -> bool:
    if row.hero == "Renee" and row.source in (SkillSource.SKILL_2, SkillSource.SKILL_3):
        return False
    if row.hero == "Lynn" and row.source == SkillSource.SKILL_1:
        return False
    if not _row_is_direct_damage(row):
        return False
    rows = tuple(rows)
    if row.attribute != SkillAttribute.DAMAGE_DEALT:
        return True
    if row.damage_category == DamageCategory.SKILLS:
        return True
    paired_damage_taken = any(
        other.attribute == SkillAttribute.DAMAGE_TAKEN
        for other in rows
    )
    amount = abs(_row_amount(row))
    per_proc = abs(row.amount_per_proc) if row.amount_per_proc is not None else amount
    if paired_damage_taken and amount < 1.0 and per_proc < 1.0:
        return False
    return True


def _skill_cadence_rows(skill: SkillDef) -> tuple[SkillEffect, ...]:
    # a SHIELD (SHIELD_SKILLS) has no rows; its cadence is its catalog rows'
    rows = tuple(skill.rows) or tuple(skill.cadence_rows)
    direct = tuple(row for row in rows if _row_is_direct_damage_for_skill(row, rows))
    if direct:
        return direct
    own_cadence = tuple(
        row for row in rows
        if row.frequency is not None and row.trigger_unit != TriggerUnit.RECEIVED
    )
    if own_cadence:
        return own_cadence
    any_cadence = tuple(row for row in rows if row.frequency is not None)
    if any_cadence:
        return any_cadence
    return rows


def _receivers_for(row: SkillEffect, front: TroopType | None = None) -> list[TroopType]:
    if row.receiver == EffectReceiver.TARGET:
        return [front] if front is not None else list(ORDER)
    return [TroopType(row.receiver.value)]


def _skill_frequency(skill: SkillDef) -> float | None:
    values = [r.frequency for r in _skill_cadence_rows(skill) if r.frequency]
    return float(values[0]) if values else None


def _skill_trigger_unit(skill: SkillDef) -> TriggerUnit | None:
    values = [r.trigger_unit for r in _skill_cadence_rows(skill) if r.trigger_unit]
    return values[0] if values else None


def _row_troop(row: SkillEffect) -> TroopType | None:
    if row.receiver == EffectReceiver.TARGET:
        return None
    return TroopType(row.receiver.value)


def _unique_troops(troops: Iterable[TroopType | None]) -> list[TroopType]:
    out = []
    for troop in troops:
        if troop is None or troop in out:
            continue
        out.append(troop)
    return out


@lru_cache(maxsize=1)
def _display_skill_effects() -> dict[tuple[str, str], str]:
    try:
        display = json.loads(SKILL_DISPLAY_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    out = {}
    for hero, record in (display.get("heroes") or {}).items():
        for skill in record.get("skills") or []:
            slot = skill.get("slot")
            effect = skill.get("effect")
            if slot and effect:
                out[(str(hero).casefold(), str(slot))] = str(effect)
    return out


def _normalized_skill_effect_text(skill: SkillDef) -> str:
    text = _display_skill_effects().get((skill.owner.casefold(), skill.slot), "")
    text = text.casefold().replace("'", "").replace("’", "").replace("â€™", "")
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def _text_says_each_troop_can_proc(skill: SkillDef) -> bool:
    text = _normalized_skill_effect_text(skill)
    return bool(
        _ALL_TROOP_ATTACK_RE.search(text)
        or _ALL_TROOPS_HAVE_CHANCE_RE.search(text)
    )


def _direct_trigger_troops(skill: SkillDef) -> list[TroopType]:
    rows = tuple(skill.rows)
    return _unique_troops(
        _row_troop(row)
        for row in rows
        if _row_is_direct_damage_for_skill(row, rows)
    )


def _modifier_trigger_troops(skill: SkillDef) -> list[TroopType | None]:
    if _skill_probability(skill) < 1.0 and _text_says_each_troop_can_proc(skill):
        return list(ORDER)
    if skill.troop is not None:
        return [skill.troop]
    return [None]


def _trigger_candidate_troops(skill: SkillDef) -> list[TroopType | None]:
    direct = _direct_trigger_troops(skill)
    return direct or _modifier_trigger_troops(skill)


def _filter_by_probability(candidates: Iterable[TroopType | None],
                           prob: float,
                           rng: random.Random) -> list[TroopType | None]:
    if prob >= 1.0:
        return list(candidates)
    return [candidate for candidate in candidates if rng.random() < prob]


def _uses_per_attack_probability(skill: SkillDef, prob: float) -> bool:
    if prob >= 1.0:
        return False
    if _direct_trigger_troops(skill):
        return True
    return len(_modifier_trigger_troops(skill)) > 1


def _skill_probability(skill: SkillDef) -> float:
    probs = []
    seen = set()
    for row in _skill_cadence_rows(skill):
        if row.probability is None:
            continue
        prob = _row_probability(row)
        if prob in seen:
            continue
        seen.add(prob)
        probs.append(prob)
    if skill.troop_skill and skill.troop_skill.proc_chance is not None:
        probs.append(float(skill.troop_skill.proc_chance))
    prob = 1.0
    for p in probs:
        prob *= p
    return prob


def _skill_duration(skill: SkillDef) -> int:
    durations = [_row_duration_turns(skill, r) for r in skill.rows]
    return max(durations) if durations else 1


def _row_duration_turns(skill: SkillDef, row: SkillEffect) -> int:
    if skill.owner.casefold() == "lynn" and skill.slot == "skill_3":
        return 4000
    if not row.duration:
        return 1
    if row.duration_unit in (None, TriggerUnit.TURNS):
        return max(int(row.duration), 1)
    return 1


def _row_active_for_effect(effect: _ActiveEffect, row: SkillEffect, turn: int) -> bool:
    if effect.starts_at > turn:
        return False
    if row.duration_unit in (TriggerUnit.ATTACKS, TriggerUnit.STRIKES):
        return False
    if (row.duration_unit == TriggerUnit.RECEIVED
            and not _is_mark_companion_skill(effect.skill)):
        return False
    row_expires = effect.starts_at + _row_duration_turns(effect.skill, row) - 1
    return turn <= min(effect.expires_after, row_expires)


def _slot_from_source(source: SkillSource) -> str:
    return SLOT[source]


def _slug_owner(hero: str, slot: str, role: str, side: str, ordinal: int) -> str:
    return f"{side}:{role}:{hero}:{slot}:{ordinal}"


def _hero_rows(book, hero: str, source: SkillSource,
               context: CombatContext | None = None) -> tuple[SkillEffect, ...]:
    return tuple(
        e for e in book.for_hero(hero)
        if e.source == source and (context is None or e.context in (CombatContext.ALL, context))
    )


def _is_damage_bearing_rows(rows: Iterable[SkillEffect]) -> bool:
    rows = tuple(rows)
    for row in rows:
        if _row_is_direct_damage_for_skill(row, rows):
            return True
    for row in rows:
        if _is_next_attack_dt_row(row):
            return True
    return False


def _backline_targets(owner: str, slot: str) -> tuple[TroopType, ...]:
    key = (owner.casefold(), slot)
    if key == ("cara", "skill_3"):
        return (TroopType.LANCER, TroopType.MARKSMAN)
    return ()


def _hero_skill_start_turn(hero: str, slot: str) -> int:
    """Explicit first-fire overrides. Since 2026-09-30 every turn-cadence skill
    defaults to firing first at turn N (see _make_hero_skill); the entries here
    are kept as documentation of the measured cases (both equal their N)."""
    key = (hero.casefold(), slot)
    if key == ("cara", "skill_3"):
        return 2
    if key == ("ahmose", "skill_1"):
        # first pause after four attacks: fires on turn 5, then every 5
        # (measured 2026-09-29: 673 turns -> 134 fires, 705 -> 141).
        return 5
    return 1


def _skill_pauses_attack(skill: SkillDef) -> bool:
    return skill.owner.casefold() == "ahmose" and skill.slot == "skill_1"


def _skill_allows_self_stacking(skill: SkillDef) -> bool:
    return skill.owner.casefold() == "lynn" and skill.slot == "skill_3"


def _status_key(skill: SkillDef) -> tuple:
    """Identity of the STATUS a timed/chance hero skill puts on its side.

    Copies of the same hero skill (captain + duplicate joiner flags) share ONE
    status: MEASURED 2026-09-29 (Norah_Ahmose ladder) - 1, 2 and 3 Ahmose S1
    copies all give 673 turns, and a Lv2 captain + two Lv1 joiners equals the
    Lv2 captain alone (705), while every copy still logs its own triggers
    (134 each). So the key drops the per-copy ordinal that source_id carries.
    Passive rows are unaffected (they go through _passive_mods per SkillDef
    and DO stack - Nora ladder 281/289/297/306, Wu Ming ladder). Troop and
    T12 skills keep their own source ids.
    """
    if skill.role in ("captain", "joiner"):
        return (skill.side, skill.owner.casefold(), skill.slot)
    return (skill.source_id,)


# =============================================================================
# GUARDRAIL - PER-ATTACK CHANCE SKILLS AFFECT THAT ATTACK ONLY.
# Owner rule (Martin, 2026-10-01): a hero skill worded "all troops' attack has
# an X% chance of ..." (or "grants all troops an X% chance of ...") is ATTACK
# based, not turn based: when it procs it affects THAT ATTACK ONLY. This engine
# already ROLLS such skills per attacking class (_uses_per_attack_probability;
# matches the measured trigger counts), but until 2026-10-01 it turned ANY
# class's proc of a modifier-row skill with no multi-turn duration into ONE
# side-wide status for the whole turn (_add_active_effect -> _build_mods applied
# every row to every receiver): with three classes alive Mia S1 and S2 were live
# on 83-84 % of turns, Flora S1 on 79 %, and Reina S2 (20 % chance to dodge
# NORMAL attacks, stored as Friend Damage Taken -100 % on all three classes, both
# damage channels) made her WHOLE side immune to ALL damage on 46 % of turns.
# Now (PATCH_NOTES.md 2026-10-01):
#   * _is_per_attack_effect(skill) picks these skills out; the catalog sweep in
#     predictor/tests/test_per_attack_effects.py pins the set: Mia S1, Flora S1,
#     Reina S2 (Mia S2 is now stored as direct damage, like Molly S2);
#   * the _ActiveEffect carries the classes that rolled the proc;
#   * _build_mods applies a Friend row only to those classes and turns a Foe
#     Damage-Taken curse into extra damage DEALT by those classes (normal channel
#     only, same size, against the row's receiver) instead of a status on the
#     enemy (_apply_per_attack_row_to_mods);
#   * duplicate copies (several joiners of one hero) still share ONE status per
#     turn - the classes that rolled are UNIONED, so a class's attack is affected
#     once however many copies procced for it (measured rule: copies of a chance
#     skill share one status, Flora ladder 2026-09-30).
# Per-attack skills that STATE a duration (Greg S2, Alonso S2, Rufus S3: "for 2
# turns") are genuine multi-turn statuses and are NOT touched; same-wording
# skills stored as direct-damage rows (Molly S2, Alonso S3, Philly S2, Gregory
# S2) already behave per attack. The dice are unchanged (same rolls, same
# trigger counters, same proc display) - only the SCOPE of the effect moved.
# DO NOT "simplify" this back to a side-wide status.
# 2026-10-18: Mia S1 and Flora S1 left the guardrail's damage-dealt reading:
# they are TARGET CURSES (TARGET_CURSE_SKILLS / _apply_target_curses below) -
# MEASURED to reach the bursts and to cover the struck class for the rest of the
# turn (8A, M06 / M07). Same rolls, same counters; Reina S2 is unchanged.
# =============================================================================
def _is_per_attack_effect(skill: SkillDef) -> bool:
    """True for a hero skill that is rolled PER ATTACKING CLASS and whose effect
    is a modifier with no multi-turn duration: such a proc belongs to THAT
    ATTACK ONLY (see the guardrail above). Troop and T12 skills, passives,
    guaranteed (p = 1) skills, single-roll chance skills ("a 40 % chance of ...
    for all troops"), direct-damage-only skills and any skill whose rows last
    more than one turn are not per-attack effects."""
    if skill.troop_skill is not None or skill.role not in ("captain", "joiner"):
        return False
    if skill.is_passive:
        return False
    prob = _skill_probability(skill)
    if prob >= 1.0:
        return False
    if not _uses_per_attack_probability(skill, prob):
        return False
    if not _skill_has_modifier_rows(skill):
        return False
    return _skill_duration(skill) <= 1


def _effect_procced_classes(skill: SkillDef,
                            trigger_troops: Iterable[TroopType | None]) -> frozenset:
    """The classes a firing carries into its _ActiveEffect: the classes that
    rolled the proc for a per-attack effect, else empty (a side-wide status)."""
    if not _is_per_attack_effect(skill):
        return frozenset()
    return frozenset(t for t in trigger_troops if t is not None)


def _add_active_effect(active_effects: list[_ActiveEffect], effect: _ActiveEffect):
    if effect.skill.troop_skill or _skill_allows_self_stacking(effect.skill):
        active_effects.append(effect)
        return
    key = _status_key(effect.skill)
    if effect.procced_classes:
        # PER-ATTACK effect (guardrail above): a one-turn status scoped to the
        # classes that rolled the proc. Copies of the same hero skill that fire
        # on the SAME turn share the status and UNION their classes; an entry
        # left over from an EARLIER turn is stale (it must never leak its
        # classes into this turn - the generic merge below would, because it
        # treats an abutting window as a refresh) and is replaced.
        for idx, existing in enumerate(active_effects):
            if _status_key(existing.skill) != key:
                continue
            if existing.procced_classes and existing.starts_at == effect.starts_at:
                active_effects[idx] = _ActiveEffect(
                    existing.skill,
                    existing.starts_at,
                    max(existing.expires_after, effect.expires_after),
                    existing.procced_classes | effect.procced_classes,
                )
            else:
                active_effects[idx] = effect
            return
        active_effects.append(effect)
        return
    for idx, existing in enumerate(active_effects):
        if _status_key(existing.skill) != key:
            continue
        if existing.expires_after < effect.starts_at - 1:
            continue
        # A re-fire that overlaps or abuts the live window REFRESHES it: the
        # window is re-anchored on the newest firing so every row's own
        # duration (_row_active_for_effect: starts_at + duration - 1) restarts
        # and the pattern repeats for the whole battle. Keeping the ORIGINAL
        # start (pre-2026-09-28) left every cadence == duration skill dark after
        # its first window while its triggers kept counting (Ursar S2, Vulcanus
        # S3, Rufus S2, Dominic S2, Elif S3, Ahmose S3, Logan S1; 70 timed rows /
        # 26 skills, 73 / 29 with T10+ troops) - found by the Gen-16 QA gate (docs/GEN16_QA_GATE.md
        # MAJOR-1), fixed on Martin's decision 2026-09-28 (PATCH_NOTES.md,
        # ENGINE_HANDOFF_refresh_window.md). Probe: scripts/refresh_window_sweep.py.
        # ASSUMPTION (QA Round 4, N1): a re-fire's window never starts before the
        # live window's start, so max() == the newest window. True for every
        # catalog skill today (the only delayed-start skill, Ahmose S1, fires
        # every 5 turns for 2, so it never re-fires into a live window); a
        # delayed-start skill with cadence <= duration would need effect.starts_at.
        active_effects[idx] = _ActiveEffect(
            effect.skill,
            max(existing.starts_at, effect.starts_at),
            max(existing.expires_after, effect.expires_after),
        )
        return
    active_effects.append(effect)


def _is_mark_companion_skill(skill: SkillDef) -> bool:
    return skill.owner.casefold() == "renee" and skill.slot in ("skill_2", "skill_3")


def _mark_companion_skills(skills: list[SkillDef], marker: SkillDef) -> list[SkillDef]:
    if marker.owner.casefold() != "renee" or marker.slot != "skill_1":
        return []
    return [
        skill for skill in skills
        if skill.side == marker.side
        and skill.owner == marker.owner
        and skill.role == marker.role
        and skill.ordinal == marker.ordinal
        and _is_mark_companion_skill(skill)
    ]


def _effect_start_turn(skill: SkillDef, fired_turn: int) -> int:
    return fired_turn + 1 if _skill_pauses_attack(skill) else fired_turn


def _make_hero_skill(hero: str, source: SkillSource, rows: tuple[SkillEffect, ...],
                     side: str, role: str, troop: TroopType | None,
                     ordinal: int) -> SkillDef:
    slot = _slot_from_source(source)
    targets = _backline_targets(hero, slot)
    is_widget = source == SkillSource.WIDGET
    is_passive = is_widget or _is_static_passive(rows)
    skill = SkillDef(
        owner=hero,
        side=side,
        slot=slot,
        role=role,
        troop=troop,
        rows=rows,
        source_id=_slug_owner(hero, slot, role, side, ordinal),
        ordinal=ordinal,
        is_widget=is_widget,
        is_passive=is_passive,
        deals_damage=_is_damage_bearing_rows(rows),
        is_bypass=bool(targets),
        bypass_targets=targets,
        start_turn=_hero_skill_start_turn(hero, slot),
    )
    # An "every N turns" skill fires first at the END of its first cycle (turn
    # N), then every N: MEASURED on Vulcanus S3 (turns 3, 6, 9 ... - the Type-1
    # law's clock, troop-passives.md) and Ahmose S1 (turns 5, 10, ... - the
    # 2026-09-29 ladder: 673 turns -> 134 fires, which a turn-1 start would
    # make 135). Before 2026-09-30 the default start was turn 1 (Gen-16 QA
    # gate Round 4 N8). Per-strike / per-attack cadences use attack counters
    # and chance skills have no cadence, so neither is touched. Explicit
    # per-hero starts (_hero_skill_start_turn) are kept when later than N.
    freq = _skill_frequency(skill)
    unit = _skill_trigger_unit(skill)
    if freq and freq > 1 and unit in (None, TriggerUnit.TURNS):
        skill.start_turn = max(skill.start_turn, int(freq))
    return skill


def _active_troop_skills(troop: TroopType, tier: float, fc: int) -> list[TroopSkill]:
    active = []
    for skill in active_troop_skills(troop, fc if tier >= 10 else 0):
        if skill.unlock == "T7" and tier < 7:
            continue
        if skill.unlock.startswith("FC") and tier < 10:
            continue
        active.append(skill)
    return active


def _make_troop_skill(skill: TroopSkill, side: str, ordinal: int) -> SkillDef:
    special = skill.special
    is_damage = (
        special in ("bypass_to_marksman", "extra_attack")
        or (skill.attribute == SkillAttribute.DAMAGE_DEALT
            and (skill.proc_amount or 0.0) > 0
            and skill.proc_chance is not None)
    )
    targets = (TroopType.MARKSMAN,) if special == "bypass_to_marksman" else ()
    return SkillDef(
        owner=skill.name,
        side=side,
        slot="troop",
        role="troop_skill",
        troop=skill.troop_type,
        troop_skill=skill,
        source_id=f"{side}:troop:{skill.troop_type.value}:{skill.name}:{ordinal}",
        ordinal=ordinal,
        is_passive=skill.proc_chance is None and special is None,
        deals_damage=is_damage,
        is_bypass=special == "bypass_to_marksman",
        bypass_targets=targets,
        special=special,
    )


def _make_t12_skill(name: str, troop: TroopType, side: str, level: int) -> SkillDef:
    return SkillDef(
        owner=name,
        side=side,
        slot="t12",
        role="t12",
        troop=troop,
        source_id=f"{side}:t12:{name}",
        is_passive=False,
        special=f"t12:{level}",
    )


def skill_defs_from_matchup(construct, params: dict | None = None) -> list[SkillDef]:
    """Build runtime SkillDefs for every active hero, widget, troop, and T12 skill."""
    if construct.attacker_profile is None or construct.defender_profile is None:
        raise ValueError("turn engine requires Construct.attacker_profile/defender_profile")
    book = load_skill_book()
    defs: list[SkillDef] = []
    params = params or {}

    def widgets_in_panel(profile) -> bool:
        if getattr(profile, "panel_is_final", False):
            return True
        if "widgets_in_panel" in params:
            return bool(params["widgets_in_panel"])
        value = getattr(profile, "widgets_in_panel", None)
        if value is not None:
            return bool(value)
        return getattr(profile, "stats_mode", "scouted") == "scouted"

    def add_side(profile, units, side: str, t12_levels):
        battle = (CombatContext.GARRISON
                  if getattr(profile, "role", "rally") == "garrison"
                  else CombatContext.RALLY)
        ordinal = 0
        for cls, hero in (profile.lead_heroes or {}).items():
            if not hero:
                continue
            troop = TROOP_BY_NAME.get(cls)
            hero_ordinal = ordinal
            sources = [SkillSource.SKILL_1, SkillSource.SKILL_2, SkillSource.SKILL_3]
            if not widgets_in_panel(profile):
                sources.append(SkillSource.WIDGET)
            for source in sources:
                rows = _hero_rows(book, hero, source, battle)
                if rows:
                    # A captain's stat skills are NEVER dropped for a final panel:
                    # hero expedition skills are in no panel (GAME_RULES.md s.6g /
                    # s.6t; 2026-10-02 - until then a `panel_is_final` profile
                    # suppressed them on the assumption that the panel already
                    # contained them, which the Health ladder disproved). The
                    # browser's Final Stats panel carries generation stats, gear,
                    # items, pets and widgets, no skill (ENGINE_INTERFACE.md s.7).
                    # SHIELDS (Gatot S2, Elif S3): no stat effect, cadence kept.
                    defs.append(_army_shield(_make_hero_skill(hero, source, rows, side,
                                                              "captain", troop, hero_ordinal)))
            ordinal += 1
        for hero in (profile.joiners or [])[:4]:
            if not hero:
                continue
            # =====================================================================
            # GUARDRAIL - DUPLICATE JOINERS STACK. DO NOT RE-ADD A DEDUP HERE.
            # In WoS, N copies of the same joiner hero fire N Skill-1s that STACK
            # (game-authoritative, confirmed by Martin 2026-07-09). Every slot in
            # profile.joiners[:4] MUST append its own joiner skill-def with its own
            # ordinal, so 4x a hero applies ~4x its effect and the UI shows all 4.
            # A `seen_joiners` dedup was previously added from ONE battle (4x-Nora
            # pvp_t12_report_005, a near-mirror LOSS) and has been REVERTED: it
            # silently zeroed 3 of every 4 duplicate joiners. If report_005 now
            # looks like a win, that is the near-even/coin-flip ranking miss - fix
            # it via the coin-flip path, NEVER by restoring this dedup.
            # See ENGINE_HANDOFF_joiner_stacking.md + test_duplicate_joiners_stack.
            # =====================================================================
            rows = _hero_rows(book, hero, SkillSource.SKILL_1, battle)
            if rows:
                defs.append(_army_shield(_make_hero_skill(hero, SkillSource.SKILL_1, rows,
                                                          side, "joiner", None, ordinal)))
                ordinal += 1
        quality = profile.quality or {}
        for u in units:
            cls = u.troop.value
            q = quality.get(cls)
            fc = int(getattr(q, "fc", 10))
            for ts in _active_troop_skills(u.troop, float(u.tier), fc):
                defs.append(_make_troop_skill(ts, side, ordinal))
                ordinal += 1
        t12_levels = t12_levels or {}
        t12_map = (
            ("indomitable_wall", TroopType.INFANTRY),
            ("meridian_phalanx", TroopType.LANCER),
            ("starfire", TroopType.MARKSMAN),
        )
        for name, troop in t12_map:
            level = int(t12_levels.get(name, 0) or 0)
            if level > 0:
                defs.append(_make_t12_skill(name, troop, side, level))

    add_side(construct.attacker_profile, construct.attacker_units,
             "attacker", params.get("a_t12", construct.engine_params.get("a_t12")))
    add_side(construct.defender_profile, construct.defender_units,
             "defender", params.get("d_t12", construct.engine_params.get("d_t12")))
    return defs


def catalog_classification_report(construct) -> dict:
    defs = skill_defs_from_matchup(construct)
    unclassified = []
    for skill in defs:
        if skill.role in ("troop_skill", "t12"):
            continue
        # a SHIELD (SHIELD_SKILLS) is classified: its rows are its cadence_rows
        if not skill.is_passive and not skill.deals_damage and not (skill.rows or skill.cadence_rows):
            unclassified.append(skill.source_id)
    return {
        "total": len(defs),
        "heroes": sum(1 for s in defs if s.role in ("captain", "joiner")),
        "widgets": sum(1 for s in defs if s.is_widget),
        "troop_skills": sum(1 for s in defs if s.role == "troop_skill"),
        "t12": sum(1 for s in defs if s.role == "t12"),
        "unclassified": unclassified,
    }


def _side_stacks(side: str, a, d):
    return a if side == "attacker" else d


def _enemy_stacks(side: str, a, d):
    return d if side == "attacker" else a


def _stat_multiplier(mods: _Mods, side: str, troop: TroopType, stat: StatType) -> float:
    """The factor one stat is multiplied by on top of the panel: the piles of
    _Mods composed (see the _Mods comment). No fudge: no compression exponent and
    no floor.

        (1 + widget + item) / (1 + item)     special pile; construct already
                                             multiplied (1 + item) into the unit
                                             stat of a raw profile, so the widget
                                             ADDS to the item pool (MEASURED, s.6t)
      x (1 + hero skill increases)           skill pile (MEASURED on Health: two
                                             captains' skills add and multiply the
                                             panel at face value, s.6t)
      x (1 + troop-skill rows)               troop pile (ADOPTED)
      / (1 + enemy cuts + self-penalties)    cut divisor (ADOPTED for hero stat cuts)

    The divisor is >= 1, so the factor can approach but never reach zero: a stat
    cut cannot floor or zero a stat, and nothing is clamped."""
    key = (side, troop, stat)
    item = mods.item_stat.get((side, stat), 0.0)
    special = (1.0 + item + mods.special_stat.get(key, 0.0)) / (1.0 + item)
    return (special
            * (1.0 + mods.skill_stat.get(key, 0.0))
            * (1.0 + mods.troop_stat.get(key, 0.0))
            / (1.0 + mods.cut_stat.get(key, 0.0)))


def _legacy_sum(mods: _Mods, kind: str, side: str, troop: TroopType,
                channel: DamageCategory, target_troop: TroopType | None = None) -> float:
    """The SIGNED additive sum of one channel (kind "dd" or "dt") that the
    non-default "legacy" / "dt_multiplicative" modes of _stack_view read."""
    pre = "skill" if channel == DamageCategory.SKILLS else "normal"
    total = getattr(mods, f"{pre}_{kind}").get((side, troop), 0.0)
    if kind == "dd" and target_troop is not None:
        total += getattr(mods, f"{pre}_dd_target").get((side, troop, target_troop), 0.0)
    return total


def _stack_view(stack: TypeStack, side: str, mods: _Mods,
                channel: DamageCategory = DamageCategory.NORMAL,
                mod_gamma: float = 1.0,
                target_troop: TroopType | None = None,
                modifier_stacking: str = "legacy") -> TypeStack:
    """Stack with skill modifiers applied.

    Stat rows go through ``_stat_multiplier`` (no ``mod_gamma``, no floor).

    ``modifier_stacking`` (TURN_PARAMS, see its comment) governs how the DD/DT
    channels compose: "legacy" keeps the additive-sum-then-``mod_gamma`` form of
    2026-07 (``mod_gamma`` is read ONLY here, by the legacy modes);
    "dt_multiplicative"/"multiplicative" compose a channel as
    (product of the increases) / (1 + sum of the cuts), NO gamma: the increases
    (damage dealt +x, "target takes +x more") multiply (unmeasured, Test C), the
    cuts active on one (side, class) add inside one divisor (DT cuts MEASURED,
    GAME_RULES.md s.6u; DD cuts ADOPTED), and the divisor cannot reach zero.
    """
    astat = dict(stack.astat)
    for stat in (A, D, L, H):
        astat[stat] *= _stat_multiplier(mods, side, stack.troop, stat)
    # DD composes (increases) / (1 + cuts) only in full "multiplicative" mode; DT
    # composes it in EITHER multiplicative mode ("legacy" is additive-sum-then-
    # gamma in both cases, reading the signed sums). See TURN_PARAMS comment.
    if modifier_stacking == "multiplicative":
        dd_total = mods.dd_factor(side, stack.troop, channel, target_troop) * (1.0 + stack.dd) - 1.0
    else:
        dd = _legacy_sum(mods, "dd", side, stack.troop, channel, target_troop)
        dd_total = max(stack.dd + dd, -1.0)
        if mod_gamma != 1.0:
            dd_total = (1.0 + dd_total) ** mod_gamma - 1.0

    if modifier_stacking in ("multiplicative", "dt_multiplicative"):
        dt_total = mods.dt_factor(side, stack.troop, channel) * (1.0 + stack.dt) - 1.0
    else:
        dt = _legacy_sum(mods, "dt", side, stack.troop, channel)
        dt_total = max(stack.dt + dt, -1.0)
        if mod_gamma != 1.0:
            dt_total = (1.0 + dt_total) ** mod_gamma - 1.0

    return replace(
        stack,
        astat=astat,
        dd=dd_total,
        dt=dt_total,
    )


def _target_side_for(row: SkillEffect, skill: SkillDef) -> str:
    if row.side == AffectingSide.FRIEND:
        return skill.side
    return "defender" if skill.side == "attacker" else "attacker"


def _apply_row_to_mods(mods: _Mods, row: SkillEffect, skill: SkillDef,
                       a, d, scale: float = 1.0):
    target_side = _target_side_for(row, skill)
    front = _front(_side_stacks(target_side, a, d))
    front_troop = front.troop if front else None
    amount = _row_amount(row) * scale
    for troop in _receivers_for(row, front_troop):
        if troop is None:
            continue
        if row.attribute in STAT_ATTRS:
            stat = STAT_ATTRS[row.attribute]
            if skill.is_widget:
                # SPECIAL PILE (GAME_RULES s.6t): widget rows ADD to each other
                # (and to buff items, which a panel already carries).
                mods.add_special_stat(target_side, troop, stat, amount)
            elif amount > 0:
                # SKILL PILE (GAME_RULES s.6t): every hero's positive stat
                # increase on a stat ADDS into one pile, timed rows too
                # (while they are up); the pile multiplies the panel.
                mods.add_skill_stat(target_side, troop, stat, amount)
            elif amount < 0:
                # CUT DIVISOR (2026-10-02, owner ruling "never apply fudge
                # factors ever, use deterministic algorithms"): enemy stat cuts
                # and self-penalties (Seigel S2) on one (side, class, stat) ADD
                # inside ONE divisor 1/(1 + sum of cuts), timed rows too (while
                # they are up). ADOPTED, not measured for hero stat cuts: every
                # cut measured so far is a divisor (GAME_RULES s.6u,
                # STAT_PANELS_FORMULA.md). The divisor cannot reach zero, so the
                # old stat floor and the mod_gamma squeeze are gone.
                mods.add_cut_stat(target_side, troop, stat, -amount)
        elif row.attribute == SkillAttribute.DAMAGE_DEALT:
            mods.add_dd(target_side, troop, amount, row.damage_category)
        elif row.attribute == SkillAttribute.DAMAGE_TAKEN:
            mods.add_dt(target_side, troop, amount, row.damage_category)
        elif row.attribute == SkillAttribute.CRIT_RATE:
            mods.add_dd(target_side, troop, amount, row.damage_category)


def _apply_per_attack_row_to_mods(mods: _Mods, row: SkillEffect,
                                  effect: _ActiveEffect, a, d):
    """Apply one row of a PER-ATTACK chance effect (see the guardrail above
    _is_per_attack_effect): the proc belongs to the attacking classes that
    rolled it, not to the whole side.

    * FRIEND rows reach only the receivers that rolled (Reina S2: a class that
      rolled the dodge takes no NORMAL damage this turn, the others do).
    * FOE Damage-Taken rows are a curse on the attack's target (Mia S1 with the
      TARGET receiver, Flora S1 with class receivers). They are NOT put on the
      enemy as a status; each class that rolled instead deals the same extra
      damage against the row's receiver(s) - the attacker-specific
      damage-dealt-versus-target modifier troop skills already use
      (_apply_troop_skill_to_mods), NORMAL channel only because the proc belongs
      to that class's normal attack. A TARGET receiver resolves to the enemy
      front class exactly as _receivers_for does for a status row.
    * Any other FOE row keeps the side-wide behaviour of a status row. NONE
      exists in the catalog today; test_per_attack_effects.py's catalog sweep
      fails loudly if a new one appears so it gets a deliberate scope decision.

    2026-10-18: Mia S1 and Flora S1 no longer reach this function on the army
    path: they are TARGET CURSES (TARGET_CURSE_SKILLS, _apply_target_curses),
    MEASURED to reach the bursts and to cover the struck class for the rest of
    the turn. No catalog row reaches the FOE Damage-Taken branch below any more
    (Mia S1 and Flora S1 are the only per-attack enemy damage-taken rows:
    test_measured_rules_2026_10_18.py sweeps the catalog); the function stays
    for Reina S2 and for lab_engine, which calls it for its non-curse rows.
    """
    skill = effect.skill
    procced = effect.procced_classes
    if row.side == AffectingSide.FRIEND:
        if row.receiver == EffectReceiver.TARGET or TroopType(row.receiver.value) in procced:
            _apply_row_to_mods(mods, row, skill, a, d)
        return
    if row.attribute == SkillAttribute.DAMAGE_TAKEN:
        target_side = _target_side_for(row, skill)
        front = _front(_side_stacks(target_side, a, d))
        amount = _row_amount(row)
        for target_troop in _receivers_for(row, front.troop if front else None):
            for src_troop in ORDER:
                if src_troop in procced:
                    mods.add_dd(skill.side, src_troop, amount, DamageCategory.NORMAL,
                                target_troop=target_troop)
        return
    _apply_row_to_mods(mods, row, skill, a, d)


# =============================================================================
# TARGET CURSES - Mia S1 and Flora S1 (2026-10-18, owner approval "Yes make the
# production changes now"; replaces, for these two skills, the per-attack
# guardrail's "+x on the rolling class's NORMAL attack, bursts untouched").
# Texts: Mia "Grants all troops' attack a 50% chance of cursing the target,
# increasing their damage taken by 10/20/30/40/50 %"; Flora "granting all troops
# a 50% chance of increasing enemies' Damage Taken by 10/20/30/40/50 %".
# * FORM - MEASURED (More_Joiner_Tests M06 / M07, 2026-10-09): the curse reaches
#   the skill bursts and multiplies with the other damage-taken factors (Gwen x
#   Mia is a product).
# * COVERAGE - SUPPORTED (test 8A = B00024 against the standard battle S0 =
#   B00003, 2026-10-17, Mia L3 confirmed on the owner's skill page; GAME_RULES.md
#   s.6v; register row 7): every attacking class rolls p once per turn (the
#   engine's existing per-class rolls, CRN-seeded, unchanged); a class that
#   rolled curses the STRUCK class (Mia: the enemy front; Flora: the enemy
#   classes her rows name) for the REST of the turn - every later hit on it that
#   turn by ANY friendly class (normal attack, extra attacks, troop and hero skill
#   packets / Kills-row bursts credited to those classes) is x (1 + x), ONCE
#   (copies, and several classes that rolled, share one curse per turn). With
#   Infantry attacking before Marksmen the Marksmen's hits are cursed on
#   1 - (1 - p)^2 = 3 turns in 4 (x1.225 at L3), which matched 8A (bursts x1.226,
#   clock x1.242); the own-class reading (x1.15) was REJECTED.
# * ASSUMED: the order of the attacks inside a turn is the engine's class order
#   ORDER (Infantry -> Lancer -> Marksman); GAME_RULES.md s.4 measures the
#   ABSORPTION order only. ADOPTED: Flora S1 by wording (Mia's form and coverage).
#   The size is the catalog row (level 5) like every hero row on this path.
# * A class that does not attack this turn (paused, dead) makes no roll.
# Reference implementation: formula_research/lab_engine/heroes.py
# (TARGET_CURSES, curse_covered, _add_curse, LabMods.curse_factor).
# =============================================================================
TARGET_CURSE_SKILLS = frozenset({("mia", "skill_1"), ("flora", "skill_1")})


def _is_target_curse(skill: SkillDef, row: SkillEffect) -> bool:
    """A row of a TARGET CURSE: the FOE damage-taken increase of a per-attack
    chance skill listed in TARGET_CURSE_SKILLS."""
    return ((skill.owner.casefold(), skill.slot) in TARGET_CURSE_SKILLS
            and row.side == AffectingSide.FOE
            and row.attribute == SkillAttribute.DAMAGE_TAKEN
            and _row_amount(row) > 0.0
            and _is_per_attack_effect(skill))


def _curse_covered(rolled: Iterable[TroopType],
                   attacking: Iterable[TroopType]) -> list[TroopType]:
    """The friendly classes whose hits on the struck class a target curse covers
    this turn: the first class in the attack order (ORDER, among the classes
    that attack this turn) that rolled it, and every attacking class after it."""
    rolled = set(rolled)
    order = [t for t in ORDER if t in set(attacking)]
    for i, troop in enumerate(order):
        if troop in rolled:
            return order[i:]
    return []


def _apply_target_curses(mods: _Mods, active: list[_ActiveEffect], turn: int, a, d,
                         attacking: dict[str, list[TroopType]]) -> None:
    """Put this turn's TARGET CURSES (see the block above) into `mods`: for every
    live per-attack effect of a listed skill, x (1 + x) on the hits of every
    covered class (_curse_covered over the classes that rolled - unioned over
    the copies - and the side's attacking classes) on each struck class (the
    row's receivers; "the target" = the enemy front), on the row's channels.
    Called once per turn after _build_mods, which leaves these rows alone."""
    for effect in active:
        if not effect.procced_classes:
            continue
        if effect.starts_at > turn or effect.expires_after < turn:
            continue
        skill = effect.skill
        covered = _curse_covered(effect.procced_classes, attacking.get(skill.side, ()))
        if not covered:
            continue
        for row in skill.rows:
            if not _row_active_for_effect(effect, row, turn) or not _is_target_curse(skill, row):
                continue
            front = _front(_side_stacks(_target_side_for(row, skill), a, d))
            for target_troop in _receivers_for(row, front.troop if front else None):
                if target_troop is None:
                    continue
                for dealer in covered:
                    mods.add_curse(skill.side, dealer, target_troop, _row_amount(row),
                                   row.damage_category)


def _attacking_classes(stacks: dict[TroopType, TypeStack],
                       paused: set[TroopType]) -> list[TroopType]:
    """The classes of one side that attack this turn, in the attack order: alive
    at the start of the turn and not paused (Ahmose S1)."""
    return [t for t in ORDER
            if stacks.get(t) is not None and stacks[t].n > EPS and t not in paused]


def _apply_troop_skill_to_mods(mods: _Mods, skill: SkillDef, active: list[TroopSkill]):
    ts = skill.troop_skill
    if ts is None or ts.special is not None:
        return
    if ts.proc_chance is not None or ts.requires is not None:
        return
    amount = ts.expected_value(gate_chance_for(ts, active))
    if amount is None:
        return
    side = skill.side
    target = None if ts.against == "All" else TROOP_BY_NAME.get(ts.against)
    targets = list(ORDER) if target is None else [target]
    if ts.attribute in (SkillAttribute.DAMAGE_DEALT, SkillAttribute.ATTACK):
        receivers = [ts.troop_type]
    else:
        receivers = [t for t in targets if t is not None]
    for troop in receivers:
        if ts.attribute in STAT_ATTRS:
            # TROOP PILE: face value, its own factor (ADOPTED, not measured)
            mods.add_troop_stat(side, troop, STAT_ATTRS[ts.attribute], amount)
        elif ts.attribute == SkillAttribute.DAMAGE_DEALT:
            mods.add_dd(side, troop, amount, target_troop=target)
        elif ts.attribute == SkillAttribute.DAMAGE_TAKEN:
            mods.add_dt(side, troop, amount)


def _apply_active_troop_skill_to_mods(mods: _Mods, skill: SkillDef):
    ts = skill.troop_skill
    if ts is None or ts.attribute is None:
        return
    if (ts.proc_chance is not None and ts.requires is None
            and ts.attribute == SkillAttribute.DAMAGE_DEALT):
        return
    amount = ts.proc_amount
    if amount is None:
        return
    side = skill.side
    troop = ts.troop_type
    if ts.attribute in STAT_ATTRS:
        mods.add_troop_stat(side, troop, STAT_ATTRS[ts.attribute], amount)
    elif ts.attribute == SkillAttribute.DAMAGE_TAKEN:
        mods.add_dt(side, troop, amount)
    elif ts.attribute == SkillAttribute.DAMAGE_DEALT:
        target = None if ts.against == "All" else TROOP_BY_NAME.get(ts.against)
        mods.add_dd(side, troop, amount, target_troop=target)


def _troop_dependents(skills: list[SkillDef]) -> dict[tuple[str, TroopType], list[SkillDef]]:
    out: dict[tuple[str, TroopType], list[SkillDef]] = defaultdict(list)
    for skill in skills:
        ts = skill.troop_skill
        if ts and ts.requires:
            out[(skill.side, ts.troop_type)].append(skill)
    return out


def _troop_proc_chance(skill: SkillDef, params: dict) -> float | None:
    ts = skill.troop_skill
    if ts is None:
        return None
    names = []
    if ts.special == "bypass_to_marksman":
        names.extend(("ambush_proc", "ambusher_proc"))
    elif ts.special == "extra_attack":
        names.extend(("volley_proc", "volley"))
    elif ts.special == "damage_offset":
        names.extend(("crystal_shield_proc", "crystal_shield"))
    elif ts.name.startswith("Crystal Lance"):
        names.extend(("crystal_lance_proc", "crystal_lance"))
    elif ts.name.startswith("Crystal Gunpowder"):
        names.extend(("crystal_gunpowder_proc", "crystal_gunpowder"))
    elif ts.name.startswith("Incandescent Field"):
        names.extend(("incandescent_field_proc", "incandescent_field"))
    for name in names:
        if name in params:
            return float(params[name])
    return ts.proc_chance


def _skill_has_modifier_rows(skill: SkillDef) -> bool:
    if skill.troop_skill:
        return not skill.deals_damage or skill.troop_skill.special == "damage_offset"
    rows = tuple(skill.rows)
    return any(not _row_is_direct_damage_for_skill(row, rows) for row in rows)


def _skill_has_dependent_mods(skill: SkillDef,
                              dependents: dict[tuple[str, TroopType], list[SkillDef]]) -> bool:
    ts = skill.troop_skill
    if ts is None:
        return False
    for dependent in dependents.get((skill.side, ts.troop_type), []):
        dts = dependent.troop_skill
        if dts and ts.name.startswith(dts.requires or ""):
            return True
    return False


def _should_track_active_effect(skill: SkillDef,
                                dependents: dict[tuple[str, TroopType], list[SkillDef]]) -> bool:
    return _skill_has_modifier_rows(skill) or _skill_has_dependent_mods(skill, dependents)


def _volley_reroll_candidates(skills: list[SkillDef], volley_skill: SkillDef) -> list[SkillDef]:
    ts = volley_skill.troop_skill
    if ts is None or ts.special != "extra_attack":
        return []
    out = []
    for skill in skills:
        other = skill.troop_skill
        if skill is volley_skill or other is None:
            continue
        if skill.side != volley_skill.side or other.troop_type != ts.troop_type:
            continue
        if other.proc_chance is None or other.special == "extra_attack":
            continue
        if other.attribute == SkillAttribute.DAMAGE_DEALT:
            out.append(skill)
    return out


def _passive_mods(skills: list[SkillDef], a, d) -> _Mods:
    mods = _Mods()
    by_side_troop: dict[tuple[str, TroopType], list[TroopSkill]] = defaultdict(list)
    for skill in skills:
        if skill.troop_skill:
            by_side_troop[(skill.side, skill.troop_skill.troop_type)].append(skill.troop_skill)
    for skill in skills:
        if skill.role == "troop_skill":
            _apply_troop_skill_to_mods(
                mods, skill, by_side_troop.get((skill.side, skill.troop), []))
            continue
        if skill.role == "t12":
            continue
        if skill.is_passive:
            for row in skill.rows:
                # Final Stats panels exclude hero skill effects; passive hero
                # stat rows are battle-time modifiers. Widget stat rows only
                # appear here for legacy/raw profiles where widgets were not
                # already included in the panel.
                _apply_row_to_mods(mods, row, skill, a, d)
    return mods


def _item_pools(p: dict) -> dict[tuple[str, StatType], float]:
    """The own item / pet pool per (side, stat) that construct.build has ALREADY
    multiplied into a RAW ("pools") profile's unit stats (construct.effective_stats),
    taken from the profile-derived engine params a_item_pool / d_item_pool (empty
    for a scouted / final panel, whose panel already nets items and widgets).
    The engine uses it for one thing: the widget row ADDS to this pool instead of
    multiplying it (MEASURED, GAME_RULES.md s.6t) - see _stat_multiplier."""
    out: dict[tuple[str, StatType], float] = {}
    for side, key in (("attacker", "a_item_pool"), ("defender", "d_item_pool")):
        for stat_name, value in (p.get(key) or {}).items():
            out[(side, StatType(stat_name))] = float(value)
    return out


def _skill_is_alive(skill: SkillDef, stacks: dict[TroopType, TypeStack]) -> bool:
    if skill.role in ("captain", "joiner"):
        return any(st.n > EPS for st in stacks.values())
    if skill.troop is None:
        return any(st.n > EPS for st in stacks.values())
    st = stacks.get(skill.troop)
    return st is not None and st.n > EPS


def _trigger_count_for_skill(skill: SkillDef, turn: int,
                             stacks: dict[TroopType, TypeStack],
                             side_attack_events: int,
                             rng: random.Random,
                             params: dict | None = None) -> list[TroopType | None]:
    params = params or {}
    if skill.role == "t12":
        if skill.owner == "starfire":
            return [skill.troop] if (turn - 1) % 5 == 0 else []
        return [skill.troop] if turn == 1 else []
    if skill.is_passive:
        return []
    if _is_mark_companion_skill(skill):
        return []
    if not _skill_is_alive(skill, stacks):
        return []
    ts = skill.troop_skill
    if ts is not None:
        st = stacks.get(ts.troop_type)
        if st is None or st.n <= EPS:
            return []
        prob = _troop_proc_chance(skill, params)
        if prob is not None and rng.random() >= prob:
            return []
        return [ts.troop_type]

    freq = _skill_frequency(skill)
    trigger = _skill_trigger_unit(skill)
    prob = _skill_probability(skill)
    per_attack_prob = _uses_per_attack_probability(skill, prob)
    if not per_attack_prob and rng.random() >= prob:
        return []
    def alive(candidates):
        return [
            troop for troop in candidates
            if troop is None or (stacks.get(troop) is not None and stacks[troop].n > EPS)
        ]
    if freq is None:
        direct = alive(_direct_trigger_troops(skill))
        candidates = direct or alive(_modifier_trigger_troops(skill)) or [skill.troop]
        return _filter_by_probability(candidates, prob, rng) if per_attack_prob else candidates
    n = max(int(freq), 1)
    if trigger == TriggerUnit.TURNS or trigger is None:
        if turn < skill.start_turn or (turn - skill.start_turn) % n != 0:
            return []
        direct = alive(_direct_trigger_troops(skill))
        candidates = direct or alive(_modifier_trigger_troops(skill)) or [skill.troop]
        return _filter_by_probability(candidates, prob, rng) if per_attack_prob else candidates
    if trigger == TriggerUnit.STRIKES:
        fired = []
        for troop in _trigger_candidate_troops(skill):
            st = stacks.get(troop)
            if st is None:
                continue
            if st.n <= EPS:
                continue
            if (st.attacks_made + 1) % n == 0:
                fired.append(troop)
        return _filter_by_probability(fired, prob, rng) if per_attack_prob else fired
    if trigger == TriggerUnit.ATTACKS:
        fired = []
        event_no = side_attack_events
        candidates = _trigger_candidate_troops(skill)
        global_candidate = candidates == [None]
        for troop in ORDER:
            st = stacks.get(troop)
            if st is None or st.n <= EPS:
                continue
            event_no += 1
            if event_no % n != 0:
                continue
            if global_candidate:
                fired.append(None)
                continue
            if candidates and troop not in candidates and _direct_trigger_troops(skill):
                continue
            fired.append(troop if troop in candidates else (skill.troop or troop))
        return _filter_by_probability(fired, prob, rng) if per_attack_prob else fired
    if trigger == TriggerUnit.RECEIVED:
        return [skill.troop] if turn >= skill.start_turn and (turn - skill.start_turn) % n == 0 else []
    return []


def _build_mods(base: _Mods, active: list[_ActiveEffect], turn: int, a, d,
                dependents: dict[tuple[str, TroopType], list[SkillDef]] | None = None) -> _Mods:
    mods = _Mods(
        skill_stat=dict(base.skill_stat),
        special_stat=dict(base.special_stat),
        cut_stat=dict(base.cut_stat),
        troop_stat=dict(base.troop_stat),
        item_stat=dict(base.item_stat),
        normal_dd=dict(base.normal_dd),
        normal_dt=dict(base.normal_dt),
        skill_dd=dict(base.skill_dd),
        skill_dt=dict(base.skill_dt),
        normal_dd_target=dict(base.normal_dd_target),
        skill_dd_target=dict(base.skill_dd_target),
        normal_dd_mult=dict(base.normal_dd_mult),
        normal_dt_mult=dict(base.normal_dt_mult),
        skill_dd_mult=dict(base.skill_dd_mult),
        skill_dt_mult=dict(base.skill_dt_mult),
        normal_dd_target_mult=dict(base.normal_dd_target_mult),
        skill_dd_target_mult=dict(base.skill_dd_target_mult),
        normal_dd_cut=dict(base.normal_dd_cut),
        normal_dt_cut=dict(base.normal_dt_cut),
        skill_dd_cut=dict(base.skill_dd_cut),
        skill_dt_cut=dict(base.skill_dt_cut),
        normal_dd_target_cut=dict(base.normal_dd_target_cut),
        skill_dd_target_cut=dict(base.skill_dd_target_cut),
        normal_curse=dict(base.normal_curse),
        skill_curse=dict(base.skill_curse),
    )
    dependents = dependents or {}
    for effect in active:
        if effect.starts_at > turn or effect.expires_after < turn:
            continue
        if effect.skill.troop_skill:
            _apply_active_troop_skill_to_mods(mods, effect.skill)
            ts = effect.skill.troop_skill
            for dependent in dependents.get((effect.skill.side, ts.troop_type), []):
                dts = dependent.troop_skill
                if dts and ts.name.startswith(dts.requires or ""):
                    _apply_active_troop_skill_to_mods(mods, dependent)
            continue
        rows = tuple(effect.skill.rows)
        for row in rows:
            if not _row_active_for_effect(effect, row, turn):
                continue
            if _row_is_direct_damage_for_skill(row, rows):
                continue
            if effect.procced_classes:
                if _is_target_curse(effect.skill, row):
                    # Mia S1 / Flora S1: a TARGET CURSE, put in by
                    # _apply_target_curses (it needs the turn's attack order)
                    continue
                # per-attack chance effect: scoped to the classes that rolled
                # the proc (guardrail above _is_per_attack_effect)
                _apply_per_attack_row_to_mods(mods, row, effect, a, d)
                continue
            _apply_row_to_mods(mods, row, effect.skill, a, d)
    return mods


def _damage_offsets(active: list[_ActiveEffect], turn: int) -> dict[str, float]:
    offsets: dict[str, float] = defaultdict(float)
    for effect in active:
        if effect.starts_at > turn or effect.expires_after < turn:
            continue
        ts = effect.skill.troop_skill
        if ts and ts.special == "damage_offset" and ts.flat_offset:
            offsets[effect.skill.side] += float(ts.flat_offset)
    return offsets


def _apply_offsets(packets: list[DamagePacket], offset: float) -> list[DamagePacket]:
    if offset <= 0:
        return packets
    out = []
    for pkt in packets:
        out.append(replace(pkt, magnitude=max(0.0, pkt.magnitude - offset)))
    return out


def _damage_for(src: TypeStack, target: TypeStack, own_front: TypeStack | None,
                src_side: str, target_side: str, mods: _Mods, p: dict,
                marks_dd: float,
                channel: DamageCategory = DamageCategory.NORMAL) -> float:
    gamma = float(p.get("mod_gamma", 1.0))      # read by the legacy DD/DT modes only
    modifier_stacking = p.get("modifier_stacking", "legacy")
    if modifier_stacking not in MODIFIER_STACKING_MODES:
        raise ValueError(
            f"modifier_stacking must be one of {MODIFIER_STACKING_MODES}, "
            f"got {modifier_stacking!r}"
        )
    src_v = _stack_view(src, src_side, mods, channel, mod_gamma=gamma,
                        target_troop=target.troop, modifier_stacking=modifier_stacking)
    tgt_v = _stack_view(target, target_side, mods, channel, mod_gamma=gamma,
                        modifier_stacking=modifier_stacking)
    # Firing strength blend between LIVE (n = current count, Lanchester taper)
    # and START (n = starting count, constant casualty rate). fire_blend in
    # [0,1]: 0 = live, 1 = start. Pure start over-fires a nearly-dead stack (a
    # 1-troop stack dealt a full-strength volley -> forced mutual annihilation
    # and a defender-favoring near-mirror bug, Martin's mirror experiments
    # 2026-07-08). A partial blend keeps the ~constant casualty-rate shape the
    # T12 anchors show while letting a dying stack taper in the endgame.
    fire_blend = p.get("fire_blend")
    if fire_blend is None:
        fire_blend = 1.0 if p.get("fire_mode", "live") == "start" else 0.0
    fire_blend = float(fire_blend)
    if fire_blend > 0.0 and src_v.n > EPS:
        n_eff = src_v.n + fire_blend * (src_v.n0 - src_v.n)
        src_v = replace(src_v, n=n_eff)
    own_front_v = src_v if own_front is src else own_front
    # a TARGET CURSE (Mia S1, Flora S1) covering this class's hits on the struck
    # class this turn: x (1 + x) on every hit, normal and skill channel alike
    # (_apply_target_curses); 1.0 without one
    return (base_strike_damage(src_v, tgt_v, p, own_front=own_front_v, marks_dd=marks_dd,
                               tier_power=held_tier_power(src.tier))
            * _tier_step(src.troop, src.tier, target.troop, target.tier)
            * mods.curse_factor(src_side, src.troop, target.troop, channel))


# =============================================================================
# TIERS ABOVE T10 - the T10 base and the MEASURED net step (2026-10-19, owner
# approval to carry the measured steps in production).
# The displayed T11 / T12 base stats over-promise what the troops do in battle
# (x1.19 to x1.36 per tier displayed, x1.17 to x1.18 measured). Above T10:
#   * construct.tier_base gives every class the T10 base of its Fire Crystal
#     level (half tiers above T10 included);
#   * base_strike_damage's tier-power divisor is held at T10 (held_tier_power);
#   * here, every hit is x tier_steps.factor(dealer class, dealer tier, "dealer")
#     and / tier_steps.factor(struck class, struck tier, "victim").
# So the table in wos_sim/tier_steps.py is the ONLY tier effect above T10.
# Sources (tier_steps.STEPS): Infantry dealers MEASURED (1C, B00007-B00009,
# 2026-10-17); Marksman / Lancer dealers (1F B00036-38, 1H B00042-44) and every
# victim step (1G B00039-41, 1E B00033 / B00035, 1D-R B00028-29, 1I B00045-47)
# SUPPORTED on the lab engine's rule C (tier_steps.CONDITION names the two
# settling battles). A half tier (10.5, 11.5) takes the geometric mean of the
# step it sits in. Lab ratios only - never tuned to the 13 real battles.
# The seam: _damage_for is the one function every turn-engine damage packet
# goes through (normal attacks via _base_packets; troop-skill, hero-skill and
# Volley re-roll packets via _skill_packets), so the step reaches all of them,
# against whichever stack the packet strikes (the front, or a bypass target).
# Tiers <= 10: both factors are exactly 1.0 and the held power equals the
# unheld one, so a T10 battle is byte-identical.
# =============================================================================
def _tier_step(src_troop: TroopType, src_tier: float,
               tgt_troop: TroopType, tgt_tier: float) -> float:
    if src_tier <= tier_steps.TABLE_TIER and tgt_tier <= tier_steps.TABLE_TIER:
        return 1.0
    return (tier_steps.factor(src_troop.value, src_tier, "dealer")
            / tier_steps.factor(tgt_troop.value, tgt_tier, "victim"))


def _is_next_attack_dt_row(row: SkillEffect) -> bool:
    return (
        row.side == AffectingSide.FOE
        and row.attribute == SkillAttribute.DAMAGE_TAKEN
        and row.duration_unit in (TriggerUnit.ATTACKS, TriggerUnit.STRIKES,
                                  TriggerUnit.RECEIVED)
        and _row_amount(row) > 0
    )


def _instant_target_dt(skill: SkillDef, rows: tuple[SkillEffect, ...],
                       target_troop: TroopType) -> float:
    bonus = 0.0
    for row in rows:
        if _row_is_direct_damage_for_skill(row, rows):
            continue
        if not _is_next_attack_dt_row(row):
            continue
        if row.receiver != EffectReceiver.TARGET and _row_troop(row) != target_troop:
            continue
        bonus += _row_amount(row)
    return bonus


def _base_packets(side: str, own, enemy, mods: _Mods, p: dict,
                  scale: float, marks_dd: float, target_inf_dt: float,
                  target_enemy_out: float,
                  paused_troops: set[TroopType] | None = None) -> list[DamagePacket]:
    front = _front(enemy)
    if front is None:
        return []
    own_front = _front(own)
    target_side = "defender" if side == "attacker" else "attacker"
    out = []
    paused_troops = paused_troops or set()
    for src in own.values():
        if src.n <= EPS:
            continue
        if src.troop in paused_troops:
            continue
        dmg = _damage_for(src, front, own_front, side, target_side, mods, p, marks_dd,
                          DamageCategory.NORMAL)
        if front.troop == TroopType.INFANTRY:
            dmg *= target_inf_dt
        dmg *= target_enemy_out
        out.append(DamagePacket("auto", side, dmg * scale, source_troop=src.troop))
    return out


def _skill_packets(skill: SkillDef, trigger_troops: list[TroopType | None],
                   own, enemy, mods: _Mods, p: dict, scale: float,
                   marks_dd: float, target_inf_dt: float,
                   target_enemy_out: float) -> list[DamagePacket]:
    if not skill.deals_damage:
        return []
    target_side = "defender" if skill.side == "attacker" else "attacker"
    own_front = _front(own)
    packets: list[DamagePacket] = []

    if skill.troop_skill:
        ts = skill.troop_skill
        src = own.get(ts.troop_type)
        if src is None or src.n <= EPS:
            return []
        targets = skill.bypass_targets if skill.is_bypass else ()
        front = enemy.get(targets[0]) if targets else _front(enemy)
        if front is None or front.n <= EPS:
            return []
        base = _damage_for(src, front, own_front, skill.side, target_side, mods, p,
                           marks_dd, DamageCategory.NORMAL)
        if front.troop == TroopType.INFANTRY:
            base *= target_inf_dt
        base *= target_enemy_out
        amount = 1.0
        if ts.special == "bypass_to_marksman":
            amount = float(p.get("ambush_frac", 1.0))
        elif ts.special == "extra_attack":
            amount = float(ts.proc_amount or 1.0)
        elif ts.proc_amount is not None:
            amount = float(ts.proc_amount)
        packets.append(DamagePacket(
            skill, skill.side, base * amount * scale,
            "backline" if targets else "front", targets, ts.troop_type))
        return packets

    skill_rows = tuple(skill.rows)
    rows = [r for r in skill_rows if _row_is_direct_damage_for_skill(r, skill_rows)]
    dt_damage_rows = [] if rows else [r for r in skill_rows if _is_next_attack_dt_row(r)]
    for troop in trigger_troops or [skill.troop]:
        src_candidates = [own[troop]] if troop in own else [s for s in own.values() if s.n > EPS]
        for row in rows:
            row_receivers = _receivers_for(row)
            for src in src_candidates:
                if src.n <= EPS:
                    continue
                if row.receiver != EffectReceiver.TARGET and src.troop not in row_receivers:
                    continue
                targets = skill.bypass_targets
                if row.specific_target:
                    specific = TROOP_BY_NAME.get(row.specific_target)
                    if specific is not None:
                        targets = (specific,)
                front = enemy.get(targets[0]) if targets else _front(enemy)
                if front is None or front.n <= EPS:
                    continue
                base = _damage_for(src, front, own_front, skill.side, target_side,
                                   mods, p, marks_dd, DamageCategory.SKILLS)
                instant_dt = _instant_target_dt(skill, skill_rows, front.troop)
                if instant_dt:
                    base *= max(0.0, 1.0 + instant_dt)
                if front.troop == TroopType.INFANTRY:
                    base *= target_inf_dt
                base *= target_enemy_out
                amount = _row_amount(row) * float(p.get("K_skill", 1.0))
                if skill.owner.casefold() == "cara" and skill.slot == "skill_3":
                    amount *= float(p.get("cara_burst", 1.0))
                packets.append(DamagePacket(
                    skill, skill.side, base * amount * scale,
                    "backline" if targets else "front", targets, src.troop))
        for row in dt_damage_rows:
            target_troops = _receivers_for(row, _front(enemy).troop if _front(enemy) else None)
            for src in src_candidates:
                if src.n <= EPS:
                    continue
                for target_troop in target_troops:
                    front = enemy.get(target_troop)
                    if front is None or front.n <= EPS:
                        continue
                    base = _damage_for(src, front, own_front, skill.side, target_side,
                                       mods, p, marks_dd, DamageCategory.SKILLS)
                    if front.troop == TroopType.INFANTRY:
                        base *= target_inf_dt
                    base *= target_enemy_out
                    amount = _row_amount(row) * float(p.get("K_skill", 1.0))
                    packets.append(DamagePacket(
                        skill, skill.side, base * amount * scale,
                        "backline", (target_troop,), src.troop))
    return packets


def _apply_packets_full(packets: list[DamagePacket],
                        stacks: dict[TroopType, TypeStack]) -> tuple[dict, dict, dict, dict]:
    casualties = {t: 0.0 for t in stacks}
    kills_by_source: dict[str, float] = defaultdict(float)
    kills_by_troop: dict[TroopType, float] = defaultdict(float)
    # joint (attacker troop class -> victim troop class) kills. The marginals
    # above are exactly this matrix's row sums (attacker) and, on the opposing
    # side, its column sums (victim). Pure instrumentation - see
    # ENGINE_HANDOFF_kill_matrix.md.
    kills_matrix: dict[tuple[TroopType, TroopType], float] = defaultdict(float)
    for pkt in packets:
        order = list(pkt.target_types) if pkt.target_mode == "backline" else list(ORDER)
        remaining = max(0.0, pkt.magnitude)
        for troop in order:
            if remaining <= EPS:
                break
            st = stacks.get(troop)
            if st is None or st.n <= EPS:
                continue
            killed = min(st.n, remaining)
            st.n -= killed
            st.incap += killed
            casualties[troop] = casualties.get(troop, 0.0) + killed
            src_id = pkt.source.source_id if isinstance(pkt.source, SkillDef) else str(pkt.source)
            kills_by_source[src_id] += killed
            src_troop = pkt.source_troop
            if src_troop is None and isinstance(pkt.source, SkillDef):
                src_troop = pkt.source.troop
            if src_troop is not None:
                kills_by_troop[src_troop] += killed
                kills_matrix[(src_troop, troop)] += killed   # (attacker, victim)
            if isinstance(pkt.source, SkillDef):
                pkt.source.kills += killed
            remaining -= killed
    return casualties, dict(kills_by_source), dict(kills_by_troop), dict(kills_matrix)


def apply_packets(packets: list[DamagePacket],
                  stacks: dict[TroopType, TypeStack]) -> tuple[dict, dict]:
    casualties, kills_by_source, _kbt, _kmx = _apply_packets_full(packets, stacks)
    return casualties, kills_by_source


def _assert_conservation(casualties: dict, kills_by_source: dict):
    cas = sum(casualties.values())
    src = sum(kills_by_source.values())
    if abs(cas - src) > max(1e-6, cas * 1e-6):
        raise AssertionError(f"kill conservation failed: casualties={cas} sources={src}")


def _side_t12(params: dict, side: str, turn: int):
    levels = params.get("a_t12") if side == "attacker" else params.get("d_t12")
    return t12_mods(levels, turn)


def _init_passive_triggers(skills: list[SkillDef]):
    for skill in skills:
        if skill.is_passive:
            skill.triggers = 1


#: THE BATTLE CAP (2026-10-18, owner approval "Yes make the production changes
#: now"): the battle stops at the END of turn 1,500 with both sides alive and the
#: DEFENDER is declared the winner. MEASURED: B00007 (1C-1) and B00021 of
#: `wos_sim/data/experiments/Lab tests for the eight open gaps/` (GAME_RULES.md
#: s.6v "The gap tests of 2026-10-17", "Battle cap"; register row 28; the lab
#: engine's CAP_TURNS rule, design L16). A side wiped ON turn 1,500 is not capped.
#: Until 2026-10-18 the engine ran to 4,000 turns and gave a capped battle to the
#: side with more troops left. `max_turns` stays a parameter for tests that
#: truncate a run; whenever the loop ends with both sides alive the defender wins.
CAP_TURNS = 1500


def simulate_turns(a_units, d_units, skills: list[SkillDef], params=None,
                   rng: random.Random | None = None, max_turns: int = CAP_TURNS) -> TurnEngineResult:
    p = dict(BEST_PARAMS)
    p.update(TURN_PARAMS)
    if params:
        p.update(params)
    rng = rng or random.Random(0)
    a, d = _clone_units(a_units), _clone_units(d_units)
    base_mods = _passive_mods(skills, a, d)
    base_mods.item_stat = _item_pools(p)
    dependent_mods = _troop_dependents(skills)
    active_effects: list[_ActiveEffect] = []
    _init_passive_triggers(skills)
    turn_log: list[TurnRecord] = []
    side_attack_events = {"attacker": 0, "defender": 0}

    winner = "mutual"
    t = 0
    for t in range(1, max_turns + 1):
        if _total(a) <= EPS or _total(d) <= EPS:
            break
        start = _snapshot(a, d)
        fired: list[tuple[SkillDef, list[TroopType | None]]] = []
        paused_attacks: dict[str, set[TroopType]] = {
            "attacker": set(),
            "defender": set(),
        }
        for skill in skills:
            own = _side_stacks(skill.side, a, d)
            trigger_troops = _trigger_count_for_skill(
                skill, t, own, side_attack_events[skill.side], rng, p)
            if trigger_troops:
                skill.triggers += len(trigger_troops)
                fired.append((skill, trigger_troops))
                if _skill_pauses_attack(skill):
                    pause_troop = skill.troop or TroopType.INFANTRY
                    paused_attacks[skill.side].add(pause_troop)
                if _should_track_active_effect(skill, dependent_mods):
                    starts_at = _effect_start_turn(skill, t)
                    _add_active_effect(active_effects, _ActiveEffect(
                        skill, starts_at, starts_at + _skill_duration(skill) - 1,
                        _effect_procced_classes(skill, trigger_troops)))
                for companion in _mark_companion_skills(skills, skill):
                    companion.triggers += len(trigger_troops)
                    starts_at = t + 1
                    _add_active_effect(active_effects, _ActiveEffect(
                        companion, starts_at,
                        starts_at + _skill_duration(companion) - 1))

        mods = _build_mods(base_mods, active_effects, t, a, d, dependent_mods)
        # TARGET CURSES (Mia S1, Flora S1): this turn's, over the classes that attack
        _apply_target_curses(mods, active_effects, t, a, d, {
            "attacker": _attacking_classes(a, paused_attacks["attacker"]),
            "defender": _attacking_classes(d, paused_attacks["defender"]),
        })
        a_md, a_idt, a_eo = _side_t12(p, "attacker", t)
        d_md, d_idt, d_eo = _side_t12(p, "defender", t)
        rate = float(p.get("rate", 1.0))
        # role-free (2026-10-18): both sides at the same scale, no def_k (TURN_PARAMS)
        atk_scale = rate
        def_scale = rate
        def_ed = float(p.get("def_ed", 1.0))
        d_fire_count = sum(st.n for st in d.values() if st.n > EPS)
        if def_ed != 1.0 and d_fire_count > 0:
            def_scale *= d_fire_count ** (def_ed - 1.0)
        # target-abundance (controlled farm-ladder E-11: per-turn R ~
        # N_enemy^0.571): each side's output also scales with the RECEIVER's
        # live count, normalized at 1M so `rate` keeps its magnitude. This is
        # the anti-snowball term - the anchors show near-CONSTANT absolute
        # mutual casualty rates to the end (A1 ~109k/t vs ~117k/t for 16
        # turns), not Lanchester taper. enemy_ab=0 restores the legacy form.
        enemy_ab = float(p.get("enemy_ab", 0.0))
        if enemy_ab != 0.0:
            a_fire_count = sum(st.n for st in a.values() if st.n > EPS)
            if d_fire_count > 0:
                atk_scale *= (d_fire_count / 1e6) ** enemy_ab
            if a_fire_count > 0:
                def_scale *= (a_fire_count / 1e6) ** enemy_ab

        a_packets = _base_packets(
            "attacker", a, d, mods, p, atk_scale, a_md, d_idt, d_eo,
            paused_attacks["attacker"])
        d_packets = _base_packets(
            "defender", d, a, mods, p, def_scale, d_md, a_idt, a_eo,
            paused_attacks["defender"])
        extra_attack_events: dict[tuple[str, TroopType], int] = defaultdict(int)
        for skill, trigger_troops in fired:
            own = _side_stacks(skill.side, a, d)
            enemy = _enemy_stacks(skill.side, a, d)
            scale = atk_scale if skill.side == "attacker" else def_scale
            marks_dd = a_md if skill.side == "attacker" else d_md
            target_inf_dt = d_idt if skill.side == "attacker" else a_idt
            target_enemy_out = d_eo if skill.side == "attacker" else a_eo
            packets = _skill_packets(skill, trigger_troops, own, enemy, mods, p,
                                     scale, marks_dd, target_inf_dt, target_enemy_out)
            if skill.side == "attacker":
                a_packets.extend(packets)
            else:
                d_packets.extend(packets)
            ts = skill.troop_skill
            if ts and ts.special == "extra_attack":
                extra_attack_events[(skill.side, ts.troop_type)] += len(trigger_troops)
                for candidate in _volley_reroll_candidates(skills, skill):
                    second_triggers = _trigger_count_for_skill(
                        candidate, t, own, side_attack_events[skill.side], rng, p)
                    if not second_triggers:
                        continue
                    candidate.triggers += len(second_triggers)
                    if _should_track_active_effect(candidate, dependent_mods):
                        starts_at = _effect_start_turn(candidate, t)
                        _add_active_effect(
                            active_effects,
                            _ActiveEffect(
                                candidate, starts_at,
                                starts_at + _skill_duration(candidate) - 1))
                    second_packets = _skill_packets(
                        candidate, second_triggers, own, enemy, mods, p, scale,
                        marks_dd, target_inf_dt, target_enemy_out)
                    if candidate.side == "attacker":
                        a_packets.extend(second_packets)
                    else:
                        d_packets.extend(second_packets)

        offsets = _damage_offsets(active_effects, t)
        a_packets = _apply_offsets(a_packets, offsets.get("defender", 0.0))
        d_packets = _apply_offsets(d_packets, offsets.get("attacker", 0.0))
        cas_d, kills_a, kills_a_troop, kmx_a = _apply_packets_full(a_packets, d)
        cas_a, kills_d, kills_d_troop, kmx_d = _apply_packets_full(d_packets, a)
        _assert_conservation(cas_d, kills_a)
        _assert_conservation(cas_a, kills_d)
        turn_attack_events = {"attacker": {}, "defender": {}}
        for side, stacks in (("attacker", a), ("defender", d)):
            for st in stacks.values():
                if start[side].get(st.troop, 0.0) > EPS:
                    if st.troop in paused_attacks[side]:
                        events = 0
                    else:
                        events = 1 + extra_attack_events.get((side, st.troop), 0)
                    st.attacks_made += events
                    side_attack_events[side] += events
                    turn_attack_events[side][st.troop] = events
        turn_procs, seen_proc = [], set()
        for sk, _ in fired:
            if not _is_proc_display(sk):
                continue
            key = (sk.side, sk.owner, sk.slot)
            if key in seen_proc:
                continue
            seen_proc.add(key)
            kill_map = kills_a if sk.side == "attacker" else kills_d
            turn_procs.append({"name": sk.owner, "troop": _troop_name(sk.troop),
                               "slot": sk.slot, "role": sk.role, "side": sk.side,
                               "kills": kill_map.get(sk.source_id, 0.0)})
        turn_log.append(TurnRecord(
            t, start, {"attacker": cas_a, "defender": cas_d},
            {"attacker": kills_a, "defender": kills_d},
            turn_attack_events, turn_procs,
            {"attacker": kills_a_troop, "defender": kills_d_troop},
            {"attacker": kmx_a, "defender": kmx_d}))
        aa, da = _total(a) > EPS, _total(d) > EPS
        if not aa or not da:
            winner = "mutual" if not aa and not da else "D" if not aa else "A"
            break
    else:
        # the cap (CAP_TURNS): both sides alive at the end of the last turn ->
        # the DEFENDER wins (MEASURED, B00007 / B00021)
        winner = "D"

    if _total(a) > EPS and _total(d) <= EPS:
        winner = "A"
    elif _total(d) > EPS and _total(a) <= EPS:
        winner = "D"
    elif _total(a) <= EPS and _total(d) <= EPS:
        winner = "mutual"

    return TurnEngineResult(
        winner=winner,
        turns=t,
        a_survivors={troop: st.n for troop, st in a.items()},
        d_survivors={troop: st.n for troop, st in d.items()},
        a_incap={troop: st.incap for troop, st in a.items()},
        d_incap={troop: st.incap for troop, st in d.items()},
        skill_telemetry=skill_telemetry(skills),
        turn_log=turn_log,
    )


def _troop_name(troop: TroopType | None):
    return troop.value if troop is not None else None


def _is_proc_display(skill: SkillDef) -> bool:
    """A skill worth showing as a per-turn proc icon: chance-based OR periodic
    (turn-based cadence). Excludes passives/statics and one-time turn-1 effects
    (T12 wall/phalanx) that 'always proc at the beginning'. Starfire (every-5) is
    the one T12 that counts."""
    if skill.is_passive:
        return False
    if skill.role == "t12":
        return skill.owner == "starfire"
    if _skill_probability(skill) < 1.0:                 # chance-based (Ambusher, Crystal Lance, hero procs)
        return True
    freq = _skill_frequency(skill)
    return bool(freq and freq > 1)                      # fires every N>1 events -> turn-based cadence


def skill_telemetry(skills: list[SkillDef]) -> dict:
    out = {
        "attacker": {"heroes": [], "troop_skills": []},
        "defender": {"heroes": [], "troop_skills": []},
    }
    hero_rows: dict[tuple[str, str, str, int], dict] = {}
    for skill in skills:
        side = skill.side
        if skill.role in ("troop_skill", "t12"):
            out[side]["troop_skills"].append({
                "name": skill.owner,
                "troop": _troop_name(skill.troop),
                "slot": skill.slot,
                "triggers": skill.triggers,
                "kills": skill.kills,
                "is_passive": skill.is_passive,
            })
            continue
        key = (side, skill.owner, skill.role, skill.ordinal)
        row = hero_rows.get(key)
        if row is None:
            row = {
                "hero": skill.owner,
                "role": skill.role,
                "troop": _troop_name(skill.troop),
                "skills": [],
            }
            hero_rows[key] = row
            out[side]["heroes"].append(row)
        row["skills"].append({
            "slot": skill.slot,
            "triggers": skill.triggers,
            "kills": skill.kills,
        })
    return out


def run_construct(construct, rng: random.Random, params=None) -> TurnEngineResult:
    merged = dict(construct.engine_params)
    if params:
        merged.update(params)
    skills = skill_defs_from_matchup(construct, merged)
    return simulate_turns(construct.attacker_units, construct.defender_units,
                          skills, params=merged, rng=rng)


def _fresh_skill_defs(templates: list[SkillDef]) -> list[SkillDef]:
    """Clone active skill definitions for one run while sharing immutable rows.

    ``SkillDef`` runtime state is only trigger/kill counters; rows and catalog
    objects are immutable. Building the active skill list requires workbook
    catalog lookups, so the batch path builds templates once and resets clones
    per simulation.
    """
    return [replace(skill, triggers=0, kills=0.0) for skill in templates]


_TL_CLASSES = (TroopType.INFANTRY, TroopType.LANCER, TroopType.MARKSMAN)


def _compact_timeline(turn_log) -> list:
    """Per turn compact timeline for the app.

    Tuple fields:
      0-1: attacker/defender alive by class after the turn
      2-3: attacker/defender casualties suffered, total
      4-5: attacker/defender casualties suffered by class
      6-7: attacker/defender kills dealt by source class
      8-9: attacker/defender kill matrix [attacker_class][victim_class] (3x3)
    """
    out = []
    for tr in turn_log:
        sa = tr.start_counts.get("attacker") or {}
        sd = tr.start_counts.get("defender") or {}
        ca = tr.casualties.get("attacker") or {}
        cd = tr.casualties.get("defender") or {}
        ka = tr.kills_by_troop.get("attacker") or {}
        kd = tr.kills_by_troop.get("defender") or {}
        ma = tr.kills_matrix.get("attacker") or {}
        md = tr.kills_matrix.get("defender") or {}
        a_alive = tuple(sa.get(t, 0.0) - ca.get(t, 0.0) for t in _TL_CLASSES)
        d_alive = tuple(sd.get(t, 0.0) - cd.get(t, 0.0) for t in _TL_CLASSES)
        a_lost = tuple(ca.get(t, 0.0) for t in _TL_CLASSES)
        d_lost = tuple(cd.get(t, 0.0) for t in _TL_CLASSES)
        a_dealt = tuple(ka.get(t, 0.0) for t in _TL_CLASSES)
        d_dealt = tuple(kd.get(t, 0.0) for t in _TL_CLASSES)
        # rows = attacker class, cols = victim class, fixed _TL_CLASSES order
        a_kmx = tuple(tuple(ma.get((atk, vic), 0.0) for vic in _TL_CLASSES) for atk in _TL_CLASSES)
        d_kmx = tuple(tuple(md.get((atk, vic), 0.0) for vic in _TL_CLASSES) for atk in _TL_CLASSES)
        out.append((a_alive, d_alive, sum(ca.values()), sum(cd.values()),
                    a_lost, d_lost, a_dealt, d_dealt, a_kmx, d_kmx))
    return out


def run_batch_construct(construct, *, n: int = 10_000, seed: int = 0,
                        params=None) -> list:
    from wos_sim.predictor.kernel import RunRecord, _fill, _run_rng, _starts

    merged = dict(construct.engine_params)
    if params:
        merged.update(params)
    skill_templates = skill_defs_from_matchup(construct, merged)
    a_start = _starts(construct.attacker_units)
    d_start = _starts(construct.defender_units)
    records = []
    for i in range(n):
        res = simulate_turns(
            construct.attacker_units,
            construct.defender_units,
            _fresh_skill_defs(skill_templates),
            params=merged,
            rng=_run_rng(seed, i),
        )
        records.append(RunRecord(
            res.winner, res.turns, a_start, d_start,
            _fill(res.a_incap, a_start), _fill(res.d_incap, d_start),
            res.skill_telemetry, _compact_timeline(res.turn_log)))
    return records
