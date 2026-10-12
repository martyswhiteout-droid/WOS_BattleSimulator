LAB ENGINE COUNTERFACTUAL FOR THE KRS LANCER SLOT (Karol replaced by Dominic, Ursar, Estrella and Flora). This is a report-only diagnostic. Nothing was fitted, and no project file was changed (git status is the same as at the start). Every lab number below is a DIAGNOSTIC output. Its status is that of the weakest rule it uses, and those rules are mostly ADOPTED.

1. CATALOG CHECK (code check)
All five heroes are in the lab engine's kit catalog, so none was skipped. The lab's hero channels (lab_engine/heroes.py, Channels._build_skill) read the army engine's skill book (wos_sim.loader.load_skill_book). lab_gate.catalog_hero resolves Karol, Dominic, Ursar, Estrella and Flora. Every one of them has Skill 1-3 rows in the rally and garrison contexts, plus a widget row.
- Karol (Gen 12): S1 all-class damage taken -20% (passive). S2 enemy Infantry +25% and enemy Lancer +30%; the catalog codes this as enemy damage TAKEN, but the lab reads it by wording as damage dealt TO that class, in the damage-dealt pile (DAMAGE_DEALT_TO_CLASS, ADOPTED). S3 all-class Attack +15% and Defense +10%. Widget: Rally Attack +15%.
- Dominic (Gen 14): S1 all-class damage dealt +20%. S2 Lancer damage dealt +60% per attack, plus a target damage-taken +25% rider (Lancer-tied). S3 Infantry and Marksman damage taken -15% and damage dealt +15%. Widget: Rally Lethality +15%.
- Ursar (Gen 16): S1 enemy Attack -25%. S2 Lancer and Marksman Lethality +30% for 2 turns, plus enemy Defense -30% for 1 turn. S3 "Lancers deal 100% extra damage every 2 attacks", plus target damage taken +25% for 1 turn (Lancer-tied). Widget: Rally Attack +15%.
- Estrella (Gen 15): S1 enemy Defense -25%. S2 Attack +15% and Defense +10%, identical to Karol S3. S3 Infantry damage taken -25% and Lancer damage dealt +25%. Widget: Garrison Attack +15%.
- Flora (Gen 13): S1 a 50% chance per attack that enemies take +50%, read as a target curse (ADOPTED from Mia's MEASURED form). S2 Infantry damage taken -25% and a Lancer "joint attack" +25%, left as coded. S3 enemy Infantry damage taken +30% and enemy Marksman damage dealt -30%, for 2 turns every 4 turns. Widget: Garrison Health +15%.
Skill levels: Karol is recorded at level 5 in every KRS report (OBSERVED). The replacements are run at level 5 (ASSUMED).

2. METHOD
The inputs come from docs/svs_191v182_2026-10-10/engine_replay.py build(). In each of the 18 battles, Karol was replaced in the KRS side's lead_heroes["Lancer"]. Everything else was kept: panel, troops, tiers, T12 levels, joiners and the 191 side. The panel already carries two things from Karol:
- His Gen-12 hero block on the Lancer rows. A lead hero's block lands on its own class rows only (GAME_RULES 6o, MEASURED).
- His rally widget, on the KRS rallies. In all six KRS rallies SPECIAL_BONUSES.csv records attacker "Rally Troops' Attack" = 15 and no other rally line (OBSERVED). Karol is the only one of Seigel / Karol / Aisling with a rally widget in the catalog, so this line is SUPPORTED as Karol's widget.
Hero skills are not in the panel (STAT_PANELS_FORMULA / GAME_RULES 6g, MEASURED), so swapping the skills alone is clean.
Engine call: adapters.battle_from_real, then simulate with Options(beyond_table="t10_standin"), 30 runs per variant on seeds 0-29. Every variant uses the same seeds (common random numbers).
"Enemy killed" is the enemy's starting troops minus its survivors in the engine. In the garrisons it saturates, because the KRS side wins and kills everything. So I also report the KRS side's own losses, which is the quantity that discriminates there.

3. PER-BATTLE RESULTS
Real winner: KRS won every battle except B00009, which the 191 rally won. KRS Lancer % is the engine input. Composition sources:
- B00018, B00019, B00021 and B00014-B00025: composition counts.
- B00002-B00007: troop bars in an ASSUMED screen order.
- B00008, B00009, B00010: visible participants, ASSUMED representative.
- B00026: shares x total.

Table A: KRS win share, percent of 30 runs
| Battle | KRS role | Real winner | KRS Lancer % | Karol | Dominic | Ursar | Estrella | Flora |
| B00002 | garrison | KRS | 0.0 | 100 | 100 | 100 | 100 | 100 |
| B00003 | garrison | KRS | 6.0 | 100 | 100 | 100 | 100 | 100 |
| B00005 | garrison | KRS | 8.8 | 100 | 100 | 100 | 100 | 100 |
| B00006 | garrison | KRS | 6.3 | 100 | 100 | 100 | 100 | 100 |
| B00007 | garrison | KRS | 0.5 | 100 | 100 | 100 | 100 | 100 |
| B00008 | garrison | KRS | 0.0 | 20 | 3 | 27 | 37 | 27 |
| B00009 | garrison | 191 | 3.8 | 100 | 97 | 100 | 97 | 87 |
| B00010 | garrison | KRS | 0.0 | 100 | 100 | 100 | 100 | 100 |
| B00018 | garrison | KRS | 0.0 | 100 | 100 | 100 | 100 | 100 |
| B00019 | garrison | KRS | 0.0 | 100 | 100 | 100 | 100 | 100 |
| B00020 | garrison | KRS | 5.1 | 100 | 100 | 100 | 100 | 100 |
| B00021 | garrison | KRS | 0.0 | 100 | 100 | 100 | 100 | 100 |
| B00014 | rally | KRS | 6.8 | 0 | 0 | 7 | 0 | 0 |
| B00022 | rally | KRS | 12.0 | 3 | 7 | 33 | 23 | 17 |
| B00023 | rally | KRS | 6.7 | 0 | 0 | 0 | 3 | 0 |
| B00024 | rally | KRS | 2.3 | 0 | 0 | 40 | 17 | 10 |
| B00025 | rally | KRS | 7.0 | 0 | 7 | 13 | 20 | 17 |
| B00026 | rally | KRS | 4.7 | 3 | 20 | 70 | 50 | 43 |

Table B: median turns. The Karol column is absolute; the other columns are the change against Karol.
| Battle | Karol | Dominic | Ursar | Estrella | Flora |
| B00002 | 15 | 0 | -1 | 0 | 0 |
| B00003 | 18 | -1 | -3 | 0 | 0 |
| B00005 | 15 | -2 | -3 | -1 | -1 |
| B00006 | 18 | -3 | -4 | -1 | -2 |
| B00007 | 15 | -2 | -3 | 0 | -1 |
| B00008 | 15 | -2 | -1 | 0 | 0 |
| B00009 | 20 | -2 | -3 | -1 | -1 |
| B00010 | 9 | 0 | 0 | 0 | 0 |
| B00018 | 9 | +1 | 0 | 0 | 0 |
| B00019 | 12 | +1 | -2 | -1 | 0 |
| B00020 | 12 | -2 | -3 | -1 | -1 |
| B00021 | 18 | 0 | -1 | 0 | 0 |
| B00014 | 24 | -2 | -1 | 0 | 0 |
| B00022 | 40 | -4 | -1 | +2 | 0 |
| B00023 | 39 | -4 | -3 | +1 | -1 |
| B00024 | 33 | -3 | -3 | 0 | -1 |
| B00025 | 47 | -5 | -2 | +4 | +1 |
| B00026 | 46 | -4 | -5 | +2 | 0 |

Table C: enemy troops killed by the KRS side (mean of 30 runs) and KRS own losses (mean). The Karol columns are absolute; the other columns are the percent change against Karol.
| Battle | Karol killed | Dominic | Ursar | Estrella | Flora | Karol own losses | Dominic | Ursar | Estrella | Flora |
| B00002 | 1,607,662 | 0 | 0 | 0 | 0 | 643,758 | +27 | +3 | -1 | +4 |
| B00003 | 1,611,288 | 0 | 0 | 0 | 0 | 436,361 | -2 | -9 | -2 | +4 |
| B00005 | 1,681,516 | 0 | 0 | 0 | 0 | 499,857 | -4 | -21 | -10 | -2 |
| B00006 | 1,809,100 | 0 | 0 | 0 | 0 | 745,855 | -2 | -19 | -11 | -7 |
| B00007 | 1,611,288 | 0 | 0 | 0 | 0 | 538,934 | -4 | -15 | -2 | -1 |
| B00008 | 1,118,069 | -30 | +11 | +18 | +15 | 881,698 | +6 | -3 | -5 | -4 |
| B00009 | 1,779,288 | 0 | 0 | 0 | -3 | 1,017,491 | +3 | -14 | -1 | +11 |
| B00010 | 1,611,812 | 0 | 0 | 0 | 0 | 244,173 | +23 | +2 | +3 | +8 |
| B00018 | 1,470,584 | 0 | 0 | 0 | 0 | 235,004 | +24 | +9 | -2 | +3 |
| B00019 | 1,596,680 | 0 | 0 | 0 | 0 | 355,277 | +27 | -2 | -11 | +1 |
| B00020 | 1,742,720 | 0 | 0 | 0 | 0 | 694,578 | -10 | -23 | -13 | -5 |
| B00021 | 1,584,820 | 0 | 0 | 0 | 0 | 276,092 | +25 | +5 | 0 | +3 |
| B00014 | 809,622 | +5 | +27 | +19 | +10 | 1,855,468 | 0 | -2 | 0 | 0 |
| B00022 | 955,129 | +6 | +29 | +24 | +14 | 1,845,501 | -2 | -9 | -7 | -4 |
| B00023 | 900,192 | +3 | +26 | +26 | +14 | 1,855,468 | 0 | 0 | -1 | 0 |
| B00024 | 1,018,816 | 0 | +40 | +20 | +12 | 1,855,468 | 0 | -10 | -5 | -3 |
| B00025 | 1,083,639 | +6 | +29 | +29 | +19 | 1,855,468 | -1 | -3 | -7 | -3 |
| B00026 | 1,318,969 | +11 | +32 | +26 | +22 | 1,855,282 | -5 | -23 | -15 | -11 |

Which skills fire in the lab (mean triggers per run): Ursar S3 and Dominic S2 have 0 triggers in the zero-Lancer battles, following the class-tied rule (register row 22, MEASURED). Where the side has Lancers, Ursar S3 fires as often as Ursar S2, for example B00026 19.9 against 20.2 and B00005 5.7 against 5.7. Dominic S2 fires almost every turn where the side has Lancers (9.9 to 43.3 per run). Flora S1 rolls 8.8 to 29.5 times in the garrisons and 34 to 75 times in the rallies.

4. SUMMARY ACROSS BATTLES (plain swap, panel unchanged)
| Group | Measure | Karol | Dominic | Ursar | Estrella | Flora |
| Garrisons (12) | KRS win share, mean % | 93 | 92 | 94 | 94 | 93 |
| Garrisons (12) | own losses vs Karol, median % | 0 | +4 | -6 | -2 | +2 |
| Garrisons (12) | turns vs Karol, median | 0 | -1.5 | -2.5 | 0 | 0 |
| Garrisons without Lancers (B00002, B00008, B00010, B00018, B00019, B00021) | own losses vs Karol, median % | 0 | +25 | +3 | -2 | +3 |
| Garrisons with Lancers (B00003, B00005, B00006, B00007, B00009, B00020) | own losses vs Karol, median % | 0 | -3 | -17 | -6 | -1 |
| Rallies (6) | KRS win share, mean % | 1 | 6 | 27 | 19 | 14 |
| Rallies (6) | enemy killed vs Karol, median % | 0 | +5 | +29 | +25 | +14 |
| Rallies (6) | own losses vs Karol, median % | 0 | -1 | -6 | -6 | -3 |
| Rallies (6) | turns vs Karol, median | 0 | -4 | -2.5 | +1.5 | 0 |
In the garrisons, enemy killed is +0 for every hero because the KRS side wins and kills everything.

5. DIAGNOSTICS BESIDE THE PLAIN SWAP (same inputs, same seeds; percent change against the plain Karol run)
| Diagnostic | Garrisons: own losses, median % | Garrisons: KRS win, mean % | Rallies: enemy killed, median % | Rallies: KRS win, mean % |
| Lancer slot empty (Karol's three skills removed; his block and widget stay in the panel) | +72 | 65 | -39 | 0 |
| Karol S2 read the catalog's way (enemy damage taken, a product) instead of the lab's pile reading | -8 (lower in 12 of 12) | 95 | +11 | 9 |
| Estrella plus her own widget (garrison: Attack x1.15 added; rally: Karol's Rally Attack line removed, none added) | -17 (lower in 12 of 12) | 98 | +4 | 6 |
| Flora plus her own widget (garrison: Health x1.15 added; rally: Karol's line removed) | -13 (lower in 12 of 12) | 97 | -4 | 0 |
| Dominic with Karol's Rally Attack widget swapped for his Rally Lethality widget | not applicable | not applicable | +5, identical to plain Dominic (Attack and Lethality are one product, register row 1) | 6 |
| Ursar without S3: the bound for a side whose Lancers die at once (6 Lancer garrisons / 6 rallies) | -11 to -27 (plain -9 to -23) | 100 | +6 to +15, median +10 (plain +26 to +40) | 7 |
| Dominic without S2, the same bound | +20 to +41 (plain -10 to +3) | 85 (B00006 77, B00009 60, B00020 73) | -19 to -23 (plain 0 to +11) | 0 |
| KRS Lancer rows raised to their own Infantry rows (Karol; upper bound for a bigger hero block) | -1 to -6 | 100 | +5 to +19 | 11 |
Notes on the diagnostics:
- Widget size and form: +15 is the catalog's maximum. Whether the KRS accounts own Estrella's or Flora's widget at that level is ASSUMED. The form, a factor on the whole stat, (1 + panel) x 1.15, is MEASURED (register row 15).
- The Lancer-rows bound is not a measured block. It raises all four Lancer stats to the report's own Infantry rows. OBSERVED gap: B00002 defender Lancer Attack 3,062.0 against Infantry 4,222.7; B00014 attacker 3,761.7 against 4,602.1; B00018 defender 3,362.2 against 4,115.7.

6. NOISE AND HOW FAR THE BASELINE CAN BE TRUSTED
- Run-to-run spread: the same Karol variant on seeds 30-59 instead of 0-29 moves the means by about 2 to 6 percent (B00002 own losses 643,758 to 605,218; B00006 745,855 to 710,557; B00024 kills 1,018,816 to 1,003,156). The variants are compared on the same seeds, so the swap ratios are tighter: the paired ratio SD is 0.035 to 0.09 in the garrisons and 0.08 to 0.25 in the rallies, a standard error of about 1-2 percent and 2-5 percent. Per-battle changes below about 3 percent (garrison losses) or 5 percent (rally kills) are within noise. A win share near 50 percent carries about +/-9 points at n = 30.
- Garrisons: the plain Karol run lands close to the real KRS casualties, measured as start minus "survivors". This is OBSERVED, for example B00002 defender: troops 1,476,648, injured 224,831, lightly injured 417,510, survivors 834,307. Lab over real: B00002 1.00, B00003 1.05, B00005 1.21, B00006 1.01, B00007 1.03, B00008 1.11, B00010 0.89, B00018 1.06, B00019 1.49, B00020 1.29, B00021 0.84. B00009 is the exception: there the real KRS garrison lost.
- Rallies: the Karol baseline is far off. Lab KRS casualties are 1.38x the real ones in B00014 and 2.0-2.4x in B00022-B00026; lab kills are 0.46-0.71x the real kills. So the rally swap numbers are relative moves inside a battle the lab gets wrong.
- No Lancer-slot swap fixes either lab miss. In B00009 the KRS garrison wins 87-100% under every hero; the real winner was the 191 rally. On the KRS rallies the best swap (Ursar) reaches 0-70%, and only 0-20% once S3 is cut. The lab's rally impossibility is not caused by how it reads Karol.

7. WHAT THE LAB ENGINE CANNOT REPRESENT HERE
(1) Hits and bursts start on the front class and flow back in absorption order (the known gap; register section D). So a thin Lancer group lives until the Infantry is gone, and every Lancer-tied skill runs all battle: Ursar S3, Dominic S2, the Lancer half of Estrella S3 and of Flora S2. The real reports show the opposite:
- OBSERVED, PARTICIPANT_CLASS_ROWS.csv, visible participants: the KRS rallies' own Lancers kept 0 percent in B00014, B00023, B00024, B00025 and B00026, and 19 percent in B00022. Their Infantry kept 28-60 percent and their Marksmen 32-77 percent. Lancer kills were 186-21,985 against Marksman kills of 185,469-309,605.
- On the 191 side, Ursar S3 fired far less than S2 (SKILLS.csv, attacker S2 / S3 triggers): B00002 7/3, B00003 8/4, B00005 8/3, B00006 10/4, B00007 7/3, B00008 8/3, B00009 34/6, B00010 4/1, B00020 5/4.
- In B00009 the 191 rally's visible Lancers (72,088) kept 0 percent, while its Infantry kept 8 percent and its Marksmen 12 percent.
So the lab's credit for Lancer-tied skills on a thin-Lancer side is an upper bound. That a tied skill stops when its class dies mid-battle is SUPPORTED by these counts; the rule itself is unmeasured.
(2) Tiers above T10 run on the T10 rung's cells (t10_standin, REPORT ONLY, extrapolated). The T11 / T12 bases come from troop_catalog, mixed tiers are split (ASSUMED), and T12 levels are read as recorded.
(3) The panel is folded as one pile (register row 14), so absolute clocks are off and only ratios are compared.
(4) The replacement's own hero block on the Lancer rows is not represented; how much of the observed Lancer-Infantry gap is Karol's block is OPEN. It has zero effect in the six zero-Lancer garrisons. The upper bound is in section 5.
(5) The replacement's widget is not in the panel; it is quantified in section 5.
(6) The replacements' skill levels are 5 (ASSUMED).
(7) Joiners are the first four identified (ASSUMED); the game picks four of up to eight and does not show which.
(8) Chance skills are at face value (Flora S1 EV x1.25, ASSUMED). The readings that decide the ranking are only ADOPTED:
- Karol S2 as a damage-dealt pile entry. No battle separates it from the catalog's product reading, so it is OPEN, and it is worth -8 percent losses / +11 percent kills.
- Ursar S3's rider as a factor on all the side's hits on the struck class.
- Estrella S1 as a Defense divisor. The divisor form is MEASURED on Hendrik (register row 9).
- Flora S1 as a curse.
- Dominic S2 in the damage-dealt pile.

8. WHAT THIS SAYS ABOUT KAROL (diagnostic, labelled)
(a) OBSERVED, and the lab agrees: Karol's kit needs no Lancers.
- All three Karol skills are recorded "Triggered 1, Kills 0" at level 5 in every KRS report, for example B00002 defender and B00014 attacker. They are passives and side-wide by their text.
- Six KRS garrisons fielded no Lancers: B00018, B00019 and B00021 by composition; B00002, B00008 and B00010 by assumed reading. There, Ursar S3 and Dominic S2 cannot trigger (MEASURED class-tied rule).
- Even where KRS fielded Lancers, the group was wiped early in its rallies (OBSERVED, above).
(b) Karol vs Dominic: the lab says Karol is the better pick for this lineup.
- Dominic costs +23 to +27 percent KRS losses in five of the six zero-Lancer garrisons. B00008 KRS win drops from 20 to 3 percent.
- With his S2 cut, as when the Lancers die, Dominic costs 19-23 percent of rally kills and +20 to +41 percent garrison losses.
- Dominic only matches Karol when his S2 runs all battle, which the reports contradict.
(c) Karol vs Estrella: the lab gives no support for Karol being better.
- Skills alone tie: garrison losses -2 percent median for Estrella, within noise. Estrella S2 is Karol S3, row for row.
- With her garrison widget (if owned at +15), Estrella is better in all 12 garrisons, by -17 percent losses median; B00008 KRS win goes from 20 to 70 percent.
- On rallies, Karol's only edge is his own rally widget, which Estrella lacks. With that corrected, Estrella is +4 percent kills, within noise.
(d) Karol vs Flora: roughly equal by skills (garrison +2, rally -4 after the widget correction). Flora is better in the garrisons if she brings her garrison Health widget (-13 percent).
(e) Karol vs Ursar: the lab favours Ursar wherever the side has Lancers, and Karol is equal or better in the zero-Lancer garrisons.
- Garrisons with Lancers: -17 percent losses. Removing S3 changes this little, so the edge sits in S1 / S2; I did not decompose it.
- Rallies: +29 percent kills, but only +10 percent if S3 dies with the Lancers, inside a rally baseline that is 2x off.
- Zero-Lancer garrisons: Ursar +3 percent median.
(f) Removing Karol's skills altogether costs the KRS side +72 percent garrison losses and -39 percent rally kills. In the lab, the side-wide passives in the Lancer slot matter far more than which of these five heroes holds it.

9. FILES (scratch only; no project file touched; nothing committed)
Folder: C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/
- lab_lancer_swap.py, results in lab_lancer_swap_results_30_B00002 / B00006 / B00009 / B00014 / B00019 / B00024.json (six parallel workers)
- lab_lancer_swap_diag.py, results in lab_lancer_swap_diag_30_*.json (empty slot, Karol S2 catalog reading)
- lab_lancer_swap_widget.py, results in lab_lancer_swap_widget_30_*.json
- lab_lancer_tied_bound.py, results in lab_lancer_tied_bound.json
- lab_lancer_rows_bound.py, results in lab_lancer_rows_bound.json
- lab_lancer_swap_noise.py
- lab_lancer_swap_table.py and fmt_tables.py, merged output in lab_lancer_swap_table.json
The folder also holds other agents' scripts.

CLAIMS
[C1] (OBSERVED (code check)) All five heroes (Karol, Dominic, Ursar, Estrella, Flora) are in the lab engine's kit catalog; none had to be skipped.
    evidence: lab_engine.heroes reads wos_sim.loader.load_skill_book; lab_gate.catalog_hero resolves all five; pvp_turn_engine._hero_rows returns Skill 1-3 rows in rally and garrison contexts plus a widget row for each (scratch cat_check.py, widget_check.py).
[C2] (OBSERVED) Karol's three skills are passives that need no Lancers: every KRS report records each of them as Triggered 1, Kills 0, at level 5.
    evidence: SKILLS.csv: B00002 defender Karol skill_1 'In the Wings' level 5 triggers 1 kills 0; skill_2 'Shieldbreaker' 1/0; skill_3 'Standard of Ages' 1/0. The same appears in B00003-B00010, B00013, B00018-B00021 (defender) and B00014, B00022-B00026 (attacker). The texts say 'all troops'.
[C3] (OBSERVED (lines); SUPPORTED (attribution to Karol)) The KRS rally panels carry Karol's rally widget (Rally Attack +15). The KRS garrison panels carry no Karol widget; Karol has none for garrison.
    evidence: SPECIAL_BONUSES.csv: attacker "Rally Troops' Attack" = 15 in B00014, B00022, B00023, B00024, B00025 and B00026, with no other rally line. KRS garrisons show "Defender Troops' Defense" 15 and "Defender Troops' Lethality" 15, which are Aisling's and Seigel's catalog widgets. Karol's only catalog widget is Rally Attack +15.
[C4] (OBSERVED (gap); MEASURED (own-class rule); OPEN (block share)) The KRS Lancer rows sit far below their Infantry rows, while the panel carries Karol's Gen-12 block on the Lancer class only. How much of that gap is the hero block is OPEN.
    evidence: STATS.csv: B00002 defender Lancer Attack 3062.0 against Infantry 4222.7; B00014 attacker 3761.7 against 4602.1; B00018 defender 3362.2 against 4115.7. GAME_RULES 6o (cited in docs/STAT_PANELS_FORMULA.md): a lead hero's block lands in its own class rows only.
[C5] (DIAGNOSTIC (lab output; readings mostly ADOPTED)) Lab swap, garrisons: KRS win share is unchanged within noise (Karol 93, Dominic 92, Ursar 94, Estrella 94, Flora 93 percent mean). Median change in KRS own losses against Karol: Dominic +4, Ursar -6, Estrella -2, Flora +2 percent.
    evidence: lab_lancer_swap_results_30_*.json; 12 KRS garrisons; 30 runs per variant on seeds 0-29.
[C6] (DIAGNOSTIC; class-tied rule MEASURED (register row 22)) In the six zero-Lancer garrisons the lab puts Dominic clearly below Karol and Ursar and Flora slightly below; Estrella ties.
    evidence: Median own-loss change against Karol: Dominic +25 (B00002 +27, B00010 +23, B00018 +24, B00019 +27, B00021 +25; B00008 win share 3 against 20), Ursar +3, Flora +3, Estrella -2 (within the 1-2 percent paired standard error plus seed drift). Ursar S3 and Dominic S2 have 0 triggers there.
[C7] (DIAGNOSTIC) Lab swap, rallies: every alternative raises KRS kills against Karol in all six rallies (median Ursar +29, Estrella +25, Flora +14, Dominic +5 percent). KRS win share rises from 1 percent with Karol to 27 (Ursar), 19 (Estrella), 14 (Flora) and 6 (Dominic).
    evidence: lab_lancer_swap_results_30_*.json for B00014, B00022-B00026.
[C8] (DIAGNOSTIC; widget form MEASURED (register row 15); size +15 ADOPTED from catalog) Estrella's and Flora's rally gains in the plain swap come mostly from the Karol widget left in the panel. Removing Karol's Rally Attack +15 line leaves Estrella +4 and Flora -4 percent kills against Karol. Dominic's Rally Lethality widget is exactly equivalent to Karol's Attack widget in the lab.
    evidence: lab_lancer_swap_widget_30_*.json: rally Estrella_W median kills +4, Flora_W -4, Dominic_W +5, identical to plain Dominic (Attack and Lethality are one product, register row 1).
[C9] (DIAGNOSTIC; ownership ASSUMED) If Estrella or Flora bring their own garrison widget (catalog +15, ASSUMED owned), the lab puts both clearly ahead of Karol in every KRS garrison.
    evidence: Estrella_W: own losses median -17 percent, lower in 12 of 12; B00008 KRS win 70 against Karol's 20. Flora_W: median -13 percent, lower in 12 of 12.
[C10] (OBSERVED (counts); SUPPORTED (stop-when-wiped reading; unmeasured)) The lab over-credits Lancer-tied skills on a thin-Lancer side. It fires Ursar S3 as often as Ursar S2, but in the real reports thin Lancer groups were wiped early and the 191 side's Ursar S3 fired far less than S2.
    evidence: Lab: Ursar S3/S2 triggers 19.9/20.2 (B00026), 5.7/5.7 (B00005). Real, SKILLS.csv attacker Ursar S2/S3: B00002 7/3, B00003 8/4, B00005 8/3, B00006 10/4, B00007 7/3, B00008 8/3, B00009 34/6, B00010 4/1, B00020 5/4. PARTICIPANT_CLASS_ROWS: KRS rally Lancers kept 0 percent in B00014, B00023, B00024, B00025, B00026 and 19 percent in B00022; B00009's 191 Lancers (72,088 visible) kept 0 percent.
[C11] (DIAGNOSTIC (bound)) With their Lancer-tied skill cut (the bound for Lancers that die at once), Dominic falls well below Karol everywhere. Ursar's rally gain shrinks to about +10 percent kills, while his garrison edge stays.
    evidence: lab_lancer_tied_bound.json. Dominic without S2: rally kills -19 to -23 percent, garrison losses +20 to +41 percent, KRS garrison win 77/60/73 percent in B00006/B00009/B00020. Ursar without S3: rally kills +6 to +15 percent (plain +26 to +40), garrison losses -11 to -27 percent (plain -9 to -23).
[C12] (DIAGNOSTIC) In the lab, the side-wide passives in the Lancer slot are worth far more than the choice among the five heroes. Removing Karol's skills raises KRS garrison losses by 72 percent (median) and cuts rally kills by 39 percent.
    evidence: lab_lancer_swap_diag_30_*.json, variant NONE: garrison KRS win 93 to 65 percent mean (B00002 50, B00006 13, B00008 0, B00009 0, B00020 13); rally kills -35 to -41 percent.
[C13] (DIAGNOSTIC; reading OPEN) How Karol S2 is read moves Karol by about as much as the gaps between him and Dominic, Estrella and Flora: reading it as the catalog's product instead of the lab's damage-dealt pile lowers KRS garrison losses 8 percent and raises rally kills 11 percent.
    evidence: KAROL_S2CAT diagnostic (heroes.DAMAGE_DEALT_TO_CLASS patched in memory): garrison losses lower in 12 of 12, median -8; rally kills median +11. heroes.py notes that no battle separates the two readings.
[C14] (DIAGNOSTIC; OBSERVED (real casualties)) The Lancer-slot choice does not explain the lab's misses. B00009 stays a KRS garrison win (87-100 percent) under every hero, and no swap brings the KRS rallies close to their real decisive wins.
    evidence: Table A. The rally baseline is far off: lab KRS casualties are 1.38x the real ones in B00014 and 2.0-2.4x in B00022-B00026, and lab kills are 0.46-0.71x the real kills. Best swap Ursar: 0-70 percent win, 0-20 percent once S3 is cut.
[C15] (OBSERVED vs DIAGNOSTIC) In the garrisons, the plain Karol lab run reproduces the real KRS casualties to the right size, which gives the garrison comparisons some standing (this is not a fit).
    evidence: Lab over real (start minus survivors): B00002 1.00, B00003 1.05, B00005 1.21, B00006 1.01, B00007 1.03, B00008 1.11, B00010 0.89, B00018 1.06, B00019 1.49, B00020 1.29, B00021 0.84.
[C16] (DIAGNOSTIC (upper bound)) A bigger hero block on the KRS Lancer rows (not represented in the swap) would matter little in the garrisons but noticeably on the rallies.
    evidence: lab_lancer_rows_bound.json, with the Lancer rows raised to the Infantry rows: garrison losses -1 to -6 percent, rally kills +5 to +19 percent, rally win 0-20 percent.
[C17] (OBSERVED; interpretation OPEN (possibly how the report counts it, or an OCR read)) Dominic S2 is recorded as Triggered 1 in the one Dominic report. That looks like a passive count, not a per-attack or per-turn trigger, whereas the lab fires it almost every turn.
    evidence: SKILLS.csv: B00016 attacker Dominic skill_2 'Spiky Assault' level 5 triggers 1 kills 0, with 22,849 visible Lancers that kept 100 percent (PARTICIPANT_CLASS_ROWS).

OPEN
Karol S2: does 'damage dealt to Lancers / Infantry' add into the damage-dealt pile with Aisling S1 and the Jessie / Jeronimo joiners (the lab's ADOPTED reading), or act as a separate product like the catalog's enemy damage-taken rows? It is worth about 8-11 percent and decides the Karol vs Estrella / Flora / Dominic ranking.
Does a class-tied skill (Ursar S3, Dominic S2) stop firing once its side's Lancers die mid-battle? This is unmeasured; the 191 Ursar S3/S2 counts and B00009's Lancer wipe support it.
Why are thin Lancer groups wiped first in the real reports (the register's class-spread item)? The lab's front-class absorption cannot produce it.
Does Ursar S3's '+25% damage received by targets for 1 turn' lift every class's hits on the struck class (the lab's reading), or only the Lancers' extra hit?
How much of the KRS Lancer-row deficit (840-1,160 Attack points below their Infantry rows) is Karol's Gen-12 hero block, and what block would Ursar, Estrella or Dominic bring on those accounts?
Do the KRS players own Estrella, Flora, Ursar or Dominic with exclusive gear (widgets)? The widget diagnostic assumes catalog maximum +15.
Why does Ursar beat Karol by 9-23 percent in the Lancer-bearing garrisons but not in the zero-Lancer ones? Removing S3 does not change it; it may be joiner pile interplay, for example Elif's enemy-Attack cut pooling with Ursar S1. Not decomposed.
What makes the lab lose every KRS rally that the real game won decisively? The Lancer captain is ruled out as the cause; class spread and T11/T12 beyond the table are the candidates.
Is B00016's 'Dominic S2 Triggered 1' how the report counts a per-attack skill, or a misread?

TESTS
Karol S2 pile-vs-product (Type 1): Gatot-free attacker clock instrument. Karol L5 captains the Lancer slot with no Lancers deployed (his skills are passive, so not tied), the attacker is Infantry plus Marksmen, and the defender is Infantry only. Pair A: one Jessie L5 joiner (+25 percent damage dealt) and Karol. Pair B: the same Jessie joiner and a captain with no damage rows in Karol's place. Read the wipe-clock ratio A/B. Karol S3's Attack +15 percent is common to both readings.
   if hypothesis: Pile reading (lab): clock ratio = 1.15 x (1 + 0.25 + 0.25)/(1 + 0.25) = 1.38.
   if not: Product reading (catalog): 1.15 x 1.25 = 1.4375. A 4 percent difference, readable on a long clock.
Karol vs Estrella head-to-head garrison (Type 1, deterministic): Same account and troops as a garrison with Seigel / X / Aisling, X = Karol or Estrella. Every skill on both sides is passive or turn-cadenced (Seigel, Karol, Estrella, Aisling), against the same deterministic attacker with no chance skills. Run once with Estrella's widget equipped and once without.
   if hypothesis: If Karol is the better garrison captain: the garrison's casualties are lower with Karol in both runs.
   if not: Lab prediction: casualties within about 2 percent of each other without Estrella's widget, and about 17 percent lower with Estrella and her Garrison Attack +15 widget.
Karol vs Dominic in a zero-Lancer garrison (Type 1): Same as the head-to-head but with Dominic in the Lancer slot and no Lancers deployed, so Dominic S2 cannot trigger (MEASURED rule) and every row is passive.
   if hypothesis: Karol is better with no Lancers: garrison casualties about 23-27 percent higher with Dominic (lab).
   if not: Dominic equal or better: casualties equal or lower with Dominic, meaning his S1 / S3 damage rows are worth more than the lab reads.
Lancer-tied skill after the Lancers die: Ursar captain over a side with a thin Lancer group (a few percent) facing an Aisling garrison whose S3 'extra damage against all enemy troops' reaches every class. Record Ursar S2 and S3 triggers and the per-class casualty rows (Lancers kept percent) per participant.
   if hypothesis: S3 stops when the Lancers are wiped: S3 triggers are about half the Lancer-alive turns and well below S2 (as in B00009: 34 against 6), and the Lancer group shows 0 percent kept.
   if not: S3 keeps firing from the captain slot: S3 triggers about equal S2 even after the Lancer group is gone.
Hero block on the Lancer rows (no battle needed): Same account, Stat Bonuses / scout panel read with Karol, then Ursar, then Estrella, then Dominic as Lancer captain, nothing else changed.
   if hypothesis: Only the Lancer rows move (GAME_RULES 6o), by the block difference. This gives the size missing from the swap: up to -6 percent garrison losses and +19 percent rally kills if it closes the whole gap.
   if not: Other classes' rows also move, or the Lancer rows do not, and the panel-kept swap would then be wrong in another way.
Ursar S3 rider scope: Ursar captain with Lancers plus Marksmen against a clock target, plus an Aisling S3 Kills row as the burst instrument. Compare the Marksman normal-hit and burst rows on S3 fire turns against the turns S3 does not fire.
   if hypothesis: Lab reading: Marksman hits on the struck class are x1.25 on S3 turns.
   if not: The rider applies only to the Lancers' own extra hit: Marksman rows are unchanged on S3 turns, and Ursar's lab rally edge shrinks further.