# Lab tests for the eight open gaps (version 3, 2026-10-17)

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

### Screenshots, no battle

On your whale: the skill pages of Indomitable Wall, Meridian Phalanx and Starfire, with their full level tables. Tests
1C and 1D already measure T12 troops with these skills included.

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
| 3 | standard battle, 1C (3 battles, battle 1 twice for test 7), 1D (2 battles) | yes |
| any time | all screenshots | for the T12 pages |

## What each gap gets

| Gap | Settled by these tests | Still open afterwards |
|---|---|---|
| 1 Troops above T10 | Infantry hitting T10 to T12; Marksmen hitting T10 and T11; Marksmen toughness T10 to T12 | Lancers; Infantry toughness above T10 |
| 2 Army size | the 6 percent mismatch | anything above 20,000 a side, checked only through the 13 real battles |
| 3 Gatot shield | its size, against a stronger killer, one shield or many | nothing |
| 4 Buffs and pets | how a buff combines; every account's pet numbers | which part of the pet bonus Sonya uses |
| 5 Chance skills | Volley, Gunpowder, Crystal Shield sizes | every chance skill at army size stays a spread |
| 6 T12 skills | their text; T12 troops measured with them | their size alone |
| 7 Garrisons | what an encampment keeps for the next hit | cities and building garrisons; healing over hours |
| 8 Heroes | Mia, Wayne copies, widget levels, Ling Xue | nothing |

## Answers recorded (2026-10-17)

- Colonel Müller, Alpaca and the whales can attack Mr Garvey's encampment. No test attacks a city.
- An encampment or a building garrison may defend with no hero; a city may not.
- Mr Garvey's encampment can hold exactly the troops a test names.
- minimart does not have 2,000 plain T1 Infantry, so test 2 uses Alpaca and Colonel Müller at 1,000 each.
- Alpaca has at least 1,000 T1 Infantry, all with a badge.
