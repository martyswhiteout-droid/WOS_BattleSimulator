# Lab tests for the eight open gaps (version 8, 2026-10-18: one battle left; everything else is done)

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

Test 8D was fought on 18 October 14:54:35 (171 turns, Aisling 57 firings and 235 kills; screens saved in
`wos_sim/data/experiments/Lab tests for the eight open gaps/sources/chat_uploads_2026-10-18/`). Every Lethality row on
both sides was 10 points higher than on 17 October, so 17 October's standard battle is no longer the reference. Still
needed: ONE standard battle while that +10 is still active (no joiners, no Lancer). Nothing else.

| Session | What | Needs the whale |
|---|---|---|
| 4 | the standard battle, today | no |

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

## Please confirm

- Who has one T1 Lancer with no badge (or a badge of 1 or 2) for test 8D?

---

# Done (fought or answered; nothing to do here)

## Round 1 (17 October) and round 2 (18 October)

| Test | What it measured | Result | Status |
|---|---|---|---|
| Standard battle | the day's reference | 231 turns, Aisling 77 firings and 237 kills | done |
| 1A battle 1 | how hard 5 T10 Marksmen are to kill | 67 turns | done |
| 1A battle 2 | how hard 5 T11 Marksmen are to kill | 79 turns: 1.17 times as hard to kill as T10 (their stats promise 1.36) | done (fought 17 October, sent 18 October) |
| 1B | how hard T10 and T11 Marksmen hit | T11 hits 1.235 times as hard on turns, 1.167 on Aisling kills | done |
| 1C | how hard the whale's T10, T11 and T12 Infantry hit | T11 1.17 times T10; T12 1.18 times T11, about half what its stats promise | done |
| 1D | how hard T11 and T12 Marksmen are to kill | first try: Mr Garvey's shield broke, unreadable; redone against Müller on 18 October: T12 at most 1.08 times as hard to kill as T11 (stats promise 1.31) | done |
| 2 | attacker against defender, Alpaca against Müller | identical in both roles: no attacker or defender bonus | done |
| 3A, 3B, 3C | the size of Gatot's shield | 607, 502 and 304 turns: it blocks a fixed amount once per turn for the whole class | done |
| 4 | a 10 percent Lethality buff | it raises the whole stat (162 turns, both Waynes still joined) | done |
| 5 | Crystal Shield on Alpaca's Infantry | Alpaca's badge-1 Infantry have no Crystal Shield | done; the redo is dropped |
| 6 | Starfire | fought 18 October as a normal attack, 5,000 then 500: it builds up by 1.5 percent every 5 turns, as written, outside a rally too | done |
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
- Colonel Müller's and Alpaca's T1 Infantry have the standard base stats: Attack 1, Defense 4, Health 6, Lethality 1;
  Alpaca's badge 1 changes nothing at T1 (18 October).
- Mr Garvey's only bonuses outside the stat rows are his widgets: Gatot's at level 1 ("Defender Troops' Defense +5
  percent" in the special popup) and Aisling's at level 2; no timed boost (18 October).
- Test 6 was a normal attack with the whale's Gatot at skills 5, 5, 5; its battle 2 had 500 defenders, not 2,500
  (18 October).

## Dropped (not needed)

| Dropped | Why |
|---|---|
| Mia alone again; Gatot back on the attacker again | already fought on 17 October (tests 8A and 3A) |
| Mia with Gatot on the attacker | it only matters when every hit of a class is blocked, which happens in this small set-up but not in real battles |
| The standard battle without Aisling | her levels are known and unchanged, so it cannot find the cause of the 9 to 10 October jump |
| Aisling's skill pages; a list of what was upgraded on 9 and 10 October | already answered (above) |
| The boost screenshot; the troop information pages | answered on 18 October (above) |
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
does not show on the stat screen (normal hits 1.36 times and Aisling's kills 1.75 times as strong). No hero changed and
no timed boost is active (your answers), so it came with that night's permanent upgrade. It is recorded and no longer
chased; the joiner numbers of 9 October stay tied to that night.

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
Overview header. TestIds: S0-4 for the standard battle; 8D.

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
| S0-4 | turns; Aisling second and third skill triggers and third skill kills; defender injured = 0 | defender Gatot |
| 8D | turns; Aisling triggers and kills; Mia and her level; the Lancer's owner, tier and badge; every player's row opened with per-class kills (the Lancer's own kills); defender injured = 0 | defender Gatot |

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
