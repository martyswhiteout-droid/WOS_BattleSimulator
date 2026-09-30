# Flora tests, 2026-09-30

Four canonical v2 battle reports from FloraTest.pdf. Read columns left-to-right as F01-F04. All four are attacker victories: [Lab]minimart uses 1 ordinary T1 Infantry with Gatot against a garrison of 3 ordinary T1 Infantry. No Fire Crystal badges are visible. The defender's Lancer hero Flora does not mean Lancer troops were deployed.

| Report | Battle time | Defended account | Garrison Stats Source | Flora copies | Gatot S2 triggers | Flora S1 triggers |
|---|---|---|---|---:|---:|---:|
| F01 | 22:17:47 | [RTS]nanomart | [RTS]nanomart | 1 | 307 | 156 |
| F02 | 22:19:00 | [RTS]nanomart | [RTS]MartysOtherFarm | 2 | 383 | 381 |
| F03 | 22:19:47 | [RTS]Martys Assistant | [RTS]MartysOtherFarm | 3 | 383 | 575 |
| F04 | 22:20:37 | [RTS]nanomart | [RTS]MartysOtherFarm | 1 | 383 | 180 |

## Garrison stats source

Garrison Stats Source is not shown on the battle reports as it has been cropped out to save space. Garrison Captains do not always have to be the same as the Garrison Stats Source: the algorithm automatically picks the strongest stats player in the garrison as the Garrison Stats Source. In the first battle it was NanoMart because it was the only player that had a hero; in the following three battles MartysOtherFarm had the strongest defender stats. This context is supplied by Martin, not independently visible in the cropped report.

The JSON records this under defender.stats_capture.notes and top-level notes, with provenance in _extraction.manual_overrides. The existing v2 schema has no dedicated stats-source field, so no unversioned extra key was introduced. REPORT_INDEX.csv has separate defended-account, stats-source and captain columns. The captain is not inferred from either the overview name or the stats source; participant is_captain values remain null.

F01 defender panels (Attack/Defense/Lethality/Health): Infantry 12.2/2.2/0/0; Lancer 216.7/206.7/0/0; Marksman 12.2/3.2/0/0.

F02-F04 defender panels: Infantry 37.5/27.5/0/0; Lancer 229.3/219.3/0/0; Marksman 12.0/3.0/0/0. Each panel was checked separately. The repeated Gatot count of 383 is also independently visible on all three reports.

## Skills and uncertainty

The displayed Flora skill is mapped to Enmiring Vines using the local hero-skill catalog: a 50% chance to increase enemy damage taken, with the amount depending on level (10%/20%/30%/40%/50%). These are Type 2 stochastic reports, not Type 1 exact-fit calibration data, and are deliberately not registered in the Type-1 corpus input list.

Flora counts 156/381/575/180 are the report-level totals. No per-copy trigger counts are invented. Gatot S1 is 1 in every report; Gatot S2 is the observed count used for inferred duration under the existing local clock convention. Only two Gatot skill rows and one Flora row are shown. Actual skill levels, hero experience levels and stars are not reliably shown, so they remain null. Descriptions contain the reference level ladder, not an assumed level-1 or max-level effect. SKILLS.csv exposes these entries.

Participant cards verify all three players in F01-F03. In F04, NanoMart and Martys Assistant visibly have empty hero slots; MartysOtherFarm is outside the crop and is recorded from the user context and the x1 setup. Its one troop and -3 power are residuals of the side totals. Captain identity remains unknown throughout.

All 96 displayed stat percentages were visually checked after local RapidOCR. Small plus signs and one-digit counts were common OCR errors; raw OCR is preserved in sources alongside the PDF and per-report crops. The finalized JSON values take precedence over uncorrected OCR text. Skill kill dashes are normalized to zero following the existing corpus convention.

## Validation

All four files pass the project v2 validator and troop/participant arithmetic checks. The validator warns that several genuine +2.0%, +2.2%, +3.0%, +3.2% and +4.0% values look like fractions; these were verified as displayed percentages and retained. Exact warnings appear in VALIDATION.txt. Missing values and repeated-count checks are also listed in each JSON.

## G-series (2026-09-30, Flora on the killer side)

Four more canonical v2 reports, G01-G04, from four owner-supplied screenshots (copies in sources/G01_source.png ... G04_source.png; the numbering and the Flora copy counts are Martin's). The roles are reversed compared with F01-F04: [Lab]minimart (RIGHT/RED, sword icon) sends 1 ordinary T1 Infantry with captain Gatot into a garrison of 30 Lv. 6.0 (T6, 'heroic' per Martin) Infantry (3 accounts x 10 troops: [RTS]nanomart, [RTS]Martys Assistant, [RTS]MartysOtherFarm; LEFT/BLUE, shield icon) that has its own Gatot and 0-3 Flora copies (Skill 1 level 1, per Martin). The garrison wins every time; the attacker's single troop is injured (1) and the attacker is wiped. The screenshots are listed newest first, so G04 is the oldest battle.

| Report | Battle time | Flora copies | Gatot S2 turns | Flora S1 triggers | Outcome |
|---|---|---:|---:|---:|---|
| G01 | 23:13:42 | 0 | 52 | - | Garrison wins; attacker 1 injured, 0 survivors |
| G02 | 23:10:58 | 3 | 39 | 59 | Garrison wins; attacker 1 injured, 0 survivors |
| G03 | 23:09:58 | 2 | 41 | 46 | Garrison wins; attacker 1 injured, 0 survivors |
| G04 | 23:08:xx (seconds hidden) | 1 | 44 | 22 | Garrison wins; attacker 1 injured, 0 survivors |

Defended account named in the overview: G01 [RTS]nanomart, G02 [RTS]MartysOtherFarm, G03 [RTS]nanomart, G04 [RTS]nanomart. The Garrison Stats Source selector is not visible on these screenshots and the garrison captain account is not established (participants[].is_captain stays null); the report only shows that both sides field a Gatot.

Turn clock: the Gatot S2 (King's Bestowal) count is identical on both sides in every report (52/39/41/44) and is recorded as turn_inference per Martin. Flora S1 counts (59/46/22) are report-level aggregates over all copies; no per-copy counts are shown or invented. Plausibility only: 0.5 x copies x turns = 58.5/41/22 against the displayed 59/46/22.

Type: all four are recorded as type 2 as Martin instructed (Flora is a chance skill) and are NOT registered in the Type-1 corpus (this folder is not in the corpus builder's folder list). G01 has no Flora and no other chance skill, so under the ingestion skill's own rule it would be deterministic; type 2 is kept on Martin's instruction and the question is flagged in G01's notes and suspicions.

Stat panels (garrison LEFT / attacker RIGHT), all values verified against the images: attacker Infantry 172.8/170.8/10.0/2.0, Lancer 12.0/10.0/10.0/2.0, Marksman 12.0/10.0/10.0/4.0 in every report; garrison Infantry 198.3/188.3/0.0/0.0 and Marksman 12.0/3.0/0.0/0.0 in every report; garrison Lancer 229.3/219.3/0.0/0.0 in G02-G04. DISCREPANCY with the owner's 'identical in all four' list: G01's garrison Lancer Attack/Defense read +24.8/+14.8 (the image is low-resolution: the two-digit values are unmistakable and green, while the decimal digit read as 8 is at the resolution limit). This matches a garrison without Flora's Lancer-hero stat injection (+204.5 in F01; 229.3 - 204.5 = 24.8, 219.3 - 204.5 = 14.8). Recorded as shown and flagged in G01's _validation.suspicions.

Gaps: G04's screenshot hides the seconds of the timestamp under an overlaid panel ('2026-09-30 23:08:'), so its battle_date is null and its file name uses 2308xx. In G02 and G04 the third participant card ([RTS]MartysOtherFarm) is cropped out, and in G03 it is collapsed; its troops, kills, power loss and Flora flag are derived (and flagged in the notes), not displayed. Hero-level badges are legible only in G04 (garrison Gatot Lv.33, attacker Gatot Lv.20, Flora Lv.1); they stay null in G01-G03. Gatot skill levels are not shown anywhere. Attacker kills are not printed.

Validation: all four files pass the project v2 validator. It warns only about the genuine displayed percentages below 10 (attacker Health +2.0/+2.0/+4.0, garrison Marksman Defense +3.0), which are not fractions.
