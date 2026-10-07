# Lethality, Attack and Damage joiner tests

12 canonical v2 JSON reports from LethalityTest.pdf, 7 October 2026. Report order is page-by-page, left-to-right, three reports per page. Every battle is an attacker defeat.

## Fixed setup

All reports: attacker 2,000 ordinary T1 Infantry; defender 4 ordinary T7 Infantry plus 100 FC1 T6 Marksmen, 104 total. No Lancers are deployed. Attacker captain Gatot S1/S2=1/1, with S3 not shown/unlocked; defender captain Gatot S1/S2/S3=3/3/3 and Aisling S1/S2/S3=1/1/3. These captain skill levels/effects come from the first-report tooltips and persist in every report per Martin. All contributing joiner skills are level 1, as confirmed by Martin and the headings. Reports R01-R10 have identical displayed panels; R11-R12 introduce the stated gear/buff changes. Each defender roster still has Alpaca with 101 troops plus three reinforcing players with one troop each. No joiners in a heading means no hero-bearing joiners, not zero reinforcements.

The active captain hero skills are recorded in full in every JSON:

| Side | Hero | Skill | Level | Effect |
|---|---|---|---:|---|
| Attacker | Gatot | Golden Guard | 1 | Infantry Defense +6% |
| Attacker | Gatot | King's Bestowal | 1 | Shield equal to Attack x6%, each Infantry attack, 1 turn |
| Defender | Gatot | Golden Guard | 3 | Infantry Defense +18% |
| Defender | Gatot | King's Bestowal | 3 | Shield equal to Attack x18%, each Infantry attack, 1 turn |
| Defender | Gatot | Royal Legion | 3 | Enemy Attack -15% |
| Defender | Aisling | Songs of the Ancestors | 1 | All-troop damage dealt +4% |
| Defender | Aisling | Rock Storm | 1 | Marksmen +30% extra damage every 3 turns; enemy damage -6% for 1 turn |
| Defender | Aisling | Forest Fury | 3 | Marksman attacks +24% extra damage against all enemy troops every 3 turns |

Attacker Gatot's third row is empty, not another unlocked skill. No captain skill levels are inherited from earlier experiments.

## Report comparison

Gatot counters agree on both sides. Aisling S1 always shows one trigger and a kill dash; S2 always shows a kill dash. The S2/S3 trigger counts and S3 numeric kills below are direct readings, not simulated outcomes.

| Report | Condition | Gatot S2 (each side) | Aisling S2 triggers | Aisling S3 triggers | Aisling S3 kills | Defender MM Lethality |
|---|---|---:|---:|---:|---:|---:|
| R01 | Baseline - no joiners | 23 | 7 | 7 | 56 | 247.2% |
| R02 | 1x Level 1 Lethality Joiner (Hervor) | 21 | 7 | 7 | 57 | 247.2% |
| R03 | 2x Level 1 Lethality Joiner (Hervor x2) | 21 | 7 | 7 | 53 | 247.2% |
| R04 | 3x Level 1 Lethality Joiner (Hervor x2 + Hank) | 20 | 6 | 6 | 56 | 247.2% |
| R05 | 1x Level 1 Attack Joiner (Seo-Yoon x1) | 21 | 7 | 7 | 57 | 247.2% |
| R06 | 2x Level 1 Attack Joiner (Seo-Yoon x2) | 21 | 7 | 7 | 53 | 247.2% |
| R07 | 3x Level 1 Attack Joiner (Seo-Yoon x3) | 18 | 6 | 6 | 50 | 247.2% |
| R08 | 1x Level 1 Damage Joiner (Jasser x1) | 21 | 7 | 7 | 57 | 247.2% |
| R09 | 2x Level 1 Damage Joiner (Jasser x2) | 21 | 7 | 7 | 53 | 247.2% |
| R10 | 3x Level 1 Damage Joiner (Jasser x3) | 20 | 6 | 6 | 56 | 247.2% |
| R11 | Increased Lethality Gear Baseline (No Joiners) | 19 | 6 | 6 | 57 | 307.0% |
| R12 | Increased Lethality + 10% Lethality Buff + 3x Lethality Joiners (2x Hervor + Hank) | 15 | 5 | 5 | 52 | 347.7% |

## What changes

- R01: baseline, three hero-less reinforcements.
- R02-R04: one Hervor, two Hervors, then two Hervors plus Hank. Each contributes S1 L1, +5% all-troop Lethality per skill source.
- R05-R07: one, two, three Seo-yoons. Each contributes S1 L1, +5% all-troop Attack per source.
- R08-R10: one, two, three Jassers. Each contributes S1 L1, +5% all-troop damage dealt per source.
- R11: gear increase and removal of all hero-bearing joiners. MM Lethality is 307.0%, up from 247.2%; the remaining 23 percentages match the initial baseline. Gear item identity/level is not shown.
- R12: increased gear plus +10% Lethality buff plus two Hervors and Hank. Lethality reads 130.6% Infantry, 159.1% Lancer and 347.7% Marksman. The other stats match R11. This changes several factors together.

All joiner skill levels are 1. The first two copies belong to minimart and Martys Assistant for the Hervor/Seo-yoon ladders, but to minimart and nanomart for the Jasser ladder. Each JSON records the exact ownership and the change versus the previous report. The listed +5% sources are not an assertion about additive versus multiplicative stacking.

## Files

- REPORT_INDEX.csv: one row per report, exact heading, change versus previous, joiner ownership, skill levels, both Gatot S2 counters and all Aisling trigger/kill fields.
- SKILLS.csv: one row per captain or contributing joiner skill, including description and level. Joiner counters are blank because they are not printed.
- STATS.csv: all 288 displayed stat percentages, with both sides and all classes.
- PARTICIPANTS.csv: visible participant totals, hero loadouts and whether class detail rows were supplied.
- sources/: original PDF, four rendered pages, twelve report crops, baseline tooltip crop and raw local RapidOCR outputs.
- VALIDATION.txt and OCR_AUDIT.txt: schema/arithmetic checks and OCR-to-visual comparison.

## Interpretation and limits

All reports have 2,000 attacker Infantry removed: 700 injured and 1,300 lightly injured, not 2,000 credited kills. Defender participant kills sum to 700; Aisling's skill kills are a subset of these, not additional kills. The defender suffers no casualties and retains 104 troops.

"No joiners" in the titles refers to hero skills, not troop reinforcements. The three reinforcing players each retain their one Infantry troop. The owner has 101 troops. Its collapsed class rows and captain-player identity are not fabricated; the active captain hero kit is recorded from Skill Details. Garrison stats-source identity is not shown. No source-player assumption from older batches is carried forward.

Gatot S2 is recorded as an attack-cycle/turn gauge under the established clock convention, not a printed duration. Both Aisling counters equal floor(Gatot S2/3) in every report. These observations are deterministic Type 1 based on visible skill unlocks: T7 Infantry's extra passive is not random, and FC1 T6 Marksmen do not unlock T7 Volley or Crystal chance skills.

The R12 special-bonus popup explicitly says its bonuses are included in the stat panel. Do not add the +10% buff again to stats_pct. Its item category is inferred from the temporary-buff context; the exact item name is absent. Skill effects and reported panels remain separate observations, with no fitted stacking formula.

Kill dashes are normalized to 0; genuinely unreported counters are null. Some small positive panel values are 2.0% or 4.0%; validator fraction warnings for these are expected and visually checked. Gatot experience levels/stars and state numbers remain unknown; captain skill levels are fully established by the supplied tooltips. Aisling's visible experience level is 53 and must not be confused with skill levels 1/1/3.

## Owner correction (2026-10-08)

R07's third Seo-yoon (nanomart) is Skill 1 LEVEL 3 (+15 % Attack), not level 1: Martin confirmed this after the
replay flagged it (nanomart's Seo-yoon was level 3 in the July NanoMart_100_SeoYoonlvl3 battles). R07 is therefore
+25 % Attack in total. The JSON's joiner level for that copy is wrong as written; it is left as OCR'd here and the
corpus carries the correction (see `_corpus/corrections.json` if registered) -- the analysis in GAME_RULES 6v uses +25 %.
