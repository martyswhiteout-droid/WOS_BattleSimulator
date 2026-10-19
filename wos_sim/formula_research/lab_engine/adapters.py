"""Stage 8R / R0 -- inputs for the lab engine.

Two paths, kept separate on purpose:
  * GATE path    a corpus row -> the two SideProfiles the app would receive (wos_sim/lab_gate.row_matchup,
                 the blocking gate's own converter) -> unit dicts exactly as the Type-1 router builds them
                 (panel fractions x 100 -> displayed percent; effective stats = docs/TroopStats base x (1 +
                 panel), computed by stage5_composition._norm_army) + kits.kit_from_profile.
  * VALIDATOR    a corpus row -> the corpus's own effective stats and the kit stage6_validate builds
    path         (Gatot COPY from the report's name), + the lab kits of the captain's lab heroes.
Neither path invents a field: a missing input stays missing (the gate path raises lab_gate.NotExpressible).
"""
from __future__ import annotations

from wos_sim.formula_research.lab_engine import kits

CLASSES = ("Infantry", "Lancer", "Marksman")
STATS = ("Attack", "Defense", "Lethality", "Health")


class CorpusInputMissing(ValueError):
    """The corpus row lacks an input the law needs (no effective stats, tier or count); never invented."""


def battle_from_corpus(row: dict, channels: bool = False, frozen_captains=None, **spec_opts) -> dict:
    """VALIDATOR path.  {att_army, def_army, att_kit, def_kit, unmodelled: {att: [...], def: [...]}}.

    `channels=True` (R2, opt-in): every hero the frozen kits do not model -- and the lab heroes and Seo-yoon,
    whose frozen kits the channel code reproduces -- goes through lab_engine.heroes (the kit's
    `hero_channels`); Gatot and Vulcanus captains keep their frozen kits (heroes.FROZEN_CAPTAINS)."""
    out = {"unmodelled": {}}
    for role, key in (("att", "attacker"), ("def", "defender")):
        side = row[key]
        army = []
        if not side.get("classes"):
            raise CorpusInputMissing(f"{key}: no deployed class recorded")
        for c in side["classes"]:
            eff = c.get("eff")
            if (not eff or any(not eff.get(s) or eff.get(s) <= 0 for s in "ADLH")
                    or c.get("tier") is None or not isinstance(c.get("count"), int) or c["count"] < 1):
                raise CorpusInputMissing(f"{key} {c.get('cls')}: effective stats / tier / count not recorded")
            army.append({"cls": c["cls"], "tier": c["tier"], "fc": c.get("fc"), "count": c["count"],
                         "eff": dict(eff), "panel_pct": c.get("panel_pct")})
        kit, unmod = kits.kit_from_corpus_side(side)
        if channels:
            from . import heroes
            kit, frozen = _channel_kit(kit, spec_opts, frozen_captains)
            spec, notes = heroes.side_spec_from_corpus(side, "rally" if role == "att" else "garrison", frozen,
                                                       **spec_opts)
            if spec is not None:
                kit = {**(kit or {}), "hero_channels": spec}
            unmod = [u for u in unmod if not u.startswith(("hero ", "joiner ", "lab kit declined"))] + notes
        out[f"{role}_army"], out[f"{role}_kit"], out["unmodelled"][role] = army, kit, unmod
    return out


_LAB_KIT_KEYS = ("health_pile", "dt_cuts", "lab_heroes")


def _channel_kit(kit, spec_opts, frozen_captains=None):
    """(the frozen kit without what the channel code now carries, the captains left to the frozen kit).

    `frozen_captains` (default heroes.FROZEN_CAPTAINS) -- REPORT readings only: leaving "vulcanus" out drops the
    frozen Vulcanus folds and sends Vulcanus through the channels; leaving "gatot" out keeps the frozen Gatot
    kit (cells, target handling) AND adds Gatot's catalog rows through the channels (the double application
    the frozen kit avoids)."""
    from . import heroes
    kit = dict(kit or {})
    keep = set(heroes.FROZEN_CAPTAINS if frozen_captains is None else frozen_captains)
    via = spec_opts.get("seoyoon_via_channels", True)
    frozen = {h for h in keep if kit.get(h)}
    drop = set(_LAB_KIT_KEYS) | ({"seoyoon"} if via else set()) | ({"vulcanus"} - keep)
    kit = {k: v for k, v in kit.items() if k not in drop}
    return (kit or None), frozen


def _deployed(side) -> list:
    from wos_sim.predictor import construct
    counts = construct.class_counts(side)
    return [c for c in CLASSES if counts.get(c, 0) > 0]


#: the note a stack above T10 carries (cells.py "ABOVE T10")
ABOVE_TABLE_NOTE = "T{tier}: base held at T10, the measured step carries the tier"


def eff_above_table(cls: str, tier, fc, panel_pct: dict) -> dict:
    """Effective stats of a stack ABOVE the law's table (2026-10-20, cells.py "ABOVE T10"): the T10 base of its class
    and Fire Crystal level (stage4_common.base_stats(cls, 10, fc), the FC-aware JSON table) x (1 + panel) -- NOT
    troop_catalog's displayed T11 / T12 base, which over-promises the battle (wos_sim/tier_steps.py); the tier enters
    through the cells (`beyond_table="measured_steps"`: tier_steps' net step on G_w / G_l)."""
    from wos_sim.formula_research.stage4_common import base_stats
    from .cells import TABLE_TOP_TIER
    base = base_stats(cls, TABLE_TOP_TIER, fc or 1)
    p = panel_pct or {}
    return {letter: base[i] * (1.0 + float(p.get(stat) or 0.0) / 100.0)
            for i, (letter, stat) in enumerate(zip("ADLH", STATS))}


def army_from_profile(side) -> list:
    """Unit dicts for every deployed class, built like type1_router._army_for_side.  A class above T10 gets its
    effective stats here (`eff_above_table`: base held at T10) and a `note` saying so."""
    from wos_sim.predictor import construct
    from wos_sim.predictor.profiles import ClassQuality
    from .cells import TABLE_TOP_TIER
    counts = construct.class_counts(side)
    army = []
    for cls in _deployed(side):
        q = side.quality.get(cls) or ClassQuality()
        panel_pct = {stat: side.panel.get((cls, stat), 0.0) * 100.0 for stat in STATS}
        unit = {"cls": cls, "tier": int(q.tier), "fc": q.fc, "count": int(round(counts[cls])), "panel": panel_pct}
        if unit["tier"] > TABLE_TOP_TIER:
            unit["eff"] = eff_above_table(cls, unit["tier"], q.fc, panel_pct)
            unit["note"] = ABOVE_TABLE_NOTE.format(tier=unit["tier"])
        army.append(unit)
    return army


def real_army(side, notes: list) -> list:
    """R4, REPORT ONLY (scoreboard [11]): unit dicts for an army-scale profile the router never sees.  Two readings
    the gated paths never need, both flagged in `notes`:
      * a fractional tier tau = k + f (a mixed-tier class) is read as (1 - f) of the class at T_k and f at T_k+1
        (ASSUMED; R3 runs the two stacks of one class);
      * a tier above the law's table (docs/TroopStats ends at T10) keeps the T10 base of its class and Fire Crystal
        level (2026-10-20, `eff_above_table`; the measured step carries the tier: cells.py "ABOVE T10",
        wos_sim/tier_steps.py).  Until 2026-10-19 this read troop_catalog's displayed T11 / T12 base (T12 = T11 + 3,
        screenshot-verified at FC10, GAME_RULES s.6e), which over-promises the battle by 4-14 %.
    Effective stats = base x (1 + panel), as stage5_law.eff_stats."""
    import math
    from wos_sim.formula_research.stage4_common import base_stats
    from wos_sim.predictor import construct
    from wos_sim.predictor.profiles import ClassQuality
    from .cells import TABLE_TOP_TIER
    counts = construct.class_counts(side)
    army = []
    for cls in _deployed(side):
        q = side.quality.get(cls) or ClassQuality()
        n = int(round(counts[cls]))
        lo = int(math.floor(q.tier))
        frac = float(q.tier) - lo
        hi_n = int(round(frac * n))
        parts = [(lo, n - hi_n), (lo + 1, hi_n)] if frac else [(lo, n)]
        if frac:
            notes.append(f"{cls} tier {q.tier}: read as {n - hi_n} at T{lo} + {hi_n} at T{lo + 1} (ASSUMED)")
        panel_pct = {stat: side.panel.get((cls, stat), 0.0) * 100.0 for stat in STATS}
        for tier, cnt in parts:
            if cnt <= 0:
                continue
            unit = {"cls": cls, "tier": tier, "fc": q.fc, "count": cnt, "panel_pct": panel_pct}
            if tier <= TABLE_TOP_TIER:
                base = base_stats(cls, tier, q.fc or 1)
                unit["eff"] = {letter: base[i] * (1.0 + panel_pct[stat] / 100.0)
                               for i, (letter, stat) in enumerate(zip("ADLH", STATS))}
            else:
                unit["eff"] = eff_above_table(cls, tier, q.fc, panel_pct)
                unit["note"] = ABOVE_TABLE_NOTE.format(tier=tier)
                notes.append(f"{cls} {unit['note']}")
            army.append(unit)
    return army


def battle_from_real(matchup, channels: bool = True, **spec_opts) -> dict:
    """R4, REPORT ONLY: the kits of `battle_from_matchup` (the tiers floored only to build them) and the armies of
    `real_army`.  The default Options (beyond_table="measured_steps", 2026-10-20) carry T11 / T12 by the measured
    steps; "t10_standin" (the T10 rung itself) and "refuse" stay branches."""
    import copy
    import math
    m2 = copy.deepcopy(matchup)
    for side in (m2.own, m2.enemy):
        for q in side.quality.values():
            q.tier = float(math.floor(q.tier))
    out = battle_from_matchup(m2, channels=channels, **spec_opts)
    att, dfn = (matchup.own, matchup.enemy) if matchup.own_is_attacker else (matchup.enemy, matchup.own)
    notes: list = []
    out["att_army"], out["def_army"] = real_army(att, notes), real_army(dfn, notes)
    # T12 levels AS RECORDED (GAME_RULES s.6e: the skills poll the side's top-8 members by level; the report shows
    # them active).  The gate path keeps the army engine's gate (class AVERAGE tier >= 12, construct.t12_levels),
    # which drops the levels of a mixed T11 / T12 class.
    from wos_sim.predictor import construct
    from wos_sim.predictor.profiles import ClassQuality
    for role, side in (("att", att), ("def", dfn)):
        lv = {construct._T12_SKILL[c]: int((side.quality.get(c) or ClassQuality()).t12_stack)
              for c in construct.CLASSES}
        kit = {k: v for k, v in (out[f"{role}_kit"] or {}).items() if k != "t12_levels"}
        if any(lv.values()):
            kit["t12_levels"] = lv
            gated = construct.t12_levels(side) or {}
            if any(gated.get(k, 0) != v for k, v in lv.items()):
                notes.append(f"{role} T12 levels {lv} read as recorded (the army engine's tier gate keeps "
                             f"{dict(gated) or 'none'})")
        out[f"{role}_kit"] = kit or None
    out["notes"] = sorted(set(notes))
    return out


def battle_from_matchup(matchup, channels: bool = False, frozen_captains=None, **spec_opts) -> dict:
    """GATE path.  The attacker is the rally side (lab_gate: the attacker is `own`, the rally).
    `channels=True`: as battle_from_corpus (R2, opt-in), from the profile's lead_heroes / hero_levels /
    joiners."""
    own_att = matchup.own_is_attacker
    att, dfn = (matchup.own, matchup.enemy) if own_att else (matchup.enemy, matchup.own)
    out = {"unmodelled": {}}
    for role, side in (("att", att), ("def", dfn)):
        if not float(side.quality[_deployed(side)[0]].tier).is_integer():   # pragma: no cover
            raise ValueError("fractional tier")
        out[f"{role}_army"] = army_from_profile(side)
        kit, unmod = kits.kit_from_profile(side, _deployed(side))
        if channels:
            from . import heroes
            kit, frozen = _channel_kit(kit, spec_opts, frozen_captains)
            spec = heroes.side_spec_from_profile(side, frozen, **spec_opts)
            if spec is not None:
                kit = {**(kit or {}), "hero_channels": spec}
            unmod = [u for u in unmod if not u.startswith(("hero ", "joiners ", "lab kit declined"))]
        out[f"{role}_kit"], out["unmodelled"][role] = kit, unmod
    return out
