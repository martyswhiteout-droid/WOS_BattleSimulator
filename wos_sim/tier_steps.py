"""Measured tier steps above T10 (2026-10-17 / 2026-10-19 lab battles; one source of truth for both engines).

The displayed base stats of T11 and T12 troops (`troop_catalog.troop_base_stats`: the T11 Fire Crystal ladder, and
T12 = T11 + 3 on every stat) OVER-PROMISE what the troops do in battle. Measured on the whale's Fire Crystal 10 troops,
one troop at a time, in the lab (data: `wos_sim/data/experiments/Lab tests for the eight open gaps/`, GAME_RULES.md
section 6v "Round 3 of the gap tests", register rows 32-36):

  * how hard a troop HITS (the Attack x Lethality side of the law) and how hard it is to KILL (the Defense x Health side)
    each step up by about x1.17 to x1.18 per tier above T10, in every class, where the displayed stats promise x1.19 to
    x1.36;
  * so an engine must NOT take the displayed T11 / T12 bases at face value. Both engines use the T10 base of the troop's
    class and Fire Crystal level, and multiply by the net step below.

Each step is the NET ratio of the battle quantity (troops removed per turn as a dealer; turns survived as a victim),
T11 / T10 and T12 / T11, with the chance rows (Crystal Gunpowder, Crystal Lance kills) and the Infantry's share taken
out as GAME_RULES 6v records. Labels:
  MEASURED   no chance element and no model assumption touches the ratio (Infantry dealers, test 1C: the whale's single
             Infantry with Gatot against Colonel Mueller's 5,000 T1 Infantry, 1,500 / 1,423 / 1,203 turns).
  SUPPORTED  the ratio depends on a reading the lab has not separated yet. Marksman and Lancer cells (see `CONDITION`):
             the dealer values on the Infantry's share in a two-troop army (the lab engine's pooling rule C: sqrt(2) x
             its lone rate; the alternative reading "as alone" is `alt`), the victim values on Mueller's output falling
             as the SQUARE ROOT of his standing count (rule C again; the alternative "linear" reading is `alt`). The
             Infantry VICTIM cells do not rest on rule C (Mr Garvey's garrison loses nothing in 1G): they are SUPPORTED
             for the chance element on the whale's Infantry (Crystal Shield's flat block; T12 `alt` 1.119 if it swallows
             whole hits). The settling battles are named in `CONDITION`.
No value here is fitted to a real army battle; every number is a lab ratio. Never tune these to the 13 real battles.
"""
from __future__ import annotations

CLASSES = ("Infantry", "Lancer", "Marksman")
TOP_MEASURED_TIER = 12          # the whale fields T10, T11, T12; nothing above exists in the game today
TABLE_TIER = 10                 # the last tier whose displayed base the engines take at face value

#: the one unsettled assumption behind every SUPPORTED value (2026-10-19)
CONDITION = (
    "rule C of the lab engine (lab_engine/pooling.py): a side's output scales as the square root of its standing count, "
    "normalised to the side's starting total. Settling battles (sheet EXPERIMENT_GAP_TESTS_2026-10-12.md version 12): "
    "test 12: the whale's T12 Infantry AND T10 Infantry together with Gatot 5/5/5, a normal attack on Colonel "
    "Mueller's 5,000 with no hero: about 495 turns if a second troop lifts both (rule C), about 700 if each hits as "
    "alone (4.16 + 3.00 removed a turn); test 13: the whale's T10 Lancer alone against Mueller's 2,500 (not 5,000) "
    "with Gatot 2/2/2: about 440 turns under the square-root law, about 620 under the linear law. Until then the "
    "`alt` values are the other reading.")

#: (class, "dealer" | "victim") -> {tier: {"value": net step over the tier below, "status", "alt": the other reading
#: (None when there is none), "source": battles and folder}}
STEPS = {
    ("Infantry", "dealer"): {
        11: {"value": 1.172, "status": "MEASURED", "alt": None,
             "source": "1C-1 / 1C-2 (B00007 / B00008, 2026-10-17): kills per turn 2.997 (capped at 1,500 turns, "
                       "4,496 removed) -> 3.514; chance-free (the dealer is never hit)"},
        12: {"value": 1.183, "status": "MEASURED", "alt": None,
             "source": "1C-2 / 1C-3 (B00008 / B00009): 3.514 -> 4.156 per turn; displayed Attack x Lethality 1.351"},
    },
    ("Marksman", "dealer"): {
        11: {"value": 1.168, "status": "SUPPORTED", "alt": 1.151,
             "source": "1F-1 / 1F-2 (B00036 / B00037, 2026-10-19): the whale's T12 Infantry + one Marksman, 241 -> 216 "
                       "turns; Crystal Gunpowder kills and the Infantry's share (rule C: 5.87 a turn; alt 4.15 as alone) "
                       "taken out; FC7 1B read 1.235 raw"},
        12: {"value": 1.169, "status": "SUPPORTED", "alt": 1.128,
             "source": "1F-2 / 1F-3 (B00037 / B00038): 216 -> 162 turns with Starfire's average x1.251 over the T12 "
                       "Marksman's battle divided out (slope band +-3.8 %); displayed 1.222"},
    },
    ("Lancer", "dealer"): {
        11: {"value": 1.180, "status": "SUPPORTED", "alt": 1.143,
             "source": "1H-1 / 1H-2 (B00042 / B00043, 2026-10-19): the whale's T12 Infantry + one Lancer, 368 -> 334 "
                       "turns; Crystal Lance kills and the Infantry's share taken out (rule C; alt as alone)"},
        12: {"value": 1.172, "status": "SUPPORTED", "alt": 1.141,
             "source": "1H-2 / 1H-3 (B00043 / B00044): 334 -> 297 turns; displayed 1.235"},
    },
    ("Infantry", "victim"): {
        11: {"value": 1.180, "status": "SUPPORTED", "alt": None,
             "source": "1G-1 / 1G-2 (B00039 / B00040, 2026-10-19): the whale's single Infantry, no hero, against Mr "
                       "Garvey's garrison (it loses nothing: no attrition): 122 -> 144 turns; Crystal Shield's flat "
                       "block moves this by under 0.4 %"},
        12: {"value": 1.174, "status": "SUPPORTED", "alt": 1.119,
             "source": "1G-2 / 1G-3 (B00040 / B00041): 144 -> 169 turns; alt 1.119 if Crystal Shield's 36-damage block "
                       "swallows whole hits (OPEN); displayed Defense x Health 1.230"},
    },
    ("Marksman", "victim"): {
        11: {"value": 1.172, "status": "SUPPORTED", "alt": 1.147,
             "source": "1E-1 / 1E-2 (B00033 / B00035, 2026-10-19): the whale's single Marksman against Mueller's 5,000 "
                       "with Gatot 2/2/2, 251 -> 301 turns, Mueller losing 1,004 / 1,399: square-root attrition (alt "
                       "linear); FC7 1A (B00002 / B00027) 1.174"},
        12: {"value": 1.182, "status": "SUPPORTED", "alt": 1.080,
             "source": "1D-R1 / 1D-R2 (B00028 / B00029, 2026-10-18, both under the state buff): 284 -> 374 turns, "
                       "Mueller losing 1,323 / 3,279 with the T12 battle's losses growing with Starfire; alt linear; "
                       "displayed 1.314"},
    },
    ("Lancer", "victim"): {
        11: {"value": 1.179, "status": "SUPPORTED", "alt": 1.163,
             "source": "1I-1 / 1I-2 (B00045 / B00046, 2026-10-19): the whale's single Lancer against Mueller's 5,000 "
                       "with Gatot 2/2/2, 311 -> 364 turns, Mueller losing 660 / 906: square-root attrition (alt linear)"},
        12: {"value": 1.185, "status": "SUPPORTED", "alt": 1.160,
             "source": "1I-2 / 1I-3 (B00046 / B00047): 364 -> 438 turns, Mueller losing 906 / 1,296; displayed 1.314"},
    },
}


def step(cls: str, tier: int, role: str) -> float:
    """The net step of ONE tier (tier over tier - 1) for `cls` as `role` ("dealer" | "victim"); 1.0 at or below T10."""
    if tier <= TABLE_TIER:
        return 1.0
    cells = STEPS[(cls, role)]
    if tier not in cells:
        raise ValueError(f"{cls} T{tier}: no measured {role} step (measured up to T{TOP_MEASURED_TIER})")
    return cells[tier]["value"]


def factor(cls: str, tier: float, role: str) -> float:
    """The cumulative factor over the T10 base for `cls` at `tier` as `role`: the product of the steps from T11 up to
    `tier`; a half tier (10.5, 11.5: production's formation inputs) takes the geometric mean of the step it sits in."""
    if tier <= TABLE_TIER:
        return 1.0
    whole, frac = int(tier), tier - int(tier)
    out = 1.0
    for t in range(TABLE_TIER + 1, whole + 1):
        out *= step(cls, t, role)
    if frac:
        out *= step(cls, whole + 1, role) ** frac
    return out


def provenance(cls: str, tier: int, role: str) -> dict:
    """The table cell (value, status, alt, source) for a tier above T10, for an engine's provenance record."""
    return dict(STEPS[(cls, role)][tier])
