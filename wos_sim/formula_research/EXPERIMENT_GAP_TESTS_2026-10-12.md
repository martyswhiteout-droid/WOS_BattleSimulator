# Lab tests for the eight open gaps (version 4, 2026-10-17: round 2 added after the first session)

Written with the skill `.claude/skills/WOS-BattleExperiment-Writing`. This version follows Martin's answers of
2026-10-17: no battle ever attacks a city, every defender is an encampment; an encampment may have no hero; T10 to T12
Infantry and T12 Marksmen exist only on whale accounts, and a whale only ever attacks with its own small march; T10 and
T11 Marksmen are on A A Ron, Mr Garvey and TaMouThee; minimart has no 2,000 plain T1 Infantry; Alpaca has at least 1,000
T1 Infantry with a badge; no permanent upgrades, only temporary buffs. Expected numbers are frozen from the battles of 9
and 10 October with the turn model in `wos_sim/data/experiments/More_Joiner_Tests_2026-10-09/more_joiners_fit.py`.

## Words used in this sheet

| Word | Meaning |
|---|---|
| Turns | the number next to Gatot's second skill in Skill Details. It counts one per turn, so it is the length of the battle |
| Aisling kills | the kills next to Aisling's third skill in Skill Details |
| Badge | the Fire Crystal number on a troop's icon. No badge means an ordinary troop |
| The standard garrison | Mr Garvey 1 T1 Infantry, badge 8; A A Ron 1 T1 Infantry, badge 6; TaMouThee 1 T1 Infantry, badge 5; minimart 10 T5 Marksmen, no badge |
| The five screens | Battle Overview; troop comparison with Stat Bonuses; the Notes on Special Bonuses popup (the ! icon); Skill Details for every hero card on both sides; Battle Details with every player's row opened |

## Rules for every session

1. Fight the standard battle first, every session.
2. Capture the five screens for every battle.
3. If a side that is supposed to take no damage shows any injured, stop and send that report.
4. Where a test says "heal between battles", bring the troops back to the stated number before the next battle.

---

## The standard battle (fight it first, every session)

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

Latest result (10 October 11:46): 249 turns, Aisling 83 firings and 236 kills. Every expected number below assumes 249;
on the day it is rescaled to that day's standard battle with the same formula.

---

## Gap 1: troops above T10

The engine has no measured numbers for how hard T11 and T12 troops hit or how hard they are to kill.

### Test 1A: how hard T10 and T11 Marksmen are to kill

| | Attacker | Defender |
|---|---|---|
| Player | A A Ron | Colonel Müller (encampment) |
| Troops | battle 1: 5 T10 Marksmen; battle 2: 5 T11 Marksmen | 5,000 T1 Infantry, no badge |
| Heroes | none | Gatot (skills 2, 2, 2) |
| Joiner heroes | none | none |

Heal Müller back to 5,000 between battles. If battle 1 lasts under 30 turns, fight both again with 20 Marksmen.
Expect: no prediction: these battles measure what the engine guesses today.
This tells us: how much tougher a T11 Marksman is than a T10 one.

### Test 1B: how hard T10 and T11 Marksmen hit

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | Mr Garvey 1 T1 Infantry, badge 8, and battle 1: Mr Garvey's own 10 T10 Marksmen, battle 2: Mr Garvey's own 10 T11 Marksmen; A A Ron 1 T1 Infantry, badge 6; TaMouThee 1 T1 Infantry, badge 5; minimart sends nothing |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

Mr Garvey's Marksmen have chance skills (Volley, Gunpowder). Their trigger counts should appear as extra rows under
Aisling's card: capture them.
Expect: no prediction: these battles measure what the engine guesses today.
This tells us: how hard T10 and T11 Marksmen hit compared with T5, and how big Volley and Gunpowder really are.

### Test 1C: how hard T10, T11 and T12 Infantry hit (whale)

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | battle 1: 1 T10 Infantry; battle 2: 1 T11 Infantry; battle 3: 1 T12 Infantry | 5,000 T1 Infantry, no badge |
| Heroes | Gatot only | none |
| Joiner heroes | none | none |

Heal Müller back to 5,000 between battles. Turns here is the WHALE's Gatot second skill. The whale must show 0 injured.
Expect: no prediction: these battles measure what the engine guesses today.
This tells us: how hard T10, T11 and T12 Infantry hit, all on one set of stats.

### Test 1D: how hard T11 and T12 Marksmen are to kill (whale)

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Mr Garvey (encampment) |
| Troops | battle 1: 1 T11 Marksman; battle 2: 1 T12 Marksman | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

Battle 1 is also a safety check: if Mr Garvey's side shows any injured, stop.
Expect: no prediction: these battles measure what the engine guesses today.
This tells us: how much tougher a T12 Marksman is than a T11 one.

---

## Gap 2: army size

No small test can show how 1.5 million troops behave. Two things can be done.

### Test 2: does being the attacker, or the account, cause the 6 percent mismatch

| | Attacker | Defender |
|---|---|---|
| Player | battle 1: Alpaca; battle 2: Colonel Müller | battle 1: Colonel Müller (encampment); battle 2: Alpaca (encampment) |
| Troops | 1,000 T1 Infantry, each player's own badge | 1,000 T1 Infantry, each player's own badge |
| Heroes | none | none |
| Joiner heroes | none | none |

Fight it after test 5, which measures what Alpaca's badge adds.
Expect: worked out from the two captured stat panels and test 5 after the battles.
This tells us: if the attacker does worse in both battles, being the attacker costs something; if Müller does the same
in both roles, the mismatch belongs to the account.

### The check at full size

After gaps 1, 3, 4 and 6 are measured, the 13 real battles are replayed once. If the engine then lands inside their
spread, army size is handled; if battles still run about twice too long, army size is the remaining cause.

---

## Gap 3: the size of Gatot's shield

Measured on 10 October: the shield blocks a fixed amount each turn. Its size is not measured.

### Test 3A: Gatot back on the attacker

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | Gatot (skills 2, 2, 2) | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

Expect: 650 to 656 turns if the shield blocks a fixed amount each turn; 677 if it blocks a share. Aisling kills per
firing about 1.14.
This tells us: the shield's exact size, to about one turn.

### Test 3B: the same with Hendrik helping the defender

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | Gatot (skills 2, 2, 2) | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | A A Ron's Hendrik, level 4 |

Expect: 536 to 540 turns if the shield blocks a fixed amount; test 3A divided by 1.20 if it blocks a share.
This tells us: confirms the fixed amount against a stronger killer.

### Test 3C: the same with half the attackers

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 2,500 T1 Infantry, no badge | the standard garrison |
| Heroes | Gatot (skills 2, 2, 2) | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

Expect: 325 to 328 turns if one shield covers all of Müller's Infantry each turn; clearly fewer if every troop carries
its own shield.
This tells us: whether a Gatot shield on a 600,000-troop wall is one shield or 600,000.

---

## Gap 4: how a 10 percent buff and the pets fit into the stats

### Test 4: a 10 percent Lethality buff on Mr Garvey

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment), with a 10 percent Lethality buff item active |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

If you only have an Attack buff, use it and tell me.
Expect: 226 turns if the buff multiplies the whole stat, as Sonya's widget did; 234 if it joins the part fed by pets;
245 if it is simply added to the panel total. With an Attack buff: 226 against 248.
This tells us: how buffs combine with the stats every real battle runs on.

### Screenshots, no battle

For Mr Garvey, minimart, Colonel Müller, Alpaca, A A Ron, TaMouThee and your whale: the Bonus Overview page and the Pet
Stat Bonuses Details page.

---

## Gap 5: chance skills

Test 1B checks Volley and Gunpowder on Marksmen. This test checks Crystal Shield on an Infantry wall.

### Test 5: Infantry with Crystal Shield as the victims

| | Attacker | Defender |
|---|---|---|
| Player | Alpaca | Mr Garvey (encampment) |
| Troops | 1,000 T1 Infantry, Alpaca's badge | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | none |

Expect: worked out after the battle from Alpaca's captured stat panel; the difference from that number is what Crystal
Shield blocked.
This tells us: the real size of Crystal Shield's protection, which every T10 to T12 Infantry wall carries.

---

## Gap 6: the T12 troop skills

The texts and per-level values were already recorded on 4 July (GAME_RULES section 6e) and your screenshots of 17
October match them exactly (the level-3 values 1.8, 3 and 1.5 percent). What has never been measured is whether a battle
applies them as written. Tests 1C and 1D are not affected by them: in 1C only the whale's Infantry deals damage, and in
1D the whale's Marksman is the victim. Starfire is the one that matters most: summed over 8 rally members it can add
about 12 percent to Marksman damage every 5 turns.

### Test 6: does Starfire build up every 5 turns

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | 1 T12 Infantry and 1 T12 Marksman | battle 1: 5,000 T1 Infantry, no badge; battle 2: 2,500 T1 Infantry, no badge |
| Heroes | Gatot only | none |
| Joiner heroes | none | none |

Start it as a rally led by the whale alone if the game lets you rally an encampment, otherwise as a normal attack, and
tell me which. Heal Müller between battles. The whale must show 0 injured. If battle 1 lasts under 150 turns, stop: it
is too short to tell the readings apart.
Expect: battle 2 lasts exactly half of battle 1, to one turn, if Starfire does not build up (or is not active in this
kind of march); 52 to 56 percent of battle 1 if it builds up by 1.5 percent every 5 turns, more for longer battles.
This tells us: whether Starfire's build-up is real, and whether it works outside a rally or garrison.

---

## Gap 7: what is left for the next hit

Already settled by you: a whale joining a garrison always leads it. The 10 October battles also show that troops sent
to a garrison fight on the leader's stats.

### Test 7: two hits on the same encampment within one minute

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | 1 T10 Infantry | 5,000 T1 Infantry, no badge, NOT healed between the two hits |
| Heroes | Gatot only | none |
| Joiner heroes | none | none |

Fight it as test 1C battle 1, then again at once with the same march, then heal Müller before test 1C battle 2.
Expect: the defender's Troops in the second report reads 5,000 if nothing is lost between hits; the number of lightly
injured from the first report if only those return; fewer if neither returns.
This tells us: how much of a garrison is left for the second and third rally. An encampment may behave differently
from a city or a building garrison; the result is recorded as the encampment rule.

---

## Gap 8: hero questions left open

### Test 8A: Mia alone

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | TaMouThee's Mia, level 3 |

Expect: 216 turns if Mia is worth her stated 15 percent; 211 if she is worth the 18 percent seen on 9 October.
This tells us: Mia's real size.

### Test 8B: one Wayne

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | A A Ron's Wayne, level 4 |

Expect: 211 turns.
This tells us: one Wayne's value with nothing in the way.

### Test 8C: two Waynes

| | Attacker | Defender |
|---|---|---|
| Player | Colonel Müller | Mr Garvey (encampment) |
| Troops | 5,000 T1 Infantry, no badge | the standard garrison |
| Heroes | none | Gatot (skills 5, 5, 5); Aisling (skills 1, 1, 4) |
| Joiner heroes | none | A A Ron's Wayne, level 4; TaMouThee's Wayne, level 4 |

Expect: 183 turns if two Waynes give double; 190 if the second gives three quarters.
This tells us: whether a second Wayne is worth a joiner slot.

### Screenshots, no battle

The widget page with its full level table for Ursar, Dominic, Viveca, Seigel, Aisling, Estrella, Hank and Sonya; Ling
Xue's first skill page at level 5.

---

## Sessions

| Session | Battles | Needs the whale |
|---|---|---|
| 1 | standard battle, 3A, 3B, 3C, 4, 8A, 8B, 8C | no |
| 2 | standard battle, 1A (2 battles), 1B (2 battles), 5, 2 (2 battles) | no |
| 3 | standard battle, 1C (3 battles, battle 1 twice for test 7), 1D (2 battles), 6 (2 battles) | yes |
| any time | all screenshots | no |

## What each gap gets

| Gap | Settled by these tests | Still open afterwards |
|---|---|---|
| 1 Troops above T10 | Infantry hitting T10 to T12; Marksmen hitting T10 and T11; Marksmen toughness T10 to T12 | Lancers; Infantry toughness above T10 |
| 2 Army size | the 6 percent mismatch | anything above 20,000 a side, checked only through the 13 real battles |
| 3 Gatot shield | its size, against a stronger killer, one shield or many | nothing |
| 4 Buffs and pets | how a buff combines; every account's pet numbers | which part of the pet bonus Sonya uses |
| 5 Chance skills | Volley, Gunpowder, Crystal Shield sizes | every chance skill at army size stays a spread |
| 6 T12 skills | whether Starfire builds up; texts and values already confirmed | Indomitable Wall and Meridian Phalanx in a real 8-member rally |
| 7 Garrisons | what an encampment keeps for the next hit | cities and building garrisons; healing over hours |
| 8 Heroes | Mia, Wayne copies, widget levels, Ling Xue | nothing |

## Answers recorded (2026-10-17)

- Colonel Müller, Alpaca and the whales can attack Mr Garvey's encampment. No test attacks a city.
- An encampment or a building garrison may defend with no hero; a city may not.
- Mr Garvey's encampment can hold exactly the troops a test names.
- minimart does not have 2,000 plain T1 Infantry, so test 2 uses Alpaca and Colonel Müller at 1,000 each.
- Alpaca has at least 1,000 T1 Infantry, all with a badge.

---

## Round 2 (after the session of 17 October)

Results of round 1 are in GAME_RULES section 6v ("The gap tests of 2026-10-17"). Round 2 repeats what failed or was
not fought, and asks four checks.

### Checks, no battle

| Check | Why |
|---|---|
| Was test 4 (the 10 percent buff) fought with the two Wayne joiners still in Mr Garvey's encampment? | its 162 turns equal test 8C's 178 divided by 1.10 |
| TaMouThee's Mia, first skill page with its level | Mia read 24 percent, more than level 3 gives |
| Mr Garvey's Aisling, all three skill pages with levels; and anything else changed on Mr Garvey between 9 October evening and 10 October morning | the jump between those days is not explained by the stat panel |
| The troop information page (stats) of Colonel Müller's T1 Infantry and of Alpaca's T1 Infantry | the engine favours Müller over Alpaca by more than their panels explain |

### Test 1A, battle 2: how hard T11 Marksmen are to kill

| | Attacker | Defender |
|---|---|---|
| Player | A A Ron | Colonel Müller (encampment) |
| Troops | 5 T11 Marksmen | 5,000 T1 Infantry, no badge |
| Heroes | none | Gatot (skills 2, 2, 2) |
| Joiner heroes | none | none |

Heal Müller back to 5,000 first.
Expect: no prediction; battle 1 with 5 T10 Marksmen took 67 turns.
This tells us: how much tougher a T11 Marksman is than a T10 one.

### Test 1D, redone: how hard T11 and T12 Marksmen are to kill (whale)

| | Attacker | Defender |
|---|---|---|
| Player | your whale | Colonel Müller (encampment) |
| Troops | battle 1: 1 T11 Marksman; battle 2: 1 T12 Marksman | 5,000 T1 Infantry, no badge |
| Heroes | none | Gatot (skills 2, 2, 2) |
| Joiner heroes | none | none |

Heal Müller back to 5,000 between battles. Müller will lose some troops; that is expected here.
Expect: no prediction. The first try against Mr Garvey broke his shield; Müller's 5,000 cannot be broken by one troop.
This tells us: how much tougher a T12 Marksman is than a T11 one.

### Test 5, redone: Infantry with Crystal Shield as the victims

| | Attacker | Defender |
|---|---|---|
| Player | battle 1: Alpaca; battle 2: A A Ron | Colonel Müller (encampment) |
| Troops | battle 1: 100 T1 Infantry, badge 1; battle 2: 100 T1 Infantry, badge 6 | 5,000 T1 Infantry, no badge |
| Heroes | none | Gatot (skills 2, 2, 2) |
| Joiner heroes | none | none |

Heal Müller between battles. If A A Ron has fewer than 100, send what he has and tell me the number.
Expect: worked out from the two captured panels; battle 2 lasts longer than its panel predicts by what Crystal Shield
blocked.
This tells us: the real size of Crystal Shield's protection on an Infantry wall.

### Test 6, unchanged

As written in gap 6 above (whale, 1 T12 Infantry and 1 T12 Marksman, against Müller's 5,000 then 2,500, no hero).

### Round 2 session

| Session | Battles | Needs the whale |
|---|---|---|
| 4 | standard battle, 1A battle 2, test 5 (2 battles) | no |
| 5 | 1D (2 battles), test 6 (2 battles) | yes |
| any time | the four checks | no |

## OCR agent instruction prompt

Paste this block to the agent that reads the screenshots.

````
OCR AGENT INSTRUCTION PROMPT: Lab tests for the eight open gaps, sheet wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md

You turn Whiteout Survival battle-report screenshots into one JSON file per battle for the WoS Battle Simulator repo
(E:\WOS\Battle Simulator). Follow .claude/skills/wos-battlereport-ingestion/SKILL.md and references/schema.md exactly
(schema v2, key order). Never invent a value: anything not on a screen is null and listed in _validation.missing.
Record what the SCREENS show; where they differ from the sheet's set-up, record the screen and flag the difference.

Where: the screenshots Martin gives you for one session. Output folder: wos_sim/data/experiments/GapTests_<YYYY-MM-DD of
the session>/. File name: <TestId>_<Attacker>_v_<Defender>_<what changed>_<YYYYMMDD_HHMMSS>.json, time from the Battle
Overview header. TestIds: S0-<session number> for the standard battle; 1A-1, 1A-2, 1B-1, 1B-2, 1C-1, 1C-2, 1C-3, 1D-1,
1D-2, 2-1, 2-2, 3A, 3B, 3C, 4, 5, 6-1, 6-2, 7 (the immediate repeat of 1C-1), 8A, 8B, 8C; round 2: 1A-2, 1D-R1, 1D-R2,
5-R1, 5-R2.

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
| S0 | turns; Aisling second and third skill triggers and third skill kills; defender injured = 0 | defender Gatot |
| 1A-1, 1A-2 | turns; A A Ron's Marksmen count and injured; any injured on Müller's side | defender Gatot (Müller's) |
| 1B-1, 1B-2 | turns; Aisling triggers and kills; every troop-skill row under Aisling with its count; kills per player; defender injured = 0 | defender Gatot |
| 1C-1, 1C-2, 1C-3 | turns; Müller's Injured, Lightly Injured, Survivors; attacker injured = 0 | attacker Gatot (the whale's) |
| 7 | the defender's Troops in this second report; full report as above | attacker Gatot (the whale's) |
| 1A-2 | turns; A A Ron's Marksmen count and injured; any injured on Müller's side | defender Gatot (Müller's) |
| 1D-R1, 1D-R2 | turns; the whale's single Marksman out; Müller's injured and lightly injured | defender Gatot (Müller's) |
| 5-R1, 5-R2 | turns; the attacker's 12 panel rows and badge; every troop-skill row on the attacker side (Crystal Shield count) | defender Gatot (Müller's) |
| 6-1, 6-2 | turns; Müller's Injured, Lightly Injured, Survivors; whether it was a rally or a normal attack; the whale's T12 skill levels if shown; attacker injured = 0 | attacker Gatot (the whale's) |
| 1D-1, 1D-2 | turns; the whale's single Marksman out; defender injured = 0 (safety stop) | defender Gatot |
| 2-1, 2-2 | both sides' Troops, Losses, Injured, Lightly Injured, Survivors; both stat panels; no hero, so no turn count | none |
| 3A, 3B, 3C | turns; Aisling triggers and kills; Müller's Gatot second-skill count as well; Hendrik's level in 3B; defender injured = 0 | defender Gatot |
| 4 | turns; Aisling triggers and kills; the buff line in the special popup; Mr Garvey's 12 panel rows; defender injured = 0 | defender Gatot |
| 5 | turns; Aisling triggers and kills; Alpaca's 12 panel rows and badge; any troop-skill row on Alpaca's side; defender injured = 0 | defender Gatot |
| 8A, 8B, 8C | turns; Aisling triggers and kills; every joiner hero and level; defender injured = 0 | defender Gatot |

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
