# SvS 191 v 182, 10 and 11 October 2026: the battles each engine cannot reproduce, why, and the lab tests that would settle it

Written 2026-10-13. Report only.

## The answer in plain words

**What "impossible" means.** Every battle was replayed many times in each engine: 200 times in the app's engine, 50
times in the lab engine. A battle is impossible for an engine when the side that really won wins none of the replays.

**The app's engine (production) cannot produce 7 of the 16 garrison wins:** B00002, B00004, B00006, B00008, B00011 (the
same battle as B00017), B00020 and B00021. They are the close garrison wins, where the garrison lost 36 to 85 percent of
its troops. Three things in that engine work against a garrison:

1. A fitted defender factor makes every hit a garrison lands count 45 percent, so a garrison has to be more than twice
   as fast as the rally to win. No game rule supports it; it was fitted in July, before the no-fudge rule. With it off,
   five of the seven become 99 to 100 percent, B00020 54 percent and B00008 50 percent, but all nine rally wins become
   impossible instead. No setting of the factor makes every battle possible, so it stands in for something the engine
   lacks.
2. Aisling's Skill 3 and Viveca's Skill 2, the two skills worded "extra damage against all enemy troops", are shrunk to
   15 percent by a second fitted factor. In the reports one of these bursts carries 14 to 59 percent of its side's kills.
   The engine credits one Aisling Skill 3 firing 50 to 150 times less than the reports show.
3. The engine switches off a class's T12 troop skill whenever the class's average tier is below 12.0. The reports show
   those skills firing on such sides, for example Indomitable Wall 24 and Starfire 24 on garrisons averaging tier 11.9.

**The lab engine (no fitted factors) cannot produce the long rally wins:** B00009 (the same battle as B00013), B00014,
B00016, B00022, B00023, B00024, B00025 and B00026. The real winner wins 0 or 1 of 50 replays in each. The lab calls 14 of
the 16 garrison captures; B00004 comes out about even and B00008 unlikely.

The reason is where the lab lands damage. Every hit and every burst lands on the enemy's Infantry first, and a class
behind the Infantry is reached only when the Infantry is gone, or by the Lancers' Ambusher. So a garrison's Marksmen, who
do most of the killing, fire at full strength until the rally's Infantry is dead, and the garrison wins. The reports show
three things that model cannot produce:

1. On all 8 losing sides with Aisling, her Skill 3 stopped while her Skill 2 kept counting. Skill 3 counts only while
   her Marksmen attack, and the side's Crystal Gunpowder, a Marksman troop skill, stopped at the same point. Those
   Marksmen were gone 31 to 87 percent of the way through the battle while their Infantry was still fighting.
2. Ursar's Skill 3, which counts Lancer attacks, stopped early on 13 of 14 Ursar sides while his Skill 2, a plain turn
   clock, ran to the end. Crystal Lance stopped with it. The thin Lancer groups died early.
3. On every winning side that faced Aisling or Viveca bursts, the Lancers were the class with the lowest survival,
   usually 0 percent kept, while the same sides kept 8 to 84 percent of their Infantry. The two winners that kept all
   their Lancers faced no such burst.

The bursts are also 3 to 6 times bigger in the reports than in the lab: 28 to 59 percent of the enemy's casualties
against the lab's 5 to 12 percent.

**What would make the rally wins possible.** If the "all enemy troops" bursts hit every standing enemy class and not just
the front, and the Marksmen's toughness above tier 6 is held at its last measured value, the real winner wins 166 of 240
lab replays of the rally wins, while the four garrison wins used as controls stay won (B00004 stays about even and
B00008 rises to 80 percent). That is a what-if, not a finding, and it is the first thing to test.

**The two engines fail on opposite halves.** With its fitted factors switched off, the app's engine fails the same way
as the lab: the garrison wins mostly right, the rally wins impossible or nearly so. So the gap is a missing game
mechanic, not a setting.

**Neither engine explains** B00004 (the app's engine never, the lab about half the time), B00009 and B00013 (the one 191
rally win against a KRS garrison: at most 14 of 30 lab replays in any reading) and B00014 (it turns only in readings that
also delete measured rules).

**An error of mine, fixed.** My replay script read the troop counts of B00008 to B00013 from the visible players
instead of the report's own troop tiles. For example, B00008's garrison was 46-0-54, not 64-0-36, and B00010's garrison had
80,900 Lancers, not none. The script is fixed, both engines were re-run on all 25 reports, and every number in this
document uses the corrected counts. The two lists of impossible battles did not change.

**What to test first** (setups in section 9):

1. T1: do the "all enemy troops" bursts hit every class? Aisling's side against a target of 20 Infantry, 2 Lancers and
   2 Marksmen. If the Lancers and Marksmen die within the first two or three Skill 3 firings while most of the Infantry
   stands, the bursts spread.
2. T4: does Aisling's Skill 3 stop when her Marksmen die? One Marksman behind ten Infantry.
3. T3: how big is Skill 2's lift on Skill 3 at level 5? It was measured at times 1.30 at level 1.
4. T10: is there any garrison factor at all? The same two armies fight twice with the roles swapped.
5. T13: the army-scale check. A cooperating rally against a cooperating garrison, repeated 3 to 5 times with every
   player visible on one side. It is the only test at the scale of these battles.

The rest of this document is the evidence: sections 2 to 4 what the reports show, section 5 the app's engine, section 6
the lab engine, section 7 the battles neither explains, sections 8 and 9 the open mechanisms and the tests.

## 0. What this is and how to read it

Data: the 25 canonical reports B00002 to B00026 in `wos_sim/data/experiments/191v182 SvS/`. They are 23 distinct
battles: B00013 is B00009 and B00017 is B00011, each captured twice. State 191 (alliances 191 and RFJ) fought state 182
(alliances KRS and UNI).

All 25 are Type 2 battles: chance skills fire, and each report is one sample. Nothing in this document is fitted to
them, no number was tuned, and no engine, catalog, data, rules or test file was changed. Every engine number below comes
from a diagnostic run. A diagnostic shows what an engine does, never what the game does.

The two engines:

- Production engine: the engine the app runs (`api.predict`, `pvp_turn_engine.py`). It is LIVE and carries fitted
  factors, among them the defender factor 0.45.
- Lab engine: `wos_sim/formula_research/lab_engine`. No fitted factors, not on the app. These armies are T11 and T12, so it
  runs with `Options(beyond_table="t10_standin")`, a report-only setting.

This document supersedes section 1 of `SVS_191v182_ANALYSIS.md`. Section 10 lists what it corrects.

Replay inputs: `engine_replay.py` was fixed on 2026-10-13 to read the class counts of B00008 to B00013 from the report's
own troop tiles (section 3, I1). Both engines were re-run on all 25 reports, and the production switches and the lab
readings of the six affected battles were re-run too. Where a number still comes from the first replay's counts, the
text says so.

Every claim carries one label:

| Label | Meaning |
|---|---|
| MEASURED | a lab battle fixes it |
| SUPPORTED | several independent counts or checks agree and nothing in the batch contradicts it, but no lab battle fixes it |
| ADOPTED | taken from the skill wording |
| ASSUMED | a working assumption that nothing has checked |
| OPEN | not known; section 9 names the test |
| OBSERVED | read directly from these reports; where the Source column says engine code or engine run, read directly from the code or from a diagnostic run, which describes the engine and not the game |

Words used in the tables:

- Real winner's share: the percent of engine runs in which the side that really won also wins.
- Verdict: impossible means 0 runs; near-impossible means above 0 and at most 2.5 percent; unlikely means above 2.5
  and below 40 percent; even means 40 to 60 percent; called means above 60 percent.
- Formation: the Infantry, Lancer and Marksman shares in percent, written Infantry-Lancer-Marksman, for example 64-0-36.
- S1, S2, S3: a hero's Skill 1, Skill 2, Skill 3.
- Kills: the Kills value a report shows. It equals the enemy's losses plus injured, which is 35.0 percent of the enemy's
  casualties (section 3, I15).

## 1. Short answer

1. The production engine cannot produce seven garrison wins: B00002, B00004, B00006, B00008, B00011 with its duplicate
   B00017, B00020 and B00021. Each is 0 of 200 runs. They are the narrower garrison wins: in them the garrison lost 36 to
   85 percent of its troops, while in the garrison wins the engine does call the garrison lost 14 to 29 percent.
2. Its main single cause is the fitted defender factor 0.45. Every hit a garrison lands, normal attack, hero skill or
   troop proc, counts 45 percent. With the factor off, B00002, B00006, B00011, B00017 and B00021 go to 99 to 100 percent,
   B00020 to 54 percent and B00008 to 49.5 percent, but every rally win drops to 0 to 3 percent. No value between 0.45
   and 1.0 makes all battles possible. Under the no-fudge rule the factor is an error to remove, not a setting to tune.
   What it was standing in for is missing from the engine (section 5.11).
3. The largest gap between the production engine and the report counters is the size of the two bursts worded
   "all enemy troops": Aisling S3 and Viveca S2. One Aisling S3 firing in these reports is worth 0.85 to 1.64 turns of its
   winning side's average killing. The engine credits one firing 50 to 150 times less than the reports. Correcting the
   size as a switch changes few verdicts on its own.
4. The lab engine cannot produce the rally wins: 0 of 50 runs in B00013, B00014, B00023, B00024 and B00025, and 1 of 50
   in B00009, B00016, B00022 and B00026. In the lab, every hit and every burst lands on the enemy's Infantry front first,
   so a garrison's Marksmen keep firing at full strength until the rally's front is gone. The reports' own counters say
   otherwise. On every losing side with Aisling, her S3 stopped while her S2 ran on, and the side's Crystal Gunpowder
   stopped with S3. Those Marksmen stopped firing between 31 and 87 percent of the way through the battle while their
   Infantry fought on.
5. The lab does not call all 16 garrison captures, as the brief said. It gives B00008 24 percent and B00004 60 percent.
   B00004 is the one battle neither engine reproduces with confidence. B00009 and its duplicate B00013 stay impossible
   or nearly so in every lab reading tried.
6. The first replay read the class counts of B00008 to B00013 from the visible participants, although each report's own
   troop tiles are in TROOP_GROUPS.csv. B00010's garrison had 80,900 Lancers, not 0, and B00008's garrison was 46-0-54,
   not 64-0-36. The replay is fixed and re-run (Table 2). The corrected counts change no verdict class: the production
   engine still finds B00008 and B00011 impossible, and the lab still finds B00009 and B00013 impossible or nearly so.
7. The open mechanism that matters most for both engines is how far the "all enemy troops" bursts reach into the
   enemy's back classes, and how big they are at level 5. Section 9 lists the tests. The small lab tests can show
   whether bursts spread at all. Only an army-scale check, test T13, can settle the SvS battles themselves.

## 2. The battles and both engines' verdicts

Every engine number in Table 1 is a diagnostic (Note 1). Production: 200 runs per battle. Lab: 50 runs per battle, from
`engine_replay_results.json`. Turns are the battle length read from the reports' turn clocks (section 4.1). Garrison
lost percent is defined in Note 4.

Table 1. Real winner's share in each engine

| Battle | Real winner | Turns low | Turns high | Garrison lost percent | Production share percent | Production verdict | Lab share percent | Lab verdict | Notes |
|---|---|---|---|---|---|---|---|---|---|
| B00002 | garrison | 14 | 14 | 43.5 | 0 | impossible | 100 | called | |
| B00003 | garrison | 16 | 17 | 22.7 | 100 | called | 100 | called | |
| B00004 | garrison | 10 | 11 | 35.7 | 0 | impossible | 60 | even | section 7 |
| B00005 | garrison | 16 | 17 | 22.6 | 100 | called | 100 | called | |
| B00006 | garrison | 21 | 21 | 52.4 | 0 | impossible | 100 | called | |
| B00007 | garrison | 15 | 15 | 28.7 | 100 | called | 100 | called | |
| B00008 | garrison | 16 | 17 | 84.8 | 0 | impossible | 24 | unlikely | Table 2 |
| B00009 | rally | 68 | 68 | 100 | 100 | called | 2 | near-impossible | section 7 |
| B00010 | garrison | 9 | 9 | 14.7 | 100 | called | 100 | called | |
| B00011 | garrison | 22 | 23 | 49.0 | 0 | impossible | 98 | called | |
| B00012 | garrison | 18 | 20 | 25.8 | 100 | called | 100 | called | |
| B00013 | rally | 68 | 68 | 100 | 96.5 | called | 0 | impossible | Note 2 |
| B00014 | rally | 45 | 47 | 100 | 100 | called | 0 | impossible | section 7 |
| B00015 | garrison | 12 | 13 | 14.6 | 21 | unlikely | 98 | called | Note 10 |
| B00016 | rally | 40 | 41 | 100 | 100 | called | 2 | near-impossible | |
| B00017 | garrison | 22 | 23 | 49.0 | 0 | impossible | 86 | called | Note 2 |
| B00018 | garrison | 9 | 11 | 14.3 | 100 | called | 100 | called | Note 3 |
| B00019 | garrison | 15 | 15 | 19.4 | 69.5 | called | 100 | called | |
| B00020 | garrison | 10 | 11 | 38.9 | 0 | impossible | 100 | called | |
| B00021 | garrison | 21 | 23 | 39.6 | 0 | impossible | 100 | called | |
| B00022 | rally | 42 | 44 | 100 | 100 | called | 2 | near-impossible | |
| B00023 | rally | 60 | 62 | 100 | 9 | unlikely | 0 | impossible | |
| B00024 | rally | 48 | 50 | 100 | 100 | called | 0 | impossible | |
| B00025 | rally | 60 | 62 | 100 | 100 | called | 0 | impossible | |
| B00026 | rally | 69 | 71 | 100 | 100 | called | 2 | near-impossible | |

The split is clean. Every production-impossible battle is a garrison win. Every lab-impossible battle is a rally win.
B00004 is the one battle where neither engine is confident: production gives 0, the lab 60 percent at 50 runs and 16 of
30 both by default and under W13 in the re-run (section 7).

The first replay read B00008 to B00013 with wrong class counts (section 3, I1). Table 2 shows what the report's own
counts changed. Every other table in this document uses the report's counts unless it says otherwise.

Table 2. The six re-read battles: real winner's share, percent, first replay counts against the report's own counts

| Battle | Real winner | Engine | Setting | Runs | First replay counts | Report's own counts |
|---|---|---|---|---|---|---|
| B00008 | garrison | production | as is | 200 | 0 | 0 |
| B00008 | garrison | production | defender factor off | 200 | 30.5 | 49.5 |
| B00008 | garrison | production | defender factor off and skill factor 1.0 | 200 | 50.5 | 86.5 |
| B00008 | garrison | production | rally's joiners off | 200 | 56 | 77 |
| B00008 | garrison | lab | default | 50 | 34 | 24 |
| B00008 | garrison | lab | W13 | 30 | not run | 80 |
| B00009 | rally | production | as is | 200 | 100 | 100 |
| B00009 | rally | lab | default | 50 | 2 | 2 |
| B00009 | rally | lab | W3 | 30 | 37 | 43 |
| B00009 | rally | lab | W13 | 30 | 3 | 10 |
| B00010 | garrison | production | as is | 200 | 100 | 100 |
| B00010 | garrison | lab | default | 50 | 100 | 100 |
| B00011 | garrison | production | as is | 200 | 0 | 0 |
| B00011 | garrison | production | defender factor off | 200 | 99 | 100 |
| B00011 | garrison | production | rally's joiners off | 200 | 0 | 97 |
| B00011 | garrison | lab | default | 50 | 100 | 98 |
| B00012 | garrison | production | as is | 200 | 100 | 100 |
| B00012 | garrison | lab | default | 50 | 100 | 100 |
| B00013 | rally | production | as is | 200 | 91.5 | 96.5 |
| B00013 | rally | lab | default | 50 | 0 | 0 |
| B00013 | rally | lab | W13 | 30 | 0 | 3 |

W3 and W13 are explained in section 6.3. B00011 and its second capture B00017 now carry the same class counts; they
still differ in the joiners each capture shows, the rally's Starfire level and the FC read (Note 2).

## 3. Inputs, checked first

The standing OCR rule says to check inputs before theorising. These are the input findings.

Table 3. Input findings

| Id | Finding | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| I1 | The first replay scaled class counts from the visible participants, although each report's own troop tiles are in TROOP_GROUPS.csv and sum exactly to the side totals; fixed 2026-10-13 and re-run (Table 2) | B00008 to B00013 | report | OBSERVED | |
| I2 | B00008 garrison is 46-0-54 by its tiles, not 64-0-36 | B00008 | report | OBSERVED | |
| I3 | B00010 garrison had 80,900 Lancers, 4.4 percent, not 0 | B00010 | report | OBSERVED | |
| I4 | B00009 garrison is 55.5-7.8-36.7 by its tiles, not 53.9-3.8-42.3 | B00009, B00013 | report | OBSERVED | |
| I5 | B00011 rally is 45.0-14.2-40.8 and its garrison 60.7-5.5-33.8 by the tiles, not 61.7-7.7-30.6 and 47.8-7.4-44.8 | B00011, B00017 | report | OBSERVED | |
| I6 | B00012 rally is 51.9-9.0-39.1 by its tiles, not 57.6-3.1-39.3 | B00012 | report | OBSERVED | |
| I7 | The scaled counts are biased: the last visible participant shows only its Infantry row | B00008, B00010, B00011 | report | SUPPORTED | |
| I8 | The troop bars of B00002 to B00007 are in the order Infantry, Lancer, Marksman | B00002 to B00007 | report | SUPPORTED | Note 18 |
| I9 | The replay read each duplicate pair two ways | B00009, B00013, B00011, B00017 | report | OBSERVED | Note 2 |
| I10 | The engines use the first four identified joiners in screen order | all | replay | ASSUMED | Note 17 |
| I11 | The report's stat panel is the viewer's own; how a rally combines its members' stats is not visible, yet both engines give the whole side one panel | all | GAME_RULES 6g | OPEN | |
| I12 | Every captain skill is level 5: the owner-confirmed ingestion convention, not a reading per report | all | README | ADOPTED | |
| I13 | The production analysis took Aisling S2 times 3 as the turn count, a lower bound; the clocks give longer battles | B00002, B00003, B00004, B00005, B00008, B00020, B00015, B00016 | report | OBSERVED | Note 11 |
| I14 | Two production-impossible garrison wins are second fights of a garrison that had just won | B00002, B00021, B00005, B00006 | report | OBSERVED | |
| I15 | A report's Kills equal the enemy's losses plus injured, 35.0 percent of the enemy's casualties | all | report | OBSERVED | |

Evidence:

- I1 to I6: TROOP_GROUPS.csv holds each side's Troop Power Comparison counts in columns display_position and count, each
  bar matched to its T12 icon (Indomitable Wall at position 1, Meridian Phalanx at 2, Starfire at 3). The first
  `engine_replay.py` build() read only visible_position and displayed_count; since 2026-10-13 it reads the icon-matched
  groups as well, with their tier and FC badges. B00008 garrison tiles: 431,904 Infantry, 0 Lancers, 507,266
  Marksmen. B00010 garrison tiles: 1,068,216 with the Indomitable Wall icon at level 24, 80,900 with the Meridian Phalanx
  icon at level 3, 706,352 with the Starfire icon at level 24, summing to 1,855,468. TROOP_SKILL_COUNTERS.csv, B00010
  defender: Meridian Phalanx 1 member at level 3, Ambusher 1. B00009 garrison tiles: 1,029,807 Infantry, 145,522 Lancers,
  680,139 Marksmen.
- I7: the last visible participant shows only an Infantry row in the B00008 garrison (`C_O_R_E_A` of KRS, 132,543), the
  B00010 garrison (participant 5, 17,379) and the B00011 rally (participant 4, 119,232). A cross-check: against the
  same NSR rally, Solchani's two Karol garrisons kill alike per garrison Marksman per turn only with the tiles, 0.219 in
  B00002 and 0.213 in B00008; the scaled counts give 0.319 for B00008.
- I8: the class-labelled participant rows match the bars, for example B00004 attacker visible 457,388 Infantry, 91,476
  Lancers and 365,912 Marksmen against bars of 867,921, 175,231 and 736,660. A Meridian Phalanx row appears exactly when a
  position-2 bar exists; B00002 defender has neither. The icon-matched groups of B00008 to B00013 put Indomitable Wall,
  Meridian Phalanx and Starfire at positions 1, 2 and 3 on all 12 sides. B00021's starting garrison equals B00002's
  garrison survivors by class to within 8 troops: Infantry 587,491 against 587,499, Marksmen 246,816 against 246,823.
- I9: B00011 against B00017 in the first replay: classes 62-8-31 from scaling against 45-14-41 from the composition
  panel, FC 10 by default against 9, rally joiners 2 against 4; the production run with the rally's joiners off gave 0
  against 100 percent. With the tiles both captures now read 45-14-41 for the rally and 61-6-34 for the garrison, and
  that run gives 97 and 100. They still differ in the joiners each capture shows and in the rally's Starfire level, 9
  and 5. B00009 against B00013: rally joiners 4 against 3; the class counts now agree.
- I11: GAME_RULES 6g, 2026-07-03.
- I13: section 4.1. The clocks give B00002 14 turns, not 12; B00004 and B00020 10 to 11, not 9; B00003, B00005 and B00008
  16 to 17, not 15; B00015 12 to 13 and B00016 40 to 41, where the production analysis found no counter.
- I14: SIDE_TOTALS.csv. B00021's garrison, 834,307 troops, equals B00002's garrison survivors by class to within 8 troops,
  one second later. B00006's garrison, 1,414,698, equals B00005's garrison survivors exactly, in the same second. The
  start counts the engines use are therefore right; whether anything else carries over between the two fights is OPEN.
- I15: SIDE_TOTALS.csv: losses plus injured, divided by troops minus survivors, is 0.3500 to 0.3501 on all 50 sides. On
  the fully visible sides the participants' Kills sum exactly to the enemy's losses plus injured and not to its
  casualties: B00003 attacker 145,066 (enemy casualties 414,429); B00009 and B00013 defender 568,608 (1,624,555); B00018
  attacker 77,425 (221,190); B00023 attacker 647,343 (1,849,516).

## 4. What the reports' counters say

These are facts any engine has to reproduce. The counters are the Triggered values on the Battle Details screens
(SKILLS.csv for captain skills, TROOP_SKILL_COUNTERS.csv for troop skills).

### 4.1 Battle length

An every-N-turns skill fires at the end of each cycle: N turns, 2N turns, and so on. Read that way, the clocks give one
consistent battle length in all 14 battles that carry two or three of them.

Table 4. Turn clocks

| Battle | Aisling S2 firings | Ursar S2 firings | Hank S3 firings | Turns low | Turns high |
|---|---|---|---|---|---|
| B00002 | 4 | 7 | 3 | 14 | 14 |
| B00003 | 5 | 8 | none | 16 | 17 |
| B00004 | 3 | 5 | 2 | 10 | 11 |
| B00005 | 5 | 8 | none | 16 | 17 |
| B00006 | 7 | 10 | none | 21 | 21 |
| B00007 | 5 | 7 | none | 15 | 15 |
| B00008 | 5 | 8 | 4 | 16 | 17 |
| B00009 | 22 | 34 | none | 68 | 68 |
| B00010 | 3 | 4 | 2 | 9 | 9 |
| B00011 | 7 | 11 | none | 22 | 23 |
| B00012 | 6 | none | none | 18 | 20 |
| B00014 | 15 | none | none | 45 | 47 |
| B00015 | none | 6 | none | 12 | 13 |
| B00016 | none | 20 | none | 40 | 41 |
| B00018 | 3 | none | 2 | 9 | 11 |
| B00019 | 5 | none | 3 | 15 | 15 |
| B00020 | 3 | 5 | 2 | 10 | 11 |
| B00021 | 7 | none | 5 | 21 | 23 |
| B00022 | 14 | none | none | 42 | 44 |
| B00023 | 20 | none | none | 60 | 62 |
| B00024 | 16 | none | none | 48 | 50 |
| B00025 | 20 | none | none | 60 | 62 |
| B00026 | 23 | none | none | 69 | 71 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| F1 | Every-N-turns clocks fire at the end of each cycle, and the clocks without a damage packet of their own run to the end of the battle on both sides | all in Table 4 | report | SUPPORTED | Note 3 |

Evidence for F1: SKILLS.csv. B00006: Ursar S2 10 and Aisling S2 7 meet only at 21 turns with end-of-cycle firing; firing
from turn 1 gives 19 to 20 against Aisling's 21 to 23. The same holds in B00007 (Ursar 7, Aisling 5) and B00010 (Ursar 4,
Aisling 3). Firing Hank S3 from turn 1 leaves no common turn with the other clocks in B00002, B00004, B00010, B00018,
B00019, B00020 and B00021. A first Hank S3 firing on turn 3, the offset GAME_RULES 6u measured for Ahmose, gives 11 to 14
turns in B00019 against Aisling's 15 to 17 and is rejected. Clocks run to the end on losing sides: Aisling S2 is equal on
both sides of B00012, B00014 and B00022 to B00026, and Ursar S2 is 6 on both sides of B00015.

### 4.2 Which class stopped first

Some captain and troop skills count only while their class attacks. Read that way, their counts date when a class made
its last attack.

Table 5. Marksmen dated by Aisling S3, every losing side with Aisling

| Battle | Losing side | Aisling S2 | Aisling S3 | Marksmen last attack turn low | Marksmen last attack turn high | Battle turns high | Stop percent of battle | Label |
|---|---|---|---|---|---|---|---|---|
| B00009 | KRS garrison | 22 | 10 | 30 | 32 | 68 | 46 | SUPPORTED |
| B00012 | UNI rally | 6 | 4 | 12 | 14 | 20 | 68 | SUPPORTED |
| B00014 | 191 garrison of choppie's city | 15 | 13 | 39 | 41 | 47 | 87 | SUPPORTED |
| B00022 | 191 garrison of Marty | 14 | 6 | 18 | 20 | 44 | 44 | SUPPORTED |
| B00023 | 191 garrison of Marty | 20 | 7 | 21 | 23 | 62 | 36 | SUPPORTED |
| B00024 | 191 garrison of Marty | 16 | 9 | 27 | 29 | 50 | 57 | SUPPORTED |
| B00025 | 191 garrison of Marty | 20 | 6 | 18 | 20 | 62 | 31 | SUPPORTED |
| B00026 | 191 garrison of Marty | 23 | 9 | 27 | 29 | 71 | 40 | SUPPORTED |

Table 6. Lancers dated by Ursar S3 and Infantry bounded by Hank S2

| Battle | Side | Result | Ursar S2 | Ursar S3 | Lancers last attack turn at most | Hank S2 | Hank Infantry attacks at least | Hank Infantry attacks at most | Turns low | Turns high | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | 191 rally | lost | 7 | 3 | 7 | 2 | 10 | 14 | 14 | 14 | |
| B00003 | 191 rally | lost | 8 | 4 | 9 | none | none | none | 16 | 17 | |
| B00004 | 191 rally | lost | 5 | 3 | 7 | 2 | 10 | 14 | 10 | 11 | |
| B00005 | 191 rally | lost | 8 | 3 | 7 | none | none | none | 16 | 17 | |
| B00006 | 191 rally | lost | 10 | 4 | 9 | none | none | none | 21 | 21 | |
| B00007 | 191 rally | lost | 7 | 3 | 7 | none | none | none | 15 | 15 | |
| B00008 | 191 rally | lost | 8 | 3 | 7 | 3 | 15 | 19 | 16 | 17 | |
| B00009 | 191 rally | won | 34 | 6 | 13 | none | none | none | 68 | 68 | |
| B00010 | 191 rally | lost | 4 | 1 | 3 | 1 | 5 | 9 | 9 | 9 | |
| B00011 | 182 rally | lost | 11 | 9 | 19 | none | none | none | 22 | 23 | |
| B00015 | 182 rally | lost | 6 | 3 | 7 | none | none | none | 12 | 13 | |
| B00015 | 191 garrison | won | 6 | 6 | 13 | none | none | none | 12 | 13 | Lancers survived |
| B00016 | 191 garrison | lost | 20 | 9 | 19 | none | none | none | 40 | 41 | |
| B00018 | 191 rally | lost | none | none | none | 1 | 5 | 9 | 9 | 11 | Note 3 |
| B00019 | 191 rally | lost | none | none | none | 2 | 10 | 14 | 15 | 15 | |
| B00020 | 191 rally | lost | 5 | 4 | 9 | 2 | 10 | 14 | 10 | 11 | |
| B00021 | 191 rally | lost | none | none | none | 4 | 20 | 24 | 21 | 23 | |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| F2 | On every winning side with Aisling her S3 count equals her S2 count; on every losing side with Aisling it is lower | 20 winning sides; 8 losing sides in Table 5 | report | OBSERVED | |
| F3 | Aisling S3 counts only while her side's Marksmen attack, so its count dates the side's last Marksman attack; her S2 runs on the turn clock | Table 5 | report | SUPPORTED | Note 6, Note 7 |
| F4 | Ursar S3 counts only while his side's Lancers attack; on 13 of 14 Ursar sides it stopped before the end, which puts the Lancers' last attack no later than Table 6 says | Table 6 | report | SUPPORTED | Note 6, Note 8 |
| F5 | Hank's Infantry did not always attack to the end: in B00019 it stopped by turn 14 of 15 | B00019, B00018 | report | OBSERVED | Note 9 |
| F6 | On the losing Ursar rallies the Lancers stopped first and the Marksmen fired to near the end; on the losing Aisling sides the Marksmen stopped mid-battle, and on Marty's garrison the Lancers had stopped early as well | Tables 5 and 6 | report | SUPPORTED | Note 6 |

Evidence:

- F2: SKILLS.csv, Aisling S2 and S3 Triggered. Losing sides: B00009 defender 22 and 10; B00012 attacker 6 and 4; B00014
  defender 15 and 13; B00022 defender 14 and 6; B00023 defender 20 and 7; B00024 defender 16 and 9; B00025 defender 20
  and 6; B00026 defender 23 and 9. Screenshot B00023 S0010, read directly: defender S2 20, S3 7, S3 Kills 108,618;
  attacker S2 20, S3 20, S3 Kills 227,797. It is not an OCR error.
- F3: Crystal Gunpowder is a Marksman troop skill with a Kills value of its own. On the 8 sides of Table 5 it shows 58
  triggers in total, against about 58 to 60 expected if it stops when S3 dates the Marksmen and about 122 to 125 if it
  runs the whole battle (rate 30 percent nominal, or 0.292 a turn measured on winning Aisling sides). The Gunpowder Kills
  per trigger are side-scale (B00002 defender 14,680), which rules out a reading tied to the captain's own Marksmen only.
  S2 never shows Kills (a dash in all 50 SvS rows); its extra damage rides on the normal hit, and its second half is a
  cut on the enemy's damage.
- F4: SKILLS.csv, Ursar S2 and S3. B00015 defender is the only side where S3 equals S2 (6 and 6); its visible Lancers kept
  40,531 of 40,531. Crystal Lance, a Lancer troop skill with its own Kills, shows 15 triggers on the 11 Ursar-dated sides
  with a read row, against 15 to 22 expected if the Lancers stopped when S3 says and 29 to 42 if they lived all battle.
- F5: SKILLS.csv, B00019 attacker Hank S2 2 (screenshot S0007 checked), in a battle of 15 turns (Aisling S2 5 on S0008,
  Hank S3 3). Hank S2 counts every 5 Infantry attacks, so 2 means at most 14 attacks. B00018 attacker Hank S2 1 means at
  most 9 attacks, which fits its 9 to 11 turns only if the battle lasted 9 turns or the Infantry stopped early.
- F6: across the 14 losing Viveca rallies the Marksman counters ran at whole-battle rates: Viveca S2 39 against 42.3
  expected and Gunpowder 71 against 63.5, over 211.5 battle turns. Marty's garrison: Crystal Lance 1, 3, 1, 2 and 2 in
  B00022 to B00026 over 43 to 70 turns, against 6.5 to 10.5 expected for Lancers alive all battle. On the losing Aisling
  sides no Infantry counter exists, so "the Infantry fought on" there follows only from the other classes having
  stopped.

### 4.3 Survivors by class on the winning sides

Table 7. Winning sides with visible Lancers

| Battle | Winner | Lancer share percent | Lancers kept percent | Infantry kept percent | Marksmen kept percent | Enemy all-enemy burst | Enemy burst firings |
|---|---|---|---|---|---|---|---|
| B00003 | garrison | 6.0 | 0 | 84 | 78 | Viveca S2 | 4 |
| B00005 | garrison | 8.8 | 55 | 76 | 85 | Viveca S2 | 3 |
| B00006 | garrison | 6.3 | 0 | 48 | 54 | Viveca S2 | 4 |
| B00007 | garrison | 0.5 | 0 | 77 | 60 | Viveca S2 | 4 |
| B00009 | rally | 10.0 | 0 | 8 | 12 | Aisling S3 | 10 |
| B00011 | garrison | 5.5 | 0 | 66 | 33 | Viveca S2 | 3 |
| B00012 | garrison | 13.3 | 46 | 76 | 82 | Aisling S3 | 4 |
| B00014 | rally | 6.8 | 0 | 28 | 32 | Aisling S3 | 13 |
| B00015 | garrison | 20.0 | 100 | 77 | 87 | Viveca S2 | 0 |
| B00016 | rally | 7.2 | 100 | 71 | 68 | Viveca S2 | 0 |
| B00022 | rally | 12.0 | 19 | 60 | 67 | Aisling S3 | 6 |
| B00023 | rally | 6.7 | 0 | 52 | 77 | Aisling S3 | 7 |
| B00024 | rally | 2.3 | 0 | 41 | 66 | Aisling S3 | 9 |
| B00025 | rally | 7.0 | 0 | 58 | 68 | Aisling S3 | 6 |
| B00026 | rally | 4.7 | 0 | 48 | 70 | Aisling S3 | 9 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| F7 | On every winning side that faced enemy all-enemy bursts, the Lancers were the class with the lowest survival; the two winners that kept all their Lancers faced no such burst | Table 7 | report | OBSERVED | Note 5, Note 27 |

Evidence for F7: PARTICIPANT_CLASS_ROWS.csv, visible participants; SKILLS.csv for the enemy bursts. Lancers kept 0
percent on 10 of the 15 sides. The two winners at 100 percent, B00015 garrison and B00016 rally, faced an enemy Viveca S2
of 0 and no enemy Aisling; B00015's Lancers were 20 percent of the side, not a thin group. Losing sides were wiped in
every class, so they carry no class order. Infantry was the wiped class on a winning side only once, B00008's KRS
garrison, which is the normal front-first outcome.

### 4.4 How big the all-enemy bursts are

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| F8 | One captain burst, Aisling S3 or Viveca S2, carries 13.7 to 58.7 percent of its side's Kills wherever it fired | all 44 sides where one fired | report | OBSERVED | Note 19 |
| F9 | The Kills credited to the enemy's bursts before a back class stopped are far too few to have killed that class if a burst splits in proportion to class size; for the Marksman classes they are too few even if every credited casualty was a Marksman | Table 5 sides; B00005, B00008, B00010 Lancers | report | SUPPORTED | |
| F10 | What exactly reaches the back classes on a burst turn: the whole lifted Marksman attack against every class, an equal split, or a full packet per class | all | report | OPEN | |

Evidence:

- F8: SKILLS.csv Kills divided by the enemy's losses plus injured. Aisling S3 carries 28.3 to 58.7 percent on every
  Aisling side; Viveca S2 carries 13.7 (B00019) to 57.2 percent. Kills per firing: Aisling S3 9,148 to 84,035, Viveca
  S2 11,476 to 72,028, Ursar S3 715 to 3,964. One Viveca S2 firing in B00004 took 72,028 Kills, 35 percent of that
  rally's Kills (screenshot S0010 read directly); large, not odd at this scale.
- F9: casualties per burst firing are the enemy's S3 Kills divided by firings and by 0.35. Marty's garrison Marksmen
  needed 127 to 222 percent of the credited casualties of the enemy S3 firings before they stopped (B00023: 417,108
  Marksmen against 227,797 credited casualties in 7 firings); B00012 attacker 131 percent; B00014 defender 79 percent.
  The Lancers of the Ursar-led rallies needed 28 to 74 percent. An equal three-way split would cover most of those Lancer
  rows, so the Lancer case is firm only for B00010, B00008 and B00005 (74, 53 and 51 percent).
- F10: Incandescent Field, a Lancer troop skill that rolls when the Lancers are attacked, shows 6 triggers over the 116.5
  Lancer turns of the Ursar-dated sides. That is about 5.4 expected for one hit per enemy burst and about 58 for normal
  hits spread over the classes. The match holds only if it rolls on burst hits, which is unknown, and the FC9 Lancers of
  B00002 and B00006 carry Incandescent Field I at 10 percent, not 15. The counters cannot tell the three readings apart.

### 4.5 Troop skills without a Kills value of their own

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| F11 | Volley and Ambusher sometimes keep counting after their class is gone and sometimes stop; no single rule fits | listed below | report | OPEN | |
| F12 | On classes alive to the end the troop skills roll above or below their nominal chances: Crystal Lance 0.213 a turn, Volley 0.129, Ambusher 0.183 | all | report | OBSERVED | |

Evidence:

- F11: B00009 attacker Ambusher 13 although Ursar S3 puts the Lancers' last attack by turn 13 of 68; the probability of
  13 if Ambusher stopped with the Lancers is below one in a billion, but B00009's Crystal Lance row is unread. B00023,
  B00024 and B00026 defenders show Volley 9, 9 and 10 after their Marksmen stopped at turn 21 to 29, which rejects
  stopping. B00009 defender Volley 2 in 68 turns (probability 0.005 if it kept rolling), B00022 defender 1 in 43 (0.02)
  and B00025 defender 3 in 61 (0.04) reject continuing. B00016 defender Volley 8 beside Gunpowder 1 and Viveca S2 0
  (screenshot S0008 read directly). Pooled over the Ursar-dated sides Ambusher shows 41 against 54.6 for the whole battle.
- F12: TROOP_SKILL_COUNTERS.csv on sides whose class lived to the end: Crystal Lance 28 in 131.5 turns against 15
  percent nominal; Volley 70 in 544 turns against 10 percent; Ambusher 0.183 a turn against 20 percent.

### 4.6 T12 counters and Crystal Shield

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| F13 | Indomitable Wall, Meridian Phalanx and Starfire count active members: at most 8 members and a level sum of at most 3 per member on all 50 sides; they fired on sides whose displayed class average tier is below 12 | all | report | OBSERVED | Note 21 |
| F14 | Crystal Shield rolls more often than once per enemy class attack at army scale; its rule is unknown, so it is not used as a clock | 20 of 46 sides | report | OPEN | |

Evidence:

- F13: TROOP_SKILL_COUNTERS.csv. Every level-24 row shows 8 triggers. Level 21 rows show 7 in B00002 to B00007 but 8 in
  the B00011 and B00017 defender Starfire row (screenshot), so level 21 does not mean 7. Starfire's every-5-turns ramp
  does not show in the counter: 8 in a 14-turn battle (B00002 defender), 7 in 68 turns (B00009 attacker). Fired below
  tier 12: B00002 garrison Indomitable Wall level 24 and Starfire level 24 with 8 triggers each at class average 11.9;
  B00004 garrison Indomitable Wall 9, Meridian Phalanx 8 and Starfire 14 at class averages 11.6, 10.9 and 11.7; 24 such
  rows in B00002 to B00007 at averages 10.9 to 11.9. Rows with levels exist through B00019 and member counts through
  B00026. B00016 defender Starfire shows 2 members at level 5 beside 8 members at level 24 for the other two; the same
  city showed Starfire 8 members at level 24 two minutes earlier (B00015), so this is a refilled garrison with few T12
  Marksman members or a count of members alive at the tick (screen check S6). It is not a timing clue.
- F14: B00011 defender 41 against at most 26.8 for one roll per enemy class attack plus Volleys and bursts (probability
  0.0006); B00016 defender 64 against 50.4; B00008 defender 30 against 21.2; B00012 attacker 33 against 24.0. In the lab,
  with one attacking class, the row ran 0.35 to 0.41 a turn.

### 4.7 How the battles were fought

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| F15 | The same two accounts fought each other twice with the roles swapped, and the rally won both times | B00009, B00014 | report | OBSERVED | |
| F16 | Single samples carry visible luck in the bursts | B00015, B00004, B00019, B00020 | report | OBSERVED | Note 10 |

Evidence:

- F15: REPORT_INDEX.csv. B00009 at 22:15:16: choppie's rally of 1,779,288 beat Hero Boy's garrison of 1,855,468 in 68
  turns. B00014 at 22:22:02: Hero Boy's rally of 1,855,468 beat choppie's garrison of 1,779,288 in 45 to 47 turns. The
  production engine gets both right (100 and 100 percent); the lab gets neither (2 and 0 percent). Choppie's trio changed
  between the two (Seigel, Ursar, Viveca in the rally; Seigel, Estrella, Aisling in the garrison), and so did the
  reinforcers and compositions. What this means for a role effect is OPEN (test T10).
- F16: SKILLS.csv. B00015's rally Viveca S2 never fired in 12 to 13 turns (probability about 0.07). The B00004, B00019
  and B00020 rallies fired it once.

## 5. Production engine: why its seven garrison wins are impossible

### 5.1 How the production engine fights

The third column is read from the code or from a diagnostic run (label OBSERVED); the origin column says where each
number came from.

| Id | Item | What the engine does | Origin | Label |
|---|---|---|---|---|
| PM1 | constant-rate firing | each class fires with its starting headcount until its last troop dies, so each side kills at a near-constant rate and the shorter clock loses | fitted in July 2026 | OBSERVED |
| PM2 | defender factor 0.45 | every garrison hit counts 45 percent: normal attacks, hero skills, troop procs and Volley rolls; a garrison must be more than 2.2 times as fast as the rally to win | fitted on 2026-07-08 to four July battles | OBSERVED |
| PM3 | skill factor 0.15 | every hero skill packet counts 15 percent; troop procs are not scaled | fitted on 2026-07-08 with a known Kills unit error | OBSERVED |
| PM4 | all-enemy bursts | Aisling S3 and Viveca S2 land as one packet on the enemy front and spill over in absorption order | code choice | OBSERVED |
| PM5 | Aisling S2 | its 150 percent is a packet of its own and does not lift S3 | code choice | OBSERVED |
| PM6 | T12 gate | a class gets its T12 skill only if its displayed average tier is 12.0 or more | code rule | OBSERVED |
| PM7 | toughness exponents | at these panels Defense counts to the power 1.32, Health 1.02, Attack and Lethality 1.00 | q_def 0.7 and beast-fitted terms | OBSERVED |
| PM8 | class constants | Infantry 2.70, Lancer 2.33, Marksman 1.21, front penalty 0.82, tier exponent 1.30 | fitted on beast and farm ladders | OBSERVED |
| PM9 | damage-dealt stacking | damage-dealt increases multiply: two Jessies give 1.5625 | code choice | OBSERVED |
| PM10 | speed constant 168 | one global speed for both sides; sets the battle length, not the winner | fitted on 2026-07-05 | OBSERVED |

What the rules of record say about these items. GAME_RULES 4 says combat resolves simultaneously with no first strike,
so no rule supports a defender factor (PM2); TURN_PARAMS itself calls it a suspect attacker-bias fudge. The lab measured
Aisling's burst at its stated percent lifted by S2, MEASURED at level 1 (PM3, PM5, Note 13). The lab's product law has
Attack, Lethality, Defense and Health all at exponent 1, MEASURED in GAME_RULES 6v (PM7). Damage-dealt rows add in one
pile, two Jessies 1.50, MEASURED in register row 4 (PM9).

### 5.2 Single switches

Each column switches one item for that run only, through the facade's params; nothing in the project changed. Real
winner's share, percent of 200 runs.

Table 8. Production engine, single switches

| Battle | Real winner | As is | Defender factor off | Defender factor off with live firing | T12 gate off | Skill factor 1.0 | Live firing | Rally joiners off |
|---|---|---|---|---|---|---|---|---|
| B00002 | garrison | 0 | 99 | 97 | 0 | 0 | 0 | 100 |
| B00003 | garrison | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| B00004 | garrison | 0 | 5 | 17 | 0 | 0 | 0 | 1 |
| B00005 | garrison | 100 | 100 | 100 | 99.5 | 100 | 99.5 | 100 |
| B00006 | garrison | 0 | 99 | 99 | 0 | 0 | 0 | 100 |
| B00007 | garrison | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| B00008 | garrison | 0 | 49.5 | 55 | 0 | 0 | 0 | 77 |
| B00009 | rally | 100 | 0 | 1 | 100 | 100 | 100 | 0 |
| B00010 | garrison | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| B00011 | garrison | 0 | 100 | 100 | 0 | 0.5 | 0 | 97 |
| B00012 | garrison | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| B00013 | rally | 96.5 | 0 | 0 | 100 | 81.5 | 100 | 0 |
| B00014 | rally | 100 | 0 | 0 | 100 | 100 | 99 | 0.5 |
| B00015 | garrison | 21 | 100 | 100 | 21.5 | 16 | 36 | 100 |
| B00016 | rally | 100 | 0 | 0 | 100 | 100 | 100 | 0 |
| B00017 | garrison | 0 | 100 | 99.5 | 0 | 0 | 0 | 100 |
| B00018 | garrison | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| B00019 | garrison | 69.5 | 100 | 100 | 34.5 | 97 | 58.5 | 100 |
| B00020 | garrison | 0 | 54 | 56 | 0 | 0 | 0 | 90.5 |
| B00021 | garrison | 0 | 100 | 99 | 0 | 0.5 | 0 | 100 |
| B00022 | rally | 100 | 0 | 0 | 100 | 100 | 100 | 0 |
| B00023 | rally | 9 | 0 | 0 | 100 | 37 | 16 | 0 |
| B00024 | rally | 100 | 3 | 1.5 | 100 | 100 | 100 | 0 |
| B00025 | rally | 100 | 0 | 0.5 | 100 | 100 | 100 | 0 |
| B00026 | rally | 100 | 2.5 | 54 | 100 | 100 | 100 | 94 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| P1 | The defender factor is the main single ingredient of the seven impossible garrison wins | B00002, B00006, B00011, B00017, B00020, B00021; less so B00004, B00008 | engine run | OBSERVED | |
| P2 | With the defender factor off every rally win falls to 0 to 3 percent | B00009, B00013, B00014, B00016, B00022 to B00026 | engine run | OBSERVED | |
| P3 | Live firing alone flips nothing, but with the defender factor off it flips B00026 from 2.5 to 54 percent and lifts B00004 from 5 to 17; constant-rate firing is not neutral once the factor is gone | B00026, B00004 | engine run | OBSERVED | |
| P4 | Joiners are a symmetric lever, not the cause: the rally's joiners off flips B00002, B00006, B00011, B00017, B00020 and B00021 to 90 to 100 percent and B00008 to 77, but also 8 of 9 rally wins to the loser; the garrison's joiners off loses every called garrison win except B00010, B00012 and B00018 | all | engine run | OBSERVED | Note 2 |

### 5.3 No single defender factor works

Table 9. Defender factor sweep, everything else as is; real winner's share, percent

| Battle | Real winner | 0.45 | 0.55 | 0.65 | 0.75 | 0.85 | 0.95 | 1.0 |
|---|---|---|---|---|---|---|---|---|
| B00002 | garrison | 0 | 0 | 13 | 49.5 | 85.5 | 96.5 | 99 |
| B00004 | garrison | 0 | 0 | 0 | 0 | 0 | 1 | 5 |
| B00006 | garrison | 0 | 0 | 7.5 | 51 | 83 | 98.5 | 99 |
| B00008 | garrison | 0 | 0 | 0.5 | 7 | 26 | 41.5 | 49.5 |
| B00009 | rally | 100 | 97.5 | 69.5 | 17.5 | 3 | 0.5 | 0 |
| B00011 | garrison | 0 | 21 | 87 | 99.5 | 100 | 100 | 100 |
| B00013 | rally | 96.5 | 42.5 | 5 | 0.5 | 0 | 0 | 0 |
| B00014 | rally | 100 | 90 | 32.5 | 5.5 | 1 | 0 | 0 |
| B00015 | garrison | 21 | 83 | 100 | 100 | 100 | 100 | 100 |
| B00016 | rally | 100 | 98 | 42.5 | 3 | 0 | 0 | 0 |
| B00017 | garrison | 0 | 10.5 | 76 | 98 | 100 | 100 | 100 |
| B00019 | garrison | 69.5 | 97.5 | 99.5 | 100 | 100 | 100 | 100 |
| B00020 | garrison | 0 | 0 | 0.5 | 4 | 18.5 | 42.5 | 54 |
| B00021 | garrison | 0 | 2.5 | 46.5 | 92.5 | 98.5 | 99.5 | 100 |
| B00022 | rally | 100 | 99.5 | 51 | 1 | 0 | 0 | 0 |
| B00023 | rally | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| B00024 | rally | 100 | 100 | 100 | 96 | 63 | 14.5 | 3 |
| B00025 | rally | 100 | 100 | 100 | 35 | 0 | 0 | 0 |
| B00026 | rally | 100 | 100 | 100 | 100 | 76.5 | 13 | 2.5 |

B00003, B00005, B00007, B00010, B00012 and B00018 are 100 at every value. At every value tested at least four captures
sit at or below 2.5 percent. B00023 is 0 from 0.55 up, and B00004 never exceeds 5. The sweep is a sensitivity reading
only, never a proposed value.

### 5.4 Why these seven and not the other garrison wins

The race margin is the number of turns the rally needs to wipe the garrison divided by the turns the garrison needs to
wipe the rally; above 1 the garrison wins the race. The real margin reads the report totals the same way (Note 10).

Table 10. Race margins

| Battle | Real winner | Garrison lost percent | Real margin | Engine margin as is | Engine margin defender factor off |
|---|---|---|---|---|---|
| B00002 | garrison | 43.5 | 2.30 | 0.54 | 1.24 |
| B00003 | garrison | 22.7 | 4.41 | 1.35 | 3.00 |
| B00004 | garrison | 35.7 | 2.80 | 0.38 | 0.84 |
| B00005 | garrison | 22.6 | 4.43 | 1.31 | 2.90 |
| B00006 | garrison | 52.4 | 1.91 | 0.60 | 1.26 |
| B00007 | garrison | 28.7 | 3.48 | 1.33 | 2.84 |
| B00008 | garrison | 84.8 | 1.18 | 0.45 | 0.99 |
| B00010 | garrison | 14.7 | 6.78 | 3.77 | 8.15 |
| B00011 | garrison | 49.0 | 2.04 | 0.74 | 1.64 |
| B00012 | garrison | 25.8 | 3.88 | 2.45 | 5.35 |
| B00015 | garrison | 14.6 | 6.84 | 0.95 | 1.93 |
| B00017 | garrison | 49.0 | 2.04 | 0.70 | 1.58 |
| B00018 | garrison | 14.3 | 6.98 | 2.00 | 4.17 |
| B00019 | garrison | 19.4 | 5.16 | 1.03 | 2.19 |
| B00020 | garrison | 38.9 | 2.57 | 0.44 | 0.97 |
| B00021 | garrison | 39.6 | 2.53 | 0.66 | 1.47 |
| B00009 | rally | 100 | 0.91 | 0.65 | 1.30 |
| B00013 | rally | 100 | 0.91 | 0.79 | 1.60 |
| B00014 | rally | 100 | 0.73 | 0.74 | 1.51 |
| B00016 | rally | 100 | 0.29 | 0.68 | 1.47 |
| B00022 | rally | 100 | 0.43 | 0.69 | 1.39 |
| B00023 | rally | 100 | 0.42 | 0.98 | 1.95 |
| B00024 | rally | 100 | 0.49 | 0.56 | 1.12 |
| B00025 | rally | 100 | 0.42 | 0.59 | 1.30 |
| B00026 | rally | 100 | 0.45 | 0.50 | 1.07 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| P5 | The impossible garrison wins are the narrow ones: the garrison lost 35.7 to 84.8 percent in them and 14.3 to 28.7 percent in the called ones | B00002, B00004, B00006, B00008, B00011, B00020, B00021 against B00003, B00005, B00007, B00010, B00012, B00018, B00019 | report and engine run | OBSERVED | Note 10 |
| P6 | Within the garrison wins the engine's margin follows the real one in proportion but at about 0.28 of it; within the rally wins the engine does not order them at all | all | engine run | OBSERVED | Note 10 |
| P7 | B00015 is the exception to P5: a wide garrison win the engine squeezes like B00004; its rally's Viveca S2 never fired | B00015 | report and engine run | OBSERVED | Note 10 |

Evidence for P6: over the 15 distinct garrison wins, log engine margin on log real margin has slope 0.96 with
correlation 0.75, the engine sitting at about 0.28 of the real margin; over the 8 distinct rally wins, slope -0.01 with
correlation -0.01. The rally wins form one misplaced, unordered cluster (engine 0.50 to 0.98 against real 0.29 to
0.91). An earlier reading of the same numbers, that the engine is "too
flat", came from pooling the two groups and is withdrawn.

### 5.5 The all-enemy bursts are credited far too little

Table 11. One firing as a share of its own side's average Kills per turn

| Burst or proc | Sides | Report low | Report high | Engine as is low | Engine as is high | Engine at face value low | Engine at face value high |
|---|---|---|---|---|---|---|---|
| Aisling S3 on winning sides | 20 | 0.85 | 1.64 | 0.014 | 0.030 | 0.09 | 0.20 |
| Aisling S3 on losing sides | 8 | 2.05 | 4.13 | 0.008 | 0.024 | not reported | not reported |
| Viveca S2 on rallies | 15 | 1.14 | 3.12 | 0.035 | 0.055 | 0.23 | 0.37 |
| Ursar S3 | 13 | 0.05 | 0.24 | 0.011 | 0.026 | 0.07 | 0.17 |
| Crystal Gunpowder | 12 | 0.14 | 0.31 | 0.15 | 0.24 | 0.15 | 0.24 |

Table 12. Aisling S3 of the garrison, Kills per firing, in the production-impossible battles

| Battle | Report firings | Report | Engine as is | Engine skill factor 1.0 | Engine defender factor off, skill factor 1.0, every-class bursts |
|---|---|---|---|---|---|
| B00002 | 4 | 60,005 | 445 | 3,312 | 24,426 |
| B00004 | 3 | 80,646 | 656 | 4,353 | 34,659 |
| B00006 | 7 | 49,384 | 493 | 3,235 | 33,305 |
| B00008 | 5 | 58,624 | 813 | 5,548 | 34,176 |
| B00011 | 7 | 41,877 | 308 | 2,114 | 22,312 |
| B00017 | 7 | 41,877 | 338 | 2,466 | 24,336 |
| B00020 | 3 | 84,035 | 800 | 5,540 | 31,000 |
| B00021 | 7 | 42,568 | 356 | 2,647 | 23,060 |

The engine columns of B00008 and B00011 come from the first replay's class counts; they were not re-run. The report
column is unaffected, and the gap of about 50 to 150 times does not rest on those two rows.

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| P8 | The engine credits one Aisling S3 firing 50 to 150 times less than the reports and one Viveca S2 firing 9 to 35 times less | 15 Aisling garrisons and 15 Viveca sides of the production run | report and engine run | OBSERVED | Note 11, Note 12 |
| P9 | At face value the single-target burst Ursar S3 and the troop proc Crystal Gunpowder are in proportion to their side's turn; the shortfall sits on the two bursts worded all enemy troops, which are also the only Marksman-class hero bursts | all | report and engine run | OBSERVED | Note 12 |
| P10 | Read as hitting every alive enemy class at face value, Viveca S2 lands at 0.53 to 1.69 of the reports, median 0.73, and Aisling S3 stays 1.45 to 2.74 times short, median 1.88 | the production run's burst tables | engine run | OBSERVED | Note 12 |
| P11 | Aisling S2 lifts S3 times 1.30 at level 1 | Mr Garvey instrument | lab battle | MEASURED | Note 13 |
| P12 | At level 5 the lift would be times 2.5, which would bring the every-class Aisling S3 to about 0.58 to 1.10 of the reports, median about 0.75, level with Viveca S2 | every Aisling battle | arithmetic | ASSUMED | Note 13 |
| P13 | As a verdict switch the every-class reading, run without the lift, changes few verdicts | B00023, B00024 | engine run | OBSERVED | |

Evidence:

- P8 and P9: SKILLS.csv against the production run (20 runs). In absolute Kills per firing the face-value engine
  over-credits Ursar S3 1 to 3 times: B00002 report 1,049 against 3,431; B00020 3,964 against 6,929. Gunpowder Kills per
  trigger follow the engine's mis-rated side output: rally B00002 4,044 in the report against 8,752 in the engine,
  garrison B00002 14,680 against 4,428.
- P10: the every-class column of the production run (200 runs). Viveca S2 lands at 0.53 (B00005) to 1.69 (B00010) of the
  reports.
- P13: B00023 goes from 37 to 77 percent with skill factor 1.0; B00024 from 29.5 to 47 percent with the defender factor
  off, the T12 gate off and skill factor 1.0. The lift was never run as a switch.

### 5.6 The T12 gate

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| P14 | The gate switches off T12 skills that the reports show firing | B00002, B00004, B00011, B00017, B00020, B00021, B00012, B00009 and most rallies | report and engine code | OBSERVED | |
| P15 | Removing the gate alone flips no garrison win, because it gives the rallies their T12 back too; with the defender factor off it helps B00020 and B00004 and hurts B00008 | B00019, B00023, B00020, B00004, B00008 | engine run | OBSERVED | |
| P16 | Whether a T12 skill on a mixed-tier side acts at the full recorded level | all | report | OPEN | |

Evidence:

- P14: `construct.t12_levels` sets the level to the stack if the class tier is at least 12, else 0. Switched off although
  firing in the report (F13): B00002 garrison Indomitable Wall 24 and Starfire 24 at 11.9; B00004 garrison all three at
  11.6, 10.9 and 11.7; B00011 and B00017 garrison Starfire 21 at 11.9; B00020 garrison Indomitable Wall 24 and Starfire
  24 at 11.8; B00021 garrison the same two at 11.9; B00012 garrison Indomitable Wall 21, Meridian Phalanx 17 and Starfire
  20; B00009 rally Starfire 20 and Meridian Phalanx 21. The gate keeps the B00004 rally's Indomitable Wall 12 at Infantry
  average 12.0.
- P15: gate off: B00019 69.5 to 34.5 percent, B00023 9 to 100. With the defender factor off: B00020 54 to 83.5, B00004 5
  to 10.5, B00008 49.5 to 36.

### 5.7 Fitted items never switched

The toughness exponent (PM7) and the class constants (PM8) were not switched in any diagnostic. B00004's squeeze runs
through both: Hendrik's 25 percent and Ursar S2's 30 percent Defense cuts act through the 1.32 Defense exponent. Running
those two switches is the first diagnostic to make before any B00004 theory (section 7).

### 5.8 How much a Marksman kills against an Infantry

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| P17 | Per troop a Marksman kills about 18 times an Infantry in the reports, but most of that is burst Kills credited to the Marksman rows; without Aisling S3, Viveca S2 and Gunpowder Kills the ratio is about 5.5, close to the engine's 3.9 to 5.1 | 45 sides | report and engine run | OBSERVED | Note 5 |

Evidence for P17: PARTICIPANT_CLASS_ROWS.csv, visible rows, coverage-scaled: per-side median Marksman over Infantry
Kills per troop 18.1 (49 sides, totals 0.558 against 0.034). With each side's Aisling S3, Viveca S2 and Gunpowder Kills
removed, about 5.5 (45 sides). The engine as is gives 3.9, and 5.1 with the defender factor off, the T12 gate off and
skill factor 1.0. So this repeats P8 and is not a separate per-troop gap.

### 5.9 Switches combined

Table 13. Production engine with the defender factor off plus further switches; real winner's share, percent

| Battle | Real winner | Defender factor off | Plus T12 gate off | Plus T12 gate off and skill factor 1.0 | Plus T12 gate off, skill factor 1.0 and live firing |
|---|---|---|---|---|---|
| B00002 | garrison | 99 | 100 | 100 | 100 |
| B00004 | garrison | 5 | 10.5 | 27.5 | 42 |
| B00006 | garrison | 99 | 94.5 | 99.5 | 100 |
| B00008 | garrison | 49.5 | 36 | 67.5 | 64.5 |
| B00011 | garrison | 100 | 100 | 100 | 100 |
| B00017 | garrison | 100 | 100 | 100 | 100 |
| B00020 | garrison | 54 | 83.5 | 95 | 96 |
| B00021 | garrison | 100 | 100 | 100 | 100 |
| B00009 | rally | 0 | 18.5 | 6 | 11.5 |
| B00013 | rally | 0 | 0 | 0 | 12 |
| B00014 | rally | 0 | 0.5 | 0 | 0.5 |
| B00016 | rally | 0 | 0 | 0 | 0 |
| B00022 | rally | 0 | 0 | 0 | 0.5 |
| B00023 | rally | 0 | 0 | 0 | 0 |
| B00024 | rally | 3 | 18.5 | 29.5 | 12 |
| B00025 | rally | 0 | 0 | 0 | 0 |
| B00026 | rally | 2.5 | 0 | 0 | 0.5 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| P18 | With the defender factor off, the T12 gate off and skill factor 1.0 the engine gets the garrison's survivors within 5 points in eight garrison wins, misses seven by 7 to 56 points, ends them in 5 to 13 turns against a real 9 to 21, and loses every rally win | listed below | engine run | OBSERVED | |

Evidence for P18: within 5 points: B00002, B00003, B00005, B00006, B00007, B00010, B00018, B00021. Misses include
B00004, 64.3 percent real survivors against 8.3; B00020, 61.1 against 41.0; and B00015, 85.4 against 67.7. Best rally win
29.5 percent (B00024); 47 percent only with every-class bursts added. The short battles follow from the speed constant
168, which was set with the 0.45 factor in place. B00008 reaches 86.5 percent with the defender factor off and skill
factor 1.0 (Table 2), and 67.5 percent when the T12 gate is also off.

### 5.10 The seven battles one by one

- B00002. Rally of NSR, Hank, Ursar and Viveca, 1,607,662 troops, against Solchani's KRS garrison, Seigel, Karol and
  Aisling, 1,476,648; 14 turns. The garrison lost 43.5 percent. Defender factor off: 99 percent; the rally's joiners off:
  100; T12 gate off alone: 0. The garrison's Indomitable Wall 24 and Starfire 24 fired with 8 triggers each and are gated
  off at class average 11.9. Aisling S3: 4 firings, 60,005 Kills each, 43 percent of the garrison's Kills; the engine
  credits 445 per firing.
- B00004. Rally of NSR, Hank, Ursar and Viveca, 1,779,812, against UNI Hachuling's garrison, Seigel, Estrella and
  Aisling, 1,660,844; 10 to 11 turns. The garrison lost 35.7 percent. The deepest squeeze of any battle: engine margin
  0.38 against a real 2.80. Defender factor off: 5 percent; the best of every combination tried: 42. The engine's rally
  kills 260,500 casualties per turn against a real 66,000. Section 7.
- B00006. Rally of JAMac8, Seigel, Ursar and Viveca, 1,809,100, against Solchani's KRS garrison, 1,414,698, which is
  B00005's garrison survivors one fight later; 21 turns. The garrison lost 52.4 percent. Defender factor off: 99; the
  rally's joiners off: 100. The garrison's T12 is on in the engine (all classes at 12.0). Aisling S3: 7 firings, 49,384
  each, 55 percent of the garrison's Kills; the engine credits 493.
- B00008. Rally of NSR, Hank, Ursar and Viveca, 1,779,812, against a KRS garrison of 939,170 led on Solchani's stats; 16 to
  17 turns; the garrison was 46-0-54 by its tiles. The closest real garrison win: the garrison lost 84.8 percent.
  Defender factor off: 49.5 percent; plus skill factor 1.0: 86.5; the rally's joiners off: 77 (Table 2).
- B00011 and B00017, one battle. Rally of UNI Ajeossi, Seigel, Ursar and Viveca, 1,729,980, against choppie's city
  garrison, Seigel, Estrella and Aisling, 1,483,169; 22 to 23 turns. The garrison lost 49.0 percent. Defender factor off:
  100 in both captures. The garrison's Starfire 21 is gated off at Marksman average 11.9.
- B00020. Rally of Zeus666, Hank, Ursar and Viveca, 1,742,720, against Solchani's KRS garrison, 1,385,685; 10 to 11 turns.
  The garrison lost 38.9 percent. Defender factor off: 54; plus T12 gate off: 83.5; plus skill factor 1.0: 95.
- B00021. Rally of Mari, Hank, Estrella and Viveca, 1,584,820, against Solchani's KRS garrison of 834,307, which is
  B00002's garrison survivors one second later; 21 to 23 turns. The garrison lost 39.6 percent. Defender factor off: 100.
  Indomitable Wall 24 and Starfire 24 gated off at 11.9. Aisling S3: 7 firings, 42,568 each, 54 percent of the
  garrison's Kills; the engine credits 356. The engine's rally kills 2.8 times too fast and its garrison at 0.73 of the
  real rate (Note 11).

### 5.11 What the defender factor stands in for

With the defender factor off, the losing garrisons of B00022 to B00026 kill 46,400 to 77,700 casualties per turn in the
engine against a real 12,100 to 19,100, while the KRS and UNI garrisons that won really killed 75,500 to 197,800 per
turn (Note 11). So without the factor the engine under-rates the garrisons that won and over-rates the garrisons that
lost. That is a battle-by-battle error, which a role factor cannot fix. The counters point at what differs: the losing
garrisons' Marksmen stopped mid-battle (Table 5), and a front-first engine keeps them firing to the end. The production
engine absorbs front-first like the lab (`_apply_packets_full` uses the absorption order). The back-line pattern also
appears in its impossible garrison wins, where the rally's Lancers stopped by turn 7 to 19 (Table 6), but it is not
decisive there. Whether the game has any role effect at all is OPEN (test T10).

## 6. Lab engine: why its nine rally captures are impossible

### 6.1 How the lab engine fights

The third column is read from the lab code (OBSERVED). The label column gives the status of the game rule behind it.

| Id | Item | What the lab does | Label of the rule behind it | Notes |
|---|---|---|---|---|
| LM1 | front-first absorption | each class's normal hit starts on the enemy's first live class, Infantry then Lancer then Marksman; only the excess beyond that class's last troop flows on, in the same turn | ASSUMED | Note 22 |
| LM2 | all-enemy bursts | Aisling S3 and Viveca S2 carry no target class, so they land on the struck front class inside the normal stream | OPEN | Note 23 |
| LM3 | routes to the back line | the enemy Ambusher is the only route to a side's Marksmen while its Infantry stands; once those Marksmen are gone it strikes the rearmost standing class, a route to the Lancers that is rarely reached | ASSUMED | Note 24 |
| LM4 | counters | a captain skill stays alive while any troop stands, so Aisling S3 counts every 3 turns after her Marksmen are dead and can never fall below S2 | ASSUMED | contradicted by F2 |
| LM5 | hero stat rows | own increases in one pile times the panel; enemy cuts in one divisor | ADOPTED | Note 25 |
| LM6 | tiers above T10 | a T11 or T12 stack takes the T10 rung's cells; a fractional tier is split into two stacks | ASSUMED | Note 16 |
| LM7 | pooling | beyond the measured range output grows with the square root of a class's count | ASSUMED | Note 26 |

Evidence: LM1: `engine.py` `_front_streams` lines 735 to 769, `_apply_front` lines 1277 to 1311; both sides of all 13
studied battles are in the front regime. LM2: `heroes.Channels.packets` lines 2105 to 2149; a probe of B00023 showed every
S3 packet on turns 3, 6 and 9 with no target class. LM3: `troops.TroopLayer.begin_turn` lines 414 to 421 and
`ambush_target` lines 465 to 487. LM4: `pvp_turn_engine._skill_is_alive` lines 1455 to 1461 and the turn-cadence fallback
at lines 1506 to 1511.

### 6.2 The race of the fronts

Table 14. Turn-1 read-out of the lab against the report rates; casualties inflicted per turn

| Battle | Real winner | Lab garrison front Defense | Lab rally front Defense | Lab garrison per turn | Report garrison per turn | Lab rally per turn | Report rally per turn | Lab median turns |
|---|---|---|---|---|---|---|---|---|
| B00009 | rally | 1,199 | 955 | 84,728 | 23,890 | 50,491 | 27,286 | 21 |
| B00014 | rally | 1,863 | 1,075 | 77,311 | 29,244 | 33,918 | 38,680 | 24 |
| B00016 | rally | 1,401 | 1,052 | 51,651 | 10,910 | 26,839 | 37,693 | 30 |
| B00022 | rally | 1,988 | 1,075 | 46,387 | 18,340 | 23,542 | 34,853 | 40 |
| B00023 | rally | 2,414 | 1,075 | 47,576 | 12,629 | 24,254 | 30,320 | 39 |
| B00024 | rally | 1,590 | 1,075 | 56,226 | 18,666 | 30,340 | 36,906 | 33 |
| B00025 | rally | 1,988 | 1,075 | 39,478 | 12,890 | 23,133 | 30,320 | 47 |
| B00026 | rally | 1,988 | 1,075 | 40,332 | 11,959 | 28,363 | 26,422 | 46 |
| B00002 | garrison | 1,378 | 812 | 107,177 | 123,666 | 44,978 | 49,411 | 15 |
| B00005 | garrison | 1,653 | 1,061 | 112,101 | 105,095 | 32,994 | 25,795 | 15 |
| B00012 | garrison | 1,085 | 908 | 100,892 | 90,272 | 12,974 | 24,214 | 17 |
| B00021 | garrison | 1,194 | 678 | 88,046 | 72,037 | 15,823 | 15,018 | 18 |

The report's turn counts are in Table 1.

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| L1 | In every rally win the lab's garrison front is the tougher one at turn 1 | rally wins in Table 14 | engine run | OBSERVED | Note 17 |
| L2 | In the rally wins the lab's garrison kills 2.5 to 4.7 times faster per turn than the report's garrison did, while the lab's rally kills at 0.7 to 1.9 times the report's rate; in the four lopsided controls both sides are within 0.5 to 1.3 times | Table 14 | report and engine run | OBSERVED | |
| L3 | The lab never kills a side's Lancers before its Infantry under any documented Option, and in 7 of the 8 rally wins it never kills the real loser's Marksmen before its Infantry | all | engine run | OBSERVED | |
| L4 | The reports' bursts cause 28 to 59 percent of the enemy's casualties on the 23 sides of the 13 studied battles; the lab's default credits them 5 to 12 percent | studied battles | report and engine run | OBSERVED | Note 19 |

Evidence: L1: lab one-turn read-out; for example B00023 garrison Infantry Defense times 1.70 from Gatot S1, Gisela S1 and
Estrella S2, rally Infantry Defense times 0.88 from Karol S3 divided by Estrella S1. The garrison's damage-taken divisor
also enters (B00023: 0.490 against the rally's 0.552). The Gatot and Gisela rows come from the first-four joiner pick,
but with no joiners on either side the lab still gives the rally wins only 7 of 240 runs. L2: B00023 report garrison
rate = 770,350 rally casualties over 61 turns. The lab garrison's excess is partly L3 itself: its Marksmen never die.

### 6.3 What changes the lab's verdict

Readings used below. All are diagnostics; the W readings are what-ifs (Note 14).

- Documented Options: composition hp_limited; pool scope side; pool scope stack; apply_kits False, which drops the hero
  kits.
- D1 and D3: every tier read as T10, or as T12. D4: Marksman toughness above T6 held at the measured T6 value. D2: no
  joiners on either side.
- W5: the Ambusher deals nothing. W7: every hero stat row off on both sides. W14: own stat increases off. W15: stat cuts
  off.
- W1, W2, W3: every Aisling S3 and Viveca S2 packet taken out of the front stream and landed on each standing enemy
  class, split by live count (W1), split equally (W2), or in full on every class (W3).
- W13: W3 plus D4. W19: every stream, normal hits included, split equally over the standing classes. W20: W19 plus D4.

Table 15. Lab engine: real winner's wins out of 30 runs

| Reading | B00009 | B00013 | B00014 | B00016 | B00022 | B00023 | B00024 | B00025 | B00026 | Rally total of 240 | B00002 | B00005 | B00012 | B00021 | Control total of 120 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 4 | 30 | 30 | 30 | 30 | 120 |
| hp_limited | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 4 | 30 | 30 | 30 | 30 | 120 |
| pool scope side | 0 | 0 | 0 | 2 | 0 | 0 | 3 | 0 | 20 | 25 | 30 | 30 | 30 | 30 | 120 |
| pool scope stack | 14 | 4 | 0 | 3 | 15 | 1 | 0 | 1 | 0 | 34 | 30 | 30 | 30 | 30 | 120 |
| apply_kits False | 0 | 0 | 20 | 1 | 20 | 0 | 0 | 8 | 0 | 49 | 30 | 30 | 30 | 26 | 116 |
| D1 all T10 | 4 | 0 | 0 | 4 | 5 | 0 | 0 | 2 | 0 | 15 | 30 | 30 | 30 | 30 | 120 |
| D3 all T12 | 2 | 0 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 7 | 30 | 30 | 30 | 30 | 120 |
| D4 Marksman toughness held | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 2 | 6 | 30 | 30 | 30 | 30 | 120 |
| D2 no joiners | 0 | 0 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 7 | 30 | 30 | 30 | 30 | 120 |
| W5 Ambusher deals nothing | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 2 | 5 | 30 | 30 | 30 | 30 | 120 |
| W7 no hero stat rows | 0 | 0 | 24 | 25 | 26 | 10 | 5 | 22 | 0 | 112 | 28 | 30 | 30 | 30 | 118 |
| W14 no own stat increases | 0 | 0 | 16 | 16 | 0 | 3 | 19 | 2 | 2 | 58 | 30 | 30 | 30 | 30 | 120 |
| W15 no stat cuts | 0 | 0 | 0 | 5 | 27 | 0 | 0 | 6 | 0 | 38 | 18 | 30 | 30 | 29 | 107 |
| W1 bursts split by live count | 8 | 3 | 1 | 2 | 5 | 1 | 7 | 3 | 25 | 52 | 26 | 30 | 30 | 30 | 116 |
| W2 bursts split equally | 9 | 6 | 4 | 5 | 22 | 30 | 24 | 30 | 30 | 154 | 20 | 30 | 30 | 23 | 103 |
| W3 bursts in full on every class | 13 | 10 | 10 | 8 | 28 | 30 | 30 | 30 | 30 | 179 | 22 | 29 | 30 | 27 | 108 |
| W13 W3 with Marksman toughness held | 3 | 1 | 0 | 24 | 27 | 30 | 22 | 30 | 30 | 166 | 30 | 30 | 30 | 30 | 120 |
| W19 all damage split equally | 5 | 1 | 5 | 0 | 3 | 0 | 14 | 0 | 13 | 40 | 24 | 30 | 30 | 30 | 114 |
| W20 W19 with Marksman toughness held | 5 | 1 | 15 | 5 | 25 | 30 | 28 | 29 | 30 | 167 | 27 | 30 | 30 | 30 | 117 |

The rally total counts B00009 and B00013 once, through B00009's column.

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| L5 | No documented Option makes the rally wins likely; the two best are artefacts | all rally wins | engine run | OBSERVED | |
| L6 | Where the all-enemy bursts land is the ingredient that makes the rally wins possible: W3 179 of 240, and W13 166 of 240 with all four controls kept | rally wins | engine run | OBSERVED | Note 14 |
| L7 | The default calls do not rest on the T11 and T12 extrapolation; the class-spread what-ifs do | all | engine run | OBSERVED | Note 16 |
| L8 | Removing hero stat rows flips several rally wins, but those readings delete measured rows too and shorten every battle, so they explain nothing | B00014, B00016, B00022, B00025 | engine run | OBSERVED | Note 15 |
| L9 | W13 keeps the other garrison wins except B00008 and B00004 | all garrison wins | engine run | OBSERVED | |

Evidence:

- L5: stage5 runs every battle to the 1,500-turn cap with 0.15 to 0.19 percent of the attacker lost, so the defender wins
  by the cap rule. pool scope stack gains only where a rally's fractional tier is split into T11 and T12 stacks, which
  gives the split class two square-root terms (B00009 Marksmen at 11.8: times 1.34 output); that is the split artefact
  the class scope exists to remove. The refuted pooling branch L gives 38 of 240.
- L6: W3 costs B00002 22, B00005 29 and B00021 27 of 30. W2 with the toughness held gives only 30 of 240 and W1 with it
  10 of 240; W3 with it, W13, keeps 166.
- L7: D1 15, D3 7, D4 6 of 240 with the controls at 120 of 120 and durations within 2 to 6 turns. W2 falls from 154 to
  30 when the Marksman toughness is held.
- L8: W7 shortens every battle to 15 to 33 turns against a real 42 to 71 and moves the controls' Infantry survivors 32
  points from the reports against 13 in the default. B00014 flips only under W7, W14, W16 and W17; W13 alone gives it 0
  of 30. No reading removes only the unmeasured rows (joiner Gisela and Gatot Defense 30 percent, Blanchette Lethality
  25 percent, Estrella S2).
- L9: W13 runs: B00011 29 of 30, B00010 30 of 30, B00012 30 of 30, B00015 10 of 10, B00017 10 of 10, B00004 16 of 30,
  and the other KRS garrison wins at 97 percent or more except B00008 at 24 of 30 (80 percent; 6 of 30 by default).

### 6.4 Does any reading get the class order right?

Table 16. The real loser's Marksmen wiped before its own Infantry: runs out of 30, and the median wipe turn as a percent
of the battle

| Battle | Report stop percent of battle | Default runs | W3 runs | W3 median percent | W13 runs | W13 median percent | W20 runs | W20 median percent |
|---|---|---|---|---|---|---|---|---|
| B00009 | 46 | 0 | 14 | 23 | 1 | 73 | 19 | 7 |
| B00014 | 87 | 0 | 29 | 12 | 0 | none | 25 | 10 |
| B00022 | 44 | 1 | 30 | 15 | 29 | 76 | 30 | 16 |
| B00023 | 36 | 0 | 30 | 13 | 30 | 52 | 30 | 14 |
| B00024 | 57 | 0 | 30 | 30 | 0 | none | 30 | 26 |
| B00025 | 31 | 0 | 30 | 12 | 30 | 48 | 30 | 11 |
| B00026 | 40 | 0 | 30 | 21 | 30 | 66 | 30 | 18 |
| B00012 | 68 | 4 | 30 | 33 | 13 | 88 | 30 | 32 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| L10 | No reading tested reproduces all three class facts together: thin Lancers die early, the loser's Marksmen die mid-battle, and the Infantry fights to the end, with the reports' durations | all | engine run | OBSERVED | |

Evidence for L10: W13 gets winners, durations and burst shares roughly right but kills Marksmen late (Table 16) and
Lancers late or never; it still misplaces class survivors (B00022 rally Infantry, Lancers and Marksmen kept 2, 5 and 32
percent against the report's 60, 19 and 67) and runs B00022 to 60 turns against 42 to 44. W3 kills the Marksmen too early.
W20 gets the class order but kills Marksmen at 7 to 27 percent of the battle and runs too long. Lancers before Infantry
against the Ursar clocks: the B00002 rally's Lancers stopped at 57 percent of the battle in the report; every documented
Option gives 0 runs, W13 8 runs at 78 percent, W20 30 runs at 17 percent. The B00009 winning rally's Lancers stopped at
21 percent; W1 to W3 and W13 give 0 runs.

### 6.5 Starfire's ramp and the durations

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| L11 | Under W13 the rally winners do not rest on Starfire's ramp, but the durations do | B00022 to B00026 | engine run | OBSERVED | |

Evidence for L11: W13, 10 runs, Starfire level 0 on both sides: the real winner still wins B00022 10, B00023 10, B00024
5, B00025 10 and B00026 10 of 10. Median turns stretch to 66, 84, 48, 96 and 80, against 57, 64, 39, 73 and 55 with the
ramp, and a real 42 to 44, 60 to 62, 48 to 50, 60 to 62 and 69 to 71. Starfire's ramp, 0.5 percent per level every 5
turns without a limit, is ADOPTED from the wording.

## 7. Battles neither engine explains

B00004. Production: 0 percent, best 42 percent over every combination tried. Lab: 60 percent at 50 runs, and 16 of 30
both by default and under W13 in the re-run. In the report the UNI garrison of Hachuling lost 35.7 percent and wiped
the NSR rally in 10 to 11 turns. Facts about it nobody has used yet: its special bonuses show Defender Defense 0 and
Defender Lethality 0 beside Defender Attack 15, where every other Seigel and Aisling garrison shows 15 and 15 (screen
check S7); its first four joiners are Blanchette three times and Jessie; one Viveca S2 firing took 72,028 Kills; its T12
is shallow (Indomitable Wall 9, Meridian Phalanx 8, Starfire 14) and gated off in production; it fielded 13 percent
Lancers; only 3 percent of the garrison is visible, all Marksmen. The bar order is SUPPORTED (I8), so the input is
probably right. The toughness exponent and the class constants have never been switched for it (section 5.7). OPEN.

B00009 and B00013. The one 191 rally win against a KRS garrison, 68 turns. The lab gives it at most 14 of 30 in any
reading, and that under the stack artefact: 1 of 30 by default, 13 under W3, 3 under W13 and 14 under pool scope stack
(B00013: 0, 10, 1 and 4). Here the lab over-rates both sides: its rally kills 1.85 times the report's rate and its
garrison 3.5 times. No burst-spread reading targets a two-sided over-rate. Both sides had
near-full T12 (rally Indomitable Wall 23, Meridian Phalanx 21, Starfire 20; garrison 24, 9 and 21). The lab's battles
last 18 to 25 turns against 68. The production engine calls it only through the defender factor: 0 percent with the
factor off. With B00014 it forms the role-swapped pair of F15. OPEN.

B00014. The lab gives 0 of 30 by default and under W13. It flips only under readings that delete measured stat rows too
(Note 15), so it has no admissible explanation. Production calls it as is and gives 0 with the defender factor off.
OPEN.

B00008. Production 0 as is, 49.5 percent with the defender factor off and 86.5 with the skill factor also at 1.0. Lab:
24 percent at 50 runs, 6 of 30 by default and 24 of 30 under W13. The first replay's class counts made the production
miss look worse and the lab's look better (Table 2); the rest is the same mechanisms as above.

## 8. Mechanism register

| Id | Mechanism | Engine | Battles it decides | Label | Test |
|---|---|---|---|---|---|
| M1 | a role effect between rally and garrison, which the defender factor stands in for | production | B00002, B00004, B00006, B00008, B00011, B00020, B00021 and every rally win | OPEN | T10 |
| M2 | class reach of the all-enemy bursts | both | the lab's rally wins; production burst size | OPEN | T1, T13 |
| M3 | Aisling S2's lift of S3 at level 5, measured times 1.30 at level 1 | both | every Aisling battle | OPEN | T3 |
| M4 | class-tied counters and their packets stop when the class is wiped mid-battle | both | the dating in section 4.2 | SUPPORTED | T4, T6 |
| M5 | Aisling S2's damage cut still lands after her side's Marksmen are gone | both | Marty's garrison, B00022 to B00026 | OPEN | T5 |
| M6 | normal hits reach the back classes at army scale | both | thin Lancer deaths, B00016 | OPEN | T2, T13 |
| M7 | Volley and Ambusher rolls after their class is gone | counters | the dating in Table 6 | OPEN | T6, S5 |
| M8 | Crystal Shield's roll rule | counters | none directly | OPEN | T7 |
| M9 | Marksman toughness above T6 | lab | the class-split readings | OPEN | T8 |
| M10 | joiner Defense rows on a very large Infantry panel | lab | B00014, B00022 to B00026 | ADOPTED | T9 |
| M11 | T12 skills on mixed-tier sides | production | B00002, B00004, B00011, B00020, B00021 | OPEN | T11 |
| M12 | Ambusher strike size and its Kills credit | lab | back-line reach | OPEN | T12 |
| M13 | toughness exponents and class constants | production | B00004 | OPEN | switch them first, section 5.7 |
| M14 | constant-rate firing | production | B00026 with the defender factor off | OPEN | T13 |
| M15 | one stat panel for a multi-member side | both | all | OPEN | I11 |
| M16 | anything carried over between back-to-back fights | both | B00006, B00021 | OPEN | data check DC1 |
| M17 | Starfire's unlimited ramp | both | durations of the long rally wins | ADOPTED | T13 |
| M18 | pooling normalisation and scope at army scale | lab | B00026 | ASSUMED | T13 |

## 9. Tests: setup and what each outcome means

All lab tests are Type 1 unless marked. T13 is the only test at the scale of the SvS battles.

| Test | Question | Settles | Kind |
|---|---|---|---|
| T1 | do the all-enemy bursts reach every class | M2 | lab, Type 1 |
| T2 | do normal hits reach the back classes | M6 | lab, Type 1 |
| T3 | how big is Aisling's burst at level 5 and does S2 lift it | M3 | lab, Type 1 |
| T4 | does Aisling S3 stop when her Marksmen are gone | M4 | lab, Type 1 |
| T5 | Aisling with no Marksmen | M4, M5 | lab, Type 1 |
| T6 | thin Lancers under Ursar | M4, M7 | lab, Type 1 |
| T7 | Crystal Shield's roll rule | M8 | lab, Type 1 |
| T8 | Marksman toughness above T6 | M9 | lab, Type 1 |
| T9 | joiner Defense rows on an Infantry front | M10 | lab, Type 1 |
| T10 | is there a garrison factor at all | M1 | lab, Type 1, two accounts |
| T11 | T12 skill on a mixed-tier side | M11 | lab, Type 1 |
| T12 | the Ambusher strike and its Kills | M12 | lab, Type 1 |
| T13 | army-scale distribution check | M2, M6, M14, M17, M18 | real rally, Type 2, never a fit |

T1. Do the all-enemy bursts reach every class?
- Setup: a Gatot-free killer led by Aisling, her S2 and S3 levels stated, Marksmen only. Target A: 20 T1 Infantry, 2 T1
  Lancers and 2 T1 Marksmen, no heroes. Target B: 24 T1 Infantry, the same total, as the one-class reference. Read each
  class's casualty rows, the S3 Kills row and the turn each class's last troop dies.
- If the 2 Lancers and 2 Marksmen die within the first two or three S3 firings, by about turn 9, while most of the
  Infantry stands, and S3 Kills per firing are clearly larger against A than against B: the bursts reach every standing
  class, the W3 reading. Both engines must send them to every class; in the lab that alone makes the rally wins
  possible (W13: 166 of 240).
- If no Lancer or Marksman dies before the last Infantry and S3 Kills per firing are the same against A and B: the bursts
  land on the front like normal hits. The early back-line deaths in the SvS then need another cause; go to T2 and T13.
- At these small counts front-first absorption of normal hits is already measured, so a front-first result here does
  not by itself settle the army-scale question (T13).

T2. Do normal hits reach the back classes?
- Setup: target A of T1; a killer with no burst hero and no Lancers, so no Ambusher.
- If the thin Lancers and Marksmen die well before the last Infantry: normal hits spread over the classes (the W19 kind).
- If they are untouched until the Infantry is gone: strict front-first, as the duo battles and the beast hunts recorded.

T3. How big is Aisling's burst at level 5, and does S2 lift it?
- Setup: the Mr Garvey clock instrument with two Aislings whose S3 level is the same and whose S2 levels differ (or one
  Aisling before and after an S2 upgrade); a one-class target; read S3 Kills per firing.
- If S3 Kills per firing grow with 1 plus S2's percent: the lift scales with the level, times 2.5 at level 5. The
  production engine's missing lift then explains most of the remaining shortfall of its every-class reading (P12).
- If they do not change, or change by a fixed step: the level-1 lift does not scale, and the shortfall needs another
  cause.

T4. Does Aisling S3 stop when her side's Marksmen are gone?
- Setup: an Aisling side with 1 T1 Marksman behind 10 T1 Infantry, against an enemy whose damage reaches the Marksman
  early (Ambusher Lancers). Read S2 and S3, the turn the Marksman dies and, with FC Marksmen, Crystal Gunpowder and Volley.
- If S3 stops at the Marksman's death, at the death turn divided by 3 rounded down, while S2 runs to the end: the SvS S3
  gaps date the Marksmen (F3), and both engines must stop a class-tied counter and its packet when the class is gone.
  Volley's count shows whether it keeps rolling.
- If S3 keeps pace with S2: the gaps mean something else, for example S3 counted only when it kills.

T5. Aisling with no Marksmen.
- Setup: Aisling captains an Infantry-only march against the usual Gatot target; a twin battle uses the same march with
  a non-Aisling captain.
- If S3 shows 0, S2 shows the turns divided by 3, and the Gatot target dies later than in the twin: S2's damage cut still
  lands without Marksmen, so Marty's garrisons kept that protection after their Marksmen died (M5).
- If S2 also shows 0, or S3 counts like S2, or the twin clocks are identical: S2 is tied to the Marksmen too, or neither
  is tied, or the cut needs Marksmen.

T6. Thin Lancers under Ursar.
- Setup: Ursar captain with a small Lancer group that dies early (thick Infantry front, enemy with Aisling S3), long Gatot
  clock. Read Ursar S2 and S3, Ambusher, Crystal Lance and Incandescent Field.
- If Ursar S3 and Crystal Lance stop together, Ursar S2 runs the whole battle, Ambusher keeps counting at about 0.2 a
  turn and Incandescent Field stays near 0.15 times the enemy bursts before the Lancers died: the SvS readings in F4 and
  F11 hold.
- If Ambusher stops with the Lancers, or S3 keeps pace with S2 after the Lancers are dead: those readings are wrong.

T7. Crystal Shield's roll rule.
- Setup: an Infantry-only FC10 defender against a three-class T1 attacker with no chance skills, on a Gatot clock;
  repeat with a Volley-capable attacker and with an Aisling attacker.
- If the plain fight shows about 1.125 rolls a turn and Volleys and bursts add 0.375 each: one roll per enemy class
  attack.
- If about 0.375 a turn, or clearly above 1.125: one roll per turn, or rolls per hit or per member group; the latter would
  explain B00011 defender's 1.82 a turn.

T8. Marksman toughness above T6.
- Setup: a Gatot-free Infantry dealer, one unit, known panel, against N T10 Marksmen (or T8), linear target count, no
  heroes. Compare the clock with the law's prediction under Marksman toughness 0.020 at T10 and under 0.085.
- If the clock matches 0.020: the extrapolation holds, and the class-split readings keep their effect (W2: 154 of 240).
- If the clock is near 0.085: only the full-size reading keeps the rally wins possible (W2 with the hold 30 against W13
  166 of 240).

T9. Joiner Defense rows on an Infantry front.
- Setup: a defender Infantry-only clock, Gatot-free, with 0, 1 and 2 joiner Defense rows (Gisela S1 and Gatot S1 at level
  5) on the same panel; one hero-less dealer.
- If the clocks run times 1.30 and times 1.60: the rows add in one pile and multiply the panel at face value, as the lab
  applies them, and the lab's garrison edge in B00014 and B00022 to B00026 stands.
- If the factors are much smaller: that edge shrinks (compare W14 in Table 15).

T10. Is there a garrison factor at all?
- Setup: two accounts X and Y with recorded, repeatable armies built to avoid chance: no Lancers (no Ambusher or Crystal
  Lance), troops below FC3 (no Crystal Shield or Gunpowder), captains with passive stat skills only or none, no joiners,
  no pets. Battle 1: X rallies, alone or with one fixed member, against Y's garrison, Y plus one fixed reinforcer.
  Battle 2: the same armies with the roles swapped. Read both sides' Kills, casualties and a turn counter.
- If the same army inflicts about 0.45 times as many casualties per turn when it garrisons, and the rally does far better
  in both battles: a real role effect exists, and the engines need it measured, not fitted.
- If battle 2 mirrors battle 1, the stronger army winning both with the casualties swapped: there is no role effect. The
  defender factor goes with nothing in its place, and what it stood in for lies in the class mechanics (M2, M4, M6).
- The batch's closest case is B00009 and B00014 (F15), where the rally won both ways, with too many other changes to
  decide anything.

T11. T12 skill on a mixed-tier side.
- Setup: a rally in which only some members hold T12 Infantry, with the Indomitable Wall level read from the report (for
  example 9), against a fixed Type 1 garrison; compare the garrison's casualties inflicted in turns 1 to 5 with turns 6
  to 10, with no other timed effects in play.
- If the garrison's damage is 0.6 percent times the level lower in turns 1 to 5 (5.4 percent at level 9) and steps back
  up on turn 6: the recorded level applies whatever the class average, and the production gate is wrong.
- If there is no step: the class-average gate is right, which the counters in F13 already make unlikely.

T12. The Ambusher strike and its Kills.
- Setup: a killer with only T7 or higher Lancers (Ambusher unlocked) against 10 T1 Infantry and 3 T1 Marksmen. Read the
  Ambusher row (triggers, Kills), the Lancer class Kills and the Marksman casualty rows.
- If the Marksmen lose troops while the Infantry stands, credited to the Lancer class, and the Ambusher row shows Kills 0:
  Kills 0 is a display convention and the lab's extra strike is real. Every Ambusher row in this batch shows Kills 0 with
  1 to 18 triggers, while RAW_07 showed 12,584.
- If no Marksman dies before the Infantry falls: the strike deals nothing extra (the W5 reading), or it redirects the
  normal attack, in which case the Infantry losses drop on Ambusher turns.

T13. Army-scale distribution check, Type 2, never a fit.
- Setup: a real rally against a real garrison between cooperating accounts at SvS scale, repeated 3 to 5 times with the
  same armies. The garrison is Aisling-led with a thick Infantry front and thin Lancer and Marksman groups; the rally has
  a thin Lancer group under Ursar. Keep every participant of at least one side visible. Read the class rows, Aisling S2
  and S3, Ursar S2 and S3, Gunpowder, Crystal Lance, Volley, Ambusher and the clocks. Compare the distribution of the
  dated class deaths with the lab's default and W readings; nothing is fitted.
- If the dated pattern repeats (Lancers first, Marksmen mid-battle, Infantry last): it is a property of army-scale
  fights, and the distribution picks among the class rules of M2 and M6.
- If the fights run front-first: the SvS pattern came from something those battles had, such as back-to-back rallies,
  refilled garrisons or particular joiners, and the rally wins stay unexplained.

Lower priority:
- Infantry against Marksman killing power: first check the lab engine's measured class tables. Section 5.8 shows the
  report gap mostly disappears once burst Kills are removed, so a battle is needed only if those tables leave a gap.
- Crystal Gunpowder size: a control for T1 and T3. The engine already has it in proportion (Table 11).

Data check DC1, back-to-back fights: compare B00021's garrison panel, counters and troop states with B00002's, and
B00006's with B00005's, to see whether anything besides the troop counts carries over.

Input fix: done on 2026-10-13. The replay inputs of B00008 to B00013 now come from the TROOP_GROUPS tiles, and both
engines, the production switches, the production clocks and the lab readings of those battles were re-run (Table 2).

Owner screen checks:

| Check | Battle | What to read | Why |
|---|---|---|---|
| S1 | B00011 and B00017 | attacker Starfire popup and the Lancer block of B00017 | Starfire level 9 or 5; Meridian Phalanx recorded as 2 where the screenshot shows 1 |
| S2 | B00016 | defender participant casualty columns | Note 20 |
| S3 | B00009 and B00013 | Crystal Lance and Incandescent Field rows, scrolled out of the crops | an attacker Crystal Lance near 0 to 4 supports the Ursar S3 date; near 10 means the Lancers lived most of the battle |
| S4 | B00008 | defender Ambusher, Crystal Lance and Meridian Phalanx rows | unread |
| S5 | B00009, B00022, B00025 | defender Volley rows and their column | F11 |
| S6 | B00016 | defender Starfire member count | 2 members against 8 for the other T12 rows |
| S7 | B00004 | defender special bonuses | Defender Defense 0 and Lethality 0 |
| S8 | B00024 | defender Aisling S2 and S3 | the same pattern as B00023, which was read directly |

## 10. What this corrects

- B00002 is 0 of 200 in production, not 2 of 200; with no joiners it is 1 of 200.
- The first replay read B00008 to B00013 from the visible participants; it now reads the report's own troop tiles.
  B00008's garrison is 46-0-54, B00009's 56-8-37, B00010's 58-4-38 (80,900 Lancers), B00011's rally 45-14-41 and garrison
  61-6-34, B00012's rally 52-9-39 and garrison 44-13-43. No verdict class changed (Table 2).
- The lab does not call all 16 garrison captures: B00008 24 percent, B00004 60 percent.
- B00015 and B00017 are garrison wins too; B00017 is B00011 and B00013 is B00009.
- Aisling S3 stopping early on losing sides is not an OCR error (screenshot B00023 S0010) and dates the Marksmen, as the
  Gunpowder counts show. The previous analysis argued the opposite.
- There are 8 distinct losing Aisling sides, not 7. Ursar S2's 34 firings in B00009 are on the winning side.
- The production engine is not "too flat": within the garrison wins it tracks the real margin in proportion (P6).
- Live firing does change a verdict once the defender factor is off (P3).
- The lab's 8.0-Kill Aisling burst is not "its stated percent at face value": it is the stated 24 percent lifted by S2
  times 1.30 (Note 13).
- The 18 to 1 Marksman to Infantry kill ratio is mostly burst Kills (P17).
- Register row 22 covers a class with no troops deployed; stopping when a class dies mid-battle is not measured for Sonya
  or Gordon (Note 6).
- The end-of-cycle cadence rests on these clocks, not on the older GAME_RULES line for Ahmose: GAME_RULES 6u puts
  Ahmose's first trigger on turn 4.
- B00016's Starfire member count of 2 is not a timing clue (F13).
- The lab has a route to a side's Lancers while its Infantry stands: the Ambusher's rearmost target (LM3).
- The B00002 to B00007 bar order is SUPPORTED, no longer only assumed (I8).
- The B00016 participant losses are probably real deaths, not a column shift (Note 20).

## 11. Data and OCR flags

| Flag | What was seen | Reading |
|---|---|---|
| Flag 1 | B00017 attacker Meridian Phalanx recorded as 2 | the screenshot shows 1; the 2 belongs to Incandescent Field above it |
| Flag 2 | B00011 and B00017 defender Volley recorded as empty | the screenshot has no Volley row on that side: 0 triggers |
| Flag 3 | SIDE_TOTALS name field reads Starfire for both sides of B00008 to B00013 | a skill name in the player column |
| Flag 4 | B00016 defender participant rows show losses filled and injured 0 | Note 20 |
| Flag 5 | B00009 and B00013 show different visible participant sets, 3 against 2 attacker rows | I9 |
| Flag 6 | unread rows in B00008, B00009, B00010 and B00013 | screen checks S3 and S4 |
| Flag 7 | B00004 defender special bonuses Defender Defense 0 and Lethality 0 | screen check S7 |
| Flag 8 | B00005 collector title reads Marty vs Hachuling, but the defender is Solchani of KRS with Karol | title only |
| Flag 9 | visible samples that do not represent their side | Note 5 |

## Notes

Note 1. Production runs: 200 per battle, seed 4471, params engine turn, through the facade's own construct and kernel
path; the as-is records equal `api.predict`'s on all 25 battles. Lab runs: 50 per battle in the replay; 30 per battle on
seeds 0 to 29, common to every reading, in the analysts' matrix. At 30 runs a share near 50 percent carries about 9
points of noise. One bookkeeping-only patch was used for speed in the lab matrix (the death log records counts per turn
and class); it touches no damage arithmetic and gave identical winners, turns and survivors in a check on B00002, B00014
and B00026.

Note 2. B00013 and B00017 are second captures of B00009 and B00011. The replay read them differently (I9), so their
engine numbers differ. Every count and range in this document counts each battle once.

Note 3. Turns come from the clocks of Table 4. B00018's Hank S2 count fits only 9 turns if Hank's Infantry attacked every
turn to the end (F5).

Note 4. Garrison lost percent is troops minus survivors over troops, from SIDE_TOTALS.csv.

Note 5. The visible participants are a sample of each side, and per-class survivor and kill shares assume they represent
it. Three samples clearly do not: B00025 defender (visible 575,288 Infantry, 1,911 Lancers and 1,943 Marksmen against a
77-4-19 side), B00004 defender (3 percent of the side visible, Marksmen only) and B00014 attacker (1.0 percent visible
Lancers against 6.8 percent in its composition panel).

Note 6. Register row 22 says a class-tied skill does not fire when its class has no troops. It was measured only for a
class with no troops deployed at the start (Sonya S2 and S3 in C06, Gordon S1). For a class wiped mid-battle the lab's
`heroes.py` says the reading is unmeasured. The dates in section 4.2 read the counters as stopping with their class; the
Crystal Gunpowder and Crystal Lance counts support that reading, but no lab battle fixes it.

Note 7. The S3 stop could also mean that S3 is counted only when it kills something. The batch cannot separate that from
"the Marksmen were gone".

Note 8. On Lancer classes that lived to the end Crystal Lance rolled 0.213 a turn, above its nominal 15 percent. At that
rate the Ursar-dated sides show 15 triggers against about 22 expected if the Lancers stopped when Ursar S3 says, and
about 42 if they lived all battle. So the Lancers stopped no later than the S3 date; the exact window is not confirmed.
Whether "every 2 attacks" counts the whole side's Lancers or only Ursar's own march is untested.

Note 9. Hank S2 reads "For every 5 attacks Hank's Infantry perform". Its tie to the Infantry class is ADOPTED from that
wording. If it means only Hank's own march, B00019 says only that his march's Infantry stopped before the end.

Note 10. The real margin reads the report totals through the production engine's constant-rate race, an assumed frame;
under a live-count reading the lopsided battles would show smaller margins. A single sample also carries chance: B00015's
rally Viveca S2 never fired in 12 to 13 turns (probability about 0.07), and the B00004, B00019 and B00020 rallies fired
it once.

Note 11. The production analyst's per-turn rates use Aisling S2 times 3 as the turn count, a lower bound. On the short
battles they are up to about 17 to 22 percent too high. That does not change gaps of 30 to 100 times.

Note 12. The every-class reading follows the wording "all enemy troops"; it is run as a diagnostic, not a fit. Engine
per-firing sizes are means of 20 runs (200 for the every-class column) taken from engine battles that may themselves have
the wrong winner and duration.

Note 13. GAME_RULES 6v, block of 2026-10-09: S2's kill-dash extra lifts S3's credit times 1.30 at level 1 on the Mr
Garvey instrument; the lab's 8.0 Kills per full S3 firing is 31.2 percent of a normal Marksman event, the stated 24
percent times 1.30. Level 5 is plus 150 percent, so the lift would be times 2.5 if it scales with S2's percent. That is
an extrapolation from level 1 and is ASSUMED. The about 0.58 to 1.10 in P12 applies times 2.5 to the production
every-class column.

Note 14. W1 to W3, W13, W19 and W20 are what-if readings of where bursts or hits land: ASSUMED, never fits. W13 and W20
also use the documented report-only Option g_l_hold, which holds the Marksman toughness above T6 at the measured T6 value.

Note 15. W7, W14, W16 and W17 remove measured rows together with unmeasured ones: the captain Health pile (GAME_RULES 6t)
and, in W7, the cuts covered by the measured divide rule. A reading that deletes measured rows cannot explain a battle.

Note 16. The lab's T11 and T12 cells are the T10 rung (t10_standin, report only). The T10 rung is itself partly
extrapolated: G_w Infantry 20.69 overshoots all eleven H battles by about 25 percent against the measured pair cell
16.658, and G_l Marksman 0.020 is extrapolated from 0.085 at T6, which makes a T10 Marksman 39 times softer per unit of
displayed Defense times Health than a T10 Infantry.

Note 17. The engines use the first four identified joiners in screen order. The game applies four of up to eight and does
not show which; 95 of 279 joiners are unidentified, and the B00023 garrison had 8 joiners, 4 of them unidentified. The
lab's Gatot and Gisela Defense rows in B00023 come from this pick.

Note 18. The bar icons of B00002 to B00007 are cropped; the order rests on the cross-checks in I8.

Note 19. Burst shares use Kills equal to losses plus injured (I15) and assume that a burst's Kills row splits into losses
plus injured and lightly injured in the same 35 to 65 proportion as the side totals.

Note 20. B00016 defender participants show losses filled and injured 0, for example Kanroji: losses 27,554, injured 0,
lightly injured 51,169, while the side total shows 409,380 injured. This is probably real deaths with full infirmaries,
not a column shift: the visible members' losses sum to 112,170, below the side's 124,931 deaths, and dead plus injured is
0.35 of casualties on each row.

Note 21. T12 levels are read from the report popups. The B00011 and B00017 attacker Starfire level, 9 or 5, sits in a
popup that is not in the crops (S1).

Note 22. Front-first absorption of normal hits is MEASURED in the duo regime, 1 to 10 units, and was recorded in the beast
hunts: GAME_RULES 6g notes that the beast's Lancer group took zero losses while its Infantry front stood, and that its
Marksmen lost troops only to our Ambusher bypass. Its use at rally scale, and the same-turn overflow, are ASSUMED. This
narrows the SvS anomaly to the all-enemy bursts or to effects that appear only at rally scale.

Note 23. Aisling S3's size per firing is MEASURED on the dealer side (L01 to L12) against one-class targets, which cannot
tell one class from all. Viveca S2's packet is ASSUMED.

Note 24. The Ambusher's stream, 20 percent per Lancer attack event, is MEASURED. Its strike as an extra attack by the whole
Lancer class is the owner's rule, ADOPTED, with no measured size. The rearmost target once the Marksmen are gone is
ASSUMED.

Note 25. Own increases in one pile times the panel: MEASURED for captain Health; Golden Guard in the pile SUPPORTED by
M05; ADOPTED for joiners and for Attack, Defense and Lethality. Enemy cuts in one divisor: MEASURED for Hendrik S1 in Test
E; ADOPTED for the other cut rows, among them Estrella S1, Seigel S2, Ursar S1, Elif and Ligeia.

Note 26. Beyond the measured range the lab pools each class as the square root of n times the smaller starting count. The
exponent is SUPPORTED, the normalisation ASSUMED. With side scope instead of class scope, B00026 moves to 20 of 30.

Note 27. Lancer shares in Table 7 are the replay's class counts, which since the fix are the report's own tiles,
troop bars or composition panels. The kept percentages are the visible participants' rows (Note 5).

## Sources

Data: `wos_sim/data/experiments/191v182 SvS/` (SKILLS.csv, TROOP_SKILL_COUNTERS.csv, PARTICIPANT_CLASS_ROWS.csv,
SIDE_TOTALS.csv, COMPOSITION.csv, TROOP_GROUPS.csv, REPORT_INDEX.csv, SPECIAL_BONUSES.csv, JOINER_SKILLS.csv and the
screenshots named above). Replay: `docs/svs_191v182_2026-10-10/engine_replay.py` and `engine_replay_results.json`.

Diagnostic scripts and raw outputs of this review are kept in `review_2026-10-12/scripts_and_results/` next to this
document, and the analysts' and reviewers' reports in `review_2026-10-12/analyst_reports/`; the folder's README maps
them. Paths below are relative to `scripts_and_results/`.
Production runs: `prod_engine/variants_main.json`, `variants_extra.json`, `variants_lvar.json`, `variants_svar.json`,
`clocks_main.json`, `skillkills.json`, `classkills.json`; the 2026-10-13 re-run on the corrected class counts:
`prod_engine/variants_tiles_20261013.json` and `prod_engine/clocks_tiles_20261013.json`. Lab matrix: `mx_merged6.json.gz`,
`mx_packets_results.json`, `mx_final_tables.txt`. Counter forensics: `forensics.py`, `tables.py`, `burstshare.py`, `pooled2.py`. Review re-runs with
the report's class counts and W13 checks: `critic/tiles_prod2_results.json`, `critic/tiles_prod3_results.json`,
`critic/tiles_lab_b9.json`, `critic/w13_nonkrs.log`, `critic/swap_w13_all.txt`; `critic2/w13_nosf.py` for the Starfire
check. Lab re-run on the corrected class counts: `mx_tiles_rerun_20261013.json`, `mx_tiles_rerun_b2_20261013.json`,
`mx_tiles_rerun_b3_20261013.json`.