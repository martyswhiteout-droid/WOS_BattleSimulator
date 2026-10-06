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


def army_from_profile(side) -> list:
    """Unit dicts for every deployed class, built like type1_router._army_for_side."""
    from wos_sim.predictor import construct
    from wos_sim.predictor.profiles import ClassQuality
    counts = construct.class_counts(side)
    army = []
    for cls in _deployed(side):
        q = side.quality.get(cls) or ClassQuality()
        panel_pct = {stat: side.panel.get((cls, stat), 0.0) * 100.0 for stat in STATS}
        army.append({"cls": cls, "tier": int(q.tier), "fc": q.fc, "count": int(round(counts[cls])),
                     "panel": panel_pct})
    return army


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
