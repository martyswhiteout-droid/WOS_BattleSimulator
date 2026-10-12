WHY THE LAB ENGINE MAKES THE NINE SvS RALLY WINS IMPOSSIBLE (191 v 182, 10-11 Oct 2026) - code reading and diagnostics, REPORT ONLY

Scope. Lab engine wos_sim/formula_research/lab_engine (no fitted factors). Inputs: docs/svs_191v182_2026-10-10/engine_replay.py build() -> adapters.battle_from_real -> simulate(..., Options(beyond_table="t10_standin")). 30 runs (seeds 0-29) per battle and per reading: the 9 rally wins (B00009 and B00013 are one battle captured twice; totals count it once, so 8 battles = 240 runs) and 4 garrison-win controls (B00002, B00005, B00012, B00021 = 120 runs). Every variation is a DIAGNOSTIC in a scratch process (an Option or a monkeypatch); nothing is fitted; engine, catalog, data, GAME_RULES and tests are untouched (git status unchanged). One bookkeeping-only patch was used for speed in every run: _Side.record logs (turn, class, count) instead of one tuple per dead troop (about 2.6 million per battle); it touches no damage arithmetic and gives identical winners, turns and survivors (checked on B00002, B00014, B00026 seeds 0-2). Scripts and raw results: C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/ (mx_diag_matrix.py, mx_summarize.py, mx_final.py, mx_decomp.py, mx_packets.py, mx_kits.py, mx_observed.py; results mx_merged6.json, mx_packets_results.json, diag_results_mxS5.json). Labels: MEASURED / SUPPORTED / ADOPTED / ASSUMED / OPEN / OBSERVED (read from these reports). Statements about what the lab code does or what a run returned are engine read-outs.

BOTTOM LINE
1. In the lab an army battle is a race between the two Infantry fronts. Every class hits the enemy front class first; the "extra damage against all enemy troops" bursts (Aisling S3, Viveca S2) land on that front too; a side's Marksmen are reached only by the enemy Ambusher or after its Infantry and Lancers are gone; its Lancers only after its Infantry is gone. In all eight rally wins the garrison's front is the tougher one in the lab (Infantry Defense after hero skills 1,199-2,414 against the rally's 955-1,075), so the garrison's Marksmen keep firing at full strength until the rally's front collapses. Default: the real winner wins 3 of 240 runs; the controls 120 of 120.
2. The reports contradict that targeting on three independent counters (OBSERVED). The loser's Aisling S3 stops while her S2 runs on (8 of 8 losing sides that had Aisling): their Marksmen were gone at 31-87 percent of the battle while their Infantry fought on. Ursar S3 (every 2 Lancer attacks) stops at 21-57 percent of the battle while the Infantry-tied Hank S2 runs to the end. The winners lost their thin Lancer groups (0 percent kept in 6 of 8 rally wins) while keeping 41-60 percent of their Infantry. The lab never kills a side's Lancers before its Infantry (0 of 30 under every documented Option) and, in 7 of the 8 rally wins, never kills the real loser's Marksmen before its Infantry.
3. The bursts are far bigger in the reports than in the lab. (Dead + severely injured) / casualties = 0.350 on all 50 sides, so a Kills row is 35 percent of that skill's casualties; read that way, Aisling S3 / Viveca S2 caused 28-59 percent of the enemy's casualties on all 23 sides where they fired. The lab's default reading gives them 5-12 percent.
4. No documented Option makes the rally wins possible (best pool_scope "stack" 34/240, an artefact of splitting the rallies' 11.8-11.9 tiers into two stacks; pool_scope "side" 25/240). The ingredient that does is where the all-enemy bursts land: if each burst hits every standing enemy class at full size (W3) the rally wins 177/240, but B00002 and B00021 fall to 22 and 27 of 30; adding the Marksman toughness held at its last measured rung T6 instead of the T7-T10 extrapolation (W13) gives 164/240 (B00016 24, B00022 27, B00023 30, B00024 22, B00025 30, B00026 30) with all four controls still 30/30, durations near the reports for B00023 / B00025 and burst shares of 32-48 percent. Both are what-ifs (ASSUMED readings), not fits.
5. B00009/B00013 (191's Seigel / Ursar / Viveca rally over the KRS Seigel / Karol / Aisling garrison, 68 turns) stays impossible or nearly so in every reading (at most 14/30, and that under the stack-split artefact). B00014 (Hero Boy's Karol rally over choppie's Estrella garrison) flips only when hero stat rows are removed (W7 24/30; W13 without own stat increases 30/30): its lab garrison edge sits in the garrison's stat increases (Gisela +30 percent Infantry Defense, Blanchette +25 percent Lethality, Estrella S2).
6. The T11/T12 extrapolation does not decide the default calls: every tier read as T10 (13/240) or T12 (7/240), or every G_l held at its last measured rung (6/240), leaves the controls at 120/120 and the durations within 2-6 turns. It does decide the spread what-ifs: G_l(Marksman, T10) = 0.020 is extrapolated from the measured T6 value 0.085; the equal-split burst reading falls from 153 to 30 of 240 when it is held.
7. No reading tested reproduces all three OBSERVED class facts together (thin Lancers die early, the loser's Marksmen die mid-battle, the Infantry fights to the end) with the reports' durations. W13 gets winners, durations and burst shares roughly right but kills Lancers late or never; splitting all damage equally over the standing classes (W20) gets the class order but kills Marksmen far too early (3-45 percent of the battle) and runs too long. Lab tests are needed (tests list).

1. WHAT THE REPORTS SHOW (OBSERVED)

| Battle | Winner | Rally lead heroes | Garrison lead heroes | Turns (counter) | Winner Infantry kept % | Winner Lancers kept % | Winner Marksmen kept % | Loser Aisling S2 fires | Loser Aisling S3 fires |
|---|---|---|---|---|---|---|---|---|---|
| B00009 (= B00013) | rally | Seigel / Ursar / Viveca | Seigel / Karol / Aisling | 68 (Aisling S2 22, Ursar S2 34) | 8 | 0 | 12 | 22 | 10 |
| B00014 | rally | Seigel / Karol / Aisling | Seigel / Estrella / Aisling | 45-47 (Aisling S2 15) | 28 | 0 | 32 | 15 | 13 |
| B00016 | rally | Seigel / Dominic / Viveca | Seigel / Ursar / Viveca | 40-41 (Ursar S2 20) | 71 | 100 | 68 | no Aisling | no Aisling |
| B00022 | rally | Seigel / Karol / Aisling | Seigel / Estrella / Aisling | 42-44 | 60 | 19 | 67 | 14 | 6 |
| B00023 | rally | Seigel / Karol / Aisling | Seigel / Estrella / Aisling | 60-62 | 52 | 0 | 77 | 20 | 7 |
| B00024 | rally | Seigel / Karol / Aisling | Seigel / Estrella / Aisling | 48-50 | 41 | 0 | 66 | 16 | 9 |
| B00025 | rally | Seigel / Karol / Aisling | Seigel / Estrella / Aisling | 60-62 | 58 | 0 | 68 | 20 | 6 |
| B00026 | rally | Seigel / Karol / Aisling | Seigel / Estrella / Aisling | 69-71 | 48 | 0 | 70 | 23 | 9 |
| B00002 | garrison | Hank / Ursar / Viveca | Seigel / Karol / Aisling | 14 (Aisling S2 4, Ursar S2 7, Hank S3 3) | 62 | none deployed | 47 | no Aisling | no Aisling |
| B00005 | garrison | Seigel / Ursar / Viveca | Seigel / Karol / Aisling | 16-17 | 76 | 55 | 85 | no Aisling | no Aisling |
| B00012 | garrison | Seigel / Estrella / Aisling | Seigel / Estrella / Aisling | 18-20 | 76 | 46 | 82 | 6 | 4 |
| B00021 | garrison | Hank / Estrella / Viveca | Seigel / Karol / Aisling | 21-23 | 65 | none deployed | 50 | no Aisling | no Aisling |

Notes.
- Kept % = survivors / (losses + injured + lightly injured + survivors) over the visible PARTICIPANT_CLASS_ROWS of the winner; e.g. B00023 attacker participant 2: Infantry 69,969 of 134,481, Lancers 0 of 2,445, Marksmen 82,772 of 107,586.
- Counters (SKILLS.csv): Aisling S2 fires every 3 turns from turn 3 (n fires = turns 3n to 3n+2); Ursar S2 every 2 turns from turn 2. On every winning side Aisling S3 = S2; on every losing side that had Aisling S3 < S2 (B00009 defender 10 of 22, B00012 attacker 4 of 6, B00014 defender 13 of 15, B00022-B00026 defender 6/14, 7/20, 9/16, 6/20, 9/23). Reading S3's stop as "that side's Marksmen were gone" is SUPPORTED (S3 is worded as Marksman attacks; S2 is a turn cadence; no counter-example in 25 reports).
- Lancer clocks (Ursar S3, every 2 Lancer attacks): B00009 rally 6 fires = Lancers attacked 12-13 of 68 turns although the rally won; B00002 rally 3 = 6-7 of 14; B00005 rally 3 = 6-7 of 16-17; B00016 garrison 9 = 18-19 of 40-41; other Ursar rallies (B00003, B00004, B00006, B00007, B00008, B00010, B00015 attacker, B00020) 1-4 fires in 8-21-turn battles. The Infantry-tied Hank S2 (every 5 Infantry attacks) matches the full length wherever it appears (B00002 2 fires = 10-14 of 14; B00021 4 = 20-24 of 21-23). B00015's winning garrison is the counter-case: Ursar S3 6 fires in a 12-13-turn battle.
- Burst size: (losses + injured) / (troops - survivors) = 0.350 on all 50 sides of SIDE_TOTALS. Example B00023: Aisling S3 of the rally 20 fires, Kills 227,797 = 650,849 casualties = 35 percent of the garrison's 1,849,516; the garrison's S3 7 fires, Kills 108,618 = 40 percent of the rally's 770,350 casualties.
- Possibly odd, flagged not used: every Ambusher row shows Kills 0 (about 45 rows with 1-18 triggers) while Crystal Lance / Gunpowder rows on the same screens show kills - maybe a display convention (RAW_07 showed 12,584). B00016's garrison Viveca S2 fired 0 times (0 fires in 10 Marksman attack events has probability 0.11): its 14 percent Marksmen probably died in the first turns, or an OCR miss.

2. HOW THE LAB ENGINE TURNS THESE BATTLES INTO GARRISON WINS (code)
(a) Targeting. Both sides of all 13 battles are in the R3 "front" regime (no duo regime, so composition "front_hp" = default). engine.py _front_streams (735-769): the normal stream starts on the first live class in the order Infantry -> Lancer -> Marksman; _apply_front (1277-1311, order at 1296) lands it one troop at a time and only the part beyond a class's last troop flows on, in the same turn. Absorption order MEASURED only in the duo regime (1-10 units); its army-scale use and the same-turn overflow are ASSUMED (design 4.5).
(b) All-enemy bursts. heroes.Channels.packets (2105-2149) gives a packet a class only from the skill's bypass targets or a row's specific target (2136-2141). Aisling S3 ("40 % extra damage against all enemy troops every 3 turns") and Viveca S2 ("20 % chance to deal 100 % extra damage to all enemy troops") have neither, so the class is None and _channel_packets (858-900) puts them in the normal stream on the struck front class. Probe B00023: every S3 packet on turns 3, 6, 9 had target None. Aisling S3's size per firing is MEASURED on the dealer side (L01-L12, one-class targets, which cannot tell one class from all); Viveca S2 is an ASSUMED packet; Aisling S2 (+150 % on her Marksmen's normal hit every 3 turns) lifts S3 x2.5 (MEASURED x1.30 at L1-scale... rule MEASURED on two instruments).
(c) Ambusher. troops.TroopLayer.begin_turn (414-421): 20 % per Lancer attack event (stream MEASURED); the strike is an extra attack by the whole Lancer class (owner rule, ADOPTED; size unmeasured, design A12), started on the enemy Marksmen by _front_streams (761-768). It is the only route to a side's Marksmen while its Infantry stands; there is no route to a side's Lancers at all.
(d) Pooling C (pooling.py 109-121): beyond the measured range P = sqrt(n x min(N_a0, N_b0)) per class (exponent SUPPORTED, normalisation ASSUMED). Output grows with sqrt of a class's count, so a garrison whose Marksmen are 14-42 percent of its troops gets 65-81 percent of its turn-1 damage from them.
(e) Hero stat rows (heroes.Channels.static_multiplier 1853-1856, _passive_mods 1833-1850), folded into the effective stats at set-up: own increases in one pile x the panel (MEASURED for captain Health; Golden Guard in the pile SUPPORTED by M05; ADOPTED for joiners and Attack / Defense / Lethality); enemy cuts one divisor (MEASURED for Hendrik S1, Test E; ADOPTED for the 18 other cut rows incl. Estrella S1, Seigel S2, Ursar S1, Elif, Ligeia). Read-out B00023: garrison Infantry Defense x1.70 (Gatot S1 +0.30, Gisela S1 +0.30, Estrella S2 +0.10); rally Infantry Defense x1.10 / 1.25 = 0.88 (Karol S3, divided by Estrella S1); garrison Infantry damage taken x0.490 (Seigel S3 0.25 + Estrella S3 0.25 + Nora 0.15 x2 + Meridian Phalanx L24 0.24 in turns 1-5), rally Infantry x0.552.
(f) Counters. pvp_turn_engine._skill_is_alive (1455-1461) keeps a captain skill alive while any troop stands and a turn-cadence skill falls back to its own class (1506-1511), so the lab counts Aisling S3 every 3 turns after her Marksmen are dead (no damage). The lab's S3 count always equals S2; the reports' does not.
(g) Hero kits read by the lab (mx_kits.py): Karol S1 damage taken -20 % all classes (form MEASURED), S2 damage dealt vs Infantry +25 % / vs Lancers +30 % (FAMILY 2 by wording, ADOPTED), S3 Attack +15 % / Defense +10 % (ADOPTED); Estrella S1 enemy Defense -25 % (divisor, ADOPTED), S2 Attack +15 % / Defense +10 %, S3 Infantry damage taken -25 % and Lancer damage dealt +25 %; Seigel S1 Health +25 % (MEASURED form), S2 own Infantry Attack -20 % and enemy Lancer / Marksman Attack -35 % (divisors), S3 Infantry damage taken -25 % normal / -30 % skills; Ursar S1 enemy Attack -25 %, S2 every 2 turns Lancer / Marksman Lethality +30 % for 2 turns and enemy Defense -30 % for 1 turn, S3 every 2 Lancer attacks a +100 % Lancer packet (ASSUMED, Lancer-tied) + target damage taken +25 %; Dominic S1 damage dealt +20 %, S2 Lancer damage dealt +60 % on every Lancer attack (FAMILY 2 re-read) + target +25 %, S3 Infantry / Marksman damage taken -15 % and dealt +15 %; Hank S1 Lethality +25 %, S2 every 5 Infantry attacks damage dealt +25 % / taken -25 %, S3 every 4 turns for 2 turns enemy Infantry damage taken +30 % and enemy Marksman damage dealt -30 %; Viveca S1 Attack +25 %, S3 Infantry damage taken -10 %, Marksman damage dealt +10 %. No class-tied skill was untied in these battles (every side deployed the classes its tied skills need).

3. DEFAULT RESULT: THE RACE OF THE FRONTS (turn-1 read-out from a one-turn run, no procs, no bursts; kill rates = the side's casualties inflicted / turns)

| Battle | Real winner | Garrison front Defense (lab) | Rally front Defense (lab) | Turns for the rally to kill the garrison Infantry at turn-1 rate | Turns for the garrison to kill the rally Infantry | Real winner wins of 30 | Lab median turns | Report turns | Lab garrison kills per turn | Report garrison kills per turn | Lab rally kills per turn | Report rally kills per turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00009 | rally | 1,199 | 955 | 57.5 | 38.9 | 0 | 19.5 | 68 | 91,306 | 23,890 | 50,669 | 27,286 |
| B00014 | rally | 1,863 | 1,075 | 74.5 | 61.1 | 0 | 24 | 45-47 | 77,311 | 29,244 | 33,918 | 38,680 |
| B00016 | rally | 1,401 | 1,052 | 67.1 | 55.0 | 1 | 30 | 40-41 | 51,651 | 10,910 | 26,839 | 37,693 |
| B00022 | rally | 1,988 | 1,075 | 106.1 | 66.5 | 1 | 40 | 42-44 | 46,387 | 18,340 | 23,542 | 34,853 |
| B00023 | rally | 2,414 | 1,075 | 146.6 | 71.8 | 0 | 39 | 60-62 | 47,576 | 12,629 | 24,254 | 30,320 |
| B00024 | rally | 1,590 | 1,075 | 78.3 | 66.3 | 0 | 33 | 48-50 | 56,226 | 18,666 | 30,340 | 36,906 |
| B00025 | rally | 1,988 | 1,075 | 157.4 | 89.8 | 0 | 47 | 60-62 | 39,478 | 12,890 | 23,133 | 30,320 |
| B00026 | rally | 1,988 | 1,075 | 129.6 | 93.7 | 1 | 46 | 69-71 | 40,332 | 11,959 | 28,363 | 26,422 |
| B00002 | garrison | 1,378 | 812 | 65.1 | 19.2 | 30 | 15 | 14 | 107,177 | 123,666 | 44,978 | 49,411 |
| B00005 | garrison | 1,653 | 1,061 | 94.7 | 21.4 | 30 | 15 | 16-17 | 112,101 | 105,095 | 32,994 | 25,795 |
| B00012 | garrison | 1,085 | 942 | 91.0 | 29.0 | 30 | 18.5 | 18-20 | 92,780 | 90,272 | 13,522 | 24,214 |
| B00021 | garrison | 1,194 | 678 | 73.2 | 25.1 | 30 | 18 | 21-23 | 88,046 | 72,037 | 15,823 | 15,018 |

Reading: in every rally win the lab's garrison front outlasts the rally's at turn 1, and the lab's garrison then kills 2.5-4.7 times faster per turn than the report's garrison did, while the lab's rally kills at 0.7-1.9 times the report's rate; in the four lopsided controls both sides are within 0.6-1.3 times of the reports. The lab's error in the rally wins is almost all on the garrison's killing rate, which is what a garrison keeps when its Marksmen are never reached; the reports say those Marksmen were gone by 31-87 percent of the battle. Lab default class pattern: the lab winner keeps its Lancers 100 percent in every battle (reports: 0-55 percent in 9 of 11 winning sides with Lancers) and, in the controls, its Marksmen 85-94 percent against the reports' 47-85 percent (B00002 85 vs 47, B00021 85 vs 50).

4. DIAGNOSTIC MATRIX - real winner's wins of 30 runs

| Reading | B00009 | B00013 | B00014 | B00016 | B00022 | B00023 | B00024 | B00025 | B00026 | Rally total (of 240) | B00002 | B00005 | B00012 | B00021 | Control total (of 120) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default (composition front) | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 3 | 30 | 30 | 30 | 30 | 120 |
| composition front_hp | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 3 | 30 | 30 | 30 | 30 | 120 |
| composition hp_limited | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 4 | 30 | 30 | 30 | 30 | 120 |
| composition stage5 (3 runs each) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 of 24 | 3 | 3 | 3 | 3 | 12 of 12 |
| pool_scope side | 0 | 0 | 0 | 2 | 0 | 0 | 3 | 0 | 20 | 25 | 30 | 30 | 30 | 30 | 120 |
| pool_scope stack | 14 | 2 | 0 | 3 | 15 | 1 | 0 | 1 | 0 | 34 | 30 | 30 | 30 | 30 | 120 |
| pooling_branch L (refuted, diagnostic) | 0 | 0 | 0 | 2 | 5 | 0 | 4 | 0 | 27 | 38 | 30 | 30 | 30 | 30 | 120 |
| ambusher redirect | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 4 | 30 | 30 | 30 | 30 | 120 |
| troop_skills False | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 | 30 | 30 | 30 | 120 |
| apply_kits False | 0 | 0 | 20 | 1 | 20 | 0 | 0 | 8 | 0 | 49 | 30 | 30 | 30 | 26 | 116 |
| D1 every tier read as T10 | 2 | 0 | 0 | 4 | 5 | 0 | 0 | 2 | 0 | 13 | 30 | 30 | 30 | 30 | 120 |
| D3 every tier read as T12 | 2 | 0 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 7 | 30 | 30 | 30 | 30 | 120 |
| D4 g_l_hold Marksman | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 2 | 6 | 30 | 30 | 30 | 30 | 120 |
| D5 g_l_hold all classes | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 2 | 6 | 30 | 30 | 30 | 30 | 120 |
| D2 no joiners either side | 0 | 0 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 7 | 30 | 30 | 30 | 30 | 120 |
| W7 no hero stat rows | 0 | 0 | 24 | 25 | 26 | 10 | 5 | 22 | 0 | 112 | 28 | 30 | 30 | 30 | 118 |
| W14 no hero stat increases | 0 | 0 | 16 | 16 | 0 | 3 | 19 | 2 | 2 | 58 | 30 | 30 | 30 | 30 | 120 |
| W15 no hero stat cuts | 0 | 0 | 0 | 5 | 27 | 0 | 0 | 6 | 0 | 38 | 18 | 30 | 30 | 29 | 107 |
| W5 Ambusher deals nothing | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 2 | 5 | 30 | 30 | 30 | 30 | 120 |
| W1 bursts split by live count | 7 | 3 | 1 | 2 | 5 | 1 | 7 | 3 | 25 | 51 | 26 | 30 | 30 | 30 | 116 |
| W2 bursts split equally per class | 8 | 5 | 4 | 5 | 22 | 30 | 24 | 30 | 30 | 153 | 20 | 30 | 30 | 23 | 103 |
| W3 bursts hit every class in full | 11 | 9 | 10 | 8 | 28 | 30 | 30 | 30 | 30 | 177 | 22 | 29 | 30 | 27 | 108 |
| W6 = W1 + W5 | 1 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 21 | 35 | 30 | 30 | 30 | 30 | 120 |
| W11 = W1 + D4 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 6 | 10 | 30 | 30 | 30 | 30 | 120 |
| W12 = W2 + D4 | 0 | 0 | 0 | 4 | 0 | 0 | 4 | 0 | 22 | 30 | 30 | 30 | 30 | 30 | 120 |
| W13 = W3 + D4 | 1 | 0 | 0 | 24 | 27 | 30 | 22 | 30 | 30 | 164 | 30 | 30 | 30 | 30 | 120 |
| W8 = W1 + W7 | 0 | 0 | 26 | 25 | 25 | 22 | 2 | 28 | 3 | 131 | 23 | 30 | 30 | 28 | 111 |
| W16 = W13 + W7 | 0 | 0 | 30 | 30 | 30 | 30 | 19 | 30 | 30 | 199 | 27 | 30 | 30 | 29 | 116 |
| W17 = W13 + W14 | 0 | 0 | 30 | 28 | 0 | 30 | 30 | 30 | 30 | 178 | 30 | 30 | 30 | 30 | 120 |
| W18 = W13 + W15 | 0 | 0 | 2 | 27 | 30 | 30 | 2 | 30 | 30 | 151 | 23 | 30 | 30 | 28 | 111 |
| W4 all damage split by live count | 12 | 3 | 3 | 0 | 0 | 0 | 13 | 0 | 3 | 31 | 30 | 30 | 30 | 30 | 120 |
| W10 = W4 + D4 | 1 | 0 | 7 | 0 | 0 | 0 | 24 | 0 | 23 | 55 | 30 | 30 | 30 | 30 | 120 |
| W9 = W4 + W7 | 1 | 0 | 28 | 0 | 20 | 3 | 3 | 10 | 0 | 65 | 20 | 30 | 30 | 30 | 110 |
| W19 all damage split equally per class | 6 | 1 | 5 | 0 | 3 | 0 | 14 | 0 | 13 | 41 | 24 | 30 | 30 | 30 | 114 |
| W20 = W19 + D4 | 4 | 1 | 15 | 5 | 25 | 30 | 28 | 29 | 30 | 166 | 27 | 30 | 30 | 30 | 117 |

Readings (all diagnostics; the W readings are ASSUMED what-ifs, never fits): D1 / D3 every class's tier set to 10 / 12 on both sides (T12 skill levels kept); D4 / D5 the documented report-only counterfactual Options(g_l_hold=...), G_l above the last measured rung held at that rung (Marksman T6 0.085 instead of 0.020 at T10); D2 joiners removed from both sides; W7 every hero stat row off on both sides (static_multiplier = 1), W14 own stat increases off, W15 stat cuts off (exact re-implementation of pvp_turn_engine._stat_multiplier with one term dropped; the full term matches the original to 0.0); W5 the Ambusher strike lands nowhere (TroopLayer.ambush_target -> None); W1 / W2 / W3 every Aisling S3 / Viveca S2 packet removed from the front stream and re-landed as one stream per standing enemy class, weight = live count share / 1 over the number of standing classes / 1 (the full packet on every class), each stream computed against that class's own clock and flowing on in absorption order like any stream; W4 / W19 every stream (normal, bursts, Ambusher) split over the standing classes by live count / equally.

Median turns (report window first):

| Reading | B00009 | B00013 | B00014 | B00016 | B00022 | B00023 | B00024 | B00025 | B00026 | B00002 | B00005 | B00012 | B00021 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| REPORT | 68 | 68 | 45-47 | 40-41 | 42-44 | 60-62 | 48-50 | 60-62 | 69-71 | 14 | 16-17 | 18-20 | 21-23 |
| default | 19.5 | 19 | 24 | 30 | 40 | 39 | 33 | 47 | 46 | 15 | 15 | 18.5 | 18 |
| composition hp_limited | 20 | 20 | 25 | 28 | 39 | 38 | 33 | 44 | 44.5 | 17 | 17 | 20 | 20 |
| composition stage5 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 |
| pool_scope side | 25 | 25 | 34 | 58 | 58 | 58 | 42.5 | 75 | 62 | 19 | 23 | 27.5 | 26 |
| pool_scope stack | 19.5 | 20 | 24 | 24 | 42 | 39 | 33 | 40 | 39 | 12 | 15 | 15 | 15 |
| ambusher redirect | 20.5 | 19.5 | 24 | 31.5 | 40 | 39 | 33 | 48 | 46 | 15 | 15 | 19 | 18 |
| troop_skills False | 24 | 24 | 35 | 32 | 59 | 55 | 47 | 66 | 68 | 18 | 20 | 27 | 23 |
| apply_kits False | 32.5 | 32.5 | 39 | 61 | 52 | 43 | 34 | 55 | 43 | 35 | 31 | 26 | 52 |
| D1 every tier T10 | 21 | 20 | 24 | 36 | 42 | 39 | 33 | 48 | 46.5 | 15 | 16 | 20.5 | 18.5 |
| D4 g_l_hold Marksman | 21 | 21 | 26 | 29.5 | 40 | 40 | 36 | 48 | 48 | 16 | 17 | 21 | 18 |
| W7 no hero stat rows | 15 | 15 | 18.5 | 26 | 29.5 | 27 | 23 | 33 | 28.5 | 16 | 13 | 23 | 25 |
| W1 | 24 | 22.5 | 30 | 47 | 105 | 70 | 50.5 | 117.5 | 75 | 17 | 15 | 20 | 18 |
| W2 | 23 | 22 | 33 | 66.5 | 126.5 | 71 | 49 | 78 | 57 | 18 | 15.5 | 19 | 20 |
| W3 | 22.5 | 21 | 121.5 | 73 | 83.5 | 69 | 48 | 76.5 | 57 | 14.5 | 15 | 18.5 | 18 |
| W13 = W3 + D4 | 18.5 | 18 | 27 | 41 | 60 | 65 | 39 | 73.5 | 54.5 | 15 | 14.5 | 18.5 | 17 |
| W4 | 131 | 69 | 149.5 | 48 | 191.5 | 161.5 | 273.5 | 162.5 | 385 | 26.5 | 19.5 | 22.5 | 23.5 |
| W19 | 266 | 202.5 | 339 | 90.5 | 551.5 | 470.5 | 490.5 | 466 | 654.5 | 177 | 18.5 | 21 | 175 |
| W20 = W19 + D4 | 40.5 | 30 | 161.5 | 297.5 | 86.5 | 79.5 | 59 | 95 | 63 | 27 | 18 | 21 | 24 |

(Full turn table for all 35 readings: mx_final.py output.)

5. CLASS PATTERNS - per-class survivors of both sides, percent of start (lab: median of 30 runs)

| Battle | Reading | Rally Infantry | Rally Lancers | Rally Marksmen | Garrison Infantry | Garrison Lancers | Garrison Marksmen |
|---|---|---|---|---|---|---|---|
| B00009 | REPORT (rally won) | 8 | 0 | 12 | 0 | 0 | 0 |
| B00009 | lab default | 0 | 0 | 0 | 22 | 100 | 74 |
| B00009 | lab W13 | 0 | 0 | 0 | 36 | 0 | 67 |
| B00014 | REPORT (rally won) | 28 | 0 | 32 | 0 | 0 | 0 |
| B00014 | lab default | 0 | 0 | 0 | 26 | 100 | 83 |
| B00014 | lab W13 | 0 | 0 | 0 | 24 | 29 | 41 |
| B00016 | REPORT (rally won) | 71 | 100 | 68 | 0 | 0 | 0 |
| B00016 | lab default | 0 | 0 | 0 | 35 | 100 | 25 |
| B00016 | lab W13 | 23 | 50 | 63 | 0 | 0 | 0 |
| B00022 | REPORT (rally won) | 60 | 19 | 67 | 0 | 0 | 0 |
| B00022 | lab default | 0 | 0 | 0 | 19 | 100 | 58 |
| B00022 | lab W13 | 2 | 5 | 32 | 0 | 0 | 0 |
| B00023 | REPORT (rally won) | 52 | 0 | 77 | 0 | 0 | 0 |
| B00023 | lab default | 0 | 0 | 0 | 41 | 100 | 70 |
| B00023 | lab W13 | 23 | 0 | 64 | 0 | 0 | 0 |
| B00024 | REPORT (rally won) | 41 | 0 | 66 | 0 | 0 | 0 |
| B00024 | lab default | 0 | 0 | 0 | 11 | 100 | 88 |
| B00024 | lab W13 | 0 | 0 | 29 | 0 | 0 | 0 |
| B00025 | REPORT (rally won) | 58 | 0 | 68 | 0 | 0 | 0 |
| B00025 | lab default | 0 | 0 | 0 | 35 | 100 | 61 |
| B00025 | lab W13 | 34 | 5 | 62 | 0 | 0 | 0 |
| B00026 | REPORT (rally won) | 48 | 0 | 70 | 0 | 0 | 0 |
| B00026 | lab default | 0 | 0 | 0 | 12 | 100 | 73 |
| B00026 | lab W13 | 36 | 0 | 66 | 0 | 0 | 0 |
| B00002 | REPORT (garrison won) | 0 | 0 | 0 | 62 | none | 47 |
| B00002 | lab default | 0 | 0 | 0 | 39 | none | 85 |
| B00002 | lab W13 | 0 | 0 | 0 | 50 | none | 70 |
| B00005 | REPORT (garrison won) | 0 | 0 | 0 | 76 | 55 | 85 |
| B00005 | lab default | 0 | 0 | 0 | 60 | 100 | 86 |
| B00005 | lab W13 | 0 | 0 | 0 | 69 | 72 | 86 |
| B00012 | REPORT (garrison won) | 0 | 0 | 0 | 76 | 46 | 82 |
| B00012 | lab default | 0 | 0 | 0 | 69 | 100 | 94 |
| B00012 | lab W13 | 0 | 0 | 0 | 77 | 90 | 88 |
| B00021 | REPORT (garrison won) | 0 | 0 | 0 | 65 | none | 50 |
| B00021 | lab default | 0 | 0 | 0 | 59 | none | 85 |
| B00021 | lab W13 | 0 | 0 | 0 | 66 | none | 76 |

Mean distance of the real winner's per-class survivors from the report rows (percentage points, runs it won): controls default Infantry 12.7 / Lancers 49.4 / Marksmen 22.0; W1 5.9 / 47.9 / 7.6; W2 7.3 / 44.8 / 8.3; W13 5.6 / 30.2 / 14.2; W7 32.1 / 49.4 / 16.9. Rally wins (where the rally won at least once) W13 29.6 / 10.3 / 16.0 over 7 battles; default 51.4 / 15.7 / 54.0 over 3.

The real loser's Marksmen wiped before its own Infantry (runs of 30; median wipe turn / battle end):

| Battle | Report (S3 stop) | default | W1 | W2 | W3 | W13 | W20 |
|---|---|---|---|---|---|---|---|
| B00009 | 0.46 | 0 | 8 (0.47) | 9 (0.51) | 11 (0.21) | 1 (0.77) | 14 (0.07) |
| B00014 | 0.87 | 0 | 3 (0.72) | 11 (0.61) | 29 (0.12) | 0 | 25 (0.10) |
| B00022 | 0.44 | 1 (0.80) | 23 (0.35) | 30 (0.28) | 30 (0.15) | 29 (0.76) | 30 (0.16) |
| B00023 | 0.36 | 0 | 18 (0.51) | 30 (0.33) | 30 (0.13) | 30 (0.52) | 30 (0.14) |
| B00024 | 0.57 | 0 | 9 (0.78) | 27 (0.73) | 30 (0.30) | 0 | 30 (0.26) |
| B00025 | 0.31 | 0 | 26 (0.42) | 30 (0.30) | 30 (0.12) | 30 (0.48) | 30 (0.11) |
| B00026 | 0.40 | 0 | 30 (0.64) | 30 (0.45) | 30 (0.21) | 30 (0.66) | 30 (0.18) |
| B00012 (control, loser = rally) | 0.68 | 6 (0.69) | 30 (0.69) | 30 (0.57) | 30 (0.30) | 14 (0.90) | 30 (0.27) |

Lancers wiped before their own Infantry (runs of 30; median wipe turn / battle end) against the Ursar S3 clocks: B00002 rally report 0.57 - every documented Option 0, W3 8 (0.86), W13 8 (0.78), W4 12 (0.96), W19 29 (0.12), W20 30 (0.17); B00005 rally 0.47 - Options 0, W3 20 (0.80), W13 18 (0.80), W19 30 (0.24), W20 30 (0.28); B00009 winning rally 0.21 - Options 0, W1-W3 and W13 0, W4 14 (0.99), W19 30 (0.11), W20 30 (0.22); B00016 garrison 0.49 - 0 everywhere except W20 28 (0.09).

6. HOW BIG THE ALL-ENEMY BURSTS ARE (share of the enemy's casualties; report = Kills / 0.35 / enemy casualties; lab = burst troops-equivalent / all troops-equivalent delivered, median of 10 runs, mx_packets.py)

| Battle | Side | Burst | Fires (report) | Kills row (report) | Report % | Lab default % | Lab W2 % | Lab W3 % | Lab W13 % |
|---|---|---|---|---|---|---|---|---|---|
| B00009 | attacker | Viveca S2 | 16 | 314,266 | 48 | 6 | 26 | 20 | 37 |
| B00009 | defender | Aisling S3 | 10 | 309,747 | 54 | 11 | 45 | 63 | 43 |
| B00014 | attacker | Aisling S3 | 15 | 322,733 | 52 | 9 | 41 | 52 | 48 |
| B00014 | defender | Aisling S3 | 13 | 205,831 | 44 | 9 | 27 | 35 | 32 |
| B00016 | attacker | Viveca S2 | 8 | 193,925 | 36 | 9 | 22 | 35 | 34 |
| B00022 | attacker | Aisling S3 | 14 | 185,441 | 35 | 9 | 30 | 39 | 42 |
| B00022 | defender | Aisling S3 | 6 | 141,078 | 51 | 7 | 30 | 53 | 47 |
| B00023 | attacker | Aisling S3 | 20 | 227,797 | 35 | 9 | 31 | 36 | 37 |
| B00023 | defender | Aisling S3 | 7 | 108,618 | 40 | 12 | 32 | 53 | 43 |
| B00024 | attacker | Aisling S3 | 16 | 314,993 | 50 | 10 | 44 | 52 | 47 |
| B00024 | defender | Aisling S3 | 9 | 122,938 | 38 | 8 | 35 | 57 | 32 |
| B00025 | attacker | Aisling S3 | 20 | 182,961 | 28 | 9 | 29 | 33 | 34 |
| B00025 | defender | Aisling S3 | 6 | 113,656 | 41 | 7 | 32 | 51 | 42 |
| B00026 | attacker | Aisling S3 | 23 | 214,270 | 33 | 10 | 34 | 41 | 39 |
| B00026 | defender | Aisling S3 | 9 | 120,798 | 41 | 10 | 37 | 59 | 41 |
| B00002 | attacker | Viveca S2 | 5 | 106,426 | 47 | 10 | 36 | 41 | 35 |
| B00002 | defender | Aisling S3 | 4 | 240,021 | 43 | 9 | 38 | 58 | 35 |
| B00005 | attacker | Viveca S2 | 3 | 62,882 | 44 | 5 | 19 | 0 | 28 |
| B00005 | defender | Aisling S3 | 5 | 288,606 | 49 | 11 | 42 | 58 | 41 |
| B00012 | attacker | Aisling S3 | 4 | 94,520 | 59 | 9 | 40 | 66 | 48 |
| B00012 | defender | Aisling S3 | 6 | 270,457 | 45 | 8 | 38 | 52 | 44 |
| B00021 | attacker | Viveca S2 | 3 | 41,003 | 35 | 9 | 30 | 37 | 31 |
| B00021 | defender | Aisling S3 | 7 | 297,979 | 54 | 12 | 42 | 57 | 40 |

Note: the lab share counts troops-equivalent landed on the first stack each stream reaches (overflow ignored); the report share assumes the burst's Kills row splits 35/65 like the side totals (SUPPORTED). On the default reading the bursts are 3-6 times too small against every report; W2 / W3 / W13 bring them into the reports' range. Reports cannot tell "one class hit harder" from "every class hit"; the class rows and the S3 / Ursar S3 clocks lean to "every class".

7. WHICH INGREDIENT MAKES THE REAL WINNER POSSIBLE, AND WHAT IT BREAKS
- Documented Options: none does. front_hp = default (no duo regime here). hp_limited 4/240. stage5 lets one front troop die per turn (tanking regime), so every battle runs to the 1,500-turn cap with 0.15-0.19 percent of the attacker lost and the defender wins by the cap rule - not a reading of army battles. pool_scope side 25/240 (B00026 20/30; durations +25-60 percent). pool_scope stack 34/240 (B00009 14, B00022 15): the gain comes from the ASSUMED split of a fractional tier into T11 and T12 stacks (adapters.real_army 113-121) - per-stack pooling gives the rally's split Marksmen two sqrt terms (20/80 split: x1.34 output), the 12.0 garrisons stay one stack - the split artefact the class scope exists to remove. pooling L (refuted) 38/240. ambusher redirect 4/240. troop_skills False 0/240 (troop procs and T12 slightly help the rallies). apply_kits False 49/240 (B00014 20, B00022 20, B00025 8; costs B00021 26/30).
- Where the bursts land is the ingredient: W1 51, W2 153, W3 177 of 240. Costs: W2 B00002 20/30 and B00021 23/30; W3 B00002 22, B00005 29, B00021 27. With the Marksman G_l held (W13) 164/240 and no control lost; W2 + hold (W12) only 30/240 and W1 + hold (W11) 10/240, so the split readings rest on the extrapolated Marksman toughness and the full-size reading does not.
- Hero stat rows are the second lever: W7 112/240 (B00014 24, B00016 25, B00022 26, B00025 22, B00023 10), controls 118/120, but every battle gets shorter (15-33 turns against 42-71) and the controls' Infantry moves further from the reports (32 points against 13). Joiners alone (D2) 7/240. Own increases off (W14) 58/240; cuts off (W15) 38/240 and B00002 18/30. B00014 needs the stat increases gone (W17 = W13 + W14: 30/30, controls 120/120) while B00022 then drops to 0/30.
- The Ambusher is not the reason (W5 5/240).

8. T11 / T12 ABOVE THE LAW'S T10 TABLE (beyond_table)
- Options.beyond_table defaults to "refuse": every one of these battles raises ValueError ("G_w Infantry T12: above the law's tables (T1-T10)"). They are all outside the law's measured tiers.
- "t10_standin" (cells._beyond 114-125): a T11 / T12 stack takes the T10 rung's G_w and G_l (flagged extrapolated); its displayed base comes from troop_catalog (adapters.real_army 126-131; T12 = T11 + 3 at FC10, GAME_RULES 6e); a fractional tier 11.x is two stacks (ASSUMED). T12 / T10 base ratios at FC10: Infantry A x L 1.60, D x H 1.43; Lancer 1.44 / 1.71; Marksman 1.47 / 1.71.
- The T10 rung itself is partly extrapolated: G_w Infantry 20.69 (T6-anchored; GAME_RULES: it overshoots all eleven H battles by about 25 percent against the measured pair cell 16.658), G_w Lancer 2.764 (last measured T6 1.625), G_w Marksman 1.0 (bounded), G_l Lancer = the Infantry column (fallback), G_l Marksman 0.020 (last measured T6 0.085). With these a T10+ Marksman target is 39 times softer per unit of displayed Defense x Health than an Infantry target (0.020 vs 0.777).
- Dependence: D1 13/240, D3 7/240, D4 6/240, D5 6/240, controls 120/120, durations within 2-6 turns of default. The default calls do not rest on the extrapolation (both sides are T11.4-T12.0, so it largely cancels). The spread what-ifs do: whatever reaches a Marksman class wipes it in a few turns under 0.020, which is why W19 (all damage split equally) runs 177-654 turns (both sides' Marksmen gone at 1-16 percent of the battle) and why W2 drops from 153 to 30 of 240 when G_l is held.

9. WHAT STAYS UNEXPLAINED
- B00009 / B00013: real winner at most 14/30 in any reading (pool_stack artefact); 11/30 under W3, 12/30 under W4. Real length 68 turns on two clocks; lab 15-41 (W19 aside). Its class counts are the visible participants scaled to the totals (ASSUMED representative: 720,888 of 1,779,288 rally troops visible, 721,625 of 1,855,468 garrison) - check those inputs before any theory.
- B00014: only without hero stat rows (W7 / W8 / W9 / W16 / W17).
- The early deaths of thin Lancer groups on winners and losers alike (Ursar S3 clocks, winners' Lancers 0 percent): only the all-damage equal split (W19 / W20) produces them, and that reading wipes Marksmen far too early and runs far too long.
- Note for the "why Karol" analysis: OBSERVED, Seigel / Karol / Aisling rallies beat Seigel / Estrella / Aisling garrisons 6 of 6 (B00014, B00022-B00026) while every Estrella-led rally lost (B00012, B00018, B00019, B00021); confounded by player, panels, T12 depth and troops. The lab's default gives those Estrella garrisons 29-30 of 30, its edge sitting in the front-first shield plus the stat layer (Estrella S1's Defense cut on the rally, Gatot / Gisela joiner Defense). As it stands the lab cannot rank Karol against Estrella for these battles.

CLAIMS
[C1] (OBSERVED (engine code); the reading itself ASSUMED at army scale) In the lab engine every dealer class's normal hit starts on the enemy front class (Infantry while any stands); only the part beyond that class's last troop flows to the next class in the same turn. Absorption order MEASURED only in the duo regime; its army-scale use ASSUMED.
    evidence: engine.py _front_streams lines 735-769, _apply_front 1277-1311 (order at 1296); regimes 'front' for both sides in all 13 battles (Result.regimes).
[C2] (OBSERVED (engine code); burst size per firing MEASURED dealer side for Aisling S3 (L01-L12), class coverage OPEN) Aisling S3 and Viveca S2 ('against all enemy troops') carry no target class in the lab and land on the struck front class inside the normal stream.
    evidence: heroes.Channels.packets 2105-2149 (tcls from bypass_targets / specific_target, 2136-2141); _channel_packets 858-900; probe B00023: S3 packets on turns 3, 6, 9 had target None.
[C3] (OBSERVED (engine code); Ambusher stream MEASURED, size ADOPTED/unmeasured) The only lab route to a side's Marksmen while its Infantry stands is the enemy Ambusher (extra whole-Lancer-class strike); there is no route to a side's Lancers before its Infantry falls.
    evidence: troops.TroopLayer.begin_turn 414-421, ambush_target 465-487, engine _front_streams 761-768; lab winners keep Lancers 100 percent in every battle and reading except the W what-ifs.
[C4] (OBSERVED (diagnostic run)) Default lab: the real winner wins 3 of 240 rally-win runs (B00016, B00022, B00026 one each) and 120 of 120 control runs; median turns 19.5-47 against the reports' 42-71 for the rally wins, 15-18.5 against 14-23 for the controls.
    evidence: mx_merged6.json, variant default, 30 seeds per battle.
[C5] (OBSERVED (diagnostic read-out); stat pile ADOPTED for joiners and Defense, cut divisor MEASURED (Hendrik) / ADOPTED (Estrella)) In every rally win the lab's garrison Infantry front outlasts the rally's at turn 1 (turns to kill the enemy Infantry: rally 57.5-157.4, garrison 38.9-93.7), driven by garrison Infantry Defense after hero skills 1,199-2,414 against the rally's 955-1,075.
    evidence: mx_decomp.py one-turn read-out; B00023 garrison Infantry Defense x1.70 (Gatot S1 +0.30, Gisela S1 +0.30, Estrella S2 +0.10), rally x0.88 (Karol S3 / Estrella S1 cut).
[C6] (OBSERVED (report totals and diagnostic run)) The lab's garrison kills 2.5-4.7 times faster per turn than the report's garrison in the eight rally wins, while the lab's rally kills at 0.7-1.9 times the report's rate; in the controls both sides are within 0.6-1.3 times.
    evidence: B00023 lab garrison 47,576/turn vs report 12,629/turn (770,350 rally casualties over 61 turns); B00009 91,306 vs 23,890; controls B00002 107,177 vs 123,666.
[C7] (OBSERVED; 'S3 stops when the Marksmen are gone' SUPPORTED) On every losing side that had Aisling, her S3 count is below her S2 count, while it equals S2 on every winning side: the loser's Marksmen stopped attacking at 31-87 percent of the battle while its Infantry fought on.
    evidence: SKILLS.csv: B00009 defender S2 22 / S3 10, B00012 attacker 6/4, B00014 defender 15/13, B00022-B00026 defender 14/6, 20/7, 16/9, 20/6, 23/9; winners B00014, B00022-B00026 attacker and B00002, B00005, B00012, B00021 defender S3 = S2.
[C8] (OBSERVED (reports) vs engine read-out) Thin Lancer groups die early on winners and losers alike while Infantry-tied counters run to the battle's end; the lab never kills a side's Lancers before its Infantry under any documented Option.
    evidence: Ursar S3 (every 2 Lancer attacks): B00009 rally 6 fires (12-13 of 68 turns, rally won), B00002 rally 3 (6-7 of 14), B00005 rally 3 (6-7 of 16-17), B00016 garrison 9 (18-19 of 40-41); Hank S2 matches full lengths (B00002 2, B00021 4); winners' Lancers kept 0 percent in B00009, B00014, B00023-B00026; lab Lancer-before-Infantry 0 of 30 in all four clocked sides for every Option.
[C9] (OBSERVED (ratio); Kills = 35 percent of a skill's casualties SUPPORTED) A side's Kills rows are 35 percent of casualties, so the all-enemy bursts (Aisling S3, Viveca S2) caused 28-59 percent of the enemy's casualties on all 23 sides where they fired; the lab default credits them 5-12 percent.
    evidence: (losses + injured)/(troops - survivors) = 0.350 on all 50 SIDE_TOTALS sides; e.g. B00023 rally S3 Kills 227,797 = 35 percent of 1,849,516; mx_packets.py lab shares (10 runs).
[C10] (OBSERVED (diagnostic runs)) No documented Option makes the rally wins likely: front_hp 3, hp_limited 4, stage5 0 (cap artefact), pool_scope side 25, pool_scope stack 34 (tier-split artefact), pooling L 38, ambusher redirect 4, troop_skills False 0, apply_kits False 49 of 240.
    evidence: Matrix table 4; stage5 runs every battle to 1,500 turns with 0.15-0.19 percent attacker casualties; pool_stack gains only where the rally's classes are split into T11/T12 stacks (B00009 Marksmen 11.8: x1.34 pooled output).
[C11] (OBSERVED (diagnostic); the W3 reading ASSUMED, the hold a report-only counterfactual Option) Re-landing every all-enemy burst on every standing enemy class at full size (W3) gives the real winner 177 of 240 rally runs at the cost of B00002 22/30, B00005 29/30, B00021 27/30; with the Marksman G_l held at its measured T6 rung (W13) 164/240 and all controls 30/30, durations 60-73.5 turns for B00022/B00023/B00025 and burst shares 32-48 percent.
    evidence: Matrix tables; mx_packets.py; class table: B00023 W13 rally Infantry 23 / Lancers 0 / Marksmen 64 percent vs report 52 / 0 / 77.
[C12] (OBSERVED (diagnostic run); stat pile ADOPTED for Defense/joiners) The lab's garrison edge in B00014, B00016, B00022 and B00025 sits in the hero stat rows: removing them on both sides (W7) gives the real winner 24, 25, 26, 22 of 30; joiners alone (D2) do not (7/240).
    evidence: Matrix W7 112/240, W14 58/240, W15 38/240, D2 7/240; W17 (W13 without own stat increases) B00014 30/30.
[C13] (OBSERVED (diagnostic runs, stage6 tables)) The default calls do not rest on the T11/T12 extrapolation; the class-spread what-ifs do.
    evidence: D1 (all T10) 13/240, D3 (all T12) 7/240, D4/D5 (G_l hold) 6/240, controls 120/120; W2 153 -> W12 30, W1 51 -> W11 10; G_l Marksman T10 0.020 extrapolated vs measured T6 0.085; G_w Infantry T10 20.69 extrapolated ~25 percent above the measured pair cell 16.658 (GAME_RULES).
[C14] (OBSERVED (engine code)) The lab counts Aisling S3 every 3 turns even after her Marksmen are dead (no damage), so it can never show the reports' S3 < S2.
    evidence: pvp_turn_engine._skill_is_alive 1455-1461 (captain skill alive while any troop stands) and the turn-cadence fallback to the skill's class 1506-1511; lab S3 = S2 in every run.
[C15] (OPEN) B00009/B00013 stays impossible or nearly so in every reading (at most 14/30, under the pool_stack split artefact; 11/30 under W3); B00014 flips only when hero stat rows are removed.
    evidence: Matrix table 4.
[C16] (OBSERVED; meaning OPEN) Every Ambusher row in these reports shows Kills 0 (1-18 triggers) while Crystal Lance and Gunpowder rows show kills; treated as a possible display convention, not evidence.
    evidence: TROOP_SKILL_COUNTERS.csv, all 25 reports; W5 (Ambusher deals nothing) changes the lab result by 2/240.

OPEN
Do 'extra damage against all enemy troops' bursts (Aisling S3, Viveca S2) hit only the struck class, split over the classes, or every standing class at full size? The lab tests L01-L12 used one-class targets and cannot tell.
Do NORMAL attacks also reach the back classes at army scale? B00016's garrison Lancers stopped attacking at turn 18-19 of 40-41 although that garrison's only burst (Viveca S2) never fired and the rally had no Aisling.
Is S3's early stop on the loser really its Marksmen dying (and Ursar S3's stop its Lancers dying)? No report contradicts it, but no lab battle has read it.
What is the Marksman toughness above T6 (G_l Marksman T7-T10 is extrapolated to 0.020 against the measured 0.085 at T6)? The class-spread readings' results depend on it.
Do two L5 joiner Defense rows (Gatot S1, Gisela S1, +30 percent each) multiply a +4,000 percent Infantry Defense panel at face value (x1.6-1.7 in the lab)? ADOPTED, never measured for joiners or Defense.
Why did B00009/B00013 last 68 turns and go to the rally? Its class counts are visible participants scaled to the totals; check the inputs (and the troop-bar order assumption) before any engine theory.
Is the Ambusher's Kills 0 in every row a display convention, or does the strike deal no damage of its own in this game version (RAW_07 showed 12,584)?
B00016 garrison Viveca S2 = 0 fires: early Marksman wipe or an OCR miss? Check the screenshot.
Pooling C normalisation min(N_a0, N_b0) and class vs side scope at 10^5-10^6 troops per class remain ASSUMED; side scope alone moves B00026 to 20/30.

TESTS
T1 Burst coverage: one class or every class: Gatot-free killer led by Aisling (S2/S3 at known levels) with only Marksmen, against a target of 20 T1 Infantry + 2 T1 Lancers + 2 T1 Marksmen (no target heroes). Read the per-class casualty rows, the S3 Kills row and the turn each class's last troop died. Repeat with the same killer against 24 T1 Infantry only (same total) as the one-class reference.
   if hypothesis: Bursts hit every standing class (W3): the 2 Lancers and 2 Marksmen die within the first 2-3 S3 firings (by about turn 9) while most Infantry still stand, and the S3 Kills per firing is clearly larger than against 24 Infantry.
   if not: Front-first (lab default): no Lancer or Marksman dies until all 20 Infantry are dead, and S3 Kills per firing equals the one-class reference.
T2 Normal-hit spread without any burst: Same target as T1 (20 Infantry + 2 Lancers + 2 Marksmen), killer with no burst hero (e.g. hero-less or Seigel only) and no Lancers (no Ambusher). Read per-class casualty rows and the order of class deaths.
   if hypothesis: Normal hits reach the back classes (W19-type): the thin Lancers and Marksmen die well before the last Infantry.
   if not: Strict front absorption: Lancers and Marksmen untouched until the Infantry is wiped.
T3 S3 counter as a Marksmen-alive clock: An Aisling side with 1 T1 Marksman behind 10 T1 Infantry against an enemy whose damage reaches Marksmen early (e.g. an Aisling or Ambusher-Lancer killer); read Aisling S2 and S3 counts and the turn the Marksman died.
   if hypothesis: S3 stops at the Marksman's death (S3 = floor(death turn / 3)) while S2 keeps counting to the end; supports reading the reports' S3 gaps as Marksman deaths.
   if not: S3 keeps counting with S2 (as the lab counts it), so the report gaps mean something else (OCR or another trigger rule).
T4 Marksman toughness above T6: Gatot-free Infantry dealer (one unit, known panel) against N T10 Marksmen (or T8), linear target count, no heroes; read the clock and compare with the law's prediction under G_l(MM, T10) = 0.020 and = 0.085.
   if hypothesis: If the extrapolation is right the clock matches 0.020; the class-spread readings W1/W2 then keep their effect on the SvS battles.
   if not: A clock near the 0.085 (held) prediction or between: only the full-size burst reading W3 keeps the rally wins possible (W12 30/240 vs W13 164/240).
T5 Joiner Defense pile on an Infantry front: Defender Infantry-only clock (Gatot-free) with 0, 1 and 2 joiner Defense rows (Gisela S1 and Gatot S1 at L5) on the same panel; one hero-less dealer; read the clocks.
   if hypothesis: Clocks x1.30 and x1.60 (rows add in one pile and multiply the panel at face value, as the lab applies them).
   if not: Clearly smaller factors (e.g. the rows add to the panel percentage, about x1.007 per row): the lab's garrison edge in B00022-B00026 and B00014 shrinks (compare W14).
T6 Ambusher kill credit: Killer with only T7+ Lancers (Ambusher unlocked) against 10 T1 Infantry + 3 T1 Marksmen; read the Ambusher row (triggers, Kills), the Lancer class Kills and the Marksmen casualty rows.
   if hypothesis: Marksmen casualties appear while Infantry stands, credited to the Lancer class, with the Ambusher row showing triggers and Kills 0 (display convention; the lab's 'extra' strike is real).
   if not: No Marksmen casualties before the Infantry falls: the strike deals nothing extra (W5), or it redirects the normal attack (Infantry casualties drop on Ambusher turns).