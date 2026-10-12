PROC AND COUNTER FORENSICS, SvS 191 v 182 (B00002-B00026), REPORT ONLY

Scope and method
- Read only: SKILLS.csv (captain triggers and kills), TROOP_SKILL_COUNTERS.csv, PARTICIPANT_CLASS_ROWS.csv, SIDE_TOTALS.csv, COMPOSITION.csv in wos_sim/data/experiments/191v182 SvS, plus the class counts of docs/svs_191v182_2026-10-10/engine_replay.py build() (B00002-B00007 from the three troop bars in ASSUMED screen order; B00008-B00013 from the visible participants scaled to the total, ASSUMED representative). Scratch scripts only, in the session scratchpad (svs_review/forensics.py, tables.py, burstshare.py, pooled2.py). No engine, catalog, data, rules or test file touched; nothing fitted; no pytest run.
- Screenshots read directly to check the rows everything below leans on: B00023 S0010, B00016 S0008, B00011 S0007, B00017 S0007, B00003 S0008, B00020 S0008, B00004 S0010, B00008 S0007. All agree with the CSVs except the B00017 item in the anomaly list.
- Duplicates B00009 = B00013 and B00011 = B00017 are counted once in every pooled number.
- Kills on a report = the victim's losses + injured, about 35 percent of all casualties in this batch (B00002 attacker: injured 562,697, lightly injured 1,044,965). Casualties per burst firing = Kills / 0.35.
- A troop row missing from Battle Details is read as 0 triggers: the screen leaves a blank cell opposite a row only the other side has (B00003 S0008, B00011 S0007) and drops a row neither side triggered (B00020 S0008 has no Volley row on either side). OBSERVED.
- Cadence convention: an every-N-turns skill fires at the end of each cycle, so k firings put the battle at turns N times k to N times k + N - 1 (MEASURED for Vulcanus S3 and Ahmose S1; Aisling S2 = S3 = floor(T / 3) in the lab G, L and E series).
- Class-tie rule (findings register row 22): a skill with its own damage packet or a class strike counter counts only while that class attacks; a turn-cadenced row without its own packet keeps counting. MEASURED for Sonya S2 / S3 and Gordon S1 / S2; ADOPTED here for Aisling, Ursar, Hank, Viveca and the troop rows. A row with a Kills value has its own packet. Aisling S2, Ursar S2 and Hank S2 / S3 show a kill dash in every report.
- Labels: MEASURED, SUPPORTED, ADOPTED, ASSUMED, OPEN, OBSERVED. z-scores and binomial probabilities test a stated reading. They are diagnostics, not fits.

1. Battle length from the turn clocks
Every battle with two or three independent turn clocks gives a non-empty intersection, 14 battles in all (OBSERVED).
- Ursar S2 has no cadence in its text ("increasing Lancer and Marksman Lethality by ... for 2 turns and reducing enemy troops' Defense by ... for 1 turn"). An every-2-turns clock firing on turns 2, 4, 6 agrees with Aisling S2 in all 12 battles where both appear. Firing from turn 1 (1, 3, 5) is rejected by B00006 (19-20 against Aisling 21-23), B00007 (13-14 against 15-17) and B00010 (7-8 against 9-11). SUPPORTED.
- Hank S3 ("Every 4 turns") fires at the end of each cycle. Firing from turn 1 is rejected by B00019 (9-12 against 15-17) and B00021 (17-20 against 21-23). SUPPORTED.
- These packet-free clocks run to the end on losing sides too. Examples: Ursar S2 34 on B00009's rally after its Lancers were gone; Aisling S2 20 on B00023's losing garrison.

Table 1. Turn clocks and battle length
| Battle | Winner | Aisling S2 attacker | Aisling S2 defender | Ursar S2 attacker | Ursar S2 defender | Hank S3 attacker | Turns low | Turns high |
|---|---|---|---|---|---|---|---|---|
| B00002 | defender | n/a | 4 | 7 | n/a | 3 | 14 | 14 |
| B00003 | defender | n/a | 5 | 8 | n/a | n/a | 16 | 17 |
| B00004 | defender | n/a | 3 | 5 | n/a | 2 | 10 | 11 |
| B00005 | defender | n/a | 5 | 8 | n/a | n/a | 16 | 17 |
| B00006 | defender | n/a | 7 | 10 | n/a | n/a | 21 | 21 |
| B00007 | defender | n/a | 5 | 7 | n/a | n/a | 15 | 15 |
| B00008 | defender | n/a | 5 | 8 | n/a | 4 | 16 | 17 |
| B00009 / B00013 | attacker | n/a | 22 | 34 | n/a | n/a | 68 | 68 |
| B00010 | defender | n/a | 3 | 4 | n/a | 2 | 9 | 9 |
| B00011 / B00017 | defender | n/a | 7 | 11 | n/a | n/a | 22 | 23 |
| B00012 | defender | 6 | 6 | n/a | n/a | n/a | 18 | 20 |
| B00014 | attacker | 15 | 15 | n/a | n/a | n/a | 45 | 47 |
| B00015 | defender | n/a | n/a | 6 | 6 | n/a | 12 | 13 |
| B00016 | attacker | n/a | n/a | n/a | 20 | n/a | 40 | 41 |
| B00018 | defender | n/a | 3 | n/a | n/a | 2 | 9 | 11 |
| B00019 | defender | n/a | 5 | n/a | n/a | 3 | 15 | 15 |
| B00020 | defender | n/a | 3 | 5 | n/a | 2 | 10 | 11 |
| B00021 | defender | n/a | 7 | n/a | n/a | 5 | 21 | 23 |
| B00022 | attacker | 14 | 14 | n/a | n/a | n/a | 42 | 44 |
| B00023 | attacker | 20 | 20 | n/a | n/a | n/a | 60 | 62 |
| B00024 | attacker | 16 | 16 | n/a | n/a | n/a | 48 | 50 |
| B00025 | attacker | 20 | 20 | n/a | n/a | n/a | 60 | 62 |
| B00026 | attacker | 23 | 23 | n/a | n/a | n/a | 69 | 71 |

2. When each class stopped attacking (class-tied counters)

2a. Aisling S3 against S2
OBSERVED: the split is perfect. S3 = S2 on all 20 distinct winning Aisling sides. S3 is below S2 on all 7 distinct losing Aisling sides:
- B00009 defender: 10 against 22
- B00012 attacker: 4 against 6
- B00014 defender: 13 against 15
- B00022-B00026 defender: 6, 7, 9, 6, 9 against 14, 20, 16, 20, 23

This is not an OCR error. B00023 S0010, read directly: defender (left) S2 20, S3 7 with Kills 108,618; attacker (right) S2 20, S3 20 with Kills 227,797.

The two texts:
- S2 Rock Storm: "Aisling's Marksmen deal 30%/60%/90%/120%/150% extra damage every 3 turns while exhausted enemies are forced to reduce their damage by 6%/12%/18%/24%/30% for 1 turn".
- S3 Forest Fury: "granting Marksman attacks 8%/16%/24%/32%/40% extra damage against all enemy troops every 3 turns".

S2 never has a Kills value: a kill dash in all 50 SvS rows and in every lab report. Its extra damage is credited to the normal hit and lifts S3 by 1.30 (MEASURED). Its second half, the enemy damage cut, is not a Marksman packet at all. S3 has its own Kills row.

Readings:
| Reading | What it says | What the other counters say | Status |
|---|---|---|---|
| A | S3 counts only while the side's Marksmen attack (own packet); S2 runs on the turn clock | Crystal Gunpowder (Marksman, 30 percent, own Kills row) on the 8 dated sides: 58 against 60.0 expected if it stops with S3 (z -0.31), 125.1 if it runs the whole battle (z -7.17) | SUPPORTED |
| B | S3 counts every third Marksman attack event while S2 is turn-cadenced | the same as A unless Volley second strikes count as attacks; S3 = S2 exactly on winning sides with 9 to 11 Volleys (B00023, B00025, B00026 attackers) | volley-counting form REJECTED, otherwise the same as A |
| C | S3 is tied to the captain's own Marksmen only | the side's Gunpowder would keep counting through other members' Marksmen; it stops with S3 | REJECTED |
| D | OCR or ingestion error | screenshot read directly | REJECTED |
| E | S3 stops when its burst would kill nothing (a variant of A) | not separable from A with these reports | OPEN |

What one turn-cadenced skill and one attack-tied skill imply:
- S3's count dates the side's last Marksman attack to turns 3k to 3k + 2.
- S2 keeps firing on a side with no Marksmen, so its enemy damage cut (minus 30 percent for 1 turn) may still hit the enemy every third turn after the Marksmen are gone. Whether it does is OPEN.
- The previous analysis argued that both texts are Marksman-worded, so the drop cannot just be "her Marksmen died". The counters say it is: Gunpowder stops at the same turn.

2b. Ursar S3 (text: "Lancers deal 20%/40%/60%/80%/100% extra damage every 2 attacks")
- S3 is below S2 on 13 of 14 Ursar sides. It equals S2 only on B00015's winning garrison (S2 6, S3 6), whose Lancers kept 100 percent (40,531 of 40,531 visible).
- Crystal Lance (Lancer, 15 percent, own Kills row) agrees. On the 11 Ursar-dated sides with a read Crystal Lance row it shows 15, against 15.2 expected over the S3-dated Lancer lives (z -0.06) and 29.4 over the whole battles (z -2.88).
- SUPPORTED: Ursar S3 dates the side's last Lancer attack to Lancer attack 2k to 2k + 1.

2c. Hank S2 (text: "For every 5 attacks Hank's Infantry perform")
A strike counter, tied by the row 22 wording (ADOPTED). Infantry attacks of at least:
- 10 in a 14-turn battle (B00002)
- 10 of 10-11 (B00004, B00020)
- 15 of 16-17 (B00008)
- 20 of 21-23 (B00021)
- 10 of 15 (B00019)
- 5 of 9-11 (B00010, B00018)

Table 2. Dated class stops (turn ranges; "to end" = equal to the turn clock)
| Battle | Side | Result | Formation Inf-Lan-MM | Ursar S3 | Lancers last attack low | Lancers last attack high | Aisling S3 | Marksmen last attack low | Marksmen last attack high | Hank S2 | Infantry attacks at least |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | attacker | lost | 49-10-42 | 3 | 6 | 7 | n/a | n/a | n/a | 2 | 10 |
| B00002 | defender | won | 64-0-36 | n/a | n/a | n/a | 4 | to end | to end | n/a | n/a |
| B00003 | attacker | lost | 50-13-37 | 4 | 8 | 9 | n/a | n/a | n/a | n/a | n/a |
| B00004 | attacker | lost | 49-10-41 | 3 | 6 | 7 | n/a | n/a | n/a | 2 | 10 |
| B00005 | attacker | lost | 50-10-40 | 3 | 6 | 7 | n/a | n/a | n/a | n/a | n/a |
| B00006 | attacker | lost | 50-10-40 | 4 | 8 | 9 | n/a | n/a | n/a | n/a | n/a |
| B00007 | attacker | lost | 50-10-40 | 3 | 6 | 7 | n/a | n/a | n/a | n/a | n/a |
| B00008 | attacker | lost | 50-10-40 | 3 | 6 | 7 | n/a | n/a | n/a | 3 | 15 |
| B00009 | attacker | won | 50-10-40 | 6 | 12 | 13 | n/a | n/a | n/a | n/a | n/a |
| B00009 | defender | lost | 54-4-42 | n/a | n/a | n/a | 10 | 30 | 32 | n/a | n/a |
| B00010 | attacker | lost | 50-10-40 | 1 | 2 | 3 | n/a | n/a | n/a | 1 | 5 |
| B00011 | attacker | lost | 45-14-41 | 9 | 18 | 19 | n/a | n/a | n/a | n/a | n/a |
| B00012 | attacker | lost | 58-3-39 | n/a | n/a | n/a | 4 | 12 | 14 | n/a | n/a |
| B00014 | defender | lost | 52-12-35 | n/a | n/a | n/a | 13 | 39 | 41 | n/a | n/a |
| B00015 | attacker | lost | 50-13-36 | 3 | 6 | 7 | n/a | n/a | n/a | n/a | n/a |
| B00015 | defender | won | 45-20-35 | 6 | to end | to end | n/a | n/a | n/a | n/a | n/a |
| B00016 | defender | lost | 69-18-14 | 9 | 18 | 19 | n/a | n/a | n/a | n/a | n/a |
| B00018 | attacker | lost | 50-10-40 | n/a | n/a | n/a | n/a | n/a | n/a | 1 | 5 |
| B00019 | attacker | lost | 50-11-39 | n/a | n/a | n/a | n/a | n/a | n/a | 2 | 10 |
| B00020 | attacker | lost | 50-11-39 | 4 | 8 | 9 | n/a | n/a | n/a | 2 | 10 |
| B00021 | attacker | lost | 50-10-40 | n/a | n/a | n/a | n/a | n/a | n/a | 4 | 20 |
| B00022 | defender | lost | 64-10-27 | n/a | n/a | n/a | 6 | 18 | 20 | n/a | n/a |
| B00023 | defender | lost | 71-7-23 | n/a | n/a | n/a | 7 | 21 | 23 | n/a | n/a |
| B00024 | defender | lost | 55-9-36 | n/a | n/a | n/a | 9 | 27 | 29 | n/a | n/a |
| B00025 | defender | lost | 77-4-19 | n/a | n/a | n/a | 6 | 18 | 20 | n/a | n/a |
| B00026 | defender | lost | 73-3-24 | n/a | n/a | n/a | 9 | 27 | 29 | n/a | n/a |

Note 1: all other winning Aisling sides have S3 = S2 (Marksmen to the end): B00003-B00008, B00010, B00011, B00012, B00014, B00018-B00021 defenders or winners, and B00022-B00026 attackers.
Note 2: the B00011 formation uses B00017's composition panel (45-14-41). B00011's participant-scaled 62-8-31 is the weaker reading of the same battle.

3. Chance procs and the anomalies

Table 3. Chance and member counters per side (B00013 and B00017 omitted as duplicates)
| Battle | Side | Result | Turns | Crystal Gunpowder | Volley | Viveca S2 | Ambusher | Crystal Lance | Incandescent Field | Crystal Shield |
|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | attacker | lost | 14 | 6 | 1 | 5 | 3 | 1 | 0 | 13 |
| B00002 | defender | won | 14 | 6 | 1 | n/a | 0 | 0 | 0 | 19 |
| B00003 | attacker | lost | 16.5 | 4 | 1 | 4 | 0 | 3 | 0 | 26 |
| B00003 | defender | won | 16.5 | 8 | 3 | n/a | 1 | 3 | 1 | 24 |
| B00004 | attacker | lost | 10.5 | 3 | 1 | 1 | 0 | 0 | 1 | 15 |
| B00004 | defender | won | 10.5 | 3 | 3 | n/a | 2 | 1 | 0 | 8 |
| B00005 | attacker | lost | 16.5 | 4 | 2 | 3 | 2 | 1 | 0 | 21 |
| B00005 | defender | won | 16.5 | 2 | 2 | n/a | 4 | 3 | 1 | 22 |
| B00006 | attacker | lost | 21 | 8 | 1 | 4 | 6 | 1 | 0 | 23 |
| B00006 | defender | won | 21 | 6 | 2 | n/a | 4 | 0 | 0 | 25 |
| B00007 | attacker | lost | 15 | 7 | 1 | 4 | 1 | 0 | 0 | 22 |
| B00007 | defender | won | 15 | 7 | 1 | n/a | 2 | 0 | 1 | 18 |
| B00008 | attacker | lost | 16.5 | 5 | 1 | 6 | 1 | 3 | 0 | 20 |
| B00008 | defender | won | 16.5 | 7 | 3 | n/a | unread | unread | 0 | 30 |
| B00009 | attacker | won | 68 | 18 | 9 | 16 | 13 | unread | unread | 44 |
| B00009 | defender | lost | 68 | 7 | 2 | n/a | 10 | unread | unread | 65 |
| B00010 | attacker | lost | 9 | 3 | 1 | 2 | 1 | unread | 0 | 10 |
| B00010 | defender | won | 9 | 2 | 2 | n/a | 1 | unread | 0 | 9 |
| B00011 | attacker | lost | 22.5 | 9 | 1 | 3 | 4 | 1 | 2 | 28 |
| B00011 | defender | won | 22.5 | 8 | 0 | n/a | 8 | 4 | 0 | 41 |
| B00012 | attacker | lost | 19 | 4 | 2 | n/a | 5 | 2 | 0 | 33 |
| B00012 | defender | won | 19 | 6 | 1 | n/a | 4 | 4 | 0 | 20 |
| B00014 | attacker | won | 46 | 16 | 3 | n/a | 6 | 1 | 0 | 47 |
| B00014 | defender | lost | 46 | 13 | 4 | n/a | 12 | 6 | 0 | 39 |
| B00015 | attacker | lost | 12.5 | 3 | 1 | 0 | 2 | 1 | 1 | 17 |
| B00015 | defender | won | 12.5 | 3 | 1 | 5 | 2 | 3 | 0 | 12 |
| B00016 | attacker | won | 40.5 | 13 | 5 | 8 | 5 | 9 | 0 | 25 |
| B00016 | defender | lost | 40.5 | 1 | 8 | 0 | 6 | 2 | 0 | 64 |
| B00018 | attacker | lost | 10 | 6 | 2 | 2 | 3 | unread | 0 | 10 |
| B00018 | defender | won | 10 | 2 | 3 | n/a | unread | unread | 0 | 14 |
| B00019 | attacker | lost | 15 | 3 | 3 | 1 | 2 | 2 | 0 | 17 |
| B00019 | defender | won | 15 | 2 | 2 | n/a | unread | unread | 0 | 9 |
| B00020 | attacker | lost | 10.5 | 3 | 0 | 1 | 2 | 2 | 2 | 12 |
| B00020 | defender | won | 10.5 | 6 | 0 | n/a | 2 | 1 | unread | 14 |
| B00021 | attacker | lost | 22 | 7 | 2 | 3 | 4 | 1 | 0 | 22 |
| B00021 | defender | won | 22 | 5 | 2 | n/a | unread | unread | 0 | 32 |
| B00022 | attacker | won | 43 | 15 | 8 | n/a | 9 | 9 | 0 | 30 |
| B00022 | defender | lost | 43 | 3 | 1 | n/a | 9 | 1 | 0 | 58 |
| B00023 | attacker | won | 61 | 12 | 11 | n/a | 5 | 0 | 0 | 35 |
| B00023 | defender | lost | 61 | 7 | 9 | n/a | 18 | 3 | 1 | 80 |
| B00024 | attacker | won | 49 | 17 | 3 | n/a | 6 | 1 | 0 | 45 |
| B00024 | defender | lost | 49 | 8 | 9 | n/a | 4 | 1 | 0 | 61 |
| B00025 | attacker | won | 61 | 17 | 9 | n/a | 13 | 4 | 0 | 42 |
| B00025 | defender | lost | 61 | 7 | 3 | n/a | 9 | 2 | 0 | 63 |
| B00026 | attacker | won | 70 | 13 | 11 | n/a | 10 | 2 | 0 | 47 |
| B00026 | defender | lost | 70 | 9 | 10 | n/a | 9 | 2 | 0 | 77 |

Note: B00011 defender Volley is recorded null in the CSV. The screenshot shows no Volley row on that side, so 0 (see the anomaly list).

Table 5. Do the counters stop with their class? (pooled; the turn ranges are those of Table 2)
| Counter | Sides | Count | Expected if it stops with the class | z | Expected if it runs the whole battle | z |
|---|---|---|---|---|---|---|
| Crystal Gunpowder, Aisling-dated losing sides | 8 | 58 | 60.0 | -0.31 | 125.1 | -7.17 |
| Volley, same sides | 8 | 40 | 20.0 | 4.71 | 41.7 | -0.28 |
| Crystal Lance, Ursar-dated sides with a read row | 11 | 15 | 15.2 | -0.06 | 29.4 | -2.88 |
| Ambusher, Ursar-dated sides | 13 | 41 | 23.3 | 4.10 | 54.6 | -2.06 |

Per battle turn, all distinct sides with the class:
- Gunpowder: 0.290 on winners, 0.194 on losers.
- Crystal Lance: 0.087 on winners, 0.060 on losers.
- Volley: 0.131 on winners, 0.099 on losers.
- Ambusher: 0.165 on winners, 0.169 on losers.

Findings:
- SUPPORTED: rows with their own Kills value (Aisling S3, Ursar S3, Viveca S2, Crystal Gunpowder, Crystal Lance) stop when the class stops.
- Volley and Ambusher, which have no Kills value, do NOT stop. They keep the battle-length rate on sides whose class was gone:
  - B00009 attacker: Ambusher 13 when Ursar S3 and 0 percent Lancer survivors put the last Lancer attack at 12-13. Probability below 1e-9 if it stops with the Lancers.
  - B00023, B00024, B00026 defenders: Volley 9, 9, 10 when Gunpowder and S3 put the last Marksman attack at 21-29. Probabilities 1.5e-4, 1.2e-3, 2.4e-4 if Volley stops; 0.15, 0.05, 0.16 if it runs the whole battle.
  - B00016 defender: Volley 8 beside Gunpowder 1 and Viveca S2 0 (screenshot S0008 read directly).
- Reading: a chance row without its own packet keeps rolling for the class slot after the class is gone, the analogue of row 22's untied side. SUPPORTED by the pool, OPEN for a lab test.
- Secondary, OPEN: Volley's 0.131 per turn on winners is above 0.10 (z 2.67). It could also roll on burst attack events.

Crystal Shield ceiling (OPEN)
- One 37.5 percent roll per enemy class attack on the side's Infantry, plus enemy Volleys and bursts, sets a maximum.
- 20 of 46 sides are above the expected maximum. Four are beyond it at p below 0.02:
  - B00011 defender: 41 against at most 26.8 (p 0.0006)
  - B00016 defender: 64 against at most 50.4 (p 0.0097)
  - B00008 defender: 30 against at most 21.2 (p 0.010)
  - B00012 attacker: 33 against at most 24.0 (p 0.015)
- Rates run from 0.47 to 1.82 per turn. In the lab (one attacking class) the row ran 0.35-0.41 per turn, which fits one roll per enemy attack there.
- At army scale the Shield rolls on more events than the enemy's class attacks. Rule OPEN, so the Shield is not used to date anything here.

Incandescent Field (Lancer, 15 percent when attacked)
- 6 triggers over the 116.5 Lancer turns of the Ursar-dated sides (4 to 6 with B00009 and B00010 left out, both unread).
- The enemy bursts in those windows number about 36 (Aisling S3 every 3 turns, Viveca S2 pro rata), so about 5.4 triggers are expected if a Lancer group is struck once per enemy burst and by nothing else.
- If normal hits spread over the classes (3 a turn), about 58 are expected.
- The Lancers that died early were hit by few, large events, the enemy bursts, not by steady normal hits. Normal hits stayed on the front: SUPPORTED. Strict front-first absorption for normal hits on Lancers is not contradicted.

4. T12 member counters
Indomitable Wall, Meridian Phalanx and Starfire count ACTIVE MEMBERS: at most 8 and a level sum of at most 24 in every one of the 50 side rows (OBSERVED, as GAME_RULES 6e).
- Starfire's every-5-turns ramp is invisible in the counter: 8 in a 14-turn battle (B00002 defender), 7 in 68 turns (B00009 attacker).
- Meridian Phalanx is absent on garrisons with no Lancers (B00002, B00018, B00019, B00021 defenders).
- The chance rows are not member counts: Crystal Shield 8 to 80, Ambusher 0 to 18, Volley 0 to 11.

Table 4. Member counts and level sums
| Battle | Att IW members | Att IW level | Att MP members | Att MP level | Att SF members | Att SF level | Def IW members | Def IW level | Def MP members | Def MP level | Def SF members | Def SF level |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | 4 | 7 | 2 | 4 | 5 | 12 | 8 | 24 | 0 | n/a | 8 | 24 |
| B00003 | 3 | 8 | 1 | 3 | 1 | 3 | 8 | 24 | 7 | 21 | 8 | 23 |
| B00004 | 4 | 12 | 3 | 7 | 4 | 10 | 3 | 9 | 3 | 8 | 6 | 14 |
| B00005 | 3 | 6 | 1 | 3 | 4 | 6 | 8 | 24 | 7 | 21 | 8 | 24 |
| B00006 | 5 | 12 | 1 | 3 | 2 | 4 | 8 | 24 | 7 | 21 | 8 | 24 |
| B00007 | 4 | 9 | 2 | 4 | 2 | 4 | 8 | 24 | 3 | 9 | 8 | 23 |
| B00008 | 3 | 8 | 1 | 3 | 1 | 3 | 8 | 24 | unread | unread | 7 | 21 |
| B00009 | 8 | 23 | 7 | 21 | 7 | 20 | 8 | 24 | 5 | 9 | 7 | 21 |
| B00010 | 2 | 6 | 1 | 3 | 6 | 16 | 8 | 24 | 1 | 3 | 8 | 24 |
| B00011 | 4 | 6 | 1 | 3 | 5 | 9 | 8 | 24 | 8 | 24 | 8 | 21 |
| B00012 | 3 | 9 | 3 | 6 | 3 | 9 | 7 | 21 | 6 | 17 | 7 | 20 |
| B00014 | 7 | unread | 6 | unread | 6 | unread | 8 | unread | 8 | unread | 8 | unread |
| B00015 | 2 | 4 | 1 | 3 | 2 | 4 | 8 | 24 | 8 | 24 | 8 | 24 |
| B00016 | 3 | 7 | 2 | 5 | 4 | 8 | 8 | 24 | 8 | 24 | 2 | 5 |
| B00018 | 3 | 9 | 3 | 9 | 4 | 9 | 8 | 24 | unread | unread | 8 | 24 |
| B00019 | 3 | 7 | 2 | 6 | 5 | 9 | 8 | 24 | unread | unread | 8 | 24 |
| B00020 | 3 | unread | 3 | unread | 3 | unread | 8 | unread | 2 | unread | 8 | unread |
| B00021 | 1 | unread | 1 | unread | 3 | unread | 8 | unread | unread | unread | 8 | unread |
| B00022 | 7 | unread | 4 | unread | 5 | unread | 8 | unread | 7 | unread | 8 | unread |
| B00023 | 8 | unread | 7 | unread | 7 | unread | 8 | unread | 8 | unread | 8 | unread |
| B00024 | 8 | unread | 7 | unread | 7 | unread | 8 | unread | 6 | unread | 7 | unread |
| B00025 | 8 | unread | 6 | unread | 6 | unread | 8 | unread | 4 | unread | 8 | unread |
| B00026 | 8 | unread | 7 | unread | 8 | unread | 8 | unread | 5 | unread | 7 | unread |

5. Death order on the losing sides: the back line dies first
On every losing side the counters can date, a back class stopped first and the Infantry fought on (OBSERVED order, from the tie reading SUPPORTED in section 2).
- The 191 Ursar rallies against KRS garrisons (B00002-B00008, B00010, B00020): the Lancers' last attack came at turn 2 to 9. Where Hank leads, the Infantry still attacked at turn 10, 15 or 20. Across the 14 losing Viveca rallies the Marksmen fired at whole-battle rates: Viveca S2 39 against 42.3 and Gunpowder 71 against 63.5 over 211.5 battle turns. So their Marksmen and Infantry went down at the end, and the Lancers first.
- The losing Aisling sides: Marksmen last attacked at turn 12-14 (B00012 rally, 19-turn battle), 30-32 (B00009 KRS garrison, 68), 39-41 (B00014, 46) and 18-29 (Marty's garrison B00022-B00026, 43-71). Their Lancers were gone early as well: Marty's garrison shows Crystal Lance 1, 3, 1, 2, 2 in 43-70 turns, against 6.5-10.5 expected for Lancers alive all battle (probability 0.001-0.02 each). So the class that carried Marty's garrison through its last 20-40 turns was the Infantry.
- B00016 (choppie's garrison, 69-18-14): the Marksmen were gone almost at once (Viveca S2 0 in 40-41 turns; Gunpowder 1 with 2,306 kills; Starfire 2 members). The Lancers last attacked at 18-19 (Ursar S3 9, Crystal Lance 2), and the Infantry fought to the end. The Lancers made 89 percent of the visible kills.
- Strict Infantry-first absorption (GAME_RULES section 4) has the Infantry die FIRST on a losing side. The contradiction is SUPPORTED.

Can the enemy's credited bursts account for it?

Table 10. Share of the enemy's credited burst casualties the dead class would have needed
| Battle | Side | Class | Class count | Class share of side pct | Last attack turn at most | Enemy burst | Firings by then | Casualties per firing | Casualties by then | Share needed pct |
|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | attacker | Lancer | 158017 | 10 | 7 | Aisling S3 | 2 | 171444 | 342887 | 46 |
| B00003 | attacker | Lancer | 204028 | 13 | 9 | Aisling S3 | 3 | 165372 | 496116 | 41 |
| B00004 | attacker | Lancer | 175231 | 10 | 7 | Aisling S3 | 2 | 230418 | 460836 | 38 |
| B00005 | attacker | Lancer | 168150 | 10 | 7 | Aisling S3 | 2 | 164918 | 329835 | 51 |
| B00006 | attacker | Lancer | 180908 | 10 | 9 | Aisling S3 | 3 | 141097 | 423290 | 43 |
| B00007 | attacker | Lancer | 161127 | 10 | 7 | Aisling S3 | 2 | 175321 | 350641 | 46 |
| B00008 | attacker | Lancer | 177979 | 10 | 7 | Aisling S3 | 2 | 167498 | 334995 | 53 |
| B00009 | attacker | Lancer | 177927 | 10 | 13 | Aisling S3 | 4 | 88499 | 353997 | 50 |
| B00010 | attacker | Lancer | 161179 | 10 | 3 | Aisling S3 | 1 | 216985 | 216985 | 74 |
| B00011 | attacker | Lancer | 245339 | 14 | 19 | Aisling S3 | 6 | 119647 | 717884 | 34 |
| B00020 | attacker | Lancer | 198991 | 11 | 9 | Aisling S3 | 3 | 240099 | 720297 | 28 |
| B00012 | attacker | Marksman | 674738 | 39 | 14 | Aisling S3 | 4 | 128789 | 515156 | 131 |
| B00014 | defender | Marksman | 627821 | 35 | 41 | Aisling S3 | 13 | 61473 | 799148 | 79 |
| B00022 | defender | Marksman | 403249 | 27 | 20 | Aisling S3 | 6 | 37845 | 227071 | 178 |
| B00023 | defender | Marksman | 417108 | 23 | 23 | Aisling S3 | 7 | 32542 | 227797 | 183 |
| B00024 | defender | Marksman | 642022 | 36 | 29 | Aisling S3 | 9 | 56249 | 506239 | 127 |
| B00025 | defender | Marksman | 348075 | 19 | 20 | Aisling S3 | 6 | 26137 | 156824 | 222 |
| B00026 | defender | Marksman | 442959 | 24 | 29 | Aisling S3 | 9 | 26617 | 239557 | 185 |

Note 1: casualties per firing = the enemy's S3 Kills / firings / 0.35, averaged over the battle. Early firings may be somewhat larger; the KRS rallies kept 66-77 percent of their Marksmen, so not by much.
Note 2: class counts for B00002-B00013 are ASSUMED (bar order or participant scaling); B00011 uses B00017's composition panel.

Readings:
- A proportional spread of the credited burst is REJECTED: a 10 percent class would take 10 percent.
- Even if every credited burst casualty had been a Marksman, Marty's bursts before the Marksmen stopped cover 0.45-0.79 of his Marksmen. Damage beyond the credited S3 Kills reached the back line while the Infantry stood (SUPPORTED).
- Normal hits did not do it, at least not on the Lancers: Incandescent Field shows about one hit per enemy burst.
- The reading that fits both: on a burst turn the whole Marksman attack, already lifted by Aisling S2's extra damage (both fire on the same turns), strikes every enemy class, and only the S3 extra is credited to the S3 Kills row. "Against all enemy troops" read literally. SUPPORTED for the Lancers by the Incandescent Field count and the death speed. OPEN for the Marksmen, since no Marksman received-hit counter exists.
- Viveca S2 ("Attacks have a 20% chance to deal 100% extra damage to all enemy troops") is the same wording family. It wiped the KRS garrisons' thin Lancers in B00003, B00006 and B00007 with 4 firings each.

6. Winners: per-class survivors (visible participant rows) against the enemy's bursts

Table 6
| Battle | Winner | Lancer share pct | Lancer survivors pct | Infantry survivors pct | Marksman survivors pct | Class wiped | Enemy Aisling S3 | Enemy Viveca S2 | Enemy Ambusher | Enemy Lancer share pct |
|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | defender | 0.0 | not visible | 62 | 47 | none | n/a | 5 | 3 | 9.8 |
| B00003 | defender | 6.0 | 0 | 84 | 78 | Lancer | n/a | 4 | 0 | 12.7 |
| B00004 | defender | 12.9 | not visible | not visible | 85 | none | n/a | 1 | 0 | 9.8 |
| B00005 | defender | 8.8 | 55 | 76 | 85 | none | n/a | 3 | 2 | 10.0 |
| B00006 | defender | 6.3 | 0 | 48 | 54 | Lancer | n/a | 4 | 6 | 10.0 |
| B00007 | defender | 0.5 | 0 | 77 | 60 | Lancer | n/a | 4 | 1 | 10.0 |
| B00008 | defender | 0.0 | not visible | 0 | 28 | Infantry | n/a | 6 | 1 | 10.0 |
| B00009 | attacker | 10.0 | 0 | 8 | 12 | Lancer | 10 | n/a | 10 | 3.8 |
| B00010 | defender | 0.0 | not visible | 86 | 92 | none | n/a | 2 | 1 | 10.0 |
| B00011 | defender | 7.4 | 0 | 66 | 33 | Lancer | n/a | 3 | 4 | 7.7 |
| B00012 | defender | 18.0 | 46 | 76 | 82 | none | 4 | n/a | 5 | 3.1 |
| B00014 | attacker | 6.8 | 0 | 28 | 32 | Lancer | 13 | n/a | 12 | 12.5 |
| B00015 | defender | 20.0 | 100 | 77 | 87 | none | n/a | 0 | 2 | 13.4 |
| B00016 | attacker | 7.2 | 100 | 71 | 68 | none | n/a | 0 | 6 | 17.6 |
| B00018 | defender | 0.0 | not visible | 82 | 91 | none | n/a | 2 | 3 | 10.0 |
| B00019 | defender | 0.0 | not visible | 70 | 95 | none | n/a | 1 | 2 | 10.7 |
| B00020 | defender | 5.1 | not visible | 53 | 76 | none | n/a | 1 | 2 | 11.4 |
| B00021 | defender | 0.0 | not visible | 65 | 50 | none | n/a | 3 | 4 | 10.0 |
| B00022 | attacker | 12.0 | 19 | 60 | 67 | none | 6 | n/a | 9 | 9.5 |
| B00023 | attacker | 6.7 | 0 | 52 | 77 | Lancer | 7 | n/a | 18 | 6.8 |
| B00024 | attacker | 2.3 | 0 | 41 | 66 | Lancer | 9 | n/a | 4 | 9.1 |
| B00025 | attacker | 7.0 | 0 | 58 | 68 | Lancer | 6 | n/a | 9 | 4.3 |
| B00026 | attacker | 4.7 | 0 | 48 | 70 | Lancer | 9 | n/a | 9 | 3.2 |

Reading (OBSERVED):
- On the 15 winning sides with visible Lancers, the Lancers were the class wiped on 10. All 10 faced 3 to 13 all-enemy bursts.
- The two winners that kept 100 percent of their Lancers faced 0 bursts (B00015, B00016: the enemy's Viveca S2 shows 0).
- The other three kept 19-55 percent. They had larger Lancer groups (8.8-18 percent) or faced fewer bursts (3-6).
- The enemy's Ambusher strikes the Marksmen, not the Lancers, and shows no pattern against the Lancer outcome.
- Infantry was wiped on one winning side only, B00008's KRS garrison: the normal front-first outcome.
- The previous analysis's summary "seven winning rallies facing an Aisling" is the KRS / choppie rally set B00009, B00014, B00022-B00026. The counters now add the timing.

7. Kills credited per skill and per class

Table 7
| Battle | Side | Result | Side kills | Captain skill kills | Captain skill pct | Gunpowder kills | Crystal Lance kills | Troop proc pct | Skills and procs pct | Marksman share of visible kills pct | Infantry share pct | Lancer share pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | attacker | lost | 224831 | 109574 | 48.7 | 24262 | 3782 | 12.5 | 61.2 | 85 | 6 | 9 |
| B00002 | defender | won | 562697 | 240021 | 42.7 | 88079 | 0 | 15.7 | 58.3 | 88 | 12 | 0 |
| B00003 | attacker | lost | 145066 | 86322 | 59.5 | 5551 | 1488 | 4.9 | 64.4 | 86 | 5 | 9 |
| B00003 | defender | won | 563962 | 289401 | 51.3 | 56116 | 1563 | 10.2 | 61.5 | 87 | 13 | 0 |
| B00004 | attacker | lost | 207810 | 77709 | 37.4 | 14326 | 0 | 6.9 | 44.3 | 83 | 9 | 8 |
| B00004 | defender | won | 622946 | 241939 | 38.8 | 46611 | 4293 | 8.2 | 47.0 | 100 | 0 | 0 |
| B00005 | attacker | lost | 144462 | 65027 | 45.0 | 10176 | 1204 | 7.9 | 52.9 | 85 | 8 | 7 |
| B00005 | defender | won | 588538 | 288606 | 49.0 | 13816 | 4342 | 3.1 | 52.1 | 90 | 7 | 3 |
| B00006 | attacker | lost | 259681 | 105386 | 40.6 | 23517 | 7866 | 12.1 | 52.7 | 75 | 7 | 17 |
| B00006 | defender | won | 633200 | 345687 | 54.6 | 42485 | 0 | 6.7 | 61.3 | 93 | 6 | 1 |
| B00007 | attacker | lost | 183694 | 100230 | 54.6 | 20065 | 0 | 10.9 | 65.5 | 90 | 6 | 5 |
| B00007 | defender | won | 563960 | 306811 | 54.4 | 59087 | 0 | 10.5 | 64.9 | 93 | 6 | 0 |
| B00008 | attacker | lost | 278780 | 161829 | 58.0 | 16424 | 3201 | 7.0 | 65.1 | 89 | 6 | 4 |
| B00008 | defender | won | 622947 | 293121 | 47.1 | 52099 | 0 | 8.4 | 55.4 | 92 | 8 | 0 |
| B00009 | attacker | won | 649425 | 327517 | 50.4 | 45212 | unread | 7.0 | 57.4 | 90 | 5 | 5 |
| B00009 | defender | lost | 568608 | 309747 | 54.5 | 31924 | unread | 5.6 | 60.1 | 90 | 10 | 0 |
| B00010 | attacker | lost | 95797 | 47751 | 49.8 | 7071 | unread | 7.4 | 57.2 | 88 | 7 | 4 |
| B00010 | defender | won | 564152 | 227834 | 40.4 | 25482 | unread | 4.5 | 44.9 | 91 | 9 | 0 |
| B00011 | attacker | lost | 254558 | 115850 | 45.5 | 19379 | 11860 | 12.3 | 57.8 | 71 | 8 | 21 |
| B00011 | defender | won | 605504 | 293136 | 48.4 | 59211 | 5464 | 10.7 | 59.1 | 88 | 4 | 7 |
| B00012 | attacker | lost | 161034 | 94520 | 58.7 | 9600 | 937 | 6.5 | 65.2 | 90 | 8 | 2 |
| B00012 | defender | won | 600319 | 270457 | 45.1 | 39189 | 5904 | 7.5 | 52.6 | 77 | 5 | 18 |
| B00014 | attacker | won | 622766 | 322733 | 51.8 | 59205 | 3140 | 10.0 | 61.8 | 95 | 5 | 0 |
| B00014 | defender | lost | 470838 | 205831 | 43.7 | 42649 | 7437 | 10.6 | 54.4 | 88 | 7 | 5 |
| B00015 | attacker | lost | 91119 | 11558 | 12.7 | 6956 | 5177 | 13.3 | 26.0 | 56 | 13 | 31 |
| B00015 | defender | won | 605502 | 329618 | 54.4 | 24850 | 13798 | 6.4 | 60.8 | 87 | 4 | 9 |
| B00016 | attacker | won | 534311 | 193925 | 36.3 | 47453 | 5596 | 9.9 | 46.2 | 89 | 7 | 4 |
| B00016 | defender | lost | 154658 | 24303 | 15.7 | 2306 | 17520 | 12.8 | 28.5 | 5 | 6 | 89 |
| B00018 | attacker | lost | 77425 | 23177 | 29.9 | 13229 | unread | 17.1 | 47.0 | 89 | 7 | 3 |
| B00018 | defender | won | 514714 | 249604 | 48.5 | 20247 | unread | 3.9 | 52.4 | 92 | 8 | 0 |
| B00019 | attacker | lost | 83732 | 11476 | 13.7 | 5706 | 1442 | 8.5 | 22.2 | 82 | 11 | 6 |
| B00019 | defender | won | 558848 | 276428 | 49.5 | 21375 | unread | 3.8 | 53.3 | 93 | 7 | 0 |
| B00020 | attacker | lost | 188658 | 54851 | 29.1 | 16816 | 13022 | 15.8 | 44.9 | 69 | 7 | 24 |
| B00020 | defender | won | 609966 | 252104 | 41.3 | 68018 | 1369 | 11.4 | 52.7 | 94 | 6 | 0 |
| B00021 | attacker | lost | 115654 | 41003 | 35.5 | 11104 | 305 | 9.9 | 45.3 | 83 | 9 | 8 |
| B00021 | defender | won | 554696 | 297979 | 53.7 | 35236 | unread | 6.4 | 60.1 | 85 | 15 | 0 |
| B00022 | attacker | won | 524549 | 185441 | 35.4 | 48858 | 9862 | 11.2 | 46.5 | 86 | 5 | 9 |
| B00022 | defender | lost | 276032 | 141078 | 51.1 | 9778 | 603 | 3.8 | 54.9 | 72 | 24 | 4 |
| B00023 | attacker | won | 647343 | 227797 | 35.2 | 47378 | 0 | 7.3 | 42.5 | 91 | 7 | 2 |
| B00023 | defender | lost | 269634 | 108618 | 40.3 | 22781 | 1372 | 9.0 | 49.2 | 57 | 41 | 2 |
| B00024 | attacker | won | 632956 | 314993 | 49.8 | 65357 | 224 | 10.4 | 60.1 | 96 | 4 | 0 |
| B00024 | defender | lost | 320141 | 122938 | 38.4 | 25414 | 477 | 8.1 | 46.5 | 81 | 19 | 0 |
| B00025 | attacker | won | 647341 | 182961 | 28.3 | 72781 | 6690 | 12.3 | 40.5 | 88 | 7 | 5 |
| B00025 | defender | lost | 275208 | 113656 | 41.3 | 16309 | 6519 | 8.3 | 49.6 | 4 | 93 | 3 |
| B00026 | attacker | won | 647339 | 214270 | 33.1 | 42376 | 566 | 6.6 | 39.7 | 92 | 6 | 2 |
| B00026 | defender | lost | 293001 | 120798 | 41.2 | 18695 | 599 | 6.6 | 47.8 | 44 | 49 | 7 |

Note: "unread" Crystal Lance kills are counted as 0 in the percentages of those rows.

Per skill (OBSERVED):
- Aisling S3: 28.3-58.7 percent of a side's kills on every Aisling side; 9,148-84,035 kills per firing, falling with battle length.
- Viveca S2: 13.7-57.2 percent; 11,476-72,028 kills per firing. B00004: one firing gave 72,028 kills, 35 percent of the rally's kills (screenshot S0010 read directly; large, not odd at this scale).
- Ursar S3: 1.0-15.7 percent; 715-3,964 kills per firing.
- Troop procs (Gunpowder and Crystal Lance): 3.1-17.1 percent.
- Skills and procs together: 22.2-65.5 percent.

Marksmen made 69-100 percent of the visible kills on every side except:
- sides whose Marksmen stopped early: B00016 defender (Lancers 89 percent) and Marty's garrison (Infantry 19-93 percent; confounded by its Infantry-heavy members);
- B00015 attacker (Lancers 31 percent).

8. Data and OCR anomalies (none of them changes a conclusion above)
1. B00017 attacker Meridian Phalanx is recorded as 2. The screenshot (B00017 S0007, identical to B00011 S0007) shows Meridian Phalanx 1 (with the popup mark); the 2 belongs to the Incandescent Field row above it. B00011 records 1.
2. B00011 and B00017 attacker Starfire: same count 5, levels 9 and 5. The level sits in the popup, which is not in the crops. Unresolved.
3. B00011 and B00017 defender Volley is null. The screenshot has no Volley row on that side, so 0 triggers.
4. SIDE_TOTALS name field reads "Starfire" for both sides of B00008-B00013: a skill name in the player column.
5. B00016 defender participant rows show losses filled and injured 0 (Kanroji: losses 27,554, injured 0, lightly 51,169), while the side total has injured 409,380. Likely a column shift.
6. B00009 = B00013 have different visible participant sets (3 against 2 attacker rows).
7. Unread rows:
   - B00008 defender: Ambusher, Crystal Lance, Meridian Phalanx.
   - B00009 / B00013: Crystal Lance and Incandescent Field, both sides.
   - B00010: Crystal Lance.
   - B00018, B00019, B00021 defenders: Lancer rows (these garrisons field no Lancers).
8. Class counts for B00002-B00013 are ASSUMED (bar order or participant scaling). B00011's participant scaling (62-8-31) disagrees with B00017's composition panel (45-14-41) for the same battle.

9. What the counters mean for the impossible battles
- Lab engine (no fudge). Its impossible or near-impossible list is all rally wins: 0 of 50 in B00013, B00014, B00023, B00024, B00025; 1 of 50 in B00009, B00016, B00022, B00026. In every one, the counters show the garrison's main killers stopping mid-battle while its Infantry fought on:
  - Marksmen at turn 30-32 of 68 (B00009), 39-41 of 46 (B00014), 18-29 of 43-71 (B00022-B00026), and within the first turns in B00016 (Viveca S2 0, Gunpowder 1; its Lancers at 18-19 of 40).
  - Marksmen made 85-93 percent of the kills on every intact side.
  - The lab engine absorbs front-first and starts bursts on the front class, so it cannot remove a garrison's Marksmen while its Infantry stands. It keeps the garrison's damage alive all battle and calls a garrison win. This is the mechanical reason these battles are impossible for it (SUPPORTED).
  - The missing piece is how much damage a burst turn puts on each back class (section 5), not the burst's credited Kills.
- Production engine (fitted factors). Its impossible garrison wins (B00004, B00006, B00008, B00011 / B00017, B00020, B00021, and near-impossible B00002) show nothing unusual in the counters: 9-23 turns, the garrison's Aisling S3 = S2 (Marksmen to the end), garrison T12 depth 8 members at level 24 (except B00004's UNI garrison, Indomitable Wall 3 members at level 9), and the rally's thin Lancers stopping at turn 2-9. Nothing here needs an unusual mechanic. The earlier replay points at the fitted defender factor 0.45 (ASSUMED here, not re-run).

10. Counter facts relevant to the Karol question (OBSERVED; no judgement)
- Karol, Estrella, Seigel and Dominic rows show Triggered 1 and no Kills in every report. They are whole-battle passives, and the counters cannot size them. They never stop, because they have no class packet.
- Ursar S2 (no packet) ran the whole battle on every Ursar side.
- Ursar S3, his only row with Kills, stopped early on 13 of 14 Ursar sides because the Lancer group stopped at Lancer attack 2-19. It made 1.0-15.7 percent of the side's kills, at 715-3,964 kills per firing, against 9,148-84,035 per Aisling S3 firing and 11,476-72,028 per Viveca S2 firing.
- The KRS Karol rallies won with Lancer groups of 2-12 percent that were wiped in 5 of their 6 wins. Karol's rows kept applying because nothing ties them to Lancers.
- Dominic S2 (Lancer per-attack damage) shows 1 in B00016 (a continuous per-attack row, uninformative). That rally's Lancers kept 100 percent because the enemy's Viveca S2 never fired.

CLAIMS
[C1] (SUPPORTED) The turn clocks agree in every battle: Aisling S2 every 3 turns, Ursar S2 every 2 turns and Hank S3 every 4 turns, each firing at the end of its cycle, give one consistent battle length in all 14 battles with two or three clocks; firing from turn 1 is rejected for Ursar S2 and Hank S3
    evidence: B00006 Ursar S2 10 and Aisling S2 7 give 21 only with end-of-cycle Ursar (turn-1 firing gives 19-20 against 21-23); B00007 Ursar 7 / Aisling 5 and B00010 Ursar 4 / Aisling 3 the same; B00019 Hank S3 3 / Aisling 5 and B00021 Hank S3 5 / Aisling 7 reject turn-1 Hank firing; Aisling S2 = floor(T/3) MEASURED in the lab G, L and E series
[C2] (OBSERVED) Aisling S3 equals S2 on all 20 distinct winning Aisling sides and is below S2 on all 7 distinct losing Aisling sides
    evidence: SKILLS.csv: B00009 defender S2 22, S3 10; B00012 attacker 6, 4; B00014 defender 15, 13; B00022-B00026 defender S2 14/20/16/20/23, S3 6/7/9/6/9; B00023 S0010 read directly (defender S3 7 Kills 108,618; attacker S3 20 Kills 227,797)
[C3] (SUPPORTED) Aisling S3 (own Kills row) counts only while the side's Marksmen attack, and S2 (kill dash, half of it an enemy damage cut) runs on the turn clock; S3's count dates the side's last Marksman attack to turns 3k to 3k+2
    evidence: Crystal Gunpowder on the 8 dated sides: 58 against 60.0 expected if it stops with S3 (z -0.31) and 125.1 for the whole battle (z -7.17); per-member reading rejected by the same Gunpowder; consistent with register row 22 (Sonya S2/S3 and Gordon MEASURED)
[C4] (SUPPORTED) Ursar S3 (own Kills row, every 2 Lancer attacks) stops when the side's Lancers stop; it is below S2 on 13 of 14 Ursar sides and equal only where the Lancers survived
    evidence: B00015 defender S2 6 = S3 6 with Lancers 40,531 of 40,531 surviving; Crystal Lance on 11 dated sides 15 against 15.2 expected over the S3 span (z -0.06) and 29.4 over the whole battles (z -2.88)
[C5] (SUPPORTED) Volley and Ambusher (no Kills row) keep counting after their class has stopped, at about their per-turn chance over the whole battle, while rows with a Kills value stop
    evidence: B00009 attacker Ambusher 13 with Lancers stopped at 12-13 (probability below 1e-9 if it stops); B00023/B00024/B00026 defender Volley 9/9/10 after the Marksmen stopped at 21-29 (probabilities 1.5e-4, 1.2e-3, 2.4e-4 if it stops; 0.15, 0.05, 0.16 for the whole battle); B00016 defender Volley 8 beside Gunpowder 1 and Viveca S2 0 (S0008 read directly); pooled Volley on dated sides 40 against 20.0 if it stops (z 4.71) and 41.7 whole battle (z -0.28); Ambusher per battle turn 0.165 on winners and 0.169 on losers
[C6] (SUPPORTED) On every losing side the counters can date, a back class stopped first and the Infantry fought on to or near the end, the reverse of Infantry-first absorption
    evidence: 191 Ursar rallies: Lancers' last attack at turn 2-9 (Ursar S3 1-4) while Hank S2 shows Infantry attacking at least 10, 15 or 20 times in 10-23 turn battles and the losing Viveca rallies' Marksmen fired at whole-battle rates (Viveca S2 39 against 42.3, Gunpowder 71 against 63.5 over 211.5 turns); losing Aisling sides: Marksmen stopped at 12-14, 30-32, 39-41 and 18-29 in battles of 19, 68, 46 and 43-71 turns; Marty's garrison Crystal Lance 1/3/1/2/2 against 6.5-10.5 expected (Lancers gone early); B00016 defender Marksmen gone at once, Lancers at 18-19 of 40
[C7] (SUPPORTED) The enemy's credited bursts cannot account for those early deaths under a proportional spread; the dead back classes needed 28-74 percent (Lancers) and 79-222 percent (Marksmen) of the enemy's credited burst casualties up to their last attack
    evidence: Table 10 from SKILLS.csv Aisling S3 Kills divided by 0.35 and firings by the death turn; e.g. B00023 defender Marksmen 417,108 against 227,797 credited casualties in 7 KRS firings; class counts for B00002-B00013 ASSUMED
[C8] (SUPPORTED) Back-line Lancers were struck about once per enemy burst and not by normal hits; the burst turn puts far more damage on each back class than the S3 Kills row credits (reading: the whole lifted Marksman attack reaches every enemy class on burst turns)
    evidence: Incandescent Field 6 over 116.5 Lancer turns on the Ursar-dated sides against about 5.4 expected for one hit per enemy burst and about 58 for normal hits spreading three a turn; Lancers wiped in 1-4 bursts (Table 10)
[C9] (OBSERVED) Thin Lancer groups are the class wiped on winning sides that face all-enemy bursts; the two winners that faced no burst kept all their Lancers
    evidence: Lancers wiped on 10 of 15 winning sides with visible Lancers, all facing 3-13 enemy Aisling S3 or Viveca S2 firings; B00015 defender and B00016 attacker kept 100 percent with the enemy Viveca S2 at 0; Infantry wiped only on B00008 defender
[C10] (OPEN) Crystal Shield at army scale rolls more often than once per enemy class attack on the Infantry; its roll rule is unknown and it cannot be used as a clock
    evidence: 20 of 46 sides above the expected maximum; B00011 defender 41 against at most 26.8 (p 0.0006), B00016 defender 64 against 50.4 (p 0.0097), B00008 defender 30 against 21.2 (p 0.010), B00012 attacker 33 against 24.0 (p 0.015); lab rate 0.35-0.41 per turn with one attacking class
[C11] (OBSERVED) Indomitable Wall, Meridian Phalanx and Starfire counters are active-member counts (at most 8, level sum at most 24); Starfire's every-5-turns ramp is not visible in its counter
    evidence: All 50 side rows; B00002 defender Starfire 8 in a 14-turn battle, B00009 attacker 7 in 68 turns
[C12] (OBSERVED) Skills and procs made 22-66 percent of each side's kills; Aisling S3 alone 28-59 percent, Viveca S2 14-57 percent, Ursar S3 1-16 percent; Marksmen made 69-100 percent of visible kills except where the Marksmen stopped early
    evidence: Tables 7 and 8; Ursar S3 715-3,964 kills per firing against Aisling S3 9,148-84,035 and Viveca S2 11,476-72,028
[C13] (SUPPORTED) The lab engine's impossible rally wins are battles where the garrison's Marksmen (or its Lancers in B00016) stopped mid-battle while its Infantry stood, which front-first absorption cannot produce; the production engine's impossible garrison wins show no counter anomaly
    evidence: Garrison Marksmen stopped at 30-32 of 68 (B00009), 39-41 of 46 (B00014), 18-29 of 43-71 (B00022-B00026), at once in B00016; production-impossible battles are 9-23 turns with the garrison's Aisling S3 = S2 and 8-member level-24 T12 depth; the defender factor 0.45 as cause is ASSUMED from the earlier replay, not re-run
[C14] (OBSERVED) B00017 attacker Meridian Phalanx 2 is an ingestion error (screenshot shows 1; the 2 is Incandescent Field); B00011/B00017 defender Volley null is 0; SIDE_TOTALS names 'Starfire' in B00008-B00013 are an ingestion artifact; B00016 defender participant losses/injured columns look shifted
    evidence: B00011 S0007 and B00017 S0007 read directly (identical screens); SIDE_TOTALS.csv; PARTICIPANT_CLASS_ROWS.csv B00016 Kanroji losses 27,554 injured 0 against side injured 409,380

OPEN
Does Aisling S2's enemy damage cut (minus 30 percent for 1 turn) still land on the enemy after the side's Marksmen are gone? Its counter keeps firing on Marty's garrison for 20-40 turns after the Marksmen stop.
What exactly reaches the back line on a burst turn: the whole Marksman attack (lifted by Aisling S2) against every enemy class, with only the extra credited to S3, or a per-class packet of another size? The dead back classes needed 28-74 percent (Lancers) and 79-222 percent (Marksmen) of the credited burst casualties.
Do Volley and Ambusher rolls continue for the class slot after the class is wiped (counter only, no damage), or do they roll on some other event?
What is Crystal Shield's roll rule at army scale? Counts reach 1.82 per turn, above one roll per enemy class attack plus Volleys and bursts.
Starfire level for the B00011/B00017 attacker (9 or 5)? The popup is not in the crops.
B00016 defender participant losses and injured columns: column shift or real?
Are the Ursar-dated Lancer deaths of the 191 rallies (turn 2-9) the same mechanism as the KRS garrisons' thin Lancers wiped by 4 Viveca S2 firings (B00003, B00006, B00007)? Is the B00002-B00007 troop-bar order right (class counts ASSUMED)?
Volley runs at 0.131 per battle turn on winning sides (z 2.67 against 0.10): does Volley also roll on burst attack events?

TESTS
T1 Aisling with no Marksmen: Lab battle on the Gatot-clock instrument: Aisling as captain of a march with Infantry only (no Marksmen) against the usual Gatot target. A twin battle uses the same march with a non-Aisling captain, so the Gatot side's clock shows whether S2's damage cut still lands.
   if hypothesis: Aisling S3 shows 0 triggers and S2 shows floor(T/3), as Sonya S2/S3 showed 0 in C06. If the cut still lands, the Gatot target dies later than in the twin battle.
   if not: S2 also shows 0 (both tied to Marksmen), or S3 also counts floor(T/3) (neither tied). If the cut does not land, the twin clocks are identical.
T2 Marksmen that die mid-battle: Aisling side with a large Infantry front and a small Marksman group that the enemy wipes early, for example an enemy with Ambusher Lancers or Viveca, and a long Gatot clock. Read S2, S3, Crystal Gunpowder, Volley and Starfire.
   if hypothesis: S3 and Gunpowder stop at the same turn (S3 = floor(t_MM/3)). S2 runs to floor(T/3). Volley keeps counting at about 0.10 per battle turn after the Marksmen are gone.
   if not: Volley stops with S3 and Gunpowder, or S3 keeps counting with S2.
T3 Thin Lancers under Ursar: Ursar captain with a small Lancer group that dies early (thick Infantry front, enemy with Aisling S3) and a long Gatot clock. Read Ursar S2, S3, Ambusher, Crystal Lance and Incandescent Field.
   if hypothesis: Ursar S3 and Crystal Lance stop together (S3 = floor of Lancer attacks / 2). Ursar S2 runs the whole battle. Ambusher keeps counting at about 0.20 per battle turn. Incandescent Field stays near 0.15 times the enemy's bursts before the Lancers died.
   if not: Ambusher stops with the Lancers (count about 0.2 times the Lancer life), or Ursar S3 keeps pace with S2 while the Lancers are dead.
T4 Crystal Shield roll rule: Infantry-only FC10 defender against a three-class T1 attacker with no chance skills, on a Gatot clock. Repeat with a Volley-capable attacker and with an Aisling attacker.
   if hypothesis: One roll per enemy class attack gives about 1.125 per turn in the plain fight; Volleys and bursts add 0.375 each.
   if not: About 0.375 per turn (one roll per turn), or above 1.125 per turn in the plain fight (rolls per hit inside an attack, or per member group), which would explain B00011 defender at 1.82 per turn.
T5 How far a burst turn reaches the back line: Target side with thick Infantry and a thin Marksman group led by an Aisling or Viveca captain, so the target's own S3 or Viveca S2 and Gunpowder date its Marksmen. Two attackers with the same panel and no Lancers (so no Ambusher): (a) a burst-free Marksman captain, (b) an Aisling captain. Gatot clock on one side.
   if hypothesis: In (a) the target's Marksmen keep firing until its Infantry is gone (S3 = S2). In (b) they stop early, after a few attacker S3 firings. The target's Marksman casualties exceed the attacker's credited S3 casualties (Kills / 0.35) up to that turn.
   if not: Normal hits spread over classes: the Marksmen also stop early in (a). Burst only as credited: in (b) the target's Marksman casualties stay within the credited S3 casualties and the Marksmen outlive the Infantry's front-first shield as in the lab engine.
T6 Burst credit split on a two-class target: Short lab fight: Aisling attacker against a target of Infantry plus Marksmen whose per-class casualty rows are visible, few enough turns that the S3 firings are countable.
   if hypothesis: Per S3 firing, the target's back-class casualties are a large multiple of the S3 Kills row's share. The whole lifted Marksman attack hit every class and only the extra was credited.
   if not: The back-class casualties stay within a proportional or equal share of the credited S3 Kills.
T7 Owner screen checks: Re-open the saved reports: B00017 and B00011 Starfire popup (attacker level 9 or 5) and the Lancer block of B00017; B00016 defender participant casualty columns; B00009 and B00013 Crystal Lance and Incandescent Field rows (scrolled out); B00008 defender Lancer block.
   if hypothesis: B00017 Meridian Phalanx is 1. B00016 participant 'losses' are injured. B00009 attacker Crystal Lance is about 0.15 times 12-13 Lancer attacks (0 to 4), which supports the Ursar S3 date of the rally's Lancers.
   if not: B00009 attacker Crystal Lance near 0.15 times 68 turns (about 10) would mean the rally's Lancers lived most of the battle and Ursar S3 stopped for another reason.