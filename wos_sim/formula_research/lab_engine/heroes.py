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
  * the law's damage packets: skill % x that stack's LAW damage on its fire events, NO K_skill.
    The law damage is the normal hit's own -- A x L of the dealer over D x H of the target in the clock, times
    the channel factor (timed stats, damage dealt, damage taken) -- so a burst moves with every one of those
    exactly as the hit does.  For an OWN-EVENT BURST ("X % extra damage" on the class's own attack) the dealer
    side is MEASURED (2026-10-07/08, L01-L12, GAME_RULES s.6v: Aisling S3's Kills row scales with Attack,
    Lethality and damage dealt with exponent 1, the +5 % twins identical: `MEASURED_BURSTS`); the target side
    (the target's Defense x Health divides the burst) is ADOPTED until design test T4d; every other packet
    (another text form, a flat amount) stays ASSUMED (T4).  Packets pool like the attack (the stack's pooled
    clock); ASSUMED (T4).  The one factor a burst carries beyond the hit's own is the extra-damage pile's lift
    (next item); a packet outside that pile carries none.  (A factor on the dealer class's damage -- a stat, the
    damage-dealt pile, a damage-taken factor, the pet-fed pile below -- is part of "the hit's own".)
  * the EXTRA-DAMAGE pile (`EXTRA_DAMAGE_ROWS`, `LabMods.extra_inc`, 2026-10-09, GAME_RULES s.6v "The 1033-turn
    instrument"): the rows worded "X % extra damage every N turns / attacks".  Per (side, class, turn) the members
    that are NOT their own packet -- a kill dash in the report: Aisling S2 -- ADD into one pile P; the class's
    normal attack is x (1 + P), MULTIPLIED with the damage-dealt pile and the damage-taken factors; a member that IS
    its own packet (a Kills row: Aisling S3) is credited e x (1 + P) x its SKILLS-channel factor, i.e. lifted by
    "the other extra rows active that turn".  S2 lifting S3 by 1.30 is MEASURED on two instruments (L01: S3 per
    firing = 24 % x 1.30 of the normal-turn kills; the 1,033-turn G01: 44 % against 32 % x 1.30, the excess the
    attacker's Gatot shield on the normal hits), every other member ADOPTED by its wording.  The S3 credit is the
    burst's own damage: the turn's total is the normal attack x (1 + P) PLUS the credit, so the credits sum to the
    damage (S2's +30 % stays credited to the normal attack, the report's kill dash).  Sonya S1 ("increasing Damage
    by X %") was a member from 3791ac4 to 2026-10-10 (reading B); since 2026-10-11 it is the PET-FED pile (next).
  * the PET-FED pile (`PET_FED_DAMAGE_ROWS`, `LabMods.pet_inc`, `Channels.pet_fed`, 2026-10-11; GAME_RULES s.6v,
    the blocks dated 2026-10-10 and 2026-10-17; ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md row 13): "increasing
    Damage by X %" (Sonya S1) adds its points into a per-(side, class) pile that holds a BASE p, so the class's damage
    is x (1 + p + the pile's rows) / (1 + p) -- the normal hits, an extra attack and, through the credit rule, every
    packet of the class (the Kills-row bursts).  p is a declared input (`SideSpec.pet_component`, a Fraction per
    class: the pile's base on that day); a class without one is read at p = 0 (the rows at face value, an UPPER bound)
    and the battle is flagged unvalidated.  A captain's and a joiner's rows land in the same pile.  SUPPORTED (one
    pile base per day explains every Sonya clock: 0.075 on 2026-10-09, about 0.60 on 2026-10-10).  What p IS stays
    OPEN: it was read on 2026-10-10 / 11 as a component of the captain's PET Lethality bonus (hence the names); that
    identity is REOPENED since 2026-10-17 (the 10 -> 17 October step of the same +53 Marksman Lethality points moved
    the standard battle exactly as the stat panel predicts, the 9 -> 10 October step ran x1.4 beyond it).  The
    burst's ~4 % lag under the clock is OPEN, not fitted.
  * CLASS-TIED skills (`CLASS_TIED_MEASURED`, `tied_classes`, `Channels.untied`, 2026-10-11; register row 22): a skill
    whose own damage packet or attack / strike counter belongs to a class never triggers -- and is not counted -- when
    its side deployed none of that class (MEASURED: C06's Sonya S2 / S3, seven Gordon-led reports' Gordon S1; ADOPTED
    for the others); the army engine's fallback to the captain's class slot is not taken.  A turn-cadenced or chance
    buff without a packet of its own is not tied (Gordon S2 fires with no Lancers in 15 reports).
  * the damage-dealt pile (`LabMods`, 2026-10-08): damage-dealt INCREASES on one (side, class, channel) ADD,
    (1 + sum) / (1 + sum of cuts), where the army engine multiplies them -- MEASURED for copies of one joiner
    skill (R09 / R10), ADOPTED across heroes and the T12 rows; across the captain's and a joiner's rows (Aisling
    S1 + Jasser: x1.2404 on the burst, G04 / G08 2026-10-09) MEASURED.
  * which +damage rows are packets (`is_packet_row`): the army engine's rule, EXCEPT that a row the catalog
    puts on the NORMAL damage channel is not a packet (`NORMAL_CHANNEL_ROWS`, 2026-10-08): an increase on the
    class's normal attack on its turns, credited to that attack -- in the damage-dealt pile (Ligeia S3,
    ASSUMED), or in the extra-damage pile when its text is an extra-damage row (Aisling S2, MEASURED).
  * the EXTRA ATTACK (`EXTRA_ATTACK_SKILLS`, 2026-10-09): Wayne S1 ("all troops launch an extra attack every 4
    turns, dealing 20/40/60/80/100 % damage") is X % of each firing class's NORMAL event on its turns -- the law
    rate x the damage-dealt pile x the damage-taken factors (the counter inside the K cell) x (1 + P), P the
    extra-damage pile's kill-dash members active that turn (2026-10-10: Aisling S2 on the burst turns it lands on;
    the pet-fed factor rides on it too, 2026-10-11, ASSUMED) -- credited to the normal attack, never a packet and
    never a Kills-row burst of its own; the
    catalog's flattened row (Damage Dealt +100 %, every 4 turns, Skills) is read this way.  MEASURED at levels 3
    and 4 (G07 2026-10-09: 0.161 of a normal event per turn against 0.150 plain / 0.165 carrying S2; M09
    More_Joiner_Tests 2026-10-09: 0.216 against 0.200 / 0.220; the bursts x0.988 / x0.995, untouched); the other
    levels by the text's ladder.  Copies ADD BY LEVEL (OPEN): the second copy adds 0.725 / 0.749 of the first (8C
    B00026 / M08, MEASURED twice), three copies 2.96 x one (8E B00049, 2026-10-19); the one reading that fits all five
    battles is additive by level with the copies at L4 / L3 / L5 (two levels never read from a skill page;
    `EXTRA_ATTACK_SKILLS`); never fitted.
  * TARGET CURSES (`TARGET_CURSES`, 2026-10-10): a per-attack chance skill whose text curses THE TARGET ("cursing the
    target, increasing their damage taken by x %": Mia S1) is read by its text -- a target-damage-taken increase --, not
    by the army engine's per-attack guardrail (`pvp_turn_engine._apply_per_attack_row_to_mods`: extra NORMAL damage of
    the rolling class in its damage-dealt pile; unchanged for the army engine).  Each attacking class rolls p on its
    attack event (once per turn: the per-attack-event stream MEASURED for Gregory S2 / Rufus S3, STAGE7A s.4.2,
    ADOPTED); a class that rolled curses the struck class for the REST of the turn (2026-10-17, cross-class coverage,
    the DEFAULT): every later hit on that class that turn -- by the class that rolled and by every friendly class
    attacking after it (the attack order Infantry -> Lancer -> Marksman, `CURSE_COVERAGES`), the normal attack, an
    extra attack, the bursts (the Kills-row credit) -- is x (1 + x), a factor of its own (`LabMods.curse_factor`,
    `Channels.curse`; Gwen S1's kind: it multiplies the damage-dealt pile, the extra-damage pile and the other
    damage-taken factors), applied by the turn loop as an exact Fraction, once however many classes or copies rolled
    (copies share one status: their rolls are unioned); levels by the text's ladder.  With p = 0.5 the Marksmen behind
    the Infantry are cursed on 1 - 0.5^2 = 3 turns in 4 (x1.225 at L3), behind Infantry and Lancers on 7 in 8
    (x1.2625).  The form is MEASURED (More_Joiner_Tests M07 2026-10-09: the burst x1.181 beside Wayne; M06: x1.419 =
    Gwen's x1.20 x 1.18, the product); the cross-class coverage is SUPPORTED for Mia (8A 2026-10-17, B00024: bursts
    x1.226 and clock x1.242 against x1.225; the own-class reading's x1.15 is rejected, 4 sigma on the bursts and about
    8 on the clock, and kept only as the branch `Options(curse_coverage="own_class")`) and ADOPTED by wording for Flora;
    the order of the attacks inside a turn is ASSUMED (GAME_RULES s.4 measures the absorption order, not this); the
    size is the text's face value at the recorded level (Mia L3 = 30 %: the owner's skill page, 2026-10-17); the
    9 October readings x1.18 (M06 / M07, the attacker's Gatot on) fit neither coverage: OPEN, never fitted
    (`CHANCE_FACE_VALUE_OPEN`).
  * damage-dealt rows read on BOTH channels against the catalog's Normal tag (`RETAGGED_BOTH`, 2026-10-09):
    Dominic S1 / S3 and Hervor S3 say "increasing (their) damage dealt by", Jasser's and Jessie's words, whose rows
    reach bursts (MEASURED) -- ADOPTED by wording, untested on a Kills row.
  * the WORDING FAMILIES (2026-10-10 sweep; `lab_rows` and the tables `TARGET_DT_ROWS`, `TARGET_CURSES`,
    `DAMAGE_DEALT_REREAD`, `DAMAGE_DEALT_TO_CLASS`, `EXTRA_DAMAGE_ROWS`, `PROXY_REENCODED`, `NORMAL_ATTACK_ROWS`,
    `EXTRA_ATTACK_SKILLS`, `STAT_CUT_MEASURED`, `WORDING_LEFT`): every hero row with one of six measured wordings is
    read the same way -- (1) a TARGET damage-taken increase is the struck target's own product factor on every hit it
    takes, bursts and Kills-row credits included (permanent / chance-gated / timed for its stated duration / on the
    side's NEXT attack event for a "next attack" rider); (2) a damage-dealt increase is in the damage-dealt pile on both
    channels; (3) "X % extra / additional / more damage every N" is in the extra-damage pile; (4) "normal attack damage"
    is normal-only; (5) "an extra attack dealing X %" is an extra attack; (6) an enemy stat cut is one divisor.  The
    catalog (wos_sim/loader.py, the workbook) is NOT changed: the lab reads each skill's catalog rows through `lab_rows`,
    and `WORDING_LEFT` lists the rows of those wordings it deliberately leaves, with the reason.
  * a status shared by copies at different levels carries the HIGHEST level among the copies that fired --
    ADOPTED: an L2 Ahmose captain with two L1 joiners = the L2 captain alone (705 turns) fits it and "the
    captain's level wins" alike (deciding test: an L1 captain with an L2 joiner).  That copies share ONE status
    is MEASURED for Ahmose S1 and Flora S1 only (SHARED_STATUS_MEASURED), ADOPTED for every other skill.
  * provenance: every channel application with its status (`channel_of`), the MISENCODED rows.

FROZEN KITS stay where the channel code would change an answer (see `FROZEN_CAPTAINS`): Gatot (the measured
cells were solved on Gatot-led instruments and absorb its kit; its shield is a flat absorb once per turn for the
whole shielded class -- the form MEASURED 2026-10-10 on E02 / E03 and 2026-10-17 on 3A / 3B / 3C --, its size
SUPPORTED, about 0.41-0.45 T1 Infantry a turn at level 2 and 0.50 at level 3, applied after Defense, its growth with
level and Attack OPEN: engine.py, `_Direction._gatot_setup`; its S1 outside the panel but absorbed in the cells:
`GATOT_S1`), Vulcanus
(no Vulcanus level is recorded, so the channels take level 5 against the folds' level 1; at level 1 they give
all but one of the frozen kit's rows -- 19 of 20 at R2, 20 of 21 with V01-V06 --, and four catalog rows disagree with the measured mechanics: VULCANUS_CATALOG_DISCREPANCIES).  Seo-yoon and
the lab kits (Eleonora, Patrick, Ahmose) go through this module: the channel code gives their frozen
answers exactly (test_lab_engine_r2.py), and adds the rows the frozen kits leave out.
"""
from __future__ import annotations

import math
import random
import re
from dataclasses import dataclass, field, fields, replace
from fractions import Fraction

from wos_sim import pvp_turn_engine as pte
from wos_sim.formula_research import stage6_lab_kits as lab
from wos_sim.loader import load_skill_book
from wos_sim.models import (AffectingSide, CombatContext, DamageCategory, EffectReceiver, SkillAttribute,
                            SkillCategory, SkillSource, StatType, TriggerUnit, TroopType)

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
}
#: 2026-10-10: the three "damage bonus coded as Attack" proxies of the QA list (Sonya S2, Rufus S2, Cara S2) left this
#: table -- the lab reads them by their wording family (`PROXY_REENCODED`); the owner's 2026-10-02 decision kept their
#: SIZE at face value, which they keep (the brief of 2026-10-10: that decision was about size, not channel).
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

#: own-event bursts whose magnitude was MEASURED on the dealer side (a Kills row read under a dealer-stat ladder): the
#: burst is the skill % of its event's law damage and moves with the dealer's Attack x Lethality x damage dealt,
#: exponent 1 each.  The target side (Defense x Health divides it like the normal hit) is ADOPTED: design test T4d.
#: Beside that, an own-event burst in the EXTRA-DAMAGE pile is lifted by the pile (EXTRA_DAMAGE_ROWS, 2026-10-09).
MEASURED_BURSTS = {
    ("aisling", "skill_3"): "L01-L12 (2026-10-07/08, GAME_RULES s.6v): +5 % / +10 % Lethality, Attack and damage-dealt "
                            "twins byte-identical (21 turns / 57 S3 kills; 21 / 53); per full firing 8.0 x m, exponent "
                            "Attack 1.00 (R07, +25 %), Lethality 1.08-1.10, damage dealt 1.10; and S2's +30 % lifts it "
                            "x1.30 on its turns (L01: 8.0 per firing = 24 % x 1.30 of the normal-turn kills 644 / 25.1; "
                            "Gwen_Joiners G01 2026-10-09: 44 % against 32 % x 1.30 = 41.6 %)",
}

#: +damage-dealt rows the catalog puts on the NORMAL damage channel that the army engine's duration rule
#: (pvp_turn_engine._row_is_direct_damage: a row lasting one turn / one attack is a packet) would make a packet.
#: The lab engine reads the channel instead (`is_packet_row`): never a packet of its own -- an increase on the
#: class's normal attack on its turns, credited to that attack.  Where that increase goes is the row's own entry:
#: an extra-damage row (EXTRA_DAMAGE_ROWS: Aisling S2) is in the EXTRA-DAMAGE pile, MEASURED (it lifts the S3
#: burst x1.30 on two instruments); any other is in the damage-dealt pile, ASSUMED (a kill dash says the damage is
#: not credited to the skill, not where it goes).  Each row's evidence (the catalog sweep in
#: test_lab_engine_lethality_ladder.py fails on a new row until it is listed here with its evidence):
NORMAL_CHANNEL_ROWS = {
    ("aisling", "skill_2"): "L01-L12 (GAME_RULES s.6v): a KILL DASH for S2 in all twelve reports while S3 has a Kills "
                            "row, re-encoded Skills -> Normal 2026-10-08 (wos_sim/loader.py); 2026-10-09: in the "
                            "EXTRA-DAMAGE pile, MEASURED -- it lifts S3 x1.30 on two instruments (L01: 24 % x 1.30 = "
                            "31.2 % of the normal-turn kills; the 1,033-turn G01: 44 % against 32 % x 1.30)",
    ("ligeia", "skill_3"): "coded Normal in the workbook (not re-encoded); real reports 003 / 004 / 005 show S3 "
                           "triggers with no Kills value while S2 has one (rows read by position, icons unidentified): "
                           "consistent with the reading, not decisive",
    ("sonya", "skill_2"): "2026-10-10 sweep (PROXY_REENCODED): the Lancers' 'deal 15/30/45/60/75 % more damage every 2 "
                          "attacks' rebuilt from the catalog's Attack proxy as a NORMAL-channel row of the EXTRA-DAMAGE "
                          "pile, credited to the normal attack like Rufus S2 (whose reports show no Kills value): "
                          "ASSUMED, no Sonya S2 report read",
}

#: The EXTRA-DAMAGE pile (2026-10-09, GAME_RULES s.6v "The 1033-turn instrument", the eight Gwen_Joiners_2026-10-09
#: reports; analysis wos_sim/data/experiments/Gwen_Joiners_2026-10-09/joiners_0909_fit.py).  Members: the rows whose
#: text is an own-event "X % extra damage every N turns / attacks"; a member row is a FRIEND +Damage Dealt row of the
#: listed skill (`extra_row`; the skill's other rows -- Aisling S2's "enemies' damage -6 %", Gwen S2's next-attack
#: curse -- keep their own channels).  2026-10-11: Sonya S1's "increasing Damage by X %" (a member from 3791ac4 to
#: 2026-10-10, reading B) left for the PET-FED pile (`PET_FED_DAMAGE_ROWS`, below): reading B REJECTED (it predicts the
#: same factor on both days, the clocks read 1.186 on 2026-10-09 and 1.122 on 2026-10-10 for L5).
#:   * a member that is NOT its own packet (`is_packet_row`: a kill dash, credited to the normal attack) ADDS into
#:     the pile P of its (side, class) while it is active; the class's normal attack is x (1 + P) -- its own factor,
#:     MULTIPLIED with the damage-dealt pile (1 + sum) / (1 + cuts) and the damage-taken factors;
#:   * a member that IS its own packet (a Kills row) is credited e x (1 + P) x its SKILLS-channel factor: P holds
#:     "the OTHER extra rows active that turn" (a packet never adds into P).  Two member packets fired on one turn do
#:     not lift each other (ASSUMED: each is its own instance; no battle has two).
#: (hero, slot) -> (status of the membership, evidence).  `MEASURED_LIFTS` labels the lifts a battle read.  NOT
#: members (same words, another form): Blanchette S3 / Cara S3 / Wayne S2 ("X % extra damage to enemy Lancers and
#: Y % to enemy Marksmen every 2 strikes": target-class bonuses, the catalog's per-target rows) and, in other words,
#: Eleanor S3 (Gen-17, 2026-12-09: "X % increased damage to enemy Marksmen per 2 attacks", left as the catalog codes
#: it; where its damage lands, and at what size, is OPEN: PATCH_NOTES 2026-12-09); Ligeia S3
#: ("increasing Marksmen's damage by X % against the target", a NORMAL-channel row, NORMAL_CHANNEL_ROWS); Magnus S3
#: ("boosting friendly Marksmen damage by X %"); Cara S2 / Reina S1 ("normal attack damage": normal-only, MEASURED
#: for Reina, NORMAL_ONLY_MEASURED).  The catalog sweep in test_lab_engine_extra_damage.py fails on a new text of
#: the member form until it is listed here.
#: 2026-10-10 sweep (FAMILY 3): the same own-event form with "additional" or "more" for "extra" and "for each attack" for
#: "every N" was missed by the 2026-10-09 sweep -- Fred S3 and Xura S2 (catalog packets: Kills-row bursts in the pile),
#: Rufus S2 and Sonya S2 (the catalog's Attack proxies, rebuilt from the text by `lab_rows` / PROXY_REENCODED as rows
#: credited to the normal attack).  Not of the form (no cadence, a chance instead): the chance bursts Viveca S2 / Nora S2 /
#: Alonso S3 / Mia S2 / Hector S3 and Flora S2's passive "joint attacks dealing X % extra damage" (WORDING_LEFT).
EXTRA_DAMAGE_ROWS = {
    ("aisling", "skill_2"): ("MEASURED", "'Marksmen deal 30/60/90/120/150 % extra damage every 3 turns': a KILL DASH in "
                                         "every report (L01-L12, Gwen_TargetDT G01-G05, Gwen_Joiners G01-G08), and it "
                                         "lifts S3 x1.30 on two instruments (L01: 24 % x 1.30 = 31.2 % of the "
                                         "normal-turn kills; the 1,033-turn G01: 44 % against 32 % x 1.30 = 41.6 %, "
                                         "the excess the attacker's Gatot shield on the normal hits)"),
    ("aisling", "skill_3"): ("MEASURED", "'granting Marksman attacks 8/16/24/32/40 % extra damage against all enemy "
                                         "troops every 3 turns': the Kills row lifted by S2 (above)"),
    ("gordon", "skill_1"): ("ADOPTED", "by wording: 'Every 2 attacks, Lancers deal 20/40/60/80/100 % extra damage'"),
    ("gwen", "skill_2"): ("ADOPTED", "by wording: 'dealing 20/40/60/80/100 % extra damage once every five attacks' (its "
                                     "'extra damage to the next attack' is a damage-taken curse, not in the pile)"),
    ("gwen", "skill_3"): ("ADOPTED", "by wording: 'dealing 10/20/30/40/50 % extra damage to all enemies once every 4 "
                                     "attacks'"),
    ("ligeia", "skill_2"): ("ADOPTED", "by wording: 'dealing 20/40/60/80/100 % extra damage every 2 attacks'"),
    ("ursar", "skill_3"): ("ADOPTED", "by wording: 'Lancers deal 20/40/60/80/100 % extra damage every 2 attacks'"),
    ("blanchette", "skill_2"): ("ADOPTED", "by wording: 'fire a crystal blade every 3 rounds, dealing 15/30/45/60/75 % "
                                           "extra damage to the targets'"),
    ("vulcanus", "skill_2"): ("ADOPTED", "by wording: 'empowering all troops to deal 20/40/60/80/100 % extra damage after "
                                         "every 5 attacks' -- reached only when Vulcanus goes through the channels "
                                         "(FROZEN_CAPTAINS keeps its kit; VULCANUS_CATALOG_DISCREPANCIES)"),
    ("fred", "skill_3"): ("ADOPTED", "by wording (2026-10-10 sweep): 'Fred's Lancers deal 40/80/120/160/200 % additional "
                                     "damage every 4 strikes' -- a Kills-row burst (its own packet, as the catalog codes "
                                     "it; the real reports show Kills for it: report_002 3 triggers / 51,094, report_007 10 "
                                     "/ 32,818); membership (lifted by the Lancers' credited extra rows) by wording"),
    ("xura", "skill_2"): ("ADOPTED", "by wording (2026-10-10 sweep): 'Xura's Marksmen deal 20/40/60/80/100 % additional "
                                     "damage every 2 strikes' -- a Kills-row burst as the catalog codes it (no report read)"),
    ("rufus", "skill_2"): ("ADOPTED", "by wording (2026-10-10 sweep): 'dealing 12/24/36/48/60 % extra damage for each "
                                      "attack' -- credited to the normal attack (report_001 / report_002: 'Triggered 1', "
                                      "no Kills value, 'displayed like stats-based'); was the catalog's Marksman Attack "
                                      "proxy (PROXY_REENCODED)"),
    ("sonya", "skill_2"): ("ADOPTED", "by wording (2026-10-10 sweep): 'making her Lancers deal 15/30/45/60/75 % more "
                                      "damage every 2 attacks' -- credited to the normal attack (ASSUMED, as Rufus S2; no "
                                      "report read); was the catalog's Lancer Attack +100 % proxy (PROXY_REENCODED)"),
}

#: the lifts a battle READ (lifting member, lifted burst) -> (status, evidence); every other pair is ADOPTED
MEASURED_LIFTS = {
    (("aisling", "skill_2"), ("aisling", "skill_3")): (
        "MEASURED", "x1.30 on two instruments: L01 (S3 per firing = 24 % x 1.30 of the normal-turn kills) and the "
                    "1,033-turn G01 (44 % against 32 % x 1.30; GAME_RULES s.6v)"),
}

#: FAMILY 7 -- the PET-FED pile (2026-10-11; ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md row 13; GAME_RULES s.6v, the
#: blocks dated 2026-10-10 "Sonya decider fought", "Correction and two more rungs", "Sonya as CAPTAIN with her widget", and
#: the 2026-10-17 block "The gap tests of 2026-10-17").
#: "increasing Damage by X %" (capital D, not "damage dealt": Sonya S1, the only such text) ADDS its points into a
#: per-(side, class) pile that holds a BASE p: the class's damage is x (1 + p + the sum of the pile's rows) / (1 + p) --
#: the normal hits, an extra attack and, through the credit rule (a burst is its % of the event's law damage), every
#: packet of the class (the Kills-row bursts).  p is a declared INPUT, `SideSpec.pet_component` ({class: Fraction}: the
#: pile's base on that day); a class it does not name is read at p = 0 -- the rows at full face value, an UPPER bound --
#: and the battle is flagged unvalidated.  A captain's row and a joiner's row land in the same pile (C06 as captain = C01
#: as a joiner, 1.125: one rule, no captain special case).  Evidence (Type 2 records, never fitted): one pile base per
#: day explains every Sonya CLOCK -- p = 0.075 on 2026-10-09 (G06 L5 beside Hendrik L4, M01 L4 alone) and about 0.60 on
#: 2026-10-10 (C01 L5 alone 1.122, C02 L5 + Hendrik L4 1.346, C03 L4 alone 1.102, C06 as captain 1.125 inside a four-pile
#: product), and the same two sizes reproduce the garrison's 1.518 speed-up between the days.  Readings A (Jessie's
#: damage-dealt pile) and B (the extra-damage pile, this engine from 3791ac4 to 2026-10-10) are REJECTED: each predicts the
#: same factor on both days.  SUPPORTED, not MEASURED.  WHAT p IS: OPEN.  On 2026-10-10 / 11 the growth 0.53 was read as
#: the +53.2 Marksman Lethality points of the owner's pet upgrade, so p as one component of the captain's PET Lethality
#: bonus (hence the field names); REOPENED 2026-10-17: the 10 -> 17 October step (the same +53.3 Marksman Lethality and
#: Health points) moved the standard battle exactly as the stat panel predicts (turns x1.078, bursts x1.082, panel
#: x1.0785), while the 9 -> 10 October step (+53.2) ran turns x1.518 and bursts x1.896 -- beyond the panel x1.357 on the
#: normal hits and x1.747 on the bursts (bursts over normal x1.287; Aisling S3 level 4 -> 5 would give x1.25) --, so the
#: 9 -> 10 October jump has a cause the panel does not show and the pile's base is not shown to be a pet number.  OPEN,
#: not fitted: Sonya's credited burst runs about 4 % under her clock (C01 1.084 against 1.122).  (hero, slot) -> (status,
#: evidence).  The catalog sweeps (test_lab_engine_extra_damage.py, test_lab_engine_wording_families.py) fail on a new
#: "increasing Damage by" text until it is listed here.
PET_FED_DAMAGE_ROWS = {
    ("sonya", "skill_1"): ("SUPPORTED", "'increasing Damage by 4/8/12/16/20 % for all troops' (not 'damage dealt'; the "
                                        "catalog codes it like Jasser, Damage Dealt +20 % Both): one pile base per day "
                                        "explains all four Sonya clocks to 0.3 % -- p = 0.075 on 2026-10-09 (G06 L5 + "
                                        "Hendrik L4, M01 L4 alone), about 0.60 on 2026-10-10 (C01 L5 alone 1.122, C02 L5 + "
                                        "Hendrik L4 1.346, C03 L4 alone 1.102, C06 as captain 1.125); readings A (the "
                                        "damage-dealt pile) and B (the extra-damage pile) REJECTED (GAME_RULES s.6v, the "
                                        "2026-10-10 blocks; register row 13); p = the pile's base on that day, its identity "
                                        "OPEN: read as the pet upgrade's +53.2 Marksman Lethality points on 2026-10-10, "
                                        "REOPENED 2026-10-17 (the 10 -> 17 October step of the same +53.3 points moved the "
                                        "standard battle exactly as the panel predicts, x1.078 against x1.0785; the "
                                        "9 -> 10 October step ran x1.518, the panel x1.085)"),
}

#: EXTRA ATTACKS (2026-10-09): a hero skill that launches an extra NORMAL attack of each firing class worth X % of that
#: class's normal event -- the law rate x the damage-dealt pile x the damage-taken factors (the class counter is inside
#: the K cell) x (1 + P), P the extra-damage pile's KILL-DASH members active that turn (2026-10-10: Aisling S2 on the
#: burst turns the extra attack lands on; `Channels.event_weight`; 2026-10-11: x the PET-FED factor, ASSUMED) --
#: credited to the normal attack (no packet, no Kills-row burst of its own: S3's credit does not move) and not counted
#: as an attack by the attack counters.  The catalog's flattened row (Wayne S1: Damage Dealt +100 %, every 4 turns,
#: Skills -- a packet for the army engine) is read this way.  (hero, slot) -> {"measured_levels": the skill levels a
#: battle fought (data, not a model value), "evidence", "copies": the reading of several copies and its evidence}.
EXTRA_ATTACK_SKILLS = {
    ("wayne", "skill_1"): {
        "measured_levels": (3, 4),
        "evidence": "'all troops launch an extra attack every 4 turns, dealing 20/40/60/80/100 % damage', on the "
                    "1,027 / 1,033-turn Mr Garvey instrument (more_joiners_fit.py [4]): M09 More_Joiner_Tests "
                    "2026-10-09 (level 4) clock x1.1928, bursts x0.995 (untouched) -> 0.216 of a normal Marksman "
                    "event per turn, against 0.8 / 4 = 0.200 for a plain normal attack and 0.8 / 4 x (1 + 0.30 / 3) "
                    "= 0.220 when it also carries Aisling S2's +30 % kill dash on the burst turns it lands on (every "
                    "third); G07 Gwen_Joiners 2026-10-09 (level 3) clock x1.144, bursts x0.988 -> 0.161 against "
                    "0.150 / 0.165; G08 with Jasser L5 x1.451 (it multiplies with the damage-dealt pile); M10 with "
                    "Rufus L5 clock x1.5103, burst x1.2415 (it carries the Attack buff) -- GAME_RULES s.6v",
        "copies": "Wayne copies: additive BY LEVEL (the engine's rule, unchanged), OPEN until two skill pages are read.  "
                  "MEASURED twice: the second copy adds 0.725 of the first on 8C (Lab tests for the eight open gaps "
                  "2026-10-17: the standard battle S0 B00003 231 turns, one Wayne B00025 197, two B00026 178 -> "
                  "(231 / 178 - 1) / (231 / 197 - 1) = 1.725 x one copy, bursts x1.005 / x1.013) and 0.749 on M08 "
                  "(More_Joiner_Tests 2026-10-09: two copies, clock x1.3372 against x1.1928 for one, bursts x1.005).  "
                  "Three copies (8E, B00049, 2026-10-19: 152 turns; the added fraction 0.511 after JayKwalynn's "
                  "Infantry's 0.55 %) add 2.96 x one copy -- the third adds MORE than the first.  Equal-level additive "
                  "fits 8E only; the second-copy ratio fits neither diminishing rule.  The one reading that fits all "
                  "five battles (gap_tests_round3_wayne_copies.py) is additive by level with A A Ron L4, TaMouThee L3 "
                  "and JayKwalynn L5 (or L4 if pooling rule C's side-size term x1.0377 is real: 8E has 14 troops); "
                  "TaMouThee's and JayKwalynn's Wayne levels were never read from a skill page -> OPEN until the two "
                  "pages are read; never fitted",
    },
    # 2026-10-10 sweep (FAMILY 5): "her lancers have a 25% chance of performing an extra attack, dealing 120/140/160/180/
    # 200 % damage" -- the catalog's packet (Damage Dealt +200 % per proc, Both) is read as Wayne's extra-attack packet,
    # gated by the text's chance per Lancer attack event (the army engine's per-attack roll).  ADOPTED by wording (the
    # form MEASURED for Wayne S1); no Reina S3 battle.
    ("reina", "skill_3"): {
        "measured_levels": (),
        "evidence": "by wording: 'her lancers have a 25% chance of performing an extra attack, dealing 120%/140%/160%/"
                    "180%/200% damage' -- Wayne S1's extra-attack form (MEASURED at levels 3 and 4, G07 / M09 2026-10-09: "
                    "X % of the class's normal event carrying the kill-dash members, no Kills-row burst of its own); "
                    "no Reina S3 battle",
        "copies": "extra attacks on one class ADD (ASSUMED; Wayne's copies add by level, OPEN: two read 1.749 x one on "
                  "M08 and 1.725 on 8C, three 2.96 on 8E, "
                  "not fitted)",
    },
}

#: TARGET CURSES (2026-10-10; GAME_RULES s.6v "The second 1,027-turn batch", More_Joiner_Tests_2026-10-09 M06 / M07,
#: more_joiners_fit.py [6]; 2026-10-17 "The gap tests of 2026-10-17", test 8A): the per-attack chance skills whose text
#: curses THE TARGET ("cursing the target, increasing their damage taken by x %").  Read by the text: a
#: TARGET-DAMAGE-TAKEN increase -- a class whose attack rolled it (p per attacking class per turn) curses the struck class
#: for the REST of the turn: every later hit on it that turn (normal attack, extra attack, bursts: the Kills-row credit)
#: by the class that rolled AND, since 2026-10-17, by every friendly class attacking after it (cross-class coverage,
#: `CURSE_COVERAGES`) is x (1 + x), once, a factor of its own (`LabMods.curse_factor`; Gwen S1's kind) -- NOT the army
#: engine's per-attack guardrail (`pvp_turn_engine._apply_per_attack_row_to_mods`, which makes it extra NORMAL damage of
#: the rolling class in its damage-dealt pile, bursts untouched; unchanged for the army engine).  (hero, slot) ->
#: {"text", "status": the status of the form for this skill, "form": its evidence, "coverage": (status, evidence) of the
#: cross-class coverage, "size": the note on its size}.
#: 2026-10-10 sweep (FAMILY 1, chance rows): Flora S1 ("granting all troops a 50% chance of increasing enemies' Damage Taken
#: by 10/20/30/40/50 %") is the same kind of row -- a damage-taken increase of the enemy, rolled per attacking class (the
#: per-attack effect) -- and joins: its rows name the three enemy classes, so the hits on ANY enemy class it covers that
#: turn are x (1 + x) (ADOPTED by wording, Mia's form and coverage); its copies share one status (MEASURED for Flora: the
#: G-series 52 / 44 / 41 / 39).  Until 2026-10-10 it kept the army engine's per-attack guardrail (+x % on the rolling
#: class's NORMAL attack, added into its damage-dealt pile, bursts untouched).
#: The catalog sweeps (test_lab_engine_mia_curse.py, test_lab_engine_wording_families.py) fail on a new per-attack FOE
#: damage-taken increase until it is listed here.
TARGET_CURSES = {
    ("mia", "skill_1"): {
        "text": "'Grants all troops' attack a 50% chance of cursing the target, increasing their damage taken by "
                "10%/20%/30%/40%/50%'",
        "status": "MEASURED",
        "size": "the text's face value at the recorded level (TaMouThee's Mia is level 3: 'Bad Luck Streak Lv. 3', a 50 % "
                "chance, the target takes 30 % more damage -- the owner's skill page, 2026-10-17); the 9 October x1.18 is "
                "not fitted (CHANCE_FACE_VALUE_OPEN)",
        "form": "More_Joiner_Tests 2026-10-09 (more_joiners_fit.py [6]; GAME_RULES s.6v 'The second 1,027-turn batch'): "
                "M07 (Wayne L4 + Mia L3; Wayne leaves the burst alone) Aisling S3 kills per firing x1.181 -- the curse "
                "reaches the burst (the army guardrail's x1.000 rejected); M06 (Gwen L4 + Mia L3) x1.419 = Gwen's "
                "x1.20 x 1.18 -- Gwen and Mia MULTIPLY (one pile would give x1.35, rejected); the clock ~x1.19",
        "coverage": ("SUPPORTED",
                     "8A 2026-10-17 (wos_sim/data/experiments/Lab tests for the eight open gaps/, B00024 against the "
                     "standard battle S0 B00003; Mia L3 owner-confirmed): turns 231 -> 186 (x1.242), Aisling S3 kills "
                     "per firing 3.078 -> 3.774 (x1.226).  The defender's three Infantry attack before its ten Marksmen, "
                     "so cross-class coverage covers the Marksmen's hits on 1 - 0.5^2 = 3 turns in 4: x1.225 on the "
                     "bursts and x1.224 on the clock (the Infantry's 1.9 % of the normal kills at their own x1.15); "
                     "binomial noise on the cursed share 0.3 x sqrt(p (1 - p) / n) (n = 62 firings for the bursts, "
                     "186 turns for the clock): the bursts fit to 0.1 sigma, the clock within 1.9 sigma.  Own-class "
                     "coverage (only the Marksmen's own roll, x1.15) REJECTED: 4 sigma on the bursts, about 8 sigma on "
                     "the clock (kept as the branch Options(curse_coverage='own_class')).  Round 2 (sheet "
                     "EXPERIMENT_GAP_TESTS_2026-10-12.md version 10): 8D (Mia with one T1 Lancer added: x1.2625 if the "
                     "Lancer's roll also covers the Marksmen, x1.225 if not).  THREE CLASSES (round 3, "
                     "gap_tests_round3_mia_three_classes.py): OPEN, CONFOUNDED -- 8D-R (B00032, 2026-10-19) 174 turns "
                     "against the 17 October standard 231 = x1.328; the 18 October 8D 171 turns under the state buff = "
                     "x1.333 when the buff is read as the stat screen shows it (the two days together SUPPORT that "
                     "reading); both sit 6 to 8 sigma ABOVE the three-class cross-class prediction 1 + (1 - 0.5^3) x 0.3 "
                     "= x1.2625, even after the Lancer's own 1 to 1.8 % share of the normal hits.  The engine reproduces "
                     "x1.3243 ONLY through pooling rule C's side-size normalisation (a 14-troop side hits sqrt(14 / 13) "
                     "= x1.0377 harder per class than a 13-troop side), an ASSUMED rule (pooling.py) -- so the "
                     "three-class coverage, the Lancer's share and the side-size term are confounded.  The two-class 8A "
                     "stays SUPPORTED (+1.8 sigma); 8D-R and the 18 October 8D are report-only.  Settling battle: the "
                     "standard garrison plus minimart's T1 Lancer with NO joiner hero (chance-free: about 228-231 turns "
                     "without a side-size term, about 220 with it).  The engine's rule is unchanged"),
    },
    ("flora", "skill_1"): {
        "text": "'granting all troops a 50% chance of increasing enemies' Damage Taken by 10%/20%/30%/40%/50%'",
        "status": "ADOPTED",
        "form": "by wording (2026-10-10 sweep): an enemy damage-TAKEN increase on a per-attack roll, Mia S1's kind -- "
                "Mia's form MEASURED (M06 / M07 2026-10-09: it reaches the burst and multiplies Gwen); no Flora battle "
                "reads the burst or the product (the Flora ladders F01-F04 / G01-G04, 2026-09-30, have no Kills row and "
                "no damage-dealt row beside it)",
        "coverage": ("ADOPTED",
                     "by wording: Mia S1's cross-class coverage (SUPPORTED on 8A 2026-10-17, B00024); Flora's G-series "
                     "is one attacking class (30 T6 Infantry), so it does not separate the two readings"),
        "size": "the text's face value; the Flora ladders are Gatot-shield clocks (the victim is one T1 Infantry behind a "
                "Gatot shield, GAME_RULES s.3), so no battle reads its size",
    },
}

#: 2026-10-17: how far a rolled TARGET CURSE reaches inside its turn (`_add_curse`, `Options.curse_coverage`):
#:   "cross_class"  the DEFAULT -- the struck class is cursed for the REST of the turn: the hits on it of the class that
#:                  rolled and of every friendly class attacking after it in the attack order (`pte.ORDER` = the lab
#:                  engine's CLASS_ORDER, Infantry -> Lancer -> Marksman); SUPPORTED for Mia (8A, TARGET_CURSES)
#:   "own_class"    branch, the 2026-10-10 .. 2026-10-16 reading -- only the rolling class's own hits; REJECTED by 8A
#: The order of the attacks inside a turn is the army engine's attack-counter order: ASSUMED (GAME_RULES s.4 measures the
#: ABSORPTION order Infantry -> Lancer -> Marksman, not the order in which the classes attack); 8A supports "Infantry
#: before Marksmen" only jointly with the cross-class coverage; the Lancers' place is untested (round 2: 8D).
CURSE_COVERAGES = ("cross_class", "own_class")

#: chance skills whose MEASURED factor departs from the face-value chance arithmetic the engine applies: (hero, slot) ->
#: the note (the measured value is never fitted).
CHANCE_FACE_VALUE_OPEN = {
    ("mia", "skill_1"): "Mia at L3 (p = 0.5, x = +30 %; level 3 confirmed on the owner's skill page 2026-10-17) on the Mr "
                        "Garvey instrument, whose three Infantry attack before its ten Marksmen: the own-class coverage "
                        "(1 + p x = x1.15 on the Marksmen) is REJECTED by 8A 2026-10-17 (B00024: bursts x1.226, 4 sigma "
                        "above it; clock x1.242, about 8 sigma above); the cross-class coverage (1 + (1 - (1 - p)^2) x = "
                        "x1.225, the engine's default since 2026-10-17) matches 8A (bursts to 0.1 sigma, the clock within "
                        "1.9 sigma).  OPEN: the 9 October readings fit neither -- More_Joiner_Tests 2026-10-09 "
                        "(more_joiners_fit.py [6]): M07 (Wayne L4 + Mia L3; Wayne leaves the burst alone) burst x1.181, "
                        "M06 (Gwen L4 + Mia L3) burst x1.419 = Gwen's x1.20 x 1.18, the clock ~x1.19; both were fought "
                        "with Colonel Mueller's Gatot on the attacker: flagged, not fitted.  Candidates: a hit fully "
                        "blocked by the attacker's Gatot shield (the defender's three Infantry made 0 kills in every "
                        "9 October battle with the attacker's Gatot) does not roll or does not curse -- then only the "
                        "Marksmen's own roll counts, x1.15 (Wayne's extra attacks add rolls: they can only raise M07's "
                        "clock).  Not tested further (sheet EXPERIMENT_GAP_TESTS_2026-10-12.md version 10): a class whose "
                        "every hit is blocked happens in this small lab set-up, not at army size.  Round 2 tests the "
                        "three-class case: 8D (one T1 Lancer added: x1.2625 if its roll also covers the Marksmen, "
                        "x1.225 if not); predictions gap_tests_round2_predictions.py.  Round 3 (2026-10-19, "
                        "gap_tests_round3_mia_three_classes.py): 8D-R (B00032) 174 turns against the 17 October standard "
                        "231 = x1.328, and the 18 October 8D 171 turns = x1.333 under the state buff read as the stat "
                        "screen shows it (the two days together SUPPORT that reading): 6 to 8 sigma above the three-class "
                        "cross-class x1.2625 even after the Lancer's own 1 to 1.8 % share.  The engine gives x1.3243 only "
                        "through pooling rule C's side-size term (sqrt(14 / 13) = x1.0377 per class for the 14-troop "
                        "side, ASSUMED), so the three-class coverage, the Lancer's share and the side-size term are "
                        "CONFOUNDED: OPEN.  8A (two classes) stays SUPPORTED (+1.8 sigma); 8D-R and the 18 October 8D "
                        "are report-only.  Settling battle: the standard garrison plus minimart's T1 Lancer with NO "
                        "joiner hero (chance-free; about 228-231 turns without a side-size term, about 220 with it).  "
                        "Nothing fitted; the rule is unchanged",
}

#: damage-TAKEN increases ("target takes more") whose form was MEASURED: a permanent factor of its OWN (the product with
#: the damage-dealt pile), on the whole struck stack, bursts included.  Every other such row is ADOPTED by analogy.
DT_INCREASE_MEASURED = {
    ("gwen", "skill_1"): "G02 / G03 / G05 2026-10-08 (L2: clock x1.10 = the full 10 % -> permanent and whole-stack; "
                         "burst x1.10 / x1.155 -> bursts) and G02 / G03 2026-10-09 (L4 + Jasser L5 = the product on the "
                         "clock 1.5395 and the burst 1.498; one pile 1.484 / 1.433, off by 3.6 %)",
}

#: damage-dealt INCREASE rows the catalog tags Normal whose text says "increasing damage dealt by X %" -- Jasser's and
#: Jessie's words (their rows, tagged Both, reach the burst: G05 2026-10-08, G04 / G08 2026-10-09, MEASURED): read on
#: BOTH channels, ADOPTED by wording (untested on a Kills row).  Dominic S2's Lancer row (the inert per-attack
#: increase) keeps its tag.  The catalog sweep in test_lab_engine_extra_damage.py fails on a new such row until it is
#: listed here (it found Hervor S3, the joiner red team's same OPEN item: docs/joiner_redteam_2026-10-07/kits.md).
RETAGGED_BOTH = {
    ("dominic", "skill_1"): "'increasing damage dealt by 4/8/12/16/20 % for all troops' -- Jasser / Jessie's wording; "
                            "deciding test: Dominic as a joiner on the Lethality instrument (L01 set-up), read the "
                            "Aisling S3 Kills row (x(1.04 + x) / 1.04 on Both, x1.000 on Normal)",
    ("dominic", "skill_3"): "'increasing their damage dealt by 3/6/9/12/15 %' (Infantry and Marksmen) -- the same "
                            "wording; untested on a Kills row (the same deciding test with Dominic captaining)",
    ("hervor", "skill_3"): "'increasing their damage dealt by 2/4/6/8/10 %' (her Infantry) -- Dominic S3's wording; "
                           "untested on a Kills row (an Infantry burst beside Hervor S3 would read it)",
}

#: NORMAL-channel rows whose "does not lift a burst" reading was MEASURED on a Kills row (G04, 2026-10-08,
#: GAME_RULES s.6v): two Reina S1 copies (+10 % and +15 % normal-attack damage, adding to +25 %) moved the clock
#: 19 -> 16 turns and left Aisling's S3 burst at 5 x 9.5 = 47 kills (x1.000; x1.24 would have given 59).
NORMAL_ONLY_MEASURED = {
    ("reina", "skill_1"): "G04 (2026-10-08): +25 % normal-attack damage from two adding copies, burst x1.000, clock x1.24",
}

# =========================================================================== the wording families (2026-10-10 sweep)
#: The owner's lab tests of 2026-10-07 .. 2026-10-09 (GAME_RULES s.6v; commits ca7b7f8, 3791ac4, 4fcce0d, 2181a8b) settled
#: how six skill WORDINGS behave.  Every hero row with the same wording is read the same way: the tables below list each
#: family's members by wording and what the lab reads; `lab_rows` applies the re-encodings to a skill's catalog rows (the
#: catalog itself -- wos_sim/loader.py, the workbook -- is unchanged, so is the army engine).  The catalog sweep in
#: test_lab_engine_wording_families.py pins each family by wording: a new hero row with a family's wording fails there
#: until it is listed here (or in WORDING_LEFT, with the reason it is left).

#: FAMILY 1 -- TARGET DAMAGE-TAKEN increases ("increasing target's / enemies' Damage Taken by X %", "cursing the target,
#: increasing their damage taken", "the target takes / receives X % more damage for 1 turn", "X % extra damage to the next
#: attack"): the struck target's OWN product factor on every hit it takes -- normal hits, bursts and the Kills-row credits
#: (MEASURED: Gwen S1 permanent, G02-G05 2026-10-08 and G03 2026-10-09; Mia S1 chance-gated, M06 / M07 2026-10-09).
#: Different heroes' factors stay separate factors and MULTIPLY (MEASURED Gwen x Mia, M06; the army engine's product of
#: (1 + x), `pvp_turn_engine._Mods.add_dt`, and `LabMods.add_curse`): they are never merged into one additive pile.
#: (hero, slot) -> {"kind", "status" (of the reading for this row), "text", "note", "retag", "retarget"}:
#:   kind  permanent    a passive status on its receiver classes
#:         chance       rolled per attacking class per attack event, the rolling class's hits that turn (TARGET_CURSES)
#:         timed        a status from its fire turn for its stated duration ("for 1 turn", "lasts for 2 turns")
#:         next_attack  the side's NEXT attack event after the one that fired it (`is_next_attack_rider`)
#:   retag     the catalog puts the row on ONE damage channel; the wording names none -> both (every hit, bursts too)
#:   retarget  the text names "the target" but the catalog row names the enemy Infantry -> the struck (front) class (the
#:             owner rule 2026-07-25 for "the target", design 4.7)
TARGET_DT_ROWS = {
    ("gwen", "skill_1"): {"kind": "permanent", "status": "MEASURED",
                          "text": "'increasing target's Damage Taken by 5/10/15/20/25 %'",
                          "note": "DT_INCREASE_MEASURED; the three enemy classes (the whole struck stack): as coded"},
    ("fred", "skill_2"): {"kind": "permanent", "status": "ADOPTED",
                          "text": "'coats enemy Infantry shields ..., amplifying their damage taken by 4/8/12/16/20 %'",
                          "note": "the enemy Infantry, both channels, a factor of its own: as coded"},
    ("mia", "skill_1"): {"kind": "chance", "status": "MEASURED",
                         "text": "'a 50% chance of cursing the target, increasing their damage taken by 10/20/30/40/50 %'",
                         "note": "TARGET_CURSES (2181a8b)"},
    ("flora", "skill_1"): {"kind": "chance", "status": "ADOPTED",
                           "text": "'a 50% chance of increasing enemies' Damage Taken by 10/20/30/40/50 %'",
                           "note": "TARGET_CURSES (this sweep); was the army engine's per-attack guardrail (+x % on the "
                                   "rolling class's NORMAL attack, added into its damage-dealt pile, bursts untouched)"},
    ("ursar", "skill_3"): {"kind": "timed", "status": "ADOPTED",
                           "text": "'increase damage received by targets by 5/10/15/20/25 % for 1 turn'",
                           "note": "the struck target, both channels, its fire turn: as coded"},
    ("bertha", "skill_3"): {"kind": "timed", "status": "ADOPTED",
                            "text": "'inflict Weakness for 1 turn. Weakened targets take 5/10/15/20/25 % increased "
                                    "damage' (Gen-17, added 2026-12-09)",
                            "note": "the struck target, both channels, its fire turn (every Lancer strike): as coded. "
                                    "The skill's own '12/24/36/48/60 % bonus damage per attack' row is read as coded too: "
                                    "the Lancers' damage-dealt pile on both channels on every Lancer attack, as Ahmose "
                                    "S3's 'damage per attack' row. Its words are nearer Rufus S2's 'extra damage for each "
                                    "attack' (FAMILY 3, the extra-damage pile): which pile is OPEN, no Gen-17 report. "
                                    "wosheroes.com (read 2026-12-09) labels the row 'Extra Damage Up 12..60 %', as it "
                                    "labels Ahmose S3's and Dominic S2's; Rufus S2's is 'Damage Up 12..60 %'"},
    ("dominic", "skill_2"): {"kind": "timed", "status": "ADOPTED", "retag": True,
                             "text": "'Poisoned targets receive 5/10/15/20/25 % more damage for 1 turn'",
                             "note": "the catalog tags the row Normal: read on both channels"},
    ("ahmose", "skill_3"): {"kind": "timed", "status": "ADOPTED", "retarget": True,
                            "text": "'the target's damage taken by 5/10/15/20/25 % for 1 turn'",
                            "note": "the catalog names the enemy Infantry: read on the struck class"},
    ("xura", "skill_2"): {"kind": "timed", "status": "ADOPTED", "retarget": True,
                          "text": "'make their target take 5/10/15/20/25 % more damage for 1 turn'",
                          "note": "the catalog names the enemy Infantry: read on the struck class"},
    ("ligeia", "skill_2"): {"kind": "timed", "status": "ADOPTED", "retarget": True,
                            "text": "'amplifying target damage received by 5/10/15/20/25 % for 1 turn'",
                            "note": "the catalog names the enemy Infantry: read on the struck class"},
    ("rufus", "skill_2"): {"kind": "timed", "status": "ADOPTED",
                           "text": "'increases the target's damage taken by 5/10/15/20/25 % for 1 turn'",
                           "note": "the struck target, both channels, its fire turn: as coded"},
    ("hank", "skill_3"): {"kind": "timed", "status": "ADOPTED",
                          "text": "'Every 4 turns, the damage taken by enemy Infantry is increased by 6/12/18/24/30 % ... "
                                  "This effect lasts for 2 turns'",
                          "note": "the enemy Infantry, both channels, 2 turns every 4: as coded"},
    ("gordon", "skill_3"): {"kind": "timed", "status": "ADOPTED",
                            "text": "'confusing enemy frontline Infantry, increasing their Damage Taken by 6/12/18/24/30 % "
                                    "... for 2 turns every 4 turns'",
                            "note": "the enemy Infantry, both channels, 2 turns every 4: as coded"},
    ("flora", "skill_3"): {"kind": "timed", "status": "ADOPTED", "retag": True,
                           "text": "'increases enemy Infantry's Damage Taken by 6/12/18/24/30 % ... for 2 turns every 4 "
                                   "turns'",
                           "note": "the catalog tags the row Normal (Hank S3 / Gordon S3, the same words, Both): read on "
                                   "both channels"},
    ("gwen", "skill_2"): {"kind": "next_attack", "status": "ADOPTED",
                          "text": "'grants 5/7.5/10/12.5/15 % extra damage to the next attack from any source'",
                          "note": "was a multiplier on S2's OWN packet only (pvp_turn_engine._instant_target_dt's reading)"},
    ("vulcanus", "skill_2"): {"kind": "next_attack", "status": "ADOPTED", "retag": True,
                              "text": "'increasing damage taken for the target by 5/7.5/10/12.5/15 % in the next attack'",
                              "note": "was a multiplier on S2's own packet on the Skills channel; reached only when Vulcanus "
                                      "goes through the channels (FROZEN_CAPTAINS); VULCANUS_CATALOG_DISCREPANCIES (3): "
                                      "the measured +20 % fold carries no rider on the S2 packet -- as this reading"},
}

#: FAMILY 2 -- DAMAGE-DEALT increases ("increasing (their / all troops') damage dealt by X %", "increasing Damage Dealt by
#: X % for all troops"): the damage-dealt pile -- (1 + sum of the increases) / (1 + sum of the cuts) per (side, class,
#: channel), additive across sources (`LabMods`) -- on BOTH channels, normal hits and bursts (MEASURED Jasser: R09 / R10,
#: G04 / G08; ADOPTED by wording for every other row).  Most rows already read so (Friend Damage Dealt rows tagged Both,
#: passive or timed); RETAGGED_BOTH (2026-10-09) holds the passive rows the catalog tags Normal.  The rows it encodes
#: another way, re-read by the lab: (hero, slot) -> {"text", "old", "new"}.
DAMAGE_DEALT_REREAD = {
    ("gordon", "skill_2"): {
        "text": "'increasing Lancer's Damage Dealt by 30/60/90/120/150 % ... for 1 turn, every 3 turns'",
        "old": "a damage PACKET (the army engine's duration rule: a +damage row lasting one turn is a packet), +150 % of the "
               "Lancers' law damage on the Skills channel every 3 turns",
        "new": "the Lancers' damage-dealt pile, both channels, on its turns (every 3 turns, for 1 turn)"},
    ("flint", "skill_1"): {
        "text": "'Flint increases his infantry's Damage Dealt by 20/40/60/80/100 %'",
        "old": "a damage PACKET every turn, +100 % of the Infantry's law damage on the Skills channel",
        "new": "the Infantry's damage-dealt pile, both channels, every turn the Infantry attack"},
    ("dominic", "skill_2"): {
        "text": "'equips his Lancers with ... spikes, increasing their damage dealt per attack by 12/24/36/48/60 %'",
        "old": "INERT: the row lasts '1 Attacks', so it is never an active status (pvp_turn_engine._row_active_for_effect) "
               "and, paired with the skill's damage-taken row, never a packet (tagged Normal)",
        "new": "the Lancers' damage-dealt pile, both channels, on every Lancer attack (its fire turns) -- Ahmose S3's "
               "'damage per attack' row, the same words, already reads so"},
}

#: FAMILY 2 with a target class -- "increasing Damage Dealt to Lancer by X %, and to Infantry by Y % for all troops"
#: (Bradley S2) / "increasing all troops' Damage Dealt to Lancers by X % and Y % to Infantry" (Karol S2).  The catalog codes
#: them as enemy damage-TAKEN increases on the enemy Lancers / Infantry (FAMILY 1's arithmetic: a product with every other
#: factor); the lab reads the wording -- every friendly class's damage dealt AGAINST that enemy class, in the damage-dealt
#: pile (`LabMods` per-target part), both channels, ADDING with the other damage-dealt rows (ADOPTED by wording; Bradley's
#: tooltip reads "DD to Lancers +6 %/lv, to Infantry +5 %/lv", GAME_RULES s.6h; no battle separates the two readings).
DAMAGE_DEALT_TO_CLASS = {
    ("bradley", "skill_2"): "'increasing Damage Dealt to Lancer by 6/12/18/24/30 %, and to infantry by 5/10/15/20/25 % for "
                            "all troops' (tooltip 'DD to Lancers +6 %/lv, to Infantry +5 %/lv', GAME_RULES s.6h)",
    ("karol", "skill_2"): "'increasing all troops' Damage Dealt to Lancers by 6/12/18/24/30 % and 5/10/15/20/25 % to "
                          "Infantry'",
}

#: FAMILIES 3 and 4 -- the three "damage bonus coded as Attack" proxies of the QA list (2026-10-02; MISENCODED until this
#: sweep), rebuilt from the text by `lab_rows` at the catalog's face-value size (the owner's 2026-10-02 decision on these
#: rows was about their size, not their channel -- the 2026-10-10 brief, for Cara S2): (hero, slot) -> {"family", "text",
#: "old", "new"}.  Sonya S2's split takes the Attack share from the catalog's own Infantry / Marksman Attack rows and the
#: rest from the Lancer row; the rest must be a ladder of the text (else the proxy stays, flagged).
PROXY_REENCODED = {
    ("rufus", "skill_2"): {
        "family": 3, "text": "'dealing 12/24/36/48/60 % extra damage for each attack'",
        "old": "Marksman Attack +60 % on every Marksman strike (a stat: it multiplies every hit, bursts included, and ADDS "
               "with the other Attack rows)",
        "new": "a Friend Marksman Damage Dealt +60 % row on the NORMAL channel, in the EXTRA-DAMAGE pile (credited to the "
               "normal attack, x (1 + P), lifting the Marksmen's extra-damage bursts), on every Marksman strike"},
    ("sonya", "skill_2"): {
        "family": 3, "text": "'making her Lancers deal 15/30/45/60/75 % more damage every 2 attacks and increasing Attack "
                             "by 5/10/15/20/25 % for all troops for 1 turn'",
        "old": "Attack +25 % (Infantry, Marksmen) and Lancer Attack +100 % (the 75 % folded into Attack) for 1 turn every 2 "
               "Lancer strikes; the +100 % has no ladder in the text, so a level below 5 kept it",
        "new": "Attack +25 % for all three classes for 1 turn, plus a Friend Lancer Damage Dealt +75 % row on the NORMAL "
               "channel in the EXTRA-DAMAGE pile (credited to the Lancers' normal attack), every 2 Lancer strikes"},
    ("cara", "skill_2"): {
        "family": 4, "text": "'increasing normal attack damage by 10/15/20/25/30 % for all troops'",
        "old": "Attack +30 % for all troops (a stat: it reaches every hit and every burst)",
        "new": "Damage Dealt +30 % on the NORMAL channel for all troops -- Reina S1's encoding: never a burst"},
}

#: FAMILY 4 -- "increasing normal attack damage by X %": a NORMAL-channel damage increase (the normal channel of the
#: damage-dealt pile) that never reaches a burst.  (hero, slot) -> (status, evidence).
NORMAL_ATTACK_ROWS = {
    ("reina", "skill_1"): ("MEASURED", NORMAL_ONLY_MEASURED[("reina", "skill_1")]),
    ("cara", "skill_2"): ("ADOPTED", "by wording (2026-10-10 sweep): 'increasing normal attack damage by 10/15/20/25/30 % "
                                     "for all troops' -- Reina S1's words; rebuilt from the Attack proxy (PROXY_REENCODED)"),
}

#: FAMILY 6 -- enemy stat cuts ("reducing (all) enemy troops' Defense / Attack / Lethality by X %"): ONE divisor
#: 1 / (1 + sum of the cuts) per (side, class, stat) (`pvp_turn_engine._Mods.add_cut_stat`); every such catalog row is on
#: that path (the sweep found none off it).  MEASURED on: (hero, slot) -> evidence; every other cut ADOPTED (Test E).
#: (Damage-taken cuts: one pooled divisor, MEASURED on the Ahmose ladder, design 4.7.)
STAT_CUT_MEASURED = {
    ("hendrik", "skill_1"): "M02 More_Joiner_Tests 2026-10-09: Hendrik L4 (-20 % enemy Defense) alone reads clock x1.2154 / "
                            "burst x1.1994 -- the divisor x1.20 on everything (the signed reading beside the attacker's "
                            "Gatot +12 % Defense would read x1.234); GAME_RULES s.6v",
}

#: Rows whose text carries one of the six wordings and that the lab deliberately LEAVES as they are:
#: (hero, slot) -> (family, reason).  (Sonya S1, left here on 2026-10-10 while its two battles disagreed, is FAMILY 7
#: since 2026-10-11: `PET_FED_DAMAGE_ROWS`, decided by the Sonya battles of 2026-10-10.)
WORDING_LEFT = {
    ("molly", "skill_2"): (2, "'all troops' attack a 50% chance of increasing damage dealt by + 10..50 %' stays a "
                              "direct-damage proc (a packet): the owner rule of 2026-10-01 (GAME_RULES s.3) lists it with "
                              "Mia S2, Alonso S3, Philly S2 and Gregory S2 as procs that deal damage directly (Mia S2: 23 "
                              "triggers / 32,814 direct kills in T12_05)"),
    ("bahiti", "skill_2"): (2, "Molly S2's words; the catalog has no row for it (UNMODELLED)"),
    ("wu ming", "skill_3"): (2, "'increasing troops' SKILL damage dealt by 5..25 %': the text names the skill channel, the "
                                "catalog row is on it"),
    ("hector", "skill_2"): (2, "'Infantry's Damage Dealt by 100..200 % ... effective for 10 attacks, each attack's boost 85 % "
                               "of the previous': a decaying boost the catalog folds into a passive average -- a mechanism "
                               "of its own, not this family's arithmetic"),
    ("renee", "skill_2"): (2, "damage dealt to MARKED targets: Renee's mark mechanics "
                              "(pvp_turn_engine._is_mark_companion_skill), not a pile row"),
    ("renee", "skill_3"): (2, "damage dealt to MARKED targets, coded as a received-hit damage-taken row: the mark "
                              "mechanics"),
    ("flora", "skill_2"): (3, "'joint attacks dealing 5..25 % extra damage': no cadence ('every N'); the passive Lancer "
                              "Damage Dealt row on the Normal channel stays as coded"),
    ("viveca", "skill_2"): (3, "'Attacks have a 20% chance to deal 20..100 % extra damage': a chance burst, not the "
                               "'every N' form; a packet as coded"),
    ("nora", "skill_2"): (3, "'a 20% chance of dealing 20..100 % extra damage to all enemies on attack': a chance burst"),
    ("hendrik", "skill_3"): (5, "'launch an attack, dealing 8..40 % damage to all enemies' every 3 turns: not 'an extra "
                                "attack'; a packet of its own (design T4: its size and pooling unmeasured)"),
    ("freya", "skill_2"): (5, "'After launching a normal attack, she has a 50% chance of performing Reap, dealing 20..100 % "
                              "damage': not 'an extra attack', and report_007 credits it Kills (20 procs / 84,335 direct "
                              "kills): a packet"),
    ("hector", "skill_3"): (5, "'a 25% chance of dealing 120..200 % damage on attack': not 'an extra attack'; a chance "
                               "packet as coded"),
    ("sonya", "skill_3"): (5, "'Her Lancers deal 50..250 % damage every 5 turns and stun the target': a packet as coded"),
    # Gen-17 (2026-12-09): two near misses of FAMILY 3, left as the catalog codes them (no Gen-17 report read)
    ("bertha", "skill_2"): (3, ("'empowers every 2nd Lancer attack, increasing its damage by 25..125 %': the every-N "
                               "own-event meaning without the family's words ('extra / additional / more damage'); a "
                               "packet of its own as coded (Ursar S3's catalog row), pile membership OPEN")),
    ("eleanor", "skill_2"): (3, ("'a 50% chance of dealing 20..100 % extra damage to targets with each attack': a chance "
                                "burst (Viveca S2's form), not the 'every N' form; a packet as coded. Its second clause, "
                                "'increasing Marksman damage inflicted by 8..40 % for 1 turn', is FAMILY 2's meaning in "
                                "other words on the same per-attack roll: Molly S2's direct-damage proc (the owner rule "
                                "of 2026-10-01, GAME_RULES s.3), a packet as coded; a one-turn status instead is OPEN (the "
                                "same rule has a per-attack skill whose text gives a duration last as written)")),
}

#: CLASS-TIED SKILLS (2026-10-11; ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md row 22): a non-passive skill whose trigger
#: NEEDS troops of a class -- its own damage packet dealt by that class ("her Lancers deal X % damage every 5 turns": the
#: rows `is_packet_row` reads as packets) or a counter of that class's attacks / strikes ("every 2 attacks, Lancers ...")
#: -- does not trigger and is not counted when its side deployed no troops of that class (`tied_classes`,
#: `Channels._triggers`).  The army engine's trigger function falls back to the captain's class slot when no candidate
#: class stands (`pvp_turn_engine._trigger_count_for_skill`; unchanged for the army engine): it counted C06's Sonya S3 37
#: times.  NOT tied, by the reports: a turn-cadenced or chance BUFF without a damage packet of its own -- Gordon S2
#: ("increasing Lancer's Damage Dealt ... for 1 turn, every 3 turns") fires with no Lancers deployed in 15 recorded
#: reports (2 to 95 triggers: LabRat 1v1 x5, FarSeer 1v1, MuellerAlpaca 1v1, ENIF1b R01-R04, ENIF3 R08-R10, exp4c) --
#: and a passive row never triggers.  (hero, slot) -> the reports that read the zero; every other tied skill ADOPTED by
#: analogy.  "Deployed" = the side's troops of that class at the start of the battle (a class wiped mid-battle keeps the
#: engine's reading, unmeasured).
CLASS_TIED_MEASURED = {
    ("sonya", "skill_2"): "C06 2026-10-10 (Joiner_Controls; Sonya L5 as Mr Garvey's Lancer captain, no Lancers deployed): "
                          "0 triggers -- 'making her Lancers deal 15..75 % more damage every 2 attacks'",
    ("sonya", "skill_3"): "C06 2026-10-10: 0 triggers -- 'Her Lancers deal 50..250 % damage every 5 turns' (the engine "
                          "counted 37 in the C06 replay before 2026-10-11)",
    ("gordon", "skill_1"): "seven Gordon-led reports with no Lancers deployed record 0 triggers -- 'Every 2 attacks, "
                           "Lancers deal 20..100 % extra damage': LabRat 1v1 x5 and FarSeer 1v1 (2026-07-11), "
                           "MuellerAlpaca 1v1 (Gordon lvl 51)",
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
             "Gatot mirror battery; Royal Legion (S3) and S1 are absorbed in the cells: GATOT_S1) and the Gatot shield "
             "is a flat absorb once per turn for the whole shielded class (form MEASURED: E02 / E03 2026-10-10, 3A / "
             "3B / 3C 2026-10-17; size SUPPORTED, about 0.41-0.45 T1 Infantry a turn at L2, 0.50 at L3 (3D B00048 "
             "2026-10-19); growth with level and Attack OPEN: budget off, naive lower-bound clock + monotonicity guard)",
    "vulcanus": "frozen kit: the corpus records no Vulcanus level (all null; the True Strike ladder V01-V06 records "
                "S3 only), so the channels take level 5 (S1 20 %, S2 +100 %, S3 60 %) while the frozen folds are "
                "level 1; at level 1 the channels reproduce all but one of the frozen kit's rows (19 of 20 at R2; "
                "20 of 21 with the True Strike ladder V01-V06; the one loss is a Gatot-guard abstain).  Kept until the "
                "four catalog discrepancies against the measured mechanics (VULCANUS_CATALOG_DISCREPANCIES) are "
                "settled in R4 / R5",
}

#: GATOT S1 AND S3 against the panel (2026-10-19, round 3 of the gap tests, gap_tests_round3_gatot_shield_size.py):
#:   * S1 ("Infantry Defense +x %") sits OUTSIDE the stat panel -- MEASURED: a Gatot-led attacker's panel rises by the
#:     SAME points on Attack and on Defense (Colonel Mueller +301.9 / +302.0, Alpaca +337.9 / +337.9): that is the
#:     hero's own stat block, and S1's +12 / +18 points (L2 / L3) are not in it, so S1 has to be applied on top of the
#:     panel; S3 (the enemy's Attack -x %) DIVIDES (the stat-cut rule, Test E 2026-10-10), also outside the panel.
#:   * the lab engine (checked 2026-10-20): a Gatot captain is FROZEN (`FROZEN_CAPTAINS`), so `side_spec_from_corpus` /
#:     `side_spec_from_profile` skip it and none of its catalog rows reach the channels; the frozen kit applies NO S1 (no
#:     fold in stage5_composition._hero_folds / kits.fold_plan) and leaves S3 (Royal Legion) "absorbed in the measured
#:     cells" (kits.fold_rules; stage5_composition._hero_folds' double-count guard).  So neither S1 nor S3 is applied on
#:     the full path, nor on the one-direction diagnostic run (the same armies and kits).  That is the frozen kit's
#:     design: the K / G cells were solved on Gatot-led instruments (K(Inf->Inf) is the Lab-Rat Gatot mirror battery),
#:     so whatever S1 / S3 did there sits in the cells.  Probe 2026-10-20 (the validator path, channels on, every corpus
#:     row with a Gatot captain, S1 at its recorded level or 5): applying S1 on top moves the 13 MuellerAlpaca 1v1 rows
#:     (Mueller's Gatot L1, observed 132-237 turns) AWAY from the reports (e.g. 136 -> 144 against 132), flips no
#:     REPRODUCED row, and turns two abstains into answers (A04 reproduced, manual_ladder_n5_inf not).  So S1 stays
#:     OFF by default (ADOPTED: absorbed in the cells, the double-count guard) and is a BRANCH: `gatot_s1=True` on the
#:     adapters sends a frozen Gatot captain's skill 1 alone through the channels' stat-skill rule.  OPEN until a
#:     Gatot-led instrument whose S1 level differs from the cell-sourcing instrument's separates the two.
GATOT_S1 = {
    "panel": "MEASURED outside the panel (Mueller +301.9 / +302.0, Alpaca +337.9 / +337.9 on Attack / Defense)",
    "default": "not applied: absorbed in the measured cells (frozen Gatot kit; double-count guard) -- ADOPTED",
    "branch": "adapters gatot_s1=True: skill 1 alone through the channels' stat-skill rule (Infantry Defense x (1 + x) "
              "at the recorded level, else level 5)",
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
    Ahmose S1 attack pause (game text).  `pet_component` (2026-10-11, `PET_FED_DAMAGE_ROWS`): {class name: Fraction}
    -- the base p the pet-fed pile (Sonya S1) holds on that class on that day, a measured INPUT (no screen gives it; the
    lab read 0.075 on 2026-10-09 and about 0.60 on 2026-10-10 for Mr Garvey's Marksmen).  The name keeps the
    2026-10-11 reading (one component of the captain's pet Lethality bonus); that identity is OPEN again since
    2026-10-17 (register row 13).  None, or a class the mapping does not name, = unknown: p = 0 (the rows at face value,
    an upper bound) and the battle is flagged unvalidated."""
    role: str = "rally"
    entries: tuple = ()
    widgets_in_panel: bool = True
    only_lab_kit_rows: bool = False
    pause: bool = True
    seoyoon_via_channels: bool = True
    pet_component: dict | None = None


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


# =========================================================================== packets
def is_packet_row(row, rows) -> bool:
    """True for a row that deals its OWN damage packet (a Kills row of its own in the report).  The army engine's
    rule (`pvp_turn_engine._row_is_direct_damage_for_skill`) with one change: a row the catalog puts on the
    NORMAL damage channel is an increase on the class's normal attack on its turns, never a packet, whatever its
    duration (the army rule makes every +damage row lasting one turn a packet).  `NORMAL_CHANNEL_ROWS` lists the
    rows this moves and their evidence.  (An EXTRA ATTACK skill's rows are packets by this rule; the skill is
    read as an extra attack instead, `is_extra_attack`.)  2026-10-10 (FAMILY 2, `DAMAGE_DEALT_REREAD`): a row worded
    "increasing ... Damage Dealt by X %" is a damage-dealt increase, never a packet (Gordon S2, Flint S1)."""
    if row.damage_category == DamageCategory.NORMAL:
        return False
    if _dd_reread(row):
        return False
    return pte._row_is_direct_damage_for_skill(row, rows)


def _row_key(row) -> tuple:
    """(normalized hero, slot) of a catalog row (SkillEffect.hero / .source)."""
    return (str(row.hero).casefold(), pte._slot_from_source(row.source))


def _is_dd_increase(row) -> bool:
    return (row.side == AffectingSide.FRIEND and row.attribute == SkillAttribute.DAMAGE_DEALT
            and pte._row_amount(row) > 0.0)


def _is_foe_dt_increase(row) -> bool:
    return (row.side == AffectingSide.FOE and row.attribute == SkillAttribute.DAMAGE_TAKEN
            and pte._row_amount(row) > 0.0)


def _dd_reread(row) -> bool:
    """2026-10-10 (FAMILY 2): a damage-dealt increase of a `DAMAGE_DEALT_REREAD` skill -- the damage-dealt pile on both
    channels while active, never a packet."""
    return _row_key(row) in DAMAGE_DEALT_REREAD and _is_dd_increase(row)


def reread_rows(skill) -> list:
    """2026-10-10 (FAMILY 2): the rows of `skill` the army engine makes packets that the lab reads as damage-dealt
    increases in the pile (Gordon S2, Flint S1) -- status rows, so the skill keeps a window."""
    rows = tuple(skill.rows)
    return [r for r in rows if pte._row_is_direct_damage_for_skill(r, rows) and _dd_reread(r)]


def dd_to_class(skill, row) -> bool:
    """2026-10-10 (`DAMAGE_DEALT_TO_CLASS`): an enemy damage-taken row of Bradley S2 / Karol S2, read as its wording --
    every friendly class's damage dealt against that enemy class."""
    return ((skill.owner.casefold(), skill.slot) in DAMAGE_DEALT_TO_CLASS and _is_foe_dt_increase(row)
            and row.receiver != EffectReceiver.TARGET)


def _add_dd_to_class(mods, row, skill) -> None:
    """One `DAMAGE_DEALT_TO_CLASS` row: every friendly class's damage-dealt pile against the row's enemy class (the
    per-target part of `LabMods`: it ADDS with the class's other damage-dealt rows when that class is hit), both
    channels -- "for all troops"."""
    target = TroopType(row.receiver.value)
    for dealer in pte.ORDER:
        mods.add_dd(skill.side, dealer, pte._row_amount(row), DamageCategory.BOTH, target_troop=target)


def is_next_attack_rider(skill, row) -> bool:
    """2026-10-10 (FAMILY 1, kind "next_attack"): a "next attack" damage-taken row of Gwen S2 / Vulcanus S2 -- a target
    damage-taken factor on the side's NEXT attack event after the one that fired it (`Channels._resolve_riders`), never a
    multiplier on the firing skill's own packet (the army engine's `_instant_target_dt` reading)."""
    spec = TARGET_DT_ROWS.get((skill.owner.casefold(), skill.slot))
    return bool(spec) and spec["kind"] == "next_attack" and pte._is_next_attack_dt_row(row)


def _add_rider(mods, row, skill, dealer, a, d) -> None:
    """One NEXT-ATTACK RIDER on the attack event of class `dealer` this turn: that class's hits on the row's receiver --
    "the target" = the struck front class, a class row its class -- x (1 + x) on the row's channels, a damage-taken
    factor of its own (`LabMods.add_curse`, the product)."""
    target_side = pte._target_side_for(row, skill)
    front = pte._front(pte._side_stacks(target_side, a, d))
    for target_troop in pte._receivers_for(row, front.troop if front else None):
        if target_troop is not None:
            mods.add_curse(skill.side, dealer, target_troop, pte._row_amount(row), row.damage_category)


def lab_rows(hero: str, slot: str, rows) -> tuple:
    """(rows, notes): a skill's catalog rows as the lab engine reads them, and one (rule, status, source) per re-encoding
    applied -- RETAGGED_BOTH (2026-10-09) and the wording families of the 2026-10-10 sweep (FAMILY 1 `TARGET_DT_ROWS`
    retags / retargets, FAMILY 2 `DAMAGE_DEALT_REREAD`, FAMILIES 3 / 4 `PROXY_REENCODED`).  Pure: the catalog rows are not
    changed.  `Channels._build_skill` and the catalog sweeps read every skill through it."""
    key = (hero.casefold(), slot)
    rows = tuple(rows)
    notes = []
    if any(_retag_both(key, r) for r in rows):
        # 2026-10-09 (RETAGGED_BOTH): "increasing damage dealt by" is Jasser / Jessie's wording -- both channels
        rows = tuple(replace(r, damage_category=DamageCategory.BOTH) if _retag_both(key, r) else r for r in rows)
        notes.append(("its damage-dealt increases read on BOTH channels (the catalog tags them Normal)", "ADOPTED",
                      f"by wording: {RETAGGED_BOTH[key]}"))
    if key in DAMAGE_DEALT_REREAD:
        spec = DAMAGE_DEALT_REREAD[key]

        def fix_dd(r):
            if not _is_dd_increase(r):
                return r
            if r.duration_unit in (TriggerUnit.ATTACKS, TriggerUnit.STRIKES):
                r = replace(r, duration_unit=TriggerUnit.TURNS)       # "per attack": a status on its fire turn
            if r.damage_category != DamageCategory.BOTH:
                r = replace(r, damage_category=DamageCategory.BOTH)
            return r
        rows = tuple(fix_dd(r) for r in rows)
        notes.append((f"its damage-dealt increase read in the damage-dealt pile on BOTH channels while active (FAMILY 2; "
                      f"the catalog: {spec['old']})", "ADOPTED",
                      f"by wording: {spec['text']} -- 'increasing damage dealt by' (MEASURED for Jasser: R09 / R10, G04 / "
                      "G08); brief 2026-10-10"))
    spec = TARGET_DT_ROWS.get(key)
    if spec and (spec.get("retag") or spec.get("retarget")):
        def fix_dt(r):
            if not _is_foe_dt_increase(r):
                return r
            if spec.get("retag") and r.damage_category != DamageCategory.BOTH:
                r = replace(r, damage_category=DamageCategory.BOTH)
            if spec.get("retarget") and r.receiver != EffectReceiver.TARGET:
                r = replace(r, receiver=EffectReceiver.TARGET, specific_target="Target")
            return r
        rows = tuple(fix_dt(r) for r in rows)
        what = " and ".join(w for w, on in (("read on BOTH channels", spec.get("retag")),
                                            ("read on the struck (front) class", spec.get("retarget"))) if on)
        notes.append((f"its target damage-taken increase {what} (FAMILY 1; {spec['note']})", "ADOPTED",
                      f"by wording: {spec['text']} -- a target damage-taken increase is the struck target's own factor "
                      "on every hit (MEASURED Gwen S1 / Mia S1); 'the target' = the struck class (owner rule "
                      "2026-07-25); brief 2026-10-10"))
    if key in PROXY_REENCODED:
        rebuilt, ok = _rebuild_proxy(hero, slot, key, rows)
        spec = PROXY_REENCODED[key]
        if ok:
            rows = rebuilt
            notes.append((f"rebuilt from the text (FAMILY {spec['family']}): {spec['new']} -- the catalog's proxy: "
                          f"{spec['old']}", "ADOPTED",
                          f"by wording: {spec['text']}; size at face value (owner 2026-10-02), channel by wording "
                          "(brief 2026-10-10)"))
        else:                                                                 # pragma: no cover -- the catalog's values
            notes.append((f"NOT rebuilt (the text's ladders do not split the catalog's proxy value): the proxy is "
                          f"applied as coded: {spec['old']}", "MISENCODED", spec["text"]))
    return rows, notes


def _rebuild_proxy(hero: str, slot: str, key, rows) -> tuple:
    """(rows, ok): a `PROXY_REENCODED` skill's Attack proxy rebuilt from its text, at the catalog's own values."""
    def as_damage(r, value=None):
        r = replace(r, attribute=SkillAttribute.DAMAGE_DEALT, category=SkillCategory.DAMAGE_DEALT,
                    damage_category=DamageCategory.NORMAL)
        if value is None:
            return r
        whole = pte._row_amount(r)
        return replace(r, amount=r.amount * value / whole, amount_per_proc=value)

    def is_attack_up(r):
        return (r.side == AffectingSide.FRIEND and r.attribute == SkillAttribute.ATTACK and pte._row_amount(r) > 0.0)
    if key in (("cara", "skill_2"), ("rufus", "skill_2")):
        # the whole Attack row is the text's damage row: "normal attack damage +x" (FAMILY 4) / "x extra damage for
        # each attack" (FAMILY 3); the same value, another channel
        return tuple(as_damage(r) if is_attack_up(r) else r for r in rows), True
    if key == ("sonya", "skill_2"):
        # "Lancers deal x more damage every 2 attacks and Attack +y for all troops": the catalog folds x into the Lancer
        # row (x + y) and codes y alone on the Infantry / Marksmen.  y from those rows, x = the Lancer row - y, which
        # must be a ladder of the text
        lancer = [r for r in rows if is_attack_up(r) and r.receiver == EffectReceiver.LANCER]
        others = {pte._row_amount(r) for r in rows if is_attack_up(r) and r.receiver != EffectReceiver.LANCER}
        if len(lancer) != 1 or len(others) != 1:
            return rows, False
        y = next(iter(others))
        whole = pte._row_amount(lancer[0])
        x = whole - y
        if not any(abs(l[0][4] - x) < lab.EPS for l in ladders(hero, slot)):
            return rows, False
        out = []
        for r in rows:
            if r is lancer[0]:
                out.append(replace(r, amount=r.amount * y / whole, amount_per_proc=y))     # Attack +y, as the others
                out.append(as_damage(r, x))                                                # the Lancers' x
            else:
                out.append(r)
        return tuple(out), True
    return rows, False                                                         # pragma: no cover


def is_extra_attack(skill) -> bool:
    """True for a skill read as an EXTRA ATTACK (`EXTRA_ATTACK_SKILLS`): never a packet, never a modifier row."""
    return (skill.owner.casefold(), skill.slot) in EXTRA_ATTACK_SKILLS


def extra_row(skill, row) -> bool:
    """True for a row of the EXTRA-DAMAGE pile: a FRIEND +Damage Dealt row of a member skill (`EXTRA_DAMAGE_ROWS`)."""
    return ((skill.owner.casefold(), skill.slot) in EXTRA_DAMAGE_ROWS and row.side == AffectingSide.FRIEND
            and row.attribute == SkillAttribute.DAMAGE_DEALT and pte._row_amount(row) > 0.0)


def is_extra_burst(skill) -> bool:
    """True for a member skill whose extra damage is its OWN packet (a Kills row): lifted by the pile."""
    rows = tuple(skill.rows)
    return any(extra_row(skill, r) and is_packet_row(r, rows) for r in rows)


def deals_damage(skill) -> bool:
    """`pvp_turn_engine._is_damage_bearing_rows` on the lab reading of the packet rows (`is_packet_row`); an EXTRA
    ATTACK skill deals no packet (its damage is the extra attack, `Channels.extra_attack`)."""
    if is_extra_attack(skill):
        return False
    rows = tuple(skill.rows)
    return any(is_packet_row(r, rows) for r in rows) or any(pte._is_next_attack_dt_row(r) for r in rows)


def normal_channel_rows(skill) -> list:
    """The rows of `skill` that the army engine makes packets and the lab engine reads as NORMAL-channel
    increases on the normal attack (in the extra-damage pile when `extra_row`, else in the damage-dealt pile).
    (A FAMILY 2 re-read row is not one: `reread_rows`.)"""
    rows = tuple(skill.rows)
    return [r for r in rows if pte._row_is_direct_damage_for_skill(r, rows)
            and r.damage_category == DamageCategory.NORMAL]


def _retag_both(key, row) -> bool:
    """A damage-dealt INCREASE row tagged Normal of a `RETAGGED_BOTH` skill (read on BOTH channels)."""
    return (key in RETAGGED_BOTH and row.side == AffectingSide.FRIEND and row.attribute == SkillAttribute.DAMAGE_DEALT
            and row.damage_category == DamageCategory.NORMAL and pte._row_amount(row) > 0.0)


def _add_extra(mods, row, skill, only=None) -> None:
    """One active extra-damage row credited to the normal attack into the pile of its (side, class): a FRIEND row,
    so the skill's own side; `only` = the classes that rolled a per-attack chance effect (None: every receiver)."""
    for troop in pte._receivers_for(row):
        if troop is not None and (only is None or troop in only):
            mods.add_extra(skill.side, troop, pte._row_amount(row))


def pet_fed_row(skill, row) -> bool:
    """True for a row of the PET-FED pile (`PET_FED_DAMAGE_ROWS`, 2026-10-11): a FRIEND +Damage Dealt row of a member
    skill (Sonya S1's "increasing Damage by X %") -- never in the damage-dealt pile, never in the extra-damage pile."""
    return ((skill.owner.casefold(), skill.slot) in PET_FED_DAMAGE_ROWS and row.side == AffectingSide.FRIEND
            and row.attribute == SkillAttribute.DAMAGE_DEALT and pte._row_amount(row) > 0.0)


def tied_classes(skill) -> list:
    """2026-10-11 (`CLASS_TIED_MEASURED`, register row 22): the own classes whose troops a non-passive skill's trigger
    needs -- the classes of its own damage packet (`is_packet_row`: "her Lancers deal X % damage"), else, for a skill
    counted on attacks / strikes, the counted classes (`pvp_turn_engine._trigger_candidate_troops`: "every 2 attacks,
    Lancers ..."; a joiner's side-wide counter names none); [] for a side-wide trigger (passive, or a turn cadence /
    chance without a packet of its own: Gordon S2 fires with no Lancers)."""
    if skill.is_passive:
        return []
    rows = tuple(skill.rows)
    packets = pte._unique_troops(pte._row_troop(r) for r in rows if is_packet_row(r, rows))
    if packets:
        return packets
    if pte._skill_trigger_unit(skill) in (TriggerUnit.ATTACKS, TriggerUnit.STRIKES):
        return [t for t in pte._trigger_candidate_troops(skill) if t is not None]
    return []


def _add_pet(mods, row, skill, only=None) -> None:
    """One active pet-fed row into the pile of its (side, class): a FRIEND row, so the skill's own side -- a captain's
    and a joiner's rows alike (one rule); `only` = the classes that rolled a per-attack chance effect (None: every
    receiver)."""
    for troop in pte._receivers_for(row):
        if troop is not None and (only is None or troop in only):
            mods.add_pet(skill.side, troop, pte._row_amount(row))


def is_target_curse(skill, row) -> bool:
    """True for a row of a TARGET CURSE (`TARGET_CURSES`, 2026-10-10): the FOE damage-taken increase of a per-attack
    chance skill (Mia S1 "cursing the target, increasing their damage taken"; Flora S1 "increasing enemies' Damage
    Taken", the 2026-10-10 sweep) -- read as a target-damage-taken factor on the hits it covers that turn (since
    2026-10-17 the rolling class's and every later-attacking friendly class's, `CURSE_COVERAGES`), bursts included,
    instead of the army engine's per-attack guardrail."""
    return ((skill.owner.casefold(), skill.slot) in TARGET_CURSES and row.side == AffectingSide.FOE
            and row.attribute == SkillAttribute.DAMAGE_TAKEN and pte._row_amount(row) > 0.0
            and pte._is_per_attack_effect(skill))


def curse_covered(rolled, attacking=None, coverage: str = "cross_class") -> list:
    """The friendly classes (TroopType, in the attack order `pte.ORDER`) whose hits on the struck class a TARGET CURSE
    covers this turn, given the classes that rolled it (`rolled`, the effect's procced classes unioned over the copies)
    and the classes that attack this turn (`attacking`; None = every class -- a class that does not attack makes no
    roll).  "cross_class" (the DEFAULT, 2026-10-17, SUPPORTED for Mia by 8A): the class that rolled first in the attack
    order and every class after it -- the struck class is cursed for the REST of the turn; "own_class" (branch, the
    2026-10-10 reading, REJECTED by 8A): the rolling classes only.  Each covered class gets the curse ONCE however many
    classes or copies rolled (`CURSE_COVERAGES`)."""
    if coverage not in CURSE_COVERAGES:
        raise ValueError(f"curse coverage {coverage!r}: one of {CURSE_COVERAGES}")
    order = [t for t in pte.ORDER if attacking is None or t in attacking]
    rolled_here = [t for t in order if t in rolled]
    if not rolled_here:
        return []
    if coverage == "own_class":
        return rolled_here
    return order[order.index(rolled_here[0]):]


def _add_curse(mods, row, effect, a, d, coverage: str = "cross_class", attacking=None) -> None:
    """One rolled TARGET CURSE (`TARGET_CURSES`) this turn on the row's receiver -- "the target" = the enemy FRONT class,
    the struck class (`pvp_turn_engine._receivers_for`) -- x (1 + x) on the row's channels for the hits of every class it
    covers (`curse_covered`: since 2026-10-17 the first class that rolled it and every friendly class attacking after
    it; the branch "own_class" the rolling classes only).  The structure of the army engine's
    `_apply_per_attack_row_to_mods` (same receivers, same rolling classes); the factor is a damage-taken one, its own
    product (`LabMods.add_curse`), on the normal hits AND the bursts, instead of a damage-dealt increase in the pile."""
    skill = effect.skill
    covered = curse_covered(effect.procced_classes, attacking, coverage)
    if not covered:
        return
    target_side = pte._target_side_for(row, skill)
    front = pte._front(pte._side_stacks(target_side, a, d))
    amount = pte._row_amount(row)
    for target_troop in pte._receivers_for(row, front.troop if front else None):
        for dealer in covered:
            mods.add_curse(skill.side, dealer, target_troop, amount, row.damage_category)


def _lift_status(lifter, burst) -> tuple:
    """(status, evidence) of a lift (lifting member key, lifted burst key): the battle that read it, or ADOPTED."""
    return MEASURED_LIFTS.get((lifter, burst), (
        "ADOPTED", f"{lifter[0]} {lifter[1]} on {burst[0]} {burst[1]}: no battle read this pair -- by the pile's rule "
                   "(EXTRA_DAMAGE_ROWS: the Aisling S2 / S3 lift MEASURED)"))


# =========================================================================== channel statuses
def channel_of(skill, row, level_row_=None, level=None, coverage: str = "cross_class") -> tuple:
    """(channel name, status) of one row as the engine applies it (design 4.7 table).  `level_row_` is the row
    at the skill's level (the value applied; the measured range of a cut is judged on it); `level` the skill's
    level (an EXTRA ATTACK's size is MEASURED at the levels a battle fought); `coverage` the TARGET CURSE coverage the
    battle runs (`CURSE_COVERAGES`, 2026-10-17)."""
    rows = tuple(skill.rows)
    key = (skill.owner.casefold(), skill.slot)
    if key in MISENCODED:
        return (f"{'shield proxy row' if key in SHIELDS else 'proxy row'}: {MISENCODED[key]} -- applied as coded"
                + ("; no absorb (damage-to-HP conversion unmeasured)" if key in SHIELDS else ""), "MISENCODED")
    if is_extra_attack(skill):
        # 2026-10-09 (EXTRA_ATTACK_SKILLS): the catalog's flattened packet row read as an extra NORMAL attack
        spec = EXTRA_ATTACK_SKILLS[key]
        return ("EXTRA ATTACK on its turns: X % of the class's normal event (law rate x damage-dealt pile x "
                "damage-taken factors x (1 + the extra-damage pile's kill-dash members active that turn)), credited "
                "to the normal attack -- not a packet, no Kills-row burst of its own",
                "MEASURED" if level in spec["measured_levels"] else "ADOPTED")
    if _dd_reread(row):
        # 2026-10-10 (FAMILY 2, DAMAGE_DEALT_REREAD): "increasing ... Damage Dealt by" -- the pile, never a packet
        return ("damage-dealt increase by wording (FAMILY 2): one pile per (side, class, channel), 1 + sum, on BOTH "
                "channels while active -- not a packet", "ADOPTED")
    if pet_fed_row(skill, row):
        # 2026-10-11 (FAMILY 7, PET_FED_DAMAGE_ROWS): Sonya S1 -- the pile whose base p is the side's declared input (what
        # p is: OPEN since 2026-10-17)
        return ("pet-fed pile (FAMILY 7): adds with the class's other pet-fed rows into the pile whose base p is the "
                "side's declared pile base on that day; the class's damage x (1 + p + the pile) / (1 + p) -- normal hits, "
                "extra attacks and, through the credit rule, its bursts", PET_FED_DAMAGE_ROWS[key][0])
    if extra_row(skill, row):
        # 2026-10-09 (EXTRA_DAMAGE_ROWS): the EXTRA-DAMAGE pile
        if is_packet_row(row, rows):
            if key in MEASURED_BURSTS:
                # design 4.11 (v2.3): the dealer side of an own-event burst is MEASURED; the target side is a rule of
                # its own (ADOPTED, T4d), recorded by Channels._rules_static; the lift by the pile has its own rules
                return ("damage skill packet (own-event burst) in the extra-damage pile: skill % x (1 + the class's "
                        "other extra-damage rows active that turn) x the stack's law damage on its fire events, no "
                        "K_skill -- moves with the dealer's Attack x Lethality x damage dealt, exponent 1", "MEASURED")
            return ("damage skill packet in the extra-damage pile: skill % x (1 + the class's other extra-damage rows "
                    "active that turn) x the stack's law damage on its fire events, no K_skill", "ASSUMED")
        return ("extra-damage pile: adds with the class's other extra-damage rows while active; the class's normal "
                "attack x (1 + the pile), its extra-damage bursts lifted by the same; credited to the normal attack",
                EXTRA_DAMAGE_ROWS[key][0])
    if is_packet_row(row, rows):
        if key in MEASURED_BURSTS:
            # design 4.11 (v2.3): the dealer side of an own-event burst is MEASURED; the target side is a rule of its
            # own (ADOPTED, T4d), recorded by Channels._rules_static
            return ("damage skill packet (own-event burst): skill % x the stack's law damage on its fire events, "
                    "no K_skill -- moves with the dealer's Attack x Lethality x damage dealt, exponent 1", "MEASURED")
        return ("damage skill packet: skill % x the stack's law damage on its fire events, no K_skill", "ASSUMED")
    if pte._row_is_direct_damage_for_skill(row, rows):
        # the army engine's packet, read here on its NORMAL channel (is_packet_row); ASSUMED, evidence in
        # NORMAL_CHANNEL_ROWS
        return ("damage increase on the class's normal attack on its turns (NORMAL channel), in the damage-dealt "
                "pile, credited to the normal attack -- not a packet", "ASSUMED")
    amount = pte._row_amount(level_row_ if level_row_ is not None else row)
    if amount <= -1.0:
        return ("negation (row at -100 % or below): the channel is x0", "STRUCTURAL")
    timed = not skill.is_passive
    if row.attribute in pte.STAT_ATTRS:
        if skill.is_widget:
            # the special pile's factor on the whole stat: MEASURED for widgets (C06 2026-10-10, Health ladder) and, on
            # 2026-10-17, for a buff ITEM (test 4, B00019: a 10 % Lethality item makes every Lethality row of the panel
            # (1 + row) x 1.10 -- Infantry 417.5 -> 469.2, Marksman 631.9 -> 705.1 -- Aisling's bursts x1.101, and the
            # clock 162 turns = test 8C's 178 / 1.10, fought with both Wayne joiners still in: the whole stat on the turn
            # count as on the panel).  Items reach the engine through the panel only (no item row is built here)
            return ("widget: special pile (adds to items, its own factor on the panel)", "MEASURED")
        if amount > 0:
            measured = (row.attribute == SkillAttribute.HEALTH and skill.role == "captain" and not timed)
            return ("stat increase: one pile per (side, class, stat), face value, multiplying the panel",
                    "MEASURED" if measured else "ADOPTED")
        # FAMILY 6 (2026-10-10 sweep): every enemy stat cut is on this path; MEASURED for Hendrik S1 (M02 2026-10-09)
        return ("stat cut / self-penalty: one divisor 1/(1 + sum)",
                "MEASURED" if key in STAT_CUT_MEASURED and row.side == AffectingSide.FOE else "ADOPTED")
    if row.attribute == SkillAttribute.DAMAGE_TAKEN:
        if amount < 0:
            return ("damage-taken cut: one pooled divisor per (side, class, channel), per-turn schedule",
                    "MEASURED" if -amount <= lab.SKILLS[("ahmose", 1)].ladder[2] + lab.EPS else "ADOPTED")
        if dd_to_class(skill, row):
            # 2026-10-10 (DAMAGE_DEALT_TO_CLASS): "increasing Damage Dealt to Lancer / Infantry by" -- FAMILY 2's pile
            return ("damage dealt to a class by wording (FAMILY 2): every friendly class's damage-dealt pile against "
                    "this enemy class, on both channels, adding with the other damage-dealt rows -- not an enemy "
                    "damage-taken factor", "ADOPTED")
        if is_target_curse(skill, row):
            # 2026-10-10 (TARGET_CURSES): Mia S1 by its text -- a target-damage-taken curse; the label's status is its
            # COVERAGE's (2026-10-17: cross-class, SUPPORTED for Mia by 8A, ADOPTED for Flora; the own-class branch
            # ASSUMED); the form (bursts, the product with Gwen) has its MEASURED rule and the size its ASSUMED one
            # (Channels._rules_curse)
            if coverage == "own_class":
                return ("target curse (per attack, branch own_class): a class whose attack rolled it curses the struck "
                        "class for the rest of the turn -- that class's own hits on it (normal attack, extra attack, "
                        "bursts: the Kills-row credit) x (1 + x), a damage-taken factor of its own multiplying the "
                        "damage-dealt pile, the extra-damage pile and the other damage-taken factors", "ASSUMED")
            return ("target curse (per attack): a class whose attack rolled it curses the struck class for the rest of "
                    "the turn -- every later hit on it that turn, by that class and by every friendly class attacking "
                    "after it (normal attack, extra attack, bursts: the Kills-row credit), x (1 + x) once, a "
                    "damage-taken factor of its own multiplying the damage-dealt pile, the extra-damage pile and the "
                    "other damage-taken factors", TARGET_CURSES[key]["coverage"][0])
        if is_next_attack_rider(skill, row):
            # 2026-10-10 (FAMILY 1, "next attack"): Gwen S2 / Vulcanus S2 -- the factor path on the next attack event
            return ("next-attack rider: a target damage-taken factor of its own on the side's NEXT attack event after "
                    "the one that fired it (the next class in the attack order this turn, else the first class next "
                    "turn) -- that class's hits on the target, normal and bursts; not the firing skill's own packet",
                    "ADOPTED")
        # Gwen S1 (DT_INCREASE_MEASURED): G02 / G03 / G05 (2026-10-08, GAME_RULES s.6v) -- the clock moved by the full
        # 10 % and Aisling's S3 burst by 1.10 and 1.155: PERMANENT, the whole struck stack, bursts included; G02 / G03
        # (2026-10-09) -- Gwen L4 + Jasser L5 = the PRODUCT on the clock (1.5395 against 1.538-1.544; one pile 1.484)
        # and on the burst (1.498 against 1.49-1.50; one pile 1.433): its OWN factor, MEASURED.  Every other
        # "takes more" row keeps the same form by analogy, ADOPTED.
        if row.side == AffectingSide.FOE and pte._is_per_attack_effect(skill):
            # a per-attack chance curse outside TARGET_CURSES (none in the catalog since the 2026-10-10 sweep moved
            # Flora S1 in; the wording-family sweep fails on a new one) is NOT a status on the enemy here --
            # Channels._build_mods applies it through the army engine's per-attack guardrail (owner rule 2026-10-01,
            # pvp_turn_engine._apply_per_attack_row_to_mods), unchanged; the label says what the engine does
            return ("per-attack curse: each class that rolled it deals +x % on its NORMAL attack against the row's "
                    "receiver (the struck class for 'the target') that turn, in the damage-dealt pile -- not the "
                    "bursts (the army engine's per-attack guardrail)",
                    "ASSUMED" if key in CHANCE_FACE_VALUE_OPEN else "ADOPTED")
        if key in DT_INCREASE_MEASURED:
            return ("damage-taken increase ('takes more'): a permanent factor of its own on everything that hits the "
                    "struck stack, bursts included, multiplying the damage-dealt pile", "MEASURED")
        return ("damage-taken increase ('takes more'): its own factor while active, multiplying the damage-dealt pile, "
                "bursts included (Gwen S1's MEASURED form, generalised)", "ADOPTED")
    if row.attribute in (SkillAttribute.DAMAGE_DEALT, SkillAttribute.CRIT_RATE):
        if amount < 0:
            return ("damage-dealt cut: its own pooled divisor", "ADOPTED")
        if key in NORMAL_ATTACK_ROWS and row.damage_category == DamageCategory.NORMAL:
            # FAMILY 4 (2026-10-10 sweep): "normal attack damage +x" -- MEASURED normal-only for Reina S1 (G04)
            return ("normal-attack damage increase (FAMILY 4): the NORMAL channel of the damage-dealt pile, 1 + sum -- "
                    "never a burst", NORMAL_ATTACK_ROWS[key][0])
        # LabMods (2026-10-08): one added pile per (side, class, channel); MEASURED for copies of one joiner skill
        # (R09 / R10), ADOPTED across sources -- the row's own status stays ADOPTED
        return ("damage-dealt increase: one pile per (side, class, channel), 1 + sum", "ADOPTED")
    return ("unclassified row", "ASSUMED")                                     # pragma: no cover


# =========================================================================== the damage-dealt pile
@dataclass
class LabMods(pte._Mods):
    """`pvp_turn_engine._Mods` with ONE change (2026-10-08): the damage-dealt INCREASES on one (side, class) -- and
    on one target class, for the per-target rows -- in one channel ADD in one pile, so the channel's factor is
    (1 + sum of the increases) / (1 + sum of the cuts) instead of the army engine's product of (1 + x).
      * MEASURED for copies of one skill from different owners: two / three Jasser S1 copies (L1, +5 % each) are
        +10 % / +15 % -- R09 / R10 are byte-identical to the stat rungs R03 / R04 (21 turns / 53 S3 kills; 20 / 56),
        and with the one wipe time T0 in (22.0, 22.05] of the ladder, ceil(T0 / 1.10) = 21 = R09 where the product
        x1.1025 gives 20 (GAME_RULES s.6v).
      * ADOPTED for the increases of different heroes (Aisling S1 beside the Jassers, a captain's beside a joiner's)
        and the T12 rows: by analogy with the Health ladder, where different heroes' same-stat skills add
        (GAME_RULES s.6t).  On L08-L10 it makes the Jassers x(1 + 0.04 + 0.05k) / 1.04 against the Aisling-S1 base,
        which every clock of the ladder still fits (it narrows T0 to (22.0, 22.0096]: R08 then needs T0 <= 22.0096).
      * MEASURED across a captain's and a joiner's rows (2026-10-09, GAME_RULES s.6v): Jasser L5 (+25 %) reads x1.239
        / x1.240 on Aisling's S3 burst (G04 / G08), = (1.04 + 0.25) / 1.04 = x1.2404 beside Aisling S1's +4 %, against
        x1.25 if they did not add.
    Cuts stay one pooled divisor and a negation (<= -100 %) still zeroes the channel, as in the army engine.
    Damage-TAKEN increases keep the army engine's product: a factor of its own beside the damage-dealt pile is
    MEASURED for Gwen S1 (G03 2026-10-09: Gwen + Jasser = the product; DT_INCREASE_MEASURED); two damage-taken
    increases together: their product MEASURED for Gwen S1 x Mia S1 (M06 2026-10-09: the burst x1.419 = 1.20 x 1.18;
    one pile x1.35 rejected), ADOPTED for the others.

    2026-10-10, TARGET CURSES (`TARGET_CURSES`): `normal_curse` / `skill_curse` hold, per (dealer side, dealer class,
    struck class), the product of (1 + x) of the target curses that COVER that class's hits on the cursed class this
    turn -- since 2026-10-17 those it rolled and those a friendly class attacking before it rolled (`curse_covered`;
    each curse once per dealer class) -- a damage-taken factor of its own on that class's hits on the cursed class only
    (`curse_factor`), read by the turn loop through `Channels.curse` as an exact Fraction beside `Channels.factor` (not
    inside it), so a battle without a curse runs exactly as before.

    2026-10-09, the EXTRA-DAMAGE pile (`EXTRA_DAMAGE_ROWS`): `extra_inc` sums, per (side, class), the active member
    rows that are credited to the normal attack (Aisling S2 on its turns); `extra_factor` = 1 + that sum is a factor of
    its own on the class's normal attack, multiplying the damage-dealt pile, and lifts the class's extra-damage bursts
    (`Channels.pile` / `Channels.lift`).  It is not read by `dd_factor`.

    2026-10-11, the PET-FED pile (`PET_FED_DAMAGE_ROWS`): `pet_inc` sums, per (side, class), the active pet-fed rows
    (Sonya S1, a captain's and a joiner's alike) as an exact Fraction; `Channels.pet_fed` turns it into the factor
    (1 + p + sum) / (1 + p) with the side's declared pile base p (`SideSpec.pet_component`; what p is: OPEN since
    2026-10-17).  It is read by neither `dd_factor` nor `extra_factor`."""
    normal_dd_inc: dict = field(default_factory=dict)
    skill_dd_inc: dict = field(default_factory=dict)
    normal_dd_target_inc: dict = field(default_factory=dict)
    skill_dd_target_inc: dict = field(default_factory=dict)
    extra_inc: dict = field(default_factory=dict)
    normal_curse: dict = field(default_factory=dict)
    skill_curse: dict = field(default_factory=dict)
    pet_inc: dict = field(default_factory=dict)

    def add_curse(self, side, troop, target_troop, value, category=DamageCategory.BOTH):
        """One TARGET CURSE covering (side, troop)'s hits this turn (2026-10-10: Mia S1, Flora S1; which classes it covers:
        `curse_covered`) or one NEXT-ATTACK RIDER (the 2026-10-10 sweep: Gwen S2, Vulcanus S2): the hits of (side,
        troop) on target_troop x (1 + value), on the row's channels -- a product, the damage-taken form (MEASURED: Gwen x
        Mia multiply, M06)."""
        key = (side, troop, target_troop)
        for pre, cats in (("normal", (DamageCategory.BOTH, DamageCategory.NORMAL)),
                          ("skill", (DamageCategory.BOTH, DamageCategory.SKILLS))):
            if category in cats:
                d = getattr(self, f"{pre}_curse")
                d[key] = d.get(key, 1.0) * (1.0 + value)

    def curse_factor(self, side, troop, target_troop, channel=DamageCategory.NORMAL) -> float:
        """The target curses' factor on (side, troop)'s hits on target_troop in one channel this turn (1.0: none)."""
        pre = "skill" if channel == DamageCategory.SKILLS else "normal"
        return getattr(self, f"{pre}_curse").get((side, troop, target_troop), 1.0)

    def add_extra(self, side, troop, value):
        """One active EXTRA-DAMAGE row credited to the normal attack (Aisling S2 on its turns): ADDS."""
        key = (side, troop)
        self.extra_inc[key] = self.extra_inc.get(key, 0.0) + value

    def extra_factor(self, side, troop) -> float:
        """1 + the extra-damage pile of (side, class): the normal attack's factor, and the lift of its bursts."""
        return 1.0 + self.extra_inc.get((side, troop), 0.0)

    def add_pet(self, side, troop, value):
        """One active PET-FED row (2026-10-11: Sonya S1): ADDS into the pile of (side, class), exactly."""
        key = (side, troop)
        self.pet_inc[key] = self.pet_inc.get(key, Fraction(0)) + Fraction(value)

    def add_dd(self, side, troop, value, category=DamageCategory.BOTH, target_troop=None):
        super().add_dd(side, troop, value, category, target_troop)
        if value <= 0.0:
            return                                       # a cut or a negation: the army engine's bookkeeping
        key = (side, troop) if target_troop is None else (side, troop, target_troop)
        pile = "_dd_inc" if target_troop is None else "_dd_target_inc"
        for pre, cats in (("normal", (DamageCategory.BOTH, DamageCategory.NORMAL)),
                          ("skill", (DamageCategory.BOTH, DamageCategory.SKILLS))):
            if category in cats:
                d = getattr(self, pre + pile)
                d[key] = d.get(key, 0.0) + value

    def dd_factor(self, side, troop, channel=DamageCategory.NORMAL, target_troop=None) -> float:
        pre = "skill" if channel == DamageCategory.SKILLS else "normal"
        key = (side, troop)
        if getattr(self, f"{pre}_dd_mult").get(key, 1.0) == 0.0:
            return 0.0                                   # a negation (the product of increases is never 0)
        inc = getattr(self, f"{pre}_dd_inc").get(key, 0.0)
        cut = getattr(self, f"{pre}_dd_cut").get(key, 0.0)
        if target_troop is not None:
            tkey = (side, troop, target_troop)
            if getattr(self, f"{pre}_dd_target_mult").get(tkey, 1.0) == 0.0:
                return 0.0
            inc += getattr(self, f"{pre}_dd_target_inc").get(tkey, 0.0)
            cut += getattr(self, f"{pre}_dd_target_cut").get(tkey, 0.0)
        return (1.0 + inc) / (1.0 + cut)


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
    engine's trigger and status functions read).  `curse_coverage` (2026-10-17, `CURSE_COVERAGES`): how far a rolled
    TARGET CURSE reaches inside its turn -- "cross_class" (the default) or the branch "own_class"."""

    def __init__(self, specs: dict, att_classes: dict, def_classes: dict, prov, seed: int = 0,
                 curse_coverage: str = "cross_class"):
        if curse_coverage not in CURSE_COVERAGES:
            raise ValueError(f"curse_coverage {curse_coverage!r}: one of {CURSE_COVERAGES}")
        self.curse_coverage = curse_coverage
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
        self.extra_attacks: dict = {}       # 2026-10-09: (side, TroopType) -> X of this turn's extra attacks
        self.riders: list = []              # 2026-10-10: this turn's next-attack riders [(skill, dealer class, rows)]
        self.pending_riders: list = []      # riders fired by a side's last attacker: its next attack is next turn
        self.pets: dict = {}                # 2026-10-11: side -> {class name: p} declared (SideSpec.pet_component)
        for name in ("att", "def"):
            spec = specs.get(name)
            if spec is not None:
                self.pets[SIDE[name]] = dict(spec.pet_component or {})
                self._build_side(SIDE[name], spec)
        # 2026-10-11 (CLASS_TIED_MEASURED): the skills tied to classes their side deployed none of -- never triggered
        self.untied: dict = {}
        for b in self.built:
            tied = tied_classes(b.skill)
            if tied and not any(t in self.shadow[b.skill.side] for t in tied):
                self.untied[id(b.skill)] = tied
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
        # 2026-10-09 RETAGGED_BOTH and the 2026-10-10 wording families: the catalog rows as the lab reads them
        rows, notes = lab_rows(e.hero, slot, rows)
        for rule, status, evidence in notes:
            self.prov.rule(f"{who}: {rule}", status, evidence)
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
            name, status = channel_of(skill, r, lr, level, self.curse_coverage)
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
                if len(group) < 2 or is_extra_attack(group[0].skill):
                    continue        # 2026-10-10: an extra attack's copies each launch theirs (_rules_extra_attack)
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
                    curse = any(is_target_curse(b.skill, r) for r in b.skill.rows)
                    self.prov.rule(f"{b.skill.side} {b.skill.owner} {b.skill.slot}: chance rolled "
                                   f"{'per attacking class' if per_attack else 'once per turn'} (the army "
                                   "engine's reading), CRN-seeded", "ADOPTED",
                                   "pvp_turn_engine._uses_per_attack_probability; no measured stream"
                                   + ("; a target curse rolls on each class's attack event, once per turn -- the "
                                      "per-attack-event stream MEASURED for Gregory S2 / Rufus S3 (STAGE7A_REPORT.md "
                                      "s.4.2)" if curse else ""))
                if any(is_target_curse(b.skill, r) for r in b.skill.rows):
                    self._rules_curse(b)                       # 2026-10-10: TARGET_CURSES (Mia S1)
                elif key in CHANCE_FACE_VALUE_OPEN:
                    self.prov.rule(f"{b.skill.side} {b.skill.owner} {b.skill.slot}: the chance arithmetic at face "
                                   "value (the measured factor departs from it; not fitted)", "ASSUMED",
                                   CHANCE_FACE_VALUE_OPEN[key])
            if any(r.receiver == EffectReceiver.TARGET for r in b.skill.rows):
                self.prov.rule(f"{b.skill.side} {b.skill.owner} {b.skill.slot}: 'the target' rows act on the "
                               "struck (front) class only", "ADOPTED", "owner rule 2026-07-25 (design 4.7)")
            if deals_damage(b.skill):
                self.prov.rule("damage packets pool like the attack (the stack's pooled clock)", "ASSUMED",
                               "design 4.11: T4 with an N > 1 rung")
                if key in MEASURED_BURSTS:
                    # "(no other factor)" holds while no extra-damage row on its side can lift it (2026-10-09)
                    lifted = bool(self._lifters(b))
                    self.prov.rule(f"{b.skill.side} {b.skill.owner} {b.skill.slot}: the burst is its % of the event's "
                                   "law damage and moves with the dealer's Attack x Lethality x damage dealt, "
                                   "exponent 1" + ("; lifted by the extra-damage pile" if lifted
                                                   else " (no other factor)"), "MEASURED", MEASURED_BURSTS[key])
                    self.prov.rule("an own-event burst is divided by the target's Defense x Health (in the clock) and "
                                   "its damage-taken channel exactly like the normal hit", "ADOPTED",
                                   "design 4.11 (v2.3): the dealer side is MEASURED (L01-L12); the target side is "
                                   "untested on a Kills row -- test T4d")
            own_normal = [r for r in normal_channel_rows(b.skill) if not extra_row(b.skill, r)]
            if own_normal:
                # 2026-10-08: the catalog's NORMAL channel read as an increase on the event (is_packet_row), in the
                # damage-dealt pile (an extra-damage row goes to the extra-damage pile instead: _rules_extra)
                cls = "/".join(sorted({r.receiver.value for r in own_normal}))
                self.prov.rule(f"{b.skill.side} {b.skill.owner} {b.skill.slot}: its extra damage is an increase on "
                               f"the {cls} normal attack on its turns, credited to that attack (no packet of its own)",
                               "ASSUMED", NORMAL_CHANNEL_ROWS.get(key, "the catalog puts the row on the NORMAL "
                                                                       "channel; no report checked"))
                if any(deals_damage(o.skill) and o.skill.side == b.skill.side for o in self.built):
                    normal_only_status = "MEASURED" if key in NORMAL_ONLY_MEASURED else "ASSUMED"
                    self.prov.rule(f"{b.skill.side}: a NORMAL-channel increase does not lift a burst fired on the "
                                   "same turn (the burst is on the SKILLS channel)", normal_only_status,
                                   "G04 2026-10-08: Reina's normal-attack rows leave Aisling's S3 burst x1.000 "
                                   "(GAME_RULES s.6v); an extra-damage row (Aisling S2) is the other kind: it lifts "
                                   "the burst (EXTRA_DAMAGE_ROWS)")
            if any(extra_row(b.skill, r) for r in b.skill.rows):
                self._rules_extra(b)
            if any(pet_fed_row(b.skill, r) for r in b.skill.rows):
                self._rules_pet(b)                             # 2026-10-11: FAMILY 7, the pet-fed pile (Sonya S1)
            if is_extra_attack(b.skill):
                self._rules_extra_attack(b)
            if any(is_next_attack_rider(b.skill, r) for r in b.skill.rows):
                self._rules_rider(b)                           # 2026-10-10: FAMILY 1, "next attack" riders
            if key in NORMAL_ATTACK_ROWS and not b.skill.is_widget:
                status, why = NORMAL_ATTACK_ROWS[key]
                self.prov.rule(f"{b.skill.side} {b.skill.owner} {b.skill.slot}: 'normal attack damage' -- the NORMAL "
                               "channel of the damage-dealt pile, never a burst (FAMILY 4)", status, why)
        self._rules_lifts()
        self._rules_pet_components()
        self._rules_class_tied()

    # ------------------------------------------------------------------ 2026-10-11: class-tied skills
    def _rules_class_tied(self):
        """One rule per skill tied to classes its side deployed none of (`CLASS_TIED_MEASURED`): it never triggers and
        is not counted -- MEASURED where a report read the zero, ADOPTED by analogy otherwise."""
        for b in self.built:
            tied = self.untied.get(id(b.skill))
            if not tied:
                continue
            sk = b.skill
            key = (sk.owner.casefold(), sk.slot)
            cls = "/".join(t.value for t in tied)
            self.prov.rule(f"{sk.side} {sk.owner} {sk.slot}: tied to the {cls} (its own damage packet or its "
                           f"attack / strike counter) and the side deploys no {cls}: it never triggers and is not "
                           "counted", "MEASURED" if key in CLASS_TIED_MEASURED else "ADOPTED",
                           CLASS_TIED_MEASURED.get(key, "by analogy with Sonya S2 / S3 (C06 2026-10-10) and Gordon S1 "
                                                        "(seven reports): CLASS_TIED_MEASURED; a turn-cadenced buff "
                                                        "without a packet of its own is not tied (Gordon S2)"))

    # ------------------------------------------------------------------ 2026-10-11: the pet-fed pile
    def _rules_pet(self, b):
        """Provenance of one member of the PET-FED pile (`PET_FED_DAMAGE_ROWS`: Sonya S1) -- the reading SUPPORTED, a
        captain's and a joiner's rows in one pile MEASURED (C06 = C01), the factor on bursts (the credit rule) and on
        the other paths ASSUMED with the burst's lag OPEN."""
        sk = b.skill
        key = (sk.owner.casefold(), sk.slot)
        status, why = PET_FED_DAMAGE_ROWS[key]
        who = f"{sk.side} {sk.owner} {sk.slot}"
        cls = "/".join(t.value for t in pte.ORDER
                       if any(pet_fed_row(sk, r) and pte._row_troop(r) == t for r in sk.rows))
        self.prov.rule(f"{who}: in the PET-FED pile of the {cls}: its points add into the pile whose base p is the side's "
                       "declared pile base on that day (what p is: OPEN); the class's damage x (1 + p + the pile) / "
                       "(1 + p) (FAMILY 7) -- not the damage-dealt pile, not the extra-damage pile", status, why)
        self.prov.rule("a captain's and a joiner's pet-fed rows land in the same pile (one rule, no captain special "
                       "case)", "MEASURED",
                       "C06 2026-10-10 (Sonya L5 as Mr Garvey's Lancer captain, no Lancers: 1.125 inside the four-pile "
                       "product, 1.2029 x 1.25 x 1.125 x 1.05 = 1.776 against 1.766 observed) = C01 (Sonya L5 as a "
                       "joiner: 1.122 on the clock); GAME_RULES s.6v 'Sonya as CAPTAIN with her widget'")
        self.prov.rule("the pet-fed factor is on the class's normal hits (the clock)", "SUPPORTED",
                       "one pile base per day explains every Sonya clock to 0.3 % (G06 / M01 2026-10-09 at p = 0.075; "
                       "C01 / C02 / C03 / C06 2026-10-10 at p about 0.60); what the pile's base is: OPEN (read as a "
                       "component of the captain's pet Lethality bonus on 2026-10-10; reopened 2026-10-17: the 10 -> 17 "
                       "October step of the same +53.3 Marksman Lethality points moved the standard battle exactly as "
                       "the stat panel predicts)")
        if any(deals_damage(o.skill) and o.skill.side == sk.side for o in self.built):
            self.prov.rule("the pet-fed factor reaches the class's Kills-row bursts through the credit rule (a burst is "
                           "its % of the event's law damage)", "ASSUMED",
                           "the credit rule MEASURED for the stats and the piles (L01-L12, G04 / G08); Sonya's credited "
                           "burst runs about 4 % under her clock (C01 2026-10-10: 1.084 against 1.122; C03 1.088 against "
                           "1.102): OPEN, not fitted")
        if any(is_extra_attack(o.skill) and o.skill.side == sk.side for o in self.built):
            self.prov.rule("the pet-fed factor rides on an extra attack (a factor on the class's damage)", "ASSUMED",
                           "no battle has Sonya beside an extra attack")

    def _rules_pet_components(self):
        """One rule per deployed (side, class) whose pet-fed pile holds rows: the declared pile base p (SUPPORTED, an
        input: the pile's base on that day, its identity OPEN since 2026-10-17), or unknown -- p = 0, the rows at face
        value, an UPPER bound -- ASSUMED and flagged unvalidated."""
        for (side, troop), total in sorted(self.base.pet_inc.items(), key=lambda kv: (kv[0][0],
                                                                                      pte.ORDER.index(kv[0][1]))):
            if troop not in self.shadow[side]:
                continue                                    # a class the side does not deploy deals nothing
            names = " + ".join(sorted({f"{b.skill.owner} S{b.skill.slot[-1]}" for b in self.built
                                        if b.skill.side == side and any(pet_fed_row(b.skill, r)
                                                                        and pte._row_troop(r) == troop
                                                                        for r in b.skill.rows)}))
            p = self.pets.get(side, {}).get(troop.value)
            if p is None:
                self.prov.rule(f"{side} {troop.value}: pile base unknown -- p = 0, {names} at full face value "
                               f"(an UPPER bound, x(1 + {float(total):g}))", "ASSUMED",
                               "SideSpec.pet_component names no p for this class; no screen gives it -- p is the pile's "
                               "base on that day, its identity OPEN (read as a component of the captain's pet Lethality "
                               "bonus on 2026-10-10; reopened 2026-10-17)")
                self.prov.flag(f"pile base unknown: {names} upper bound x(1 + {float(total):g}); unvalidated "
                               f"({side} {troop.value})")
            else:
                self.prov.rule(f"{side} {troop.value}: the pet-fed pile holds the declared base p = "
                               f"{float(p):g}", "SUPPORTED",
                               "a measured INPUT (SideSpec.pet_component), not a cell of this battle: the pile's base on "
                               "that day, its identity OPEN (read as a component of the captain's pet Lethality bonus on "
                               "2026-10-10; reopened 2026-10-17)")

    # ------------------------------------------------------------------ 2026-10-10: target curses
    def _rules_curse(self, b):
        """Provenance of a TARGET CURSE (`TARGET_CURSES`): the form MEASURED for Mia S1 (ADOPTED by wording for Flora
        S1); the coverage (2026-10-17, `CURSE_COVERAGES`) cross-class -- SUPPORTED for Mia (8A), ADOPTED for Flora -- or
        the own-class branch (ASSUMED, rejected by 8A); the order of the attacks inside a turn ASSUMED (a side of two or
        more classes); the chance arithmetic at face value ASSUMED (the measured factor is never fitted); copies: one
        shared status, MEASURED for Flora S1 (the G-series), ADOPTED for the others."""
        sk = b.skill
        key = (sk.owner.casefold(), sk.slot)
        spec = TARGET_CURSES[key]
        who = f"{sk.side} {sk.owner} {sk.slot}"
        x = sorted({pte._row_amount(b.level_rows[id(r)]) for r in sk.rows if is_target_curse(sk, r)})
        cross = self.curse_coverage == "cross_class"
        self.prov.rule(f"{who}: a TARGET CURSE -- a target-damage-taken increase, its own factor on the cursed class's "
                       "damage, normal hits and bursts (the Kills-row credit) alike, multiplying Gwen S1's factor and "
                       "the damage-dealt pile", spec.get("status", "MEASURED"), spec["form"])
        if cross:
            status, why = spec["coverage"]
            self.prov.rule(f"{who}: a rolled curse curses the struck class for the rest of the turn -- every later hit "
                           "on it that turn, by the class that rolled it and by every friendly class attacking after it "
                           "(normal attacks, extra attacks, bursts), x (1 + x) once (cross-class coverage)", status, why)
            if len(self.shadow[sk.side]) > 1:
                self.prov.rule("the attacks inside a turn go Infantry -> Lancer -> Marksman: a target curse rolled by an "
                               "earlier class covers the later classes' hits that turn", "ASSUMED",
                               "the army engine's attack-counter order (pvp_turn_engine ORDER = lab_engine CLASS_ORDER); "
                               "GAME_RULES s.4 measures the ABSORPTION order Infantry -> Lancer -> Marksman, not the "
                               "order in which the classes attack; 8A 2026-10-17 (B00024) supports Infantry before "
                               "Marksmen only jointly with the cross-class coverage; the Lancers' place is untested "
                               "(round 2: 8D)")
        else:
            self.prov.rule(f"{who}: (branch own_class) a rolled curse covers only the rolling class's own hits on the "
                           "struck class for the rest of the turn -- its normal attack, its extra attack and its bursts",
                           "ASSUMED",
                           "the 2026-10-10 reading, REJECTED for Mia by 8A 2026-10-17 (B00024: bursts x1.226 and clock "
                           "x1.242 against this branch's x1.15 on the Marksmen, 4 and about 8 sigma); a branch only")
        ev = ("1 + x (1 - (1 - p)^k) on a class's hits, k = the attacking classes up to it that turn" if cross
              else "1 + p x on that class's hits")
        self.prov.rule(f"{who}: the chance arithmetic at face value -- each attacking class rolls on its attack event, "
                       f"once per turn, a roll worth the text's {'/'.join(f'{v:.0%}' for v in x)} at level {b.level} "
                       f"(EV {ev}); the measured factor is not fitted", "ASSUMED",
                       CHANCE_FACE_VALUE_OPEN.get(key, spec.get("size", "no battle measured this skill's size")))
        copies = [o for o in self.built if pte._status_key(o.skill) == pte._status_key(sk)]
        if len(copies) > 1:
            self.prov.rule(f"{who}: its {len(copies)} copies roll independently for each attacking class and share one "
                           "status -- a class is cursed when any copy rolled for it (1 - (1 - p)^k), the curse "
                           "applied once", "MEASURED" if key in SHARED_STATUS_MEASURED else "ADOPTED",
                           "MEASURED for Flora S1 (Flora ladder G-series 2026-09-30: per-copy independent rolls, one "
                           "shared status -- 52 / 44 / 41 / 39 turns; additive and multiplicative stacking rejected); "
                           "the convention for chance copies")

    # ------------------------------------------------------------------ 2026-10-10: next-attack riders
    def _rules_rider(self, b):
        """Provenance of a NEXT-ATTACK RIDER (FAMILY 1, kind "next_attack": Gwen S2, Vulcanus S2)."""
        sk = b.skill
        spec = TARGET_DT_ROWS[(sk.owner.casefold(), sk.slot)]
        who = f"{sk.side} {sk.owner} {sk.slot}"
        x = sorted({pte._row_amount(b.level_rows[id(r)]) for r in sk.rows if is_next_attack_rider(sk, r)})
        self.prov.rule(f"{who}: its 'next attack' rider ({'/'.join(f'{v:.1%}' for v in x)} at level {b.level}) is a "
                       "target damage-taken factor of its own on the side's NEXT attack event after the one that fired "
                       "it -- that class's hits on the target, the normal hit and the bursts on its event, both "
                       "channels; not the firing skill's own packet", spec["status"],
                       f"by wording: {spec['text']} -- FAMILY 1's factor path (MEASURED Gwen S1 / Mia S1) with the "
                       f"stated duration, one attack; {spec['note']}; brief 2026-10-10")
        self.prov.rule("the next attack event is the next class in the side's attack order (Infantry, Lancer, Marksman) "
                       "that attacks this turn, else the first class that attacks next turn", "ASSUMED",
                       "the order of pvp_turn_engine's attack counter (_trigger_count_for_skill, TriggerUnit.ATTACKS); "
                       "no battle reads which attack carries the rider")

    # ------------------------------------------------------------------ 2026-10-09: extra damage, extra attacks
    def _extra_classes(self, b) -> set:
        """The classes (TroopType) a member skill's extra-damage rows name."""
        return {pte._row_troop(r) for r in b.skill.rows if extra_row(b.skill, r)} - {None}

    def _lifters(self, b) -> list:
        """The built skills on b's side whose extra-damage rows ADD into the pile (no packet of their own) of a class
        b's bursts come from -- what can lift b's burst."""
        if not is_extra_burst(b.skill):
            return []
        mine = self._extra_classes(b)
        out = []
        for o in self.built:
            if o is b or o.skill.side != b.skill.side or is_extra_burst(o.skill):
                continue
            if any(extra_row(o.skill, r) for r in o.skill.rows) and self._extra_classes(o) & mine:
                out.append(o)
        return out

    def _rules_extra(self, b):
        """Provenance of one member skill of the EXTRA-DAMAGE pile (EXTRA_DAMAGE_ROWS)."""
        sk = b.skill
        key = (sk.owner.casefold(), sk.slot)
        status, why = EXTRA_DAMAGE_ROWS[key]
        cls = "/".join(sorted(t.value for t in self._extra_classes(b)))
        who = f"{sk.side} {sk.owner} {sk.slot}"
        if is_extra_burst(sk):
            self.prov.rule(f"{who}: an extra-damage BURST of the {cls}: its own Kills row, credited e x (1 + the "
                           "class's other extra-damage rows active that turn)", status, why)
            return
        self.prov.rule(f"{who}: in the EXTRA-DAMAGE pile of the {cls}: adds with the class's other extra-damage rows "
                       "while active; the normal attack x (1 + the pile), credited to it (no packet of its own)",
                       status, why)
        self.prov.rule("the class's normal attack is x (1 + the extra-damage pile), a factor of its own multiplying the "
                       "damage-dealt pile", "ADOPTED",
                       "the form MEASURED on the burst (the lift rule) carried to the normal attack: on the clock the "
                       "pile's share is small and the attacker's Gatot shield (~1.5 % at x1.2) hides the difference "
                       "(GAME_RULES s.6v)")

    def _rules_lifts(self):
        """One rule per lift (a pile member credited to the normal attack lifting a burst of its side and class):
        MEASURED / SUPPORTED where a battle read the pair (MEASURED_LIFTS), ADOPTED otherwise."""
        for b in self.built:
            lifters = self._lifters(b)
            for o in lifters:
                lk, bk = (o.skill.owner.casefold(), o.skill.slot), (b.skill.owner.casefold(), b.skill.slot)
                status, why = _lift_status(lk, bk)
                self.prov.rule(f"{b.skill.side} {o.skill.owner} {o.skill.slot} lifts {b.skill.owner} {b.skill.slot}: "
                               "x (1 + its value) on the turns both are active", status, why)
            if lifters:
                self.prov.rule("the extra-damage pile lifts a burst as a factor of its own, multiplying the "
                               "damage-dealt pile", "MEASURED",
                               "G04 / G08 2026-10-09: Jasser L5 reads x1.239 / x1.240 on the S2-lifted S3 burst = "
                               "(1.04 + 0.25) / 1.04 = x1.2404; S2 inside the damage-dealt pile would give "
                               "(1.34 + 0.25) / 1.34 = x1.187")
            if is_extra_burst(b.skill) and len([x for x in self.built if is_extra_burst(x.skill)
                                                and x.skill.side == b.skill.side]) > 1:
                self.prov.rule(f"{b.skill.side}: two extra-damage bursts fired on one turn do not lift each other "
                               "(each is its own instance)", "ASSUMED", "no battle has two")

    def _rules_extra_attack(self, b):
        """Provenance of an EXTRA ATTACK skill (EXTRA_ATTACK_SKILLS)."""
        sk = b.skill
        key = (sk.owner.casefold(), sk.slot)
        spec = EXTRA_ATTACK_SKILLS[key]
        n = int(pte._skill_frequency(sk) or 1)
        prob = pte._skill_probability(sk)
        x = sorted({pte._row_amount(b.level_rows[id(r)]) for r in sk.rows})
        who = f"{sk.side} {sk.owner} {sk.slot}"
        # 2026-10-10 sweep (FAMILY 5): Reina S3 is gated by the text's chance on each Lancer attack event
        when = (f"on a {prob:.0%} chance per its attack event (the army engine's per-attack roll)" if prob < 1.0
                else f"every {n} turns (first at turn {n})")
        self.prov.rule(f"{who}: an EXTRA ATTACK of each firing class {when}, "
                       f"{'/'.join(f'{v:.0%}' for v in x)} of the class's normal event at level {b.level} -- the law "
                       "rate x the damage-dealt pile x the damage-taken factors x (1 + the extra-damage pile's "
                       "kill-dash members active that turn); credited to the normal attack (no packet)",
                       "MEASURED" if b.level in spec["measured_levels"] else "ADOPTED",
                       spec["evidence"] if b.level in spec["measured_levels"] or not spec["measured_levels"]
                       else f"the text's ladder at level {b.level}; MEASURED at level(s) {spec['measured_levels']}: "
                            + spec["evidence"])
        if key != ("wayne", "skill_1"):
            # 2026-10-10 sweep (FAMILY 5): the extra-attack form below is Wayne S1's MEASURED one, by wording here
            self.prov.rule(f"{who}: its extra attack carries the extra-damage pile's kill-dash members active that "
                           "turn, x (1 + P), and fires no Kills-row burst of its own (Wayne S1's extra-attack form)",
                           "ADOPTED", "by wording ('an extra attack, dealing X % damage'); the form MEASURED for Wayne "
                                      "S1 (G07 / M09 / M08 2026-10-09)")
        else:
            self.prov.rule("an extra attack leaves the extra-damage bursts alone (no burst of its own, no lift)",
                           "MEASURED",
                           "Aisling S3 per firing x0.988 with Wayne L3 (G07 2026-10-09), x0.995 with Wayne L4 and "
                           "x1.005 with two Wayne L4 copies (M09 / M08 More_Joiner_Tests 2026-10-09)")
            # 2026-10-10 (M09 + G07): replaces "an extra attack does not carry the extra-damage pile" (ADOPTED)
            self.prov.rule("an extra attack carries the extra-damage pile's kill-dash members active that turn, x (1 + "
                           "P) (Aisling S2 on the burst turns it lands on), and fires no Kills-row burst of its own",
                           "MEASURED",
                           "two battles, levels 4 and 3 (more_joiners_fit.py [4]): M09 More_Joiner_Tests 2026-10-09 "
                           "(Wayne L4 alone) -> 0.216 of a normal Marksman event per turn against 0.8 / 4 = 0.200 (a "
                           "plain normal attack) and 0.8 / 4 x (1 + 0.30 / 3) = 0.220 (S2's +30 % carried on every "
                           "third Wayne turn); G07 Gwen_Joiners 2026-10-09 (Wayne L3) -> 0.161 against 0.150 / 0.165; "
                           "the S3 credit per firing x0.995 / x0.988 (no burst)")
        self.prov.rule("an extra attack is not an attack for the attack counters", "ADOPTED",
                       "MEASURED for King's Bestowal (G07 / G08 2026-10-09: both Gatot S2 counters 903 / 712 with "
                       "Wayne's extra attacks on the defender's Infantry; M07-M10 More_Joiner_Tests 2026-10-09: 696 / "
                       "768 / 861 / 680, both counters equal); the channels' strike / attack counters follow it")
        self.prov.rule("an extra attack has no shield interaction and rolls no troop procs of its own (the Gatot "
                       "shield is paid by the normal attack that turn); a paused class (Ahmose S1) makes none",
                       "ASSUMED", "the 2026-10-09 brief; the Gatot shield -- a flat absorb once per turn for the whole "
                                  "shielded class (form MEASURED 2026-10-10 / 2026-10-17), its size SUPPORTED (about "
                                  "0.41-0.45 T1 Infantry a turn at L2, 0.50 at L3), its growth OPEN -- is not "
                                  "modelled (gatot_shield_mechanism_unknown)")
        if any(pte._is_per_attack_effect(o.skill) and o.skill.side == sk.side for o in self.built):
            # 2026-10-10: the extra attack is x the turn's channel factor and the class's target curse (Channels.curse),
            # which hold the class's per-attack roll -- since 2026-10-17 the curse covering the class (its own roll or,
            # cross-class, an earlier class's)
            self.prov.rule("an extra attack does not re-roll a per-attack chance skill: it carries the class's roll "
                           "of the turn (the channel factor, a target curse)", "ASSUMED",
                           "M07 More_Joiner_Tests 2026-10-09 (Wayne L4 + Mia L3): clock x1.4756, 2-3 % above Wayne "
                           "x Mia independent (x1.4255-x1.4383, more_joiners_fit.py [6]): a re-roll of the curse on "
                           "the extra attack is a candidate mechanism, open; since 2026-10-17 the curse it carries is "
                           "the one covering the class that turn (its own roll or, cross-class, an earlier class's)")
        self.prov.rule("an extra attack pools like the attack (X % of the stack's pooled event)", "ASSUMED",
                       "measured on one dealer stack only (ten T5 Marksmen: G07 / G08, M07-M10); design test T4 (N = 1 "
                       "and 4)")
        copies = [o for o in self.built if is_extra_attack(o.skill) and o.skill.side == sk.side
                  and (o.skill.owner.casefold(), o.skill.slot) == key]
        if len(copies) > 1:
            # 2026-10-10: ADOPTED -> ASSUMED (M08: the second copy adds 0.749 of the first); 2026-10-17: 8C 0.725;
            # 2026-10-19: 8E (B00049) three copies 2.96 x one -- additive BY LEVEL (copies at L4 / L3 / L5) fits all
            # five battles, two of the levels unread (OPEN until the skill pages are read); the engine keeps its
            # additive-by-level rule, nothing fitted
            self.prov.rule(f"{sk.side} {sk.owner} {sk.slot}: its {len(copies)} copies each launch their extra attack "
                           "(additive)", "ASSUMED", spec["copies"])

    def _passive_mods(self):
        mods = LabMods()
        a, d = self.shadow["attacker"], self.shadow["defender"]
        for b in self.built:
            if b.skill.is_passive:
                for row in b.skill.rows:
                    if pet_fed_row(b.skill, row):
                        _add_pet(mods, b.level_rows[id(row)], b.skill)       # 2026-10-11: Sonya S1, the pet-fed pile
                        continue
                    if extra_row(b.skill, row):
                        _add_extra(mods, b.level_rows[id(row)], b.skill)     # a passive extra-damage pile member
                        continue
                    if dd_to_class(b.skill, row):
                        # 2026-10-10 (DAMAGE_DEALT_TO_CLASS): Bradley S2 / Karol S2 -- the damage-dealt pile vs a class
                        _add_dd_to_class(mods, b.level_rows[id(row)], b.skill)
                        continue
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
            # a NORMAL-channel increase (is_packet_row) is a status row here, so its skill keeps a window; so is a
            # FAMILY 2 re-read row (2026-10-10: Gordon S2, Flint S1 -- the army engine's packets)
            if pte._should_track_active_effect(sk, {}) or normal_channel_rows(sk) or reread_rows(sk):
                self._add_effect(pte._ActiveEffect(sk, turn, turn + pte._skill_duration(sk) - 1,
                                                   pte._effect_procced_classes(sk, troops)))
        # 2026-10-09 (EXTRA_ATTACK_SKILLS): this turn's extra attacks, X of each firing class (copies each fire)
        self.extra_attacks = {}
        for sk, troops in self.fired:
            if not is_extra_attack(sk):
                continue
            lv = self.by_id[id(sk)].level_rows
            for row in sk.rows:
                troop = pte._row_troop(row)
                if troop is not None and troop in troops:
                    k = (sk.side, troop)
                    self.extra_attacks[k] = self.extra_attacks.get(k, 0.0) + pte._row_amount(lv[id(row)])
        # 2026-10-10 (FAMILY 1, "next attack"): which attack event each fired rider lands on
        self.riders = self._resolve_riders()
        self.mods = self._build_mods(turn)

    def _attackers(self, side: str) -> list:
        """The classes of `side` that attack this turn, in the attack order (alive at the start of the turn, not
        paused) -- the order of pvp_turn_engine's attack counter."""
        own = self.shadow[side]
        return [t for t in pte.ORDER if own.get(t) is not None and own[t].n > pte.EPS and t not in self.paused[side]]

    def _resolve_riders(self) -> list:
        """2026-10-10 (FAMILY 1, kind "next_attack": Gwen S2, Vulcanus S2): [(skill, dealer class, level rows)] -- the
        riders landing on this turn's attack events.  A rider fired on class c's attack event lands on the side's NEXT
        attack event: the next class after c in the attack order that attacks this turn, else (c was the side's last
        attacker) the first class that attacks next turn (carried in `pending_riders`).  ASSUMED: the order inside a
        turn is the army engine's attack-counter order; no battle reads which attack carries the rider."""
        out, carried, self.pending_riders = [], self.pending_riders, []
        for sk, rows in carried:
            nxt = self._attackers(sk.side)
            if nxt:
                out.append((sk, nxt[0], rows))
            else:
                self.pending_riders.append((sk, rows))     # no class of the side attacks this turn: it waits
        for sk, troops in self.fired:
            lv = self.by_id[id(sk)].level_rows
            rows = [lv[id(r)] for r in sk.rows if is_next_attack_rider(sk, r)]
            if not rows:
                continue
            order = self._attackers(sk.side)
            for c in troops:
                at = pte.ORDER.index(c) if c is not None else -1
                later = [t for t in order if pte.ORDER.index(t) > at]
                if later:
                    out.append((sk, later[0], rows))
                else:
                    self.pending_riders.append((sk, rows))
        return out

    def _triggers(self, skill, turn):
        if id(skill) in self.untied:
            return []           # 2026-10-11: tied to a class its side deployed none of -- no trigger, no count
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
        mods = LabMods(**{f.name: dict(getattr(base, f.name)) for f in fields(LabMods)})
        a, d = self.shadow["attacker"], self.shadow["defender"]
        for effect in self.active:
            if effect.starts_at > turn or effect.expires_after < turn:
                continue
            rows = tuple(effect.skill.rows)
            lv = self.by_id[id(effect.skill)].level_rows
            for row in rows:
                if not pte._row_active_for_effect(effect, row, turn):
                    continue
                if is_packet_row(row, rows):
                    continue                    # a packet (packets()); a NORMAL-channel increase is applied here
                if pet_fed_row(effect.skill, row):
                    # 2026-10-11 (PET_FED_DAMAGE_ROWS): a timed pet-fed row while active (none in the catalog: Sonya S1
                    # is passive, `_passive_mods`)
                    _add_pet(mods, lv[id(row)], effect.skill, effect.procced_classes or None)
                    continue
                if extra_row(effect.skill, row):
                    # Aisling S2 on its turns: the extra-damage pile (a per-attack chance member: the classes that rolled)
                    _add_extra(mods, lv[id(row)], effect.skill, effect.procced_classes or None)
                    continue
                if effect.procced_classes:
                    if is_target_curse(effect.skill, row):
                        # 2026-10-10: TARGET_CURSES (Mia S1, Flora S1); 2026-10-17: the coverage (curse_covered) --
                        # the first class that rolled and every class attacking after it this turn (cross-class)
                        _add_curse(mods, lv[id(row)], effect, a, d, self.curse_coverage,
                                   self._attackers(effect.skill.side))
                    else:
                        pte._apply_per_attack_row_to_mods(mods, lv[id(row)], effect, a, d)
                elif dd_to_class(effect.skill, row):
                    _add_dd_to_class(mods, lv[id(row)], effect.skill)   # 2026-10-10: DAMAGE_DEALT_TO_CLASS
                else:
                    pte._apply_row_to_mods(mods, lv[id(row)], effect.skill, a, d)
        for sk, dealer, rows in self.riders:
            for row in rows:
                _add_rider(mods, row, sk, dealer, a, d)        # 2026-10-10: FAMILY 1 next-attack riders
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

    # 2026-10-10: a target curse (TARGET_CURSES), kept OUT of `factor` like the pile below.
    def curse(self, side: str, d_cls: str, t_cls: str, channel: DamageCategory = DamageCategory.NORMAL) -> float:
        """The factor a TARGET CURSE puts on dealer class d_cls's hits onto t_cls this turn: 1 + x when t_cls is the
        class it struck and the curse covers d_cls -- d_cls rolled it or (cross-class, the default since 2026-10-17) a
        friendly class attacking before d_cls did (`curse_covered`) --, else 1 (`LabMods.curse_factor`).  Applied by the
        turn loop beside `factor` as an exact Fraction, to the normal hit, the extra attack and the packets alike."""
        return self.mods.curse_factor(SIDE[side], CLS[d_cls], CLS[t_cls], channel)

    # 2026-10-09: the extra-damage pile and the extra attack (EXTRA_DAMAGE_ROWS, EXTRA_ATTACK_SKILLS).  Kept OUT of
    # `factor` and applied by the turn loop as factors of their own (exact Fractions), so a battle without them
    # runs exactly as before.
    def pile(self, side: str, cls: str) -> float:
        """1 + the extra-damage pile of (side, class) this turn: the factor on the class's normal attack event."""
        return self.mods.extra_factor(SIDE[side], CLS[cls])

    def has_pile(self) -> bool:
        """True when a built skill adds into an extra-damage pile (a member credited to the normal attack)."""
        return any(any(extra_row(b.skill, r) for r in b.skill.rows) and not is_extra_burst(b.skill)
                   for b in self.built)

    def lift(self, side: str, cls: str, skill) -> float:
        """The lift of a packet fired by class `cls` of `skill`: 1 + the class's pile when the packet is an
        extra-damage burst ("the other extra rows active that turn": the pile never holds a packet), else 1."""
        return self.pile(side, cls) if is_extra_burst(skill) else 1.0

    def extra_attack(self, side: str, cls: str) -> float:
        """X of class `cls`'s extra attacks this turn (0 when none fired; copies ADD, ASSUMED): each worth X of its
        normal event INCLUDING the extra-damage pile's kill-dash members (2026-10-10, `event_weight`)."""
        return self.extra_attacks.get((SIDE[side], CLS[cls]), 0.0)

    def event_weight(self, side: str, cls: str) -> Fraction:
        """The class's attack this turn in units of its normal event WITHOUT the extra-damage pile: (1 + P) for the
        normal attack and X x (1 + P) for an extra attack, i.e. (1 + P) x (1 + X) -- 2026-10-10, MEASURED on M09 /
        G07: the extra attack carries the kill-dash members active that turn (Aisling S2 on its turns); it was (1 + P)
        + X on 2026-10-09 (exact; Fraction(1) when neither applies, and (1 + P) unchanged without an extra attack).  The
        pet-fed factor (`pet_fed`) multiplies the whole event, beside this weight."""
        return Fraction(self.pile(side, cls)) * (1 + Fraction(self.extra_attack(side, cls)))

    # 2026-10-11: the PET-FED pile (PET_FED_DAMAGE_ROWS, Sonya S1).  Kept OUT of `factor` like the piles above and
    # applied by the turn loop as a factor of its own (an exact Fraction), so a battle without a pet-fed row runs exactly
    # as before.
    def pet_component(self, side: str, cls: str) -> Fraction:
        """p of (side, class): the declared input (`SideSpec.pet_component`), 0 when unknown (the upper bound)."""
        p = self.pets.get(SIDE[side], {}).get(cls)
        return Fraction(0) if p is None else Fraction(p)

    def pet_fed(self, side: str, cls: str) -> Fraction:
        """(1 + p + the class's pet-fed rows) / (1 + p): the factor Sonya S1 puts on class `cls`'s damage this turn --
        the normal hit, an extra attack and every packet of the class (the Kills-row bursts, through the credit rule);
        exactly Fraction(1) when the class's pile holds no row."""
        total = self.mods.pet_inc.get((SIDE[side], CLS[cls]))
        if not total:
            return Fraction(1)
        p = self.pet_component(side, cls)
        return (1 + p + total) / (1 + p)

    def has_pet_fed(self) -> bool:
        """True when a built skill adds into a pet-fed pile (Sonya S1)."""
        return any(any(pet_fed_row(b.skill, r) for r in b.skill.rows) for b in self.built)

    def packets(self, side: str):
        """[(source class, amount, target class | None, next-attack rows, skill)] fired by `side` this turn: the
        army engine's packet rows (`_skill_packets`) on the lab reading (`is_packet_row`: a NORMAL-channel row is
        not one; an EXTRA ATTACK skill deals none, `deals_damage`), amounts at the skill's level, NO K_skill.  The
        turn loop multiplies an extra-damage burst by its `lift` (2026-10-09) and every packet by its class's
        `pet_fed` factor (2026-10-11)."""
        xs = SIDE[side]
        own = self.shadow[xs]
        out = []
        for sk, troops in self.fired:
            if sk.side != xs or not deals_damage(sk):
                continue
            lv = self.by_id[id(sk)].level_rows
            skill_rows = tuple(sk.rows)
            rows = [r for r in skill_rows if is_packet_row(r, skill_rows)]
            # 2026-10-10 (FAMILY 1): a "next attack" rider (Gwen S2, Vulcanus S2) lands on the side's next attack event
            # (Channels._resolve_riders), never on the firing skill's own packet
            dt_rows = [] if rows else [r for r in skill_rows if pte._is_next_attack_dt_row(r)
                                       and not is_next_attack_rider(sk, r)]
            nxt = [lv[id(r)] for r in skill_rows if not is_packet_row(r, skill_rows)
                   and pte._is_next_attack_dt_row(r) and not is_next_attack_rider(sk, r)]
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
                          gatot_s1: bool = False, **opts) -> tuple:
    """(SideSpec | None, notes) from a corpus side's recorded heroes: captains with the skills the report
    lists and their levels (1-5; another number is a hero level, not a skill level), joiners with their skill-1
    level.  Captains in `frozen` (normalized names whose frozen kit models them) are left to the kit -- except, with
    `gatot_s1=True` (the BRANCH of `GATOT_S1`), a frozen Gatot captain's skill 1 alone, which then goes through the
    channels' stat-skill rule (Infantry Defense +x % folded into the effective stats at set-up)."""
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
        if gatot_s1 and n == "gatot" and n in frozen and 1 in cap[name]["slots"]:
            entries.append(HeroEntry(name, "captain", leads.get(name), tuple(cap[name]["levels"]), (1,)))
            continue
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


def side_spec_from_profile(side, frozen: set, seoyoon_via_channels: bool = True, gatot_s1: bool = False,
                           **opts) -> SideSpec | None:
    """SideSpec from an app SideProfile: lead_heroes (class slot -> hero), hero_levels, joiners (no level field:
    level 5, flagged), widgets in the panel when the panel is final (as the army engine reads it).  `gatot_s1`: as
    side_spec_from_corpus (the BRANCH of `GATOT_S1`)."""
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
        if gatot_s1 and n == "gatot" and n in frozen:
            entries.append(HeroEntry(name, "captain", cls, levels.get(n, (None, None, None)), (1,)))
            continue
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
