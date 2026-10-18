# Analytical Agent Hand-Off: Five Newly Collected Lab Reports

Please analyse only the new increment B00027, B00028, B00029, B00030 and B00031 in:
E:\WOS\Battle Simulator\wos_sim\data\experiments\Lab tests for the eight open gaps

Read README.md, INCREMENT_INDEX_2026-10-18_094135.csv, the five canonical v2 JSON files below, and sources/increments/2026-10-18_094135/CANONICAL_CHECKS.json. Full raw OCR, source manifests, manual facts, fixed last-hour creation-time selection and a snapshot of experiment sheet version 7 are in that increment folder.

- B00027: 1A-2_AARon_v_ColonelMueller_Five_FC7_T11MM_vs_5000_T1Inf_20261017_120359_B00027.json
- B00028: 1D-R1_Marty_v_ColonelMueller_FC10_T11MM_vs_Mueller5000_Gatot222_20261018_093102_B00028.json
- B00029: 1D-R2_Marty_v_ColonelMueller_FC10_T12MM_vs_Mueller5000_Gatot222_20261018_093240_B00029.json
- B00030: 6-1_Marty_v_ColonelMueller_FC10_T12InfPlusMM_Gatot555_NormalAttack_vs_5000_T1Inf_20261018_094914_B00030.json
- B00031: 6-2_Marty_v_ColonelMueller_FC10_T12InfPlusMM_Gatot555_NormalAttack_vs_500_T1Inf_20261018_095107_B00031.json

OCR work completed: 21 current-manifest screenshots, 120 displayed stat values, both sides' casualties/troop class/tier/FC, all visible hero and troop-skill counters, shown special bonuses, source hashes and context provenance. The prior 22 reports were not re-OCRed or overwritten. Existing comparison rows were preserved; new rows were appended. Canonical validation and the corpus refresh are recorded in FINAL_VERIFICATION.json. B00030/B00031 were replaced during ingestion; only their corrected S0005-S0009 are canonical sources, not the superseded no-Gatot captures.

Findings for your analysis:
1. B00027 completes 1A-2: 5 FC7 T11 Marksmen vs Mueller 5000 ordinary T1 Infantry + Gatot 2/2/2. Defender Gatot S2=79; Mueller injured/light/survivors=56/104/4840. Battle occurred 2026-10-17 12:03:59 despite collection today. Compare the existing B00002 canonical JSON (T10, count 67) without re-OCR; compare all panels rather than assuming they are equal.
2. B00028/B00029 are the 1D redo against Mueller, not Garvey. One no-hero FC10 T11/T12 Marksman attacks Mueller 5000 ordinary T1 Infantry with Gatot 2/2/2. S2 counts 284/374; Mueller injured 464/1148, light 859/2131, survivors 3677/1721. All 24 displayed stats match between the two; independently checked. Attrition matters. B00029 Starfire Lv3 and activation count 1 are recorded.
3. B00030/B00031 are corrected NORMAL ATTACKS (owner confirmed), with whale Gatot Lv80, generation S8, five visible stars, skills 5/5/5 (owner confirmed), not Mueller 2/2/2. Each attacker fields 1 FC10 T12 Infantry + 1 FC10 T12 Marksman, both survive. Defender has no hero, 5000 then 500 ordinary T1 Infantry, not the planned 2500 in battle 2. Attacker Gatot S2=158/20; the first clears the 150-turn gate. Count ladder is 10:1, not 2:1. Attacker kills 1750/175 are printed in participant headers; injured 0. Indomitable Wall/Starfire both Lv3; Triggered 1 is not a ramp-stack count. Assess Starfire outside a rally carefully; chance procs and nonlinear attrition mean a single duration ratio is not definitive proof.
4. Special-bonus popup absent in B00029 and B00031; do not carry from adjacent reports. Participant kills remain null in B00027-B00029, while B00030/B00031 have complete headers but no expanded rows. States and uncertain Mueller stars remain null. Local-catalog skill definitions are labeled separately from screenshot evidence. Read every missing field and suspicion.
5. All five are Type 2. The deterministic corpus rows must remain unchanged. Use repeated samples/distribution checks, not exact-fit calibration from a single random fight. The only corpus-builder edit was registering the missing 6- prefix.

Use the corpus index for deterministic historical retrieval. Explain what these five observations do and do not resolve, distinguish planned tests from actual setups, and identify any minimum repeat screenshots needed. Do not silently impute nulls, change production files or alter simulator mechanics as part of this review.
