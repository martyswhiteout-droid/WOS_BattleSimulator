# Lab tests for the eight open gaps (version 11, 2026-10-19: the last tests, on a day without the state buff)

Written with the skill `.claude/skills/WOS-BattleExperiment-Writing`. Only the section "To do" asks for anything;
everything already fought or answered is under "Done" with one line each and is NOT to be fought again. The full
round-1 test tables (version 3) are kept in
`wos_sim/data/experiments/Lab tests for the eight open gaps/sources/snapshots/test_sheet.md`. Constraints followed: no
battle attacks a city; a defender with one character is that character's encampment, and every test with joiners is
fought in the RTS headquarters (an encampment holds one character only); whales only attack with their own small march;
no permanent upgrades. Expected numbers come from `wos_sim/formula_research/gap_tests_round3_predictions.py` and
`gap_tests_round2_predictions.py`, which read the recorded reports and the troop table only.

## Words used in this sheet

| Word | Meaning |
|---|---|
| Turns | the number next to Gatot's second skill in Skill Details. It counts one per turn, so it is the length of the battle |
| Aisling kills | the kills next to Aisling's third skill in Skill Details |
| Aisling kills per firing | Aisling kills divided by the number of times her third skill fired (the count beside it) |
| Badge | the Fire Crystal number on a troop's icon. No badge means an ordinary troop. Your whale's troops all have badge 10 |
| The standard garrison | Mr Garvey 1 T1 Infantry, badge 8; A A Ron 1 T1 Infantry, badge 6; TaMouThee 1 T1 Infantry, badge 5; minimart 10 T5 Marksmen, no badge |
| The five screens | Battle Overview; troop comparison with Stat Bonuses; the Notes on Special Bonuses popup (the ! icon); Skill Details for every hero card on both sides, with every troop-skill row; Battle Details with every player's row opened |
| The state buff | the president's Lethality buff of 18 October: plus 10 points on every Lethality row, for 24 hours, the whole state |
| The RTS headquarters | the alliance building where the standard garrison defends, led by Mr Garvey; all tests with joiners are fought there |

## Rules for every session

1. Fight the standard battle first in every session that uses the RTS headquarters.
2. Capture the five screens for every battle.
3. If a side that is supposed to take no damage shows any injured, stop and send that report.
4. Where a test says "heal between battles", bring the troops back to the stated number before the next battle.

## The standard battle

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey, in the RTS headquarters |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

Latest result (17 October 11:55, no state buff): 231 turns, Aisling 77 firings and 237 kills.

---

# To do

| Session | Battles | When | Needs the whale |
|---|---|---|---|
| 5 | the standard battle, 8D again, 1E (2 battles), 1F (3 battles) | any day without a state buff | yes |
| 6 | 1G (3 battles), 3D, 8E | the same day as session 5, or another day after its own standard battle | yes |
| 7 | 1H (3 battles), 1I (3 battles) | any day | yes |
| any time | two screenshots | any day | no |

Why three battles of 18 October come back: the state buff of 18 October was still on when test 8D, 1D redone and test
6 were fought, and no standard battle was fought under it, so those battles can only be compared with each other. Test
6 (Starfire) and 1D (T12 against T11) are complete within that day and stay done. Test 8D needs a reference, and 1E and
1F each need one rung in common with today: test 8D is fought again right after today's standard battle; 1E keeps the
T11 Marksman as its link; 1F keeps the T12 Marksman as its link. Nothing else changes. If a state buff is on, wait for
a day without one.

## Two screenshots, no battle

| Please send | Why |
|---|---|
| Alpaca's Bonus Overview, every line from the top | the engine favours Colonel Müller over Alpaca by more than their 12 stat rows explain; a bonus that is not one of the 12 rows would show here |
| Colonel Müller's Bonus Overview, every line from the top | the same comparison |

## Gap 8: Mia with three classes

### Test 8D again: Mia with one Lancer added

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey, in the RTS headquarters |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison and minimart's 1 T1 Lancer, no badge |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | TaMouThee's Mia, level 3 |

Exactly as on 18 October (minimart's Lancer, TaMouThee's Mia), fought right after today's standard battle. Open
minimart's row in Battle Details (the Lancer's own kills). Mia's curse is a chance, so the result is read as an average.
Expect: Aisling kills per firing 1.26 times today's standard battle if the Lancer's roll also counts for the Marksmen's
hits; 1.225 times, as in test 8A, if it does not.
This tells us: Mia's value with all three classes, and whether Lancers attack before Marksmen in a turn.

## Gap 1: troops above T10, what is still missing

Measured: Infantry hitting (T10 to T12), Marksmen hitting (T10 and T11 at badge 7), Marksmen being killed (T10 and T11
at badge 7; T11 and T12 at badge 10). Missing: Marksmen at badge 10 below T11, Infantry being killed, and Lancers both
ways. Every ladder below keeps your whale's own stats, so only the tier changes.

### Test 1E: how hard a T10 Marksman is to kill (whale, badge 10)

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | battle 1: 1 T10 Marksman; battle 2: 1 T11 Marksman | 5,000 T1 Infantry, no badge |
| Heroes | none | Gatot (skills 2, 2, 2) |
| Joiner heroes | none | none |

The same set-up as 1D redone of 18 October. Battle 2 is the link to it: T12 against T11 was measured that day, T11
against T10 is measured today. Heal Müller back to 5,000 between battles. Müller will lose some troops; the report
shows how many and the reading allows for it. Read as an average (the Marksman's chance skills only change how many of
Müller's troops it takes).
Expect: T11 about 1.30 times as hard to kill as T10 if Defense times Health holds, about 1.14 times if the gain is the
smaller one seen so far (1.17 at badge 7). Battle 2 about 300 to 310 turns (284 on 18 October, when the state buff
made Müller hit harder).
This tells us: the bottom of the badge-10 Marksman ladder, linking it to the engine's T10 table.

### Test 1F: how hard T10 and T11 Marksmen hit (whale, badge 10)

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | battle 1: 1 T12 Infantry and 1 T10 Marksman; battle 2: 1 T12 Infantry and 1 T11 Marksman; battle 3: 1 T12 Infantry and 1 T12 Marksman | 5,000 T1 Infantry, no badge, in every battle |
| Heroes | Gatot (skills 5, 5, 5) | none |
| Joiner heroes | none | none |

The same set-up as test 6 battle 1 of 18 October, only the Marksman's tier changes; battle 3 repeats it without the
state buff so that all three are read on the same day. A normal attack. Heal Müller between battles. The whale must
show 0 injured.
Expect: with Crystal Gunpowder's own kills and the T12 Infantry's share taken out, the Marksman hits 1.22 times harder
at T12 than at T11 if its stats hold, about 1.18 times if it follows the T12 Infantry; T11 over T10 1.20 by its stats.
About 250, 220 and 160 turns.
This tells us: how hard T12 Marksmen really hit, the main damage of a whale rally.

### Test 1G: how hard T10, T11 and T12 Infantry are to kill (whale)

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Mr Garvey, in the RTS headquarters |
| Troops | battle 1: 1 T10 Infantry; battle 2: 1 T11 Infantry; battle 3: 1 T12 Infantry | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

No hero on the whale, so its Infantry gets hit. One Infantry hits far softer than the Marksman that broke Mr Garvey's
shield in round 1, so his shield should hold. If Mr Garvey's side shows any injured, stop and send the report; the
ladder then moves to Colonel Müller's encampment. Read as an average (the whale's Infantry has Crystal Shield).
Expect: about 61, 71 and 87 turns if Defense times Health holds (T11 over T10 1.16, T12 over T11 1.23); about 1.08
and 1.11 if the gain is the smaller one, as for Marksmen.
This tells us: how hard Infantry above T10 is to kill, the wall of every whale garrison.

### Test 1H: how hard T10, T11 and T12 Lancers hit (whale)

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | battle 1: 1 T12 Infantry and 1 T10 Lancer; battle 2: 1 T12 Infantry and 1 T11 Lancer; battle 3: 1 T12 Infantry and 1 T12 Lancer | 5,000 T1 Infantry, no badge |
| Heroes | Gatot (skills 5, 5, 5) | none |
| Joiner heroes | none | none |

A normal attack. The Infantry in front keeps the Lancer from being hit; the Infantry's own share is known from test 1C.
Heal Müller between battles. The whale must show 0 injured.
Expect: T11 over T10 1.17 and T12 over T11 1.24 if the stats hold; about 1.18 for T12 if it follows the T12 Infantry.
About 600 to 700 turns each.
This tells us: how hard Lancers above T10 hit.

### Test 1I: how hard T10, T11 and T12 Lancers are to kill (whale)

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | battle 1: 1 T10 Lancer; battle 2: 1 T11 Lancer; battle 3: 1 T12 Lancer | 5,000 T1 Infantry, no badge |
| Heroes | none | Gatot (skills 2, 2, 2) |
| Joiner heroes | none | none |

The same set-up as 1D redone with a Lancer. Heal Müller back to 5,000 between battles; Müller will lose some troops,
and the reading allows for it. Read as an average (the Lancer has chance skills).
Expect: T11 over T10 1.30 and T12 over T11 1.31 if Defense times Health holds; about 1.14 and 1.15 if the gain is the
smaller one.
This tells us: how hard Lancers above T10 are to kill.

## Gap 3: how the size of Gatot's shield grows

Measured: the shape (a fixed amount once per turn for the whole class) and one size, Colonel Müller's Gatot at level 2.

### Test 3D: Gatot at level 3 on Alpaca

| | Attacker | Defender |
|---|---|---|
| Player | Alpaca | Mr Garvey, in the RTS headquarters |
| Troops | 1,000 T1 Infantry, badge 1 | the standard garrison |
| Heroes | Gatot (skills 3, 3, 3) | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

The same as test 5 (Alpaca without a hero, 47 turns on 17 October) with Alpaca's Gatot added.
Expect: no fixed number: the shield's text says it blocks 1.5 times as much as Müller's level-2 shield did, times the
ratio of the two accounts' Infantry Attack on the screens. About 120 turns.
This tells us: whether the shield grows with its level and the Attack as written.

## Gap 8: a third Wayne

Measured: one Wayne (197 turns) and two (178): the second adds about three quarters of the first.

### Test 8E: three Waynes

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey, in the RTS headquarters |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison and your fourth character's 1 T1 Infantry, badge 6 or more |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | A A Ron's Wayne, level 4; TaMouThee's Wayne, level 4; your fourth character's Wayne, level 4 |

The fourth character's T1 Infantry stands with the other three and is never hit, so its Crystal Shield never fires; it
only adds its own small share of kills (about half a percent), which is read from its row in Battle Details.
Expect: at a 231-turn standard battle, 161 turns if each further Wayne adds three quarters of the first, 165 if each
adds less again, 151 if copies simply add (what the engine does today).
This tells us: the rule for several Waynes, so the engine stops over-counting them.

---

# Done (fought or answered; nothing to do here)

## Fought on 17 and 18 October

| Test | What it measured | Result | Status |
|---|---|---|---|
| Standard battle | the day's reference | 231 turns, Aisling 77 firings and 237 kills | done |
| 1A | how hard 5 T10 and 5 T11 Marksmen are to kill | 67 and 79 turns: T11 1.17 times as hard to kill (stats promise 1.36) | done |
| 1B | how hard T10 and T11 Marksmen hit | T11 hits 1.235 times as hard on turns, 1.167 on Aisling kills | done |
| 1C | how hard the whale's T10, T11 and T12 Infantry hit | T11 1.17 times T10; T12 1.18 times T11, about half what its stats promise | done |
| 1D | how hard T11 and T12 Marksmen are to kill | redone against Müller on 18 October: T12 at most 1.08 times as hard to kill as T11 (stats promise 1.31) | done |
| 2 | attacker against defender, Alpaca against Müller | identical in both roles: no attacker or defender bonus | done |
| 3A, 3B, 3C | the size of Gatot's shield | 607, 502 and 304 turns: it blocks a fixed amount once per turn for the whole class | done |
| 4 | a 10 percent Lethality buff | it raises the whole stat (162 turns, both Waynes still joined) | done |
| 5 | Crystal Shield on Alpaca's Infantry | Alpaca's badge-1 Infantry have no Crystal Shield | done |
| 6 | Starfire | 5,000 then 500, a normal attack: it builds up by 1.5 percent every 5 turns, as written, outside a rally too | done |
| 7 | what is left for a second hit | only the 2,253 survivors of the first hit | done |
| 8A | Mia, level 3 | the Infantry's earlier roll counts for the Marksmen too: 1.225 times | done |
| 8B, 8C | one and two Waynes | 197 and 178 turns: the second Wayne adds about three quarters | done |
| 8D | Mia with one Lancer | 171 turns, Aisling 57 firings and 235 kills, under the state buff with no reference | fought again in session 5 |

All results with their numbers: GAME_RULES.md section 6v, "The gap tests of 2026-10-17" and "Round 2 of the gap
tests"; the reports: `wos_sim/data/experiments/Lab tests for the eight open gaps/`.

## Answers recorded

- Colonel Müller, Alpaca and the whales can attack the RTS headquarters. No test attacks a city.
- An encampment or a building garrison may defend with no hero; a city may not.
- An encampment holds one character only. Every test with joiners, the standard battle included, has been fought in
  the RTS headquarters (18 October); the reports of 9, 10 and 17 October that say "encampment" for those battles mean
  the RTS headquarters.
- A fourth character can join the RTS headquarters with 1 T1 Infantry (badge 6 or more) and Wayne at level 4
  (18 October).
- minimart does not have 2,000 plain T1 Infantry; Alpaca has at least 1,000 T1 Infantry, all with a badge.
- Test 4 was fought with A A Ron's and TaMouThee's Waynes still in the RTS headquarters (17 October).
- TaMouThee's Mia is level 3 (Bad Luck Streak: a 50 percent chance that the target takes 30 percent more damage).
- No hero skills or hero gear changed on Mr Garvey since 9 October; the upgrade between 9 and 10 October was pets, and
  exactly which is unknown (10 October). Aisling's levels 1, 1 and 4 are on the 9 October report tooltips.
- Colonel Müller's and Alpaca's T1 Infantry have the standard base stats: Attack 1, Defense 4, Health 6, Lethality 1;
  Alpaca's badge 1 changes nothing at T1. Differences between characters are in their bonuses, never in the troops
  (18 October).
- Mr Garvey's only bonuses outside the stat rows are his widgets: Gatot's at level 1 ("Defender Troops' Defense +5
  percent") and Aisling's at level 2; no timed boost (18 October).
- Test 6 was a normal attack with the whale's Gatot at skills 5, 5, 5; its battle 2 had 500 defenders (18 October).
- The plus 10 on every Lethality row on 18 October is the president's state buff, for 24 hours (18 October).

## Dropped (not needed or not possible)

| Dropped | Why |
|---|---|
| Repeats of 8A and 3A; Mia with Gatot on the attacker; the standard battle without Aisling | already fought, or it only matters in this small set-up |
| Indomitable Wall and Meridian Phalanx | they act only in the first 5 turns, at 1.8 and 3 percent for one whale; only a rally of 8 whales with T12 would show them |
| Crystal Shield's size | no account can switch it off, and comparing two accounts mixes in their own difference |
| What Sonya's bonus adds into | it would need a pet change, a permanent upgrade |
| Aisling's skill pages; troop information pages; the boost screenshot | already answered |
| Round 1 screenshots: pet pages, widget tables, Ling Xue's page | no open question needs them |

The 9 to 10 October jump (378 then 249 turns with the same 53-point rise that later gave exactly 1.078 times) is
recorded as that night's permanent upgrade and no longer chased.

---

## OCR agent instruction prompt

Paste this block to the agent that reads the screenshots.

````
OCR AGENT INSTRUCTION PROMPT: Lab tests for the eight open gaps, round 3, sheet wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md

You turn Whiteout Survival battle-report screenshots into one JSON file per battle for the WoS Battle Simulator repo
(E:\WOS\Battle Simulator). Follow .claude/skills/wos-battlereport-ingestion/SKILL.md and references/schema.md exactly
(schema v2, key order). Never invent a value: anything not on a screen is null and listed in _validation.missing.
Record what the SCREENS show; where they differ from the sheet's set-up, record the screen and flag the difference.

Where: the screenshots Martin gives you for one session. Output folder: wos_sim/data/experiments/Lab tests for the
eight open gaps/ (append; never overwrite the existing reports). File name:
<TestId>_<Attacker>_v_<Defender>_<what changed>_<YYYYMMDD_HHMMSS>.json, time from the Battle Overview header. TestIds:
S0-5 for the standard battle (S0-6 if session 6 is on another day); 8D-R; 1E-1, 1E-2; 1F-1, 1F-2, 1F-3; 1G-1, 1G-2,
1G-3; 1H-1, 1H-2, 1H-3; 1I-1, 1I-2, 1I-3; 3D; 8E. Also ingest test 8D of 18 October from wos_sim/data/experiments/Lab
tests for the eight open gaps/sources/chat_uploads_2026-10-18/ (14:54:35; minimart's mail; TestId 8D; flag: state buff).

Read every battle in full:
1. Battle Overview: date-time, both players' names and coordinates, which side is the attacker (swords icon) and which
   the defender (shield icon), VICTORY or DEFEAT and whose mail it is, power loss, and per side Troops, Losses,
   Injured, Lightly Injured, Survivors. Note whether the defender is a city, an encampment or a building (every
   battle with joiners is in the RTS headquarters, a building).
2. Bonus Source (when shown): whose stats each side used.
3. Troop comparison: every troop icon per side: class, tier (the "Lv" number), Fire Crystal badge number (none if no
   badge), count.
4. Stat Bonuses: all 12 rows for both sides, exactly as printed.
5. Notes on Special Bonuses popup: every line with both sides' values, or "No Special Stats Bonuses". Missing popup:
   say so.
6. Skill Details: every hero card on both sides in screen order: hero name, Lv badge, star badge (S number), and for
   each row its position, Triggered and Kills (a dash is 0, note it). "Vacant" slots are recorded as vacant. A row
   below a hero's three skills with a different icon is a TROOP skill (Crystal Shield under Gatot; Volley, Gunpowder,
   Crystal Lance or Starfire under a vacant hero): record it in the notes and CSVs as a troop-skill count with its
   Kills, never as a hero skill. Name it only if the icon or a tooltip proves it.
7. Battle Details: every player of each side: troops, kills, power loss, the hero portrait(s) shown with Lv and S
   badges, and every opened row (class, tier, badge, kills, losses, injured, lightly injured, survivors).
8. Joiner hero levels: take them from the sheet's test table and from any skill-page screenshot; record the source of
   each level ("sheet" or "skill page").

Per test, the numbers the analysis needs (check they are captured; if a screen is missing, say which):
| Test | Must record | Turns are |
| S0-5, S0-6 | turns; Aisling second and third skill triggers and third skill kills; defender injured = 0; flag any Lethality row 10 points above the last standard battle (a state buff) | defender Gatot |
| 8D, 8D-R | turns; Aisling triggers and kills; Mia and her level; the Lancer's owner, tier and badge; minimart's row opened (the Lancer's kills); defender injured = 0 | defender Gatot |
| 1E-1, 1E-2 | turns; the whale's single Marksman out; Müller's Injured, Lightly Injured, Survivors; every troop-skill row on the whale's side with Kills | defender Gatot (Müller's) |
| 1F-1, 1F-2, 1F-3 | turns; Müller's Injured, Lightly Injured, Survivors; every troop-skill row on the whale's side with Triggered and Kills; attacker injured = 0 | attacker Gatot (the whale's) |
| 1G-1, 1G-2, 1G-3 | turns; the whale's single Infantry out; defender injured = 0 (safety stop) | defender Gatot (Mr Garvey's, in the RTS headquarters) |
| 1H-1, 1H-2, 1H-3 | turns; Müller's Injured, Lightly Injured, Survivors; every troop-skill row on the whale's side with Triggered and Kills; attacker injured = 0 | attacker Gatot (the whale's) |
| 1I-1, 1I-2, 1I-3 | turns; the whale's single Lancer out; Müller's Injured, Lightly Injured, Survivors; every troop-skill row on the whale's side | defender Gatot (Müller's) |
| 3D | turns; Aisling triggers and kills; Alpaca's 12 stat rows and her Gatot's hero level and skill levels; Alpaca's Gatot second-skill count; defender injured = 0 | defender Gatot (Mr Garvey's) |
| 8E | turns; Aisling triggers and kills; every joiner hero and level; the fourth character's row opened (its Infantry's kills and badge); defender injured = 0 | defender Gatot |
The two Bonus Overview screenshots (Alpaca, Colonel Müller) are not battles: transcribe every line into a README note.

Check and flag (write each under suspicions, never fix silently):
- the side that should take no damage shows any injured;
- the stat panel differs from the session's standard battle where the test changes nothing on that side;
- Aisling's second and third skill triggers do not equal the turns divided by 3, rounded down;
- the participants' kills do not add up to the other side's losses plus injured;
- the same numbers repeat across two different battles;
- troops, heroes or levels on screen differ from the sheet's test table.

Declare type 2 if any troop with a badge of 3 or more, any T7+ Lancer or Marksman, or any chance hero skill is present
(the side that takes no damage still counts); otherwise type 1. Then validate every file with
py .claude/skills/wos-battlereport-ingestion/scripts/validate_report.py <file>, update README.md and the CSV index files,
make sure the folder's prefixes are registered in wos_sim/data/experiments/_corpus/build_corpus.py, run it, and report:
the files, the validator output, every null field, and every flag.
````
