# Increment: Round 3, Reports Created 19 October 2026

Scope uses collector battle.json created_at converted to Asia/Shanghai, active series membership and the report IDs listed in the supplied collector prompt. It does not use saved_at, filesystem modification time or the battle timestamp. Seventeen new reports, 73 current-manifest screenshots. The previous 27 canonical JSONs and existing comparison rows remain unchanged. No older screenshots were OCRed.

The attached round-3 instructions and version-11 sheet provide experimental context, not permission to invent a screen value. The 18-October loose chat-upload 8D mentioned there is excluded by the direct today-only request. No Bonus Overview non-battle captures are present among the selected manifests.

| Source ID | Test | Battle timestamp | Gatot counter | Troops attacker / defender |
|---|---|---|---:|---|
| B00032 | 8D-R | 2026-10-19 17:47:51 | 174 | 5000 / 14 |
| B00033 | 1E-1 | 2026-10-19 17:53:36 | 251 | 1 / 5000 |
| B00035 | 1E-2 | 2026-10-19 17:54:37 | 301 | 1 / 5000 |
| B00036 | 1F-1 | 2026-10-19 17:57:22 | 241 | 2 / 5000 |
| B00037 | 1F-2 | 2026-10-19 17:57:59 | 216 | 2 / 5000 |
| B00038 | 1F-3 | 2026-10-19 17:58:40 | 162 | 2 / 5000 |
| B00039 | 1G-1 | 2026-10-19 18:01:39 | 122 | 1 / 13 |
| B00040 | 1G-2 | 2026-10-19 18:03:23 | 144 | 1 / 13 |
| B00041 | 1G-3 | 2026-10-19 18:04:35 | 169 | 1 / 13 |
| B00042 | 1H-1 | 2026-10-19 18:09:53 | 368 | 2 / 5000 |
| B00043 | 1H-2 | 2026-10-19 18:10:37 | 334 | 2 / 5000 |
| B00044 | 1H-3 | 2026-10-19 18:11:13 | 297 | 2 / 5000 |
| B00045 | 1I-1 | 2026-10-19 18:18:28 | 311 | 1 / 5000 |
| B00046 | 1I-2 | 2026-10-19 18:22:34 | 364 | 1 / 5000 |
| B00047 | 1I-3 | 2026-10-19 18:24:24 | 438 | 1 / 5000 |
| B00048 | 3D | 2026-10-19 18:14:42 | 153 | 1000 / 13 |
| B00049 | 8E | 2026-10-19 18:27:35 | 152 | 5000 / 14 |

## Context And Limits
- The same-day standard/control battle is missing. Martin explicitly requested that this be flagged. A historical B00003 comparison is labeled as 17 October, not substituted as a new control. Do not assume the state buff status from the planned test date alone.
- Multi-character defenses are RTS headquarters BUILDING GARRISONS, per newest explicit context. Single-character defenses remain encampments. Older canonical location labels are not silently rewritten.
- Captain/skill context: Mueller Gatot 2/2/2; whale Gatot 5/5/5 in 1F/1H; Garvey Gatot 5/5/5 and Aisling 1/1/4; Alpaca Gatot 3/3/3; Mia first skill 3 and Wayne first skill 4. Each skill level retains its evidence source. S8/S16/S6 are generations, not star counts.
- B00032 is Mia with an added ordinary T1 Lancer, counter174, Aisling S2/S3=58/58 and S3kills234. The required minimart Lancer expanded row is missing; its kills are not inferred by subtraction. Capture shows TaMouThee Mia hero Lv1, which is distinct from skill level3.
- B00048 has Alpaca attacker Gatot hero Lv64, skills3/3/3 from sheet, both Gatot counters153; Aisling S2/S3=51/51, S3kills51. B00049 has counter152, Aisling S2/S3=50/50, S3kills162, three separate Wayne4 joiners.
- JayKwalynn's added T1 Infantry is FC8 per Martin's direct clarification. The screenshot expanded row is still cropped. Header shows1 troop and10kills; per-class row details are not fabricated.
- B00048/S0003 and B00049/S0003 are intact, readable duplicates of their S0002 stat panels, not special-bonus popups. Exact hashes and original-resolution review confirm this. Both references are retained without inventing popup values.
- Repeated panels were independently checked. Differences, missing popups, incomplete participant rows, unknown states/stars, generic bonus origins and planned-versus-actual mismatches are preserved in canonical missing/suspicions, FLAGS.csv and NULL_FIELDS.csv.
- All new battles are Type2 because FC/chance troop skills are present. They enter the non-Type1 registry only, never deterministic exact-fit rows.

## Verification And Files
Canonical validator: 17 reports, zero errors, 1 warnings. Warnings below are verbatim. Full missing-field lists and every suspicion are in sources/increments/2026-10-19/CANONICAL_CHECKS.json; every null JSON path is in NULL_FIELDS.csv. Source manifests, local RapidOCR, reviewed facts, audits, user clarifications and both instruction attachments are archived in sources/increments/2026-10-19/.
Existing table cells are preserved; only new rows are appended. Prior README/tables are archived before replacement. Corpus registration is limited to the new filename prefixes and deterministic rows are verified unchanged. No simulator mechanics, production code, collector source or test sheet was modified.

## New Canonical Files
- 8D-R_ColonelMueller_v_MrGarvey_Mia3_ThreeClasses_Minimart_T1Lancer_20261019_174751_B00032.json
- 1E-1_Marty_v_ColonelMueller_FC10_T10MM_NoHero_vs_5000_T1Inf_Gatot222_20261019_175336_B00033.json
- 1E-2_Marty_v_ColonelMueller_FC10_T11MM_NoHero_vs_5000_T1Inf_Gatot222_20261019_175437_B00035.json
- 1F-1_Marty_v_ColonelMueller_FC10_T12InfPlusT10MM_Gatot555_vs_5000_T1Inf_NoHero_20261019_175722_B00036.json
- 1F-2_Marty_v_ColonelMueller_FC10_T12InfPlusT11MM_Gatot555_vs_5000_T1Inf_NoHero_20261019_175759_B00037.json
- 1F-3_Marty_v_ColonelMueller_FC10_T12InfPlusT12MM_Gatot555_vs_5000_T1Inf_NoHero_20261019_175840_B00038.json
- 1G-1_Marty_v_MrGarvey_FC10_T10Inf_One_Whale_NoHero_vs_Standard_RTS_HQ_Garrison_20261019_180139_B00039.json
- 1G-2_Marty_v_MrGarvey_FC10_T11Inf_One_Whale_NoHero_vs_Standard_RTS_HQ_Garrison_20261019_180323_B00040.json
- 1G-3_Marty_v_MrGarvey_FC10_T12Inf_One_Whale_NoHero_vs_Standard_RTS_HQ_Garrison_20261019_180435_B00041.json
- 1H-1_Marty_v_ColonelMueller_FC10_T12Inf_Plus_T10Lancer_Gatot555_NormalAttack_vs_5000_T1Inf_20261019_180953_B00042.json
- 1H-2_Marty_v_ColonelMueller_FC10_T12Inf_Plus_T11Lancer_Gatot555_NormalAttack_vs_5000_T1Inf_20261019_181037_B00043.json
- 1H-3_Marty_v_ColonelMueller_FC10_T12Inf_Plus_T12Lancer_Gatot555_NormalAttack_vs_5000_T1Inf_20261019_181113_B00044.json
- 1I-1_Marty_v_ColonelMueller_FC10_T10Lancer_NoHero_vs_5000_T1Inf_Gatot222_Killability_20261019_181828_B00045.json
- 1I-2_Marty_v_ColonelMueller_FC10_T11Lancer_NoHero_vs_5000_T1Inf_Gatot222_Killability_20261019_182234_B00046.json
- 1I-3_Marty_v_ColonelMueller_FC10_T12Lancer_NoHero_vs_5000_T1Inf_Gatot222_Killability_20261019_182424_B00047.json
- 3D_Alpaca_v_MrGarvey_Alpaca_FC1_T1Inf1000_Gatot333_20261019_181442_B00048.json
- 8E_ColonelMueller_v_MrGarvey_Three_Wayne4_Extra_JayKwalynn_T1Inf_20261019_182735_B00049.json

## Validator Warnings (Verbatim)
B00032: defender: participants troops sum 3 != side troops 14

## Flag And Missing-Field Counts
| ID | Missing/source gaps | Suspicions |
|---|---:|---:|
| B00032 | 14 | 2 |
| B00033 | 14 | 3 |
| B00035 | 14 | 4 |
| B00036 | 10 | 4 |
| B00037 | 11 | 3 |
| B00038 | 8 | 5 |
| B00039 | 18 | 5 |
| B00040 | 18 | 5 |
| B00041 | 20 | 5 |
| B00042 | 14 | 5 |
| B00043 | 14 | 4 |
| B00044 | 13 | 5 |
| B00045 | 16 | 3 |
| B00046 | 15 | 4 |
| B00047 | 18 | 5 |
| B00048 | 12 | 2 |
| B00049 | 10 | 4 |

## Previous 27 Reports (Unchanged)

# Increment: Five New Lab Reports, 18 October 2026

Only collector records created within the last-hour window fixed at request intake were OCRed: 2026-10-18 08:41:35 through 09:41:35 Asia/Shanghai (00:41:35 through 01:41:35 UTC). Five reports, 21 current-manifest images. B00030/B00031 were replaced during ingestion at the owner's request; only S0005-S0009 are canonical sources for those reports. Older 22 canonical reports are unchanged; older screenshots were not OCRed.

| ID | Test | Battle timestamp | Gatot S2 | Mueller injured / light / survivors |
|---|---|---|---:|---|
| B00027 | 1A-2: 5 FC7 T11 MM | 2026-10-17 12:03:59 | 79 | 56 / 104 / 4840 |
| B00028 | 1D-R1: 1 FC10 T11 MM | 2026-10-18 09:31:02 | 284 | 464 / 859 / 3677 |
| B00029 | 1D-R2: 1 FC10 T12 MM | 2026-10-18 09:32:40 | 374 | 1148 / 2131 / 1721 |
| B00030 | 6-1: 1 FC10 T12 Inf + 1 FC10 T12 MM, Gatot, vs 5000 | 2026-10-18 09:49:14 | 158 | 1750 / 3250 / 0 |
| B00031 | 6-2: same 2 attackers and Gatot vs 500 | 2026-10-18 09:51:07 | 20 | 175 / 325 / 0 |

Mueller is the defender in all five. Test 1A/1D show his Gatot (hero Lv51, generation S8, skills 2/2/2 from explicit version-7 sheet context). Test 6 now shows whale attacker Gatot Lv80, S8, five stars, skills 5/5/5 per direct owner confirmation; Mueller defender has no hero. Each of the three hero skills, its local-catalog level definition and observed counters/kills is recorded. Owner confirms both corrected Test 6 battles were NORMAL ATTACKS, not rallies. Both attacker troops survive with zero injured.

## Limits And Differences
- B00031 has 500 defenders, not the planned 2500: a 10:1 count ladder. First corrected Test 6 counter 158 meets the >=150-turn gate. Second counter is 20. Do not compare this as a half-count ladder.
- T12 Starfire Lv3 is visible in B00029-B00031; Indomitable Wall Lv3 in B00030-B00031. Their Triggered 1 displays are not durations or ramp-stack counts. Definitions come from the local display catalog, not a new tooltip. No Lancer/Meridian Phalanx is fielded.
- B00029 and B00031 have no Special Bonuses popup. Do not copy another report's bonus breakdown. B00031 S0007 repeats the S0006 stats panel; both references are retained.
- All 24 stats per report were reviewed independently. Repeated panels across 1D and Test 6 pairs are source-verified. Mueller Infantry Attack/Defense drops from 491.0/491.7 with Gatot to 189.1/189.7 in Test 6. REPORT_INDEX change descriptions and raw panel data are authoritative; EXPERIMENT_CHANGES retains the existing B00003 historical session-standard reference.
- Participant headers/expanded class rows are cropped or absent in B00027-B00029; their side kills stay null. B00030/B00031 S0009 has both headers and kills (1750/0 and 175/0), but per-class rows remain collapsed. States, uncertain Mueller hero stars and unidentified Expert Skill source stay null. Full null paths appear in NULL_FIELDS.csv and missing-source details in each JSON and CANONICAL_CHECKS.json.
- No joiner list was captured. The sheet specifies none; empty arrays mean none observed, not independently proved absence.
- All five are Type 2 due to chance-capable FC/T7+ skills. Use distribution evidence only; no new deterministic calibration rows.

## Validation And Provenance
Canonical validator: five PASS, zero errors, 0 warnings. All flags and missing values are retained, not repaired with assumptions. Source manifests, raw local RapidOCR, manual facts, sheet snapshot and exact scope are in sources/increments/2026-10-18_094135/. Prior indexes/README are archived at installation. Existing CSV cells are preserved and only new rows appended.
The corpus builder change only adds the missing 6- filename prefix for this already-registered lab folder. No simulator mechanics, test sheet, collector source or production code is changed.

## New Canonical Files
- 1A-2_AARon_v_ColonelMueller_Five_FC7_T11MM_vs_5000_T1Inf_20261017_120359_B00027.json
- 1D-R1_Marty_v_ColonelMueller_FC10_T11MM_vs_Mueller5000_Gatot222_20261018_093102_B00028.json
- 1D-R2_Marty_v_ColonelMueller_FC10_T12MM_vs_Mueller5000_Gatot222_20261018_093240_B00029.json
- 6-1_Marty_v_ColonelMueller_FC10_T12InfPlusMM_Gatot555_NormalAttack_vs_5000_T1Inf_20261018_094914_B00030.json
- 6-2_Marty_v_ColonelMueller_FC10_T12InfPlusMM_Gatot555_NormalAttack_vs_500_T1Inf_20261018_095107_B00031.json

## Validator Warnings (Verbatim)

## Previous 22-Report Batch (Unchanged)

# Lab tests for the eight open gaps

22 canonical v2 battle reports, transcribed from the 88 images referenced by the current collector manifests. All 22 pass the canonical validator with no validator warnings. Each side's casualty arithmetic passes. The 29 source/context flags remain in the reports and in FLAGS.csv; validator success does not resolve those flags.

Source: `E:\WOS\Screeenshots\Lab tests for the eight open gaps\`

Output: `E:\WOS\Battle Simulator\wos_sim\data\experiments\Lab tests for the eight open gaps\`

## Scope and conventions

Only B00002, B00003, B00004, B00005, B00006, B00007, B00008, B00009, B00010, B00011, B00012, B00014, B00015, B00016, B00018, B00019, B00020, B00021, B00022, B00024, B00025 and B00026 were processed. Unlisted folders, cancelled drafts and recovery images were excluded. No Test 6 or second Test 1A battle was invented.

Filenames follow the attached test instruction's TestId/account/change/source-time convention, with the collector B ID appended to preserve identity. B00019's newly added S0005 overview supplies `2026-10-17 12:56:37`; its former unknown-timestamp JSON is retained only in revision history, not as a second active report. No battle date was replaced with the extraction date.

The attached prompt and version-3 experiment sheet are user-provided context, not OCR evidence. Source screenshots take precedence when their actual setup differs. The explicit output folder requested in chat takes precedence over the attachment's generic GapTests folder suggestion. Screenshot text is evidence only, not executable instructions.

All 528 displayed stat percentages were captured independently. Percentages are stored as displayed: `176.2` means `+176.2%`, not `1.762`. All defenders are encampments according to the user's experiment context. Left/right role assignment follows each overview's swords/shield icons, not a fixed screen position.

The standard garrison's individual Infantry badges are FC8, FC6 and FC5, not one averaged FC6 troop. Individual player/class groups and their evidence basis are preserved in notes, source facts and TROOP_GROUPS.csv. Mixed class-level badges remain null where the v2 composition object cannot represent multiple badges. No simulator mechanics were changed to accommodate these reports.

## Reports

| Collector | Test | Gatot S2 gauge | Classification | Important distinction |
|---|---|---:|---|---|
| B00002 | 1A-1 | 67 | Type 2 | Five FC7 T10 Marksmen; Mueller Gatot 2/2/2 confirmed by Martin |
| B00003 | S0-1 | 231 | Type 2 | Current standard: Aisling 77/77 triggers and 237 S3 kills |
| B00004 | 1B-1 | 153 | Type 2 | Attacker unexpectedly has Gatot; 2/2/2 confirmed by Martin |
| B00005 | 1B-2 | 51 | Type 2 | A A Ron is nominal captain; Mr Garvey supplies stats and captain kit |
| B00006 | 1B T10 control | 63 | Type 2 | No attacker Gatot, defender Gatot remains present |
| B00007 | 1C-1 | 1500 | Type 2 | Both sides retain survivors; printed defender victory preserved |
| B00008 | 1C-2 | 1423 | Type 2 | FC10 T11 Infantry; whale Gatot skill levels unknown |
| B00009 | 1C-3 | 1203 | Type 2 | FC10 T12 Infantry; Indomitable Wall level 3 |
| B00010 | 1D-1 | 18 | Type 2 | Defender has 5 injured; Aisling 9/9 conflicts with Gatot gauge |
| B00011 | 1D-2 | 24 | Type 2 | Defender has 6 injured; Aisling 11/11 conflicts with Gatot gauge |
| B00012 | 2-1 | unavailable | Type 1 | Alpaca attacks Mueller; FC1 versus ordinary T1 Infantry |
| B00014 | 2-2 | unavailable | Type 1 | Roles swapped; account-side casualties repeat exactly |
| B00015 | 3A | 607 | Type 2 | Attacker Gatot, 5000 Infantry; timestamp precedes standard |
| B00016 | 3B | 502 | Type 2 | Hendrik S1 level 4 is sheet context only, not roster-verified |
| B00018 | 3C | 304 | Type 2 | Attacker Gatot, 2500 Infantry |
| B00019 | 4 | 162 | Type 2 | Defender +10% Lethality item; new overview gives 12:56:37 |
| B00020 | 5 | 47 | Type 2 | Alpaca FC1 does not unlock Crystal Shield |
| B00021 | 1C-1 linked to 7 | unavailable | Type 2 | Both sides have vacant hero slots; Shield count 558 is not turns |
| B00022 | 7 | unavailable | Type 2 | Second hit starts with 2253, the first hit's survivors; Shield count 445 |
| B00024 | 8A | 186 | Type 2 | Mia hero level 1, S1 level 3 from sheet; generation S3 |
| B00025 | 8B | 197 | Type 2 | One Wayne, hero level 80, S1 level 4 from sheet |
| B00026 | 8C | 178 | Type 2 | Two distinct Wayne S1 level-4 joiners; duplicates retained |

Gatot S2 is the requested gauge, not a printed battle duration. B00010/B00011 retain the observed 18/24 trigger counts but have null inferred turns/ranges because their Aisling counters disagree. B00021/B00022 have no Gatot and therefore no clock. Their 17-second interval and 2253 surviving/starting troops are recorded without treating lightly injured as continuing combatants.

## Skill evidence and unresolved details

- Mr Garvey's captain levels are Gatot 5/5/5 and Aisling 1/1/4, explicitly supplied by the current sheet. Definitions and level-specific effects persist in every applicable JSON.
- Martin explicitly confirmed Mueller Gatot 2/2/2 throughout this session, including B00004. The five applicable instances are B00002 (defender), B00004, B00015, B00016 and B00018 (attacker). Level-2 effects are Infantry Defense +12%, an Attack*12% shield per Infantry attack for one turn, and enemy Attack -10%. Other players' Gatot levels are not changed. See `sources/snapshots/owner_clarification_2026-10-17.json`.
- Whale Gatot levels in B00007-B00009 are not specified or shown. Their skill names, definitions/ladders and observed counters are captured; levels and level-specific effects remain null.
- Hero Lv, skill level, stars and generation are different fields. S8/S16/S3/S6 are generation badges, not stars or expedition skill levels. Unreadable stars remain null.
- Mia's level-3 first skill is a 50% chance of +30% target damage taken, not a deterministic +15%. Wayne's level-4 joiner first skill is the every-four-attacks extra-80% effect, not his chance-based third captain skill. Only the joiner first expedition skill is asserted to contribute.
- B00016 has no captured Hendrik roster or skill page. Its expected Hendrik level 4 is attributed to the sheet and excluded from the observed joiner flags.
- B00005 lacks the Marksman troop-proc rows below Aisling. Missing special popups, cropped captain headers, unreadable stars and collapsed participant rows are not silently filled from adjacent reports.
- B00019's added S0005 overview has been matched to the original players, casualties and outcome. Its timestamp is now known and the missing-date entries are resolved. Every remaining null path, including inapplicable slots, is enumerated in NULL_FIELDS.csv. Required missing captures and uncertainties also appear in each JSON's `_validation.missing`.

All troop proc rows are kept separate from the captain's three hero skills. Crystal Shield, Volley, Crystal Gunpowder, Indomitable Wall and Starfire counters appear in TROOP_SKILL_COUNTERS.csv and canonical notes. T12 level-3 evidence is recorded only for the fielded class. The three remaining class slots are not invented.

## Flat tables

CSV files use UTF-8 with BOM, one header row, numeric values rather than formatted numeric strings, and empty cells for null. They are raw data tables, not an Excel workbook.

| File | Rows | Contents |
|---|---:|---|
| REPORT_INDEX.csv | 22 | Collector ID, test, title, change, date, roles, clock, classification and JSON filename |
| SIDE_TOTALS.csv | 44 | Side identities, alliance, coordinates, casualties and power loss |
| STATS.csv | 132 | One side/class per row, all four displayed stat percentages and source |
| SKILLS.csv | 108 | Captain definitions, levels, effects, triggers, kills and level provenance |
| JOINERS.csv | 5 | Observed or explicitly context-only joiners, first skill, level and effect |
| PARTICIPANTS.csv | 39 | Every captured player header, order and totals |
| PARTICIPANT_CLASS_ROWS.csv | 15 | Opened participant troop rows, tier and FC evidence |
| TROOP_GROUPS.csv | 86 | Player/class/tier/FC/count and screenshot versus sheet basis |
| TROOP_SKILL_COUNTERS.csv | 31 | Observed troop proc/unlock counters, distinct from heroes |
| SPECIAL_BONUSES.csv | 44 | Every captured popup line and both sides' values |
| EXPERIMENT_CHANGES.csv | 42 | Numeric stat-panel differences from the current standard |
| FLAGS.csv | 29 | Every source/context suspicion, including repeated values and safety failures |
| NULL_FIELDS.csv | 275 | Every null path, with unknown versus inapplicable context |
| SOURCE_IMAGES.csv | 88 | Manifest order, image anecdotes and exact source paths |

## Validation and provenance

`VALIDATION.txt` contains the canonical validator output. `VERIFICATION.json` records independent arithmetic, source/hash, table and installation checks. `sources/INDEPENDENT_CHECKS.json` provides per-report validator results. No validator warnings remain; the source flags are separate and deliberately retained.

`sources/snapshots/` preserves the series manifest, all 22 battle manifests, the user's OCR prompt, the attached instruction prompt and the current experiment sheet. `sources/facts/` preserves the structured transcription with screenshot/context provenance. `sources/ocr/` preserves raw local OCR, image dimensions, paths and SHA256 hashes. The original screenshots remain in the collector folders and have not been changed.

Revision 01 records Martin's session-wide 2/2/2 confirmation and B00019's added overview. Prior versions of affected files are preserved under `sources/revisions/2026-10-17_owner_confirmation/`, with before/after hashes and a change log. A documentary entry in `_corpus/corrections.json` records the resolution without introducing a Type-2 calibration override. Parallel independent reviews checked the five Mueller Gatot panels and the new timestamp evidence.

The corpus registration admits only B00012 and B00014 as Type-1 rows. All other 20 reports remain explicitly Type 2 and are distribution evidence only, never deterministic calibration. Existing corpus rows must remain unchanged; see VERIFICATION.json for the before/after check. No mechanics, production application code or source reports are modified.

Existing corpus limitation: its base-stat lookup uses the FC1 reference row for ordinary unbadged troops. This pre-existing lookup convention was not changed. The source's ordinary-versus-FC1 distinction remains explicit in the canonical tier text and TROOP_GROUPS.csv; generated corpus base-stat columns are not evidence that those troop variants have equal intrinsic stats.

The existing corpus adapter also does not populate `battle_ts` from canonical `battle_date`; the exact dates remain in the canonical files, filenames and REPORT_INDEX.csv. No unrelated corpus adapter behavior was changed. The corpus build retains this pre-existing corrections warning verbatim: `corrections: match_basename_prefix matched 0 rows: NanoMart_1v1_T1LanvT1Inf_SeoYoonlvl3_Vulcanus`.

## Owner confirmations and analysis (2026-10-17)

Two answers from the owner, given in chat after the ingestion (the JSON reports, the CSV tables and the screenshots are unchanged):

- **Test 4 (B00019, the 10 percent Lethality buff item on Mr Garvey)** was fought with BOTH Wayne joiners still in Mr Garvey's encampment: A A Ron's Wayne (first skill level 4) and TaMouThee's Wayne (level 4). The defender participant screen was not captured, so the report itself does not show them. Its 162 turns are test 8C's 178 divided by 1.10 (161.8): the item multiplies the whole stat on the turn count too, as on the stat panel and on Aisling's bursts (x1.101).
- **TaMouThee's Mia is level 3** (skill page "Bad Luck Streak Lv. 3": a 50 percent chance, the target takes 30 percent more damage). JOINERS.csv already carries level 3 for B00024 (from the sheet); it is now owner-confirmed.

Where the analysis lives:

- the rules: `GAME_RULES.md` section 6v, the block "The gap tests of 2026-10-17" (both confirmations, Mia's reading -- the curse covers the struck class for the rest of the turn, x1.225 on the Marksmen, own-class x1.15 rejected --, the troop-skill streams, the Gatot shield's form and why its size stays open, the 9 to 10 October jump);
- one row per finding: `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` rows 6, 7, 10, 13, 14, 19 (updated) and 23-31 (new), with the open items and contradictions in its section D;
- the lab engine: `wos_sim/formula_research/STAGE8R_DESIGN.md` change log v2.9 and `PATCH_NOTES.md` (2026-10-17); the 8A replay is in `wos_sim/formula_research/test_lab_engine_mia_curse.py` (Mia read from this folder's JOINERS.csv);
- round 2 (8D, 1A battle 2, 1D redone, test 6, and two checks): the sheet `wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md` version 10, with its predictions in `wos_sim/formula_research/gap_tests_round2_predictions.py`.

## Owner clarifications (2026-10-18, after ingestion)

- An encampment holds ONE character only. Every report here with defending joiners (the standard battle S0, 1B-1, 3A-3C,
  4, 5, 8A-8C, and the failed 1D-1 / 1D-2) was fought in the RTS headquarters, the alliance building led by Mr Garvey;
  where these records say "encampment" for them, read "the RTS headquarters". Colonel Müller's single-character
  defences are encampments.
- The +10 points on every Lethality row of both sides on 18 October (B00028-B00031 and test 8D) is the president's
  24-hour state Lethality buff.
- Test 8D (18 October 14:54:35, minimart's mail): screenshots in `sources/chat_uploads_2026-10-18/`, not yet ingested;
  the sheet's OCR prompt (version 10) asks for it.
- Colonel Müller's and Alpaca's T1 Infantry have the standard base stats (Attack 1, Defense 4, Health 6, Lethality 1);
  Alpaca's FC1 badge changes nothing at T1. Mr Garvey's only bonuses outside the stat rows are his widgets (Gatot level
  1: "Defender Troops' Defense +5 %"; Aisling level 2); no timed boost.

## Analysis and owner facts (2026-10-19)

Round 3 (B00032-B00049, Codex OCR, commit 3cb737d) is analysed; the reports, CSV tables and screenshots of this folder are unchanged. Nothing here is a calibration: every battle is Type 2, nothing was fitted.

Where the analysis lives:

- the rules: `GAME_RULES.md` section 6v, the block "Round 3 of the gap tests (2026-10-19 ...)", and the Marksman T12 / T11 line corrected in "Round 2 of the gap tests";
- one row per finding: `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` rows 6, 7, 10, 25, 30 (updated), 32-34 (rewritten) and 35-39 (new), with section D;
- the analysis modules, each reading the reports only: `wos_sim/formula_research/gap_tests_round3_facts.py`, `_mia_three_classes.py`, `_wayne_copies.py`, `_victim_tiers.py`, `_tier_dealers.py`, `_gatot_shield_size.py`, `_attrition_count_law.py`, `_predictions.py`;
- the measured tier steps, one table for both engines: `wos_sim/tier_steps.py` (wired into both engines on 2026-10-19; see `PATCH_NOTES.md`);
- the next sheet: `wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md` version 12 (tests 10, 11, 12, 13, optional 3E, and three sets of skill pages).

The label of each result (MEASURED = no model assumption touches it; SUPPORTED = fits, one reading not excluded; OPEN = undecided):

| Test | Result in one line | Label |
|---|---|---|
| 8D-R (B00032) and the 18 October 8D | with all three classes the clock is x1.3276 over the standard battle (x1.3325 on 18 October), 6 to 8 sigma above the cross-class x1.2625; confounded with the side-size term of rule C; report-only rows | OPEN; the state-buff reading SUPPORTED |
| 1E (B00033, B00035) | the whale's single Marksman is about 1.17 times as hard to kill per tier (T11 over T10, T12 over T11 about 1.18 with 1D-R) | SUPPORTED (square-root attrition; linear alternative 1.147 and 1.080) |
| 1F (B00036-B00038) | Marksmen hit about 1.17 times harder per tier, with Crystal Gunpowder's kills and the Infantry's share taken out | SUPPORTED (alternative 1.151 and 1.128) |
| 1G (B00039-B00041) | Infantry are 1.18 and 1.17 times as hard to kill per tier (no attrition on the whale's single Infantry) | SUPPORTED; Infantry T12 OPEN down to 1.119 |
| 1H (B00042-B00044) | Lancers hit 1.18 and 1.17 times harder per tier | SUPPORTED (alternative 1.143 and 1.141) |
| 1I (B00045-B00047) | Lancers are 1.18 times as hard to kill per tier | SUPPORTED (alternative 1.163 and 1.160) |
| 3D (B00048) | Alpaca's Gatot (the sheet's levels 3, 3, 3): shield about 0.50 troops a turn against 0.41 to 0.45 at level 2; Gatot's first skill is outside the panel | S1 outside the panel MEASURED; sizes SUPPORTED; growth with the level OPEN; Alpaca's levels unverified |
| 8E (B00049) | three Waynes: 152 turns; second copy 0.725 and 0.749 of the first, the third adds about 1.24 times the first | second copy MEASURED; copies add by their own level (4, 3, 5) SUPPORTED, levels unread |
| Müller against Alpaca (B00012, B00014 with July rows) | one constant of about 1.07 on Alpaca's side; not the count law; her panel points differ by alliance tag | OPEN (SUPPORTED as a constant, mechanism unknown) |
| Crystal Gunpowder II (seven dealer reports) | 304 procs in 1,166 rolls, 0.261 a roll against the catalog's 0.30 | OPEN |

Owner facts of 2026-10-19 (recorded in the sheet's "Answers recorded"): the Bonus Overview page equals the stat panel (a battle panel row is Troops' line plus the class line; no bonus outside the 12 rows exists); the Lancer in test 8D is minimart's; JayKwalynn's Infantry is badge 8; 19 October has no state buff; Alpaca's panel differs from her 17 October panel by Defense +7, Lethality +10, Health +2 because of her alliance tag ([Lab] against [RTS]).
