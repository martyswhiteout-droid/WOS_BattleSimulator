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
   data folders' READMEs. Never ask Martin to fight a battle the record already holds.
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
11. **Write it up** (Part 4), save it as `wos_sim/formula_research/EXPERIMENT_<TOPIC>_<YYYY-MM-DD>.md`, commit, and send
    it to Martin with SendUserFile. After the battles: ingest with `wos-battlereport-ingestion`, apply the decision rule
    written in the sheet, record the result in GAME_RULES 6v and the findings register.

## Part 2. Martin's standing constraints (binding)

| Constraint | Consequence for the design |
|---|---|
| Never attack any of Martin's own cities | Every defender is an ENCAMPMENT or a building garrison |
| Encampments and building garrisons may have no hero; a city may not | A defender with "no hero" is always an encampment |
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
| Alpaca | at least 1,000 T1 Infantry, with a badge | Gatot (skills 3, 3, 3); Aisling (skills 1, 1, 3) |
| Whales | T10, T11 and T12 of every class; very high stats | whatever they own; Gatot for a one-troop march |

## Part 3. The standard battle

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | Mr Garvey 1 T1 Infantry, badge 8; A A Ron 1 T1 Infantry, badge 6; TaMouThee 1 T1 Infantry, badge 5; minimart 10 T5 Marksmen, no badge |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

The defender never takes damage, so none of its chance skills matters. Latest result (2026-10-10 11:46): 249 turns,
Aisling 83 firings and 236 kills. Joiner tests add ONE joiner hero on the defender (sent with that player's 1 T1
Infantry). Other set-ups used so far: Colonel Müller's encampment as the killer (5,000 T1 Infantry with Müller's Gatot), and a
whale's one-troop march with Gatot attacking an encampment.

## Part 4. The writing format (copy it exactly)

### Document order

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

## Part 5. Checklist before sending

- Each test changes exactly one thing from the standard battle or from the battle before it in the same ladder.
- Each test obeys the two chance rules, or says plainly that it is read as an average.
- Each test respects every row of Part 2 (no city, no whale in a garrison, no upgrade, alliances can fight).
- Every expected number was computed by a script from measured data and is tied to a named reading.
- Every table has the four rows and two columns; no cell holds two values.
- Sessions and "what each gap gets" tables are present; the file is committed and sent.
