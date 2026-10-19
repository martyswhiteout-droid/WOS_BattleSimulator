# Analytical Agent Hand-Off: Round 3, 19 October 2026

Please analyse only these newly ingested reports:
B00032, B00033, B00035, B00036, B00037, B00038, B00039, B00040, B00041, B00042, B00043, B00044, B00045, B00046, B00047, B00048, B00049

Canonical output folder:
E:\WOS\Battle Simulator\wos_sim\data\experiments\Lab tests for the eight open gaps

Start with README.md, INCREMENT_INDEX_2026-10-19.csv, REPORT_INDEX.csv and sources/increments/2026-10-19/CANONICAL_CHECKS.json. Read the canonical v2 files below plus their missing fields/suspicions. Full raw OCR, source hashes, current manifests, manual transcriptions, audits, original instruction prompts, version-11 sheet and owner clarifications are in sources/increments/2026-10-19/.

- B00032 (8D-R): 8D-R_ColonelMueller_v_MrGarvey_Mia3_ThreeClasses_Minimart_T1Lancer_20261019_174751_B00032.json
- B00033 (1E-1): 1E-1_Marty_v_ColonelMueller_FC10_T10MM_NoHero_vs_5000_T1Inf_Gatot222_20261019_175336_B00033.json
- B00035 (1E-2): 1E-2_Marty_v_ColonelMueller_FC10_T11MM_NoHero_vs_5000_T1Inf_Gatot222_20261019_175437_B00035.json
- B00036 (1F-1): 1F-1_Marty_v_ColonelMueller_FC10_T12InfPlusT10MM_Gatot555_vs_5000_T1Inf_NoHero_20261019_175722_B00036.json
- B00037 (1F-2): 1F-2_Marty_v_ColonelMueller_FC10_T12InfPlusT11MM_Gatot555_vs_5000_T1Inf_NoHero_20261019_175759_B00037.json
- B00038 (1F-3): 1F-3_Marty_v_ColonelMueller_FC10_T12InfPlusT12MM_Gatot555_vs_5000_T1Inf_NoHero_20261019_175840_B00038.json
- B00039 (1G-1): 1G-1_Marty_v_MrGarvey_FC10_T10Inf_One_Whale_NoHero_vs_Standard_RTS_HQ_Garrison_20261019_180139_B00039.json
- B00040 (1G-2): 1G-2_Marty_v_MrGarvey_FC10_T11Inf_One_Whale_NoHero_vs_Standard_RTS_HQ_Garrison_20261019_180323_B00040.json
- B00041 (1G-3): 1G-3_Marty_v_MrGarvey_FC10_T12Inf_One_Whale_NoHero_vs_Standard_RTS_HQ_Garrison_20261019_180435_B00041.json
- B00042 (1H-1): 1H-1_Marty_v_ColonelMueller_FC10_T12Inf_Plus_T10Lancer_Gatot555_NormalAttack_vs_5000_T1Inf_20261019_180953_B00042.json
- B00043 (1H-2): 1H-2_Marty_v_ColonelMueller_FC10_T12Inf_Plus_T11Lancer_Gatot555_NormalAttack_vs_5000_T1Inf_20261019_181037_B00043.json
- B00044 (1H-3): 1H-3_Marty_v_ColonelMueller_FC10_T12Inf_Plus_T12Lancer_Gatot555_NormalAttack_vs_5000_T1Inf_20261019_181113_B00044.json
- B00045 (1I-1): 1I-1_Marty_v_ColonelMueller_FC10_T10Lancer_NoHero_vs_5000_T1Inf_Gatot222_Killability_20261019_181828_B00045.json
- B00046 (1I-2): 1I-2_Marty_v_ColonelMueller_FC10_T11Lancer_NoHero_vs_5000_T1Inf_Gatot222_Killability_20261019_182234_B00046.json
- B00047 (1I-3): 1I-3_Marty_v_ColonelMueller_FC10_T12Lancer_NoHero_vs_5000_T1Inf_Gatot222_Killability_20261019_182424_B00047.json
- B00048 (3D): 3D_Alpaca_v_MrGarvey_Alpaca_FC1_T1Inf1000_Gatot333_20261019_181442_B00048.json
- B00049 (8E): 8E_ColonelMueller_v_MrGarvey_Three_Wayne4_Extra_JayKwalynn_T1Inf_20261019_182735_B00049.json

Work completed: 17 reports selected by collector creation date 2026-10-19 Asia/Shanghai, 73 current-manifest screenshots, all 408 displayed stat values, both sides' casualties, exact observed troop class/tier/FC, captains and joiners, explicit skill-level provenance and definitions, every captured hero/troop trigger and kill count, shown bonus popups and participant rows. Previous 27 canonical reports were not re-OCRed or overwritten. Existing comparison cells were preserved and corpus validation is recorded in FINAL_VERIFICATION.json.

Important interpretation constraints:
1. There is NO same-day standard/control battle. Martin explicitly said to flag the missing reference. Do not fabricate S0-5/S0-6, substitute a prior-day control as today's result, or infer the absence of the state buff merely because the sheet asked for a buff-free day. Historical B00003 comparisons are labeled17Oct. Inspect panels per battle.
2. B00032=8D-R Mia3 with minimart's added ordinary T1 Lancer: Gatot174; Aisling58/58 triggers, S3kills234. The required minimart expanded Lancer row was not supplied; Lancer-specific kills remain unknown. Mia hero Lv1 and skill3 are different quantities.
3. B00033/B00035=1E badge10 T10/T11 Marksman killability, Gatot251/301. B00036-B00038=1F mixed T12Inf + T10/T11/T12 MM hit ladder, Gatot241/216/162. B00039-B00041=1G T10/T11/T12 Infantry killability into Garvey RTS HQ, Gatot122/144/169. B00042-B00044=1H mixed T12Inf + T10/T11/T12 Lancer hit ladder, Gatot368/334/297. B00045-B00047=1I T10/T11/T12 Lancer killability, Gatot311/364/438. Use each file's exact casualties, panels, hero/troop proc kills and setup exceptions; do not treat a title as evidence.
Cross-day caution: B00038 repeats the T12Inf+T12MM setup of 18Oct B00030, but the whale's Attack/Defense panels also changed, not only the state Lethality buff. Do not attribute the duration difference solely to the buff. Today's all24 panels are independently transcribed. B00035 Lightly Injured is909 (visually checked), not an uncorrected OCR reading.
4. B00048=3D Alpaca FC1 T1 Infantry1000 with Gatot heroLv64, skills3/3/3; defender Garvey Gatot555/Aisling114. Both Gatot counters153; Aisling51/51 and S3kills51.
5. B00049=8E three Wayne firstskills4 (A A Ron, TaMouThee, JayKwalynn). Gatot152; Aisling50/50 and S3kills162. Fourth player JayKwalynn T1Inf FC8 is owner-confirmed, not read from the cropped class row. Header kills10 is printed; expanded per-class row remains missing. Participant totals14 troops/1750kills reconcile.
6. Multi-character defenses are RTS headquarters BUILDING GARRISONS, not encampments. Single-player defenses are encampments. Do not silently rewrite older location labels during analysis. Stats source and garrison captain must remain distinct where the screenshots differ.
7. Mueller Gatot222, whale Gatot555, Garvey Gatot555/Aisling114 and Alpaca Gatot333 are account-specific explicit contexts. No blanket skill-level assumption. S badges are generations, not stars. Troop rows below hero skills are not extra hero skills. T12 activation1 is not a battle duration or measured ramp-stack count.
8. B00048/S0003 and B00049/S0003 are intact duplicate stat panels, not special-bonus popups. Original-resolution QA and hashes confirmed this. Missing popup/participant/state/star values remain unknown. Read all flags and nulls; do not borrow a missing breakdown from an adjacent equal-stat panel.
9. Every new report is Type2. Use distributions or cautious sample-level comparisons, not exact-fit regression from a single random fight. Deterministic corpus rows were preserved; use the corpus index for deterministic historical retrieval. The older 18Oct loose-chat 8D source mentioned in the round3 prompt was NOT ingested because the direct request was today-only.

Explain which gaps these observations resolve and which remain confounded. Account for attrition, procs, changed panels and missing same-day reference. Identify any minimum additional screenshots or repeats needed. Do not invent null values, refit chance-based battles as deterministic, change simulator mechanics or production files as part of this review.
