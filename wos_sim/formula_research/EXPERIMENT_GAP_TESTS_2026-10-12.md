# Lab tests for the eight open gaps (version 12, 2026-10-19: the last four battles and three sets of skill pages)

Written with the skill `.claude/skills/WOS-BattleExperiment-Writing`. Only the section "To do" asks for anything;
everything already fought or answered is under "Done" with one line each and is NOT to be fought again. The full
round-1 test tables (version 3) are kept in
`wos_sim/data/experiments/Lab tests for the eight open gaps/sources/snapshots/test_sheet.md`. Constraints followed: no
battle attacks a city; a defender with one character is that character's encampment, and every test with joiners is
fought in the RTS headquarters (an encampment holds one character only); whales only attack with their own small march;
no permanent upgrades. Expected numbers for tests 10 to 13 come from the scripts
`wos_sim/formula_research/gap_tests_round3_mia_three_classes.py`, `gap_tests_round3_tier_dealers.py`,
`gap_tests_round3_victim_tiers.py` and `gap_tests_round3_attrition_count_law.py`, which read the recorded reports and
the troop table only; the arithmetic is shown beside each number.

## Words used in this sheet

| Word | Meaning |
|---|---|
| Turns | the number next to Gatot's second skill in Skill Details. It counts one per turn, so it is the length of the battle |
| Aisling kills | the kills next to Aisling's third skill in Skill Details |
| Aisling kills per firing | Aisling kills divided by the number of times her third skill fired (the count beside it) |
| Badge | the Fire Crystal number on a troop's icon. No badge means an ordinary troop. Your whale's troops all have badge 10 |
| The standard garrison | Mr Garvey 1 T1 Infantry, badge 8; A A Ron 1 T1 Infantry, badge 6; TaMouThee 1 T1 Infantry, badge 5; minimart 10 T5 Marksmen, no badge |
| The five screens | Battle Overview; troop comparison with Stat Bonuses; the Notes on Special Bonuses popup (the ! icon); Skill Details for every hero card on both sides, with every troop-skill row; Battle Details with every player's row opened |
| Keeps | the Survivors number of a side in Battle Overview: the troops that were neither lost nor hurt |
| Skill page | the screen that opens when you tap one of a hero's skills; it shows the skill's level and its text |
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

## Three sets of skill pages, no battle (any time)

| Please send | Why |
|---|---|
| TaMouThee's Wayne: the first-skill page, showing its level | the three Waynes of test 8E fit best if A A Ron's is level 4, TaMouThee's level 3 and JayKwalynn's level 5; the sheet only said level 4 for all three |
| JayKwalynn's Wayne: the first-skill page, showing its level | the same question |
| Alpaca's Gatot: the pages of all three skills, showing each level | test 3D was fought with Gatot at 3, 3, 3 on the sheet's word, and its numbers sit a few percent above what 3, 3, 3 gives |

## Sessions

| Session | Battles | When | Needs the whale |
|---|---|---|---|
| 8 | the standard battle, Test 10, Test 11 | any day without a state buff | no |
| 9 | Test 12, Test 13 | any day without a state buff | yes |
| optional | Test 3E | any day, low priority | no |
| any time | the skill pages above | any day | no |

Session 8 needs no whale. Test 10 is compared with the standard battle of the same day, so fight that first. Session 9
is compared with the whale's battles of 19 October, which had no state buff, so wait for a day without one.

## Gap 8: does one more troop make the whole side hit harder? (Mia with three classes)

Test 8D, fought again on 19 October, gave 174 turns with Mia and minimart's Lancer, against 231 for the standard battle.
That is more than Mia alone explains. Test 10 asks the plain question: what does the Lancer do with no Mia?

### Test 10: the standard garrison plus minimart's Lancer, no joiner hero

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey, in the RTS headquarters |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison and minimart's 1 T1 Lancer, no badge |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

The same as test 8D with Mia taken out. Fight it right after today's standard battle. Open minimart's row in Battle
Details so that the Lancer's own kills are shown. No chance skill acts on the length of this battle, so one battle
reads exactly.
Expect: 228 to 231 turns if the Lancer only adds its own hits (227.6 is the 231 reduced by the Lancer's share of the
hits, about 1.5 percent); about 220 turns if a side with more troops hits harder, as the engine assumes.
This tells us: whether the fourteenth troop alone makes the whole garrison hit harder, which decides how much of Mia's
gain with three classes is real.

## Müller against Alpaca: how damage depends on how many troops stand

Alpaca's Infantry beat Colonel Müller's by about 7 percent more than their stat panels say, in July and in October,
every time with equal armies. We do not yet know how damage depends on the number of troops that stand.

### Test 11: Colonel Müller 1,000 against Alpaca 500

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Alpaca (encampment) |
| Troops | 1,000 T1 Infantry, no badge | 500 T1 Infantry, badge 1 |
| Heroes | none | none |
| Joiner heroes | none | none |

Alpaca stays in the [RTS] alliance, as on 17 October; her stat panel changes with the alliance tag, so write down which
tag the report shows. Who attacks does not matter (tests 2-1 and 2-2 lost the same troops). Send exactly these troop
counts. The report has no turn count; read "Keeps" for Colonel Müller.
Expect: Müller keeps about 765 of his 1,000 if the engine's rule plus Alpaca's 7 percent edge holds; 870 to 885 if
damage grows in step with the number of troops standing; 600 to 640 if only a front line fights.
This tells us: the rule for how damage depends on the number of troops, and whether Alpaca's 7 percent edge stays the
same when the armies are not equal.

## Gap 1: troops above T10, what is still open

Measured on 19 October: every tier above T10 hits about 1.17 to 1.18 times harder and is about 1.17 to 1.18 times as
hard to kill as the tier below, in all three classes. Two readings behind the Marksman and Lancer numbers are not yet
separated, and each of the next two tests separates one.

### Test 12: the whale's T12 Infantry and T10 Infantry together

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | 1 T12 Infantry and 1 T10 Infantry | 5,000 T1 Infantry, no badge |
| Heroes | Gatot (skills 5, 5, 5) | none |
| Joiner heroes | none | none |

A normal attack. Heal Müller back to 5,000 before the battle. The whale must show 0 injured.
Expect: about 700 turns if each troop hits as it does alone (the T12 Infantry removes 4.16 troops a turn and the T10
Infantry 3.00, together 7.16; 5,000 divided by 7.16 is 699); about 495 turns if having a second troop makes both hit
harder, as the engine assumes (699 divided by the square root of 2).
This tells us: how much of the Marksman and Lancer ladders is a real step and how much is the extra troop.

### Test 13: the whale's T10 Lancer against half of Müller's troops

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | 1 T10 Lancer | 2,500 T1 Infantry, no badge |
| Heroes | none | Gatot (skills 2, 2, 2) |
| Joiner heroes | none | none |

The same as test 1I battle 1 (311 turns against 5,000), with half the defenders. Heal Müller to 2,500 before the
battle; Müller will lose some troops and the report shows how many. Read as an average (the Lancer has chance skills).
Expect: about 440 turns if Müller's output falls with the square root of his standing troops (311 times the square root
of 2); about 620 turns if it falls in step with them (311 times 2).
This tells us: how fast a defender's damage falls as his troops die, which fixes the toughness of every tier above T10.

## Gap 3: how the size of Gatot's shield grows (optional, low priority)

Measured: the shape (a fixed amount once per turn for the whole class), about 0.41 to 0.45 troops a turn at level 2 and
about 0.50 at level 3. Whether it grows with the level is open. The three Gatot skill pages above come first; this
battle is only worth fighting if Alpaca has the troops.

### Test 3E (optional): Alpaca's Gatot with a large army

| | Attacker | Defender |
|---|---|---|
| Player | Alpaca | Mr Garvey, in the RTS headquarters |
| Troops | 4,000 to 5,000 T1 Infantry, badge 1 | the standard garrison |
| Heroes | Gatot (skills 3, 3, 3 until her skill pages say otherwise) | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

The same as test 3D (153 turns with 1,000 troops) with four to five times the troops. Fight the standard battle first.
Expect: about 765 turns and about 255 Aisling firings (five times 3D). No number is frozen for the shield itself: this
battle measures it.
This tells us: whether the shield grows with its level or stays the same.

---

# Done (fought or answered; nothing to do here)

## Fought, rounds 1 to 3 (17, 18 and 19 October)

| Test | What it measured | Result | Status |
|---|---|---|---|
| Standard battle | the day's reference | 231 turns, Aisling 77 firings and 237 kills | done |
| 1A | how hard 5 T10 and 5 T11 Marksmen are to kill | 67 and 79 turns: T11 1.17 times as hard to kill (the stats promise 1.36) | done |
| 1B | how hard T10 and T11 Marksmen hit | T11 hits 1.235 times as hard on turns, 1.167 on Aisling kills | done |
| 1C | how hard the whale's T10, T11 and T12 Infantry hit | T11 1.17 times T10; T12 1.18 times T11, about half what its stats promise | done |
| 1D | how hard T11 and T12 Marksmen are to kill | 284 and 374 turns on 18 October: T12 1.08 to 1.18 times as hard to kill as T11, depending on how Müller's damage falls as his troops die (stats promise 1.31); Test 13 decides | done, one reading left to Test 13 |
| 1E | how hard T10 and T11 Marksmen are to kill (whale) | 251 and 301 turns, Müller lost 1,004 and 1,399: about 1.17 times per tier (stats promise 1.30) | done |
| 1F | how hard T10, T11 and T12 Marksmen hit (whale) | 241, 216 and 162 turns: about 1.17 times harder per tier (stats promise 1.20 and 1.22); Test 12 settles the Infantry's share | done |
| 1G | how hard T10, T11 and T12 Infantry are to kill | 122, 144 and 169 turns: 1.18 and 1.17 times per tier (stats promise 1.16 and 1.23) | done |
| 1H | how hard T10, T11 and T12 Lancers hit | 368, 334 and 297 turns: 1.18 and 1.17 times per tier (stats promise 1.17 and 1.235); Test 12 settles the Infantry's share | done |
| 1I | how hard T10, T11 and T12 Lancers are to kill | 311, 364 and 438 turns: 1.18 times per tier (stats promise 1.30 and 1.31) | done |
| 2 | attacker against defender, Alpaca against Müller | identical in both roles: no attacker or defender bonus | done |
| 3A, 3B, 3C | the size of Gatot's shield | 607, 502 and 304 turns: it blocks a fixed amount once per turn for the whole class | done |
| 3D | Gatot at level 3 on Alpaca | 153 turns, Aisling 51 firings: the shield is about 0.50 troops a turn against 0.41 to 0.45 at level 2, so its growth is open; Gatot's first skill is not inside the stat panel | done; the skill pages and Test 3E are left |
| 4 | a 10 percent Lethality buff | it raises the whole stat (162 turns, both Waynes still joined) | done |
| 5 | Crystal Shield on Alpaca's Infantry | Alpaca's badge-1 Infantry have no Crystal Shield | done |
| 6 | Starfire | 5,000 then 500, a normal attack: it builds up by 1.5 percent every 5 turns, as written, outside a rally too; 1F battle 3 agreed (162 against 158 turns) | done |
| 7 | what is left for a second hit | only the 2,253 survivors of the first hit | done |
| 8A | Mia, level 3 | the Infantry's earlier roll counts for the Marksmen too: 1.225 times | done |
| 8B, 8C | one and two Waynes | 197 and 178 turns: the second Wayne adds about three quarters | done |
| 8D | Mia with one Lancer | 171 turns on 18 October (state buff), 174 turns on 19 October with 58 firings and 234 kills: 1.33 times faster than the standard battle, more than the 1.26 expected | done; Test 10 asks what the Lancer does alone |
| 8E | three Waynes | 152 turns: the third Wayne adds more than the first, which fits best if the three Waynes are levels 4, 3 and 5 | done; the two Wayne skill pages decide |

All results with their numbers: GAME_RULES.md section 6v, "The gap tests of 2026-10-17", "Round 2 of the gap tests"
and "Round 3 of the gap tests"; the findings register rows 6, 7, 10, 25 and 30 to 39
(`ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md`); the reports:
`wos_sim/data/experiments/Lab tests for the eight open gaps/`.

## What each gap gets

| Gap | Settled by these tests | Still open afterwards |
|---|---|---|
| Troops above T10 (gap 1) | Test 12: whether a second troop lifts both; Test 13: how a defender's damage falls as his troops die | the exact Marksman and Lancer steps if the answer lies between the two readings; whether the Infantry T12 step is 1.17 or 1.12 |
| Mia with three classes (gap 8) | Test 10: what the fourteenth troop does alone | Mia's coverage with three classes, if Test 10 does not explain 1.33 |
| Wayne copies (gap 8) | the two Wayne skill pages: the levels | the copy rule if both read level 4 |
| Gatot's shield (gap 3) | the Gatot skill pages: Alpaca's levels; Test 3E (optional): the growth | the size law in the game's own units |
| Müller against Alpaca | Test 11: how damage depends on the number of troops | the cause of Alpaca's 7 percent edge, if it does not follow from Test 11 |
| Crystal Gunpowder's chance | no test: the counts of every Marksman battle add to it | whether it is 26 percent a roll or 30 percent with a different re-roll rule |

## Answers recorded

- Colonel Müller, Alpaca and the whales can attack the RTS headquarters. No test attacks a city.
- An encampment or a building garrison may defend with no hero; a city may not.
- An encampment holds one character only. Every test with joiners, the standard battle included, has been fought in
  the RTS headquarters (18 October); the reports of 9, 10 and 17 October that say "encampment" for those battles mean
  the RTS headquarters.
- A fourth character can join the RTS headquarters with 1 T1 Infantry (badge 6 or more) and Wayne at level 4
  (18 October). JayKwalynn's Infantry is badge 8 (19 October).
- minimart does not have 2,000 plain T1 Infantry; Alpaca has at least 1,000 T1 Infantry, all with a badge. The Lancer in
  test 8D is minimart's (19 October).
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
- The plus 10 on every Lethality row on 18 October is the president's state buff, for 24 hours (18 October). 19 October
  had no state buff.
- The Bonus Overview page equals the stat panel: a battle panel row is Troops' line plus the class line, and no bonus
  outside the 12 rows exists (Colonel Müller's and Alpaca's pages, 19 October).
- Alpaca's panel differs by her alliance tag: in [Lab] her Defense, Lethality and Health are 7, 10 and 2 points higher
  than in [RTS] (19 October); this is not a penalty from Colonel Müller.

## Dropped (not needed or not possible)

| Dropped | Why |
|---|---|
| Repeats of 8A and 3A; Mia with Gatot on the attacker; the standard battle without Aisling | already fought, or it only matters in this small set-up |
| Indomitable Wall and Meridian Phalanx | they act only in the first 5 turns, at 1.8 and 3 percent for one whale; only a rally of 8 whales with T12 would show them |
| Crystal Shield's size | no account can switch it off, and comparing two accounts mixes in their own difference |
| What Sonya's bonus adds into | it would need a pet change, a permanent upgrade |
| Aisling's skill pages; troop information pages; the boost screenshot | already answered |
| Round 1 screenshots: pet pages, widget tables, Ling Xue's page | no open question needs them |
| The Bonus Overview screenshots of Alpaca and Colonel Müller | received and read on 19 October |
| The whale's T12 Infantry with one plain T1 Infantry | Test 12 asks the same question with the whale's own troops |

The 9 to 10 October jump (378 then 249 turns with the same 53-point rise that later gave exactly 1.078 times) is
recorded as that night's permanent upgrade and no longer chased.

---

## OCR agent instruction prompt

Paste this block to the agent that reads the screenshots.

````
OCR AGENT INSTRUCTION PROMPT: Lab tests for the eight open gaps, round 4, sheet wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md (version 12)

You turn Whiteout Survival battle-report screenshots into one JSON file per battle for the WoS Battle Simulator repo
(E:\WOS\Battle Simulator). Follow .claude/skills/wos-battlereport-ingestion/SKILL.md and references/schema.md exactly
(schema v2, key order). Never invent a value: anything not on a screen is null and listed in _validation.missing.
Record what the SCREENS show; where they differ from the sheet's set-up, record the screen and flag the difference.

Where: the screenshots Martin gives you for one session. Output folder: wos_sim/data/experiments/Lab tests for the
eight open gaps/ (append; never overwrite the existing reports). File name:
<TestId>_<Attacker>_v_<Defender>_<what changed>_<YYYYMMDD_HHMMSS>.json, time from the Battle Overview header. TestIds:
S0-8 for the standard battle of session 8; 10; 11; 12; 13; 3E (optional).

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
| S0-8 | turns; Aisling second and third skill triggers and third skill kills; defender injured = 0; flag any Lethality row 10 points above the last standard battle (a state buff) | defender Gatot |
| 10 | turns; Aisling triggers and kills; minimart's row opened (the Lancer's own kills, its owner, tier and badge); no Mia and no joiner hero on the screen; defender injured = 0 | defender Gatot |
| 11 | both sides' Troops, Losses, Injured, Lightly Injured and Survivors; Colonel Müller's Survivors; both sides' 12 stat rows; Alpaca's alliance tag as the report or profile shows it ([RTS] or [Lab]); no heroes | none: no hero, so no turn count |
| 12 | turns; the whale's two troop icons (class, tier, badge, count); Müller's Injured, Lightly Injured and Survivors; every troop-skill row on the whale's side with Triggered and Kills; attacker injured = 0 | attacker Gatot (the whale's) |
| 13 | turns; the whale's single Lancer out; Müller's starting count (2,500), Injured, Lightly Injured and Survivors; every troop-skill row on the whale's side with Triggered and Kills | defender Gatot (Müller's) |
| 3E (optional) | turns; Aisling triggers and kills; Alpaca's troop count; her Gatot's hero level and skill levels as the card or a skill page shows them; defender injured = 0 | defender Gatot (Mr Garvey's) |
The skill pages (TaMouThee's and JayKwalynn's Wayne first skill; Alpaca's Gatot three skills) are not battles: for each,
transcribe the hero name, hero level, skill name, skill level and every percentage printed, with the screenshot path,
into a "Skill pages" section of the folder's README. Do not make a battle JSON for them.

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
