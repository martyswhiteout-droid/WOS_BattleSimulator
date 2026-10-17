# TYPE1_CORPUS — canonical Type-1 deterministic battle-report corpus

Generated: 2026-10-17T13:57:53

**Total rows: 304**

## Coverage

### By folder

| folder | rows |
|---|---|
| NanoMart | 70 |
| Lab Rat | 50 |
| MuellerAlpaca | 32 |
| FarSeerGatot_v3 | 18 |
| MuellerAlpaca_Gatot_2v2 | 16 |
| MuellerAlpaca_Gatot_v4 | 15 |
| ENIF | 12 |
| Lethality_Attack_Joiners_2026-10-07 | 12 |
| Health_Eleanora_Patrick_2026-10-01 | 11 |
| ArmyScale_FullPanel_2026-07 | 10 |
| Norah_Ahmose_2026-09-29 | 10 |
| PvPLadder_v9_2026-07-04 | 10 |
| MuellerAlpaca_Gatot_v5 | 9 |
| Meuller_Alpaca_v5_8_Battle | 8 |
| Vulcanus_TrueStrike_2026-10-01 | 6 |
| Gwen_TargetDT_2026-10-08 | 5 |
| AlpacaGatot_FC1_T6_LanMM | 4 |
| Ahmose_ViperFormation_2026-10-02 | 3 |
| Lab tests for the eight open gaps | 2 |
| legacy | 1 |

### By determinism class

| determinism | rows |
|---|---|
| clean | 185 |
| vulcanus_deterministic | 101 |
| gordon_deterministic | 17 |
| legacy_unverified | 1 |

### Matchup coverage (winner class -> loser class)

| winner class | loser class | rows |
|---|---|---|
| Infantry | Infantry | 208 |
| Infantry | Marksman | 29 |
| Infantry | Lancer | 29 |
| Marksman | Infantry | 14 |
| Lancer | Marksman | 7 |
| Lancer | Lancer | 6 |
| Lancer | Infantry | 5 |
| Marksman | Marksman | 4 |
| Marksman | Lancer | 1 |

### Same-class Infantry mirrors (winner tier -> loser tier)

| winner T | loser T | rows |
|---|---|---|
| T1 | T1 | 98 |
| T1 | T10 | 1 |
| T1 | T2 | 1 |
| T1 | T3 | 1 |
| T1 | T4 | 1 |
| T1 | T5 | 1 |
| T1 | T6 | 1 |
| T1 | T7 | 2 |
| T1 | T8 | 1 |
| T1 | T9 | 1 |
| T10 | T7 | 10 |
| T10 | T9 | 11 |
| T2 | T1 | 3 |
| T2 | T2 | 1 |
| T3 | T1 | 9 |
| T3 | T2 | 1 |
| T3 | T3 | 1 |
| T4 | T1 | 2 |
| T4 | T2 | 1 |
| T5 | T1 | 2 |
| T5 | T2 | 1 |
| T6 | T1 | 19 |
| T6 | T2 | 2 |
| T6 | T6 | 17 |
| T7 | T1 | 20 |

### By row kind

| row kind | rows | scored by |
|---|---|---|
| absolute (no `row_kind` key) | 294 | the lab gate's REPRODUCED definition (`wos_sim/lab_gate.py`) |
| relative_only | 10 | the R5 acceptance script (STAGE8R_DESIGN.md v2.1 R5(a)); the lab gate lists them as RELATIVE ONLY |

## Relative-only rows (Stage 8R R4b)

Rule: ONE strength constant for the three ladders v9 / v9b / v9c together (they share accounts and rungs), solved from the 10k v 10k rung, which is tagged SOURCE (non-evidence). Every other 50/50 rung is evidence: its casualties per class and its Bradley S3 window [4p, 4p+3]. No fitted constant is stored in the corpus.

| id | ladders | evidence role | Bradley S3 | turns window | attacker survivors |
|---|---|---|---|---|---|
| v9_10000v10000_T10Inf+T6MMvT7Inf+T6MM_Bradley_20260704_194827 | v9, v9b | SOURCE (non-evidence): the one strength constant is solved from this rung | 4 | [16, 19] | 9034 |
| v9_4000v3000_T10Inf+T6MMvT7Inf+T6MM_Bradley_20260704_194608 | v9 | evidence | 3 | [12, 15] | 3756 |
| v9_6000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley_20260704_194720 | v9, v9c | evidence (run 3x, identical) | 4 | [16, 19] | 5421 |
| v9b_10000v16000_T10Inf+T6MMvT7Inf+T6MM_Bradley | v9b | evidence | 6 | [24, 27] | 8165 |
| v9b_10000v3000_T10Inf+T6MMvT7Inf+T6MM_Bradley | v9b | evidence | 2 | [8, 11] | 9831 |
| v9b_10000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley | v9b, v9c | evidence | 3 | [12, 15] | 9553 |
| v9c_16000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley | v9c | evidence | 2 | [8, 11] | 15657 |
| v9c_20000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley | v9c | evidence | 2 | [8, 11] | 19662 |
| v9c_3000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley | v9c | evidence | 7 | [28, 31] | 2225 |
| v9c_7500v6000_T10Inf+T6Lan+T6MMvT7Inf+T6MM_HeroNotRecorded | v9c | outside the rule: the attacker is 40/20/40 with 1,500 T6 Lancers, a stack whose strength the 10k v 10k source rung does not fix; whether R5 scores it is the owner's decision | None | None | 7015 |

## Superseded legacy rows (Stage 8R R4b)

`legacy_unverified` was a FORMAT tag (pre-v2 summary file), never a verdict. These legacy rows are no longer built; the v2 re-ingestion replaces each:

| legacy row (retired) | v2 row |
|---|---|
| exp1_mirror_20k | exp1_20000v20000_T1InfvT1Inf_NoHero_Encampment_20260708_214341 |
| exp2_mirror_2k | exp2_2000v2000_T1InfvT1Inf_NoHero_Encampment_20260708_215211 |
| exp3a_lancer | exp3a_10000v10000_T6LanvT6MM_NoSkills |
| exp4_inf_vs_lancer | exp4_10000v10000_T6InfvT6Lan_HeroesNoSkill |
| exp4b_inf_vs_lancer_mueller_updated | exp4b_10000v10000_T6InfvT6Lan_NoHeroSkillProcs |
| exp4c_inf_vs_lancer_gordon | exp4c_10000v10000_T6InfvT6Lan_GordonS2L2 |
| exp5_inf_vs_marksman | exp5_10000v10000_T6InfvT6MM_NoSkills |

## Provenance of re-ingested rows

- **exp1_20000v20000_T1InfvT1Inf_NoHero_Encampment_20260708_214341**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/exp1_mirror_20k.json, a pre-v2 summary file that the corpus tagged legacy_unverified (a FORMAT tag, not a verdict). Captured: winner and casualties confirmed by Martin 2026-07-08; the full Stat Bonuses panel captured 2026-07-09 (missing before). Re-verified 2026-07-25 against Martin's screenshot: timestamp, both players and coordinates, troops, losses / injured / lightly injured / survivors, the full Stat Bonuses panel and the formation icon row (one Infantry stack per side, 'Lv 1.0'); no heroes (Martin-confirmed; no Skill Details panel). No screenshot of this battle is stored in the repo.
- **exp2_2000v2000_T1InfvT1Inf_NoHero_Encampment_20260708_215211**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/exp2_mirror_2k.json, a pre-v2 summary file that the corpus tagged legacy_unverified (a FORMAT tag, not a verdict). Captured: winner and casualties confirmed by Martin 2026-07-08; the full Stat Bonuses panel captured 2026-07-09 (only Infantry Attack was captured before). Re-verified 2026-07-25 against Martin's screenshot: timestamp, both players and coordinates, troops, losses / injured / lightly injured / survivors, the full Stat Bonuses panel and the formation icon row (one Infantry stack per side, 'Lv 1.0'); no heroes (Martin-confirmed; no Skill Details panel). No screenshot of this battle is stored in the repo.
- **exp3a_10000v10000_T6LanvT6MM_NoSkills**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/exp3a_lancer.json, a pre-v2 summary file that the corpus tagged legacy_unverified (a FORMAT tag). Captured: panels 2026-07-09 from attachment 2; winner and attacker survivors per Martin; class per side confirmed by Martin 2026-07-25 (Lancer = winning attacker, Marksman = losing defender). Not re-verified: casualty split, names, coordinates, timestamp (none recorded). No screenshot of this battle is stored in the repo.
- **exp4_10000v10000_T6InfvT6Lan_HeroesNoSkill**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/exp4_inf_vs_lancer.json, a pre-v2 summary file that the corpus tagged legacy_unverified (a FORMAT tag). Captured: winner and attacker casualties confirmed by Martin 2026-07-09; full Stat Bonuses panel captured 2026-07-09 (only Infantry Attack was noted before). Not re-verified since; names, coordinates, timestamp and the defender's casualty split were never recorded. No screenshot of this battle is stored in the repo.
- **exp4b_10000v10000_T6InfvT6Lan_NoHeroSkillProcs**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/exp4b_inf_vs_lancer_mueller_updated.json, a pre-v2 summary file that the corpus tagged legacy_unverified (a FORMAT tag). Captured from Martin's screenshot 2026-07-09 (attachment 1, exp4b): casualties both sides and the full Stat Bonuses panel. Not re-verified since. No screenshot of this battle is stored in the repo.
- **exp4c_10000v10000_T6InfvT6Lan_GordonS2L2**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/exp4c_inf_vs_lancer_gordon.json, a pre-v2 summary file that the corpus tagged legacy_unverified (a FORMAT tag). Captured from Martin's screenshot 2026-07-09 (attachment 2, exp4c): casualties both sides, the full Stat Bonuses panel, Gordon Skill 2 level 2 and the Skill 2 / Skill 3 trigger counters (31 / 23). Not re-verified since. No screenshot of this battle is stored in the repo.
- **exp5_10000v10000_T6InfvT6MM_NoSkills**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/exp5_inf_vs_marksman.json, a pre-v2 summary file that the corpus tagged legacy_unverified (a FORMAT tag). Captured: winner and attacker casualties confirmed by Martin 2026-07-09; full Stat Bonuses panel captured 2026-07-09. Not re-verified since; names, coordinates, timestamp and the defender's casualty split were never recorded. No screenshot of this battle is stored in the repo.
- **exp7_20000v20000_T1InfvT1Inf_NoHero_AllianceGarrison_20260708_232715**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/exp7_alliance_garrison_mirror_20k.json, a pre-v2 summary file (not a corpus row before). Captured: OCR'd from Martin's screenshot 2026-07-25 (labelled A2): timestamp, both players and coordinates, troops, casualties, kills, the full Stat Bonuses panel and the formation icon row (Lv 1.0, one stack per side); no heroes (Martin-confirmed 2026-07-25). The deployed CLASS is inferred (see suspicions). No screenshot of this battle is stored in the repo.
- **expX1_10000v10000_T6LanvT6MM_NoHero_20260728_123922**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/expX1_lan_vs_mm_10k.json, a pre-v2 summary file (not a corpus row before). Captured: OCR'd from Martin's screenshots 2026-07-28 (experiment X1, taken at his request): timestamp, both players and coordinates, power loss, troops, casualties, the full Stat Bonuses panel and the formation icons (Lv 6.0); no heroes. Not re-verified since. No screenshot of this battle is stored in the repo.
- **expX2_10000v10000_T6InfvT6MM_NoHero_20260728_124456**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/experiments/expX2_inf_vs_mm_10k.json, a pre-v2 summary file (not a corpus row before). Captured: OCR'd from Martin's screenshots 2026-07-28 (experiment X2, taken at his request): timestamp, both players and coordinates, power loss, troops, casualties, the full Stat Bonuses panel and the formation icons (Lv 6.0); no heroes. Not re-verified since. No screenshot of this battle is stored in the repo.
- **v9_10000v10000_T10Inf+T6MMvT7Inf+T6MM_Bradley_20260704_194827**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9.json, a ladder summary written 2026-07-04 from WOS_BattleReports_LadderCalibration_v9.pdf (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since.
- **v9_4000v3000_T10Inf+T6MMvT7Inf+T6MM_Bradley_20260704_194608**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9.json, a ladder summary written 2026-07-04 from WOS_BattleReports_LadderCalibration_v9.pdf (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since.
- **v9_6000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley_20260704_194720**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9.json, a ladder summary written 2026-07-04 from WOS_BattleReports_LadderCalibration_v9.pdf (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since.
- **v9b_10000v16000_T10Inf+T6MMvT7Inf+T6MM_Bradley**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9b.json, a ladder summary written 2026-07-04 from WOS_BattleReports_LadderCalibration_v9b.pdf (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since.
- **v9b_10000v3000_T10Inf+T6MMvT7Inf+T6MM_Bradley**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9b.json, a ladder summary written 2026-07-04 from WOS_BattleReports_LadderCalibration_v9b.pdf (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since.
- **v9b_10000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9b.json, a ladder summary written 2026-07-04 from WOS_BattleReports_LadderCalibration_v9b.pdf (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since.
- **v9c_16000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9c.json, a ladder summary written 2026-07-04 from two screenshots + a 2026-07-04b report ('WOS_BattleReports') (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since. Source rung tag: 'NEW screenshot A'.
- **v9c_20000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9c.json, a ladder summary written 2026-07-04 from two screenshots + a 2026-07-04b report ('WOS_BattleReports') (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since. Source rung tag: 'NEW 2026-07-04b, attacker-heavy confirmation rung; kernel pred 329 (-2.7%)'.
- **v9c_3000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9c.json, a ladder summary written 2026-07-04 from two screenshots + a 2026-07-04b report ('WOS_BattleReports') (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since. Source rung tag: 'NEW screenshot B'.
- **v9c_7500v6000_T10Inf+T6Lan+T6MMvT7Inf+T6MM_HeroNotRecorded**: transcribed 2026-10-02 (Stage 8R R4b) from wos_sim/data/pvp_ladder_v9c.json, a ladder summary written 2026-07-04 from a 2026-07-04 report ('mixed_composition_point') (not stored in the repo). Captured: troop counts and tiers per class, the attacker's Infantry casualties, the Bradley S3 counter, the defender's severe bucket and power loss as listed; never captured: any Stat Bonuses panel, hero levels, the defender's heroes, coordinates. Not re-verified against a screenshot since.

## Non-Type-1 records (NOT rows; `non_type1_records` in the JSON)

| id | type | classification | why not Type 1 | history |
|---|---|---|---|---|
| exp3b_lancer | 2 | Type-2 twin of exp6b: the SAME battle record (20k mixed composition, 2026-07-08 22:00:48, defender survivors 4,963), mislabelled as a Lancer-v-Marksman repeat of exp3a (Martin's screenshot 'B1', 2026-07-25; the file's _SUPERSEDED note) | Lv 10.0 Lancers (Ambusher, T7+) and Marksmen (Volley, T7+) carry chance procs | a legacy row of this corpus (empty classes) until Stage 8R R4b, 2026-10-02 |
| exp6a_mixed_20k_run1 | 2 | Type-2 distribution pair with exp6b: identical setup (5,000 Inf + 15,000 Lancer v 5,000 Inf + 15,000 Marksman, Lv 10.0, skill-less heroes Charlie / Cloris), different outcomes (defender survivors 8,302 here, 4,963 in exp6b) from the troop-skill proc counts | Ambusher (attacker Lancers) and Volley (defender Marksmen) fired; distribution check only, never a regression-fit target | never a corpus row |
| exp6b_mixed_20k_run2 | 2 | Type-2 distribution pair with exp6a (run 2 of the identical setup; defender survivors 4,963) | Ambusher and Volley fired; distribution check only, never a regression-fit target | never a corpus row; exp3b_lancer.json is a mislabelled copy of this battle's record |
| 1A-1_AARon_v_ColonelMueller_Five_FC7_T10MM_vs_5000_T1Inf_20261017_120222_B00002 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 1B-1_ColonelMueller_v_MrGarvey_FC7_T10MM_With_AttackerGatot_20261017_120648_B00004 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 1B-2_ColonelMueller_v_AARon_FC7_T11MM_No_AttackerGatot_20261017_120808_B00005 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 1B-T10-NoGatot_ColonelMueller_v_AARon_FC7_T10MM_No_AttackerGatot_20261017_120912_B00006 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 1C-1-linkedTo7_Marty_v_ColonelMueller_NoGatot_FirstHit_20261017_124353_B00021 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 1C-1_Marty_v_ColonelMueller_FC10_T10Inf_One_Whale_Attacker_20261017_121535_B00007 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 1C-2_Marty_v_ColonelMueller_FC10_T11Inf_One_Whale_Attacker_20261017_121643_B00008 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 1C-3_Marty_v_ColonelMueller_FC10_T12Inf_One_Whale_Attacker_20261017_121749_B00009 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 1D-1_Marty_v_MrGarvey_FC10_T11MM_One_Whale_Attacker_20261017_122144_B00010 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 1D-2_Marty_v_MrGarvey_FC10_T12MM_One_Whale_Attacker_20261017_122557_B00011 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 3A_ColonelMueller_v_MrGarvey_AttackerGatot_5000T1Inf_20261017_115439_B00015 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 3B_ColonelMueller_v_MrGarvey_AttackerGatot_5000T1Inf_Hendrik4_20261017_123357_B00016 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 3C_ColonelMueller_v_MrGarvey_AttackerGatot_2500T1Inf_20261017_123511_B00018 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 4_ColonelMueller_v_MrGarvey_LethalityItem10_UNKNOWN_TIMESTAMP_B00019 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 5_Alpaca_v_MrGarvey_Alpaca_FC1_T1Inf_1000_20261017_123927_B00020 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 7_Marty_v_ColonelMueller_NoGatot_Unhealed_SecondHit_20261017_124410_B00022 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 8A_ColonelMueller_v_MrGarvey_Mia3_20261017_125132_B00024 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 8B_ColonelMueller_v_MrGarvey_One_Wayne4_20261017_125314_B00025 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| 8C_ColonelMueller_v_MrGarvey_Two_Wayne4_20261017_125541_B00026 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| S0-1_ColonelMueller_v_MrGarvey_Standard_NoJoiners_20261017_115558_B00003 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_Ajeossi_vs_choppie_2026-10-10_B00015 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_Ajeossi_vs_choppie_2026-10-10_B00017 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_Cafe_vs_HeroBoy_2026-10-10_B00018 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_Cafe_vs_HeroBoy_2026-10-10_B00019 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_choppie_vs_KRS_Unknown_2026-10-10_B00009 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_choppie_vs_KRS_Unknown_2026-10-10_B00013 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_choppie_vs_Solchani_2026-10-10_B00003 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_choppie_vs_Solchani_2026-10-10_B00007 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_Hachuling_vs_DeDe_2026-10-10_B00012 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_HeroBoy_vs_choppie_2026-10-10_B00014 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_HeroBoy_vs_Marty_2026-10-10_B00022 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_HeroBoy_vs_Marty_2026-10-10_B00023 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_HeroBoy_vs_Marty_2026-10-10_B00024 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_HeroBoy_vs_Marty_2026-10-10_B00025 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_HeroBoy_vs_Marty_2026-10-11_B00026 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_JAMac8_vs_Solchani_2026-10-10_B00006 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_Kuhmuk_Jin_vs_choppie_2026-10-10_B00016 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_Mari_vs_Solchani_2026-10-10_B00021 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_Marty_vs_Solchani_2026-10-10_B00005 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_NSR_vs_0821_2026-10-10_B00008 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_NSR_vs_Hachuling_2026-10-10_B00004 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_NSR_vs_KRS_Unknown_2026-10-10_B00010 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_NSR_vs_Solchani_2026-10-10_B00002 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_UNI_Unknown_vs_choppie_2026-10-10_B00011 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| PvP_Zeus666_vs_Solchani_2026-10-10_B00020 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| G01_ColonelMueller_v_MrGarvey_Baseline_20261009_001316 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| G02_ColonelMueller_v_MrGarvey_Gwen4_20261009_001458 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| G03_ColonelMueller_v_MrGarvey_Gwen4_Jasser5_20261009_001635 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| G04_ColonelMueller_v_MrGarvey_Jasser5_20261009_001733 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| G05_ColonelMueller_v_MrGarvey_Jasser5_Sonya5_20261009_002019 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| G06_ColonelMueller_v_MrGarvey_Sonya5_Hendrik4_20261009_002222 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| G07_ColonelMueller_v_MrGarvey_Wayne3_20261009_002428 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| G08_ColonelMueller_v_MrGarvey_Wayne3_Jasser5_20261009_002523 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M01_ColonelMueller_v_MrGarvey_Sonya4_20261009_230904 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M02_ColonelMueller_v_MrGarvey_Hendrik4_20261009_231136 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M03_ColonelMueller_v_MrGarvey_Dominic5_20261009_231455 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M04_ColonelMueller_v_MrGarvey_NoJoiners_20261009_231818 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M05_ColonelMueller_v_MrGarvey_NoJoiners_NoAttackerGatot_20261009_231844 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M06_ColonelMueller_v_MrGarvey_Gwen4_Mia3_20261009_232250 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M07_ColonelMueller_v_MrGarvey_Wayne4_Mia3_20261009_232633 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M08_ColonelMueller_v_MrGarvey_2Wayne4_20261009_232735 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M09_ColonelMueller_v_MrGarvey_Wayne4_20261009_233039 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M10_ColonelMueller_v_MrGarvey_Wayne4_Rufus5_20261009_233132 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| M11_ColonelMueller_v_MrGarvey_2Rufus5_20261009_233329 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| E01_ColonelMueller_v_MrGarvey_Hendrik4_AARon2Inf_20261010_113251 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| E02_ColonelMueller_v_MrGarvey_NoJoiners_20261010_114611 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| E03_ColonelMueller_v_MrGarvey_Hendrik4_20261010_114819 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| C01_ColonelMueller_v_MrGarvey_Sonya5_20261010_122410 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| C02_ColonelMueller_v_MrGarvey_Sonya5_Hendrik4_20261010_122540 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| C03_ColonelMueller_v_MrGarvey_Sonya4_20261010_122708 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| C04_ColonelMueller_v_MrGarvey_Gwen4_20261010_140445 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| C05_ColonelMueller_v_MrGarvey_Gwen4_Blanchette5_20261010_142548 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| C06_ColonelMueller_v_MrGarvey_Gwen4_Blanchette5_SonyaCaptain5_Widget_20261010_144214 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |
| G06_MartysOtherFarm_v_AARon_GwenL4captain_20261008_130740 | 2 | v2 file declares type 2 (chance proc on the field); distribution check only | the file's own classification (schema v2 `type`) | never a corpus row (builder rule since 2026-10-08) |

## Corrections & suspect flags applied

- **exp3a_10000v10000_T6LanvT6MM_NoSkills** (`ArmyScale_FullPanel_2026-07`, json):
  - flag `survivors_marked_approximate` — Stage 8R R4b (2026-10-02): exp3a_lancer.json's outcome text reads 'LANCER (attacker) WON, ~4205 survivors (42%)' while its survivors field records 4205; whether 4205 is exact is not stated, and the lab gate scores survivors exactly. Confirm against the screenshot.
- **exp7_20000v20000_T1InfvT1Inf_NoHero_AllianceGarrison_20260708_232715** (`ArmyScale_FullPanel_2026-07`, json):
  - flag `class_inferred` — Stage 8R R4b (2026-10-02): the deployed class (Infantry, both sides) is INFERRED, not read -- the formation icon's class glyph was not textually legible (exp7_alliance_garrison_mirror_20k.json _extraction); it rests on the ENGINE_REBUILD/07 label 'infantry mirror'. Open until one screenshot check (STAGE8R design T0).
- **L07_MartysOtherFarm_v_Alpaca_3SeoYoon_20261007_213742** (`Lethality_Attack_Joiners_2026-10-07`, json):
  - set `{'defender_hero_levels': [{'hero': 'Seo-yoon', 'slot': 'Joiner [RTS]nanomart Skill 1', 'level': 3}]}` — Joiner skill level: the defender joiner [RTS]nanomart's Seo-yoon Skill 1 (Rallying Beat) is LEVEL 3 (+15 % Attack), not level 1 as the report heading and the source JSON say; R07 is therefore +25 % Attack in total (5 + 5 + 15), not +15 %. The replay flagged R07 (18 turns, 50 S3 kills: faster than the +15 % twins R04 / R10 at 20 turns); nanomart's Seo-yoon was already level 3 in the July battles (wos_sim/data/experiments/NanoMart_100_SeoYoonlvl3_Vulcanus.json and the other NanoMart_*_SeoYoonlvl3_* reports). The source JSON is left as OCR'd (the folder README's 'Owner correction (2026-10-08)'); this registry entry carries the correction into the corpus. GAME_RULES s.6v. (verified_by: Martin 2026-10-08 (owner confirmation))
- **MuellerAlpaca_1v1_T2InfvFC1T1Inf_AttInfA+194.1D+221.4L+122.0H+118.7_DefInfA+514.1D+506.9L+109.7H+109.3_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_154739** (`MuellerAlpaca`, json):
  - set `{'attacker_true_class': 'Lancer', 'attacker_true_tier': 2}` — OCR mislabel: attacker was a T2 LANCER not Infantry. Martin verified vs screenshot 2026-07-13. deployed_class already edited in-file; setup text and filename still say Inf; use stats_pct.Lancer. (verified_by: Martin 2026-07-13)
- **MuellerAlpaca_1v1_T2InfvFC1T1Inf_AttInfA+194.1D+221.4L+122.0H+118.7_DefInfA+514.1D+506.9L+109.7H+109.3_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_154928** (`MuellerAlpaca`, json):
  - set `{'attacker_true_class': 'Lancer', 'attacker_true_tier': 2}` — Same OCR mislabel as 154739 (second run). (verified_by: Martin 2026-07-13)
- **ColonelMuller_1v2_T1MMvT1Inf+T1MM_NoHeroes_Gatot+Vulcanus_20260713_112003** (`MuellerAlpaca_Gatot_2v2`, json):
  - set `{'attacker_true_class': 'Infantry', 'attacker_naked': True}` — OCR mislabel: attacker was a NAKED INFANTRY (6 turns), not a Marksman. The real 1-named-MM battle took 3 turns at 11:19:36 and has NO JSON (see manual rows). Martin 2026-07-13. (verified_by: Martin 2026-07-13)
- **NanoMart_1v1_T1LanvT1MM_SeoYoonlvl3_Vulcanus** (`NanoMart`, nanomart_ledger):
  - set `{'attacker_stats_pct': {'Lancer': {'Attack': 2.2, 'Defense': 0.2}}, 'defender_true_class': 'Infantry', 'defender_stats_pct': {'Infantry': {'Attack': 2.0, 'Defense': 0.0}}}` — OCR mislabel (Stage-5 flagged record anomaly, resolved): the DEFENDER is minimart's near-naked T1 INFANTRY (+2.0A/+0.0D), not a Marksman; attacker stays nanomart's naked T1 Lancer; defender wins in [79,81] (Vulcanus S2=13/S3=27). Source JSON corrected in-file by Martin; ledger not regenerated -- registry overrides. With the correction the row fits the frozen law at -6% (the known Vulcanus-dealer fold offset). L/H panel rows not visible (base assumed). (verified_by: Martin 2026-07-14 (screenshot re-check))
- **A05_minimart_v_ColonelMueller_1v3_T6InfvT1Inf_Gatot_3xAhmose_CaptainS1L2_2JoinersS1L1_20260929_224639** (`Norah_Ahmose_2026-09-29`, json):
  - set `{'defender_stats_pct': {'Infantry': {'Attack': 306.7, 'Defense': 299.4, 'Lethality': 112, 'Health': 108.7}, 'Lancer': {'Attack': 189.1, 'Defense': 171.2, 'Lethality': 105.3, 'Health': 102.6}, 'Marksman': {'Attack': 189.1, 'Defense': 177.2, 'Lethality': 121.2, 'Health': 118.6}}}` — Ingestion error: the defender Stat Bonuses panel recorded for A05 was the A04 control's (Infantry 189.1/181.7). Martin re-checked the source screenshot 2026-09-30: A05's panel equals A06's (306.7/299.4/112/108.7 Infantry), the same captain with only joiners changed. Source JSON corrected in-file the same day; this entry keeps the audit trail. (verified_by: Martin 2026-09-30 (screenshot re-check))

## Battles by folder

### Ahmose_ViperFormation_2026-10-02 (3 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| AV01_minimart_v_MartysOtherFarm_1v4_T6InfvT1Inf_Gatot_Ahmose_ViperL1_20261002_003701 | 1xT6Infantry v 4xT1Infantry | attacker | 264 | clean | other_hero_present |
| AV02_minimart_v_MartysOtherFarm_1v4_T6InfvT1Inf_Gatot_Ahmose_ViperL2_20261002_004013 | 1xT6Infantry v 4xT1Infantry | attacker | 277 | clean | other_hero_present |
| AV03_minimart_v_MartysOtherFarm_1v4_T6InfvT1Inf_Gatot_Ahmose_ViperL3_20261002_004103 | 1xT6Infantry v 4xT1Infantry | attacker | 287 | clean | other_hero_present |

### AlpacaGatot_FC1_T6_LanMM (4 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| AlpacaMueller_21v1_FC1T6MMvT1Inf_NoAttackerHero_Gatotlvl1_20260712_194705 | 21xFC1T6Marksman v 1xT1Infantry | defender | 1500 | clean |  |
| AlpacaMueller_22v1_FC1T6MMvT1Inf_NoAttackerHero_Gatotlvl1_20260712_194558 | 22xFC1T6Marksman v 1xT1Infantry | attacker | 147 | clean |  |
| AlpacaMueller_40v1_FC1T6LanvT1Inf_NoAttackerHero_Gatotlvl1_20260712_unknown | 40xFC1T6Lancer v 1xT1Infantry | defender | 1500 | clean |  |
| AlpacaMueller_41v1_FC1T6LanvT1Inf_NoAttackerHero_Gatotlvl1_20260712_200204 | 41xFC1T6Lancer v 1xT1Infantry | attacker | 286 | clean |  |

### ArmyScale_FullPanel_2026-07 (10 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| exp1_20000v20000_T1InfvT1Inf_NoHero_Encampment_20260708_214341 | 20000xT1Infantry v 20000xT1Infantry | attacker | None | clean | no_turn_clock |
| exp2_2000v2000_T1InfvT1Inf_NoHero_Encampment_20260708_215211 | 2000xT1Infantry v 2000xT1Infantry | attacker | None | clean | no_turn_clock |
| exp3a_10000v10000_T6LanvT6MM_NoSkills | 10000xT6Lancer v 10000xT6Marksman | attacker | None | clean | no_turn_clock,survivors_marked_approximate |
| exp4_10000v10000_T6InfvT6Lan_HeroesNoSkill | 10000xT6Infantry v 10000xT6Lancer | attacker | None | clean | no_turn_clock |
| exp4b_10000v10000_T6InfvT6Lan_NoHeroSkillProcs | 10000xT6Infantry v 10000xT6Lancer | attacker | None | clean | no_turn_clock |
| exp4c_10000v10000_T6InfvT6Lan_GordonS2L2 | 10000xT6Infantry v 10000xT6Lancer | attacker | None | gordon_deterministic |  |
| exp5_10000v10000_T6InfvT6MM_NoSkills | 10000xT6Infantry v 10000xT6Marksman | attacker | None | clean | no_turn_clock |
| exp7_20000v20000_T1InfvT1Inf_NoHero_AllianceGarrison_20260708_232715 | 20000xT1Infantry v 20000xT1Infantry | attacker | None | clean | no_turn_clock,class_inferred |
| expX1_10000v10000_T6LanvT6MM_NoHero_20260728_123922 | 10000xT6Lancer v 10000xT6Marksman | attacker | None | clean | no_turn_clock |
| expX2_10000v10000_T6InfvT6MM_NoHero_20260728_124456 | 10000xT6Infantry v 10000xT6Marksman | attacker | None | clean | no_turn_clock |

### ENIF (12 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| ENIF1b_R01_MuellerGordon_T1Inf_v_AlpacaFC1T1MM_20260717_004328 | 1xT1Infantry v 1xFC1T1Marksman | attacker | None | gordon_deterministic |  |
| ENIF1b_R02_MuellerGordon_T1Inf_v_AlpacaFC1T1MM_20260717_004437 | 1xT1Infantry v 1xFC1T1Marksman | defender | None | gordon_deterministic |  |
| ENIF1b_R03_MuellerGordon_T1Inf_v_AlpacaFC1T1MM_20260717_004607 | 1xT1Infantry v 2xFC1T1Marksman | defender | None | gordon_deterministic |  |
| ENIF1b_R04_MuellerGordon_T1Inf_v_AlpacaFC1T1MM_20260717_004622 | 1xT1Infantry v 1xFC1T1Marksman | attacker | None | gordon_deterministic |  |
| ENIF2_R05_AlpacaFC1T1MM_v_MuellerT1InfGatot_20260717_004906 | 1xFC1T1Marksman v 1xT1Infantry | defender | 38 | clean |  |
| ENIF2_R06_AlpacaFC1T3MM_v_MuellerT1InfGatot_20260717_004958 | 1xFC1T3Marksman v 1xT1Infantry | defender | 81 | clean |  |
| ENIF2_R07_AlpacaFC1T6MM_v_MuellerT1InfGatot_20260717_005034 | 1xFC1T6Marksman v 1xT1Infantry | defender | 150 | clean |  |
| ENIF2_R11_AlpacaFC1T3MMVulcanus_v_MuellerT1InfGatot_NoAlliance_20260717_191558 | 1xFC1T3Marksman v 1xT1Infantry | attacker | 21 | vulcanus_deterministic |  |
| ENIF2_R12_AlpacaFC1T6MMVulcanus_v_MuellerT1InfGatot_NoAlliance_20260717_191649 | 1xFC1T6Marksman v 1xT1Infantry | attacker | 6 | vulcanus_deterministic |  |
| ENIF3_R08_AlpacaFC1T1Lan_v_MuellerT1MMGordon_20260717_005355 | 1xFC1T1Lancer v 1xT1Marksman | attacker | None | gordon_deterministic | base_mismatch |
| ENIF3_R09_AlpacaFC1T3Lan_v_MuellerT1MMGordon_20260717_005448 | 1xFC1T3Lancer v 1xT1Marksman | attacker | None | gordon_deterministic | base_mismatch |
| ENIF3_R10_AlpacaFC1T6Lan_v_MuellerT1MMGordon_20260717_005543 | 1xFC1T6Lancer v 1xT1Marksman | attacker | None | gordon_deterministic | base_mismatch |

### FarSeerGatot_v3 (18 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| LabRat_1v1_T1InfvT2Inf_NoAttackerHero_Gatotlvl1_20260712_180229 | 1xT1Infantry v 1xT2Infantry | defender | 62 | clean |  |
| LabRat_1v1_T1LanvT1Inf_NoAttackerHero_Gatotlvl1_20260712_175807 | 1xT1Lancer v 1xT1Infantry | defender | 24 | clean |  |
| LabRat_1v1_T1LanvT1Inf_NoAttackerHero_Gatotlvl1_20260712_175937 | 1xT1Lancer v 1xT1Infantry | defender | 27 | clean |  |
| LabRat_1v1_T1LanvT2Inf_NoAttackerHero_Gatotlvl1_20260712_180101 | 1xT1Lancer v 1xT2Infantry | defender | 18 | clean |  |
| LabRat_1v1_T1LanvT2Inf_NoAttackerHero_Gatotlvl1_20260712_180341 | 1xT1Lancer v 1xT2Infantry | defender | 18 | clean |  |
| LabRat_1v1_T1LanvT3Inf_NoAttackerHero_Gatotlvl1_20260712_180446 | 1xT1Lancer v 1xT3Infantry | defender | 13 | clean | base_mismatch |
| LabRat_1v1_T1LanvT4Inf_NoAttackerHero_Gatotlvl1_20260712_180608 | 1xT1Lancer v 1xT4Infantry | defender | 10 | clean | base_mismatch |
| LabRat_1v1_T1LanvT5Inf_NoAttackerHero_Gatotlvl1_20260712_180803 | 1xT1Lancer v 1xT5Infantry | defender | 9 | clean | base_mismatch |
| LabRat_1v1_T1LanvT6Inf_NoAttackerHero_Gatotlvl1_20260712_180932 | 1xT1Lancer v 1xT6Infantry | defender | 7 | clean | base_mismatch |
| LabRat_1v1_T1MMvT1Inf_NoAttackerHero_Gatotlvl1_20260712_175821 | 1xT1Marksman v 1xT1Infantry | defender | 19 | clean | base_mismatch |
| LabRat_1v1_T1MMvT1Inf_NoAttackerHero_Gatotlvl1_20260712_180006 | 1xT1Marksman v 1xT1Infantry | defender | 22 | clean | base_mismatch |
| LabRat_1v1_T1MMvT2Inf_NoAttackerHero_Gatotlvl1_20260712_180149 | 1xT1Marksman v 1xT2Infantry | defender | 15 | clean | base_mismatch |
| LabRat_1v1_T1MMvT2Inf_NoAttackerHero_Gatotlvl1_20260712_180406 | 1xT1Marksman v 1xT2Infantry | defender | 15 | clean | base_mismatch |
| LabRat_1v1_T1MMvT3Inf_NoAttackerHero_Gatotlvl1_20260712_180531 | 1xT1Marksman v 1xT3Infantry | defender | 11 | clean | base_mismatch |
| LabRat_1v1_T1MMvT4Inf_NoAttackerHero_Gatotlvl1_20260712_180622 | 1xT1Marksman v 1xT4Infantry | defender | 8 | clean | base_mismatch |
| LabRat_1v1_T1MMvT5Inf_NoAttackerHero_Gatotlvl1_20260712_180821 | 1xT1Marksman v 1xT5Infantry | defender | 7 | clean | base_mismatch |
| LabRat_1v1_T1MMvT6Inf_NoAttackerHero_Gatotlvl1_20260712_180945 | 1xT1Marksman v 1xT6Infantry | defender | 6 | clean | base_mismatch |
| LabRat_2v1_T1LanT3MMvT2Inf_NoAttackerHero_Gatotlvl1_20260712_180321 | 1xT1Lancer+1xT3Marksman v 1xT2Infantry | defender | 49 | clean | base_mismatch |

### Gwen_TargetDT_2026-10-08 (5 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| G01_MartysOtherFarm_v_Alpaca_Baseline_20261008_123259 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 19 | clean | other_hero_present |
| G02_MartysOtherFarm_v_Alpaca_1GwenL2_20261008_123104 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 18 | clean | other_hero_present |
| G03_MartysOtherFarm_v_Alpaca_1GwenL2_1Hervor_20261008_124352 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 17 | clean | other_hero_present |
| G04_MartysOtherFarm_v_Alpaca_2Reina_L1L2_20261008_125126 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 16 | clean | other_hero_present |
| G05_MartysOtherFarm_v_Alpaca_Jessie_Jasser_GwenL2_20261008_125637 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 16 | clean | other_hero_present |

### Health_Eleanora_Patrick_2026-10-01 (11 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| H01_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_Eleanora444_NoPatrick_WidgetH0_ItemH0_20261001_230755 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 605 | clean | other_hero_present |
| H02_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_Eleanora444_NoPatrick_WidgetH5_ItemH0_20261001_230955 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 719 | clean | other_hero_present |
| H03_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_Eleanora444_NoPatrick_WidgetH5_ItemH10_20261001_231125 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 788 | clean | other_hero_present |
| H04_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_Eleanora444_PatrickS1L1S2L1_WidgetH5_ItemH10_20261001_231215 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 820 | clean | other_hero_present |
| H05_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_Eleanora444_NoPatrick_WidgetH5_ItemH10_20261001_231335 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 879 | clean | other_hero_present |
| H06_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_Eleanora444_PatrickS1L1S2L1_WidgetH5_ItemH10_20261001_231416 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 916 | clean | other_hero_present |
| H07_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_Eleanora444_NoPatrick_WidgetH5_ItemH20_20261001_231502 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 956 | clean | other_hero_present |
| H08_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_Eleanora444_PatrickS1L1S2L1_WidgetH5_ItemH20_20261001_231542 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 995 | clean | other_hero_present |
| H09_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_Eleanora444_PatrickS1L2S2L1_WidgetH5_ItemH20_20261001_232401 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 1035 | clean | other_hero_present |
| H10_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_NoEleanora_PatrickS1L2S2L1_WidgetH0_ItemH20_20261002_002108 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 128 | clean | other_hero_present |
| H11_MatiSparks_v_MatiLife_1v1_FC2T10InfvT9Inf_Gatot322_NoEleanora_NoPatrick_WidgetH0_ItemH20_20261002_002425 | 1xFC2T10Infantry v 1xT9Infantry | attacker | 117 | clean |  |

### Lab Rat (50 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| FarSeer_1v1_T1InfvT1Inf_AttInfA+188.6_Gatotlvl1_NoDefenderHero_20260712_083001 | 1xT1Infantry v 1xT1Infantry | attacker | 104 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+217.4_Gatotlvl1_NoDefenderHero_20260712_083146 | 1xT1Infantry v 1xT1Infantry | attacker | 95 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+219.6_Gatotlvl1_NoDefenderHero_20260712_084011 | 1xT1Infantry v 1xT1Infantry | attacker | 94 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+248.7_Gatotlvl1_NoDefenderHero_20260712_085141 | 1xT1Infantry v 1xT1Infantry | attacker | 87 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+251.1_Gatotlvl1_NoDefenderHero_20260712_085329 | 1xT1Infantry v 1xT1Infantry | attacker | 86 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7D+186.6L+0.0H+0.0_DefInfA+14.0D+15.0L+11.8H+12.8_Gatotlvl1_NoDefenderHero_20260712_125440 | 1xT1Infantry v 1xT1Infantry | attacker | 109 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7D+186.6L+0.0H+0.0_DefInfA+19.6D+20.6L+1.8H+2.8_Gatotlvl1_NoDefenderHero_20260712_125607 | 1xT1Infantry v 1xT1Infantry | attacker | 104 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7D+186.6L+0.0H+0.0_DefInfA+4.0D+5.0L+1.8H+14.4_Gatotlvl1_NoDefenderHero_20260712_130906 | 1xT1Infantry v 1xT1Infantry | attacker | 101 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7D+186.6L+0.0H+0.0_DefInfA+4.0D+5.0L+1.8H+4.0_Gatotlvl1_NoDefenderHero_20260712_130534 | 1xT1Infantry v 1xT1Infantry | attacker | 92 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7D+186.6L+0.0H+0.0_DefInfA+4.0D+5.0L+1.8H+4.0_Gatotlvl1_NoDefenderHero_20260712_130627 | 1xT1Infantry v 1xT1Infantry | attacker | 92 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7D+192.1L+0.0H+0.0_DefInfA+14.0D+15.0L+11.8H+27.1_Gatotlvl1_NoDefenderHero_20260712_135033 | 1xT1Infantry v 1xT1Infantry | attacker | 123 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7D+192.1L+0.0H+0.0_DefInfA+4.0D+5.0L+1.8H+16.1_Gatotlvl1_NoDefenderHero_20260712_135000 | 1xT1Infantry v 1xT1Infantry | attacker | 103 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+19.6D+32.6H+10.0_Gatotlvl1_NoDefenderHero_20260712_093521 | 1xT1Infantry v 1xT1Infantry | attacker | 123 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+19.6D+32.6_Gatotlvl1_NoDefenderHero_20260712_092727 | 1xT1Infantry v 1xT1Infantry | attacker | 112 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+19.6D+32.6_Gatotlvl1_NoDefenderHero_20260712_093016 | 1xT1Infantry v 1xT1Infantry | attacker | 112 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+4.0D+0.0_Gatotlvl1_NoDefenderHero_20260712_092047 | 1xT1Infantry v 1xT1Infantry | attacker | 84 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+4.0D+10.0_Gatotlvl1_NoDefenderHero_20260712_092223 | 1xT1Infantry v 1xT1Infantry | attacker | 93 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+4.0D+15.5H+10.0_Gatotlvl1_NoDefenderHero_20260712_093608 | 1xT1Infantry v 1xT1Infantry | attacker | 107 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+4.0D+15.5H+11.1_Gatotlvl1_NoDefenderHero_20260712_095059 | 1xT1Infantry v 1xT1Infantry | attacker | 108 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+4.0D+15.5_Gatotlvl1_NoDefenderHero_20260712_092648 | 1xT1Infantry v 1xT1Infantry | attacker | 97 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+4.0D+5.0H+1.0_Gatotlvl1_NoDefenderHero_20260712_123341 | 1xT1Infantry v 1xT1Infantry | attacker | 89 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_DefInfA+4.0D+5.0H+1.5_Gatotlvl1_NoDefenderHero_20260712_123621 | 1xT1Infantry v 1xT1Infantry | attacker | 90 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7_Gatotlvl1_NoDefenderHero_20260712_090948 | 1xT1Infantry v 1xT1Infantry | attacker | 84 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+269.7D+196.6L+10.0H+10.0_DefInfA+4.0D+5.0L+1.8H+14.4_Gatotlvl1_NoDefenderHero_20260712_131030 | 1xT1Infantry v 1xT1Infantry | attacker | 89 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+269.7D+202.1L+10.0H+10.0_DefInfA+4.0D+5.0L+1.8H+16.1_Gatotlvl1_NoDefenderHero_20260712_134827 | 1xT1Infantry v 1xT1Infantry | attacker | 90 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_AttInfA+269.7D+202.1L+10.0H+10.0_DefInfA+4.0D+5.0L+1.8H+16.1_Gatotlvl1_NoDefenderHero_20260712_135653 | 1xT1Infantry v 1xT1Infantry | attacker | 90 | clean |  |
| FarSeer_1v1_T1InfvT1Inf_Ursarlvl2_NoDefenderHero_20260712_013710 | 1xT1Infantry v 1xT1Infantry | attacker | None | gordon_deterministic | lh_panel_uncaptured,no_turn_clock |
| FarSeer_1v1_T1MMvT1MM_Gordonlvl1_NoDefenderHero_20260711_213829 | 1xT1Marksman v 1xT1Marksman | attacker | None | gordon_deterministic | lh_panel_uncaptured |
| FarSeer_1v1_T3InfvT1Inf_AttInfA+257.7D+186.6L+0.0H+0.0_DefInfA+4.0D+5.0L+1.8H+14.4_Gatotlvl1_NoDefenderHero_20260712_130941 | 1xT3Infantry v 1xT1Infantry | attacker | 49 | clean |  |
| FarSeer_1v1_T3InfvT1Inf_AttInfA+257.7D+186.6L+0.0H+0.0_DefInfA+4.0D+5.0L+1.8H+4.0_Gatotlvl1_NoDefenderHero_20260712_130801 | 1xT3Infantry v 1xT1Infantry | attacker | 44 | clean |  |
| FarSeer_1v1_T3InfvT1Inf_AttInfA+257.7D+192.1L+0.0H+0.0_DefInfA+14.0D+15.0L+11.8H+27.1_Gatotlvl1_NoDefenderHero_20260712_135113 | 1xT3Infantry v 1xT1Infantry | attacker | 59 | clean |  |
| FarSeer_1v1_T3InfvT1Inf_AttInfA+257.7D+192.1L+0.0H+0.0_DefInfA+4.0D+5.0L+1.8H+16.1_Gatotlvl1_NoDefenderHero_20260712_135603 | 1xT3Infantry v 1xT1Infantry | attacker | 49 | clean |  |
| FarSeer_1v1_T3InfvT1Inf_AttInfA+257.7_DefInfA+4.0D+5.0H+1.0_Gatotlvl1_NoDefenderHero_20260712_123127 | 1xT3Infantry v 1xT1Infantry | attacker | 43 | clean | lh_panel_uncaptured |
| FarSeer_1v1_T3InfvT1Inf_AttInfA+269.7D+196.6L+10.0H+10.0_DefInfA+4.0D+5.0L+1.8H+14.4_Gatotlvl1_NoDefenderHero_20260712_131118 | 1xT3Infantry v 1xT1Infantry | attacker | 43 | clean |  |
| FarSeer_1v1_T3InfvT1Inf_AttInfA+269.7D+202.1L+10.0H+10.0_DefInfA+4.0D+5.0L+1.8H+16.1_Gatotlvl1_NoDefenderHero_20260712_134910 | 1xT3Infantry v 1xT1Infantry | attacker | 43 | clean |  |
| FarSeer_1v1_T3InfvT1Inf_AttInfA+272.1D+202.1L+10.0H+10.0_DefInfA+4.0D+5.0L+1.8H+16.1_Gatotlvl1_NoDefenderHero_20260712_135804 | 1xT3Infantry v 1xT1Infantry | attacker | 43 | clean |  |
| FarSeer_Beast_1v18_T1InfvT1Inf_Att+10L_Gatotlvl1_NoDefenderHero_20260712_021010 | 1xT1Infantry v 18xT1Infantry | defender | 1500 | clean | lh_panel_uncaptured,beast_mapping_assumed |
| FarSeer_Beast_1v18_T1InfvT1Inf_Att+21.6L+53.2H_Gatotlvl1_NoDefenderHero_UserSummary | 1xT1Infantry v 18xT1Infantry | defender | 1500 | clean | lh_panel_uncaptured,beast_mapping_assumed |
| FarSeer_Beast_1v18_T1InfvT1Inf_Att+21.6L_Gatotlvl1_NoDefenderHero_20260712_021112 | 1xT1Infantry v 18xT1Infantry | defender | 1500 | clean | lh_panel_uncaptured,beast_mapping_assumed |
| FarSeer_Beast_1v18_T1InfvT1Inf_Att+32.7L+53.2H_Gatotlvl1_NoDefenderHero_20260712_021542 | 1xT1Infantry v 18xT1Infantry | attacker | 1411 | clean | beast_mapping_assumed |
| FarSeer_Beast_1v18_T1InfvT1Inf_Gatotlvl1_NoDefenderHero_20260712_020035 | 1xT1Infantry v 18xT1Infantry | defender | 1500 | clean | lh_panel_uncaptured,beast_mapping_assumed |
| FarSeer_Beast_1v18_T2InfvT1Inf_Gatotlvl1_NoDefenderHero_20260712_020124 | 1xT2Infantry v 18xT1Infantry | attacker | 1255 | clean | lh_panel_uncaptured,beast_mapping_assumed |
| FarSeer_Beast_1v18_T6InfvT1Inf_Gatotlvl1_NoDefenderHero_20260712_015509 | 1xT6Infantry v 18xT1Infantry | attacker | 486 | clean | lh_panel_uncaptured,beast_mapping_assumed |
| LabRat_1v1_T1InfvT1Inf_NoAttackerHero_Eliflvl1_20260712_013954 | 1xT1Infantry v 1xT1Infantry | defender | 44 | gordon_deterministic | lh_panel_uncaptured |
| LabRat_1v1_T1InfvT1Inf_NoAttackerHero_Gatotlvl1_20260712_014520 | 1xT1Infantry v 1xT1Infantry | defender | 104 | clean | lh_panel_uncaptured |
| LabRat_1v1_T1InfvT1Inf_NoAttackerHero_Gordonlvl1_20260711_214025 | 1xT1Infantry v 1xT1Infantry | defender | None | gordon_deterministic | lh_panel_uncaptured |
| LabRat_1v1_T1LanvT1Inf_NoAttackerHero_Gordonlvl1_20260711_214053 | 1xT1Lancer v 1xT1Infantry | defender | None | gordon_deterministic | lh_panel_uncaptured |
| LabRat_1v1_T1LanvT1MM_NoAttackerHero_Gordonlvl1_20260711_213859 | 1xT1Lancer v 1xT1Marksman | attacker | None | gordon_deterministic | lh_panel_uncaptured |
| LabRat_1v1_T1MMvT1Inf_NoAttackerHero_Gordonlvl1_20260711_213754 | 1xT1Marksman v 1xT1Infantry | attacker | None | gordon_deterministic | lh_panel_uncaptured |
| LabRat_1v1_T1MMvT1Inf_NoAttackerHero_Gordonlvl1_20260711_214115 | 1xT1Marksman v 1xT1Infantry | attacker | None | gordon_deterministic | lh_panel_uncaptured |

### Lab tests for the eight open gaps (2 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| 2-1_Alpaca_v_ColonelMueller_RoleSwap_1000_T1Inf_FC0_vs_FC1_20261017_125912_B00012 | 1000xFC1T1Infantry v 1000xT1Infantry | defender | None | clean | no_turn_clock |
| 2-2_ColonelMueller_v_Alpaca_RoleSwap_1000_T1Inf_FC0_vs_FC1_20261017_130010_B00014 | 1000xT1Infantry v 1000xFC1T1Infantry | attacker | None | clean | no_turn_clock |

### Lethality_Attack_Joiners_2026-10-07 (12 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| L01_MartysOtherFarm_v_Alpaca_Baseline_20261007_213009 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 23 | clean | other_hero_present |
| L02_MartysOtherFarm_v_Alpaca_1Hervor_20261007_213116 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 21 | clean | other_hero_present |
| L03_MartysOtherFarm_v_Alpaca_2Hervor_20261007_213200 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 21 | clean | other_hero_present |
| L04_MartysOtherFarm_v_Alpaca_2Hervor1Hank_20261007_213255 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 20 | clean | other_hero_present |
| L05_MartysOtherFarm_v_Alpaca_1SeoYoon_20261007_213536 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 21 | clean | other_hero_present |
| L06_MartysOtherFarm_v_Alpaca_2SeoYoon_20261007_213641 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 21 | clean | other_hero_present |
| L07_MartysOtherFarm_v_Alpaca_3SeoYoon_20261007_213742 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 18 | clean | other_hero_present |
| L08_MartysOtherFarm_v_Alpaca_1Jasser_20261007_213918 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 21 | clean | other_hero_present |
| L09_MartysOtherFarm_v_Alpaca_2Jasser_20261007_214012 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 21 | clean | other_hero_present |
| L10_MartysOtherFarm_v_Alpaca_3Jasser_20261007_214103 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 20 | clean | other_hero_present |
| L11_MartysOtherFarm_v_Alpaca_GearBaseline_20261007_214339 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 19 | clean | other_hero_present |
| L12_MartysOtherFarm_v_Alpaca_GearBuff10_2Hervor1Hank_20261007_224058 | 2000xT1Infantry v 4xT7Infantry+100xFC1T6Marksman | defender | 15 | clean | other_hero_present |

### Meuller_Alpaca_v5_8_Battle (8 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| ColonelMuller_11v2_T1Inf+10T1MMvT1Inf+T1MM_Gatot+NoMMHero_Gatot+Vulcanus_20260714_004004 | 1xT1Infantry+10xT1Marksman v 1xT1Infantry+1xT1Marksman | defender | None | vulcanus_deterministic | no_turn_clock |
| ColonelMuller_1v2_T1InfvT1Inf+T1MM_Gatot_Gatot+Vulcanus_20260714_003803 | 1xT1Infantry v 1xT1Infantry+1xT1Marksman | defender | 78 | vulcanus_deterministic |  |
| ColonelMuller_2v2_T1Inf+T1LanvT1Inf+T1MM_Gatot_Gatot+Vulcanus_20260714_004535 | 1xT1Infantry+1xT1Lancer v 1xT1Infantry+1xT1Marksman | defender | None | vulcanus_deterministic | no_turn_clock |
| ColonelMuller_2v2_T1Inf+T1MMvT1Inf+T1MM_Gatot+NoMMHero_Gatot+Vulcanus_20260714_003822 | 1xT1Infantry+1xT1Marksman v 1xT1Infantry+1xT1Marksman | defender | None | vulcanus_deterministic | no_turn_clock |
| ColonelMuller_3v2_T1Inf+2T1MMvT1Inf+T1MM_Gatot+NoMMHero_Gatot+Vulcanus_20260714_003848 | 1xT1Infantry+2xT1Marksman v 1xT1Infantry+1xT1Marksman | defender | None | vulcanus_deterministic | no_turn_clock |
| ColonelMuller_4v2_T1Inf+3T1MMvT1Inf+T1MM_Gatot+NoMMHero_Gatot+Vulcanus_20260714_003911 | 1xT1Infantry+3xT1Marksman v 1xT1Infantry+1xT1Marksman | defender | None | vulcanus_deterministic | no_turn_clock |
| ColonelMuller_5v2_T1Inf+4T1MMvT1Inf+T1MM_Gatot+NoMMHero_Gatot+Vulcanus_20260714_004940 | 1xT1Infantry+4xT1Marksman v 1xT1Infantry+1xT1Marksman | defender | None | vulcanus_deterministic | no_turn_clock |
| ColonelMuller_6v2_T1Inf+5T1MMvT1Inf+T1MM_Gatot+NoMMHero_Gatot+Vulcanus_20260714_003939 | 1xT1Infantry+5xT1Marksman v 1xT1Infantry+1xT1Marksman | defender | None | vulcanus_deterministic | no_turn_clock |

### MuellerAlpaca (32 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| Alpaca_1v1_FC1T1LanvT1Lan_Gordonlvl64_Gordonlvl51_20260719_122337 | 1xT1Lancer v 1xT1Lancer | attacker | 21 | gordon_deterministic |  |
| Alpaca_1v1_T1MMFC1vT1InfFC1_Vulcanus_Gatot_20260713_105103 | 1xT1Marksman v 1xT1Infantry | attacker | 102 | vulcanus_deterministic |  |
| Alpaca_3v1_FC1T6MMvT1Inf_Vulcanus_GatotAurad_20260719_120930 | 3xT6Marksman v 1xT1Infantry | attacker | 4 | vulcanus_deterministic |  |
| LabRat_32v1_T3MMvT1Inf_NoAttackerHero_Gatotlvl1_20260712_213727 | 32xT3Marksman v 1xT1Infantry | defender | 1500 | clean |  |
| LabRat_33v1_T3MMvT1Inf_NoAttackerHero_Gatotlvl1_20260712_213849 | 33xT3Marksman v 1xT1Infantry | attacker | 186 | clean |  |
| LabRat_66v1_T3LanvT1Inf_NoAttackerHero_Gatotlvl1_20260712_214434 | 66xT3Lancer v 1xT1Infantry | defender | 1500 | clean |  |
| LabRat_67v1_T3LanvT1Inf_NoAttackerHero_Gatotlvl1_20260712_214455 | 67xT3Lancer v 1xT1Infantry | attacker | 334 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+194.1D+172.2L+122.0H+118.7_DefInfA+514.1D+506.9L+115.0H+114.1_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_150803 | 1xT1Infantry v 1xFC1T1Infantry | defender | 132 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+229.4L+122.0H+156.6_DefInfA+514.1D+506.9L+115.0H+114.1_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_151512 | 1xT1Infantry v 1xFC1T1Infantry | defender | 187 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+229.4L+126.4H+123.6_DefInfA+514.1D+506.9L+115.0H+114.1_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_151159 | 1xT1Infantry v 1xFC1T1Infantry | defender | 163 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+268.4L+122.0H+118.7_DefInfA+514.1D+506.9L+115.0H+114.1_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_151839 | 1xT1Infantry v 1xFC1T1Infantry | defender | 178 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+268.4L+122.0H+118.7_DefInfA+514.1D+506.9L+172.3H+114.1_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_152106 | 1xT1Infantry v 1xFC1T1Infantry | defender | 141 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+282.7L+122.0H+118.7_DefInfA+514.1D+506.9L+172.3H+114.1_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_152248 | 1xT1Infantry v 1xFC1T1Infantry | defender | 146 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+284.4L+122.0H+118.7_DefInfA+514.1D+506.9L+172.3H+114.1_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_152350 | 1xT1Infantry v 1xFC1T1Infantry | defender | 147 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+284.4L+122.0H+156.6_DefInfA+514.1D+506.9L+109.7H+109.3_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_152607 | 1xT1Infantry v 1xFC1T1Infantry | defender | 223 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+284.4L+122.0H+156.6_DefInfA+514.1D+506.9L+109.7H+109.3_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_152719 | 1xT1Infantry v 1xFC1T1Infantry | defender | 232 | clean | other_hero_present |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+284.4L+122.0H+156.6_DefInfA+514.1D+506.9L+109.7H+109.3_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_152939 | 1xT1Infantry v 1xFC1T1Infantry | defender | 232 | clean | other_hero_present |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+284.4L+122.0H+156.6_DefInfA+514.1D+506.9L+109.7H+109.3_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_154616 | 1xT1Infantry v 1xFC1T1Infantry | defender | 237 | clean | other_hero_present |
| MuellerAlpaca_1v1_T1InfvFC1T1Inf_AttInfA+251.3D+284.4L+122.0H+156.6_DefInfA+514.1D+506.9L+172.3H+114.1_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_152449 | 1xT1Infantry v 1xFC1T1Infantry | defender | 172 | clean |  |
| MuellerAlpaca_1v1_T1InfvFC1T6MM_AttInfA+481.0D+481.7L+112.0H+108.7_DefMMA+1049.5D+1039.3L+247.2H+150.6_Gatot_Vulcanus_20260718_164811 | 1xT1Infantry v 1xT6Marksman | defender | 6 | vulcanus_deterministic |  |
| MuellerAlpaca_1v1_T1InfvFC1T6MM_AttInfA+481.0D+481.7L+112.0H+108.7_DefMMA+176.2D+166.0L+129.1H+129.0_Gatot_NoDefenderHero_20260718_162413 | 1xT1Infantry v 1xT6Marksman | attacker | 150 | clean |  |
| MuellerAlpaca_1v1_T2InfvFC1T1Inf_AttInfA+194.1D+221.4L+122.0H+118.7_DefInfA+514.1D+506.9L+109.7H+109.3_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_154739 | 1xT2Lancer v 1xFC1T1Infantry | defender | 66 | clean |  |
| MuellerAlpaca_1v1_T2InfvFC1T1Inf_AttInfA+194.1D+221.4L+122.0H+118.7_DefInfA+514.1D+506.9L+109.7H+109.3_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_154928 | 1xT2Lancer v 1xFC1T1Infantry | defender | 79 | clean |  |
| MuellerAlpaca_1v1_T6InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+176.2D+169.0L+109.7H+109.3_NoAttackerHero_AlpacaFC1T1VulcanusNoGatot_20260718_161706 | 1xT6Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic |  |
| MuellerAlpaca_1v1_T7InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+176.2D+169.0L+109.7H+109.3_NoAttackerHero_AlpacaFC1T1Vulcanus_20260718_235302 | 1xT7Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic |  |
| MuellerAlpaca_1v1_T7InfvFC1T1Inf_AttInfA+194.1D+172.2L+122.0H+118.7_DefInfA+514.1D+506.9L+115.0H+114.1_Gatotlvl1_AlpacaFC1T1_NoDefenderHero_20260712_151127 | 1xT7Infantry v 1xFC1T1Infantry | defender | 599 | clean |  |
| MuellerAlpaca_1v1_T7InfvFC1T1Inf_GatotAurad_AlpacaFC1T1Vulcanus_20260719_121104 | 1xT7Infantry v 1xT1Infantry | attacker | 37 | vulcanus_deterministic |  |
| MuellerAlpaca_1v1_T7InfvFC1T1Inf_Gordonlvl51_AlpacaFC1T1Vulcanus_20260719_121239 | 1xT7Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic |  |
| MuellerAlpaca_204v1_T6LanvFC1T1Inf_AttLanA+179.1D+169.2L+105.3H+102.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_AlpacaGatotAurad_20260719_004328 | 204xT6Lancer v 1xT1Infantry | defender | 1500 | clean |  |
| MuellerAlpaca_205v1_T6LanvFC1T1Inf_AttLanA+179.1D+169.2L+105.3H+102.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_AlpacaGatotAurad_20260719_004208 | 205xT6Lancer v 1xT1Infantry | attacker | 575 | clean |  |
| MuellerMiniMart_1v1_T6InfvT1Inf_NoAttackerHero_Vulcanus_20260719_121806 | 1xT6Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic |  |
| RFJPlayer_1v1_T6MMvT1Inf_Vulcanus_Gatot_20260713_002605 | 1xT6Marksman v 1xT1Infantry | attacker | 6 | vulcanus_deterministic |  |

### MuellerAlpaca_Gatot_2v2 (16 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| ColonelMuller_1v2_T1InfvT1Inf+T1MM_Gatot_Gatot+Vulcanus_20260713_112033 | 1xT1Infantry v 1xT1Infantry+1xT1Marksman | defender | 78 | vulcanus_deterministic |  |
| ColonelMuller_1v2_T1MMvFC1T1Inf+FC1T1MM_NoHeroes_Gatot+Vulcanus_20260713_111936 | 1xT1Marksman v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 3 | vulcanus_deterministic | composition_from_setup_text |
| ColonelMuller_1v2_T1MMvT1Inf+T1MM_NoHeroes_Gatot+Vulcanus_20260713_112003 | 1xT1Infantry v 1xT1Infantry+1xT1Marksman | defender | 6 | vulcanus_deterministic | attacker_naked_corrected |
| ColonelMuller_2v2_2T1MMvFC1T1Inf+FC1T1MM_NoHeroes_Gatot+Vulcanus_20260713_115521 | 2xT1Marksman v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 3 | vulcanus_deterministic | composition_from_setup_text |
| ColonelMuller_2v2_T1Inf+T1MMvT1Inf+T1MM_Gatot+NoMMHero_Gatot+Vulcanus_20260713_112159 | 1xT1Infantry+1xT1Marksman v 1xT1Infantry+1xT1Marksman | defender | None | vulcanus_deterministic |  |
| MuellerAlpaca_2v2_2T1InfvFC1T1Inf_FC1T1MM_GatotvGatot_Vulcanus_20260713_112652 | 2xT1Infantry v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 90 | vulcanus_deterministic | lh_panel_uncaptured |
| manual_ladder_n3_inf | 3xT1Infantry v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 144 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |
| manual_ladder_n4_inf | 4xT1Infantry v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 198 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |
| manual_ladder_n5_inf | 5xT1Infantry v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 252 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |
| manual_mixed_1_infantry_10_lancer | 1xT1Infantry+10xT1Lancer v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 47 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |
| manual_mixed_1_infantry_2_lancer | 1xT1Infantry+2xT1Lancer v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 36 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |
| manual_mixed_1_infantry_3_lancer | 1xT1Infantry+3xT1Lancer v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 37 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |
| manual_mixed_1_infantry_4_lancer | 1xT1Infantry+4xT1Lancer v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 39 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |
| manual_mixed_1_infantry_5_lancer | 1xT1Infantry+5xT1Lancer v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 40 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |
| manual_mixed_2_naked_infantry | 2xT1Infantry v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 8 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |
| manual_mixed_3_naked_marksman | 3xT1Marksman v 1xFC1T1Infantry+1xFC1T1Marksman | defender | 5 | vulcanus_deterministic | manual_tier_assumed_T1,manual_no_panel_captured |

### MuellerAlpaca_Gatot_v4 (15 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| MuellerAlpaca_v4_R01_1v1_T1LanvFC1T1Inf_AttLanA+179.1D+160.2L+105.3H+102.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_233158 | 1xT1Lancer v 1xFC1T1Infantry | defender | 37 | clean |  |
| MuellerAlpaca_v4_R02_1v1_T1LanvFC1T1Inf_AttLanA+233.4D+214.5L+105.3H+102.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_233303 | 1xT1Lancer v 1xFC1T1Infantry | defender | 44 | clean |  |
| MuellerAlpaca_v4_R03_1v1_T1LanvFC1T1Inf_AttLanA+233.4D+214.5L+105.3H+125.8_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_233326 | 1xT1Lancer v 1xFC1T1Infantry | defender | 49 | clean |  |
| MuellerAlpaca_v4_R04_1v1_T1LanvFC1T1Inf_AttLanA+233.4D+214.5L+105.3H+151.0_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_233403 | 1xT1Lancer v 1xFC1T1Infantry | defender | 55 | clean |  |
| MuellerAlpaca_v4_R05_1v1_T1MMvFC1T1Inf_AttMMA+236.3D+222.4L+121.2H+118.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_233503 | 1xT1Marksman v 1xFC1T1Infantry | defender | 40 | clean | base_mismatch |
| MuellerAlpaca_v4_R06_1v1_T1MMvFC1T1Inf_AttMMA+179.1D+165.2L+121.2H+118.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_233441 | 1xT1Marksman v 1xFC1T1Infantry | defender | 33 | clean | base_mismatch |
| MuellerAlpaca_v4_R07_1v1_T1MMvFC1T1Inf_AttMMA+236.3D+222.4L+121.2H+118.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_233503 | 1xT1Marksman v 1xFC1T1Infantry | defender | 40 | clean | base_mismatch |
| MuellerAlpaca_v4_R08_1v1_T1MMvFC1T1Inf_AttMMA+236.3D+222.4L+121.2H+122.9_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_233900 | 1xT1Marksman v 1xFC1T1Infantry | defender | 41 | clean | base_mismatch |
| MuellerAlpaca_v4_R09_1v1_T1MMvFC1T1Inf_AttMMA+236.3D+222.4L+121.2H+183.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_234044 | 1xT1Marksman v 1xFC1T1Infantry | defender | 52 | clean | base_mismatch |
| MuellerAlpaca_v4_R10_1v1_T1MMvFC1T1Inf_AttMMA+179.1D+167.7L+121.2H+118.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_234345 | 1xT1Marksman v 1xFC1T1Infantry | defender | 33 | clean | base_mismatch |
| MuellerAlpaca_v4_R11_1v1_T1LanvFC1T1Inf_AttLanA+179.1D+162.7L+105.3H+102.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_234350 | 1xT1Lancer v 1xFC1T1Infantry | defender | 37 | clean |  |
| MuellerAlpaca_v4_R12_1v1_T1LanvFC1T1Inf_AttLanA+179.1D+169.2L+105.3H+102.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_234423 | 1xT1Lancer v 1xFC1T1Infantry | defender | 38 | clean |  |
| MuellerAlpaca_v4_R13_1v1_T1MMvFC1T1Inf_AttMMA+179.1D+174.2L+121.2H+118.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_234429 | 1xT1Marksman v 1xFC1T1Infantry | defender | 34 | clean | base_mismatch |
| MuellerAlpaca_v4_R14_1v1_T1LanvFC1T1Inf_AttLanA+233.4D+223.5L+105.3H+151.0_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_234459 | 1xT1Lancer v 1xFC1T1Infantry | defender | 56 | clean |  |
| MuellerAlpaca_v4_R15_1v1_T1MMvFC1T1Inf_AttMMA+236.3D+231.4L+121.2H+118.6_DefInfA+514.1D+506.9L+109.7H+109.3_NoAttackerHero_Gatotlvl1_20260712_234502 | 1xT1Marksman v 1xFC1T1Infantry | defender | 41 | clean | base_mismatch |

### MuellerAlpaca_Gatot_v5 (9 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| MuellerAlpaca_v5_R01_1v1_T2InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+537.1D+529.9L+119.7H+119.3_NoAttackerHero_Gatotlvl1_20260713_012528 | 1xT2Infantry v 1xFC1T1Infantry | defender | 182 | clean |  |
| MuellerAlpaca_v5_R02_1v1_T4InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+537.1D+529.9L+119.7H+119.3_NoAttackerHero_Gatotlvl1_20260713_012619 | 1xT4Infantry v 1xFC1T1Infantry | defender | 332 | clean | base_mismatch |
| MuellerAlpaca_v5_R03_1v1_T5InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+537.1D+529.9L+119.7H+119.3_NoAttackerHero_Gatotlvl1_20260713_012641 | 1xT5Infantry v 1xFC1T1Infantry | defender | 398 | clean | base_mismatch |
| MuellerAlpaca_v5_R04_1v1_T6InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+537.1D+529.9L+119.7H+119.3_NoAttackerHero_Gatotlvl1_20260713_012651 | 1xT6Infantry v 1xFC1T1Infantry | defender | 469 | clean | base_mismatch |
| MuellerAlpaca_v5_R05_1v1_T3InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+537.1D+529.9L+119.7H+119.3_NoAttackerHero_Gatotlvl1_20260713_012912 | 1xT3Infantry v 1xFC1T1Infantry | defender | 255 | clean | base_mismatch |
| MuellerAlpaca_v5_R06_1v1_T7InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+537.1D+529.9L+119.7H+119.3_NoAttackerHero_Gatotlvl1_20260713_012716 | 1xT7Infantry v 1xFC1T1Infantry | defender | 554 | clean | base_mismatch |
| MuellerAlpaca_v5_R07_1v1_T8InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+537.1D+529.9L+119.7H+119.3_NoAttackerHero_Gatotlvl1_20260713_012721 | 1xT8Infantry v 1xFC1T1Infantry | defender | 653 | clean | base_mismatch |
| MuellerAlpaca_v5_R08_1v1_T9InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+537.1D+529.9L+119.7H+119.3_NoAttackerHero_Gatotlvl1_20260713_012734 | 1xT9Infantry v 1xFC1T1Infantry | defender | 771 | clean | base_mismatch |
| MuellerAlpaca_v5_R09_1v1_T10InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+537.1D+529.9L+119.7H+119.3_NoAttackerHero_Gatotlvl1_20260713_012738 | 1xT10Infantry v 1xFC1T1Infantry | defender | 909 | clean | base_mismatch |

### NanoMart (70 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| NanoMart_100_NoHero | 100xT6Infantry v 200xT6Infantry | defender | None | clean |  |
| NanoMart_100_SeoYoonlvl1 | 100xT6Infantry v 200xT6Infantry | defender | None | clean |  |
| NanoMart_100_SeoYoonlvl2 | 100xT6Infantry v 200xT6Infantry | defender | None | clean |  |
| NanoMart_100_SeoYoonlvl3 | 100xT6Infantry v 200xT6Infantry | defender | None | clean |  |
| NanoMart_100_SeoYoonlvl3_Vulcanus | 100xT6Infantry v 200xT6Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 210-210) |
| NanoMart_100_Vulcanus | 100xT6Infantry v 200xT6Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 205-207) |
| NanoMart_10v10_SeoYoonlvl3_Vulcanus | 10xT6Infantry v 10xT6Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 400-402) |
| NanoMart_1v1_T1InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 264-264) |
| NanoMart_1v1_T1InfvT1Lan_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Lancer | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 79-81) |
| NanoMart_1v1_T1InfvT1MM_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Marksman | defender | None | vulcanus_deterministic | band_rederived_phase3(was 7-9) |
| NanoMart_1v1_T1InfvT6Inf_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT6Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 67-69) |
| NanoMart_1v1_T1LanvT1Lan_SeoYoonlvl3_Vulcanus | 1xT1Lancer v 1xT1Lancer | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 30-30) |
| NanoMart_1v1_T1LanvT1MM_SeoYoonlvl3_Vulcanus | 1xT1Lancer v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 79-81) |
| NanoMart_1v1_T1MMvT1Inf_NoAttackerHero_Vulcanus | 1xT1Marksman v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 67-69) |
| NanoMart_1v1_T1MMvT1Lan_NoAttackerHero_Vulcanus | 1xT1Marksman v 1xT1Lancer | defender | None | vulcanus_deterministic | band_rederived_phase3(was 19-21) |
| NanoMart_1v1_T1MMvT1MM_VulcanusVsVulcanus | 1xT1Marksman v 1xT1Marksman | defender | None | vulcanus_deterministic | band_rederived_phase3(was 12-12) |
| NanoMart_1v1_T2InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT2Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 175-177) |
| NanoMart_1v1_T2InfvT2Inf_SeoYoonlvl3_Vulcanus | 1xT2Infantry v 1xT2Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 265-267) |
| NanoMart_1v1_T3InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT3Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 126-126) |
| NanoMart_1v1_T3InfvT3Inf_SeoYoonlvl3_Vulcanus | 1xT3Infantry v 1xT3Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 265-267) |
| NanoMart_1v1_T4InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT4Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 96-96) |
| NanoMart_1v1_T5InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT5Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 79-81) |
| NanoMart_1v1_T6InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT4Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 96-96) |
| NanoMart_1v1_T6InfvT6Inf_SeoYoonlvl3_Vulcanus | 1xT6Infantry v 1xT6Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 264-264) |
| NanoMart_1v2_T1InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 2xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 192-192) |
| NanoMart_1v2_T1InfvT1Lan_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 2xT1Lancer | defender | None | vulcanus_deterministic | band_rederived_phase3(was 61-63) |
| NanoMart_1v2_T1LanvT1Inf_SeoYoonlvl3_Vulcanus | 1xT1Lancer v 2xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 55-57) |
| NanoMart_1v2_T1LanvT1Lan_SeoYoonlvl3_Vulcanus | 1xT1Lancer v 2xT1Lancer | defender | None | vulcanus_deterministic | band_rederived_phase3(was 19-21) |
| NanoMart_1v2_T1MMvT1MM_VulcanusVsVulcanus | 1xT1Marksman v 2xT1Marksman | defender | None | vulcanus_deterministic | band_rederived_phase3(was 7-9) |
| NanoMart_200_NoHero | 200xT6Infantry v 200xT6Infantry | attacker | None | clean |  |
| NanoMart_200_SeoYoonlvl3 | 200xT6Infantry v 200xT6Infantry | attacker | None | clean |  |
| NanoMart_200_Vulcanus | 200xT6Infantry v 200xT6Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 379-381) |
| NanoMart_250_NoHero | 250xT6Infantry v 200xT6Infantry | attacker | None | clean |  |
| NanoMart_250_SeoYoonlvl3 | 250xT6Infantry v 200xT6Infantry | attacker | None | clean |  |
| NanoMart_250_Vulcanus | 250xT6Infantry v 200xT6Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 355-357) |
| NanoMart_2v1_T1InfvT1Inf_SeoYoonlvl3_Vulcanus | 2xT1Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 186-186) |
| NanoMart_2v1_T1InfvT1Lan_SeoYoonlvl3_Vulcanus | 2xT1Infantry v 1xT1Lancer | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 55-57) |
| NanoMart_2v1_T1LanvT1Inf_SeoYoonlvl3_Vulcanus | 2xT1Lancer v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 61-63) |
| NanoMart_2v1_T1LanvT1Lan_SeoYoonlvl3_Vulcanus | 2xT1Lancer v 1xT1Lancer | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 19-21) |
| NanoMart_2v1_T1LanvT1MM_SeoYoonlvl3_Vulcanus | 2xT1Lancer v 1xT1Marksman | defender | None | vulcanus_deterministic | band_rederived_phase3(was 6-6) |
| NanoMart_2v1_T1MMvT1MM_SeoYoonlvl3_Vulcanus | 2xT1Marksman v 1xT1Marksman | defender | None | vulcanus_deterministic | band_rederived_phase3(was 7-9) |
| NanoMart_300_NoHero | 300xT6Infantry v 200xT6Infantry | attacker | None | clean |  |
| NanoMart_300_SeoYoonlvl3 | 300xT6Infantry v 200xT6Infantry | attacker | None | clean |  |
| NanoMart_300_Vulcanus | 300xT6Infantry v 200xT6Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 295-297) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Att+10A+10L_Def+10A+10D+10H_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 244-246) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Att+10A+10L_Def+10A+20D+10H_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 241-243) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Att+10A+10L_Def+10A+20D_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 265-267) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Att+10A+10L_Def+10D+10H_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 262-264) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Att+10L_Def+10A+20D_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 241-243) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Att+10L_Def+10D+10H_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 268-270) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Att+10L_Def+10D_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 262-264) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Def+10A+10D_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 241-243) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Def+10A+20D+10H_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 241-243) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Def+10A+20D_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 241-243) |
| NanoMart_Exp4_1v1_T1InfvT1Inf_Def+10D_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 268-270) |
| NanoMart_SetA_1v1_T1InfvT1Inf_Vulcanus_SeoYoonlvl3 | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 262-264) |
| NanoMart_SetA_1v1_T3InfvT2Inf_SeoYoonlvl3_Vulcanus | 1xT3Infantry v 1xT2Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 187-189) |
| NanoMart_SetA_1v1_T4InfvT2Inf_SeoYoonlvl3_Vulcanus | 1xT4Infantry v 1xT2Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 142-144) |
| NanoMart_SetA_1v1_T5InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT5Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 79-81) |
| NanoMart_SetA_1v1_T5InfvT2Inf_SeoYoonlvl3_Vulcanus | 1xT5Infantry v 1xT2Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 118-120) |
| NanoMart_SetA_1v1_T6InfvT2Inf_SeoYoonlvl3_Vulcanus | 1xT6Infantry v 1xT2Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 100-102) |
| NanoMart_SetA_1v1_T6InfvT2Inf_SeoYoonlvl3_Vulcanus_Duplicate2 | 1xT6Infantry v 1xT2Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 100-102) |
| NanoMart_SetB_1v1_T1InfvT1Inf_NoAttackerHero_Vulcanus | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 268-270) |
| NanoMart_SetB_1v1_T1InfvT1Inf_Vulcanus_SeoYoonlvl3 | 1xT1Infantry v 1xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 262-264) |
| NanoMart_SetB_1v1_T1LanvT1Lan_NoAttackerHero_Vulcanus | 1xT1Lancer v 1xT1Lancer | defender | None | vulcanus_deterministic | band_rederived_phase3(was 28-30) |
| NanoMart_SetC_1v3_T1InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 3xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 154-156) |
| NanoMart_SetC_1v5_T1InfvT1Inf_SeoYoonlvl3_Vulcanus | 1xT1Infantry v 5xT1Infantry | defender | None | vulcanus_deterministic | band_rederived_phase3(was 118-120) |
| NanoMart_SetC_2v2_T1InfvT1Inf_SeoYoonlvl3_Vulcanus | 2xT1Infantry v 2xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 316-318) |
| NanoMart_SetC_2v2_T1LanvT1Lan_SeoYoonlvl3_Vulcanus | 2xT1Lancer v 2xT1Lancer | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 34-36) |
| NanoMart_SetC_3v1_T1InfvT1Inf_SeoYoonlvl3_Vulcanus | 3xT1Infantry v 1xT1Infantry | attacker | None | vulcanus_deterministic | band_rederived_phase3(was 151-153) |

### Norah_Ahmose_2026-09-29 (10 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| A01_minimart_v_ColonelMueller_1v3_T6InfvT1Inf_Gatot_1xAhmose_CaptainS1L1_20260929_223817 | 1xT6Infantry v 3xT1Infantry | attacker | 673 | clean | other_hero_present |
| A02_minimart_v_ColonelMueller_1v3_T6InfvT1Inf_Gatot_2xAhmose_CaptainS1L1_1JoinersS1L1_20260929_223927 | 1xT6Infantry v 3xT1Infantry | attacker | 673 | clean | other_hero_present |
| A03_minimart_v_nanomart_1v3_T6InfvT1Inf_Gatot_3xAhmose_CaptainS1L1_2JoinersS1L1_20260929_224112 | 1xT6Infantry v 3xT1Infantry | attacker | 673 | clean | other_hero_present |
| A04_minimart_v_ColonelMueller_1v3_T6InfvT1Inf_Gatot_NoDefenderHero_20260929_224433 | 1xT6Infantry v 3xT1Infantry | attacker | 458 | clean |  |
| A05_minimart_v_ColonelMueller_1v3_T6InfvT1Inf_Gatot_3xAhmose_CaptainS1L2_2JoinersS1L1_20260929_224639 | 1xT6Infantry v 3xT1Infantry | attacker | 705 | clean | other_hero_present |
| A06_minimart_v_nanomart_1v3_T6InfvT1Inf_Gatot_1xAhmose_CaptainS1L2_20260929_224803 | 1xT6Infantry v 3xT1Infantry | attacker | 705 | clean | other_hero_present |
| N01_MartysOtherFarm_v_MartysAssistant_1v3_T1InfvT1Inf_Gatot_NoDefenderHero_20260929_222742 | 1xT1Infantry v 3xT1Infantry | attacker | 281 | clean |  |
| N02_MartysOtherFarm_v_MartysAssistant_1v3_T1InfvT1Inf_Gatot_1xNorah_CaptainS1L1_20260929_222851 | 1xT1Infantry v 3xT1Infantry | attacker | 289 | clean | other_hero_present |
| N03_MartysOtherFarm_v_MartysAssistant_1v3_T1InfvT1Inf_Gatot_2xNorah_CaptainS1L1_1JoinersS1L1_20260929_222947 | 1xT1Infantry v 3xT1Infantry | attacker | 297 | clean | other_hero_present |
| N04_MartysOtherFarm_v_MartysAssistant_1v3_T1InfvT1Inf_Gatot_3xNorah_CaptainS1L1_2JoinersS1L1_20260929_223104 | 1xT1Infantry v 3xT1Infantry | attacker | 306 | clean | other_hero_present |

### PvPLadder_v9_2026-07-04 (10 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| v9_10000v10000_T10Inf+T6MMvT7Inf+T6MM_Bradley_20260704_194827 | 5000xT10Infantry+5000xT6Marksman v 5000xT7Infantry+5000xT6Marksman | attacker | None | clean | other_hero_present,panel_not_captured |
| v9_4000v3000_T10Inf+T6MMvT7Inf+T6MM_Bradley_20260704_194608 | 2000xT10Infantry+2000xT6Marksman v 1500xT7Infantry+1500xT6Marksman | attacker | None | clean | other_hero_present,panel_not_captured |
| v9_6000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley_20260704_194720 | 3000xT10Infantry+3000xT6Marksman v 3000xT7Infantry+3000xT6Marksman | attacker | None | clean | other_hero_present,panel_not_captured |
| v9b_10000v16000_T10Inf+T6MMvT7Inf+T6MM_Bradley | 5000xT10Infantry+5000xT6Marksman v 8000xT7Infantry+8000xT6Marksman | attacker | None | clean | other_hero_present,panel_not_captured |
| v9b_10000v3000_T10Inf+T6MMvT7Inf+T6MM_Bradley | 5000xT10Infantry+5000xT6Marksman v 1500xT7Infantry+1500xT6Marksman | attacker | None | clean | other_hero_present,panel_not_captured |
| v9b_10000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley | 5000xT10Infantry+5000xT6Marksman v 3000xT7Infantry+3000xT6Marksman | attacker | None | clean | other_hero_present,panel_not_captured |
| v9c_16000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley | 8000xT10Infantry+8000xT6Marksman v 3000xT7Infantry+3000xT6Marksman | attacker | None | clean | other_hero_present,panel_not_captured |
| v9c_20000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley | 10000xT10Infantry+10000xT6Marksman v 3000xT7Infantry+3000xT6Marksman | attacker | None | clean | other_hero_present,panel_not_captured |
| v9c_3000v6000_T10Inf+T6MMvT7Inf+T6MM_Bradley | 1500xT10Infantry+1500xT6Marksman v 3000xT7Infantry+3000xT6Marksman | attacker | None | clean | other_hero_present,panel_not_captured |
| v9c_7500v6000_T10Inf+T6Lan+T6MMvT7Inf+T6MM_HeroNotRecorded | 3000xT10Infantry+1500xT6Lancer+3000xT6Marksman v 3000xT7Infantry+3000xT6Marksman | attacker | None | clean | no_turn_clock,panel_not_captured |

### Vulcanus_TrueStrike_2026-10-01 (6 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| V01_minimart_v_MartysOtherFarm_2v2_T6Inf+T1MMvT1Inf_Gatot+VulcanusS3L1_2xGatot_20261001_123635 | 1xT6Infantry+1xT1Marksman v 2xT1Infantry | attacker | 833 | vulcanus_deterministic |  |
| V02_minimart_v_MartysOtherFarm_2v2_T6Inf+T1MMvT1Inf_Gatot+VulcanusS3L1_1xGatot_20261001_123852 | 1xT6Infantry+1xT1Marksman v 2xT1Infantry | attacker | 510 | vulcanus_deterministic |  |
| V03_minimart_v_MartysOtherFarm_2v2_T6Inf+T1MMvT1Inf_Gatot+VulcanusS3L1_NoDefenderHero_20261001_123938 | 1xT6Infantry+1xT1Marksman v 2xT1Infantry | attacker | 12 | vulcanus_deterministic |  |
| V04_minimart_v_nanomart_2v2_T6Inf+T1MMvT1Inf_Gatot+VulcanusS3L1_1xGatotNanomartS1only_20261001_123755 | 1xT6Infantry+1xT1Marksman v 2xT1Infantry | attacker | 22 | vulcanus_deterministic |  |
| V05_minimart_v_MartysOtherFarm_2v2_T6Inf+T1MMvT1Inf_Gatot+VulcanusS3L2_2xGatot_20261001_124857 | 1xT6Infantry+1xT1Marksman v 2xT1Infantry | attacker | 255 | vulcanus_deterministic |  |
| V06_minimart_v_MartysOtherFarm_2v2_T6Inf+T1MMvT1Inf_Gatot+VulcanusS3L3_2xGatot_20261001_125108 | 1xT6Infantry+1xT1Marksman v 2xT1Infantry | attacker | 138 | vulcanus_deterministic |  |

### legacy (1 rows)

| id | matchup | winner | turns | determinism | flags |
|---|---|---|---|---|---|
| exp0_beast | 20000xTNoneInfantry v ? | defender | None | legacy_unverified |  |
