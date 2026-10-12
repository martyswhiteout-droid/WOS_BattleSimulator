WHAT THE 191 v 182 SvS BATCH CAN AND CANNOT SAY ABOUT LANCER CAPTAINS (Karol, Estrella, Ursar, Dominic, Flora)

Scope and method. I read the 25 canonical reports through the CSVs and docs/svs_191v182_2026-10-10/engine_replay.build(). There are 23 unique battles, because B00013 = B00009 and B00017 = B00011. These are Type-2 reports. Nothing was fitted or regressed, and no project file was changed. Scratch scripts are in C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/:
- lancer_groups.py / lancer_groups.json: the per-side table.
- lancer_detail.py: Ursar counters, Lancer survival, kill definition check.
- tables2.py: the tables below.
- swap_diag.py, swap_full.py, seeds.py: lab-engine DIAGNOSTICS only.
- bursts.py: descriptive burst sizes.

Labels used: MEASURED, SUPPORTED, ADOPTED, ASSUMED, OPEN, OBSERVED.

BOTTOM LINE
1. No pair in this batch differs only in the Lancer captain. Karol appears on exactly two KRS accounts:
   - Solchani's panel: 8 garrison battles.
   - Hero Boy: 4 unique garrison battles and 6 rallies.
   Karol never appears on a side whose other inputs match a non-Karol side. Flora does not appear at all.
2. The Karol sides won 17 of 18 unique battles. That is the record of those two accounts, not of Karol:
   - Every KRS garrison ran Indomitable Wall 24 and Starfire 21-24, at tier 11.78-12.00.
   - The 191 rallies they beat ran Starfire 3-16 at tier 11.23-11.91.
   - The one loss, B00009, came against the only 191 rally with Starfire 20.
3. The Karol, Estrella and Dominic skill rows read 1 trigger and 0 kills in every report. The reports therefore carry no counter evidence of how big their effect is. Only Ursar's counters move.
4. The batch gives no factual basis to say Karol was a better pick than Estrella, Ursar, Dominic or Flora. In my view Karol was not better than Estrella or Ursar in these lineups. That view rests on the lab engine (ADOPTED wording on MEASURED piles), not on the batch:
   - In every swap tried, Karol's kit ranked at or near the bottom.
   - No swap changed any winner.
5. What the batch does show about why Karol was usable is factual and narrow:
   - All three of his skills are side-wide (META hero, Appendix A ALL/ALL/ALL).
   - KRS fielded almost no Lancers, so his weak Gen-12 stat block sat on a class that did 0.1-9 percent of their visible kills.
   - His widget is a Rally Attack +15, so it works in their rallies, and they reused one trio in both roles.

1. GROUPS BY LANCER CAPTAIN (unique battles; duplicates B00013/B00017 left out)

Common notes for all tables:
- Panel edge is from features.json: the measured product law, own Marksmen against the enemy's Infantry. Above 1 means the side out-hits per unit.
- IW / MP / SF are the recorded T12 levels: Indomitable Wall, Meridian Phalanx, Starfire.
- Pets come from the SPECIAL_BONUSES value "Attack Bonus (Pet Skill)". The features.json column "Pet skills on" only checks that the label is present, so it reads "yes" for six rallies whose pets were 0 (B00005, B00007, B00010, B00018, B00019, B00021). That column is wrong; this table corrects it.
- The Lancer captain's own counters are 1 trigger, 0 kills in every Karol, Estrella and Dominic row, so they are not repeated.
- Note on B00008: the city is X:604 Y:580 ("0821"), but all 12 panel numbers equal Solchani's B00006 panel. That garrison was led on Solchani's stats.

Table 1. Karol as garrison captain (12 battles: won 11, lost 1)
| Battle | Account | Opponent Lancer captain | Result | Own survivors % | Opponent survivors % | Own troops M | Opponent troops M | Own tier | Opponent tier | Own IW | Own MP | Own SF | Opponent SF | Own pets | Opponent pets | Own panel edge | Own Infantry % | Own Lancer % | Own Marksman % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | Solchani | Ursar | won | 56 | 0 | 1.48 | 1.61 | 11.90 | 11.56 | 24 | 0 | 24 | 12 | on | on | 1.59 | 64 | 0 | 36 |
| B00003 | Solchani | Ursar | won | 77 | 0 | 1.83 | 1.61 | 11.91 | 11.40 | 24 | 21 | 23 | 3 | on | unread | 2.17 | 66 | 6 | 28 |
| B00005 | Solchani | Ursar | won | 77 | 0 | 1.83 | 1.68 | 12.00 | 11.67 | 24 | 21 | 24 | 6 | on | off | 1.56 | 56 | 9 | 36 |
| B00006 | Solchani | Ursar | won | 48 | 0 | 1.41 | 1.81 | 12.00 | 11.57 | 24 | 21 | 24 | 4 | unread | unread | 1.51 | 55 | 6 | 39 |
| B00007 | Solchani | Ursar | won | 71 | 0 | 1.83 | 1.61 | 12.00 | 11.73 | 24 | 9 | 23 | 4 | on | off | 2.04 | 68 | 0 | 32 |
| B00008 | 0821 city, Solchani panel | Ursar | won | 15 | 0 | 0.94 | 1.78 | 12.00 | 11.23 | 24 | 0 | 21 | 3 | on | on | 1.59 | 64 | 0 | 36 |
| B00009 | Hero Boy | Ursar | lost | 0 | 9 | 1.86 | 1.78 | 12.00 | 11.91 | 24 | 9 | 21 | 20 | on | on | 1.41 | 54 | 4 | 42 |
| B00010 | Hero Boy | Ursar | won | 85 | 0 | 1.86 | 1.61 | 12.00 | 11.47 | 24 | 3 | 24 | 16 | on | off | 2.88 | 59 | 0 | 41 |
| B00018 | Hero Boy | Estrella | won | 86 | 0 | 1.54 | 1.47 | 12.00 | 11.50 | 24 | 0 | 24 | 9 | on | off | 2.79 | 61 | 0 | 39 |
| B00019 | Hero Boy | Estrella | won | 81 | 0 | 1.24 | 1.60 | 12.00 | 11.73 | 24 | 0 | 24 | 9 | on | off | 2.79 | 57 | 0 | 43 |
| B00020 | Solchani | Ursar | won | 61 | 0 | 1.39 | 1.74 | 11.78 | 11.43 | 24 | 6 | 24 | 7 | on | on | 1.43 | 53 | 5 | 42 |
| B00021 | Solchani | Estrella | won | 60 | 0 | 0.83 | 1.58 | 11.90 | 11.36 | 24 | 0 | 24 | 9 | on | off | 3.09 | 70 | 0 | 30 |
The other two captains are always Seigel and Aisling.

Table 2. Karol as rally captain (Hero Boy; 6 battles, won all 6)
| Battle | Opponent Lancer captain | Result | Own survivors % | Own troops M | Opponent troops M | Own tier | Opponent tier | Own IW | Own MP | Own SF | Opponent SF | Own pets | Opponent pets | Own panel edge | Own Infantry % | Own Lancer % | Own Marksman % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00014 | Estrella (choppie's city) | won | 28 | 1.86 | 1.78 | 11.97 | 12.00 | 19 | 18 | 18 | 24 | on | on | 1.06 | 55 | 7 | 38 |
| B00022 | Estrella (Marty) | won | 58 | 1.86 | 1.50 | 11.93 | 12.00 | 14 | 10 | 13 | 24 | on | on | 0.77 | 53 | 12 | 35 |
| B00023 | Estrella (Marty) | won | 58 | 1.86 | 1.85 | 11.94 | 12.00 | 22 | 21 | 21 | 24 | on | on | 0.77 | 53 | 7 | 40 |
| B00024 | Estrella (Marty) | won | 51 | 1.86 | 1.81 | 12.00 | 12.00 | 22 | 21 | 21 | 19 | on | on | 0.77 | 54 | 2 | 43 |
| B00025 | Estrella (Marty) | won | 58 | 1.86 | 1.85 | 11.99 | 11.98 | 22 | 18 | 18 | 20 | on | on | 0.77 | 55 | 7 | 38 |
| B00026 | Estrella (Marty) | won | 55 | 1.86 | 1.85 | 12.00 | 11.98 | 24 | 21 | 24 | 19 | on | on | 0.77 | 53 | 5 | 42 |
The opponent garrison kept 0 percent in all six.

Table 3. Estrella as garrison captain (9 battles: won 3, lost 6; the other captains are always Seigel and Aisling)
| Battle | Account | Opponent Lancer captain | Result | Own survivors % | Own troops M | Opponent troops M | Own tier | Opponent tier | Own IW | Own MP | Own SF | Opponent SF | Own panel edge | Own Infantry % | Own Lancer % | Own Marksman % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00004 | UNI Hachuling | Ursar | won | 64 | 1.66 | 1.78 | 11.55 | 11.91 | 9 | 8 | 14 | 10 | 1.15 | 47 | 13 | 40 |
| B00011 | 191 choppie's city | Ursar | won | 51 | 1.48 | 1.73 | 11.96 | 11.58 | 24 | 24 | 21 | 9 | 1.35 | 48 | 7 | 45 |
| B00012 | 191 DeDe | Estrella | won | 74 | 1.79 | 1.72 | 11.84 | 11.52 | 21 | 17 | 20 | 9 | 1.95 | 40 | 18 | 42 |
| B00014 | 191 choppie's city | Karol | lost | 0 | 1.78 | 1.86 | 12.00 | 11.97 | 24 | 24 | 24 | 18 | 0.94 | 52 | 12 | 35 |
| B00022 | 191 Marty | Karol | lost | 0 | 1.50 | 1.86 | 12.00 | 11.93 | 24 | 21 | 24 | 13 | 1.29 | 64 | 10 | 27 |
| B00023 | 191 Marty | Karol | lost | 0 | 1.85 | 1.86 | 12.00 | 11.94 | 24 | 24 | 24 | 21 | 1.29 | 71 | 7 | 23 |
| B00024 | 191 Marty | Karol | lost | 0 | 1.81 | 1.86 | 12.00 | 12.00 | 24 | 16 | 19 | 21 | 1.29 | 55 | 9 | 36 |
| B00025 | 191 Marty | Karol | lost | 0 | 1.85 | 1.86 | 11.98 | 11.99 | 24 | 10 | 20 | 18 | 1.29 | 77 | 4 | 19 |
| B00026 | 191 Marty | Karol | lost | 0 | 1.85 | 1.86 | 11.98 | 12.00 | 24 | 15 | 19 | 24 | 1.29 | 73 | 3 | 24 |
Pets were on for both sides in all nine.
- B00011 counts come from the visible participants; its duplicate B00017 has Composition counts of 61-6-34 for the garrison and 45-14-41 for the rally.
- The duplicates also disagree on the rally's T12: 6/3/9 against 6/3/5.

Table 4. Estrella as rally captain (4 battles, lost all 4)
| Battle | Account | Other two captains | Opponent Lancer captain | Opponent survivors % | Own troops M | Opponent troops M | Own tier | Opponent tier | Own IW | Own MP | Own SF | Opponent SF | Own pets | Own panel edge | Own formation I-L-M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00012 | UNI Hachuling | Seigel/Aisling | Estrella | 74 | 1.72 | 1.79 | 11.52 | 11.84 | 9 | 6 | 9 | 20 | on | 0.51 | 58-3-39 |
| B00018 | 191 Cafe | Hank/Viveca | Karol | 86 | 1.47 | 1.54 | 11.50 | 12.00 | 9 | 9 | 9 | 24 | off | 0.36 | 50-10-40 |
| B00019 | 191 Cafe | Hank/Viveca | Karol | 81 | 1.60 | 1.24 | 11.73 | 12.00 | 7 | 6 | 9 | 24 | off | 0.36 | 50-11-39 |
| B00021 | 191 Mari | Hank/Viveca | Karol | 60 | 1.58 | 0.83 | 11.36 | 11.90 | 3 | 3 | 9 | 24 | off | 0.32 | 50-10-40 |

Table 5. Ursar as rally captain (12 battles, won 1). S2 = Horn of the Ancients firings; S3 = Poison Tips firings and kills.
| Battle | Account | Other two captains | Opponent Lancer captain | Result | Opponent survivors % | Own troops M | Own tier | Opponent tier | Own SF | Opponent SF | Own pets | Own panel edge | Own Lancer % | S2 firings | S3 firings | S3 kills |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | 191 NSR | Hank/Viveca | Karol | lost | 56 | 1.61 | 11.56 | 11.90 | 12 | 24 | on | 0.63 | 10 | 7 | 3 | 3148 |
| B00003 | 191 choppie | Seigel/Viveca | Karol | lost | 77 | 1.61 | 11.40 | 11.91 | 3 | 23 | unread | 0.46 | 13 | 8 | 4 | 3314 |
| B00004 | 191 NSR | Hank/Viveca | Estrella | lost | 64 | 1.78 | 11.91 | 11.55 | 10 | 14 | on | 0.87 | 10 | 5 | 3 | 5681 |
| B00005 | 191 Marty | Seigel/Viveca | Karol | lost | 77 | 1.68 | 11.67 | 12.00 | 6 | 24 | off | 0.64 | 10 | 8 | 3 | 2145 |
| B00006 | 191 JAMac8 | Seigel/Viveca | Karol | lost | 48 | 1.81 | 11.57 | 12.00 | 4 | 24 | unread | 0.66 | 10 | 10 | 4 | 11061 |
| B00007 | 191 choppie | Seigel/Viveca | Karol | lost | 71 | 1.61 | 11.73 | 12.00 | 4 | 23 | off | 0.49 | 10 | 7 | 3 | 2817 |
| B00008 | 191 NSR | Hank/Viveca | Karol | lost | 15 | 1.78 | 11.23 | 12.00 | 3 | 21 | on | 0.63 | 10 | 8 | 3 | 2890 |
| B00009 | 191 choppie | Seigel/Viveca | Karol | won | 0 | 1.78 | 11.91 | 12.00 | 20 | 21 | on | 0.71 | 10 | 34 | 6 | 13251 |
| B00010 | 191 NSR | Hank/Viveca | Karol | lost | 85 | 1.61 | 11.47 | 12.00 | 16 | 24 | off | 0.35 | 10 | 4 | 1 | 1108 |
| B00011 | 182 Ajeossi | Seigel/Viveca | Estrella | lost | 51 | 1.73 | 11.58 | 11.96 | 9 | 21 | on | 0.74 | 8 | 11 | 9 | 26658 |
| B00015 | 182 Ajeossi | Seigel/Viveca | Ursar | lost | 85 | 1.73 | 11.41 | 11.96 | 4 | 24 | on | 0.92 | 13 | 6 | 3 | 11558 |
| B00020 | 191 Zeus666 | Hank/Viveca | Karol | lost | 61 | 1.74 | 11.43 | 11.78 | 7 | 24 | on | 0.70 | 11 | 5 | 4 | 15856 |
On B00009 the rally kept 9 percent; every other rally in this table kept 0.

Table 6. Ursar as garrison captain (choppie's city) and Dominic as rally captain
| Battle | Side | Captains | Result | Own survivors % | Own troops M | Own tier | Own IW | Own MP | Own SF | Own pets | Own panel edge | Own formation I-L-M | Lancer captain counters |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00015 | 191 garrison | Seigel/Ursar/Viveca | won | 85 | 1.78 | 11.96 | 24 | 24 | 24 | on | 1.09 | 45-20-35 | S2 6, S3 6, S3 kills 21013 |
| B00016 | 191 garrison | Seigel/Ursar/Viveca | lost | 0 | 1.53 | 11.89 | 24 | 24 | 5 | on | 0.98 | 69-18-14 | S2 20, S3 9, S3 kills 24303 |
| B00016 | 182 UNI Kuhmuk Jin rally | Seigel/Dominic/Viveca | won | 72 | 1.55 | 11.66 | 7 | 5 | 8 | on | 1.01 | 51-7-41 | 1 trigger, 0 kills each |

Win record by Lancer captain (unique battles; OBSERVED):
- Karol: 17 of 18 (garrison 11 of 12, rally 6 of 6).
- Estrella: 3 of 13 (garrison 3 of 9, rally 0 of 4).
- Ursar: 2 of 14 (rally 1 of 12, garrison 1 of 2).
- Dominic: 1 of 1.
- Flora: 0 battles.

2. WHAT THE LANCER CAPTAINS' OWN COUNTERS AND PANELS SHOW

a) Karol, Estrella and Dominic: every skill row is "1 trigger, 0 kills" (OBSERVED: 19 Karol sides, 14 Estrella sides, 1 Dominic side).
- This includes Dominic S2 "Spiky Assault" (Lancers +60 percent per attack, target +25 percent damage taken), on a rally with 112,078 Lancers (B00016). It shows no Kills row of its own, so it is not a separate burst. That fits the lab's reading of it as a damage-dealt row (register row 4; ADOPTED).
- None of the three gives a number to measure.

b) Ursar S2 fires about every 2 turns (SUPPORTED). The S2 count is about half of the Aisling clock, taking 3 x Aisling S2 firings as the turn count (ASSUMED cadence):

| Battle | Ursar S2 firings | Turns from the Aisling clock |
|---|---|---|
| B00009 | 34 | about 66 |
| B00011 | 11 | about 21 |
| B00006 | 10 | about 21 |
| B00002 | 7 | about 12 |
| B00003, B00005, B00007, B00008 | 7 to 8 | about 15 |
| B00004 | 5 | about 9 |
| B00020 | 5 | about 9 |
| B00010 | 4 | about 9 |

This is consistent with the catalog's every-2-turns convention, which kits.md says the Lab Rat report already corroborates.

c) Ursar S3 stops when the side's Lancers die (OBSERVED; consistent with register row 22, the class-tied rule: MEASURED for Sonya, ADOPTED for Ursar S3).
- S3 equals S2 only where the Lancers lived: B00015 garrison, S3 6 and S2 6, with visible Lancers 40,531 of 40,531 kept.
- On the other 13 Ursar sides the visible Lancers were wiped. S3 is 1-9 while S2 is 4-34. In B00009, S2 fired 34 times and S3 only 6, so the Lancers lived about 12 of about 66 turns.

d) Ursar S3's own kills were 1.0 to 15.7 percent of its side's kills (OBSERVED).
- A side's kills are taken as the enemy's losses + injured. That definition was checked: summed visible participant kills track that number in proportion to the visible share, for example B00004 at 51 percent visible gives a ratio of 0.509.
- Against KRS garrisons: B00002 1.4 percent, B00003 2.3, B00004 2.7, B00005 1.5, B00006 4.3, B00007 1.5, B00008 1.0, B00009 2.0, B00010 1.2, B00020 8.4.
- Elsewhere: B00011 10.5, B00015 rally 12.7, B00015 garrison 3.5, B00016 garrison 15.7.
- The +25 percent target rider on other hits does not appear in these Kills rows.

e) Widgets per Lancer captain (OBSERVED, and they match kits.md):
- Karol, Rally Attack: "Rally Troops' Attack 15" on all 6 KRS rallies, and 0 in KRS garrisons.
- Estrella, Defender Attack: "Defender Troops' Attack 15" on Estrella garrisons B00004, B00011, B00012, B00014, B00017, B00022, B00023, B00025 and B00026 (the line is not captured in B00024). There is no rally line on the Estrella rallies B00012, B00018, B00019 and B00021.
- Ursar, Rally Attack: 12.5 (NSR), 15 (choppie, Zeus666, Ajeossi), 7.5 (Marty).
- Dominic, Rally Lethality: B00016 shows "Rally Troops' Lethality 30", which is Viveca's 15 plus Dominic's 15.
- Flora: Garrison Health in the catalog only.
- The widgets are role-gated as the MEASURED widget rule says (register row 15).

f) The Lancer row sits below the Infantry row on Karol sides (OBSERVED). The table gives (1 + Lancer Attack) / (1 + Infantry Attack) from STATS.csv:

| Lancer captain | Account and battles | Ratio |
|---|---|---|
| Karol | Solchani, B00002 / B00003 / B00021 | 0.731 |
| Karol | Solchani, B00005-B00008 / B00020 | 0.782 |
| Karol | Hero Boy | 0.821 |
| Dominic | Kuhmuk Jin, B00016 | 0.853 |
| Estrella | various | 0.895 to 0.997 |
| Ursar | various | 0.968 to 1.043 |

- The order follows the generation blocks in hero_stats.GEN_STAT, Attack: Gen 12 1451 percent, Gen 14 1791, Gen 15 1962, Gen 16 2132 (Gen 16 PROVISIONAL).
- But the row also carries class-specific gear, charms and research, so this is not a measurement of the hero block.
- Within one account (choppie), Ursar to Estrella at the same Infantry row moved the Lancer Attack from 4457.0 (B00009) to 4009.8 (B00011) or 4251.4 (B00014). Those two Estrella garrisons disagree with each other; see the flags below.

g) KRS barely used the class Karol's stat block lands on (OBSERVED).
- Lancer share of KRS garrisons: 0 percent in B00002, B00008, B00010, B00018, B00019 and B00021; 0.5 percent in B00007; 4-9 percent elsewhere.
- Lancer share of KRS rallies: 2-12 percent.
- Where visible, Lancer rows did 0.2-2.7 percent of KRS garrison kills and 0.1-9.0 percent of KRS rally kills.
- Running no Lancers also gave up Meridian Phalanx (Lancer T12, battle-start, 5 turns; GAME_RULES 6e). MP is 0 in those six garrisons and 21 in B00003, B00005 and B00006.

h) Thin Lancer groups die early against all-enemy bursts (OBSERVED).
- Wiped (0 percent visible Lancers kept): all 12 Ursar rally sides and all 4 Estrella rally sides.
- Survived: B00015 garrison (100 percent) and B00016 rally (100 percent), where the opposing Viveca S2 fired 0 and no Aisling was present; B00005 garrison (55 percent); B00012 garrison (46 percent); B00022 rally (19 percent).
- So the Lancer-tied parts of the kits depend on Lancer survival. Those are Ursar S3, Dominic S2, Estrella S3's Lancer half and Flora S2's Lancer half. Karol has none.
- On the KRS side, Karol S2 (+30 percent damage dealt to Lancers) always sat beside Aisling S3. The batch cannot separate the two.

3. LIKE-FOR-LIKE PAIRS: DOES ANY PAIR DIFFER ONLY IN THE LANCER CAPTAIN?

No. These are the closest candidates, best first.

P1, B00010 against B00018 (and B00019), Ursar against Estrella in a rally. Same Infantry and Marksman captains (Hank, Viveca), same opponent (Hero Boy's Karol garrison, 0 Lancers), pets off on both. This is the only pair where only the Lancer slot differs among the three captains.

| Item | B00010 | B00018 | B00019 |
|---|---|---|---|
| Rally account | NSR | Cafe | Cafe |
| Lancer captain | Ursar | Estrella | Estrella |
| Rally troops M | 1.61 | 1.47 | 1.60 |
| Rally tier | 11.47 | 11.50 | 11.73 |
| IW | 6 | 9 | 7 |
| MP | 3 | 9 | 6 |
| SF | 16 | 9 | 9 |
| Panel edge | 0.35 | 0.36 | 0.36 |
| Formation I-L-M | 50-10-40 | 50-10-40 | 50-11-39 |
| Infantry Attack panel | 3860.5 | 3470.7 | 3470.7 |
| Marksman Lethality panel | 2787.7 | 3062.5 | 3062.5 |
| Rally Attack widget line | 12.5 | 0 | 0 |
| Garrison troops M | 1.86 | 1.54 | 1.24 |
| Result | rally wiped | rally wiped | rally wiped |
| Garrison survivors % | 85.3 | 85.7 | 80.6 |
| Garrison casualties | 273,664 | 221,190 | 239,203 |
| Aisling S2 firings | 3 | 3 | 5 |
| Viveca S2 firings | 2 | 2 | 1 |
| Viveca S2 kills | 46,643 | 23,177 | 11,476 |
| Ursar S2 firings | 4 | n/a | n/a |
| Ursar S3 firings | 1 | n/a | n/a |
| Ursar S3 kills | 1,108 | n/a | n/a |

Joiners (first heroes) in P1:

| Side | B00010 | B00018 | B00019 |
|---|---|---|---|
| Rally | Mia, Wu Ming, Estrella, Jessie, 3 unidentified | Jessie x3, Mia, 2 unidentified | Jessie x3, Mia, 1 unidentified |
| Garrison | Ligeia x2, Seigel, Wu Ming | Lynn, Elif x2, Ligeia | Elif, Lynn, Jeronimo, Jessie, 4 unidentified |

Verdict: the outcomes are the same. The pair has no power, because at a panel edge of 0.35 no captain could change the result. The lab engine agrees (DIAGNOSTIC): swapping Ursar and Estrella moves the garrison's survivors by 2 points or less (B00010: 89.3 to 88.6; B00018: 84.2 to 85.9). The pair also fails the T12 band (SF 16 against 9), and accounts, joiners and garrison size all differ.

A side observation inside P1 (OBSERVED, single samples): normalised by own Marksmen and the law index, Viveca's S2 kills per firing are about 1.8 times higher on the Ursar side (index 55.4 against 30.5 and 28.3). Across all battles, Ursar-led 191 rallies range from 28.9 to 60.6 and Estrella-led ones from 28.3 to 36.5. The direction is consistent with Ursar S2 (Lancer and Marksman Lethality +30 percent, enemy Defense -30 percent) reaching bursts (ADOPTED). Two firings per side and different joiners make it suggestive only.

P2, B00015 against B00011 (= B00017): choppie's garrison with Ursar against with Estrella, facing the same UNI Ajeossi Seigel/Ursar/Viveca rally (identical panel, 1,729,980 troops). Both garrisons won. With Ursar the garrison kept 85 percent in about 12 turns; with Estrella, 51 percent in about 21 turns. It is not single-variable:
- The Marksman captain also changed (Viveca to Aisling).
- Troops were 1.78M against 1.48M.
- Lancer share was 20 percent against 6.
- The widgets differ: Defender Lethality only, against Defender Attack, Defense and Lethality.
- The garrison was wiped by B00016 in between and refilled by different reinforcers.

P3, B00015 against B00016: Ursar rally (Ajeossi) against Dominic rally (Kuhmuk Jin), both against choppie's Ursar garrison, 2 minutes apart. Ursar lost and Dominic won. It is not like-for-like:
- The rally accounts and panels differ: Infantry Attack 4371.4 against 3908.9, Lethality 3069.9 against 3550.5.
- The garrison changed from 45-20-35 with SF 24 and 624,215 Marksmen to 69-18-14 with SF 5 and 209,374 Marksmen. That collapse of the garrison's Marksmen is a bigger change than any captain.

P4, B00002 against B00021: NSR Hank/Ursar/Viveca against Mari Hank/Estrella/Viveca, both against Solchani, 1 second apart. Not like-for-like:
- B00021 hit B00002's 834,307 survivors.
- Pets were on against off.
- Panel edge was 0.63 against 0.32, SF 12 against 9, tier 11.56 against 11.36.
- Both lost.

P5, B00014 and B00022-B00026: a head-to-head, not a pair. The Hero Boy Seigel/Karol/Aisling rally beat Seigel/Estrella/Aisling garrisons 6 of 6, so the trios differ only in the Lancer slot.
- Per unit the garrison was stronger: rally edge 0.77 against Marty.
- Marty's garrisons ran 55-77 percent Infantry and only 19-36 percent Marksmen (348,075 to 642,022). The KRS rally ran 35-43 percent Marksmen (648,730 to 805,811).
- Joiners differ too. Composition and joiners, not the Lancer captain, are the large visible differences.
- The lab engine calls the garrison in at least 49 of 50 runs here. Swapping either side's Lancer captain did not change that (section 5).

Pairs that do not exist at all:
- Karol against Estrella on one account or in one role against one opponent.
- Karol against Ursar, Dominic or Flora in matched conditions.
- Any Flora battle.

4. THE CONFOUNDS THAT MAKE A CAPTAIN COMPARISON IMPOSSIBLE FROM THIS BATCH (all OBSERVED)
1. Account identity. All 19 Karol report sides are Solchani's panel (8 battles) or Hero Boy's (11 sides). All Ursar rallies against Karol are 191 accounts. Captain and account are inseparable.
2. T12 depth. Every KRS garrison had Indomitable Wall 24 and Starfire 21-24. The 191 rallies against them had Starfire 3-16, except B00009 (Starfire 20), which is the one 191 win.
3. Tier. KRS sides were 11.78-12.00. The 191 rallies were 11.23-11.91.
4. Panels. Per-unit edge was 1.41-3.09 for KRS garrisons and 0.32-0.87 for the 191 rallies against them.
5. Pets. Pets were off on six 191 rallies (B00005, B00007, B00010, B00018, B00019, B00021) and on every KRS side where read.
6. Troop counts and garrison state, including multi-rally sequences: B00021 hit B00002's survivors, and B00016 hit a garrison whose reinforcements had changed.
7. Formation. KRS had 0-12 percent Lancers; 191 and UNI had 7-20. Marty's garrisons were thin in Marksmen.
8. Joiners. Which four of up to eight applied is not shown, and 95 of 279 first heroes are unidentified.
9. The other two captains co-vary with the Lancer captain:
   - Karol is always with Seigel and Aisling.
   - Ursar is always with Viveca, plus Hank or Seigel.
   - Estrella is with Seigel and Aisling in garrisons and B00012, and with Hank and Viveca in the Cafe and Mari rallies.
   - Dominic is with Seigel and Viveca.
   So the Lancer captain is confounded with Aisling against Viveca, the strongest burst difference in the batch.
10. Role. Karol was 12 garrison and 6 rally; Ursar 12 rally and 2 garrison; Estrella 9 garrison and 4 rally. Role also decides which widget is live.
11. Stat block. It lands on the Lancer row only, and that row also varies by account.
12. Sample size. Each battle is one Type-2 sample with chance procs (Viveca S2, Mia and Flora curses).

5. LAB-ENGINE CAPTAIN-SWAP DIAGNOSTIC (DIAGNOSTIC ONLY, NOT A FIT, NOT BATCH EVIDENCE)

Setup:
- wos_sim/formula_research/lab_engine with Options(beyond_table="t10_standin"), seeds 0-3 (common seeds across swaps).
- Inputs from engine_replay.build().
- The Lancer captain is replaced in the same slot. The panel is final, so the recorded hero's stat block on the Lancer row stays.
- In swap_full.py the widget moves too, using the MEASURED widget rule (register row 15): a factor (1 + w) on the whole stat, role-gated. The catalog widget is assumed at w = 0.15 (ASSUMED).
- Hero rows are the lab's ADOPTED wording rows, including Karol S2 as damage dealt to a class inside the damage-dealt pile (heroes.DAMAGE_DEALT_TO_CLASS).
- The result is the garrison's survivors in percent. For the KRS rally slot, lower is better for the rally. For the KRS garrison slot, higher is better.
- Seed spread of the recorded margin over 8 seeds: B00002 48.8-70.6, B00024 42.1-55.9. Differences below about 5 points are not distinguishable.

KRS rally slot (Karol recorded), garrison survivors %, skills plus widget:
| Battle | Karol (recorded) | Estrella (loses the Rally Attack widget) | Ursar | Dominic (Lethality widget for Attack) | Flora (no rally widget) |
|---|---|---|---|---|---|
| B00024 | 52.8 | 54.4 | 37.7 | 49.1 | 56.0 |
| B00022 | 44.8 | 41.0 | 28.1 | 43.0 | 48.7 |

KRS garrison slot (Karol recorded), garrison survivors %, skills plus widget:
| Battle | Karol (recorded) | Estrella (+Defender Attack widget) | Ursar | Dominic | Flora (+Defender Health widget) |
|---|---|---|---|---|---|
| B00002 | 61.5 | 68.0 | 57.8 | 50.5 | 62.7 |
| B00009 | 48.9 | 53.1 | 53.0 | 44.0 | 50.8 |

Skills-only swaps on the 191 and UNI sides (garrison survivors %):
- B00009 rally, Ursar to Karol: 48.9 to 55.4, worse for the rally.
- B00015 rally, Ursar to Karol: 53.5 to 60.2, worse for the rally.
- B00015 garrison, Ursar to Karol: 53.5 to 38.9. That garrison had 20 percent Lancers, so Ursar S3 was live.
- B00022 Marty garrison, Estrella to Karol: 44.8 to 37.2.
- B00024 Marty garrison, Estrella to Karol: 52.8 to 44.9.

The real-winner fraction did not change in any swap: B00002, B00010, B00015 and B00018 stay 4 of 4; B00009, B00022 and B00024 stay 0 of 4. So the lab engine's misses are not caused by the Lancer captain rows as modelled.

Model mechanism (SUPPORTED by the MEASURED pile rules; the rows are ADOPTED):
- Karol S1 (all troops -20 percent damage taken) goes into the damage-taken divisor. Seigel S3 (Infantry -25 / -30 percent) and the usual joiners (Wu Ming, Nora) already fill it.
- Karol S2 (+25 percent against Infantry, +30 against Lancers) adds into the damage-dealt pile. Aisling S1 (+20 percent) and Jessie or Nora already fill that (register row 4, MEASURED).
- So both Karol rows are diluted.
- Estrella S1 (enemy Defense -25 percent) and Ursar S1 (enemy Attack -25 percent) are enemy-stat divisors (register row 9, MEASURED). Ursar S2 also raises Marksman Lethality. The Seigel/Karol/Aisling trio leaves those piles empty unless a Ligeia or Elif joiner is present.

Context from the existing joiner model, docs/joiner_redteam_2026-10-07/final/results_enemy_karol_20261011.json (MODEL, robust ln B for their rally against the owner's S3 garrison; higher is better for the rally):

| Variant | ln B |
|---|---|
| Karol | -0.399 |
| Ursar in Karol's slot | -0.289 (about +12 percent) |
| Dominic in Karol's slot | -0.364 (about +3.5 percent) |
| Karol with a Gen-16 block | -0.374 |
| Karol without his widget | -0.472 |

That model never put Estrella or Flora in Karol's slot.

6. DATA FLAGS (possible OCR or capture issues; I have not theorised on them)

| Flag | What was seen | What to check |
|---|---|---|
| F1. features.json pet column | "Pet skills on" checks label presence, not value. Wrong for the six rallies listed above. | Fix the column before reusing it. |
| F2. B00011 against B00017 (one battle) | Different rally T12 (6/3/9 against 6/3/5) and formations from different count sources: participants 62-8-31 / 48-7-45, Composition 45-14-41 / 61-6-34. | Which record is right. |
| F3. choppie's city, Seigel/Estrella/Aisling garrisons | Infantry row identical (4490.9 / 4192.9), but Lancer row is 4251.4 / 3966.3 / 3216.3 / 2928.7 in B00014 against 4009.8 / 3743.2 / 2666.5 / 2396.3 in B00011 / B00017. Marksman row also differs (Health 2989.1 against 2844.6). B00014's Marksman Attack 4490.5 sits next to its Infantry 4490.9. | Is it OCR, or a different garrison leader's heroes? Please check the B00011 / B00017 Stat Bonuses capture. |
| F4. Solchani's Lancer row | Attack 3062.0, Health 2124.5-2235.7 in B00002 / B00003 / B00021 (20:17-20:21) against 3278.7 and 2860.8-3008.8 in B00005-B00008 / B00020 (20:31-20:46). Infantry and Marksman rows unchanged, Karol recorded throughout. | Gear upgrade, another hero instance, or OCR. |
| F5. B00016 garrison | Lancer rows did 89.5 percent of visible kills (60,829 of 67,983) with 21 percent of the side visible. Every other side is at most 31 percent. | Check the capture. |
| F6. Timeline | Hero Boy's Seigel/Karol/Aisling rally hit at 22:22:02 (B00014), and his city garrison with the same trio and his panel fought at 22:22:18 (B00019). | Do garrison reports show the owner's heroes and panel even when they are away? |
| F7. B00024 defender | Aisling S2 16 against S3 9. | Already flagged in the previous analysis. |

7. WHAT I CAN SAY ABOUT KAROL, FACTUALLY
- I do not think this batch shows Karol is better than Estrella, Ursar, Dominic or Flora. The batch cannot rank them.
- In my view Karol was not a better pick than Ursar in a rally, and not better than Estrella in a garrison. The lab diagnostic and the joiner model agree on that. Both rest on ADOPTED wording rows and await the tests below.
- What the batch does show (OBSERVED) is why Karol was usable:
  - All three skills work with no Lancers.
  - KRS ran 0-12 percent Lancers, so the weak Gen-12 block cost little.
  - His Rally Attack +15 widget fired in all six KRS rallies.
  - KRS reused one trio in both roles.
- Estrella's widget is garrison-only, so as a rally captain she brings no widget. In a garrison, Karol brings no widget at all.

CLAIMS
[C1] (OBSERVED) No pair in the batch differs only in the Lancer captain. Karol is never matched against another Lancer captain under like inputs, and Flora does not appear.
    evidence: Karol sides: Solchani's panel (B00002, 03, 05, 06, 07, 08, 20, 21) and Hero Boy (garrison B00009/13, 10, 18, 19; rally B00014, 22-26). The only same-account Lancer switch is choppie's garrison (Ursar in B00015/16, Estrella in B00011/14/17), where the Marksman captain, troops (1.78M against 1.48M), Lancer share (20% against 6%), widgets and reinforcers also changed.
[C2] (OBSERVED) The closest pair is B00010 (NSR Hank/Ursar/Viveca) against B00018/B00019 (Cafe Hank/Estrella/Viveca) versus Hero Boy's Karol garrison. Outcomes are the same and the pair has no power.
    evidence: Pets off in all three; edge 0.35 against 0.36; tier 11.47 against 11.50/11.73; formation 50-10-40. All rallies wiped. Garrison survivors 85.3 / 85.7 / 80.6%; Aisling S2 fired 3 / 3 / 5. Differences remain: SF 16 against 9, Infantry Attack 3860.5 against 3470.7, Rally Attack line 12.5 against 0, garrison size 1.86M against 1.54M / 1.24M, and joiners.
[C3] (OBSERVED) Every Karol, Estrella and Dominic skill row reads 1 trigger, 0 kills. The batch carries no counter evidence of their size.
    evidence: SKILLS.csv: 19 Karol sides, 14 Estrella sides, and B00016 attacker Dominic S1, S2 and S3 each at triggers 1, kills 0, with 112,078 Lancers on that side.
[C4] (SUPPORTED) Ursar S2 fires about once every 2 turns.
    evidence: S2 firings against the Aisling clock (3 x Aisling S2): B00009 34 / ~66, B00011 11 / ~21, B00006 10 / ~21, B00002 7 / ~12, B00004 5 / ~9, B00010 4 / ~9, B00020 5 / ~9. Consistent with the catalog's every-2 convention (kits.md, Lab Rat corroboration).
[C5] (OBSERVED) Ursar S3 stops when its side's Lancers die. It matches S2 only where the Lancers survived.
    evidence: B00015 garrison: S2 6, S3 6, visible Lancers 40,531 of 40,531 kept. The 13 other Ursar sides: visible Lancer survivors 0, S3 1-9 while S2 4-34 (B00009: 34 against 6). Consistent with register row 22 (class-tied; MEASURED for Sonya, ADOPTED for Ursar S3).
[C6] (OBSERVED) Ursar S3's own kills were 1.0-15.7% of its side's kills, and 1.0-8.4% against the KRS garrisons.
    evidence: S3 kills over enemy losses + injured: B00002 1.4%, B00006 4.3%, B00008 1.0%, B00009 2.0%, B00010 1.2%, B00020 8.4%, B00011 10.5%, B00015 rally 12.7%, B00015 garrison 3.5%, B00016 garrison 15.7%. The kills definition was checked against participant kill sums (for example B00004: 51% visible, ratio 0.509).
[C7] (OBSERVED) The Lancer captains' widgets match the catalog and are role-gated: Karol Rally Attack, Estrella Defender Attack, Ursar Rally Attack, Dominic Rally Lethality.
    evidence: 'Rally Troops' Attack 15' on all 6 KRS rallies and 0 in KRS garrisons. 'Defender Troops' Attack 15' on Estrella garrisons B00004, 11, 12, 14, 17, 22, 23, 25, 26; no rally line on Estrella rallies B00012, 18, 19, 21. Ursar rallies show 12.5 / 15 / 7.5. B00016 shows Rally Lethality 30 (Viveca + Dominic). Rule: register row 15, MEASURED.
[C8] (OBSERVED) KRS fielded almost no Lancers, so Karol's Gen-12 stat block sat on a class that did very few of their kills. All three of his skills are side-wide (META).
    evidence: Lancer share 0% in garrisons B00002, 08, 10, 18, 19, 21 (0.5% in B00007, 4-9% elsewhere) and 2-12% in rallies. Visible Lancer kill share 0.2-2.7% (garrisons) and 0.1-9.0% (rallies). Appendix A: Karol ALL/ALL/ALL, META.
[C9] (OBSERVED) The Lancer row sits below the Infantry row in the order Karol < Dominic < Estrella < Ursar. Because class-specific gear, charms and research also enter that row, this is not a measurement of the hero block.
    evidence: (1 + Lancer Attack) / (1 + Infantry Attack): Solchani 0.731 and 0.782, Hero Boy 0.821, Dominic 0.853, Estrella 0.895-0.997, Ursar 0.968-1.043. GEN_STAT Attack blocks: Gen 12 1451%, Gen 14 1791%, Gen 15 1962%, Gen 16 2132% (provisional).
[C10] (OBSERVED) Thin Lancer groups were wiped wherever the enemy's all-enemy bursts fired. The Lancer-tied rows of Ursar, Dominic, Estrella and Flora depend on Lancer survival; Karol has no such row.
    evidence: 0% visible Lancers kept on all 12 Ursar rally sides and all 4 Estrella rally sides. Lancers survived on B00015 garrison (100%) and B00016 rally (100%), where the opposing Viveca S2 fired 0 and no Aisling was present, and on B00005 garrison 55%, B00012 garrison 46%, B00022 rally 19%.
[C11] (ADOPTED) DIAGNOSTIC: in the no-fudge lab engine Karol never ranks first in any slot tried, and no Lancer swap changes any winner. Ursar beats Karol clearly in the KRS rally slot; Estrella, with her garrison widget, beats Karol in the KRS garrison slot.
    evidence: Garrison survivors %, seeds 0-3, skills and widget moved. Rally slot, B00024: Karol 52.8, Estrella 54.4, Ursar 37.7, Dominic 49.1, Flora 56.0; B00022: 44.8, 41.0, 28.1, 43.0, 48.7. Garrison slot, B00002: Karol 61.5, Estrella 68.0, Ursar 57.8, Dominic 50.5, Flora 62.7; B00009: 48.9, 53.1, 53.0, 44.0, 50.8. Seed spread 42.1-55.9 (B00024) and 48.8-70.6 (B00002). Real-winner fractions unchanged in every swap.
[C12] (SUPPORTED) Model mechanism: Karol's S1 and S2 fall into the damage-taken and damage-dealt piles that Seigel S3, Aisling S1 and the common joiners already fill, so they are diluted. Estrella S1, Ursar S1 and Ursar S2 sit in enemy-stat and Lethality piles that the KRS trio leaves empty.
    evidence: Damage-dealt rows add in one pile (register row 4, MEASURED). Enemy stat cuts divide (row 9, MEASURED). A single damage-taken cut divides (GAME_RULES 6u, MEASURED); several cuts pooling in one divisor is the chosen reading. Karol S2 is coded in the damage-dealt pile (heroes.DAMAGE_DEALT_TO_CLASS, ADOPTED).
[C13] (OBSERVED) The record of 17 Karol wins in 18 is the record of two KRS accounts with full T12 and higher tier, not of Karol.
    evidence: Every KRS garrison ran IW 24 and SF 21-24 at tier 11.78-12.00. The 191 rallies against them ran SF 3-16 at tier 11.23-11.91. The one Karol loss, B00009, was against the only rally with SF 20.
[C14] (OBSERVED) The Karol rally's 5 of 5 wins over Marty's Estrella garrison came against a stronger per-unit garrison that was thin in Marksmen. Composition is a larger visible difference than the Lancer captain.
    evidence: B00022-26: rally edge 0.77. Garrison Marksmen 19-36% (348,075-642,022) against the rally's 35-43% (648,730-805,811). Lab engine: real winner 0 to 1 of 50, and still 0 of 4 after every Lancer swap.
[C15] (OBSERVED) The features.json 'Pet skills on' column is wrong for six rallies; their pets were off.
    evidence: features.py pets() tests whether the label is present. SPECIAL_BONUSES 'Attack Bonus (Pet Skill)' = 0 for the attackers of B00005, B00007, B00010, B00018, B00019 and B00021. B00003 attacker is null (conflict); B00006 has no popup.
[C16] (OPEN) Several panel and record inconsistencies need a screenshot check before anything is built on them.
    evidence: choppie's city Estrella garrisons: Lancer row 4251.4/3966.3/3216.3/2928.7 (B00014) against 4009.8/3743.2/2666.5/2396.3 (B00011/17) with an identical Infantry row. Solchani's Lancer row: Attack 3062.0 to 3278.7, Health 2235.7 to 3008.8 between 20:21 and 20:31. B00011 and B00017 record rally T12 6/3/9 and 6/3/5. B00016 garrison Lancer rows did 89.5% of visible kills.

OPEN
B00011/B00017 and B00014: the choppie's-city Seigel/Estrella/Aisling garrisons show the same Infantry row but different Lancer and Marksman rows. Is this OCR, or was the garrison led by different hero instances? Please re-read the B00011 Stat Bonuses screenshot.
Solchani's Lancer row rose between 20:21 (B00003) and 20:31 (B00005): Attack 3062.0 to 3278.7, Lethality 2488.6 to 3353.0, Health 2235.7 to 3008.8, with Karol recorded throughout. Was this a gear upgrade mid-event, a different Karol owner, or OCR?
Do garrison reports show the city owner's captains and panel even when his heroes are out? Hero Boy's rally with Seigel/Karol/Aisling hit at 22:22:02 (B00014), and his garrison with the same trio and panel fought at 22:22:18 (B00019).
Which four joiners actually applied on each side? This is not shown, and 95 of 279 first heroes are unidentified. Joiners differ in every candidate pair.
Karol S2 ('Damage Dealt to Lancers +30%, to Infantry +25%'): does it add inside the damage-dealt pile with Aisling S1 and Jessie, or act as its own factor? No battle separates the two; the lab reading is ADOPTED.
Does the Lancer captain's stat block on the Lancer row matter at 0-12% Lancers? The Gen-16 block is provisional and Karol's Gen-12 value is extrapolated (ASSUMED). The joiner model puts it at about 2.5%.
The joiner model (enemy_karol_20261011) tested only Ursar and Dominic in Karol's slot. Estrella and Flora in that slot, with the role-correct widget, have never been modelled.
Are the B00016 garrison's Lancer kill share (89.5% of visible kills, 21% visible) and the B00024 garrison's Aisling S3 9 against S2 16 genuine or capture errors?
Is the larger Viveca S2 kill per firing on Ursar-led sides (P1: index 55.4 against 30.5 / 28.3) Ursar S2 reaching bursts, or joiner and account noise? There are only 1-3 firings per side.

TESTS
Karol S2 target-class test (Type-1, lab clock): Killer side has Karol as Lancer captain with 0 Lancers and no other damage-dealt rows; a baseline uses a Lancer captain without damage rows, everything else identical. Fight two victims behind the same clock instrument: (a) Infantry only, (b) Marksmen only. Compute (baseline clock / Karol clock) for each victim; Karol S3's Attack +15% cancels in the ratio of the two.
   if hypothesis: If Karol S2 is a +25% damage-dealt row against enemy Infantry only: the speed-up against the Infantry victim divided by the speed-up against the Marksman victim = 1.25.
   if not: If S2 does not act, or acts on every class: the ratio is 1.00. If it is weaker or pooled differently than worded: a value between 1.00 and 1.25.
Karol S1 against Estrella S3 on the dying side (Type-1): Same killer each time. The victim side has Seigel as Infantry captain, 0 Lancers, and Karol or Estrella as Lancer captain (their shared Attack +15% / Defense +10% cancels). Victim (a) Infantry only, (b) Marksmen only. Read the wipe clocks.
   if hypothesis: If damage-taken cuts pool in one divisor with Seigel S3: Infantry victim clock Estrella/Karol = (1+0.25+0.25)/(1+0.25+0.20) = 1.034; Marksman victim clock Karol/Estrella = 1.20 (Karol's all-troops -20% protects Marksmen, Estrella's -25% is Infantry only).
   if not: If damage-taken cuts multiply instead: Infantry ratio 1.042. If Karol S1 does not reach Marksmen: Marksman ratio 1.00.
Ursar S3 class-tie check (Type-1): Ursar captains a side with 0 Lancers, then with a Lancer group that survives the whole battle. Same clock. Read the S2 and S3 trigger rows.
   if hypothesis: If S3 is tied to the Lancers' attacks (register row 22, as the batch suggests): S3 = 0 triggers with no Lancers and equals S2 when the Lancers survive (as in B00015 garrison, 6 and 6). S2 fires about every 2 turns in both cases.
   if not: If S3 is turn-cadenced and not tied: S3 roughly equals S2 even with no Lancers. If S2 is tied: S2 also reads 0 with no Lancers.
Matched Lancer-captain A/B in real rallies (Type-2, distribution check only, never a fit): One rally leader, the same four joiner flags, the same troop mix and pets, against the same garrison: at least 3 repeats each with Ursar, Estrella and (if owned) Karol as Lancer captain. Record garrison casualties and the Aisling or Viveca clock. Compare the distributions only.
   if hypothesis: If the lab engine's ranking holds (Ursar ahead of Karol in a rally; Estrella without a rally widget about level with Karol): Ursar rallies inflict clearly more garrison casualties per turn than Karol rallies, and Karol and Estrella overlap.
   if not: If Karol truly carried the KRS results: Karol rallies inflict clearly more casualties than Ursar rallies under matched inputs, against the model's ranking.
Re-read the disputed stat panels (data check): Re-check the Stat Bonuses screenshots of B00011, B00017 and B00014 (choppie's-city garrison) and of B00003 against B00005 (Solchani's Lancer row) against the CSVs.
   if hypothesis: If these are OCR errors: the re-read values match one set (for example, B00011's Lancer row equals B00014's) and the anomaly goes away.
   if not: If the values are confirmed: different Lancer and Marksman hero instances (or a gear change) sat behind the same recorded trio, and the account confound is larger than assumed.