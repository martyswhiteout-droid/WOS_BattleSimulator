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
- round 2 (8A again, 8D to 8G, test 9, 1A battle 2, 1D and test 5 redone, test 6): the sheet `wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md` version 5, with its predictions in `wos_sim/formula_research/gap_tests_round2_predictions.py`.
