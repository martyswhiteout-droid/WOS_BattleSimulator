# Gwen target-damage-taken and joiner-skill tests (2026-10-08)

Five canonical v2 JSON reports from phone screenshots (G01-G03: three screens each, Battle Overview, Troop Power Comparison + Stat Bonuses, Skill Details; G04-G05: those three plus the Participants screen), ingested 8 October 2026 per `.claude/skills/wos-battlereport-ingestion/`. All are attacker defeats, Type 1, clocked on the Gatot Skill 2 trigger count. Screenshots are in `sources/` (G04_1..4, G05_1..4 added later the same day).

## Setup (same instrument as `Lethality_Attack_Joiners_2026-10-07`, the L11 "increased Lethality gear" state)

Attacker [Lab]MartysOtherFarm: 2,000 ordinary Lv. 1.0 Infantry, Gatot S1/S2 = 1/1 (Gatot Lv. 33), Marksman hero vacant. Defender [RTS]沃草泥的馬 (garrison, also the Bonus Source named for the defender): 4 Lv. 7.0 Infantry + 100 Lv. 6.0 FC1 Marksmen = 104, Gatot S1/S2/S3 = 3/3/3 (Gatot Lv. 64) and Aisling S1/S2/S3 = 1/1/3 (Aisling Lv. 53). The captain skill levels and effect texts are carried from the L-series README/tooltips as stated by the owner; these screenshots show only icons and counters. Defender Marksman Lethality is 307.0 %; all 24 panel percentages are identical in G01-G05 and L11.

## What changed

| File | Report time | Condition |
|---|---|---|
| `G01_..._Baseline_20261008_123259.json` | 2026-10-08 12:32:59 | No hero-bearing joiners (owner statement) |
| `G02_..._1GwenL2_20261008_123104.json` | 2026-10-08 12:31:04 | One Gwen joiner, Skill 1 (Eagle Vision) level 2: target Damage Taken +10 % (owner statement) |
| `G03_..._1GwenL2_1Hervor_20261008_124352.json` | 2026-10-08 12:43:52 | Two joiners: Gwen Skill 1 level 2 (+10 % target damage taken) and Hervor Skill 1 (Call For Blood, +5 % Lethality all troops; level 1 is owner-supplied, not visible on any screen) |
| `G04_..._2Reina_L1L2_20261008_125126.json` | 2026-10-08 12:51:26 | Two Reina joiners, Skill 1 (Assassin's Instinct, +normal-attack damage for all troops): level 1 (+10 %) and level 2 (+15 %), owner statement |
| `G05_..._Jessie_Jasser_GwenL2_20261008_125637.json` | 2026-10-08 12:56:37 | Three joiners: Jessie Skill 1 level 1 (+5 % damage dealt), Jasser Skill 1 level 1 (+5 % damage dealt), Gwen Skill 1 level 2 (+10 % target damage taken), owner statement |

G02 was fought about two minutes before G01; G03 about eleven to thirteen minutes after both. The Gwen effect acts on the enemy's damage taken and Hervor's is a joiner skill effect, so neither appears in a stat panel (as in the L-series, where L01-L03 share Marksman Lethality 247.2 %).

## Readings (direct from the Skill Details screens)

| Report | Gatot S2 (each side) | Aisling S1 / S2 / S3 triggers | Aisling S3 kills | Attacker result |
|---|---:|---|---:|---|
| G01 baseline | 19 | 1 / 6 / 6 | 57 | 0 losses, 700 injured, 1,300 lightly injured, 0 survivors |
| G02 + 1 Gwen L2 | 18 | 1 / 6 / 6 | 52 | identical casualties |
| G03 + Gwen L2 + Hervor | 17 | 1 / 5 / 5 | 54 | identical casualties |
| G04 + 2 Reina (L1, L2) | 16 | 1 / 5 / 5 | 47 | identical casualties |
| G05 + Jessie L1 + Jasser L1 + Gwen L2 | 16 | 1 / 5 / 5 | 57 | identical casualties |
| (L11, for reference) | 19 | 1 / 6 / 6 | 57 | identical |

Defender in all five: 104 troops, 0 losses / 0 injured / 0 lightly injured, 104 survivors. Gatot S1 = 1 and defender Gatot S3 = 1 trigger in all five; kill dashes are recorded as 0. G01 reproduces L11 exactly (turns, counters, kills, panel). Turns = Gatot S2 count (19, 18, 17, 16 and 16 for G01-G05); every Aisling counter equals floor(turns / 3).

## Owner statements (recorded in `notes`, not read from the screens)

- Battle A (G01) has no hero-bearing joiners.
- Battle B (G02)'s joiner is Gwen, Skill 1 level 2 (+10 % target damage taken); the joiner brought 1 T6 Infantry and the captain all the Marksmen.
- Battle C (G03) has two joiners, Gwen Skill 1 level 2 and Hervor Skill 1. The Hervor level is recorded as 1 because the owner's Hervors were level 1 in the Lethality ladder; no screen of G03 shows it. No joiner troop composition was stated for G03.
- Battle D (G04) has two Reina joiners, Skill 1 level 1 (+10 % normal-attack damage) and level 2 (+15 %); Reina's ladder is 10/15/20/25/30 %. The owner did not say which player carries which level, so the two copies are recorded as a level-1 copy and a level-2 copy.
- Battle E (G05) has three joiners: Jessie Skill 1 level 1, Jasser Skill 1 level 1 (both +5 % damage dealt) and Gwen Skill 1 level 2 (+10 % target damage taken). No screen shows a skill level.

## Flags and gaps

- The participants list was not captured for any of the three battles (`defender.participants` is empty; `joiner_flags` is `["Gwen"]` for G02 and `["Gwen", "Hervor"]` for G03, both from the owner's statements). The Gwen and Hervor entries in `hero_skills` have their names and values from the local hero catalog at the owner-stated levels; their counters are not printed (null).
- G04 and G05 captured the Participants screen (three reinforcing players, expanded cards partly scrolled out of view, the captain's own card not captured). Each reinforcing player holds one Infantry troop with the VI (tier 6) badge, kills 0. Hero cards: G04 Martys Assistant Lv. 1 and Colonel Mueller Lv. 51, both badge S4 with the Lancer class icon, which hero_generations.json maps to Reina (generation 4 Lancer); nanomart's card was collapsed. G05 Martys Assistant (name header not visible, attributed from the owner statement and G04 order) a Lv. 1 SR Marksman card = Jasser, nanomart a Lv. 1 SR Lancer card = Jessie, Colonel Mueller a Lv. 1 badge-S5 Marksman card = Gwen. The Gwen hero is Lv. 1 while the owner states her skill level 2, so hero level cannot be used to assign skill levels.
- G04 and G05 confirm that the joiners' troops are T6 Infantry (the owner statement for G02 now has the same kind of support; G02's own Participants screen was never captured). They also show the Troop Power Comparison's 'Infantry Lv. 7.0, count 4' is not a per-troop tier: three of the four Infantry are joiners' T6 troops (probably 1 captain T7 + 3 joiner T6). Recorded as displayed in `composition`; flagged in each file's suspicions.
- Discrepancy to confirm with Martin: G02's and G03's Troop Power Comparison show the same roster as G01 (Infantry only as one Lv. 7.0 icon, count 4; Marksmen Lv. 6.0 FC1, count 100; total 104), with no separate joiner troop icons, so the owner-stated T6 Infantry (G02) is not visible and G03's joiner troops are unknown. Recorded as displayed.
- Aisling S3 kills are 57 / 52 / 54 / 47 / 57 across G01-G05, not monotonic in the number of joiner effects (single-pair observations); G05 equals the baseline at a 16-turn clock.
- Hero stars: attacker Gatot has one lit star (recorded 1). Defender Gatot and Aisling have a partially filled third star (Gatot about three-quarters, Aisling about half; same in G02 and G03), which is not a whole number, so their `stars` are null. Hero experience levels are recorded (Gatot 33 / 64, Aisling 53).
- Chief Gear Comparison, the special-bonus popups and the captain skill tooltips were not captured. Attacker and defender `kills` are not printed on the captured screens (null).
- Validator: all five files PASS; the only warnings are the displayed attacker Health values +2.0 % and +4.0 %, which are real displayed values, not fractions. G04 and G05 also print 'participants troops sum 3 != side troops 104': expected, because the captain's participant card was not captured (explained in `_validation.suspicions`).

## G06 - a different captain (Type 2, NOT part of the G01-G05 ladder)

`G06_MartysOtherFarm_v_AARon_GwenL4captain_20261008_130740.json` (report time 2026-10-08 13:07:40, eight screenshots in `sources/G06_*`). Everything above (the "same instrument", "all Type 1", the identical-panel statements, the turns ladder 19 / 18 / 17 / 16 / 16) describes G01-G05 only; G06 changes the garrison's captain and must not be read as a sixth rung.

| | G01-G05 | G06 |
|---|---|---|
| Garrison captain / Bonus Source | Alpaca [RTS]沃草泥的馬: Gatot 3/3/3 (Infantry), Aisling 1/1/3 (Marksman) | [RTS]A A Ron: Infantry hero vacant, Gwen (Marksman) Eagle Vision Lv. 4, Air Dominance Lv. 2, Blastmaster Lv. 1 (levels read from the tooltips) |
| Joiner flags | none / Gwen / Gwen+Hervor / 2 Reina / Jessie+Jasser+Gwen | Alpaca's Gatot (Skill 1, level not stated), Jasser L1, Jessie L1, Müller's Gwen L2 (owner statements) |
| Garrison troops | 4 Infantry (one Lv. 7.0 icon, no badge) + 100 Marksmen = 104 | 5 Infantry (one Lv. 5.8 icon, badge 1) + 100 Marksmen (Lv. 6.0, badge 1) = 105 |
| Defender panel | identical in all five (Marksman Lethality 307.0 %) | all 12 values differ (Marksman Lethality 445.0 %, Infantry Attack 512.3 %); the attacker panel is identical to G01-G05 |
| Screen layout | attacker left | defender LEFT, attacker right (VICTORY! for the defender) |
| Type | 1 | 2 (Infantry Crystal Shield, 37.5 % chance to offset 36 damage, 4 triggers) |
| Clock | Gatot S2 on both sides (19 ... 16) | attacker Gatot S2 = 14 only (defender Infantry hero vacant) |

Result: same attacker casualties as G01-G05 (0 losses, 700 injured, 1,300 lightly injured, 0 survivors); defender 105 troops, 0 casualties. Defender kills by the Participants screens: 694 (captain player: 10 Infantry + 684 Marksmen) + 2 + 2 + 2 + 0 = 700 = attacker losses + injured.

Readings (Skill Details; kill dashes recorded as 0): Crystal Shield 4 triggers; Eagle Vision 1; Air Dominance 4 triggers / 36 kills; Blastmaster 2 triggers / 9 kills; attacker Gatot S1 1, S2 14. Owner-specified interpretation, not a measured law: Air Dominance 4 = two triggers per class (Marksmen and Infantry) in 14 turns, 36 kills about 2 Marksman triggers x 18; Blastmaster 2 triggers in 14 turns; normal Marksman kills per turn about (700 - 36 - 9 - 10 - 6) / 14 = 45.6.

Flags and gaps specific to G06:

- Participants: Martys Assistant's troop row and nanomart's name header lie in the gap between the two Participants screenshots; A A Ron's troop row is below the visible area (rows left empty, not inferred). Hero cards: Jasser (Lv. 1, no S badge), Jessie (Lv. 1, no S badge), Müller's Gwen (Lv. 1, S5, one star lit), A A Ron's Gwen (Lv. 1, S5, three stars lit).
- The Crystal Shield tooltip reads 37.5 % (Crystal Shield II, FC5 in `troop-passives.md`) while the badge on the tier-X Infantry reads 1: unresolved, Martin to confirm what the red badge number means.
- Arithmetic cross-check: the Troop Power Comparison's Infantry average 5.8 = (10 + 6 + 6 + 6 + 1) / 5 (captain player's tier-X Infantry, three VI joiner Infantry, A A Ron's T1 Infantry). The same arithmetic gives (10 + 6 + 6 + 6) / 4 = 7.0 for the "Infantry Lv. 7.0 x 4" of G01-G05, so that icon was a tier-X captain Infantry plus three VI joiners, not "probably 1 captain T7" as flagged in the G05 file (older files not edited).
- Alpaca's Gatot (Lv. 64) shows three fully lit stars in G06, a partial third star in G01-G05.
- Attacker Gatot skill levels (1 / 1) are carried from the instrument, not visible; Chief Gear and the '!' popups were not captured.
- Corpus: `build_corpus.py` reads every JSON in this folder without checking `type`, so G06 entered `TYPE1_CORPUS.json` as row 303 with determinism "clean" and its Infantry parsed as 5 x FC1 T6 (the mixed tier-X / T6 / T1 group is not modelled); the lab gate would replay it as if it were a Type-1 row. Flagged to Martin; `build_corpus.py` was not changed.
