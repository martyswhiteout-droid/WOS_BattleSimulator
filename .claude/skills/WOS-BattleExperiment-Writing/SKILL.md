---
name: WOS-BattleExperiment-Writing
description: Use whenever a Whiteout Survival lab battle (an experiment Martin will fight in game) has to be designed or written up - "design a test", "what battles should I fight", "how do I verify X", "close this gap", "write the experiment", or any open engine question that needs new battle reports. Covers the thought process (one unknown, a proven set-up, chance kept out, frozen predictions, safety) and the exact plain-language table format Martin accepted on 2026-10-12. Not for ingesting reports that already exist (use wos-battlereport-ingestion) or for joiner recommendations (use WOS-optimal-joiner-analysis).
---

# WoS battle-experiment writing

A lab battle is expensive for Martin (troops, time, healing) and is read exactly: one battle must answer one question,
whatever comes out. Design so that every possible result moves the engine, and write so that Martin can set it up in
game without asking anything.

Reference output Martin accepted: `wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md` (version 3).

## Part 1. The thought process (do every step, in order)

1. **Name the unknown in one sentence**, and the engine number it feeds. "How much tougher a T12 Marksman is than a T11
   one" feeds the Marksman target factor above T10. If you cannot name the engine number, the test is not needed.
2. **Check it is not already answered.** Look in `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md`, GAME_RULES.md section
   6v (newest blocks), the Type-1 corpus coverage tables (`wos_sim/data/experiments/_corpus/TYPE1_CORPUS.md`) and the
   data folders' READMEs, AND grep the code (`wos_sim/`, `GAME_RULES.md`, `docs/`) with the Grep tool or with the
   `.venv` folder excluded: on 2026-10-12 a search flooded by library files missed GAME_RULES 6e and `wos_sim/t12.py`,
   and Martin was asked for T12 skill screenshots the repo had held since July. Never ask Martin to fight a battle or
   take a screenshot the record already holds. Also read his earlier ANSWERS (the data folders' README notes such as
   "owner statements carried into this record", and GAME_RULES 6v) before asking a fact again, and never re-fight a
   fought battle as a "starting point": use its recorded numbers, rescaled to the day's standard battle (2026-10-17,
   version 5 of the gap sheet re-asked for 8A, 3A, Aisling's levels and the 9-10 October upgrades; Martin: "I don't want
   to repeat what I've already provided"). Before sending, list every battle and check in a table "already done or
   answered / dropped / still needed" and keep only the last.
3. **Reuse a proven set-up and change one thing.** The standard battle (Part 3) has read exactly to one turn on every
   rung since 9 October. A test is "the standard battle with X changed". Two changes in one battle answer nothing.
4. **Keep chance out of what you read.** Two rules:
   - A troop whose chance skills only PROTECT it (Infantry Crystal Shield, Body of Light; Lancer Incandescent Field)
     may be a killer only where it is never hit (behind a Gatot shield, proven by 0 injured).
   - A troop whose chance skills only ADD DAMAGE (Marksman Volley, Crystal Gunpowder, Flame Charge; Lancer Crystal Lance)
     may be a victim only where its damage is fully absorbed (Mr Garvey's Gatot shield, proven by 0 injured).
   Where neither rule can hold, say so in the test, read the result as an average, and capture the trigger count the
   report prints. Never fit a chance battle (Martin's rule of 9 July 2026).
5. **Pick what to read.** Turns (Gatot's second skill count) is exact to one turn, but only clean when the DYING side has
   no Gatot shield (a shield blocks a fixed amount per turn and bends the turn count). Aisling kills per firing are
   clean even with a shield. Per-player kills (Battle Details) separate mixed killers.
6. **Size the battle.** Aim for 100 turns or more (one turn is then 1 percent). Keep the troop count the same on every
   rung of a ladder so troop-count effects cancel. Victims on the side that must not hurt the killers: start with ONE
   troop when the victim account is strong, and say how many to send next time if the battle is too short.
7. **Fit Martin's constraints** (Part 2). If a design needs something Martin cannot or will not do, redesign; ask only
   for facts you cannot find, and ask them as yes or no questions in one table.
8. **Freeze the expected result before the battle.** Compute it with a script from measured data (never by eye), give
   the number for every competing reading, and say which reading each number belongs to. If nothing can be predicted,
   write "no prediction: this battle measures what the engine guesses today".
9. **Add a safety stop** to any battle that could hurt the side that must stay unhurt: "if X shows any injured, stop
   and send the report".
10. **Order the battles into sessions.** The standard battle first in every session; group by which accounts must be
    online; whale battles in their own session; screenshots any time.
11. **Write the OCR agent instruction prompt** (Part 5) for this experiment: what each test's screens must yield, which
    numbers the analysis reads, and what to flag. Without it the reports come back missing the one number the test was for.
12. **Write it up** (Part 4), save it as `wos_sim/formula_research/EXPERIMENT_<TOPIC>_<YYYY-MM-DD>.md`, commit, and send
    it to Martin with SendUserFile. After the battles: ingest with `wos-battlereport-ingestion`, apply the decision rule
    written in the sheet, record the result in GAME_RULES 6v and the findings register.

## Part 2. Martin's standing constraints (binding)

| Constraint | Consequence for the design |
|---|---|
| Never attack any of Martin's own cities | Every defender is an ENCAMPMENT or a building garrison |
| An encampment holds ONE character only (Martin, 2026-10-18) | A defender with joiners is always a garrison BUILDING: the RTS headquarters (or a flag). The standard battle and every joiner test so far were fought in the RTS headquarters |
| Encampments and building garrisons may have no hero; a city may not | A defender with "no hero" is an encampment or a building |
| Any battle on a day with a state buff (the president's 24-hour Lethality +10, 2026-10-18) | Compare it only with battles of the same buff day; schedule what must chain with it on that day |
| Whale accounts (all T10 to T12 Infantry, all T12 Marksmen) take over any garrison they join | Whales only ATTACK, with their own small march; never put a whale troop into a garrison |
| No permanent upgrades for experiments | Use temporary 10 percent buffs or hero gear only; never ask for a pet, charm, gear or skill level-up |
| One plain value per cell, no jargon, no symbols | See Part 4 |
| Fight the standard battle first in every session | City and account upgrades move it (52 percent between 9 and 10 October) |
| Accounts in one alliance cannot attack each other | [RTS]: Mr Garvey, A A Ron, TaMouThee, minimart. [Lab]: Colonel Müller, Alpaca. Whales can attack either |

### Who has what (as of 2026-10-12; check before relying on it)

| Account | Troops for tests | Heroes for tests |
|---|---|---|
| Colonel Müller | 5,000 T1 Infantry, no badge | Gatot (skills 2, 2, 2) |
| Mr Garvey | 1 T1 Infantry, badge 8; T10 and T11 Marksmen | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| A A Ron | T1 Infantry, badge 6; T10 and T11 Marksmen | Gwen level 4; Sonya level 5; Hendrik level 4; Wayne level 4; Rufus level 5 |
| TaMouThee | T1 Infantry, badge 5; T10 and T11 Marksmen | Sonya level 4; Hendrik level 4; Jasser level 5; Blanchette level 5; Mia level 3; Wayne level 4; Rufus level 5 |
| minimart | 10 T5 Marksmen, no badge; NOT 2,000 plain T1 Infantry | none used |
| A fourth [RTS] character | 1 T1 Infantry, badge 6 or more | Wayne level 4 |
| Alpaca | at least 1,000 T1 Infantry, with a badge | Gatot (skills 3, 3, 3); Aisling (skills 1, 1, 3) |
| Whales | T10, T11 and T12 of every class; very high stats | whatever they own; Gatot for a one-troop march |

## Part 3. The standard battle

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey, in the RTS headquarters |
| Troops | 5,000 T1 Infantry, no badge | Mr Garvey 1 T1 Infantry, badge 8; A A Ron 1 T1 Infantry, badge 6; TaMouThee 1 T1 Infantry, badge 5; minimart 10 T5 Marksmen, no badge |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

The defender never takes damage, so none of its chance skills matters. Latest result (2026-10-17 11:55): 231 turns,
Aisling 77 firings and 237 kills (249 / 83 / 236 on 2026-10-10; 378 / 126 / 189 on 2026-10-09 before an unexplained
jump: never compare across that night without the note in GAME_RULES 6v). Joiner tests add ONE joiner hero on the defender (sent with that player's 1 T1
Infantry, all in the RTS headquarters). Other set-ups used so far: Colonel Müller's encampment as the killer (5,000 T1 Infantry with Müller's Gatot), and a
whale's one-troop march with Gatot attacking an encampment.

## Part 4. The writing format (copy it exactly)

### Document order

A follow-up round (round 2 and later) REWRITES the sheet: "To do" first (only what is still needed, with a session
table), then "Done" with ONE result line per fought test and the recorded answers. Never leave a fought test's full
table above the new requests: on 2026-10-18 Martin read the old round-1 tables as new requests ("why are you making me
do Test 1, 2, 3 and 8 again?"). The full old tables live in the data folder's `sources/snapshots/test_sheet.md`.

1. Title with version and date; one paragraph: the constraints this version follows.
2. "Words used in this sheet": a two-column table defining every game word that is not obvious (Turns, Aisling kills,
   Badge, The five screens). Define a word once; never use a word that is not defined there or plain English.
3. "Rules for every session": numbered, at most four (standard battle first; capture the five screens; stop on any
   injured where none are allowed; heal between battles where stated).
4. The standard battle table, with its latest result.
5. One section per question or gap: one sentence saying what is unknown, then its tests.
6. "Sessions": a table of session, battles, whether a whale is needed.
7. "What each gap gets": a table of gap, settled by these tests, still open afterwards.
8. "Answers recorded" or "Please confirm": owner facts the design relies on, as plain sentences or yes or no questions.
9. "OCR agent instruction prompt": the filled-in template of Part 5, in one fenced block Martin can paste to the agent.

### Every test, identical structure

```
### Test 3B: the same with Hendrik helping the defender

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | Gatot (skills 2, 2, 2) | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | A A Ron's Hendrik, level 4 |

Expect: 536 to 540 turns if the shield blocks a fixed amount; 3A divided by 1.20 if it blocks a share.
This tells us: confirms the fixed amount against a stronger killer.
```

- The heading is the test id and a plain question or description.
- Always the same four rows (Player, Troops, Heroes, Joiner heroes) and two columns (Attacker, Defender).
- Troops: count, tier, class, badge, and whose troops they are. A ladder writes "battle 1: ...; battle 2: ...".
- Heroes: name and the three skill levels; "none" when empty; "Gatot only" for a one-troop march.
- Joiner heroes: "<player>'s <hero>, level <n>"; "none" when empty.
- Below the table: "Expect:" with the frozen numbers, each tied to its reading; "This tells us:" in one sentence. Extra
  instruction lines (heal between battles, stop if injured, send more troops if too short) go between the two.

### Language rules (Martin, 2026-10-10 and 2026-10-12)

- One plain value or phrase per cell; no slashes, stars, brackets, arrows or symbols inside a cell.
- No engine jargon in the sheet: never "clock", "burst", "pile", "cell", "rung", "pooling", "divisor", "factor",
  "instrument", "Type 1 or 2". Say "turns", "kills", "how hard it hits", "how hard it is to kill", "battle 1".
- Numbers as plain whole numbers or two decimals; percentages as "10 percent" in prose.
- Name every account and hero exactly as in game; never an internal label (E02, M05) without saying what it was.
- If a number in the sheet came from a script, the script or its formula is named in a footnote-free line at the top or
  committed beside the sheet.

## Part 5. The OCR agent instruction prompt

Every experiment sheet ends with this prompt, filled in for that experiment, in ONE fenced block. It goes to whichever
agent reads the screenshots (Codex, Claude). Keep the fixed text; fill the angle-bracket fields; the test table lists
every test of the sheet with the one or two numbers that test exists to produce. Keep it under about 60 lines.

````
OCR AGENT INSTRUCTION PROMPT: <experiment title>, sheet <path of the experiment sheet>

You turn Whiteout Survival battle-report screenshots into one JSON file per battle for the WoS Battle Simulator repo
(E:\WOS\Battle Simulator). Follow .claude/skills/wos-battlereport-ingestion/SKILL.md and references/schema.md exactly
(schema v2, key order). Never invent a value: anything not on a screen is null and listed in _validation.missing.
Record what the SCREENS show; where they differ from the sheet's set-up, record the screen and flag the difference.

Where: screenshots in <folder or upload location>. Output folder: wos_sim/data/experiments/<FolderName>/. File name:
<TestId>_<Attacker>_v_<Defender>_<what changed>_<YYYYMMDD_HHMMSS>.json, time from the Battle Overview header. The
standard battle of each session has TestId S0 plus the session number (S0-1, S0-2).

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
<one row per test: id; the observables, e.g. "turns, Aisling third-skill triggers and kills, defender injured = 0";
 which hero's second-skill count is the turn count, e.g. "defender Gatot" or "the whale's Gatot">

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

How to fill the per-test table: one row per test of the sheet, the standard battle first. "Must record" names only what
that test is for (turns; Aisling third-skill kills; the troop-skill rows under Aisling; per-player kills; the
defender's Troops in a second report; the buff line in the special popup), plus "defender injured = 0" or "attacker
injured = 0" wherever the sheet has a safety stop. "Turns are" names the hero card whose second-skill count is the
turn count in that test.

## Part 6. Checklist before sending

- Each test changes exactly one thing from the standard battle or from the battle before it in the same ladder.
- Each test obeys the two chance rules, or says plainly that it is read as an average.
- Each test respects every row of Part 2 (no city, no whale in a garrison, no upgrade, alliances can fight).
- Every expected number was computed by a script from measured data and is tied to a named reading.
- Every table has the four rows and two columns; no cell holds two values.
- Sessions and "what each gap gets" tables are present; the OCR agent instruction prompt is filled in for every
  test; the file is committed and sent.
