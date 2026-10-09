# Gwen and supporting-hero joiner tests

Eight canonical v2 reports from GwenTests.pdf, all dated 9 October 2026. Order is left-to-right: G01-G02 on page 1, G03-G05 on page 2, G06-G08 on page 3. All are defender victories.

## Fixed context

Martin confirms fixed attacking troops: 5,000 T1 Infantry. Defender Infantry are T1 with one FC8, one FC6 and one FC5; defender Marksmen are T5. Report icons show 10 ordinary T5 Marksmen, no Marksman FC badge, and no attacker FC badge. All captain skill levels and definitions are fixed throughout: attacker Gatot 2/2/2; defender Gatot 5/5/5; defender Aisling 1/1/4. These skills are transcribed from Battle 1 tooltips and repeated in every JSON. The intended changed factors are the joiner heroes and their heading-specified skill levels, not their hero experience levels. G05 is a visible exception to the stated troop-count control: four Infantry and 14 defenders, with A A Ron sending two Infantry; the extra troop's FC is pending confirmation.

The defender is LEFT/BLUE, Mr Garvey; the attacker is RIGHT/RED, Colonel Müller. These roles are determined from shield/sword icons, not screen position. The attacker always brings 5,000 ordinary T1 Infantry, loses power 5,250, has 1,750 injured and 3,250 lightly injured, and has no survivors. The defender suffers no casualties. minimart's ten ordinary T5 Marksmen receive all 1,750 kill credits.

## Captain skills (repeated in every JSON)

| Side | Hero | Skill | Level | Effect |
|---|---|---|---:|---|
| Attacker | Gatot | Golden Guard | 2 | Infantry Defense +12% |
| Attacker | Gatot | King's Bestowal | 2 | Shield Attack x12%, each Infantry attack, 1 turn |
| Attacker | Gatot | Royal Legion | 2 | Enemy Attack -10% |
| Defender | Gatot | Golden Guard | 5 | Infantry Defense +30% |
| Defender | Gatot | King's Bestowal | 5 | Shield Attack x30%, each Infantry attack, 1 turn |
| Defender | Gatot | Royal Legion | 5 | Enemy Attack -25% |
| Defender | Aisling | Songs of the Ancestors | 1 | All-troop damage dealt +4% |
| Defender | Aisling | Rock Storm | 1 | Marksmen +30% extra damage every 3 turns; enemy damage -6% for 1 turn |
| Defender | Aisling | Forest Fury | 4 | Marksman attacks +32% extra damage against all enemy troops every 3 turns |

The fourth Infantry skill row is **Crystal Shield**, not Gatot Skill 4. Its supplied tooltip states a 37.5% chance to offset 36 damage. All eight reports are therefore **Type 2 (chance-based)**, not deterministic calibration data. The separate shield counter is retained in each JSON's notes and the tables. The existing v2 schema lacks a dedicated troop-skill counter field and a per-class mixed-FC subgroup field; full mixed-FC context is retained in notes, participant rows and TROOP_GROUPS.csv rather than inventing a uniform/average FC level.

## Comparison

Both sides' Gatot S2 counters agree. Aisling S1 always triggers once with a kill dash; S2 always has a kill dash. Dashes are normalized to zero, whereas unreported joiner counters remain null.

| Report | Joiners / skill levels | Gatot S2 (each side) | Crystal Shield | Aisling S2/S3 triggers | Aisling S3 kills | Defender troops |
|---|---|---:|---:|---:|---:|---:|
| G01 | Baseline - No joiners | 1033 | 383 | 344 | 206 | 13 |
| G02 | 1x Level 4 Gwen | 850 | 345 | 283 | 203 | 13 |
| G03 | 1x Level 4 Gwen + 1x Level 5 Jasser | 671 | 284 | 223 | 200 | 13 |
| G04 | 1x Level 5 Jasser | 813 | 314 | 271 | 201 | 13 |
| G05 | 1x Level 5 Jasser + 1x Leve 5 Sonya | 659 | 255 | 219 | 195 | 14 |
| G06 | 1x Level 5 Sonya + 1 Level 4 Hendrik | 717 | 282 | 239 | 196 | 13 |
| G07 | 1x Level 3 Wayne | 903 | 341 | 301 | 178 | 13 |
| G08 | 1x Level 3 Wayne + 1x Level 5 Jasser | 712 | 275 | 237 | 176 | 13 |

## Joiner ownership and effects

- G01: no hero-bearing joiners; reinforcement troops are still present.
- G02: A A Ron, Gwen S1 L4, target Damage Taken +20%.
- G03: retain A A Ron Gwen L4; add TaMouThee Jasser S1 L5, all-troop damage dealt +25%.
- G04: TaMouThee Jasser L5 only.
- G05: retain TaMouThee Jasser L5; add A A Ron Sonya S1 L5, all-troop Damage +20%. A A Ron also sends two Infantry instead of one.
- G06: A A Ron keeps Sonya L5; TaMouThee switches to Hendrik S1 L4, enemy Defense -20%. Defense returns to thirteen troops.
- G07: TaMouThee Wayne S1 L3 only, all troops extra attack every four turns dealing 60% damage.
- G08: retain TaMouThee Wayne L3; add A A Ron Jasser L5.

Heading skill levels are distinct from hero experience levels. Only the first expedition skill is recorded as the joiner contribution. Other joiner skills are not assumed active or assigned invented levels. Descriptions are resolved from the local hero catalog; the PDF supplies the lineup and skill levels, not separate joiner tooltips. No stacking formula is assumed.

## Data review

All 24 displayed percentages match across all eight reports. The intended intervention is joiners, but G05 is not a strict troop-count control: overview and participant rows independently agree on fourteen defenders, four Infantry, and two from A A Ron. The exact FC level of the additional Infantry and the FC6/FC8 player assignment await confirmation. The confirmed baseline distribution remains one FC8, one FC6, one FC5 T1 Infantry; no false homogeneous FC value is assigned. TaMouThee's visible badge is FC5.

G08's timestamp is obscured by an overlapping screenshot on the PDF page. Extraction of the original embedded image recovers the full time, 00:25:23. That intact screenshot is retained in sources/embedded/p3_08.png.

Captain hero experience levels are Gatot 51 attacker, Gatot 80 and Aisling 80 defender. Skill levels come from the tooltips, not those badges. Stars, state numbers, special-bonus details and the garrison stats-source selector remain unreported. The captain identification does not establish the stats-source player.

Gatot S2 is an inferred attack-cycle clock, not a printed battle duration. Both Aisling counters match floor(Gatot/3). Crystal Shield is chance-based, and its reported activation count is not split or multiplied by the number of Infantry troops. These are single observed outcomes, not repeated-trial averages.

## Files

- REPORT_INDEX.csv: test title, exact changes, joiner ownership/levels, both Gatot clocks, shield triggers, every Aisling trigger/kill count and review status.
- SKILLS.csv: captain and contributing joiner descriptions/levels; troop shield counter kept separate.
- STATS.csv: all 192 percentages, correctly mapped to attacker/defender.
- PARTICIPANTS.csv and TROOP_GROUPS.csv: player contributions and explicit FC/tier breakdown without averaging.
- sources/: original PDF, rendered pages, report/tooltip crops, underlying embedded images and raw local RapidOCR outputs.
- VALIDATION.txt and OCR_AUDIT.txt: canonical/arithmetic tests and the OCR versus visual audit.

All eight pass schema, troop/casualty/participant arithmetic, skill-level consistency and clock cross-checks. Confirmation gaps are explicitly recorded and are not reported as OCR facts. This batch is excluded from Type-1 calibration because of its chance-based troop skill.
