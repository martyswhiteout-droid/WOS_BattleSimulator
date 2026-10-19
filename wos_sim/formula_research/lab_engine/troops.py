"""Stage 8R / R4 -- troop skills and the T12 tier-3 skills in lab_engine (design v2.1 s.5 row R4: M1-M4, M7, A9).

Not wired to army battles.  Every number is READ from a source, none is written here:
  * chances and amounts  wos_sim.troop_catalog.TROOP_SKILL_CATALOG (the game text, GAME_RULES s.5);
  * receivers            the game text (GAME_RULES s.5: "for damage effects the TARGET class, for Defense the
                         ATTACKER class"; .claude/skills/wos-battlereport-ingestion/references/troop-passives.md);
  * streams              STAGE7A_REPORT s.4.2 / docs/PROC_CATALOG.md s.2a;
  * T12                  wos_sim.t12 (tooltips, GAME_RULES s.6e): per-level values, the 5-turn battle-start window,
                         the Starfire ramp, the level clamp 24 (owner cap).
Unlocks: Ambusher / Volley / Bands of Steel at T7 (by the stack's tier); the crystal families by FC, ACCOUNT-gated
(GAME_RULES s.6l, PROC_CATALOG s.0: "once an account has FC, its FC skills proc for ALL troop tiers"; the army
engine opens them at tier >= 10 only -- a difference, flagged), the highest unlocked version per family
(troop_catalog.active_troop_skills).

PASSIVES (static: they change the per-unit clock t_unit = K D_t H_t / (A_d L_d) G_w G_l, linear in each stat)
  Master Brawler / Charge / Ranged Strike   the T1 counters.  They enter ONCE, through the K cell: the three
      counter K cells were measured on T1 instruments of the counter pair and carry the passive (RATCHET RULE 2,
      `cell_passives`), so the engine never multiplies them again -- no battle gets x1.21 (M1).  A counter pair
      whose K cell did not carry it (none in the frozen tables) would get it here, once.  The two FACTORISED K
      cells (Lan->Lan, MM->Lan, design 4.3) are not counter pairs: nothing is added to them; whether the frozen
      factorisation absorbed the counters of its source cells is design L5 (T5a / T5c, R6) -- R4 moves no cell.
  Bands of Steel (Infantry T7+)   Defense +10 % when the ATTACKER is a Lancer (text: "Defense against Lancers";
      the army engine gave it to the side's own Lancers, M2): t_unit x 1.10 on a Lancer -> T7+ Infantry pair.
  Body of Light I / II (Infantry FC8 / FC10)   Infantry Defense +4 / 6 % (text: Infantry only; the army engine
      gave it to all three classes, M3): t_unit x 1.04 / 1.06 on an Infantry target.
  Flame Charge I / II (Marksman FC8 / FC10)   "basic attack +4 / 6 %", read as ATTACK -- the catalog's encoding,
      ADOPTED (the other reading, normal-attack damage dealt, differs only on hero skill packets): t_unit / 1.04.
  Each is a face-value factor of its own (the army engine's troop pile, ADOPTED) and is SKIPPED when a cell the
  clock uses already carries it (`cell_passives`: read from each frozen cell's own source rows; "carries" = was
  ACTIVE there -- a conditional passive whose condition never arose in the rows, e.g. Bands of Steel in G_l
  Infantry T7-T10, whose rows are T1 Infantry striking the T7-T10 Infantry, is not inside the cell).

PROCS (chance events; a battle with any unlocked proc is Type 2, a distribution; CRN: one RNG stream per
(seed, side, CLASS, skill), so a run is replayable and two configurations share their draws).  An attack event is
a CLASS's (STAGE7A convention A1, one attack event per class per turn): the stacks of a class share its events and
rolls (split invariance), and a proc reaches the stacks that have the skill.
  Ambusher (Lancer T7+)   p 0.20 per own Lancer attack event (stream MEASURED, STAGE7A s.4.2).  OWNER RULE
      (GAME_RULES s.4, 2026-10-01): an EXTRA attack by the whole stack on the enemy Marksmen; the stack's normal
      attack on the front still happens (also when the Marksmen ARE the front: GAME_RULES rule 4 "still procs").
      Branch `ambusher="redirect"`: the normal attack goes to the Marksmen instead.  Magnitude (the whole stack's
      normal attack) unmeasured (A12; lab test T4b, design v2.2).
      NO ENEMY MARKSMEN STANDING (eval-R4 condition 1, DECIDED; `ambush_target`): the strike lands on the REARMOST
      standing class (absorption order Infantry -> Lancer -> Marksman), ASSUMED -- a generalisation of the text
      ("bypassing the front line"), measured only where Marksmen stand; named in provenance whenever it is not the
      Marksmen.  Branches `ambusher_no_mm="front"` (the normal target) and `"none"` (nowhere).  RAW_07 CONTRADICTS
      "none": its attacker's Ambusher killed 12,584 in 7 procs against a side that deploys no Marksmen.
  Received-hit procs (Crystal Shield, Incandescent Field) roll for the class an attack event STRIKES; the part of
      an event that flows on to the next class in the same turn (R3 overflow) carries no roll of its own (ASSUMED).
  Volley (Marksman T7+)   p 0.10 per own Marksman attack event (stream MEASURED 2026-10-17: one roll per class per
      turn, not per troop -- STREAMS): a literal SECOND attack event (owner-confirmed, troop_catalog): another normal
      attack on the front, which re-rolls the Marksman's per-strike proc (Crystal Gunpowder) and advances the hero
      channels' attack counters.  The re-roll is OPEN, disfavoured (2026-10-19, seven Marksman battles: 304 Gunpowder
      procs in 1,060 turns with 106 Volley procs; -2.9 sigma with the re-roll, -0.9 sigma with one roll a turn, p 0.30;
      STREAMS); unchanged.
  Crystal Lance I / II (Lancer FC3 / FC5)   p 0.10 / 0.15 per own Lancer attack event (stream ASSUMED): that
      attack deals double damage (x (1 + 1.0)), its Ambusher strike included.
  Crystal Gunpowder I / II (Marksman FC3 / FC5)   p 0.20 / 0.30 per own Marksman attack event (stream MEASURED
      2026-10-17: one roll per class attack event, not per troop -- STREAMS; its size ASSUMED, the Kills-row clue
      there): that attack x (1 + 0.5); with Flame Charge's extra (FC8 / FC10: +25 / 37.5 % while Gunpowder is
      active) x (1 + x) on the same attack (damage increases multiply, A3 ADOPTED).  Gunpowder I exists only in
      troop_catalog (PROC_CATALOG s.2c divergence 1): flagged.
  Crystal Shield I / II (Infantry FC3 / FC5)   p 0.25 / 0.375 per RECEIVED attack event (stream MEASURED 2026-10-17
      against one attacking class: one roll per turn for the whole class, not per troop -- STREAMS):
      offsets 36 DAMAGE (not troops: the army engine took 36 troops, M4).  CONVERSION -- NOT IDENTIFIED BY THE
      LAW: the law fixes only the ratio t_unit = K D_t H_t G_w G_l / (A_d L_d).  This layer reads the numerator
      as a troop's pool in damage units, so 36 damage is 36 / (K D_t H_t G_w G_l) = 36 / (t_unit A_d L_d) of one
      struck troop per hit (never below 0).  Moving K G_w to the dealer's side instead changes the offset by
      K G_w, 12.5-567x across the K cells: the split is ASSUMED.  Negligible at army scale (10^-7 - 10^-6 troops a
      hit in the 13 real battles); decisive only in a shield lab test.
      Body of Light's extra 10 / 15 % "damage reduction while Crystal Shield is active" is a damage-taken cut on
      that hit, pooled in the one divisor: SUPPORTED (GAME_RULES s.6u: one divisor for cuts active together is
      SUPPORTED, chosen after H01-H10; the divide form of a single cut is MEASURED).
  Incandescent Field I / II (Lancer FC8 / FC10)   p 0.10 / 0.15 per received attack event (ASSUMED): that hit
      x 0.5 ("half damage", ADOPTED; the army engine's divisor reading 1 / 1.5 is the alternative, A11).

T12 (the side's levels per skill, clamped 24; battle start, 5 turns; Starfire ramps every 5 turns), POOLED with
the other cuts of the same channel (M7, A9; as 6a1a208 pooled the hero cuts):
  Meridian Phalanx   own Infantry damage taken -1 % x L: a damage-taken cut pooled in the ONE divisor (SUPPORTED,
                     GAME_RULES s.6u; the single-cut divide form is MEASURED); own Marksman damage dealt +1 % x L: an
                     increase (product, ADOPTED).
  Indomitable Wall   enemy damage inflicted -0.6 % x L: a cut in the enemy's damage-dealt divisor (ADOPTED).
  Starfire           own Marksman damage dealt +0.5 % x L per 5-turn tick: an increase (SUPPORTED 2026-10-18: test 6,
                     B00030 / B00031, a normal attack -- the long battle's Marksman damage ran x1.204 of the short's
                     with Crystal Gunpowder's kills out, x1.200 predicted; register row 34).
With the R2 hero channels the T12 rows go into the channels' modifier sums (heroes.Channels.extra_rows), so they
pool with the hero cuts; without them the same sums are formed here.
"""
from __future__ import annotations

import random
from fractions import Fraction

from wos_sim import t12 as t12_mod
from wos_sim.models import TroopType
from wos_sim.troop_catalog import TROOP_SKILL_CATALOG, active_troop_skills

#: the T1 counter passive of each dealer class and the class it counters (game text, GAME_RULES s.5)
COUNTERS = {"Infantry": ("Master Brawler", "Lancer"), "Lancer": ("Charge", "Marksman"),
            "Marksman": ("Ranged Strike", "Infantry")}
#: the skill families the layer models, by their catalog name prefix
FAMILIES = ("Master Brawler", "Charge", "Ranged Strike", "Bands of Steel", "Body of Light", "Flame Charge",
            "Ambusher", "Volley", "Crystal Lance", "Crystal Gunpowder", "Crystal Shield", "Incandescent Field")
#: proc stream and its status (STAGE7A_REPORT s.4.2, PROC_CATALOG s.2a).  In this layer an "own attack event" is the
#: CLASS's attack, rolled ONCE per class per turn in `begin_turn` (whatever the class's troop count; Volley's second
#: event re-rolls Crystal Gunpowder), and a "received attack event" is one dealer CLASS's event striking the class,
#: rolled once per (dealer class, event) in `received` -- one roll per turn against a single attacking class without
#: Volley or Ambusher.  2026-10-17 (wos_sim/data/experiments/Lab tests for the eight open gaps/TROOP_SKILL_COUNTERS.csv,
#: turns = REPORT_INDEX.csv's Gatot clock; GAME_RULES s.6v "The gap tests of 2026-10-17", gap 5) MEASURED that stream for
#: Volley, Crystal Gunpowder and Crystal Shield: one roll per class attack (or received attack) per turn, not per troop
#: (five or ten Marksmen, three or one Infantry, the same rate per turn).  Every count is binomially consistent with
#: the catalog's p (z against p over the battle's rolls; none beyond 3 sigma, so no p is flagged and none changed).
#: B00010 / B00011 (1D, unusable: turns unknown) and B00021 / B00022 (no Gatot clock) are not tested.
STREAMS = {
    "Ambusher": ("own attack events", "MEASURED",
                 "STAGE7A s.4.2: 76 triggers over 14 report sides, consistent with 0.20 per own Lancer strike"),
    "Volley": ("own attack events", "MEASURED",
               "one roll per Marksman CLASS attack, i.e. per turn, not per troop (2026-10-17, TROOP_SKILL_COUNTERS.csv; "
               "p 0.10): B00002 (five FC7 T10 Marksmen) 5 in 67 turns = 0.075 a turn, z -0.69; B00004 (ten) 16 in 153 = "
               "0.105, z +0.19; B00006 (ten) 5 in 63 = 0.079, z -0.55; pooled 26 in 283 = 0.092, z -0.46; earlier "
               "STAGE7A s.4.2: consistent (6 triggers, 2 sides; weak N)"),
    "Crystal Lance": ("own attack events", "ASSUMED", "PROC_CATALOG s.2a: own_class_strikes (assumed)"),
    "Crystal Gunpowder": ("own attack events", "MEASURED",
                          "one roll per Marksman CLASS attack event -- per turn, plus Volley's second event -- not per "
                          "troop (2026-10-17, TROOP_SKILL_COUNTERS.csv; Crystal Gunpowder II, p 0.30): B00002 17 in 67 "
                          "turns (+ 5 Volley events) = 0.254 a turn, z -1.18; B00004 45 in 153 (+ 16) = 0.294, z -0.96; "
                          "B00006 17 in 63 (+ 5) = 0.270, z -0.90; pooled 79 in 283 turns, z -1.70 with Volley's re-roll "
                          "and -0.77 without it (the re-roll is not separated).  Round 3 (2026-10-19, pooled over seven "
                          "Marksman battles): 304 procs in 1,060 turns with 106 Volley procs -- 0.261 per roll if "
                          "Volley's second event re-rolls Gunpowder (304 in 1,166 rolls, -2.9 sigma against the "
                          "catalog's p = 0.30: DISFAVOURED), 0.287 a turn if Gunpowder rolls once per turn (-0.9 sigma: "
                          "fits); OPEN, the engine's re-roll and p are unchanged.  Magnitude note (no engine change): each "
                          "proc has its own Kills row, 1.02-1.05 times Aisling S3's kills per firing (B00004 3.956 / 3.863 "
                          "= 1.024, B00006 9.941 / 9.429 = 1.054); if the row credits the +50 % alone the face value would "
                          "read 1.20 (32 % x 1.30 for Aisling S3 L4 with S2), 1.32 with S2's pile on its turns: OPEN.  "
                          "Earlier: PROC_CATALOG s.2a (assumed); STAGE7A s.4.6 'gun' rows 0.28-0.39 per MM strike"),
    "Crystal Shield": ("received attack events", "MEASURED",
                       "one roll per RECEIVED attack event of the class, not per troop: against one attacking enemy class "
                       "(T1 Infantry, no Volley / Ambusher) one roll per turn (2026-10-17, TROOP_SKILL_COUNTERS.csv; "
                       "Crystal Shield II, p 0.375): Mr Garvey's three FC Infantry 0.37-0.40 a turn in the 17 October "
                       "standard set-up (S0 B00003 90 in 231, z +0.46; 3A / 3B / 3C 235 / 189 / 118 in 607 / 502 / 304; "
                       "4 60 in 162; 8A / 8B / 8C 70 / 79 / 67 in 186 / 197 / 178), the whale's one FC10 Infantry "
                       "565 / 533 / 437 in 1,500 / 1,423 / 1,203 (B00007-B00009); every count of the 15 battles with a "
                       "turn count within 3 sigma (largest B00004 70 in 153, z +2.11); pooled 2,573 in 6,807 turns = 0.378, "
                       "z +0.51; two attacking enemy classes (two events a turn) not separated.  Earlier: PROC_CATALOG "
                       "s.2a (assumed); STAGE7A s.4.6 'fiery gate' rows exceed 1 per turn, identity open"),
    "Incandescent Field": ("received attack events", "ASSUMED", "PROC_CATALOG s.2a (assumed)"),
}
T12_SKILL = {"Infantry": "indomitable_wall", "Lancer": "meridian_phalanx", "Marksman": "starfire"}
CLASSES = ("Infantry", "Lancer", "Marksman")
#: a received hit on which no received-hit proc fired
NO_PROC = {"cut": 0.0, "half": None, "offset": None}


def family(name: str) -> str:
    return next(f for f in FAMILIES if name.startswith(f))


def stack_skills(cls: str, tier, fc) -> list:
    """The troop skills one stack has: T1 / T7 by its tier, the crystal families by its (account) FC, the highest
    unlocked version per family (troop_catalog.active_troop_skills)."""
    out = []
    for s in active_troop_skills(TroopType(cls), int(fc or 0)):
        if s.unlock.startswith("T") and (tier or 0) < int(s.unlock[1:]):
            continue                                          # a tier skill above the stack's tier
        out.append(s)
    return out


def _skill(skills, fam, requires=False):
    for s in skills:
        if family(s.name) == fam and bool(s.requires) == requires:
            return s
    return None


# =========================================================================== RATCHET RULE 2: what each cell carries
def _active_passives(dealer: dict, target: dict) -> frozenset:
    """The PASSIVES active when `dealer` (a corpus class dict) strikes `target`: the counter of the pair, Bands of
    Steel (Lancer -> T7+ Infantry), Body of Light (FC8+ Infantry target), Flame Charge (FC8+ Marksman dealer)."""
    out = set()
    d_cls, t_cls = dealer["cls"], target["cls"]
    name, prey = COUNTERS[d_cls]
    if prey == t_cls:
        out.add(name)
    if d_cls == "Lancer" and t_cls == "Infantry" and _skill(stack_skills(t_cls, target.get("tier"),
                                                                         target.get("fc")), "Bands of Steel"):
        out.add("Bands of Steel")
    if t_cls == "Infantry" and _skill(stack_skills(t_cls, target.get("tier"), target.get("fc")), "Body of Light"):
        out.add("Body of Light")
    if d_cls == "Marksman" and _skill(stack_skills(d_cls, dealer.get("tier"), dealer.get("fc")), "Flame Charge"):
        out.add("Flame Charge")
    return frozenset(out)


_CELL_PASSIVES = None


def _roles(key: str, att: dict, dfn: dict, winner: str):
    """(dealer, target) class dicts of one source row FOR cell `key`, or None when the row does not measure the cell's
    own pair (a factorisation source of a gap-filled K cell).  K A->B: the side of class A deals to the side of class
    B (a mirror pair: the winner deals, its clock is the one the row records); G_w C Tk: the side of class C at tier k
    deals; G_l C Tk: the side of class C at tier k is struck; any other key (budgets, rules): the winner deals."""
    w, lo = (att, dfn) if winner == "attacker" else (dfn, att)
    kind, _sp, rest = key.partition(" ")
    if kind == "K" and "->" in rest:
        dc, tc = rest.split("->")
        return next(((x, y) for x, y in ((w, lo), (lo, w)) if x["cls"][:3] == dc and y["cls"][:3] == tc), None)
    if kind in ("G_w", "G_l") and " T" in rest:
        cls, tier = rest.rsplit(" T", 1)
        return next(((x, y) for x, y in ((w, lo), (lo, w))
                     if (x if kind == "G_w" else y)["cls"] == cls and str((x if kind == "G_w" else y).get("tier")) == tier),
                    None)
    return w, lo


def cell_passives() -> dict:
    """{cell key: frozenset of the passives ACTIVE in every source row that measures the cell's own pair} -- read from
    the frozen cells' own source rows (lab_engine.sources.registry).  'Carried' means active: a passive whose
    condition never arose in the rows (Bands of Steel without a Lancer attacker) is not inside the cell.  A passive
    active in some of those rows but not all is reported by `cell_passive_conflicts`; rows of other pairs (the
    sources of a factorised K cell) by `cell_factor_sources`."""
    global _CELL_PASSIVES
    if _CELL_PASSIVES is None:
        from wos_sim.formula_research import stage6_tables as t6
        from . import sources
        rows = {r["id"]: r for r in t6._rows()}
        out, conflicts, factor = {}, {}, {}
        for key, ids in sources.registry()["cells"].items():
            sets = []
            for rid in sorted(ids):
                r = rows.get(rid)
                if r is None or r["outcome"].get("winner") not in ("attacker", "defender"):
                    continue
                a, d = r["attacker"].get("classes") or [], r["defender"].get("classes") or []
                if len(a) != 1 or len(d) != 1:
                    continue
                roles = _roles(key, a[0], d[0], r["outcome"]["winner"])
                if roles is None:
                    factor.setdefault(key, set()).update(_active_passives(a[0], d[0]) | _active_passives(d[0], a[0]))
                    continue
                sets.append(_active_passives(*roles))
            if not sets:
                continue
            common = frozenset.intersection(*sets)
            out[key] = common
            if frozenset.union(*sets) != common:
                conflicts[key] = sorted(frozenset.union(*sets) - common)
        _CELL_PASSIVES = (out, conflicts, {k: sorted(v) for k, v in factor.items()})
    return _CELL_PASSIVES[0]


def cell_passive_conflicts() -> dict:
    cell_passives()
    return _CELL_PASSIVES[1]


def cell_factor_sources() -> dict:
    """{cell key: passives active in its source rows of OTHER pairs} -- the rows a factorised K cell was built from
    (information: those passives are not the cell's pair's, design L5)."""
    cell_passives()
    return _CELL_PASSIVES[2]


# =========================================================================== the layer of one battle
class TroopLayer:
    """The troop skills and T12 skills of ONE battle (built per simulate call).

    sides: {"att": _Side, "def": _Side}; t12: {"att": {skill: level}, "def": {...}} (levels already summed over the
    active members; clamped here)."""

    def __init__(self, sides: dict, t12: dict, prov, seed: int = 0, ambusher: str = "extra",
                 incandescent: str = "half", no_mm: str = "rearmost"):
        self.sides, self.prov, self.seed, self.ambusher = sides, prov, seed, ambusher
        self.incandescent, self.no_mm = incandescent, no_mm
        self.skills = {(name, s.idx): stack_skills(s.cls, s.tier, s.fc) for name, side in sides.items()
                       for s in side.stacks}
        self.t12 = {name: {k: t12_mod._clamp(v) for k, v in (t12.get(name) or {}).items() if v}
                    for name in sides}
        self.rngs: dict = {}
        self.triggers: dict = {}            # (side, cls, skill name) -> procs
        self.by_source: dict = {}           # (dealer side, source) -> pools delivered (kill-share diagnostics)
        self.ambush_hits: dict = {}         # (dealer side, struck class) -> [Ambusher strikes landed, pools delivered]
        self.turn = 0
        self.events: dict = {}              # (side, stack idx) -> [(multiplier, tags)] this turn's attack events
        self.ambush: dict = {}              # (side, stack idx) -> multiplier of its Ambusher strike (0 = none)
        self.recv: dict = {}                # (target side, target cls, dealer side, dealer idx, event) -> roll result
        self.procs = any(s.proc_chance for sk in self.skills.values() for s in sk if not s.requires)
        self.t12_on = any(self.t12[n] for n in self.t12)
        self._rules()

    # ------------------------------------------------------------------ static
    @property
    def dynamic(self) -> bool:
        """Something changes turn by turn (a proc can fire, a T12 window runs): no exact jumps."""
        return self.procs or self.t12_on

    def _rules(self):
        prov = self.prov
        seen = {family(s.name) for sk in self.skills.values() for s in sk}
        for fam in ("Ambusher", "Volley", "Crystal Lance", "Crystal Gunpowder", "Crystal Shield", "Incandescent Field"):
            if fam in seen:
                stream, status, src = STREAMS[fam]
                prov.rule(f"troop proc {fam}: chance per {stream}", status, src)
        if "Ambusher" in seen:
            prov.rule("Ambusher: an EXTRA attack of the whole stack on the enemy Marksmen" if self.ambusher == "extra"
                      else "Ambusher (branch): the normal attack goes to the enemy Marksmen", "ADOPTED",
                      "owner rule GAME_RULES s.4 (2026-10-01); magnitude (whole stack) unmeasured, design A12")
        if "Volley" in seen:
            prov.rule("Volley: a literal second attack event (re-rolls Crystal Gunpowder, advances attack counters)",
                      "ADOPTED", "owner-confirmed (troop_catalog comment, GAME_RULES s.5)")
        procs = sorted(seen & {"Ambusher", "Volley", "Crystal Lance", "Crystal Gunpowder", "Crystal Shield",
                               "Incandescent Field"})
        if procs:
            prov.rule("troop procs roll per CLASS attack event (the stacks of a class share it); a received-hit proc "
                      "rolls for the class the event strikes, not for the overflow beyond it", "ASSUMED",
                      "STAGE7A convention A1 (one attack event per class per turn, strikes-cadence self-checks); the "
                      "per-class roll MEASURED 2026-10-17 for Volley, Crystal Gunpowder and Crystal Shield (STREAMS: "
                      "five or ten Marksmen, three or one Infantry, the same rate per turn); the overflow part and "
                      "Crystal Lance / Incandescent Field unmeasured")
            prov.flag(f"Type 2: troop procs unlocked ({', '.join(procs)}) -- this run is ONE CRN draw (seed "
                      f"{self.seed}) of a distribution")
        if "Incandescent Field" in seen:
            prov.rule("Incandescent Field: 'half damage' = the hit x 0.5" if self.incandescent == "half" else
                      "Incandescent Field (branch): a 50 % damage-taken cut in the one pooled divisor", "ADOPTED",
                      "game text (troop_catalog); the other reading is design A11's open question")
        if "Crystal Shield" in seen:
            prov.rule("Crystal Shield: 36 damage = 36 / (K D_t H_t G_w G_l) of a struck troop per hit", "ASSUMED",
                      "design M4: the law fixes only K D H G_w G_l / (A L); the split is not identified (moving K G_w "
                      "to the dealer's side changes the offset 12.5-567x); negligible at army scale")
            prov.flag("Crystal Shield: the damage-to-troops conversion is an assumed split of the law's clock "
                      "(not identified by the law)")
            if any(_skill(sk, "Body of Light", requires=True) for sk in self.skills.values()):
                prov.rule("Body of Light's extra cut on a shielded hit pooled in the one damage-taken divisor",
                          "SUPPORTED", "GAME_RULES s.6u: pooling SUPPORTED (chosen after H01-H10); the single-cut "
                          "divide form MEASURED")
        if any(s.name.startswith("Crystal Gunpowder I") and not s.name.startswith("Crystal Gunpowder II")
               for sk in self.skills.values() for s in sk):
            prov.flag("Crystal Gunpowder I: 20 % / +50 % stated only in troop_catalog.py (PROC_CATALOG s.2c divergence)")
        if seen & {"Body of Light", "Flame Charge"}:
            prov.flag("Body of Light / Flame Charge extras: magnitudes only in troop_catalog.py + GAME_RULES s.5 "
                      "(PROC_CATALOG s.2c divergence 2)")
        if any(s.unlock.startswith("FC") for sk in self.skills.values() for s in sk):
            prov.flag("FC troop skills opened by the account's FC at every tier (GAME_RULES s.6l); the army engine "
                      "opens them at tier >= 10 only")
        if self.t12_on:
            prov.rule("T12 damage-taken cut (Meridian Phalanx, own Infantry) pooled in the one divisor", "SUPPORTED",
                      "GAME_RULES s.6u: one divisor for cuts active together SUPPORTED (chosen after H01-H10); the "
                      "single-cut divide form MEASURED (AV01-AV03); values: tooltips, GAME_RULES s.6e")
            prov.rule("T12 enemy damage-dealt cut (Indomitable Wall) in the enemy's pooled divisor", "ADOPTED",
                      "damage-dealt cuts divide by symmetry (design A3 / M7)")
            prov.rule("T12 Marksman damage-dealt increases (Meridian Phalanx, Starfire) add in the one damage-dealt "
                      "pile", "ADOPTED",
                      "damage-dealt increases add in one pile (heroes.LabMods, 2026-10-08: MEASURED for copies of one "
                      "joiner skill, R09 / R10; ADOPTED across sources); 5-turn battle-start window, Starfire every 5 "
                      "turns (GAME_RULES s.6e); level clamp 24 (owner cap)")

    def passive_clock_factor(self, d_name: str, dealer, target, cells: tuple) -> float:
        """The factor the PASSIVES put on t_unit(dealer -> target): x (1 + Defense) for a target's defense passive,
        / (1 + Attack) for a dealer's attack passive, / (1 + counter) only if no cell used carries it."""
        t_name = "def" if d_name == "att" else "att"
        d_sk, t_sk = self.skills[(d_name, dealer.idx)], self.skills[(t_name, target.idx)]
        carried = set()
        reg = cell_passives()
        for key in cells:
            carried |= set(reg.get(key, ()))
        f = 1.0
        name, prey = COUNTERS[dealer.cls]
        if prey == target.cls and name not in carried:
            s = _skill(d_sk, name)
            if s is not None:
                f /= 1.0 + s.proc_amount
                self.prov.rule(f"troop passive {name} applied once (its K cell does not carry it)", "ADOPTED",
                               "design 4.3: the counter enters once, through the passive in a factorised cell")
        bands = _skill(t_sk, "Bands of Steel")
        if bands is not None and dealer.cls == "Lancer" and target.cls == "Infantry" and "Bands of Steel" not in carried:
            f *= 1.0 + bands.proc_amount
            self._passive_rule(bands, "Infantry Defense +x when the ATTACKER is a Lancer", "design M2")
        bol = _skill(t_sk, "Body of Light")
        if bol is not None and target.cls == "Infantry" and "Body of Light" not in carried:
            f *= 1.0 + bol.proc_amount
            self._passive_rule(bol, "Infantry Defense +x (Infantry only)", "design M3")
        flame = _skill(d_sk, "Flame Charge")
        if flame is not None and dealer.cls == "Marksman" and "Flame Charge" not in carried:
            f /= 1.0 + flame.proc_amount
            self._passive_rule(flame, "'basic attack +x' read as Marksman ATTACK (the catalog's encoding)",
                               "the other reading, normal-attack damage dealt, differs only on hero packets")
        return f

    def _passive_rule(self, skill, what: str, why: str):
        """Recorded only when the passive changes a clock (so a stack that merely HAS it changes no record)."""
        self.prov.rule(f"troop passive {skill.name}: {what}, a face-value factor of its own", "ADOPTED",
                       f"game text (troop_catalog, GAME_RULES s.5); {why}; the army engine's troop pile")

    # ------------------------------------------------------------------ the turn
    # An ATTACK EVENT belongs to a side's CLASS (STAGE7A convention A1: one attack event per class per turn, validated
    # by its strikes-cadence self-checks), so every roll is per (side, class): the stacks of one class (a mixed-tier
    # class, or one class filed in several stacks) share the event and its rolls, and a proc's effect reaches the
    # stacks that HAVE the skill (Ambusher / Volley at T7+ by the stack's tier; the crystal families by the FC).
    # This keeps the battle split-invariant: the same troops filed in different stacks roll the same events.
    def _rng(self, side: str, cls: str, fam: str) -> random.Random:
        key = (side, cls, fam)
        r = self.rngs.get(key)
        if r is None:
            r = self.rngs[key] = random.Random(f"{self.seed}|{side}|{cls}|{fam}")
        return r

    def _count(self, side, cls, fam, k=1):
        key = (side, cls, fam)
        self.triggers[key] = self.triggers.get(key, 0) + k

    def _class_skills(self, name: str, stacks) -> list:
        """The skills the class's live stacks have between them, one per family (and per `requires`)."""
        out, seen = [], set()
        for s in stacks:
            for sk in self.skills[(name, s.idx)]:
                key = (family(sk.name), bool(sk.requires))
                if key not in seen:
                    seen.add(key)
                    out.append(sk)
        return out

    def _strike(self, side, cls, skills):
        """One attack event of the class: (multiplier, tags) after its Crystal Lance / Gunpowder (+ Flame extra)
        rolls."""
        m, tags = 1.0, []
        lance = _skill(skills, "Crystal Lance")
        if lance is not None and self._rng(side, cls, "Crystal Lance").random() < lance.proc_chance:
            m *= 1.0 + lance.proc_amount
            tags.append(("Crystal Lance", lance.proc_amount))
            self._count(side, cls, "Crystal Lance")
        gun = _skill(skills, "Crystal Gunpowder")
        if gun is not None and self._rng(side, cls, "Crystal Gunpowder").random() < gun.proc_chance:
            m *= 1.0 + gun.proc_amount
            tags.append(("Crystal Gunpowder", gun.proc_amount))
            self._count(side, cls, "Crystal Gunpowder")
            extra = _skill(skills, "Flame Charge", requires=True)
            if extra is not None:
                m *= 1.0 + extra.proc_amount
                tags.append(("Flame Charge", extra.proc_amount))
        return m, tags

    def begin_turn(self, turn: int, paused=None):
        """Roll every own-attack-event proc of every live class (a paused class makes no attack event)."""
        self.turn = turn
        self.events, self.ambush, self.recv = {}, {}, {}
        for name, side in self.sides.items():
            for cls in CLASSES:
                live = [s for s in side.stacks if s.cls == cls and s.n > 0]
                if not live or (paused and paused(name, cls)):
                    continue
                skills = self._class_skills(name, live)
                ev = [self._strike(name, cls, skills)]
                vol = _skill(skills, "Volley")
                if vol is not None and self._rng(name, cls, "Volley").random() < vol.proc_chance:
                    self._count(name, cls, "Volley")
                    ev.append(self._strike(name, cls, skills))           # the second event re-rolls Gunpowder
                amb = _skill(skills, "Ambusher")
                if amb is not None and self._rng(name, cls, "Ambusher").random() < amb.proc_chance:
                    self._count(name, cls, "Ambusher")
                    self.ambush[(name, cls)] = ev[0]                     # the event's Crystal Lance doubles it too
                    self._record_ambush_target(name)
                    tgt = self.ambush_target(name)
                    if tgt is not None:
                        self.ambush_hits.setdefault((name, tgt), [0, Fraction(0)])[0] += 1
                self.events[(name, cls)] = ev

    def extra_events(self) -> dict:
        """{(side, cls): extra attack events this turn} (Volley) -- the hero channels' attack counters advance."""
        return {key: len(ev) - 1 for key, ev in self.events.items() if len(ev) > 1}

    @staticmethod
    def _for_stack(own, m, tags):
        """The event's multiplier for one stack: only the procs whose skill the stack has (one FC per class, so in
        practice every stack of a class has the same crystal skills)."""
        m2, t2 = 1.0, []
        for fam, amount in tags:
            if _skill(own, fam, requires=(fam == "Flame Charge")) is None:
                continue
            m2 *= 1.0 + amount
            t2.append((fam, amount))
        return (m, tags) if len(t2) == len(tags) else (m2, t2)

    def n_events(self, name: str, cls: str, ambush: bool = False) -> int:
        if ambush:
            return 1 if (name, cls) in self.ambush else 0
        return len(self.events.get((name, cls), ()))

    def stack_event(self, name: str, s, e: int, ambush: bool = False):
        """Stack s's part of its class's attack event e this turn: (multiplier, tags), or None when the stack takes no
        part (no Volley skill for the second event; the redirect branch moves an ambushed event to the Marksmen).
        `ambush`: the class's Ambusher strike (stacks with the skill)."""
        own = self.skills[(name, s.idx)]
        if ambush:
            ev0 = self.ambush.get((name, s.cls))
            if ev0 is None or _skill(own, "Ambusher") is None:
                return None
            return self._for_stack(own, *ev0)[0], [("Ambusher", None)]
        ev = self.events.get((name, s.cls))
        if ev is None or e >= len(ev):
            return None
        if e > 0 and _skill(own, "Volley") is None:
            return None
        if (e == 0 and self.ambusher == "redirect" and (name, s.cls) in self.ambush
                and _skill(own, "Ambusher") is not None and self.ambush_lands(name)):
            return None
        return self._for_stack(own, *ev[e])

    def ambush_target(self, name: str):
        """The class side `name`'s Ambusher strike lands on this turn, or None.
          * Marksmen standing: the Marksmen (the owner rule's text; the stream is MEASURED, the size A12 is not).
          * No Marksmen standing (eval-R4 condition 1, DECIDED): "rearmost" -- the rearmost STANDING class in the
            absorption order Infantry -> Lancer -> Marksman (ASSUMED: a generalisation of GAME_RULES s.4 "bypassing
            the front line", measured only where Marksmen stand); "front" (branch) -- the normal target; "none"
            (branch) -- nowhere.  RAW_07 CONTRADICTS "none": its attacker's Ambusher killed 12,584 in 7 procs (1,798
            per proc, inside the 693-7,677 of the rows where Marksmen stand) against a side that deploys no Marksmen.
          * None also when the enemy's regime routes no stream to a backline class (the measured duo's tanking, the
            hp_limited branch): flagged.  The redirect branch moves the attack only when this is not None."""
        other = self.sides["def" if name == "att" else "att"]
        standing = [c for c in CLASSES if any(s.cls == c and s.n > 0 for s in other.stacks)]
        if not standing:
            return None
        if "Marksman" in standing:
            cls = "Marksman"
        elif self.no_mm == "rearmost":
            cls = standing[-1]
        elif self.no_mm == "front":
            cls = standing[0]
        else:
            return None
        return cls if (other.regime == "front" or standing == [cls]) else None

    def ambush_lands(self, name: str) -> bool:
        return self.ambush_target(name) is not None

    def _record_ambush_target(self, name: str):
        """Provenance of an Ambusher proc whose strike does not land on standing Marksmen."""
        other = self.sides["def" if name == "att" else "att"]
        mm = any(s.cls == "Marksman" and s.n > 0 for s in other.stacks)
        tgt = self.ambush_target(name)
        if tgt == "Marksman":
            return
        if tgt is not None:
            self.prov.rule("Ambusher with no enemy Marksmen standing: the strike lands on "
                           + ("the rearmost standing class" if self.no_mm == "rearmost" else "the normal target (branch)"),
                           "ASSUMED", "eval-R4 condition 1: a generalisation of GAME_RULES s.4 'bypassing the front "
                           "line', measured only where Marksmen stand; RAW_07 (12,584 Ambusher kills, no Marksmen "
                           "deployed) contradicts the 'none' reading")
            self.prov.flag(f"{name}: Ambusher strike on the {tgt} (no enemy Marksmen standing; '{self.no_mm}' reading)")
        elif not mm and self.no_mm == "none":
            self.prov.rule("Ambusher with no enemy Marksmen standing (branch 'none'): no target", "ASSUMED",
                           "eval-R4 condition 1: CONTRADICTED by RAW_07 (12,584 Ambusher kills, no Marksmen deployed)")
            self.prov.flag(f"{name}: Ambusher fired with no enemy Marksmen standing -- no target under the 'none' "
                           "branch (RAW_07 contradicts it)")
        else:
            self.prov.flag(f"{name}: Ambusher fired against the {other.regime} regime -- its strike is not modelled "
                           "there (R3 front regime, or one class standing)")

    def ambush_mult(self, name: str, s) -> float:
        ev = self.stack_event(name, s, 0, ambush=True)
        return ev[0] if ev is not None else 0.0

    def received(self, t_name: str, t_cls: str, d_name: str, d_cls: str, event) -> dict:
        """The received-hit procs of class `t_cls` for ONE attack event of the dealer CLASS `d_cls` (rolled once per
        event and remembered): Crystal Shield (offset + Body of Light's extra cut) on Infantry, Incandescent Field
        (half) on Lancers.  Rolled only for the class the event strikes (`_troop_inc`)."""
        key = (t_name, t_cls, d_name, d_cls, event)
        hit = self.recv.get(key)
        if hit is not None:
            return hit
        hit = dict(NO_PROC)
        live = [s for s in self.sides[t_name].stacks if s.cls == t_cls and s.n > 0]
        if live:
            skills = self._class_skills(t_name, live)
            shield = _skill(skills, "Crystal Shield")
            if shield is not None and self._rng(t_name, t_cls, "Crystal Shield").random() < shield.proc_chance:
                self._count(t_name, t_cls, "Crystal Shield")
                hit["offset"] = shield.flat_offset
                extra = _skill(skills, "Body of Light", requires=True)
                if extra is not None:
                    hit["cut"] += -extra.proc_amount                   # catalog: -0.10 / -0.15 damage taken
            field = _skill(skills, "Incandescent Field")
            if field is not None and self._rng(t_name, t_cls, "Incandescent Field").random() < field.proc_chance:
                self._count(t_name, t_cls, "Incandescent Field")
                hit["half"] = field.proc_amount                        # catalog: -0.5 ("half damage")
        self.recv[key] = hit
        return hit

    # ------------------------------------------------------------------ T12
    def _lv(self, name, skill):
        return self.t12.get(name, {}).get(skill, 0)

    def t12_rows(self, name: str, turn: int) -> list:
        """[(kind, side whose modifier, class, signed value)] of side `name`'s T12 skills this turn, read from
        wos_sim.t12.side_mods (its window and ramp included): Meridian Phalanx's Infantry damage-taken multiplier
        1 - 0.01 L becomes the CUT 0.01 L (into the one divisor) and its Marksman damage +0.01 L an increase;
        Indomitable Wall's 1 - 0.006 L becomes a cut on the ENEMY's damage dealt; Starfire an increase."""
        out = []
        other = "def" if name == "att" else "att"
        iw, mp, sf = (self._lv(name, "indomitable_wall"), self._lv(name, "meridian_phalanx"),
                      self._lv(name, "starfire"))
        md_mp, idt, eo = t12_mod.side_mods({"indomitable_wall": iw, "meridian_phalanx": mp}, turn)
        md_sf, _idt, _eo = t12_mod.side_mods({"starfire": sf}, turn)
        if idt != 1.0:
            out.append(("dt", name, "Infantry", idt - 1.0))
        if md_mp != 1.0:
            out.append(("dd", name, "Marksman", md_mp - 1.0))
        if md_sf != 1.0:
            out.append(("dd", name, "Marksman", md_sf - 1.0))
        if eo != 1.0:
            for cls in ("Infantry", "Lancer", "Marksman"):
                out.append(("dd", other, cls, eo - 1.0))               # the ENEMY's damage dealt, cut
        return out

    def inject(self, mods, turn: int) -> None:
        """heroes.Channels hook (`extra_rows`): this turn's T12 rows into the channels' modifier sums, so they pool
        with the hero cuts and add to the hero increases in the one damage-dealt pile (heroes.LabMods)."""
        from .heroes import CLS, SIDE
        for name in self.sides:
            for kind, side, cls, v in self.t12_rows(name, turn):
                if kind == "dd":
                    mods.add_dd(SIDE[side], CLS[cls], v)
                else:
                    mods.add_dt(SIDE[side], CLS[cls], v)

    def t12_sums(self, turn: int) -> dict:
        """Without the hero channels: {(side, cls): (dd increase factor, dd cut sum, dt cut sum)} of every T12 row this
        turn, formed exactly as the channels' modifier sums (heroes.LabMods, 2026-10-08: damage-dealt increases ADD in
        one pile, 1 + sum -- ADOPTED for T12 rows; cuts add into one divisor)."""
        out: dict = {}
        for name in self.sides:
            for kind, side, cls, v in self.t12_rows(name, turn):
                prod, ddc, dtc = out.get((side, cls), (1.0, 0.0, 0.0))
                if kind == "dd":
                    if v >= 0:
                        prod += v
                    else:
                        ddc += -v
                else:
                    dtc += -v if v < 0 else 0.0
                out[(side, cls)] = (prod, ddc, dtc)
        return out

    # ------------------------------------------------------------------ diagnostics
    def deliver(self, d_name: str, source: str, pools) -> None:
        self.by_source[(d_name, source)] = self.by_source.get((d_name, source), Fraction(0)) + pools
