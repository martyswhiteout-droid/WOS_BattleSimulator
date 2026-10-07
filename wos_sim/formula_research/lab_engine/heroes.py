"""Stage 8R / R2 -- every hero through the measured channels (design v2.1 sections 4.7, 4.8, 4.11; brief R2).

NOT WIRED into the app and not on the router's path: the engine reads a side's `kit["hero_channels"]` (a
`SideSpec`) only when an adapter is asked for channels (`adapters.battle_from_corpus(row, channels=True)`,
`battle_from_matchup(m, channels=True)`).  Every existing path is unchanged.

SKILL DEFINITIONS are the army engine's, not re-encoded here (`wos_sim.pvp_turn_engine`, the per-attack and
timed-skill machinery of a73a517 / 6a1a208):
  * the catalog rows of the hero book and the battle-context filter          `_hero_rows`
  * the SkillDef: passive / damage-bearing / cadence / first fire at N       `_make_hero_skill`
  * the triggers: turn cadences, own-class strike counters, side attack
    events, received hits, chance rolls (per attack or per turn)             `_trigger_count_for_skill`
  * the status rules: copies of a timed / chance skill share ONE status, a
    re-fire refreshes the window, a per-attack chance effect belongs to the
    classes that rolled it                                                   `_status_key`, `_add_active_effect`,
                                                                             `_effect_procced_classes`
  * the channel accounting (piles, divisors, products, negation, "the
    target" = the struck front class)                                        `_Mods`, `_apply_row_to_mods`,
                                                                             `_apply_per_attack_row_to_mods`,
                                                                             `_stat_multiplier`, `dd_factor`,
                                                                             `dt_factor`, `_cut_split`
  * which rows are damage packets and which are "next attack" curses          `_row_is_direct_damage_for_skill`,
                                                                             `_is_next_attack_dt_row`
What this module adds is only what the lab law needs and the army engine does not carry:
  * SKILL LEVELS.  The catalog rows are level 5.  A row's level-L value is read from the hero's own skill
    text (`data/skill_display/hero_skills.json`, the ladder "a/b/c/d/e %" whose last value is the row's
    level-5 value): value = ladder[L-1].  The SkillDef itself is built from the level-5 rows, so the army
    engine's classification (packet or modifier, cadence) never changes with the level; only the value
    applied does.  A level the profile does not record is level 5, flagged ASSUMED.
  * MEASURED first triggers the army engine does not use: Ahmose S1 first fires on turn 4 (counter
    floor((t+1)/5), stage6_lab_kits.SKILLS; the army engine starts it at 5), its window is the trigger turn
    and the next (PRESUMED, the lab kit's reading).
  * MEASURED proc streams (STAGE7A_REPORT.md s.4.2) where they differ from the army's reading.
  * the law's damage packets: skill % x that stack's LAW damage on its fire events, NO K_skill (ASSUMED
    until lab test T4).  Packets pool like the attack (the stack's pooled clock); also ASSUMED (T4).
  * a status shared by copies at different levels carries the HIGHEST level among the copies that fired --
    ADOPTED: an L2 Ahmose captain with two L1 joiners = the L2 captain alone (705 turns) fits it and "the
    captain's level wins" alike (deciding test: an L1 captain with an L2 joiner).  That copies share ONE status
    is MEASURED for Ahmose S1 and Flora S1 only (SHARED_STATUS_MEASURED), ADOPTED for every other skill.
  * provenance: every channel application with its status (`channel_status`), the MISENCODED rows.

FROZEN KITS stay where the channel code would change an answer (see `FROZEN_CAPTAINS`): Gatot (the measured
cells were solved on Gatot-led instruments and absorb its kit; its shield mechanism is unknown), Vulcanus
(no Vulcanus level is recorded, so the channels take level 5 against the folds' level 1; at level 1 they give 19
of the frozen kit's 20, and four catalog rows disagree with the measured mechanics: VULCANUS_CATALOG_DISCREPANCIES).  Seo-yoon and
the lab kits (Eleonora, Patrick, Ahmose) go through this module: the channel code gives their frozen
answers exactly (test_lab_engine_r2.py), and adds the rows the frozen kits leave out.
"""
from __future__ import annotations

import math
import random
import re
from dataclasses import dataclass, field, fields, replace

from wos_sim import pvp_turn_engine as pte
from wos_sim.formula_research import stage6_lab_kits as lab
from wos_sim.loader import load_skill_book
from wos_sim.models import (AffectingSide, CombatContext, DamageCategory, EffectReceiver, SkillAttribute,
                            SkillSource, StatType, TriggerUnit, TroopType)

SIDE = {"att": "attacker", "def": "defender"}
OTHER = {"attacker": "defender", "defender": "attacker"}
CLS = {"Infantry": TroopType.INFANTRY, "Lancer": TroopType.LANCER, "Marksman": TroopType.MARKSMAN}
CLS_NAME = {v: k for k, v in CLS.items()}
EFF_STAT = {"A": StatType.ATTACK, "D": StatType.DEFENSE, "L": StatType.LETHALITY, "H": StatType.HEALTH}
SOURCES = {1: SkillSource.SKILL_1, 2: SkillSource.SKILL_2, 3: SkillSource.SKILL_3}
MAX_CAPTAINS = 3          # one captain per class slot (game rule)
MAX_JOINERS = 4           # joiners: skill 1 only, at most four (game rule; army engine profile.joiners[:4])
DEFAULT_LEVEL = 5         # the catalog's own level (its rows are level 5): ASSUMED when the profile records none

#: catalog rows that encode a different mechanic than the game text -- QA 2026-10-02 (PATCH_NOTES.md, GAME_RULES.md
#: s.6t "proxy rows"; owner decision 2026-10-02: they stay at face value).  Carried as coded, labelled MISENCODED.
MISENCODED = {
    ("gatot", "skill_2"): "a SHIELD (protection = Attack x 6/12/18/24/30 % each time the Infantry attacks, 1 turn) "
                          "coded as Infantry Defense +30 %",
    ("elif", "skill_3"): "a SHIELD (protection = Attack x 6/12/18/24/30 % when the Infantry attacks, 1 turn) coded "
                         "as Infantry Defense +30 % (vs Infantry)",
    ("lloyd", "skill_2"): "a proxy row (QA 2026-10-02): Lancer Attack +150 % every 3 turns (x2.5 at level 5)",
    ("sonya", "skill_2"): "a damage bonus coded as Lancer Attack +100 %",
    ("rufus", "skill_2"): "a damage bonus coded as Attack",
    ("cara", "skill_2"): "a damage bonus coded as Attack",
}
#: of those, the shields: NO absorb is applied (the damage-to-HP conversion of a shield is unmeasured); the engine
#: applies the catalog's proxy row exactly as coded and labels it
SHIELDS = {("gatot", "skill_2"), ("elif", "skill_3")}

#: STAGE7A_REPORT.md s.4.2 (pooled exact-binomial verdicts on the real reports): the MEASURED roll stream
MEASURED_STREAMS = {
    ("lloyd", "skill_3"): "per_turn",
    ("gisela", "skill_2"): "per_turn",
    ("gisela", "skill_3"): "per_turn",
    ("gregory", "skill_2"): "per_attack_event",
    ("rufus", "skill_3"): "per_attack_event",
}

#: eval-R2 condition 1 -- the only skills on which "copies of a timed / chance skill share ONE status" was MEASURED
SHARED_STATUS_MEASURED = {
    ("ahmose", "skill_1"): "Norah_Ahmose ladder A01-A06 (1, 2, 3 copies: 673 / 673 / 673)",
    ("flora", "skill_1"): "Flora ladder G-series 2026-09-30 (52 / 44 / 41 / 39 turns: one shared status)",
}

#: the rows a channel reading was CONSTRUCTED on (eval-R2 condition 3): not evidence for that reading
CONSTRUCTION_ROWS = {
    "passive copies stack (each adds its row at face value)": ("N03_", "N04_"),
}

#: eval-R2 condition 2 -- the catalog's Vulcanus rows against the MEASURED mechanics (inputs to R4 / R5, not changed)
VULCANUS_CATALOG_DISCREPANCIES = (
    "S2 fires on own-class strikes 5, 10, 15 ((attacks_made + 1) % 5); measured: every 6th attack",
    "S2 counter kept per class stack; measured: per unit, summed",
    "S2 carries an extra 'next attack' target damage-taken row (+5 % at L1) that the measured +20 % fold lacks",
    "S3 Defense cut lasts 3 turns; the 2026-10-01 True Strike finding: 1 turn in 3 (the frozen fold shares this one: "
    "open for both)",
)

#: captains whose FROZEN kit stays (the channel code would change an answer), with the reason
FROZEN_CAPTAINS = {
    "gatot": "frozen kit: the measured cells were solved on Gatot-led instruments (K(Inf->Inf) is the Lab-Rat "
             "Gatot mirror battery; Royal Legion is absorbed in the cells) and the Gatot shield mechanism is "
             "unknown (budget off, naive lower-bound clock + monotonicity guard)",
    "vulcanus": "frozen kit: the corpus records no Vulcanus level (all null), so the channels take level 5 (S1 20 %, "
                "S2 +100 %, S3 60 %) while the frozen folds are level 1; at level 1 the channels reproduce 19 of the "
                "frozen kit's 20 (the one loss is a Gatot-guard abstain).  Kept until the four catalog discrepancies "
                "against the measured mechanics (VULCANUS_CATALOG_DISCREPANCIES) are settled in R4 / R5",
}


#: the words of the four battle stats and the two damage channels (models.SkillAttribute): a skill whose text
#: names none of them has no battle effect (training, healing, gathering ...)
_BATTLE_WORDS = ("attack", "defense", "lethality", "health", "damage")


def norm(name) -> str:
    return "".join(ch for ch in str(name).lower() if ch.isalnum())


# =========================================================================== levels from the skill text
_LADDER_RE = re.compile(r"(\d+(?:\.\d+)?)\s*%?\s*/\s*(\d+(?:\.\d+)?)\s*%?\s*/\s*(\d+(?:\.\d+)?)\s*%?\s*/\s*"
                        r"(\d+(?:\.\d+)?)\s*%?\s*/\s*(\d+(?:\.\d+)?)\s*%")
_ATTR_WORDS = {SkillAttribute.ATTACK: ("attack",), SkillAttribute.DEFENSE: ("defense",),
               SkillAttribute.LETHALITY: ("lethality",), SkillAttribute.HEALTH: ("health",),
               SkillAttribute.DAMAGE_DEALT: ("damage dealt", "damage"), SkillAttribute.DAMAGE_TAKEN: ("damage taken",),
               SkillAttribute.CRIT_RATE: ("crit",)}
#: text windows of the ladder parser (characters, not physics): a chance ladder is followed by "chance" within
#: the look-ahead; the attribute a ladder belongs to is named within the look-behind ("... damage taken by a/b/...")
_LOOK_AHEAD, _LOOK_BEHIND = 12, 60
_PERCENT = 100.0


def ladders(hero: str, slot: str) -> list:
    """[(values (5 fractions), the text before the ladder, is_chance)] parsed from the hero's skill text."""
    text = pte._display_skill_effects().get((hero.casefold(), slot), "")
    out = []
    for m in _LADDER_RE.finditer(text):
        vals = tuple(float(g) / _PERCENT for g in m.groups())
        after = text[m.end():m.end() + _LOOK_AHEAD].lower()
        out.append((vals, text[max(0, m.start() - _LOOK_BEHIND):m.start()].lower(),
                    after.strip().startswith("chance")))
    return out


def _match_ladder(value: float, attr, lads: list, chance: bool):
    """(ladder values | None, note): the ladder whose level-5 entry is |value| (amount or probability)."""
    target = abs(value)
    cands = [l for l in lads if l[2] == chance and abs(l[0][4] - target) < lab.EPS]
    if not cands:
        return None, None
    distinct = {l[0] for l in cands}
    if len(distinct) == 1:
        return cands[0][0], None
    for word in _ATTR_WORDS.get(attr, ()):
        named = {l[0] for l in cands if word in l[1]}
        if len(named) == 1:
            return next(iter(named)), None
    return cands[0][0], "ambiguous ladder (several ladders end at this value): the first in the text used"


def level_row(hero: str, slot: str, row, level: int):
    """(the row at `level`, note | None).  Level 5 (or no ladder for the value) returns the row unchanged."""
    lads = ladders(hero, slot)
    note = None
    if level == DEFAULT_LEVEL:
        return row, None
    base = row.amount_per_proc if row.amount_per_proc is not None else row.amount
    vals, why = _match_ladder(base, row.attribute, lads, chance=False)
    new_row = row
    if vals is None:
        if lads:
            note = (f"level {level} not resolved for this row (no ladder in the skill text ends at "
                    f"{abs(base):g}): the level-5 catalog value is used")
    else:
        v = math.copysign(vals[level - 1], base)
        new_row = replace(row, amount_per_proc=v) if row.amount_per_proc is not None else replace(row, amount=v)
        note = why
    return new_row, note


def level_probability(hero: str, slot: str, prob, level: int):
    """The proc chance at `level` (a "a/b/c/d/e % chance" ladder), or the catalog's when the chance is fixed."""
    if prob is None or prob >= 1.0 or level == DEFAULT_LEVEL:
        return prob
    vals, _ = _match_ladder(prob, None, ladders(hero, slot), chance=True)
    return prob if vals is None else vals[level - 1]


# =========================================================================== the spec (plain data)
@dataclass(frozen=True)
class HeroEntry:
    hero: str                       # the catalog's name
    role: str                       # "captain" | "joiner"
    cls: str | None = None          # a captain's class slot (lead_heroes key); None for a joiner
    levels: tuple = (None, None, None)
    slots: tuple = (1, 2, 3)        # the skills present (a joiner: (1,))


@dataclass(frozen=True)
class SideSpec:
    """A side's heroes for the channel code.  `role` gives the battle context of the rows (rally / garrison);
    `widgets_in_panel` (a final panel carries the widgets) keeps the widget rows out, as the army engine does;
    `only_lab_kit_rows` keeps only the rows the frozen lab kits model (the identity test); `pause` applies the
    Ahmose S1 attack pause (game text)."""
    role: str = "rally"
    entries: tuple = ()
    widgets_in_panel: bool = True
    only_lab_kit_rows: bool = False
    pause: bool = True
    seoyoon_via_channels: bool = True


def _lab_kit_row(hero_n: str, slot_no: int, row) -> bool:
    """True for a row the frozen stage6_lab_kits kit models (the identity test's restriction)."""
    sk = lab.SKILLS.get((hero_n, slot_no))
    if sk is None:
        return False
    if row.receiver.value not in sk.classes:
        return False
    if sk.kind == "health":
        return row.attribute == SkillAttribute.HEALTH and row.side == AffectingSide.FRIEND
    return (row.attribute == SkillAttribute.DAMAGE_TAKEN and row.side == AffectingSide.FRIEND
            and pte._row_amount(row) < 0)


# =========================================================================== channel statuses
def channel_of(skill, row, level_row_=None) -> tuple:
    """(channel name, status) of one row as the engine applies it (design 4.7 table).  `level_row_` is the row
    at the skill's level (the value applied; the measured range of a cut is judged on it)."""
    rows = tuple(skill.rows)
    key = (skill.owner.casefold(), skill.slot)
    if key in MISENCODED:
        return (f"{'shield proxy row' if key in SHIELDS else 'proxy row'}: {MISENCODED[key]} -- applied as coded"
                + ("; no absorb (damage-to-HP conversion unmeasured)" if key in SHIELDS else ""), "MISENCODED")
    if pte._row_is_direct_damage_for_skill(row, rows):
        return ("damage skill packet: skill % x the stack's law damage on its fire events, no K_skill", "ASSUMED")
    amount = pte._row_amount(level_row_ if level_row_ is not None else row)
    if amount <= -1.0:
        return ("negation (row at -100 % or below): the channel is x0", "STRUCTURAL")
    timed = not skill.is_passive
    if row.attribute in pte.STAT_ATTRS:
        if skill.is_widget:
            return ("widget: special pile (adds to items, its own factor on the panel)", "MEASURED")
        if amount > 0:
            measured = (row.attribute == SkillAttribute.HEALTH and skill.role == "captain" and not timed)
            return ("stat increase: one pile per (side, class, stat), face value, multiplying the panel",
                    "MEASURED" if measured else "ADOPTED")
        return ("stat cut / self-penalty: one divisor 1/(1 + sum)", "ADOPTED")
    if row.attribute == SkillAttribute.DAMAGE_TAKEN:
        if amount < 0:
            return ("damage-taken cut: one pooled divisor per (side, class, channel), per-turn schedule",
                    "MEASURED" if -amount <= lab.SKILLS[("ahmose", 1)].ladder[2] + lab.EPS else "ADOPTED")
        return ("damage-taken increase ('takes more'): product", "ADOPTED")
    if row.attribute in (SkillAttribute.DAMAGE_DEALT, SkillAttribute.CRIT_RATE):
        if amount < 0:
            return ("damage-dealt cut: its own pooled divisor", "ADOPTED")
        return ("damage increase: product", "ADOPTED")
    return ("unclassified row", "ASSUMED")                                     # pragma: no cover


# =========================================================================== runtime
@dataclass
class _Built:
    skill: object                   # pvp_turn_engine.SkillDef (level-5 rows: the army engine's definition)
    level: int
    level_rows: dict = field(default_factory=dict)      # id(level-5 row) -> the row at `level`


def _hero_n(hero: str) -> str:
    return norm(hero)


class Channels:
    """The hero channels of ONE battle (both sides).  Built per simulate call: nothing is shared between runs.

    `att_classes` / `def_classes`: {class name: starting count} of each side (the shadow stacks the army
    engine's trigger and status functions read)."""

    def __init__(self, specs: dict, att_classes: dict, def_classes: dict, prov, seed: int = 0):
        self.prov = prov
        self.rng = random.Random(seed)
        self.book = load_skill_book()
        self.shadow = {"attacker": self._shadow(att_classes), "defender": self._shadow(def_classes)}
        self.side_events = {"attacker": 0, "defender": 0}
        self.built: list = []
        self.by_id: dict = {}
        self.pause_on: dict = {}
        self.active: list = []
        self.fired: list = []
        self.paused = {"attacker": set(), "defender": set()}
        self.turn = 0
        self.triggers: dict = {}            # (side, role, hero, slot) -> fire events (a report's "Triggered" count)
        self.extra_rows = None              # R4: callable(mods, turn) adding the T12 rows (troops.TroopLayer.inject)
        for name in ("att", "def"):
            spec = specs.get(name)
            if spec is not None:
                self._build_side(SIDE[name], spec)
        self.base = self._passive_mods()
        self.mods = self.base
        self._rules_static()

    # ------------------------------------------------------------------ build
    @staticmethod
    def _shadow(classes: dict) -> dict:
        return {CLS[c]: pte.TypeStack(troop=CLS[c], tier=1.0, n=float(n), n0=float(n), astat={}, base_atk=0.0)
                for c, n in classes.items() if n > 0}

    def _build_side(self, side: str, spec: SideSpec):
        context = CombatContext.GARRISON if spec.role == "garrison" else CombatContext.RALLY
        captains = [e for e in spec.entries if e.role == "captain"]
        joiners = [e for e in spec.entries if e.role == "joiner"]
        for e in captains[MAX_CAPTAINS:]:
            self.prov.flag(f"{side}: captain {e.hero} beyond {MAX_CAPTAINS} captains (one per class slot): ignored")
        for e in joiners[MAX_JOINERS:]:
            self.prov.flag(f"{side}: joiner {e.hero} beyond {MAX_JOINERS} joiners: ignored")
        self.prov.rule("roles: a captain fires skills 1-3 (+ widget when not in the panel), a joiner skill 1 only, "
                       f"at most {MAX_JOINERS} joiners", "DERIVED", "game rules; pvp_turn_engine."
                       "skill_defs_from_matchup (profile.joiners[:4])")
        ordinal = 0
        for e in captains[:MAX_CAPTAINS] + joiners[:MAX_JOINERS]:
            troop = CLS.get(e.cls) if e.role == "captain" else None
            sources = [SOURCES[s] for s in (e.slots if e.role == "captain" else (1,)) if s in SOURCES]
            if e.role == "captain" and not spec.widgets_in_panel:
                sources.append(SkillSource.WIDGET)
            for source in sources:
                self._build_skill(side, spec, e, source, context, troop, ordinal)
            ordinal += 1

    def _build_skill(self, side, spec, e, source, context, troop, ordinal):
        slot = pte._slot_from_source(source)
        hero_n = _hero_n(e.hero)
        slot_no = {"skill_1": 1, "skill_2": 2, "skill_3": 3}.get(slot)
        rows = pte._hero_rows(self.book, e.hero, source, context)
        if spec.only_lab_kit_rows:
            rows = tuple(r for r in rows if slot_no and _lab_kit_row(hero_n, slot_no, r))
            if not rows:
                return
        who = f"{side} {e.role} {e.hero} {slot}"
        if not rows:
            text = pte._display_skill_effects().get((e.hero.casefold(), slot), "").lower()
            if any(w in text for w in _BATTLE_WORDS) and not spec.only_lab_kit_rows:
                # a battle skill the hero book lacks (e.g. Patrick S2 'increasing Attack'): a catalog gap
                self.prov.rule(f"{who}: no catalog row for a battle skill (the hero book has none for this "
                               "skill and context)", "UNMODELLED", "wos_sim/loader.load_skill_book")
            elif not spec.only_lab_kit_rows:
                self.prov.flag(f"{who}: no catalog row (the skill text names no battle stat: nothing to apply)")
            return
        if source == SkillSource.WIDGET:
            level = DEFAULT_LEVEL
        else:
            idx = 0 if e.role == "joiner" else slot_no - 1
            level = e.levels[idx] if idx < len(e.levels) else None
            if level is None:
                level = DEFAULT_LEVEL
                self.prov.rule(f"{who}: level not recorded, level {DEFAULT_LEVEL} used (the catalog's rows)",
                               "ASSUMED", "brief R2: SideProfile.hero_levels, default level 5 flagged")
        prob_rows = tuple(replace(r, probability=level_probability(e.hero, slot, r.probability, level))
                          if r.probability is not None else r for r in rows)
        skill = pte._make_hero_skill(e.hero, source, prob_rows, side, e.role, troop, ordinal)
        built = _Built(skill, level)
        for r in skill.rows:
            lr, note = level_row(e.hero, slot, r, level) if source != SkillSource.WIDGET else (r, None)
            built.level_rows[id(r)] = lr
            if note:
                self.prov.rule(f"{who} L{level}: {note}", "ASSUMED", "data/skill_display/hero_skills.json")
        if hero_n == "ahmose" and slot == "skill_1":
            first = lab.SKILLS[("ahmose", 1)].first
            skill.start_turn = first
            self.prov.rule(f"{who}: first trigger turn {first}, then every {lab.SKILLS[('ahmose', 1)].period} "
                           "(counter floor((t+1)/5))", "MEASURED", "AV01-AV03, Norah_Ahmose ladder "
                           "(stage6_lab_kits.SKILLS; the army engine starts it at 5)")
            self.prov.rule(f"{who}: the cut window is the trigger turn and the next", "PRESUMED",
                           "stage6_lab_kits docstring (cannot be told from 'the two turns after')")
            if spec.pause:
                self.pause_on[id(skill)] = True
                self.prov.rule(f"{who}: the Infantry attack pauses on the trigger turn", "ADOPTED",
                               "game text ('pauses the attack once every four times'); which turn: not measured")
        self.built.append(built)
        self.by_id[id(skill)] = built
        for r in skill.rows:
            lr = built.level_rows[id(r)]
            name, status = channel_of(skill, r, lr)
            self.prov.rule(f"{who} L{level}: {r.side.value} {r.receiver.value} {r.attribute.value} "
                           f"{pte._row_amount(lr):+g} -> {name}", status,
                           "pvp_turn_engine catalog row; design 4.7 channel table")

    def _rules_static(self):
        timed = [b for b in self.built if not b.skill.is_passive]
        if timed:
            first_n = [b for b in timed if (pte._skill_frequency(b.skill) or 0) > 1
                       and pte._skill_trigger_unit(b.skill) in (None, TriggerUnit.TURNS)
                       and not (_hero_n(b.skill.owner) == "ahmose" and b.skill.slot == "skill_1")]
            if first_n:
                self.prov.rule("turn cadence: first fire at turn N, then every N", "ADOPTED",
                               "pvp_turn_engine._make_hero_skill (MEASURED for Vulcanus S3 at 3 and Ahmose S1; "
                               "adopted for the others)")
            self.prov.rule("a re-fire refreshes the window", "ADOPTED", "pvp_turn_engine._add_active_effect "
                           "(GEN16 QA MAJOR-1 fix, 2026-09-28)")
            # eval-R2 condition 1: MEASURED only for the two skills a ladder measured it on; ADOPTED otherwise
            copies: dict = {}
            for b in timed:
                copies.setdefault(pte._status_key(b.skill), []).append(b)
            for key, group in sorted(copies.items(), key=lambda kv: str(kv[0])):
                if len(group) < 2:
                    continue
                side, owner, slot = key if len(key) == 3 else (group[0].skill.side, group[0].skill.owner, "")
                measured = (owner, slot) in SHARED_STATUS_MEASURED
                self.prov.rule(f"{side} {owner} {slot}: its {len(group)} copies share ONE status",
                               "MEASURED" if measured else "ADOPTED",
                               SHARED_STATUS_MEASURED.get((owner, slot),
                                                          "generalised from Ahmose S1 and Flora S1 (not measured "
                                                          "for this skill)"))
                if len({b.level for b in group}) > 1:
                    self.prov.rule(f"{side} {owner} {slot}: the shared status carries the highest level that fired",
                                   "ADOPTED", "L2 captain + 2 x L1 joiners = the L2 captain alone (705) fits 'highest "
                                   "level' and 'the captain's level' alike; deciding test: an L1 captain with an "
                                   "L2 joiner")
        passive_copies: dict = {}
        for b in self.built:
            if b.skill.is_passive and not b.skill.is_widget:
                passive_copies.setdefault((b.skill.side, b.skill.owner.casefold(), b.skill.slot), []).append(b)
        for (side, owner, slot), group in sorted(passive_copies.items()):
            if len(group) > 1:
                self.prov.rule(f"{side} {owner} {slot}: its {len(group)} passive copies stack (each adds its row at "
                               "face value)", "ADOPTED", "read off the Norah ladder N03 / N04 (2026-09-29: ~2.75 % per "
                               "copy against 3 % nominal, add vs multiply unresolved) -- those rows are CONSTRUCTION")
        for b in self.built:
            key = (b.skill.owner.casefold(), b.skill.slot)
            if pte._skill_probability(b.skill) < 1.0:
                stream = MEASURED_STREAMS.get(key)
                if stream:
                    self.prov.rule(f"{b.skill.side} {b.skill.owner} {b.skill.slot}: chance rolled {stream.replace('_', ' ')}"
                                   ", CRN-seeded", "MEASURED", "STAGE7A_REPORT.md s.4.2")
                else:
                    per_attack = pte._uses_per_attack_probability(b.skill, pte._skill_probability(b.skill))
                    self.prov.rule(f"{b.skill.side} {b.skill.owner} {b.skill.slot}: chance rolled "
                                   f"{'per attacking class' if per_attack else 'once per turn'} (the army "
                                   "engine's reading), CRN-seeded", "ADOPTED",
                                   "pvp_turn_engine._uses_per_attack_probability; no measured stream")
            if any(r.receiver == EffectReceiver.TARGET for r in b.skill.rows):
                self.prov.rule(f"{b.skill.side} {b.skill.owner} {b.skill.slot}: 'the target' rows act on the "
                               "struck (front) class only", "ADOPTED", "owner rule 2026-07-25 (design 4.7)")
            if b.skill.deals_damage:
                self.prov.rule("damage packets pool like the attack (the stack's pooled clock)", "ASSUMED",
                               "design 4.11: T4 with an N > 1 rung")

    def _passive_mods(self):
        mods = pte._Mods()
        a, d = self.shadow["attacker"], self.shadow["defender"]
        for b in self.built:
            if b.skill.is_passive:
                for row in b.skill.rows:
                    pte._apply_row_to_mods(mods, b.level_rows[id(row)], b.skill, a, d)
        return mods

    # ------------------------------------------------------------------ setup fold
    def static_multiplier(self, side: str, cls: str, letter: str) -> float:
        """The factor the PASSIVE rows put on one stat of (side, class): folded into the effective stats at
        set-up (exactly as the lab kits' Health pile, `stage6_lab_kits.apply_health_pile`)."""
        return pte._stat_multiplier(self.base, SIDE[side], CLS[cls], EFF_STAT[letter])

    # ------------------------------------------------------------------ the turn
    def begin_turn(self, turn: int, live: dict):
        """`live` = {"att": {class: live count}, "def": {...}} at the start of `turn`."""
        self.turn = turn
        for name, classes in live.items():
            for troop, st in self.shadow[SIDE[name]].items():
                st.n = float(classes.get(CLS_NAME[troop], 0))
        self.fired = []
        self.paused = {"attacker": set(), "defender": set()}
        for b in self.built:
            sk = b.skill
            troops = self._triggers(sk, turn)
            if not troops:
                continue
            self.fired.append((sk, troops))
            tk = (sk.side, sk.role, sk.owner, sk.slot)
            self.triggers[tk] = self.triggers.get(tk, 0) + len(troops)
            if self.pause_on.get(id(sk)) and pte._skill_pauses_attack(sk):
                self.paused[sk.side].add(sk.troop or TroopType.INFANTRY)
            if pte._should_track_active_effect(sk, {}):
                self._add_effect(pte._ActiveEffect(sk, turn, turn + pte._skill_duration(sk) - 1,
                                                   pte._effect_procced_classes(sk, troops)))
        self.mods = self._build_mods(turn)

    def _triggers(self, skill, turn):
        own = self.shadow[skill.side]
        stream = MEASURED_STREAMS.get((skill.owner.casefold(), skill.slot))
        if (stream and not skill.is_passive and pte._skill_frequency(skill) is None
                and pte._skill_is_alive(skill, own)):
            prob = pte._skill_probability(skill)
            alive = [t for t in pte.ORDER if own.get(t) is not None and own[t].n > pte.EPS]
            if stream == "per_turn":
                if self.rng.random() >= prob:
                    return []
                cands = ([t for t in pte._direct_trigger_troops(skill) if t in alive]
                         or [t for t in pte._modifier_trigger_troops(skill) if t is None or t in alive]
                         or [skill.troop])
                return cands
            return [t for t in alive if self.rng.random() < prob]      # one roll per own attack event
        return pte._trigger_count_for_skill(skill, turn, own, self.side_events[skill.side], self.rng, {})

    def _level(self, skill) -> int:
        b = self.by_id.get(id(skill))
        return b.level if b else DEFAULT_LEVEL

    def _add_effect(self, effect):
        """pvp_turn_engine._add_active_effect, with ONE change: when copies of a skill at different levels share
        the status, the status carries the HIGHEST level among them (the army engine keeps the newest copy)."""
        sk = effect.skill
        if effect.procced_classes or sk.troop_skill or pte._skill_allows_self_stacking(sk):
            pte._add_active_effect(self.active, effect)
            return
        key = pte._status_key(sk)
        for idx, ex in enumerate(self.active):
            if pte._status_key(ex.skill) != key or ex.expires_after < effect.starts_at - 1:
                continue
            keep = ex.skill if self._level(ex.skill) > self._level(sk) else sk
            self.active[idx] = pte._ActiveEffect(keep, max(ex.starts_at, effect.starts_at),
                                                 max(ex.expires_after, effect.expires_after))
            return
        self.active.append(effect)

    def _build_mods(self, turn):
        base = self.base
        mods = pte._Mods(**{f.name: dict(getattr(base, f.name)) for f in fields(pte._Mods)})
        a, d = self.shadow["attacker"], self.shadow["defender"]
        for effect in self.active:
            if effect.starts_at > turn or effect.expires_after < turn:
                continue
            rows = tuple(effect.skill.rows)
            lv = self.by_id[id(effect.skill)].level_rows
            for row in rows:
                if not pte._row_active_for_effect(effect, row, turn):
                    continue
                if pte._row_is_direct_damage_for_skill(row, rows):
                    continue
                if effect.procced_classes:
                    pte._apply_per_attack_row_to_mods(mods, lv[id(row)], effect, a, d)
                else:
                    pte._apply_row_to_mods(mods, lv[id(row)], effect.skill, a, d)
        if self.extra_rows is not None:
            self.extra_rows(mods, turn)                 # R4: the T12 rows, pooled with the hero rows
        return mods

    def end_turn(self, alive_at_start: dict, extra: dict | None = None):
        """Attack counters: every class alive at the start of the turn and not paused made one attack; R4: plus
        the troop layer's extra attack events {(side name, class): n} (Volley's second event)."""
        for name, classes in alive_at_start.items():
            side = SIDE[name]
            for troop, st in self.shadow[side].items():
                if classes.get(CLS_NAME[troop], 0) > 0:
                    ev = 0 if troop in self.paused[side] else 1
                    if ev and extra:
                        ev += extra.get((name, CLS_NAME[troop]), 0)
                    st.attacks_made += ev
                    self.side_events[side] += ev

    def dt_cut(self, side: str, cls: str) -> float:
        """R4: the NORMAL channel's damage-taken CUT sum of (side, class) this turn (the one divisor's sum), so a
        hit's own cut (Body of Light while Crystal Shield fires) pools with it."""
        return self.mods.normal_dt_cut.get((SIDE[side], CLS[cls]), 0.0)

    # ------------------------------------------------------------------ what the turn loop reads
    def is_paused(self, side: str, cls: str) -> bool:
        return CLS[cls] in self.paused[SIDE[side]]

    def factor(self, side: str, d_cls: str, t_cls: str, channel: DamageCategory = DamageCategory.NORMAL) -> float:
        """The multiplier on dealer class d_cls's law damage (side `side`) onto t_cls this turn: the timed stat
        rows relative to the passive ones already folded into the effective stats (A x L of the dealer over
        D x H of the target), times the damage-dealt and damage-taken channels."""
        m, b = self.mods, self.base
        xs, ys = SIDE[side], OTHER[SIDE[side]]
        td, tt = CLS[d_cls], CLS[t_cls]

        def r(s, troop, stat):
            return pte._stat_multiplier(m, s, troop, stat) / pte._stat_multiplier(b, s, troop, stat)
        f = (r(xs, td, StatType.ATTACK) * r(xs, td, StatType.LETHALITY)) / (
            r(ys, tt, StatType.DEFENSE) * r(ys, tt, StatType.HEALTH))
        return f * (m.dd_factor(xs, td, channel, tt) * m.dt_factor(ys, tt, channel))

    def packets(self, side: str):
        """[(source class, amount, target class | None, next-attack rows, skill)] fired by `side` this turn: the
        army engine's packet rows (`_skill_packets`), amounts at the skill's level, NO K_skill."""
        xs = SIDE[side]
        own = self.shadow[xs]
        out = []
        for sk, troops in self.fired:
            if sk.side != xs or not sk.deals_damage:
                continue
            lv = self.by_id[id(sk)].level_rows
            skill_rows = tuple(sk.rows)
            rows = [r for r in skill_rows if pte._row_is_direct_damage_for_skill(r, skill_rows)]
            dt_rows = [] if rows else [r for r in skill_rows if pte._is_next_attack_dt_row(r)]
            nxt = [lv[id(r)] for r in skill_rows if not pte._row_is_direct_damage_for_skill(r, skill_rows)
                   and pte._is_next_attack_dt_row(r)]
            for troop in troops or [sk.troop]:
                srcs = ([troop] if troop is not None and own.get(troop) is not None
                        else [t for t, st in own.items() if st.n > pte.EPS])
                for row in rows:
                    receivers = pte._receivers_for(row)
                    for src in srcs:
                        if own.get(src) is None or own[src].n <= pte.EPS:
                            continue
                        if row.receiver != EffectReceiver.TARGET and src not in receivers:
                            continue
                        targets = sk.bypass_targets
                        if row.specific_target:
                            spec_t = pte.TROOP_BY_NAME.get(row.specific_target)
                            if spec_t is not None:
                                targets = (spec_t,)
                        tcls = CLS_NAME[targets[0]] if targets else None
                        out.append((CLS_NAME[src], pte._row_amount(lv[id(row)]), tcls, nxt, sk))
                for row in dt_rows:
                    for src in srcs:
                        if own.get(src) is None or own[src].n <= pte.EPS:
                            continue
                        out.append((CLS_NAME[src], pte._row_amount(lv[id(row)]),
                                    None if row.receiver == EffectReceiver.TARGET else row.receiver.value, [], sk))
        return out

    @staticmethod
    def instant_dt(next_rows, t_cls: str) -> float:
        """pvp_turn_engine._instant_target_dt on the level rows: the 'next attack' curse on the struck class."""
        bonus = 0.0
        for row in next_rows:
            if row.receiver != EffectReceiver.TARGET and pte._row_troop(row) != CLS[t_cls]:
                continue
            bonus += pte._row_amount(row)
        return bonus


# =========================================================================== spec builders
_SLOT_ANY = re.compile(r"skill\s*([123])", re.I)


def _level_or_none(v):
    return v if isinstance(v, int) and not isinstance(v, bool) and 1 <= v <= 5 else None


def side_spec_from_corpus(side_row: dict, role: str, frozen: set, seoyoon_via_channels: bool = True,
                          **opts) -> tuple:
    """(SideSpec | None, notes) from a corpus side's recorded heroes: captains with the skills the report
    lists and their levels (1-5; another number is a hero level, not a skill level), joiners with their skill-1
    level.  Captains in `frozen` (normalized names whose frozen kit models them) are left to the kit."""
    from wos_sim import lab_gate
    notes = []
    cap: dict = {}
    joiners = []
    for h in side_row.get("heroes") or []:
        slot = str(h.get("slot") or "")
        try:
            name = lab_gate.catalog_hero(h.get("hero"))
        except lab_gate.NotExpressible as e:
            notes.append(str(e))
            continue
        m = _SLOT_ANY.search(slot)
        if not m:
            notes.append(f"{name}: slot {slot!r} names no skill")
            continue
        lvl = _level_or_none(h.get("level"))
        if "joiner" in slot.lower():
            joiners.append(HeroEntry(name, "joiner", None, (lvl, None, None), (1,)))
            continue
        c = cap.setdefault(name, {"levels": [None, None, None], "slots": []})
        c["levels"][int(m.group(1)) - 1] = lvl
        c["slots"].append(int(m.group(1)))
    deployed = [c["cls"] for c in side_row.get("classes") or []]
    entries = []
    names = list(cap)
    leads = _slots_for(names, deployed)
    for name in names:
        n = norm(name)
        if n in frozen or (n == "seoyoon" and not seoyoon_via_channels):
            continue
        entries.append(HeroEntry(name, "captain", leads.get(name), tuple(cap[name]["levels"]),
                                 tuple(sorted(set(cap[name]["slots"])))))
    entries += joiners
    if not entries:
        return None, notes
    return SideSpec(role=role, entries=tuple(entries), seoyoon_via_channels=seoyoon_via_channels, **opts), notes


def _slots_for(names: list, deployed: list) -> dict:
    """{hero: class slot}: lab_gate._hero_slots' rule (own class when deployed; else, on a one-class side, the
    deployed class's slot; else its own class), without raising."""
    from wos_sim import lab_gate
    leads: dict = {}
    for name in names:
        natural = lab_gate._hero_troop(name)
        if natural in deployed and natural not in leads.values():
            leads[name] = natural
    for name in names:
        if name in leads:
            continue
        natural = lab_gate._hero_troop(name)
        if len(deployed) == 1 and deployed[0] not in leads.values():
            leads[name] = deployed[0]
        else:
            leads[name] = natural
    return leads


def side_spec_from_profile(side, frozen: set, seoyoon_via_channels: bool = True, **opts) -> SideSpec | None:
    """SideSpec from an app SideProfile: lead_heroes (class slot -> hero), hero_levels, joiners (no level field:
    level 5, flagged), widgets in the panel when the panel is final (as the army engine reads it)."""
    from wos_sim import lab_gate
    levels = {}
    for name, lv in (getattr(side, "hero_levels", None) or {}).items():
        t = lab.norm_level_tuple(lv)
        if t is not None:
            levels[norm(name)] = t
    entries = []
    for cls, hero in (side.lead_heroes or {}).items():
        if not hero:
            continue
        try:
            name = lab_gate.catalog_hero(hero)
        except lab_gate.NotExpressible:
            name = hero
        n = norm(name)
        if n in frozen or (n == "seoyoon" and not seoyoon_via_channels):
            continue
        entries.append(HeroEntry(name, "captain", cls, levels.get(n, (None, None, None))))
    for hero in side.joiners or []:
        if hero:
            try:
                name = lab_gate.catalog_hero(hero)
            except lab_gate.NotExpressible:
                name = hero
            entries.append(HeroEntry(name, "joiner", None, (None, None, None), (1,)))
    if not entries:
        return None
    widgets = bool(getattr(side, "panel_is_final", False)) or getattr(side, "stats_mode", "scouted") == "scouted"
    return SideSpec(role=getattr(side, "role", "rally"), entries=tuple(entries), widgets_in_panel=widgets,
                    seoyoon_via_channels=seoyoon_via_channels, **opts)
