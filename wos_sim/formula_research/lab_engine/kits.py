"""Stage 8R / R0 -- hero kits for the turn loop: REUSED from the frozen law, never re-implemented.

  * hero FOLDS (Seo-yoon S1; Vulcanus S1 / S2 / S3; Royal Legion absorbed in the cells):
        stage5_composition._hero_folds  (stage 6.7, the seam's own fold function)
  * the Gatot kit (copy / state detection, budget absorb with linear volley pooling, hero-led S-curve,
    inert state = plain law):  stage5_composition._gatot_resolve / _gatot_gate_rate, which read the
    frozen stage6_tables.json `gatot_kit` + `hero_state` blocks (stage6_gatot / stage6_hero_state)
  * the lab kits (Eleonora, Patrick, Ahmose: Health pile, damage-taken divisor on a per-turn schedule):
        stage6_lab_kits.build_kit / apply_health_pile / DamageTakenSchedule

FOLD MODES -- the closed-form law folds Vulcanus as AVERAGES (S2 x31/30, S3 /0.88 from turn 1, own-MM
x(1+0.12/3)).  A turn loop can also apply the same frozen mechanics on their own turns; where the two can
differ the engine BRANCHES and reports (the R0 brief: "order of events inside a turn, a cut window"):
  average   (DEFAULT) the stage-6.7 seam folds, constant every turn, S-curve evaluated at the folded rate
            -- exactly what stage5_composition.predict_battle computes.
  cadence   the same mechanics turn by turn: S2 +20 % on turns 6, 12, 18 ...; S3 Defense shred from turn 3
            on (3-turn windows refreshed every 3 turns); S3 own-Marksman +12 % on turns 3, 6, 9 ...;
            the S-curve evaluated at the rate WITHOUT the Vulcanus folds (as stage6_gatot solved it).
  h6_model  the stage6_gatot hero-led-singles model (validator section H6): S-curve at the clean rate,
            S2 on turns 6, 12, ... (g_time), S3 as pool x 0.88 from turn 1, no own-Marksman window.
"""
from __future__ import annotations

import math
import re

from wos_sim.formula_research import stage5_composition as comp
from wos_sim.formula_research import stage6_lab_kits as lab

FOLD_MODES = ("average", "cadence", "h6_model")

#: Vulcanus cadences, run-stage SKILL.md "Confirmed mechanics" (frozen): S2 fires every 6th attack of each
#: unit for +20 %; S3 fires on turns 3, 6, 9, ... (True Strike L1 = 12 % / 12 %).  stage5_composition's
#: averaged folds are exactly these divided out -- asserted below so the two can never drift apart.
VULC_S2_PERIOD = 6
VULC_S2_BONUS = 0.2
VULC_S3_PERIOD = 3
VULC_S3_BONUS = 1.0 - comp.VULC_S3_DEF_SHRED
assert abs((1.0 + VULC_S2_BONUS / VULC_S2_PERIOD) - comp.VULC_S2_DMG) < 1e-12
assert abs((1.0 + VULC_S3_BONUS / VULC_S3_PERIOD) - comp.VULC_S3_OWN_MM_ATK) < 1e-12

#: heroes a frozen kit models (normalized: lower-case alphanumerics)
FOLD_HEROES = {"gatot", "vulcanus", "seoyoon"}
MODELLED_HEROES = FOLD_HEROES | set(lab.LAB_HEROES)


def norm(name) -> str:
    return "".join(ch for ch in str(name).lower() if ch.isalnum())


# =========================================================================== fold plans
class FoldPlan:
    """The offense multipliers of ONE race direction.
    `const`   multiplies the dealer's A*L inside t_unit and is what the Gatot gate sees (offense_mult);
    `per_turn(turn, target_cls)` multiplies the direction's incoming damage on that turn."""

    def __init__(self, mode, const, flags, *, s2=False, shred=None, own_mm=False):
        self.mode = mode
        self.const = const
        self.flags = set(flags)
        self._s2 = s2
        self._shred = shred            # None | "from_turn_1" | "from_turn_3"
        self._own_mm = own_mm

    def per_turn(self, turn: int, target_cls: str) -> float:
        m = 1.0
        if self._s2 and turn % VULC_S2_PERIOD == 0:
            m *= 1.0 + VULC_S2_BONUS
        if self._shred and target_cls in ("Infantry", "Lancer"):
            if self._shred == "from_turn_1" or turn >= VULC_S3_PERIOD:
                m /= comp.VULC_S3_DEF_SHRED
        if self._own_mm and turn % VULC_S3_PERIOD == 0:
            m *= 1.0 + VULC_S3_BONUS
        return m

    @property
    def is_constant(self) -> bool:
        return not (self._s2 or self._shred or self._own_mm)

    def periodicity(self) -> tuple:
        """(start, period): from turn `start` on, per_turn(turn + period, c) == per_turn(turn, c) for every
        target class.  Read off the three conditions of `per_turn` (turn % 6, turn >= 3, turn % 3); used by
        the engine's exact one-direction jump (engine._fast_forward), never as a value."""
        start, period = 1, 1
        if self._s2:
            period = math.lcm(period, VULC_S2_PERIOD)
        if self._shred and self._shred != "from_turn_1":
            start = max(start, VULC_S3_PERIOD)
        if self._own_mm:
            period = math.lcm(period, VULC_S3_PERIOD)
        return start, period


def fold_plan(dealers, dealer_kit, targets, target_kit, mode="average", apply_royal_legion=False) -> FoldPlan:
    """The folds of one direction (dealers -> targets), from the kits and the STARTING armies."""
    if mode == "average":
        m, flags = comp._hero_folds(dealers, dealer_kit, targets, target_kit,
                                    apply_royal_legion=apply_royal_legion)
        return FoldPlan(mode, m, flags)
    if mode not in FOLD_MODES:
        raise ValueError(f"unknown fold mode {mode!r}")
    dk, tk = dealer_kit or {}, target_kit or {}
    # the constant part (Seo-yoon S1, the enemy's Vulcanus S1, Royal-Legion flags) is the frozen fold
    # function itself, called without the dealer's own Vulcanus -- whose S2 / S3 go turn by turn below
    const, flags = comp._hero_folds(dealers, {k: v for k, v in dk.items() if k != "vulcanus"}, targets, tk,
                                    apply_royal_legion=apply_royal_legion)
    flags = set(flags)
    s2 = own_mm = False
    shred = None
    if dk.get("vulcanus"):
        s2 = True
        flags.add(f"fold_vulcanus_s2_{mode}")
        shred = "from_turn_1" if mode == "h6_model" else "from_turn_3"
        flags.add(f"fold_vulcanus_s3_defshred_{shred}")
        if mode == "cadence" and any(u["cls"] == "Marksman" for u in dealers):
            own_mm = True
            flags.add("fold_vulcanus_s3_own_mm_cadence")
    return FoldPlan(mode, const, flags, s2=s2, shred=shred, own_mm=own_mm)


def fold_rules(prov, kit_att, kit_def, mode):
    """Provenance rules for the folds that can fire in this battle."""
    kits = [k for k in (kit_att, kit_def) if k]
    if any(k.get("seoyoon") for k in kits):
        prov.rule("fold: Seo-yoon S1 own Attack x1.05/1.10/1.15", "DERIVED",
                  "run-stage SKILL.md confirmed mechanics; stage5_composition.SEOYOON_S1")
    if any(k.get("vulcanus") for k in kits):
        prov.rule(f"fold: Vulcanus S1/S2/S3 ({mode})", "DERIVED",
                  "skill text + measured cadences (run-stage SKILL.md; design L18); "
                  + {"average": "averaged folds of stage5_composition._hero_folds",
                     "cadence": "turn-by-turn reading of the same frozen mechanics (branch)",
                     "h6_model": "stage6_gatot hero-led-singles model (validator H6)"}[mode])
    if any(k.get("gatot") for k in kits):
        prov.rule("Royal Legion (Gatot S3) absorbed in the measured cells, not applied", "ADOPTED",
                  "stage5_composition._hero_folds docstring (double-count guard)")
        # 2026-10-20 (heroes.GATOT_S1): S1 sits outside the panel (MEASURED 2026-10-19), but the frozen kit's cells were
        # solved on Gatot-led instruments; applying it on top moves the MuellerAlpaca 1v1 rows away from the reports
        def s1_in_channels(k):
            spec = k.get("hero_channels")
            return spec is not None and any(norm(e.hero) == "gatot" and e.role == "captain" for e in spec.entries)
        if any(k.get("gatot") and not s1_in_channels(k) for k in kits):
            prov.rule("Gatot S1 (Infantry Defense +x %) absorbed in the measured cells, not applied", "ADOPTED",
                      "heroes.GATOT_S1: outside the panel (MEASURED 2026-10-19: Mueller +301.9 / +302.0, Alpaca "
                      "+337.9 / +337.9 on Attack / Defense) but the cells were solved on Gatot-led instruments "
                      "(double-count guard); branch: adapters gatot_s1=True")
        if any(k.get("gatot") and s1_in_channels(k) for k in kits):
            prov.rule("Gatot S1 applied through the channels on top of the frozen kit (branch)", "ASSUMED",
                      "heroes.GATOT_S1: outside the panel (MEASURED 2026-10-19), applied by the channels' stat-skill "
                      "rule; may double-count what the cells absorbed on their Gatot-led instruments")


def lab_kit_rules(prov, kit):
    if not kit:
        return
    if kit.get("health_pile"):
        prov.rule("Health pile: hero Health skills add in one pile x(1+sum)", "MEASURED",
                  "GAME_RULES s.6t; H01-H11 (stage6_lab_kits)")
    cuts = kit.get("dt_cuts") or []
    if cuts:
        prov.rule("damage-taken cut passes 1/(1+x)", "MEASURED",
                  "AV01-AV03 to x=0.40, Eleonora S2 1/(1+0.08) (stage6_lab_kits)")
        if len(cuts) > 1:
            prov.rule("cuts active on the same turn add inside one divisor", "ADOPTED",
                      "stage6_lab_kits docstring (H01-H10 + Wu Ming ladder support)")
        if any(c.get("first") is not None for c in cuts):
            prov.rule("timed-cut window = trigger turn and the next", "PRESUMED",
                      "stage6_lab_kits docstring (cannot be told from 'the two turns after')")
            prov.rule("timed-cut cadence (Ahmose first trigger turn 4, period 5; Eleonora period 5)",
                      "MEASURED", "AV01-AV03, H01-H09 (stage6_lab_kits.SKILLS)")


# =========================================================================== kit builders
_SLOT_RE = re.compile(r"\s*Skill\s*([123])\b")


def _skill_levels(heroes, name_norm):
    lv = [None, None, None]
    for h in heroes:
        if norm(h.get("hero")) != name_norm:
            continue
        slot = str(h.get("slot") or "")
        if "joiner" in slot.lower():
            continue
        m = _SLOT_RE.match(slot)
        val = h.get("level")
        if m and isinstance(val, int) and not isinstance(val, bool) and 1 <= val <= 5:
            lv[int(m.group(1)) - 1] = val
    return tuple(lv)


def kit_from_corpus_side(side: dict):
    """(kit | None, unmodelled [str]) for a corpus side -- the VALIDATOR path.

    Base = stage6_validate._kit_for_side (Gatot COPY from the report's name, Vulcanus, Seo-yoon level,
    Royal-Legion level) -- reused.  Added, both read by the frozen law only where they apply: the Gatot
    skill levels (the PAIR cell's key) and the stage6_lab_kits kit of the captain's lab heroes.
    Everything else present is returned in `unmodelled` (the turn loop runs without it)."""
    from wos_sim.formula_research.stage6_validate import _kit_for_side
    base = _kit_for_side(side) or {}
    kit = {k: v for k, v in base.items() if k != "other_heroes"}
    heroes = side.get("heroes") or []
    unmodelled = []
    lab_levels = {}
    for h in heroes:
        slot = str(h.get("slot") or "")
        n = norm(h.get("hero"))
        if "joiner" in slot.lower():
            unmodelled.append(f"joiner {h.get('hero')} ({slot.strip()})")
            continue
        if n in lab.LAB_HEROES:
            lab_levels[n] = _skill_levels(heroes, n)
        elif n not in FOLD_HEROES:
            label = f"hero {h.get('hero')}"
            if label not in unmodelled:
                unmodelled.append(label)
    if kit.get("gatot"):
        g = _skill_levels(heroes, "gatot")
        if all(v is not None for v in g):
            kit["gatot_levels"] = g
    if lab_levels:
        classes = {c["cls"] for c in side.get("classes") or []}
        try:
            kit.update(lab.build_kit(lab_levels, classes.pop() if len(classes) == 1 else "multi-class"))
        except lab.LabKitDecline as e:
            unmodelled.append(f"lab kit declined: {e}")
    return (kit or None), sorted(set(unmodelled))


def kit_from_profile(side, deployed: list):
    """(kit | None, unmodelled [str]) for an app SideProfile -- the GATE path.

    One deployed class: EXACTLY the router's kit (type1_router._kit_for_side: the deployed class's lead
    hero, plus lab heroes of any slot; the Gatot copy is unknown from a profile, so the kit says
    gatot=True and the frozen kit resolves it conservatively).  Several classes (the router never
    answers these): the same per-class rule merged over the deployed classes.  Lead heroes the router
    convention ignores, unknown heroes, joiners and buffs are returned in `unmodelled`."""
    from wos_sim.predictor import type1_router as tr
    unmodelled = []
    leads = side.lead_heroes or {}
    for cls, hero in leads.items():
        key = tr._norm_hero(hero)
        if key is None:
            unmodelled.append(f"hero {hero}")
        elif key in FOLD_HEROES and cls not in deployed:
            unmodelled.append(f"hero {hero} (lead of the undeployed {cls} slot: the router kit ignores it)")
    if side.joiners:
        unmodelled.append(f"joiners {list(side.joiners)}")
    if side.own_buffs or side.debuffs_on_enemy:
        unmodelled.append("own_buffs / debuffs_on_enemy")
    kit = {}
    try:
        if len(deployed) == 1:
            kit = tr._kit_for_side(side, deployed[0])
        else:
            for cls in deployed:
                key = tr._norm_hero(leads.get(cls))
                if key in FOLD_HEROES:
                    k = tr._kit_for_side(side, cls)
                    kit.update({kk: vv for kk, vv in k.items() if kk not in ("health_pile", "dt_cuts",
                                                                               "lab_heroes")})
            lab_names = [n for n in tr._side_heroes(side) if n in lab.LAB_HEROES]
            if lab_names:
                raise lab.LabKitDecline("lab heroes on a multi-class side: the ladders measured Infantry only")
    except lab.LabKitDecline as e:
        unmodelled.append(f"lab kit declined: {e}")
    except Exception as e:                                          # noqa: BLE001
        unmodelled.append(f"kit error {type(e).__name__}: {e}")
    # R4: the side's T12 tier-3 skill levels (the profile's per-class t12_stack, gated on Tier 12 exactly as the
    # army engine reads them: wos_sim.predictor.construct.t12_levels); absent unless a class is T12 with a level.
    # (The report-only path, adapters.battle_from_real, reads the levels as recorded instead.)
    from wos_sim.predictor import construct
    t12 = construct.t12_levels(side)
    if t12 and any(t12.values()):
        kit = {**(kit or {}), "t12_levels": dict(t12)}
    return (kit or None), sorted(set(unmodelled))
