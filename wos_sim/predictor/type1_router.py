"""Stage 6.8 — the Type-1 router: classifies a Matchup as sitting inside the
frozen deterministic law's validated domain and, when so, builds the law's
call, maps its result onto the EXISTING Forecast/serialize/UI contract, and
hands it back to `api.predict()`. Conservative by construction: any
classification doubt returns `(False, reason)` and `api.predict()`'s
pre-6.8 body runs completely unchanged for that matchup.

See `.claude/skills/run-stage/SKILL.md` ("/run-stage 6.8") for the spec and
`wos_sim/formula_research/STAGE6_8_REPORT.md` for the design writeup,
classifier truth table, response-mapping table, and — importantly —
Ambiguity #1 there: both sides must deploy EXACTLY ONE troop (not merely one
CLASS). `stage5_composition.army_kill_timeline`'s sequential-tanking loop
(`range(n_front)`, n_front = the deployed troop COUNT) is only validated at
the single-troop instrument scale the frozen K/G_w/G_l tables were measured
on; feeding it a realistic army-sized single-class stack was empirically
shown, while building this router, to drive some battles past the 1500-turn
cap that obviously resolve in reality (a same-tier mirror). This also
subsumes the narrower "Gatot only shields a 1-troop target" gap called out
in the SKILL.md spec text.

LAB EXTENSION (2026-10-02, `PATCH_NOTES.md`).  What it ANSWERS: the winner and the turns of
H10 and H11 (one unit per side, no Gatot-shield question).  What it gives as a CLOCK in an
abstain note, with no winner called: the target's death clock of H01-H09 and AV01-AV03 (and of
the other rows below).  What it does not call: any winner where the losing side has more than
one unit, where the loser's offense levels are unrecorded, or where a Gatot shield decides.
Four additions, each opt-in by the data it needs, so every pre-existing input classifies and
answers exactly as before:
  1. `SideProfile.hero_levels` ({hero: [skill 1, 2, 3 levels]}).  Absent = no levels.
  2. Eleonora / Patrick / Ahmose kits (`stage6_lab_kits`): a Health pile and
     damage-taken cuts, only at the (hero, skill, level) combinations a recorded battle
     exercised; a level that is missing or unmeasured DECLINES the input.
  3. ONE measured pairing opens the tier ceiling: a T10 FC2 Infantry dealer with Gatot
     3/2/2 against one ordinary T9 Infantry (`stage6_tables.PAIR_CELLS`).  Nothing else
     above Infantry T7 does.
  4. A single-class Infantry side of 2-18 units that is not Gatot-led, facing ONE enemy
     unit, may be a TARGET (linear count law, `army_kill_timeline(count_law=...)`), which
     yields its death clock.  The router never validates a winner for it: if the multi-unit
     side would WIN, its own clock is the sqrt(N) dealer law, measured on winners only; if it
     would LOSE, the winner call rests on that same unsupported reverse clock (`stage6_tables`
     records LINEAR pooling in the Gatot-shield regime, under which the AV01-AV03 margins fall
     to 1.15 / 1.10 / 1.06x and N01 / FarSeer 1v18 flip).  Both abstain with both clocks in
     the note.  The same abstain applies to the lab heroes' OFFENSE skills, which are not in the
     law: when the WINNING side carries a lab hero (the answered turn count is its own clock,
     `winner_offense_not_in_clock`), when the LOSING side's offense levels are not recorded
     (`loser_offense_unrecorded`: Ahmose S2 / S3 in AV01-AV03), or when the law's clock margin
     does not exceed the largest offense multiplier of the losing side's skills at their
     recorded levels (`loser_offense_could_close_gap`, `stage6_lab_kits.offense_multiplier_bound`;
     H10: Patrick S2 level 1 = x1.05 against 9.4).
Where the Gatot shield decides the winner (an Infantry dealer with a hero into a
Gatot-led unit: H01-H09) the law stays "uncertain" and the router abstains, as before.
The existing `coin_flip` tier is NOT used for these abstains: its probability (0.5) and wording
("a near-even race, clock gap <= 10 %") describe a close clock gap, which these cases do not have.
"""
from __future__ import annotations

from wos_sim.formula_research import stage6_lab_kits as lab
from wos_sim.models import TroopType

from . import construct
from .kernel import RunRecord
from .profiles import CLASSES, STATS, ClassQuality, Matchup, SideProfile
from .summary import summarize

_TROOP_ENUM = {"Infantry": TroopType.INFANTRY, "Lancer": TroopType.LANCER,
               "Marksman": TroopType.MARKSMAN}

#: hero names the law's kit machinery understands, keyed by a normalized form
#: (case/space/hyphen-insensitive). "gatot"/"vulcanus" are flags; "seoyoon"
#: carries a level (default 3 when `SideProfile.hero_levels` gives none -- see
#: STAGE6_8_REPORT.md Ambiguity #4); the lab heroes need recorded levels.
_KNOWN_HEROES = {"seoyoon", "vulcanus", "gatot"} | set(lab.LAB_HEROES)

#: clock-gap threshold below which a confident law winner is relabeled a
#: coin flip (spec: "clock gap <= 10%"). See STAGE6_8_REPORT.md for the exact
#: definition (the law's own two race clocks, not the turn-engine heuristic).
COIN_FLIP_GAP = 0.10

#: A9 exact-gate band (per the spec: "engine_model_error 0.03").
LAW_MODEL_ERROR = 0.03

#: largest multi-unit side the linear count law is measured on (FarSeer 1v18 beast rows)
MAX_LINEAR_TARGETS = 18

#: the one measured pairing that opens the Infantry tier ceiling (stage6_tables.PAIR_CELLS)
_PAIR_DEALER = dict(cls="Infantry", tier=10, fc=2, gatot_levels=(3, 2, 2))
_PAIR_TARGET = dict(cls="Infantry", tier=9, fc=1)


def _norm_key(name) -> str:
    return "".join(ch for ch in str(name).lower() if ch.isalnum())


def _norm_hero(name) -> str | None:
    """Case/space/hyphen-insensitive hero key, "" for no-hero, or None if the
    name is present but not one of the heroes the law understands."""
    if not name:
        return ""
    key = _norm_key(name)
    return key if key in _KNOWN_HEROES else None


def _deployed_classes(side: SideProfile) -> list:
    counts = construct.class_counts(side)
    return [c for c in CLASSES if counts.get(c, 0) > 0]


def _side_heroes(side: SideProfile) -> list:
    """Normalized names of every lead hero, ANY class slot (Health skills apply to all troops)."""
    return [k for k in (_norm_hero(h) for h in (side.lead_heroes or {}).values()) if k]


def _levels_of(side: SideProfile, key: str):
    """Recorded skill levels of the hero with normalized name `key`, as a 3-tuple of int|None, or
    None when the profile gives none (or malformed ones)."""
    raw = getattr(side, "hero_levels", None) or {}
    if not isinstance(raw, dict):
        return None
    for name, lv in raw.items():
        if _norm_key(name) == key:
            return lab.norm_level_tuple(lv)
    return None


def _is_single(side: SideProfile, cls: str, tier: int, fc: int) -> bool:
    if _deployed_classes(side) != [cls]:
        return False
    if construct.class_counts(side)[cls] != 1:
        return False
    q = side.quality.get(cls) or ClassQuality()
    return q.tier == tier and q.fc == fc


def _pair_cell_side(matchup: Matchup):
    """"own" / "enemy" = the side that is the measured T10 FC2 Gatot-3/2/2 Infantry dealer when the
    matchup is EXACTLY the measured pairing (the other side one ordinary T9 Infantry), else None."""
    for who, dealer, other in (("own", matchup.own, matchup.enemy), ("enemy", matchup.enemy, matchup.own)):
        d, t = _PAIR_DEALER, _PAIR_TARGET
        if (_is_single(dealer, d["cls"], d["tier"], d["fc"])
                and _norm_hero((dealer.lead_heroes or {}).get(d["cls"])) == "gatot"
                and _levels_of(dealer, "gatot") == d["gatot_levels"]
                and _is_single(other, t["cls"], t["tier"], t["fc"])):
            return who
    return None


def _count_ok(matchup: Matchup, who: str, side: SideProfile, cls: str, n: float):
    """(bool, reason) for a side whose deployed count is not exactly 1.  Allowed only as the
    TARGET of one enemy unit: a single-class Infantry side of 2..MAX_LINEAR_TARGETS units, not
    Gatot-led (the sequential-tanking factors are the Gatot-led regime; everything else is the
    measured linear count law)."""
    other = matchup.enemy if side is matchup.own else matchup.own
    other_total = sum(construct.class_counts(other).values())
    if (cls == "Infantry" and 2 <= n <= MAX_LINEAR_TARGETS and abs(n - round(n)) < 1e-9
            and other_total == 1 and "gatot" not in _side_heroes(side)):
        return True, ""
    return False, (f"count: {who} {cls} deployed count={n} != 1 -- the composition/sequential-tanking "
                   f"algorithm is validated only at the single-troop instrument scale "
                   f"(see STAGE6_8_REPORT.md); the 2026-10-02 linear count law covers only a "
                   f"non-Gatot-led Infantry side of 2-{MAX_LINEAR_TARGETS} units facing ONE enemy unit")


def _lab_side_check(side: SideProfile, who: str, cls: str):
    """(bool, reason) for the hero-level requirements of one side (levels, lab heroes, Seo-yoon)."""
    names = _side_heroes(side)
    lab_names = [n for n in names if n in lab.LAB_HEROES]
    sy = _levels_of(side, "seoyoon") if "seoyoon" in names else None
    if sy is not None and sy[0] is not None and sy[0] not in (1, 2, 3):
        return False, (f"hero: {who} Seo-yoon skill-1 level {sy[0]}: the law's Seo-yoon fold has levels "
                       f"1-3 only")
    if not lab_names:
        return True, ""
    others = [n for n in names if n not in lab.LAB_HEROES]
    if others:
        return False, (f"hero: {who} combines lab hero(es) {lab_names} with {others}: unmeasured")
    levels = {}
    for n in lab_names:
        lv = _levels_of(side, n)
        if lv is None:
            return False, (f"hero: {who} lead hero {n!r} needs recorded skill levels (SideProfile."
                           f"hero_levels) -- the lab kit never assumes a level")
        levels[n] = lv
    try:
        lab.build_kit(levels, cls)
    except lab.LabKitDecline as e:
        return False, f"hero: {who} {e}"
    return True, ""


def _type1_classifiable(matchup: Matchup):
    """(bool, reason). CLASSIFIABLE iff both sides deploy a SINGLE class, that
    class's tier/fc sits inside the law's domain, the troop COUNT is 1 (or the
    linear-count target case of `_count_ok`), the lead heroes (if any) are ones
    the law has a kit for at levels it measured, and there are no joiners/buffs
    on either side, and the panels don't trigger construct.py's
    symmetric-panel hero-generation relayering (which this router does not
    replicate). See STAGE6_8_REPORT.md for the full truth table, why tier/fc
    is checked before multi_class (so a T12 multi-class golden-backtest
    profile still reports "tier/fc"), and why the domain is single-TROOP, not
    merely single-CLASS (Ambiguity #1)."""
    pair_side = _pair_cell_side(matchup)
    for who, side in (("own", matchup.own), ("enemy", matchup.enemy)):
        counts = construct.class_counts(side)
        deployed = _deployed_classes(side)
        for cls in deployed:
            q = side.quality.get(cls) or ClassQuality()
            # Per-class tier ceiling (eval-6.8 correction of the spec's flat
            # "<= 6"): T7 INFANTRY is proc-free (Bands of Steel is always-on;
            # the T7 procs Ambusher/Volley are Lancer/Marksman unlocks) and
            # G_w(Inf,7) is a MEASURED cell (14.285, the 2026-07-18 T7
            # discriminator). Lancer/Marksman stay capped at T6; T8+ Infantry
            # is extrapolated-only -> rejected.  The ONE exception (2026-10-02):
            # the measured T10-FC2 / T9 pairing (`pair_side`).
            tier_cap = 7 if cls == "Infantry" else 6
            if pair_side is None and (not float(q.tier).is_integer() or q.tier > tier_cap or q.fc >= 3):
                return False, (f"tier/fc: {who} {cls} tier={q.tier} fc={q.fc} "
                               f"outside the deterministic law's domain "
                               f"(whole-number tier <= {tier_cap} for {cls}, "
                               f"fc < 3)")
        if len(deployed) != 1:
            return False, (f"multi_class: {who} has {len(deployed)} deployed "
                           f"class(es) (need exactly 1)")
        cls = deployed[0]

        # Single-TROOP domain (not just single-CLASS) -- see
        # STAGE6_8_REPORT.md Ambiguity #1. Empirically confirmed: feeding
        # stage5_composition.predict_battle a realistic large single-class
        # stack (e.g. 10,000 T6 Infantry mirrors, the backtest.py composition
        # anchors) drives army_kill_timeline's sequential-tanking loop
        # (range(n_front) with n_front in the thousands) far past the 1500-
        # turn cap, turning an obviously-winnable mirror into a fabricated
        # "capped defeat". That algorithm's tanking ratios were measured on a
        # front-count ladder of ~1-5 vs ONE specific defender; the corpus's
        # own clean/exact-turn rows are themselves overwhelmingly count==1
        # (the K/G_w/G_l calibration instruments); the only count>300 rows
        # are either NanoMart (excluded, wrong additive base) or explicitly
        # "legacy_unverified". So: count must be exactly 1 for BOTH sides
        # -- EXCEPT (2026-10-02) a non-Gatot-led Infantry side of 2-18 units
        # facing ONE enemy unit, whose clock is the linear count law
        # (`_count_ok`); the tanking factors never run for it.
        if counts[cls] != 1:
            ok, why = _count_ok(matchup, who, side, cls, counts[cls])
            if not ok:
                return False, why

        for hero_name in (side.lead_heroes or {}).values():
            if _norm_hero(hero_name) is None:
                return False, (f"hero: {who} lead hero {hero_name!r} not in "
                               f"{{Seo-yoon, Vulcanus, Gatot, Eleonora, Patrick, Ahmose, none}}")
        ok, why = _lab_side_check(side, who, cls)
        if not ok:
            return False, why

        if side.joiners:
            return False, (f"joiners: {who} has {len(side.joiners)} joiner(s) "
                           f"(must be empty)")
        if side.own_buffs:
            return False, f"buffs: {who} own_buffs non-empty"
        if side.debuffs_on_enemy:
            return False, f"buffs: {who} debuffs_on_enemy non-empty"

    own, enemy = matchup.own, matchup.enemy
    if (own.stats_mode == "scouted" and own.panel == enemy.panel
            and not own.panel_is_final and not enemy.panel_is_final):
        return False, ("relayer_ambiguous: symmetric non-final scouted panels "
                       "trigger construct.build's hero-generation relayering, "
                       "which this router does not replicate")
    return True, "classifiable"


def _kit_for_side(side: SideProfile, cls: str) -> dict:
    """Hero kit dict for `stage5_composition.predict_battle`'s att_kit/def_kit,
    from the deployed class's lead hero (plus the lab heroes of ANY class slot).
    Only reachable after `_type1_classifiable` accepted the matchup, so the hero
    names are always recognized here.  Without `hero_levels` every kit is exactly
    what it was before the field existed."""
    key = _norm_hero((side.lead_heroes or {}).get(cls))
    kit: dict = {}
    if key == "seoyoon":
        lv = _levels_of(side, "seoyoon")
        kit = {"seoyoon": lv[0] if (lv and lv[0]) else 3}   # no recorded level -> default max, L3
    elif key == "vulcanus":
        kit = {"vulcanus": True}
    elif key == "gatot":
        # Copy is unknown from a live profile (the schema has no such field);
        # stage5_composition's abstention machinery (_gatot_resolve) treats an
        # unresolved copy conservatively -- non-Infantry dealers into it
        # always abstain, Infantry dealers race naively under a monotonicity
        # check. That IS the intended abstain-fallthrough path (see
        # STAGE6_8_REPORT.md Ambiguity #1); it is never silently promoted to
        # "aurad" or "inert" without a copy to look up.
        kit = {"gatot": True}
        lv = _levels_of(side, "gatot")
        if lv is not None:
            kit["gatot_levels"] = lv          # read ONLY by the measured pair cell
    lab_levels = {n: _levels_of(side, n) for n in _side_heroes(side) if n in lab.LAB_HEROES}
    if lab_levels:
        kit.update(lab.build_kit(lab_levels, cls))
    return kit


def _army_for_side(side: SideProfile):
    """(unit_dict, cls, count, kit) for a side already accepted by
    `_type1_classifiable` (so: exactly one deployed class, whole tier, fc < 3
    unless the measured pairing applies, and a count of 1 or the linear-count
    target case)."""
    counts = construct.class_counts(side)
    cls = _deployed_classes(side)[0]
    count = int(round(counts[cls]))
    q = side.quality.get(cls) or ClassQuality()
    # panel fractions x100 -> displayed-percent (profiles.py: "1096% -> 10.96");
    # the law's eff_stats/_norm_army both read percent units under "panel".
    panel_pct = {stat: side.panel.get((cls, stat), 0.0) * 100.0 for stat in STATS}
    unit = {"cls": cls, "tier": int(q.tier), "fc": q.fc, "count": count,
            "panel": panel_pct}
    return unit, cls, count, _kit_for_side(side, cls)


def _note(law_version: str, winner_word: str, turns: int, *, coin_flip: bool,
          gap: float) -> str:
    if coin_flip:
        return (f"Deterministic Type-1 law ({law_version}): a near-even race "
                f"(clock gap {gap:.1%}) -- {winner_word} projected to win at "
                f"turn {turns}, but this is a coin flip either side can take.")
    return (f"Deterministic Type-1 law ({law_version}): exact result -- "
            f"{winner_word} wins at turn {turns}.")


def _lab_notes(matchup: Matchup, kits: dict) -> list:
    """What the 2026-10-02 lab extension contributed to this answer (empty = nothing: the answer is
    exactly the pre-extension law's)."""
    out = []
    for who in ("own", "enemy"):
        kit = kits[who]
        heroes = kit.get("lab_heroes") or {}
        if heroes:
            names = ", ".join(f"{h.capitalize()} {[v for v in lv if v is not None]}"
                              for h, lv in sorted(heroes.items()))
            effects = []
            if kit["health_pile"]:
                effects.append(f"Health pile +{kit['health_pile']:.0%}")
            if kit["dt_cuts"]:
                effects.append(f"{len(kit['dt_cuts'])} damage-taken cut(s) on a per-turn schedule")
            out.append(f"{who} {names}: " + ", ".join(effects))
    if _pair_cell_side(matchup) is not None:
        out.append("G_w(T10 FC2 Infantry, Gatot 3/2/2 -> T9 Infantry) is a cell measured for this "
                   "pairing only")
    for who, side in (("own", matchup.own), ("enemy", matchup.enemy)):
        n = sum(construct.class_counts(side).values())
        if n > 1:
            out.append(f"{who} side of {n:g} units dies at N x t_unit (linear count law)")
    return out


def _clocks_note(res: dict, why: str) -> str:
    """The law's two clocks for an abstain note: the DEFENDER army's death (the attacker's kill clock) and the
    ATTACKER army's death (the defender's kill clock), with the reason the pair is not a winner call.  The lab
    ladders' observable is the first of them (the Gatot S2 count), so it is parsed from the note by the tests."""
    return (f"; the law's clocks: defender army dead at turn {res['def_deaths'][-1][0]}, "
            f"attacker army dead at turn {res['att_deaths'][-1][0]} ({why})")


def _unsupported_winner(res: dict, att_n: int, def_n: int, att_kit, def_kit):
    """None when the law's winner call is supported, else (flag, why): NO VALIDATED WINNER where the call rests on a
    clock the data do not support.  The winner's own clock (the loser's death) stays in the note either way.  A VALIDITY
    GUARD, not a model: it only ever turns a validated answer into an abstain and never changes a clock.
      * count_dealer_clock_unvalidated -- the WINNING side has several units: its clock is the sqrt(N) dealer law,
        measured on winners only (and on nothing at all as a validated call);
      * loser_clock_unsupported -- the LOSING side has several units: the call rests on ITS reverse clock, the same
        sqrt(N) pooling, which `stage6_tables` records as LINEAR in the Gatot-shield regime (under which the AV01-AV03
        margins fall to 1.15 / 1.10 / 1.06x and N01 / FarSeer 1v18 flip); the Gatot shield that makes the attacker's
        win right is not modelled;
      * winner_offense_not_in_clock -- the WINNING side carries a lab hero: its offense skills (Eleonora S3 damage dealt,
        Patrick S2 Attack, Ahmose S2 / S3) are not in the law, and the answered turn count IS the winner's clock, so it
        would be too long by an amount the law does not compute (recorded or not);
      * loser_offense_unrecorded -- the LOSING side's lab heroes have offense skills whose level is not recorded, so
        its reverse clock could be shorter by an unbounded factor (catalog maximum: up to x4.0 for Ahmose S2 + S3);
      * loser_offense_could_close_gap -- the offense levels are recorded, but the law's clock margin (the loser's clock
        over the winner's) does not exceed the largest multiplier those skills could give at their RECORDED levels
        (`stage6_lab_kits.offense_multiplier_bound`, ladders from the hero catalog rows).  H10: Patrick S2 level 1 =
        x1.05 against a margin of 9.4."""
    attacker_won = res["winner"] == "attacker"
    winner_n, winner_kit = (att_n, att_kit) if attacker_won else (def_n, def_kit)
    loser_n, loser_kit = (def_n, def_kit) if attacker_won else (att_n, att_kit)
    if winner_n > 1:
        return ("count_dealer_clock_unvalidated",
                "the winning side has several units: its dealer clock is the sqrt(N) law, measured on winners only")
    if loser_n > 1:
        return ("loser_clock_unsupported",
                f"the losing side has {loser_n} units: its reverse clock is not supported (sqrt(N) pooling measured "
                f"on winners only, linear in the Gatot-shield regime; the Gatot shield is not modelled), so no winner "
                f"is validated")
    winner_offense = lab.offense_skills_present((winner_kit or {}).get("lab_heroes") or {})
    if winner_offense:
        return ("winner_offense_not_in_clock",
                f"the winning side's own offense is not in the clock ({', '.join(winner_offense)}): the answered "
                f"turn count is the winner's clock, so no winner is validated")
    loser_heroes = (loser_kit or {}).get("lab_heroes") or {}
    missing = lab.offense_missing(loser_heroes)
    if missing:
        return ("loser_offense_unrecorded",
                f"the losing side's offense skill level(s) are not recorded ({', '.join(missing)}), so no winner "
                f"is validated")
    bound = lab.offense_multiplier_bound(loser_heroes)
    if bound is not None and bound > 1.0:
        winner_clock = res["def_deaths"][-1][0] if attacker_won else res["att_deaths"][-1][0]
        loser_clock = res["att_deaths"][-1][0] if attacker_won else res["def_deaths"][-1][0]
        margin = loser_clock / winner_clock if winner_clock > 0 else float("inf")
        if margin <= bound:
            return ("loser_offense_could_close_gap",
                    f"the law's clock margin {margin:.2f}x does not exceed the largest offense multiplier "
                    f"{bound:.2f}x of the losing side's lab-hero skills at their recorded levels "
                    f"({', '.join(lab.offense_skills_present(loser_heroes))}), so no winner is validated")
    return None


#: Stage 8R R1: the status the router's validity guards are recorded with in the provenance summary.  The
#: offense guards abstain because the lab heroes' offense skills are not in the law (UNMODELLED); the count
#: guards because the clock the call would rest on is not supported (ASSUMED).
_GUARD_STATUS = {"count_dealer_clock_unvalidated": "ASSUMED", "loser_clock_unsupported": "ASSUMED",
                 "winner_offense_not_in_clock": "UNMODELLED", "loser_offense_unrecorded": "UNMODELLED",
                 "loser_offense_could_close_gap": "UNMODELLED"}


def _try_deterministic(matchup: Matchup):
    """(Forecast|None, note_suffix) -- see _try_deterministic_ex (this is it without the provenance)."""
    fc, note, _prov = _try_deterministic_ex(matchup)
    return fc, note


def _try_deterministic_ex(matchup: Matchup):
    """(Forecast|None, note_suffix, provenance|None). Assumes `_type1_classifiable(matchup)`
    already returned True. None -> the law abstained (gatot_abstain) or
    raised; `note_suffix` is a short "(deterministic law abstained: ...)"
    clause the caller appends to whatever engine_note the turn/general path
    produces. Never raises -- every failure mode is converted to the abstain
    return so a bug here can only ever fall back to the pre-6.8 behavior,
    never break `predict()`.

    Stage 8R R1 (2026-10-02): the law call is `api.predict_lab_battle` -- the lab engine, the turn-by-turn
    simulation of the measured law -- instead of the closed form `api.predict_deterministic_battle`.  The
    classification, the guards, the coin-flip relabel, the notes and every Forecast field are unchanged; the
    lab engine's provenance summary rides on the Forecast (`Forecast.provenance`, not serialized) and is
    returned for the abstain path, with the router's own guards recorded as rules.

    RULE A (eval-R1 condition 2): every abstain reason is read from the two independent clocks the note
    quotes -- the winner the guards judge is the side whose clock kills first, and a naive race into a Gatot
    target abstains when its clock is the shorter one (bridge.clock_reading).  The two-sided HP-mode battle
    answers where it agrees with them (always, one unit a side); where several units make it disagree, its
    verdict is a provenance flag, not the note."""
    prov = None
    try:
        own_unit, own_cls, own_n, own_kit = _army_for_side(matchup.own)
        enemy_unit, enemy_cls, enemy_n, enemy_kit = _army_for_side(matchup.enemy)
        own_is_attacker = matchup.own_is_attacker
        if own_is_attacker:
            att_unit, att_cls, att_n, att_kit = own_unit, own_cls, own_n, own_kit
            def_unit, def_cls, def_n, def_kit = enemy_unit, enemy_cls, enemy_n, enemy_kit
        else:
            att_unit, att_cls, att_n, att_kit = enemy_unit, enemy_cls, enemy_n, enemy_kit
            def_unit, def_cls, def_n, def_kit = own_unit, own_cls, own_n, own_kit

        from . import api          # deferred: api imports this module at load time
        from wos_sim.formula_research.lab_engine import bridge
        res = api.predict_lab_battle(
            [att_unit], [def_unit], att_kit=att_kit or None, def_kit=def_kit or None,
            count_law="linear_unless_gatot")
        prov = res.get("provenance")
        lab_notes = _lab_notes(matchup, {"own": own_kit, "enemy": enemy_kit})

        if res["winner"] == "uncertain":
            abstain = (res.get("meta") or {}).get("gatot_abstain") or {}
            flag = abstain.get("flag", "unmodeled")
            clocks = ""
            if lab_notes and res.get("att_deaths") and res.get("def_deaths"):
                # the two clocks are the lab ladders' observable: show them even though no winner is called
                clocks = _clocks_note(res, "a naive lower bound: the Gatot shield is not modelled")
            return None, f"(deterministic law abstained: {flag}{clocks})", prov

        turns = res["turns"]
        # NO VALIDATED WINNER where the winner call rests on the LOSING side's own clock and that clock is not
        # supported.  The winner's clock (the loser's death) is kept in the note either way.
        unsupported = _unsupported_winner(res, att_n, def_n, att_kit, def_kit)
        if unsupported is not None:
            flag, why = unsupported
            bridge.add_rule(prov, f"router validity guard: {flag} (no validated winner)",
                            _GUARD_STATUS.get(flag, "ASSUMED"))
            return None, f"(deterministic law abstained: {flag}{_clocks_note(res, why)})", prov
        t_att = res["att_deaths"][-1][0]
        t_def = res["def_deaths"][-1][0]
        denom = max(t_att, t_def)
        gap = abs(t_att - t_def) / denom if denom > 0 else 0.0
        coin_flip = gap <= COIN_FLIP_GAP

        # losses: the answered reading's casualties up to the answered turn (R1: the two-sided battle's,
        # identical to the closed form's timelines on every input the router answers -- one unit a side)
        att_lost = sum(1 for t, _cls in res.get("answer_att_deaths", res["att_deaths"]) if t <= turns)
        def_lost = sum(1 for t, _cls in res.get("answer_def_deaths", res["def_deaths"]) if t <= turns)
        winner_tag = "A" if res["winner"] == "attacker" else "D"
        record = RunRecord(
            winner=winner_tag, turns=turns,
            attacker_start={_TROOP_ENUM[att_cls]: att_n},
            defender_start={_TROOP_ENUM[def_cls]: def_n},
            attacker_incap={_TROOP_ENUM[att_cls]: att_lost},
            defender_incap={_TROOP_ENUM[def_cls]: def_lost})

        law_version = (res.get("meta") or {}).get("law_version", "stage6.7")
        winner_word = res["winner"]     # "attacker" | "defender"
        note = _note(law_version, winner_word, turns, coin_flip=coin_flip, gap=gap)
        if lab_notes:
            note += " Lab extension 2026-10-02: " + "; ".join(lab_notes) + "."

        if coin_flip:
            fc = summarize(
                [record], own_is_attacker=own_is_attacker,
                engine_model_error=LAW_MODEL_ERROR, engine_path="deterministic_law",
                engine_note=note, stochastic=False, calibrated=True,
                near_even=True, confidence="coin_flip", win_prob_override=0.5)
            if prov is not None:
                prov["flags"] = sorted(set(prov["flags"]) | {
                    "display: coin_flip (clock gap <= COIN_FLIP_GAP 0.10; display policy unchanged until R5)"})
        else:
            fc = summarize(
                [record], own_is_attacker=own_is_attacker,
                engine_model_error=LAW_MODEL_ERROR, engine_path="deterministic_law",
                engine_note=note, stochastic=False, calibrated=True,
                near_even=False, confidence="validated")
        fc.provenance = prov
        return fc, "", prov
    except Exception as e:                                   # noqa: BLE001
        return None, f"(deterministic law abstained: exception:{type(e).__name__})", prov
