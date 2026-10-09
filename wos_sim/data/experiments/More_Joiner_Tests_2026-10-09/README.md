# Additional joiner tests

11 canonical v2 JSON battle reports from MoreTests.pdf, all on 9 October 2026, 23:09:04-23:33:29. Every report is a defender victory. Source order is left-to-right: M01-M03 page 1; M04-M05 page 2; M06-M08 page 3; M09-M10 page 4; M11 page 5.

## Controls and provenance

Continuation of the Gwen_Joiners_2026-10-09 tests. User confirms the same captain kits in every report, except M05 has no attacker Gatot. Attacker Gatot S1/S2/S3=2/2/2; defender Gatot=5/5/5 and Aisling=1/1/4. Definitions/levels are inherited from Battle 1 tooltips in GwenTests.pdf, not newly observed tooltips in MoreTests.pdf. The prior fixed troop context is 5000 ordinary T1 Infantry attacking; defense has one FC8, one FC6 and one FC5 T1 Infantry plus ten ordinary T5 Marksmen. New troop panels agree except M03 visibly has four Infantry (A A Ron sends two). The extra Infantry FC and per-player FC6/FC8 ownership are unconfirmed. All displayed percentages are extracted anew from this PDF, not copied from the prior batch. Heading levels are JOINER SKILL 1 levels, not hero experience levels.

Mr Garvey is the LEFT/BLUE defender and Colonel Mueller the RIGHT/RED attacker. Names, alliances, coordinates, all 24 percentages, counts, outcomes, participant kill credits and skill counters are recorded separately for every battle. The visible troop classes are Infantry and Marksman, regardless of a joiner hero's class. All attacks contain 5,000 ordinary T1 Infantry; defenders have ten ordinary T5 Marksmen and normally three mixed-FC T1 Infantry.

**M04 is this batch's no-joiner control.** "No joiners" means no hero-bearing joiners, not no reinforcing players. The same four defenders remain. Captain definitions and levels come from the previous Gwen Battle 1 tooltips at the user's explicit direction; new stat percentages come from MoreTests.pdf itself. The prior batch's stat panels must not be substituted for these.

## Comparison

Gatot S2 is an inferred attack-cycle gauge, not a printed duration. Attacker and defender counters agree wherever both Gatots are present. Aisling S1 has one trigger and a kill dash in every report; S2 kill counts are also dashes. Dashes are stored as zero, whereas absent/unreported counters remain null.

| Report | Joiner test / skill levels | Attacker Gatot S2 | Defender Gatot S2 | Crystal Shield | Aisling S2/S3 triggers | Aisling S3 kills | Defender troops |
|---|---|---:|---:|---:|---:|---:|---:|
| M01 | 1x Level 4 Sonya | 894 | 894 | 354 | 298 | 207 | 13 |
| M02 | 1x Level 4 Hendrik | 845 | 845 | 296 | 281 | 203 | 13 |
| M03 | 1x Level 5 Dominic | 831 | 831 | 330 | 277 | 197 | 14 |
| M04 | No joiners | 1027 | 1027 | 394 | 342 | 206 | 13 |
| M05 | No joiners + No Gatot attacker | Absent | 378 | 144 | 126 | 189 | 13 |
| M06 | 1 Level 4 Gwen + 1 level 3 Mia | 702 | 702 | 276 | 234 | 200 | 13 |
| M07 | 1 Level 4 Wayne + 1 level 3 Mia | 696 | 696 | 269 | 232 | 165 | 13 |
| M08 | 2x Level 4 Wayne | 768 | 768 | 293 | 256 | 155 | 13 |
| M09 | 1x Level 4 Wayne | 861 | 861 | 330 | 287 | 172 | 13 |
| M10 | 1x Level 4 Wayne + 1 Level 5 Rufus | 680 | 680 | 251 | 226 | 169 | 13 |
| M11 | 2x Level 5 Rufus | 666 | 666 | 266 | 222 | 200 | 13 |

## Captain skills repeated in each JSON

| Side | Hero | Skill | Level | Effect |
|---|---|---|---:|---|
| Attacker except M05 | Gatot | Golden Guard | 2 | Infantry Defense +12% |
| Attacker except M05 | Gatot | King's Bestowal | 2 | Shield Attack x12% on every Infantry attack, one turn |
| Attacker except M05 | Gatot | Royal Legion | 2 | Enemy Attack -10% |
| Defender | Gatot | Golden Guard | 5 | Infantry Defense +30% |
| Defender | Gatot | King's Bestowal | 5 | Shield Attack x30% on every Infantry attack, one turn |
| Defender | Gatot | Royal Legion | 5 | Enemy Attack -25% |
| Defender | Aisling | Songs of the Ancestors | 1 | All-troop damage dealt +4% |
| Defender | Aisling | Rock Storm | 1 | Marksmen +30% extra damage every three turns; enemy damage -6% for one turn |
| Defender | Aisling | Forest Fury | 4 | Marksman attacks +32% extra damage to all enemies every three turns |

Attacker Gatot is experience level 51; defender Gatot and Aisling are level 80. These are distinct from skill levels. M05 has no attacker captain hero or skills; the old Gatot kit is not carried into its active fields.

## Joiner ownership and definitions

- M01: [RTS]TaMouThee: Sonya S1 L4.
- M02: [RTS]A A Ron: Hendrik S1 L4.
- M03: [RTS]TaMouThee: Dominic S1 L5.
- M04: No hero-bearing joiners.
- M05: No hero-bearing joiners.
- M06: [RTS]A A Ron: Gwen S1 L4; [RTS]TaMouThee: Mia S1 L3.
- M07: [RTS]A A Ron: Wayne S1 L4; [RTS]TaMouThee: Mia S1 L3.
- M08: [RTS]A A Ron: Wayne S1 L4; [RTS]TaMouThee: Wayne S1 L4.
- M09: [RTS]A A Ron: Wayne S1 L4.
- M10: [RTS]A A Ron: Wayne S1 L4; [RTS]TaMouThee: Rufus S1 L5.
- M11: [RTS]A A Ron: Rufus S1 L5; [RTS]TaMouThee: Rufus S1 L5.

| Hero | S1 level | Skill | Effect at that level |
|---|---:|---|---|
| Sonya | 4 | Treasure Hunter | Increases Damage by 16% for all troops. |
| Hendrik | 4 | Worm's Ravage | Reduces all enemy troops' Defense by 20%. |
| Dominic | 5 | Mystic Mechanism | Increases damage dealt by 20% for all troops. |
| Gwen | 4 | Eagle Vision | Increases the target's Damage Taken by 20%. |
| Mia | 3 | Bad Luck Streak | Grants all troops' attacks a 50% chance of cursing the target, increasing the target's damage taken by 30%. |
| Wayne | 4 | Thunder Strike | All troops launch an extra attack every 4 turns, dealing 80% damage. |
| Rufus | 5 | Inferno Regiment | Increases Attack by 25% for all troops. |

These are catalog-resolved descriptions; MoreTests headings provide levels, and participant icons establish ownership. M06 has A A Ron with Gwen and TaMouThee with Mia; M07 changes A A Ron to Wayne while TaMouThee keeps Mia. Two Waynes in M08 and two Rufuses in M11 are represented as two distinct owner-specific skills and duplicated joiner_flags, without assuming a stacking formula. Unshown joiner trigger/kill counts and other skill levels remain unknown.

## Important differences and gaps

- **M03 has 14 defenders, not 13.** Overview and troop icons show four Infantry plus ten Marksmen; A A Ron's card shows two troops. M04 returns to three Infantry. The extra Infantry's FC is unknown, so comparisons involving M03 are not strictly joiner-only.
- **M05 removes attacker Gatot.** Attacker Infantry Attack/Defense become 189.1%/189.7%, versus 491.0%/491.7% elsewhere. Kill credits also change: Mr Garvey 17, minimart 1,707, A A Ron 13, TaMouThee 13. Other reports give minimart all 1,750.
- All new-batch defender stat panels are identical. All attacker panels are identical except those two M05 Infantry fields. Attacker Marksman Health is 123.6%, not the prior Gwen batch's 122.6%; defender percentages also differ from that earlier batch. Each of the 264 displayed percentages was checked.
- The inherited baseline Infantry FC distribution is one FC8, one FC6, one FC5. TaMouThee's FC5 is visible; exact FC6/FC8 ownership remains unassigned. Mixed-FC Infantry use null in the single aggregate FC field, with the actual distribution in notes and TROOP_GROUPS.csv. Null does not mean ordinary Infantry here.
- State numbers, star counts, the stats-source selector and special-bonus popup are not supplied. Cropped/collapsed participant class rows and joiner-specific counters are explicitly marked missing. No stats-source identity is inferred from captain identity.
- Crystal Shield has 330 activations in both M03 and M09. Both originals were independently checked; this is a real duplicated observation, not an accidentally copied counter.

**All 11 are Type 2**, because the defender's Crystal Shield has a 37.5% chance of offsetting 36 damage. Mia introduces an additional 50% chance-based curse in M06/M07. These are observed single trials for stochastic comparisons, not deterministic exact-fit calibration targets. The shield row is a troop skill, not Gatot Skill 4. The current v2 schema lacks a troop-skill trigger field and per-class mixed-FC subgroups; counts are preserved in each report's notes plus the flat tables, without inventing new schema fields.

## Files

- The 11 Mxx JSON files are the canonical individual battle reports.
- REPORT_INDEX.csv summarizes exact interventions, ownership/levels, every captain counter, kill allocations and exceptions.
- SKILLS.csv lists all captain and contributing joiner definitions/levels, plus the separate Crystal Shield counter.
- JOINERS.csv gives one row per reinforcing player per report, including no-hero participants.
- STATS.csv contains all 264 displayed percentages, with roles mapped correctly.
- PARTICIPANTS.csv and TROOP_GROUPS.csv preserve player contributions, troop types, tiers and explicit FC groups.
- sources/ contains the original PDF, complete native embedded images, report/page renders, raw local RapidOCR results, inherited captain tooltips and local joiner definition evidence.
- VALIDATION.txt and OCR_AUDIT.txt record schema/arithmetic/cadence checks and raw OCR versus visual verification.

All 11 pass the canonical validator and additional casualty, participant, tier, skill consistency, duplicate-joiner and clock checks. Missing source information remains explicitly flagged. No engine behavior or fitted formula is changed.
