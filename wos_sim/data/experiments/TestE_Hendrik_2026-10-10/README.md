# Test E: the Hendrik pair (2026-10-10)

3 canonical v2 JSON battle reports (E01-E03) from PNG screens of 10 October 2026, 11:32:51-11:48:19. Every report is a defender victory and a **declared Type 2 record**, like the M-series: the defender's Fire-Crystal T1 Infantry carry chance procs, but the defender takes no damage (0 losses, 0 injured, 13 survivors), so the Gatot clock and the Aisling burst are deterministic. Source order is the order fought: E01 11:32:51, E02 11:46:11, E03 11:48:19.

## Purpose and result

**Test E: the divisor vs signed reading of an enemy Defense cut on an attacker with no hero Defense pile.** The same Mr Garvey instrument as Gwen_Joiners_2026-10-09 and More_Joiner_Tests_2026-10-09, but the attacker ([Lab]Colonel Müller, 5,000 ordinary T1 Infantry) has NO hero (Infantry Hero: Vacant; the More_Joiner_Tests M05 state: Infantry Defense +189.7 %, no Golden Guard row, no Gatot shield). The defender's captains are Gatot 5/5/5 and Aisling 1/1/4; the one intervention is [RTS]A A Ron's Hendrik Skill 1 level 4 ("Worm's Ravage": all enemy troops' Defense -20 %). Readings under test (GAME_RULES section 6v): divisor x1.20, signed x1.25, whole-panel x1.07.

**Result.** E03 / E02 = 249 / 207 = 1.2029 on the clock (Gatot S2 triggers), and 83 / 69 = 1.2029 on Aisling S3 kills per firing ((236 / 69) / (236 / 83) = 3.420 / 2.843); the S3 kills row reads 236 in all three battles. This folder records the observations; the reading drawn from them is in GAME_RULES section 6v.

## Controls and provenance

Owner statements carried into the records (the captured screens print no skill levels): attacker Colonel Müller = 5,000 ordinary T1 Infantry with NO hero (the M05 state); defender captain Gatot S1/S2/S3 = 5/5/5 and Aisling S1/S2/S3 = 1/1/4 exactly as in M05; no hero or hero gear changed since 9 October; Mr Garvey's chief gear and charms were upgraded between 9 and 10 October (Marksman Lethality 525.4 -> 578.6, Marksman Health 442.4 -> 495.6). **E02 is therefore this series' own baseline; never compare E01-E03 with M04 / M05 without that note.**

Mr Garvey is the LEFT/BLUE defender and Colonel Müller the RIGHT/RED attacker. All three reports have the Battle Overview, the troop comparison with the 24 Stat Bonuses percentages and the Skill Details screen; E01 also has the Defender participants list. **The E02 and E03 participants screens were not captured**: their troop counts and FC mix are the owner's statement (Mr Garvey 1 FC8 T1 Infantry, [RTS]A A Ron 1 FC6, [RTS]TaMouThee 1 FC5 (written "Timothee" in the owner's message), [RTS]minimart 10 ordinary T5 Marksmen), and their per-participant kills are null. The Notes on Special Bonuses popup was not captured in any of the three.

## Comparison

| Report | Time | Joiner test | Defender Infantry (FC) | Gatot S2 (clock) | Crystal Shield triggers | Crystal Shield / S2 | Aisling S2/S3 | Aisling S3 kills | S3 kills per firing | Defender troops |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| E01 | 11:32:51 | 1x Level 4 Hendrik (A A Ron) | FC8 + 2 x FC6 | 207 | 85 | 0.411 | 69 | 236 | 3.420 | 13 |
| E02 | 11:46:11 | No joiners (baseline) | FC8 / FC6 / FC5 | 249 | 101 | 0.406 | 83 | 236 | 2.843 | 13 |
| E03 | 11:48:19 | 1x Level 4 Hendrik (A A Ron) | FC8 / FC6 / FC5 | 207 | 78 | 0.377 | 69 | 236 | 3.420 | 13 |

- Hendrik against the pair's own baseline: E03 clock x1.2029 (249 / 207), burst per firing x1.2029 (83 / 69). E01 reads the same 207 / 69 / 236 as E03 although its Infantry mix differs.
- E02 against the 9 October M05 (same attacker state and captain kits, defender before the upgrade): clock 378 / 249 = 1.518; S3 kills per firing 2.843 against 1.500 (x1.896).
- Gatot S2 is an inferred attack-cycle gauge, not a printed duration. Aisling S2/S3 triggers = floor(S2 / 3) in all three. Printed kill dashes are stored as zero; absent counters stay null.

## Captain skills repeated in each JSON

| Side | Hero | Skill | Level | Effect |
|---|---|---|---:|---|
| Attacker | none | Infantry Hero: Vacant, Marksman Hero: Vacant | | no attacker hero or skills recorded (`lead_heroes` null, `hero_skills` empty) |
| Defender | Gatot | Golden Guard | 5 | Infantry Defense +30% |
| Defender | Gatot | King's Bestowal | 5 | Shield Attack x30% on every Infantry attack, one turn |
| Defender | Gatot | Royal Legion | 5 | Enemy Attack -25% |
| Defender | troop skill | Crystal Shield II (fourth Skill Details row under the Gatot card) | FC5+ | triggers 85 / 101 / 78; NOT a Gatot hero skill, see below |
| Defender | Aisling | Songs of the Ancestors | 1 | All-troop damage dealt +4% |
| Defender | Aisling | Rock Storm | 1 | Marksmen +30% extra damage every three turns; enemy damage -6% for one turn |
| Defender | Aisling | Forest Fury | 4 | Marksman attacks +32% extra damage to all enemies every three turns |

Skill levels are the owner's statement (as in M05); the effect texts are the catalog texts the M-series used for those levels. Defender Gatot and Aisling are hero level 80 (read on the E01 screen, carried to E02 / E03 where the portrait text is too small); no star count is recorded.

## Joiner ownership and definitions

- E01: [RTS]A A Ron: Hendrik S1 L4 (2 FC6 T1 Infantry); [RTS]minimart: no joiner hero. [RTS]TaMouThee is not a participant.
- E02: no hero-bearing joiners ([RTS]A A Ron, [RTS]TaMouThee, [RTS]minimart all without a joiner hero).
- E03: [RTS]A A Ron: Hendrik S1 L4 (1 FC6 T1 Infantry); [RTS]TaMouThee and [RTS]minimart without a joiner hero.

| Hero | S1 level | Skill | Effect at that level |
|---|---:|---|---|
| Hendrik | 4 | Worm's Ravage | Reduces all enemy troops' Defense by 20%. |

The level is the owner's statement. Hendrik's joiner counters are not shown anywhere and stay null.

## Important differences and gaps

- **E01 is not a joiner-only variant of E02 / E03.** A A Ron holds two FC6 Infantry and [RTS]TaMouThee is absent, so the Infantry mix is FC8 + 2 x FC6 against FC8 + FC6 + FC5 (13 troops in all three, identical 24 percentages). E02 / E03 form the clean pair.
- **The defender panel is the post-upgrade one.** Against M05 four cells differ: Marksman Lethality 525.4 -> 578.6 and Marksman Health 442.4 -> 495.6 (the owner's statement) and, not covered by it, Infantry Defense 1186.2 -> 1187.2 and Lancer Defense 547.9 -> 550.4. The attacker panel equals M05's. All other defender cells equal M05's. The Notes on Special Bonuses popup is missing, so no special is itemised.
- **The fourth row under the Gatot card is the Infantry troop skill Crystal Shield II, as the 9 October records carry it (aligned 2026-10-10 after ingestion: removed from hero_skills, kept in the notes and CSVs).** Under Gatot the Skill Details list shows a fourth, red/orange-framed icon row (E01 85, E02 101, E03 78 triggers, kills dash). The More_Joiner_Tests screens show the same row with the same icon (`More_Joiner_Tests_2026-10-09/sources/report_05.png`: Gatot 1 / 378 / 1 / 144), and those records carry it as the Infantry troop skill **Crystal Shield** (notes, SKILLS.csv, REPORT_INDEX.csv; M01-M11 = 354 / 296 / 330 / 394 / 144 / 276 / 269 / 293 / 330 / 251 / 266; the inherited Gwen Battle 1 tooltip reads "37.5% chance of offsetting 36 damage"), explicitly "NOT Gatot Skill 4". Its ratio to Gatot S2 is 0.411 / 0.406 / 0.377 here and 0.350-0.399 across M01-M11 (per report: M01 0.396, M02 0.350, M03 0.397, M04 0.384, M05 0.381, M06 0.393, M07 0.386, M08 0.382, M09 0.383, M10 0.369, M11 0.399). The E records keep it unnamed (name null, status uncertain, slot "Skill Details row 4") and do not assert the identification.
- **Duplicate values (flagged, each read from its own screen).** E01 and E03 read the same 207 / 69 / 69 / 236 although their fourth-row counters (85 against 78), sizes (502-532 px against 220-230 px) and participants differ; S3 kills are 236 in all three although the clocks differ (207 / 249 / 207).
- **E02 overview profile pictures** of both players differ from E01 / E03 and from the 9 October screens (names, coordinates, counts and casualties are identical). Cosmetic for the schema; flagged for completeness.
- **Resolution.** The E02 / E03 screens are about 220-230 px wide. Every number was read at 4x-8x upscale, where each digit is legible, and cross-checked (Aisling counters = floor(S2 / 3); all 24 percentages equal E01's high-resolution read), so `ocr_confidence` is "high" for all three. What is NOT legible at that size: the FC badge digit on the Infantry icon (readable only in E01, where it reads 6) and the hero portrait text and badges.
- State numbers, star counts, the stats-source selector, skill tooltips, the attacker participant card (so `attacker.kills` is null) and the defender's kill total for E02 / E03 are not in the captured screens and are flagged missing in each JSON, not guessed.

**All 3 are Type 2** (declared, as in the M-series), because the defender's FC Infantry carry the chance-based Crystal Shield; they are single observed trials of a stochastic setup, not deterministic exact-fit calibration targets. Registered in `wos_sim/data/experiments/_corpus/build_corpus.py` as a declared Type-2 record folder (prefix `E`): the builder lists E01-E03 under `non_type1_records` and adds no Type-1 row. No engine behavior or fitted formula is changed.

## Files

- The 3 Exx JSON files are the canonical individual battle reports (schema v2; structure copied from M02 / M04 / M05).
- REPORT_INDEX.csv summarizes the intervention, ownership / levels, every captain counter, kill allocations and exceptions.
- SKILLS.csv lists the captain and joiner definitions / levels, with the unnamed fourth Gatot row as its own row type.
- JOINERS.csv gives one row per reinforcing player per report, including no-hero participants.
- STATS.csv contains all 72 displayed percentages (3 reports x 2 sides x 3 classes x 4 stats).
- PARTICIPANTS.csv and TROOP_GROUPS.csv preserve player contributions, troop classes, tiers and the FC groups (owner statement where the participants screen is missing).
- sources/ holds copies of the ten screenshots, named by battle and screen (original file names and SHA-256 below).

| Battle | Screen | Copy | Original name | SHA-256 |
|---|---|---|---|---|
| E01 | Battle Overview | `sources/E01_1_overview.png` | 1.png | `cc85873f8dfb4c1da39886255cb2b6bc1a1b15e11eac24d47e44de58bbadc121` |
| E01 | troop comparison + Stat Bonuses | `sources/E01_2_troops_stat_bonuses.png` | 2.png | `30de96af7df150120b9e212a4fbbde97d966519ff04f5473fc8e26c12a42813c` |
| E01 | Skill Details | `sources/E01_3_skill_details.png` | 3.png | `85c9570ab453109b77516efd39ab510c33a1d193d6253e39b18d3e04f070f9ba` |
| E01 | Defender participants | `sources/E01_4_defender_participants.png` | 4.png | `9465907ea96302abb38cc280fd3b3f6c0e144cdbce39b7d93ce5ee45710f9997` |
| E02 | Battle Overview | `sources/E02_1_overview.png` | 5.png | `b7fea1030cd742f1c68416ac20d3d9b434cd321106a597db91d92c1effdde02a` |
| E02 | troop comparison + Stat Bonuses | `sources/E02_2_troops_stat_bonuses.png` | 6.png | `50f5d308f5a8a0bbb9051d8a458698649d1ac4d46e1729aecd86d9e91bbfde8d` |
| E02 | Skill Details | `sources/E02_3_skill_details.png` | 7.png | `919469106a50e91e828fe431f7b501ca70601f33ae4b3a05999c82b2d2df499a` |
| E03 | Battle Overview | `sources/E03_1_overview.png` | 8.png | `4238624ac86c1c683062474c9e5dbfaf9ed39769f849425fdbf23f74f26a9fee` |
| E03 | troop comparison + Stat Bonuses | `sources/E03_2_troops_stat_bonuses.png` | 9.png | `9fd5cf2ac4b52dae5aeb83e2106b8e211cf2e6a6fe9833e25be48f86477d3430` |
| E03 | Skill Details | `sources/E03_3_skill_details.png` | 10.png | `288590eabc0fe108ef2f991fe7c049de2338348364179bbde238e25ee06415b6` |
