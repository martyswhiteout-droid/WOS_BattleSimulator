LANCER-CAPTAIN SLOT BESIDE SEIGEL (INFANTRY) AND AISLING (MARKSMEN): KAROL, DOMINIC, URSAR, ESTRELLA AND FLORA
SvS 191 v 182, 10 to 11 October 2026. Report only. Nothing was fitted, and no engine, catalog, data, rules or test file was changed. Scratch scripts are in C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review (kit_encodings.py, row_arith.py, kit_products.py, slot_model.py, and slot_model_results.json).

1. VERDICT

Garrison (the 182 garrisons had 0 to 9 percent Lancers): I don't think Karol is a better garrison captain than Estrella or Flora.
- Both of them carry a garrison widget that is active in this role. Estrella's is Defender Attack +15 and Flora's is Defender Health +15. Karol's widget is a rally widget, so it does nothing in a garrison.
- Estrella S1 (enemy Defense -25) is a divisor of a measured kind, and it lands in a pile the two captains leave empty. Karol's S2 lands in the damage-dealt pile that Aisling S1 already fills.
- Flora S1 is a target factor of its own (x1.25 at face value).
- The rule arithmetic puts Estrella and Flora 15 to 22 percent ahead of Karol on the damage-times-toughness product. The army model puts them 10 to 16 percent ahead (MODEL).
- Garrison ranking: Estrella and Flora first (no evidence separates them), then Karol, then Ursar, then Dominic. Ursar and Dominic move up only if their Lancer-tied riders work for the whole side and the Lancers stay alive.

Rally (the 182 rallies had 2 to 12 percent Lancers): Karol is a sound pick.
- His whole kit works with no Lancers.
- In a Seigel / Aisling rally, the Lancer captain is the only possible source of a rally widget. Karol's Rally Attack +15 is visible in all six Karol rallies.
- Karol is clearly ahead of Dominic. The model gives Dominic minus 13 percent unless Dominic S2's poison covers the whole side.
- Karol is slightly ahead of Estrella: 0 to 4 percent in the model, and Estrella catches up at 10 percent Lancers and above.
- Karol is level with Flora and Ursar within the evidence:
  - Ursar's model edge is +12 to +14 percent if Ursar S3's rider covers every hit while Lancers live. It is +1 to +2 percent if the rider does not count. The reports show Ursar's Lancers stop attacking after 18 to 82 percent of the battle.
  - So I don't think Karol should have been a better rally pick than Ursar, and I can't say he was worse.
- Rally ranking: Karol, Ursar and Flora together (not decided between them), then Estrella just behind, then Dominic.

The battle record does not show that Karol won these battles. The winning sides also had far higher T12 troop-skill levels, more Marksmen, or more troops (section 7).

2. WHAT EACH ROW IS AND HOW IT IS ENCODED (level 5; texts from hero_skills.json, paraphrased; the exact wording is at heroes.<Hero>.skills[slot].effect)

Each row below gives the level-5 effect, then the lab-engine reading and its label, the production catalog row, and whether the row needs Lancers. The lab readings were printed by kit_encodings.py through lab_engine.heroes.lab_rows, channel_of and tied_classes.

Karol (Gen 12):
- S1, all troops damage taken -20, passive. Lab: own damage-taken divisor, pooled per class, MEASURED (the size is inside the Ahmose range). Catalog: Friend all-3 DT -20. Needs Lancers: no.
- S2, all troops' damage dealt +30 to Lancers and +25 to Infantry, passive. Lab: damage-dealt pile against that enemy class, adding with Aisling S1 (DAMAGE_DEALT_TO_CLASS), ADOPTED. Catalog: Foe Infantry DT +25 and Foe Lancer DT +30, each its own factor. Needs Lancers: no.
- S3, all troops Attack +15 and Defense +10, passive. Lab: hero stat piles, ADOPTED. Catalog: same rows. Needs Lancers: no.
- Widget, Rally Troops' Attack +15. Lab: special-pile factor, MEASURED. Catalog: Rally Attack +15 on all three classes. Needs Lancers: no.

Dominic (Gen 14):
- S1, damage dealt +20 for all troops, passive. Lab: damage-dealt pile on both channels, ADOPTED (the pile was MEASURED on M03). Catalog: Damage Dealt +20 tagged Normal. Needs Lancers: no.
- S2, Lancers' damage dealt per attack +60; poisoned targets take +25 for 1 turn. Lab: Lancer damage-dealt pile on Lancer attacks plus a struck-target factor for 1 turn, ADOPTED. Catalog: the Lancer +60 row is inert in production; Target DT +25 is applied. Needs Lancers: yes (counts Lancer strikes).
- S3, Infantry and Marksmen damage taken -15 and damage dealt +15, passive. Lab: damage-taken divisor (MEASURED) and damage-dealt pile (ADOPTED). Catalog: same rows, the damage-dealt rows tagged Normal. Needs Lancers: no.
- Widget, Rally Troops' Lethality +15. Lab: special-pile factor, MEASURED. Catalog: Rally Lethality +15. Needs Lancers: no.

Ursar (Gen 16):
- S1, enemy Attack -25 on all classes, passive. Lab: enemy stat divisor, ADOPTED. Catalog: Foe all-3 Attack -25. Needs Lancers: no.
- S2, Lancer and Marksman Lethality +30 for 2 turns and enemy Defense -30 for 1 turn. The text states no cadence; the catalog uses every 2 turns, first fire turn 2. Lab: timed stat pile and timed enemy-Defense divisor, ADOPTED. Catalog: same rows. Needs Lancers: no (a turn-cadenced buff with no packet of its own).
- S3, Lancers deal +100 extra damage every 2 attacks, and the target takes +25 for 1 turn. Lab: a packet in the extra-damage pile (ASSUMED) and a struck-target factor (ADOPTED). Catalog: Lancer +100 Skills packet and Target DT +25. Needs Lancers: yes.
- Widget, Rally Troops' Attack +15. Lab: MEASURED. Catalog: Rally Attack +15. Needs Lancers: no.

Estrella (Gen 15):
- S1, enemy Defense -25 on all classes, passive. Lab: divisor, ADOPTED in the lab table. The kind is MEASURED: Estrella's -5 was exact in GAME_RULES 6o, and Hendrik's cut read 1.2029 as a divisor in Test E. Catalog: Foe all-3 Defense -25. Needs Lancers: no.
- S2, all troops Attack +15 and Defense +10, passive (the same rows as Karol S3). Lab: ADOPTED. Catalog: same. Needs Lancers: no.
- S3, Infantry damage taken -25 and Lancer damage dealt +25, passive. Lab: damage-taken divisor (MEASURED) and Lancer damage-dealt pile (ADOPTED). Catalog: same. Needs Lancers: only for the Lancer half.
- Widget, Defender Troops' Attack +15. Lab: MEASURED. Catalog: Garrison Attack +15. Needs Lancers: no.

Flora (Gen 13):
- S1, all troops' attacks have a 50 percent chance to raise enemies' damage taken by +50. Lab: a target curse, rolled per attacking class, its own factor (TARGET_CURSES), ADOPTED. The form is MEASURED on Mia (M06, M07). That copies share one status is MEASURED for Flora (G-series). Catalog: Foe all-3 DT +50 at p 0.5. The production engine applies it to normal hits only. Needs Lancers: no.
- S2, Infantry damage taken -25 and Lancer joint attacks +25 extra damage. Lab: Infantry damage-taken divisor (MEASURED), but tagged Normal only; Lancer row as coded (WORDING_LEFT). The Normal tag is OPEN (low). Catalog: both rows tagged Normal. Needs Lancers: only for the Lancer half.
- S3, enemy Infantry damage taken +30 and enemy Marksman damage dealt -30, for 2 turns every 4 turns (first fire turn 4). Lab: the damage-taken row is its own factor, retagged to both channels; the damage-dealt cut is a divisor, Normal only. Both ADOPTED. Catalog: both Normal, every 4 turns, lasting 2. Needs Lancers: no.
- Widget, Defender Troops' Health +15. Lab: MEASURED. Catalog: Garrison Health +15. Needs Lancers: no.

Class-tie rule (register row 22): the lab's tied_classes returns Lancer for Ursar S3 and Dominic S2 only, and nothing for every other skill above.
- The rule is MEASURED on Sonya S2 and S3 (C06: 0 triggers) and on Gordon S1 (0 triggers in seven reports). It is ADOPTED by analogy for Ursar S3 and Dominic S2.
- The production engine does not apply the rule. pvp_turn_engine._trigger_count_for_skill falls back to the captain's class slot.

The game's own classification (Appendix A, kits.json):
- Karol: ALL, ALL, ALL. Meta (no skill tied to his own class).
- Estrella: ALL, ALL, SHARED. Near-meta.
- Flora: ALL, SHARED, ALL. Near-meta.
- Ursar: ALL, SHARED, OWN. Non-meta.
- Dominic: ALL, OWN, ALL. Non-meta.

3. PILES SEIGEL AND AISLING ALREADY FILL (overlap)

- Health skill pile (Seigel S1 +25): no candidate has a Health skill. Flora's Health widget sits in the special pile and is not diluted (MEASURED on the Health ladder).
- Infantry damage-taken divisor (Seigel S3: -25 on normal hits, -30 on skills): shared with Karol S1, Estrella S3, Flora S2 and Dominic S3. Each of these is worth less on Infantry:
  - Karol's -20 is worth x1.160 instead of x1.20.
  - Estrella's and Flora's -25 are worth x1.200 instead of x1.25.
  - Dominic's -15 is worth x1.120.
  - Pooling is SUPPORTED (the reading was chosen after H01 to H10).
- Enemy Lancer / Marksman Attack divisor (Seigel S2 -35): shared with Ursar S1, which is worth x1.185 against enemy Lancer and Marksman hits and x1.25 against enemy Infantry hits.
- Own Infantry Attack penalty (Seigel S2 -20): a separate divisor. Karol S3 and Estrella S2 Attack +15 still give x1.15 (the divide rule, MEASURED in Test E).
- Damage-dealt pile (Aisling S1 +20): shared with Dominic S1 and S3, and with Karol S2 under the lab reading.
  - Dominic S1 is worth x1.167. Dominic S1 and S3 together are worth x1.292 on Infantry and Marksmen.
  - Karol S2 against enemy Infantry is worth x1.208 under the lab reading, or x1.25 if it is its own factor (the catalog reading).
  - The pile is MEASURED: M03 Dominic, and Jasser beside Aisling S1.
- Enemy damage-dealt cut divisor (Aisling S2 -30, 1 turn in 3): shared with Flora S3's Marksman cut. The time mean is x1.120 (ADOPTED pooling).
- Marksman extra-damage pile (Aisling S2 and S3 bursts): no candidate adds to it.
- Hero Lethality pile: empty. Seigel's Lethality widget is special-pile and does not dilute it (MEASURED, C05 and C06). Ursar S2's +30 is worth the full x1.30.
- Enemy Defense divisor: empty. Estrella S1 is worth the full x1.25, and Ursar S2 gives x1.30 on its turns.
- Hero Attack and Defense piles: empty. Karol S3 and Estrella S2 are worth the full x1.15 and x1.10.

The 182 four used here (Ligeia, Nora, Elif, Jessie, all observed as 182 joiners) dilutes further:
- Estrella S1 beside Ligeia: x1.200.
- Ursar S1 beside Elif: x1.156.
- Karol S2 under the lab reading: x1.156.
- Dominic S1 and S3: x1.219.
- Karol S1 on Infantry: x1.143.
- Estrella S3 on Infantry: x1.179.
- Flora S1 and Ursar S2 Lethality: no dilution.

4. WIDGETS BY ROLE (OBSERVED in SPECIAL_BONUSES.csv)

Seigel's widget (Defender Lethality) and Aisling's widget (Defender Defense) are both garrison-scoped. So in a Seigel / Aisling RALLY the Lancer captain is the only possible rally widget. In the garrison, three are possible.

| Candidate | Widget | Active in rally | Active in garrison |
|---|---|---|---|
| Karol | Rally Attack +15 | yes | no |
| Ursar | Rally Attack +15 | yes | no |
| Dominic | Rally Lethality +15 | yes | no |
| Estrella | Defender Attack +15 | no | yes |
| Flora | Defender Health +15 | no | yes |

What the reports show:
- 182 Karol rallies (B00014, B00022, B00023, B00024, B00025, B00026): attacker Rally Troops' Attack = 15.0. This is the only rally row on those sides.
- 182 Karol garrisons (B00002, B00005, B00007, B00008, B00009, B00010, B00013, B00018, B00019, B00020, B00021): defender rows are Defender Defense 15 and Defender Lethality 15 only. No Defender Attack row.
- Estrella garrisons (B00004, B00011, B00012, B00014, B00017, B00022, B00023, B00025, B00026): Defender Troops' Attack 15.
- B00012: the 182 Seigel / Estrella / Aisling rally shows no rally row at all.
- B00016: the 182 Dominic rally shows Rally Lethality 30 (Dominic plus Viveca).
- 191 Ursar rallies: Rally Attack 12.5 (B00002, B00004, B00008, B00010), 7.5 (B00005), and 15 elsewhere. These widgets are below maximum.

A widget is a factor on the whole stat (MEASURED, C06). It adds with the items and pets in the special pool, so +15 beside the observed Troops' Bonus 20 and pet 10 is worth x1.115. This is MEASURED for Health (6t) and ADOPTED for Attack and Lethality.

5. STAT BLOCK (lands on the Lancers only; hero_stats.GEN_STAT)

| Generation | Attack = Defense, points | Lethality = Health, points |
|---|---|---|
| 12 Karol | 1451.16 | 362.5 |
| 13 Flora | 1621.29 | 405.0 |
| 14 Dominic | 1791.43 | 447.5 |
| 15 Estrella | 1961.56 | 490.0 |
| 16 Ursar (PROVISIONAL) | 2131.70 | 532.5 |

What the reports show: Infantry Attack minus Lancer Attack on the same side (Seigel, Gen 16, leads the Infantry in all cases) follows the Lancer captain's generation.
- Ursar sides: 30 to 34 points (B00003 attacker, B00009 attacker, B00015 defender).
- Estrella sides: 240 to 481 points (B00004, B00011, B00012, B00014 defenders, B00022 defender).
- Dominic: 591 points (B00016 attacker).
- Karol sides: 754 to 1161 points (B00009 defender 4115.7 vs 3362.2; B00014 attacker 4602.1 vs 3761.7; B00002 defender 4222.7 vs 3062.0).

The size cannot be split from per-class gear and research. A Gen-16 block instead of Karol's would raise Hero Boy's Lancer Attack from 3761.7 by about 18 to 26 percent (ASSUMED buff factor). That gain reaches only the Lancers, which made 0 to 9 percent of the kills on Karol sides (section 6). In the earlier model run (results_enemy_karol_20261011.json), raising Karol's block to Gen 16 was worth +2.5 percent (MODEL).

6. WHAT THE REPORTS SAY ABOUT A THIN LANCER GROUP (OBSERVED; participant class rows, visible players ASSUMED representative)

Kill share on Karol sides:
- Lancers: 0 to 9 percent (B00022 9, B00025 5, B00005 3, every other Karol side 0 to 2).
- Marksmen: 85 to 96 percent.
- Infantry: 4 to 15 percent.

The Lancer group dies early. In the winning Karol rallies, the Lancers ended with 0 percent survivors (B00023, B00024, B00025, B00026; B00022 19 percent), while the Infantry kept 41 to 60 percent and the Marksmen 66 to 77 percent.

Ursar S3 against Ursar S2 triggers on the 191 rallies (S2 fires every 2 turns, so the ratio is the share of the battle in which the Lancers kept attacking):
- B00002: 3 of 7
- B00003: 4 of 8
- B00004: 3 of 5
- B00005: 3 of 8
- B00006: 4 of 10
- B00007: 3 of 7
- B00008: 3 of 8
- B00009: 6 of 34
- B00010: 1 of 4
- B00011: 9 of 11
- B00020: 4 of 5

So the ratio runs from 0.18 to 0.82. The army model assumes 1.0, meaning the Lancers live all battle. Ursar S3 credited 1,108 to 26,658 kills per battle. On the same sides, Viveca S2 credited 11,476 to 314,266.

Ursar S2 kept firing after the Lancers stopped (B00009: 34 against 6). This is consistent with the rule that S2 is not tied to Lancers.

Ursar S2 cadence: in all 11 battles that have both counts, every 2 turns from turn 2 agrees with Aisling S2's count of every 3 turns (B00002: 7 and 4 give 14 turns; B00009: 34 and 22 give 68). This corroborates the catalog's every-2-turns convention.

Dominic S2 shows "triggers 1, kills 0" in B00016, as a passive does. Ursar S3 shows many triggers. The reading is OPEN (section 9).

7. VALUE BY LANCER SHARE

(a) 0 to 9 percent and (b) 2 to 12 percent.
- At 0 Lancers these rows give nothing: Ursar S3, Dominic S2, the Lancer halves of Estrella S3 and Flora S2, Ursar's Lancer Lethality, and the stat block.
- At 2 to 12 percent they work only while the thin group lives. Section 6 shows that was 18 to 82 percent of the battle on the Ursar rallies.
- Every Karol row works the same at any Lancer share.

Rule arithmetic at 0 Lancers. O is the factor on our Marksmen's hits into the enemy Infantry front. TI is the toughness of our Infantry against enemy Marksman hits. Duty-cycle rows are time-averaged (ASSUMED). The ranking product is O x TI (ASSUMED aggregation).

Captains only:

| Kit | Rally O | Rally TI | Rally product | Garrison O | Garrison TI | Garrison product |
|---|---|---|---|---|---|---|
| Karol, S2 lab reading | 1.550 | 1.276 | 1.978 | 1.390 | 1.276 | 1.773 |
| Karol, S2 own factor | 1.603 | 1.276 | 2.046 | 1.438 | 1.276 | 1.834 |
| Ursar | 1.667 | 1.185 | 1.976 | 1.495 | 1.185 | 1.772 |
| Flora | 1.438 | 1.344 | 1.932 | 1.438 | 1.499 | 2.155 |
| Estrella | 1.438 | 1.320 | 1.898 | 1.592 | 1.320 | 2.101 |
| Dominic | 1.441 | 1.120 | 1.614 | 1.292 | 1.120 | 1.447 |

With the 182 four, the products are:

| Kit | Rally product | Garrison product |
|---|---|---|
| Karol, S2 lab reading | 1.864 | 1.672 |
| Karol, S2 own factor | 2.016 | 1.807 |
| Ursar | 1.878 | 1.684 |
| Flora | 1.898 | 2.117 |
| Estrella | 1.789 | 1.981 |
| Dominic | 1.505 | 1.349 |

Karol S1 is the only candidate row that also protects the Marksmen (toughness x1.32 with S3 Defense). The next best are Ursar at x1.185 and Dominic at x1.15. This matters more if damage spreads off the Infantry front, as the reports suggest: Marksman survivors were below Infantry survivors in B00002 (47 against 62 percent) and B00021 (50 against 65). The class-spread question is OPEN.

Army model (MODEL, not the engine and not a measurement).
- Model: fmodel.py from docs/joiner_redteam_2026-10-07/final, imported read-only.
- Settings: the standard configuration (target factors per hero, Dominic S2 at its text value, troop procs on with ASSUMED expected values), cuts as divisors.
- Opponents, as recorded: the 191 garrison Seigel / Estrella / Aisling with Nora, Nora, Gatot and Elif at 70-5-25 and 55-10-35; the 191 rallies Seigel / Ursar / Viveca and Hank / Ursar / Viveca with Mia, Jessie, Hendrik and Jessie at 50-10-40.
- The 182 four is Ligeia, Nora, Elif and Jessie.
- Each value is the worst case over opponent shapes and both pooling scopes, in percent against Karol under the lab reading of S2.
- "Riders on" is the model's own encoding: Ursar S3 duty 0.5 and Dominic S2 duty 1.0 on all damage whenever any Lancer is deployed. That is an upper bound.
- "Riders off" drops Ursar S3, Dominic S2 and the Lancer-only halves. That is the bound for an early Lancer death or riders that only cover the Lancers' own hits.

Rally, riders on:

| Lancer share | Karol own factor | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|---|
| 0 percent | 4.9 | -13.3 | -1.8 | -4.2 | -2.6 |
| 5 percent | 3.8 | 3.5 | 12.3 | -0.4 | -1.1 |
| 10 percent | 3.7 | 4.6 | 14.1 | 0.4 | -1.1 |
| 15 percent | 3.5 | 5.5 | 15.9 | 1.4 | -0.8 |
| 20 percent | 3.3 | 6.0 | 17.3 | 2.2 | -0.6 |

Rally, riders off:

| Lancer share | Karol own factor | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|---|
| 5 percent | 3.8 | -12.9 | 1.3 | -2.1 | -2.8 |
| 10 percent | 3.7 | -12.8 | 2.0 | -1.9 | -3.0 |
| 20 percent | 3.3 | -12.7 | 3.9 | -1.0 | -3.2 |

Garrison, riders on:

| Lancer share | Karol own factor | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|---|
| 0 percent | 4.4 | -13.4 | -1.9 | 10.2 | 11.3 |
| 5 percent | 4.1 | 3.5 | 11.4 | 13.5 | 13.0 |
| 10 percent | 3.9 | 4.7 | 13.7 | 14.8 | 13.6 |
| 20 percent | 3.7 | 6.1 | 16.8 | 16.5 | 14.1 |

Garrison, riders off:

| Lancer share | Karol own factor | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|---|
| 5 percent | 4.1 | -13.0 | 0.4 | 11.9 | 11.6 |
| 10 percent | 3.9 | -12.9 | 1.4 | 12.6 | 11.6 |
| 20 percent | 3.7 | -12.8 | 3.1 | 13.4 | 11.5 |

Captains only at 55-5-40, riders on:

| Role | Karol own factor | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|---|
| Rally | 0.8 | 4.2 | 11.8 | 0.0 | -3.5 |
| Garrison | 1.1 | 4.3 | 11.0 | 14.1 | 10.3 |

Model limits:
- Front-first targeting. The reports contradict this for thin Lancer groups; that question is OPEN.
- A rider runs for the whole battle once any Lancer is deployed, whatever happens to the Lancers.
- No Gatot shield.
- Proc expected values are ASSUMED.
- The swing between the two Karol S2 readings is 3.3 to 4.9 percent.

(c) 10 to 20 percent Lancers (the owner's 5-1-4 sets are here):
- The Lancer-tied rows and Ursar's Gen-16 block grow.
- Ursar leads both roles if his rider covers the side.
- Estrella overtakes Karol in the rally from about 10 percent and stays first in the garrison.
- Dominic stays behind Karol unless his S2 poison covers the whole side.

8. WHY 182 USED KAROL: WHAT IS FACT AND WHAT IS NOT

Facts:
- Karol's whole kit is passive and class-free, so a 0 to 9 percent Lancer army loses none of it.
- He brings the only rally widget a Seigel / Aisling rally can have.
- His S3 fills the empty hero Attack and Defense piles.
- His S1 is the only candidate row that protects the Marksmen.
- His Gen-12 block costs only the Lancers, who made 0 to 9 percent of the kills.
- The same KRS army (1,855,468 troops) used the identical trio in both roles: defender in B00009, B00010 and B00013; attacker in B00014 and B00022 to B00026.

Not in the data: why the players chose him. Availability, investment and convenience cannot be read from the reports. Skill levels are 5 by the ingestion rule, not read per report.

The reports do not attribute the wins to Karol. Confounders seen in the reports:
- T12 levels of the rally:
  - Winners: B00009 23/21/20, B00014 19/18/18, B00023 22/21/21, B00026 24/21/24.
  - Losers: 3 to 12 on Infantry and 3 to 9 on Lancers (B00002 7/4/12, B00008 8/3/3). The one exception is the Dominic win, B00016, at 7/5/8.
  - The 182 Karol garrisons held 24 on Infantry and Marksmen.
- The Marksman share of the 191 garrisons the Karol rallies beat: 27, 23, 36, 19 and 24 percent (B00022 to B00026), against the rally's 35 to 43.
- Troops: B00022 had 1.86 million against 1.50 million.

9. NUMBERS THAT LOOK PHYSICALLY ODD (flagged, possibly OCR, not theorised)

- B00004 defender (UNI Hachuling, Seigel / Estrella / Aisling): Defender Defense 0 and Defender Lethality 0 beside Defender Attack 15. Every other Seigel / Aisling garrison shows 15 and 15.
- Solchani's Karol garrison, Lancer row only: between B00003 (20:21:44) and B00005 / B00006 (20:31:21), Lancer Lethality went from 2488.6 to 3353.0 or 3198.3, Health from 2235.7 to 3008.8 or 2860.8, and Attack from 3062.0 to 3278.7. The Infantry and Marksman Attack rows stayed at 4222.7 and 4038.6, and Karol leads in all of these battles.
- B00016: Dominic S2 shows 1 trigger, as a passive does.
- B00005: the collector title reads "Marty vs Hachuling", but the defender is [KRS] Solchani with Karol.

CLAIMS
[K1] (ADOPTED (wording) and OBSERVED) Karol's three skills are passive and side-wide; none needs Lancers; his whole kit works identically at 0 percent Lancers.
    evidence: hero_skills.json Karol S1-S3; kits.json Appendix A scope ALL/ALL/ALL, META; lab tied_classes() = [] for all three (scratch kit_encodings.py); SKILLS.csv every Karol row triggers 1 kills 0 in all 18 Karol reports (e.g. B00002 defender, B00022 attacker).
[K2] (ADOPTED (by analogy from MEASURED); OBSERVED support) Only Ursar S3 and Dominic S2 are class-tied among the five kits; Ursar S2 and Flora S1/S3 are not.
    evidence: lab heroes.tied_classes: Ursar S3 [Lancer], Dominic S2 [Lancer], others []; register row 22 (MEASURED for Sonya S2/S3 C06 and Gordon S1; ADOPTED by analogy). B00009 attacker Ursar S2 34 triggers vs S3 6 triggers.
[K3] (OBSERVED; widget-as-factor MEASURED (C06)) In a Seigel/Aisling rally the Lancer captain is the only possible rally widget; Karol, Ursar and Dominic supply one, Estrella and Flora none; in the garrison it is the reverse.
    evidence: kits.md widget contexts; SPECIAL_BONUSES.csv: Rally Troops' Attack 15.0 on 182 attacker B00014, B00022-B00026; Karol garrisons only Defender Defense 15 / Lethality 15 (B00002, B00010, B00021); Estrella garrisons Defender Attack 15 (B00011, B00022-B00026); B00012 182 Estrella rally no rally row; B00016 Rally Lethality 30.
[K4] (MEASURED kind; size ADOPTED) Estrella S1 (enemy Defense -25) is a divisor worth x1.25 in an empty pile (x1.20 beside Ligeia).
    evidence: GAME_RULES 6o (Estrella -5 exact, Estrella+Ligeia one divisor); Test E E02/E03 Hendrik x1.2029 clock = burst; row_arith.py.
[K5] (ADOPTED / OPEN) Karol S2 lands in the damage-dealt pile Aisling S1 fills (lab reading, x1.208 vs enemy Infantry, x1.156 beside the 182 four) or is its own factor (catalog, x1.25); no battle separates them; the swing is 3.3 to 4.9 percent in the model.
    evidence: heroes.DAMAGE_DEALT_TO_CLASS (ADOPTED, 'no battle separates the two readings'); catalog Foe I DT +25 / Foe L DT +30 (kits.json rows 84-85); slot_model.py KarolCat vs KarolPile.
[K6] (MEASURED (single cut), SUPPORTED (pooling)) Karol S1 (all troops DT -20) shares Seigel S3's Infantry divisor (x1.160 on Infantry) but is the only candidate row protecting Marksmen at full value (x1.20).
    evidence: GAME_RULES 6u pooled divisor; lab channel_of 'damage-taken cut ... MEASURED'; row_arith.py.
[K7] (OBSERVED; GEN_STAT ladder SUPPORTED) The Lancer-captain's generation shows in the Lancer panel: Infantry minus Lancer Attack is 30-34 points on Ursar sides, 240-481 on Estrella sides, 591 on the Dominic side, 754-1161 on Karol sides.
    evidence: STATS.csv: B00003/B00009/B00015 Ursar; B00004/B00011/B00012/B00014/B00022 Estrella defenders; B00016 Dominic 3908.9 vs 3317.7; B00002 def 4222.7 vs 3062.0, B00009 def 4115.7 vs 3362.2, B00014 att 4602.1 vs 3761.7.
[K8] (OBSERVED (visible players ASSUMED representative)) Lancers made 0-9 percent of the kills on Karol sides; Marksmen 85-96 percent.
    evidence: PARTICIPANT_CLASS_ROWS.csv kills by class, visible participants (e.g. B00022 attacker Lancer 9 percent, B00024 attacker 0, B00002 defender 0).
[K9] (OBSERVED) Thin Lancer groups die early: winning Karol rallies end with 0 percent Lancer survivors while Infantry keep 41-60 percent; Ursar S3/S2 trigger ratio on 191 rallies is 0.18-0.82, not the 1.0 the army model assumes.
    evidence: PARTICIPANT_CLASS_ROWS.csv B00023-B00026 attacker; SKILLS.csv Ursar S2/S3 B00002 7/3, B00009 34/6, B00011 11/9, B00020 5/4.
[K10] (OBSERVED (corroborates the ADOPTED convention)) Ursar S2's every-2-turns cadence (first fire turn 2) agrees with Aisling S2's every-3 count in all 11 battles that carry both.
    evidence: SKILLS.csv: B00002 7 and 4 (14 turns), B00006 10 and 7 (21), B00009 34 and 22 (68), B00010 4 and 3 (9), B00011 11 and 7 (22), B00020 5 and 3 (10).
[K11] (OBSERVED; reading OPEN) Dominic S2 is displayed with 1 trigger and 0 kills, like a passive, not a per-attack counter.
    evidence: B00016 attacker hero_skills: Dominic skill_2 Spiky Assault triggers 1 kills 0 (Codex OCR, status identified).
[K12] (MODEL plus rule arithmetic (ADOPTED and MEASURED rules)) Garrison: Estrella and Flora are each worth more than Karol beside Seigel and Aisling.
    evidence: kit_products.py captains-only product 2.101 (Estrella) and 2.155 (Flora) vs 1.773-1.834 (Karol); slot_model.py garrison +10.2 to +16.5 (Estrella), +11.3 to +14.1 (Flora) over Karol at 0-20 percent Lancers, riders on or off.
[K13] (MODEL plus rule arithmetic) Rally at 0-12 percent Lancers: Karol is ahead of Dominic (model -13 percent without S2) and slightly ahead of Estrella (0-4 percent); Karol, Flora and Ursar are not separated by the evidence (Ursar +1 to +14 percent depending on rider coverage and Lancer survival).
    evidence: slot_model.py rally rows; kit_products.py rally products 1.978-2.046 Karol, 1.976 Ursar, 1.932 Flora, 1.898 Estrella, 1.614 Dominic.
[K14] (MODEL) Ursar's and Dominic's model advantage over Karol comes almost entirely from Lancer-tied riders (target +25 percent for 1 turn) applied to all damage whenever any Lancer is deployed.
    evidence: slot_model.py: rally Ursar +12.3 (riders on) vs +1.3 (off) at 5 percent; Dominic +3.5 vs -12.9; fmodel rows Ursar3r duty 0.5 needs L, Dominic2r duty 1.0 needs L.
[K15] (OBSERVED) The reports cannot attribute 182's wins to Karol: winning rallies had higher T12 levels, and the Karol rallies' victims had few Marksmen.
    evidence: features.json t12: winners B00009 23/21/20, B00014 19/18/18, B00023 22/21/21; losers 3-12 / 3-9 except B00016; B00022-B00026 191 garrison Marksmen 27/23/36/19/24 percent vs rally 35-43 percent; troops B00022 1.86M v 1.50M.
[K16] (OBSERVED) The same KRS army (1,855,468 troops) fielded Seigel/Karol/Aisling as garrison and as rally leader.
    evidence: SIDE_TOTALS.csv troops 1855468 for 182 defender B00009, B00010, B00013 and 182 attacker B00014, B00022-B00026; REPORT_INDEX heroes.
[K17] (ADOPTED) Flora S1 is a target curse worth x1.25 at face value on all damage including bursts, its own factor; Flora S3 adds enemy Infantry +30 for 2 of 4 turns (mean x1.15 on hits into Infantry) and an enemy Marksman cut pooled with Aisling S2 (mean x1.120 toughness).
    evidence: heroes.TARGET_CURSES (Flora ADOPTED, Mia form MEASURED M06/M07; Mia measured 1.18 vs face 1.15 at L3); SHARED_STATUS_MEASURED Flora G-series; row_arith.py flora_s3_mm_cut.
[K18] (ADOPTED (divide rule MEASURED for Defense cuts)) Ursar S1 shares Seigel S2's enemy Lancer/Marksman Attack divisor (x1.185 against those hits, x1.156 beside Elif) and is worth x1.25 against enemy Infantry hits; Ursar S2 Lethality +30 lands in an empty hero Lethality pile (x1.30 on Marksmen, bursts included).
    evidence: row_arith.py; GAME_RULES 6v (Lethality exponent 1, burst included; widget never dilutes skills C05/C06); lab channel_of labels ADOPTED.

OPEN
Karol S2 ('damage dealt to Lancers +30 / Infantry +25'): does it add into the damage-dealt pile with Aisling S1 and Jessie (lab reading) or act as its own factor (catalog reading)? Worth 3 to 5 percent on Karol.
Do the Lancer riders (Ursar S3 'target takes +25 for 1 turn', Dominic S2 'poisoned targets +25 for 1 turn') multiply every hit the side lands on the struck target, or only the Lancers' own hits? This is the whole of Ursar's and Dominic's model edge over Karol.
Why is Dominic S2 displayed with 1 trigger (B00016)? Is the +60 percent a permanent Lancer bonus and the poison a per-attack status?
Why does a thin Lancer group die before the Infantry wall (B00022-B00026 attacker Lancer survivors 0-19 percent, Infantry 41-60 percent)? Leading candidate: all-enemy bursts spread over classes (register, OPEN). This also decides how much Karol S1's Marksman protection is worth.
Does a garrison or rally widget share the special pool with the observed Troops' Bonus +20 item and the pet +10 rows for Attack and Lethality (x1.115) or stand alone (x1.15)? MEASURED for Health only.
Flora's measured size: the Mia curse read 1.18 against a face 1.15 at L3; Flora S1 has no size measurement and no burst reading.
Flora S2 Infantry DT and Flora S3 Marksman cut are tagged Normal-only in the catalog; the texts name no channel.
Skill levels in the SvS records are level 5 by the ingestion rule, not read per report; the 182 players' actual Karol / Estrella levels are unknown.
B00004 defender specials (Defender Defense 0, Lethality 0, Attack 15) and Solchani's Lancer-row jump between B00003 and B00005: possibly OCR; owner to check the screenshots.
Why 182 chose Karol is not in the data (availability, investment, one trio for both roles).

TESTS
T1 Karol S2 reading (pile vs own factor): E02 state of TestE_Hendrik_2026-10-10 (Mr Garvey defender: Gatot 5/5/5 + Aisling 1/1/4, 10 T5 Marksmen + 3 FC T1 Infantry; attacker Colonel Mueller 5,000 T1 Infantry without Gatot). Rung A: Jasser L5 joiner only. Rung B: the same plus Karol (level stated) as Mr Garvey's Lancer captain, no Lancers deployed. The defender takes no damage, so Karol S1 is silent; Karol S3 Attack +15 is known; his rally widget is inactive in a garrison. Read the clock (Gatot S2 count) and Aisling S3 kills per firing.
   if hypothesis: Lab pile reading: B/A = (1.04+0.25+0.25)/(1.04+0.25) x 1.15 = 1.373 on clock and burst (about 146 turns against Jasser's ~201).
   if not: Own-factor (catalog) reading: B/A = 1.25 x 1.15 = 1.4375 (about 140 turns), 4.7 percent faster.
T2 Ursar S3 rider coverage: Same E02 state. Rung A: Ursar as Mr Garvey's Lancer captain with 0 Lancers (S3 class-tied off; S2 Lethality +30 on Marksmen and enemy Defense -30 one turn in two on). Rung B: identical plus 3 T1 Lancers (their own damage negligible). Read the clock, Aisling S3 kills per firing, and Ursar S3 Triggered.
   if hypothesis: Rider multiplies every hit on the struck target on its fire turn: B/A about 1.10 to 1.125 on clock and burst; Ursar S3 Triggered about turns/2.
   if not: Rider covers only the Lancers' own hits: B/A about 1.00 (plus under 1 percent from the 3 Lancers' packet).
T3 Dominic S2 poison coverage and trigger display: Same E02 state. Rung A: Dominic as Lancer captain, 0 Lancers. Rung B: the same plus 3 T1 Lancers. Read clock, Aisling S3 burst per firing, Dominic S2 Triggered.
   if hypothesis: Poison on every Lancer attack covers the whole side's hits on the target: B/A about 1.25 on clock and burst.
   if not: Poison only on the Lancers' own hits (or display-only passive): B/A about 1.00; Triggered stays 1.
T4 Thin-Lancer class spread: An Aisling killer side (Mr Garvey type) against a victim with a thick Infantry front and a thin Lancer group (e.g. 2,000 T1 Infantry + 100 T1 Lancers), fought to a partial result; read per-class losses while the Infantry still stands.
   if hypothesis: All-enemy bursts spread: the Lancer group takes losses before the Infantry wall falls (roughly in proportion to the burst share of the kills).
   if not: Front-first absorption: Lancer losses 0 while any Infantry stands.
T5 Widget and item in one special pool (Attack or Lethality): C06 setup (Sonya captain with Defender Lethality +5 widget) with and without a +20 percent Lethality buff item; or any captain widget plus item on/off on the 1,000-turn instrument.
   if hypothesis: Shared special pool: widget worth (1 + item + w)/(1 + item), e.g. x1.0417 beside +20.
   if not: Separate factor: widget worth (1 + w) = x1.05 regardless of the item (0.8 percent apart, readable at 0.1 percent per turn).