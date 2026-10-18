# Lab tests for the eight open gaps (version 7, 2026-10-18: what is left to do first, everything already done below it)

Written with the skill `.claude/skills/WOS-BattleExperiment-Writing`. Only the section "To do" asks for anything. Round
1 was fought on 17 October; its tests are listed under "Done" with one line each and are NOT to be fought again. The
full round-1 test tables (version 3 of this sheet) are kept in
`wos_sim/data/experiments/Lab tests for the eight open gaps/sources/snapshots/test_sheet.md`. Constraints followed: no
battle attacks a city; every defender is an encampment; whales only attack with their own small march; no permanent
upgrades. Expected numbers come from `wos_sim/formula_research/gap_tests_round2_predictions.py`, which reads the
recorded reports only.

## Words used in this sheet

| Word | Meaning |
|---|---|
| Turns | the number next to Gatot's second skill in Skill Details. It counts one per turn, so it is the length of the battle |
| Aisling kills | the kills next to Aisling's third skill in Skill Details |
| Aisling kills per firing | Aisling kills divided by the number of times her third skill fired (the count beside it) |
| Badge | the Fire Crystal number on a troop's icon. No badge means an ordinary troop |
| The standard garrison | Mr Garvey 1 T1 Infantry, badge 8; A A Ron 1 T1 Infantry, badge 6; TaMouThee 1 T1 Infantry, badge 5; minimart 10 T5 Marksmen, no badge |
| The five screens | Battle Overview; troop comparison with Stat Bonuses; the Notes on Special Bonuses popup (the ! icon); Skill Details for every hero card on both sides; Battle Details with every player's row opened |

## Rules for every session

1. Fight the standard battle first in every session that uses Mr Garvey's encampment.
2. Capture the five screens for every battle.
3. If a side that is supposed to take no damage shows any injured, stop and send that report.
4. Where a test says "heal between battles", bring the troops back to the stated number before the next battle.

## The standard battle

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

Latest result (17 October 11:55): 231 turns, Aisling 77 firings and 237 kills.

---

# To do

Two screenshots and six battles, in two sessions. Nothing else.

| Session | What | Needs the whale |
|---|---|---|
| 4 | the boost screenshot, then the standard battle, test 8D, test 1A battle 2 | no |
| 5 | test 1D (2 battles), test 6 (2 battles); no standard battle needed | yes |
| any time | the two troop information pages | no |

## Two screenshots, no battle

| Please send | Why |
|---|---|
| Mr Garvey's active boosts (the boost icons with their timers), right before the standard battle of session 4 | the last open explanation for the 9 to 10 October jump (below) is a timed boost the stat screen does not show; if none is active and the battle again lasts about 231 turns, I stop chasing it |
| The troop information page (stats) of Colonel Müller's T1 Infantry and of Alpaca's T1 Infantry | the engine favours Müller over Alpaca by more than their stat screens explain |

## Test 8D: Mia with one Lancer added

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison and 1 T1 Lancer, no badge |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | TaMouThee's Mia, level 3 |

New: no Lancer has been in any test so far. The Lancer goes in Mr Garvey's own march if he has one, otherwise with A A
Ron's or TaMouThee's Infantry; tell me whose it is. If nobody has one without a badge, a badge of 1 or 2 is fine. It
stands behind the three Infantry and takes no damage. Open every player's row in Battle Details: the Lancer's own kills
are read from there. Mia's curse is a chance, so the result is read as an average.
Expect: Aisling kills per firing 1.26 times the day's standard battle if the Lancer's roll also counts for the
Marksmen's hits; 1.225 times, as in test 8A, if it does not.
This tells us: Mia's value in an army with all three classes, and whether Lancers attack before Marksmen in a turn.

## Test 1A, battle 2: how hard T11 Marksmen are to kill

| | Attacker | Defender |
|---|---|---|
| Player | A A Ron | Colonel Müller (encampment) |
| Troops | 5 T11 Marksmen | 5,000 T1 Infantry, no badge |
| Heroes | none | Gatot (skills 2, 2, 2) |
| Joiner heroes | none | none |

Only battle 1 (5 T10 Marksmen, 67 turns, 17 October 12:02) is in the folder. If you fought this battle 2 on 17 October
and did not send it, send those screenshots instead and it is done. Heal Müller back to 5,000 first.
Expect: no prediction: this battle measures it.
This tells us: how much tougher a T11 Marksman is than a T10 one (test 1B measured how much harder it hits, not this).

## Test 1D, redone: how hard T11 and T12 Marksmen are to kill (whale)

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | battle 1: 1 T11 Marksman; battle 2: 1 T12 Marksman | 5,000 T1 Infantry, no badge |
| Heroes | none | Gatot (skills 2, 2, 2) |
| Joiner heroes | none | none |

Not a repeat: the first try (17 October 12:21 and 12:25) attacked Mr Garvey's encampment, broke his shield and knocked
out 7 and then 10 of his 13 troops, so its turns cannot be read. This time Müller's 5,000 defend: one troop cannot break
them. Heal Müller back to 5,000 between battles. Müller will lose some troops; the report shows how many and the
reading allows for it. The Marksman's own chance skills only change how many of Müller's troops it takes, so the result
is read as an average.
Expect: no prediction: these battles measure it.
This tells us: how much tougher a T12 Marksman is than a T11 one.

## Test 6: does Starfire build up every 5 turns

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | 1 T12 Infantry and 1 T12 Marksman | battle 1: 5,000 T1 Infantry, no badge; battle 2: 2,500 T1 Infantry, no badge |
| Heroes | Gatot only | none |
| Joiner heroes | none | none |

Not fought in round 1 (nothing in the folder). If you did fight it and did not send it, send those screenshots instead.
Start it as a rally led by the whale alone if the game lets you rally an encampment, otherwise as a normal attack, and
tell me which. Heal Müller between battles. The whale must show 0 injured. If battle 1 lasts under 150 turns, stop: it
is too short to tell the readings apart.
Expect: battle 2 lasts exactly half of battle 1, to one turn, if Starfire does not build up (or is not active in this
kind of march); 52 to 56 percent of battle 1 if it builds up by 1.5 percent every 5 turns, more for longer battles.
This tells us: whether Starfire's build-up is real, and whether it works outside a rally or garrison.

## Please confirm

- Who has one T1 Lancer with no badge (or a badge of 1 or 2) for test 8D?

---

# Done (fought or answered; nothing to do here)

## Round 1, fought on 17 October

| Test | What it measured | Result | Status |
|---|---|---|---|
| Standard battle | the day's reference | 231 turns, Aisling 77 firings and 237 kills | done |
| 1A battle 1 | how hard 5 T10 Marksmen are to kill | 67 turns | done |
| 1A battle 2 | how hard 5 T11 Marksmen are to kill | not in the folder | in To do |
| 1B | how hard T10 and T11 Marksmen hit | T11 hits 1.235 times as hard on turns, 1.167 on Aisling kills | done |
| 1C | how hard the whale's T10, T11 and T12 Infantry hit | T11 1.17 times T10; T12 1.18 times T11, about half what its stats promise | done |
| 1D | how hard T11 and T12 Marksmen are to kill | Mr Garvey's shield broke; turns unreadable | in To do, against Müller instead |
| 2 | attacker against defender, Alpaca against Müller | identical in both roles: no attacker or defender bonus | done |
| 3A, 3B, 3C | the size of Gatot's shield | 607, 502 and 304 turns: it blocks a fixed amount once per turn for the whole class | done |
| 4 | a 10 percent Lethality buff | it raises the whole stat (162 turns, both Waynes still joined) | done |
| 5 | Crystal Shield on Alpaca's Infantry | Alpaca's badge-1 Infantry have no Crystal Shield | done; the redo is dropped |
| 6 | Starfire | not in the folder | in To do |
| 7 | what is left for a second hit | only the 2,253 survivors of the first hit | done |
| 8A | Mia, level 3 | 1.24 times as fast; the Infantry's earlier roll counts for the Marksmen too | done |
| 8B, 8C | one and two Waynes | 197 and 178 turns: the second Wayne adds about three quarters | done |

All results with their numbers: GAME_RULES.md section 6v, "The gap tests of 2026-10-17"; the reports:
`wos_sim/data/experiments/Lab tests for the eight open gaps/`.

## Answers recorded

- Colonel Müller, Alpaca and the whales can attack Mr Garvey's encampment. No test attacks a city.
- An encampment or a building garrison may defend with no hero; a city may not.
- Mr Garvey's encampment can hold exactly the troops a test names.
- minimart does not have 2,000 plain T1 Infantry; Alpaca has at least 1,000 T1 Infantry, all with a badge.
- Test 4 (the 10 percent Lethality buff) was fought with A A Ron's and TaMouThee's Waynes still in Mr Garvey's
  encampment (17 October).
- TaMouThee's Mia is level 3 (Bad Luck Streak: a 50 percent chance that the target takes 30 percent more damage;
  17 October).
- No hero skills or hero gear changed on Mr Garvey since 9 October; the upgrade between 9 and 10 October was pets, and
  exactly which is unknown (10 October). Aisling's levels 1, 1 and 4 are on the 9 October report tooltips.

## Dropped (not needed)

| Dropped | Why |
|---|---|
| Mia alone again; Gatot back on the attacker again | already fought on 17 October (tests 8A and 3A) |
| Mia with Gatot on the attacker | it only matters when every hit of a class is blocked, which happens in this small set-up but not in real battles |
| The standard battle without Aisling | her levels are known and unchanged, so it cannot find the cause of the 9 to 10 October jump |
| Aisling's skill pages; a list of what was upgraded on 9 and 10 October | already answered (above) |
| Test 5 redone (Crystal Shield's size) | it compares two accounts whose troops already differ by more than the effect it looks for |
| Round 1 screenshots: Bonus Overview and pet pages of seven accounts, widget tables, Ling Xue's first skill page | no open question needs them now |

## The 9 to 10 October jump, in short

| | 9 October 23:18 | 10 October 11:46 | 17 October 11:55 |
|---|---|---|---|
| Turns of the standard battle | 378 | 249 | 231 |
| Aisling kills per firing | 1.50 | 2.84 | 3.08 |
| Mr Garvey's Marksman Lethality | 525.4 percent | 578.6 percent | 631.9 percent |

Between 10 and 17 October the Marksman Lethality rose 53 points and the battle ran 1.078 times as fast: exactly what
53 points give. Between 9 and 10 October the same 53-point rise came with a battle 1.52 times as fast; the other 1.40
does not show on the stat screen (normal hits 1.36 times and Aisling's kills 1.75 times as strong). No hero changed, so
it came either with the permanent upgrade of that night or with a timed boost that the stat screen does not show. The
boost screenshot in "To do" tells which.

---

## OCR agent instruction prompt

Paste this block to the agent that reads the screenshots.

````
OCR AGENT INSTRUCTION PROMPT: Lab tests for the eight open gaps, round 2, sheet wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md

You turn Whiteout Survival battle-report screenshots into one JSON file per battle for the WoS Battle Simulator repo
(E:\WOS\Battle Simulator). Follow .claude/skills/wos-battlereport-ingestion/SKILL.md and references/schema.md exactly
(schema v2, key order). Never invent a value: anything not on a screen is null and listed in _validation.missing.
Record what the SCREENS show; where they differ from the sheet's set-up, record the screen and flag the difference.

Where: the screenshots Martin gives you for one session. Output folder: wos_sim/data/experiments/GapTests_<YYYY-MM-DD of
the session>/. File name: <TestId>_<Attacker>_v_<Defender>_<what changed>_<YYYYMMDD_HHMMSS>.json, time from the Battle
Overview header. TestIds (round 2 only): S0-4 for the standard battle; 8D; 1A-2; 1D-R1, 1D-R2; 6-1, 6-2.

Read every battle in full:
1. Battle Overview: date-time, both players' names and coordinates, which side is the attacker (swords icon) and which
   the defender (shield icon), VICTORY or DEFEAT and whose mail it is, power loss, and per side Troops, Losses,
   Injured, Lightly Injured, Survivors. Note whether the defender is a city, an encampment or a building.
2. Bonus Source (when shown): whose stats each side used.
3. Troop comparison: every troop icon per side: class, tier (the "Lv" number), Fire Crystal badge number (none if no
   badge), count.
4. Stat Bonuses: all 12 rows for both sides, exactly as printed.
5. Notes on Special Bonuses popup: every line with both sides' values, or "No Special Stats Bonuses". Missing popup:
   say so.
6. Skill Details: every hero card on both sides in screen order: hero name, Lv badge, star badge (S number), and for
   each row its position, Triggered and Kills (a dash is 0, note it). "Vacant" slots are recorded as vacant. A row
   below a hero's three skills with a different icon is a TROOP skill (Crystal Shield under Gatot; Volley, Gunpowder
   or Flame Charge under a Marksman hero): record it in the notes and CSVs as a troop-skill count, never as a hero
   skill. Name it only if the icon or a tooltip proves it.
7. Battle Details: every player of each side: troops, kills, power loss, the hero portrait(s) shown with Lv and S
   badges, and every opened row (class, tier, badge, kills, losses, injured, lightly injured, survivors).
8. Joiner hero levels: take them from the sheet's test table and from any skill-page screenshot; record the source of
   each level ("sheet" or "skill page").

Per test, the numbers the analysis needs (check they are captured; if a screen is missing, say which):
| Test | Must record | Turns are |
| S0-4 | turns; Aisling second and third skill triggers and third skill kills; defender injured = 0; the boost screenshot taken just before it (every active boost and its timer) | defender Gatot |
| 8D | turns; Aisling triggers and kills; Mia and her level; the Lancer's owner, tier and badge; every player's row opened with per-class kills (the Lancer's own kills); defender injured = 0 | defender Gatot |
| 1A-2 | turns; A A Ron's Marksmen count and injured; any injured on Müller's side | defender Gatot (Müller's) |
| 1D-R1, 1D-R2 | turns; the whale's single Marksman out; Müller's injured and lightly injured | defender Gatot (Müller's) |
| 6-1, 6-2 | turns; Müller's Injured, Lightly Injured, Survivors; whether it was a rally or a normal attack; the whale's T12 skill levels if shown; attacker injured = 0 | attacker Gatot (the whale's) |
The two troop information pages (Colonel Müller's and Alpaca's T1 Infantry) are not battles: transcribe every number on
them into a README note.

Check and flag (write each under suspicions, never fix silently):
- the side that should take no damage shows any injured;
- the stat panel differs from the session's standard battle where the test changes nothing on that side;
- Aisling's second and third skill triggers do not equal the turns divided by 3, rounded down;
- the participants' kills do not add up to the other side's losses plus injured;
- the same numbers repeat across two different battles;
- troops, heroes or levels on screen differ from the sheet's test table.

Declare type 2 if any troop with a badge of 3 or more, any T7+ Lancer or Marksman, or any chance hero skill is present
(the side that takes no damage still counts); otherwise type 1. Then validate every file with
py .claude/skills/wos-battlereport-ingestion/scripts/validate_report.py <file>, write README.md and the CSV index files
like wos_sim/data/experiments/TestE_Hendrik_2026-10-10/, register the folder in
wos_sim/data/experiments/_corpus/build_corpus.py, run it, and report: the files, the validator output, every null field,
and every flag.
````
