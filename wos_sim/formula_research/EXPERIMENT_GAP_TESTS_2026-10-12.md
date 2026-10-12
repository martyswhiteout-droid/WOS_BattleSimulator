# Lab tests for the eight open gaps (pre-registered 2026-10-12)

Owner: Martin fights the battles. Analysis: the decision rule written under each test, nothing fitted. The gaps are the
eight listed on 2026-10-11 (register `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md`, section D, and STAGE8R_DESIGN
4.11). Every prediction below is frozen today from measured data (GAME_RULES 6v; `More_Joiner_Tests_2026-10-09/
more_joiners_fit.py` turn model; E02 / E03 / C01-C06 of 10 October).

## 0. How every test works

### The instrument (the baseline, fought first in every session)

| | Attacker (the side that dies) | Defender (the side that kills) |
|---|---|---|
| Account | [Lab]Colonel Müller | [RTS]Mr Garvey's city |
| Troops | 5,000 T1 Infantry, no FC badge | Mr Garvey 1 FC8 T1 Infantry, A A Ron 1 FC6 T1 Infantry, TaMouThee 1 FC5 T1 Infantry, minimart 10 T5 Marksmen |
| Heroes | none, both slots vacant | Gatot 5/5/5 (Infantry), Aisling 1/1/4 (Marksman) |
| Joiner heroes | none | none |
| Last result | 249 turns | 83 Aisling S3 firings, 236 S3 kills (E02, 10 Oct 11:46) |

Clock = Gatot's second skill count (one per turn). Burst = Aisling's third skill kills per firing. The garrison never
takes damage, so it never loses a troop and none of its chance skills can change anything we read.

### Two rules that keep chance out of the result

| Rule | Why it works |
|---|---|
| A troop whose chance skills only protect it (Infantry: Crystal Shield, Body of Light) may be a KILLER, as long as it is never hit | A protection proc only fires when the troop is struck; behind a Gatot shield it never is |
| A troop whose chance skills only add damage (Marksmen: Volley, Crystal Gunpowder, Flame Charge) may be a VICTIM, as long as its damage is fully absorbed | The extra damage hits Mr Garvey's Gatot shield and changes nothing; Mr Garvey's 0 injured proves it |

Where a test cannot obey both rules, it says so and is read as an average with the printed trigger count.

### Session rules

1. Fight the baseline first in every session, and again after any upgrade on any account in the test. City upgrades
   moved the baseline by 52 percent between 9 and 10 October.
2. Capture for every battle: Battle Overview; troop comparison with Stat Bonuses; the Notes on Special Bonuses popup;
   Skill Details for every hero card on both sides; Battle Details participants with every row expanded.
3. Capture once per session the skill page of every joiner hero used, and the hero page of every captain.

## 1. Troop tiers above 10

Gap: the engine has no measured kill cells for T11 and T12 and one for T10; every real battle uses them.
Requires the account that owns T10, T11 and T12 troops (the main).

### Test 1A: how hard one T10, one T11, one T12 Infantry hit

| Item | Setting |
|---|---|
| Attacker | the main, a march of exactly ONE Infantry troop of the tier being measured |
| Attacker hero | Gatot only (his shield keeps the troop unhurt, his second skill is the clock) |
| Defender | Colonel Müller's city with its 5,000 T1 Infantry, no defending hero, no reinforcements |
| Rungs | T10, then T11, then T12; heal Müller's troops back to 5,000 between rungs |
| Read | the main's Gatot second-skill count (turns) and Müller's troops put out of the fight |
| Chance | none reaches the result: the main's Infantry protection procs never fire (0 injured on the main proves it) |

Decision: the three kill rates, each on the same main panel, give the T11 and T12 cells as ratios to T10 directly, and
absolute cells through the measured T1 target column. They replace the engine's cube-root extrapolation (20 percent
high at T10). If the battle reaches a turn cap, kills per turn is still the measurement.

Free extra for gap 7: fight the T10 rung a second time immediately after the first (before healing) and read the
defender's troop count in the second report (see test 7C).

### Test 1B: how hard one T10, one T11, one T12 Marksman are to kill

| Item | Setting |
|---|---|
| Attacker | the main, a march of exactly ONE Marksman of the tier being measured, NO hero |
| Defender | the baseline garrison, no joiners, right after a fresh baseline |
| Rungs | T10, then T11, then T12 |
| Read | Mr Garvey's Gatot second-skill count until the main's Marksman is out |
| Chance | none reaches the result: the Marksman's own procs only add damage, absorbed by Mr Garvey's shield |
| Safety | the first rung is the check: Mr Garvey must show 0 injured; if not, stop and send the report |

Decision: the three clocks share the killer, the panel and the pooling, so their ratios are the Marksman target cells
T11 / T10 and T12 / T10 directly.

### Optional 1C: the same as 1B with ONE Infantry per rung, no hero

Infantry walls decide real battles, but the main's Infantry carry Crystal Shield and Body of Light, which fire when they
are struck. The three rungs share the same procs, so their ratios are clean on average; their absolute size waits for
test 5B.

## 2. Scale

Gap: the pooling rule is measured from 1 to 20,000 troops a side; real battles have 1.5 to 1.9 million. NO small test
can measure 1.5 million. What can be done:

### Test 2A: the pooling and the 6 percent residual at 2,000 to 3,000 a side (designed earlier as T1' and T7)

| Rung | Attacker | Defender | Heroes |
|---|---|---|---|
| 2A-1 | Alpaca 2,000 T1 Infantry | Colonel Müller 2,000 T1 Infantry, encampment | none on either side |
| 2A-2 | Alpaca 3,000 | Müller 2,000 | none |
| 2A-3 | Alpaca 2,000 | Müller 3,000 | none |
| 2A-4 | Müller 1,800 | Alpaca 2,000 | none (roles swapped) |

No chance anywhere (T1, no FC, no heroes). Frozen predictions: STAGE8R_DESIGN section 6, rows T1' and T7 (2A-4: Alpaca
keeps 789 with an account term, 675 with no term, 541 with a role term). Decides whether the pooling rule holds at
unequal sizes and whether the Alpaca versus Müller residual is a role or an account effect.

### 2B: the final check at army scale

After gaps 1, 3, 4 and 6 are measured, the 13 real battles are replayed once. If the engine then lands inside their
spread on winners and durations, pooling holds at scale; if durations are still about twice the real ones, pooling at
scale is the remaining cause. This is a distribution check, allowed by the 9 July rule, never a fit.

## 3. The Gatot shield's size

Gap: the shield is a flat absorb per turn (measured 10 October); its size and how it pools are not measured.
All on the instrument; only Colonel Müller changes.

| Test | Change from the baseline | Flat absorb, s from M02 | Flat absorb, s from M05 | Proportional shield |
|---|---|---|---|---|
| 3A | Müller fights WITH Gatot 2/2/2 | 650 turns | 656 turns | 677 turns |
| 3B | 3A plus Hendrik level 4 joining Mr Garvey | 536 turns | 540 turns | 3A divided by 1.203 |
| 3C | 3A with Müller's Gatot second skill one level higher, when upgraded | 667 turns | 676 turns | not used |
| 3D | 3A with Müller fielding 2,500 instead of 5,000 | 325 turns | 328 turns | not used |

Burst in 3A: 1.142 kills per firing (baseline 2.843 divided by 2.490, the measured panel arithmetic of Gatot).
Predictions assume the baseline still reads 249; on the day they are rescaled to the day's baseline with the same
formula (`more_joiners_fit.py` turn model, frozen). Decision: 3A fixes the absorb size to about 0.003 of a turn's damage
per turn of clock; 3B confirms it is flat (the ratio 3A over 3B above 1.203); 3C confirms it grows with the skill level;
3D tells whether one shield covers the whole Infantry each turn (half the turns of 3A) or each troop carries its own
(clearly LESS than half: a per-troop shield shrinks as the troops die, so the second half of a 5,000 wall dies faster
than the first). 3D decides how much a Gatot shield matters on a 600,000-troop wall.

## 4. The panel's pet component

Gap: the Stat Bonuses panel adds every source into one number, but the battle keeps part of the pet Lethality apart
(10 October: the garrison sped up 52 percent where one pile predicts 8.5).

### 4A: screenshots only, no battle

For every account used in the lab (Mr Garvey, minimart, Colonel Müller, Alpaca, nanomart, A A Ron, TaMouThee) and the
main: the Bonus Overview page and the Pet Stat Bonuses Details page, once.

### 4B: one controlled pet step on Mr Garvey

Upgrade one of Mr Garvey's pets so his Marksman Lethality rises by at least 10 points. Screenshot Pet Stat Bonuses before
and after. Fight the baseline right before and right after.

| Marksman Lethality step | One pile | Separate pet pile at 0.60 |
|---|---|---|
| plus 5 points | 247 turns | 242 turns |
| plus 10 points | 245 turns | 234 turns |
| plus 20 points | 242 turns | 221 turns |

Decision: the pet points either join the big pile or a separate one. The same before-and-after pair turns any upgrade
you were going to do anyway (a charm, a gear piece, research) into a test of that source.

## 5. Chance skills

Gap: troop chance skills can never be fixed exactly (9 July rule); their roll streams are mostly measured from real
reports, their sizes come from the game text. Two battles check the two that matter most, using the trigger count the
report prints.

| Test | Change from the baseline | Read | Decides |
|---|---|---|---|
| 5A | Mr Garvey's OWN 10 T5 Marksmen with an FC badge of 5 or more replace minimart's 10 ordinary T5 Marksmen | clock, burst, Crystal Gunpowder trigger count | the size of Gunpowder plus Flame Charge given the count; whether it rolls once per class strike (about 0.30 of turns) or per troop (about 3 per turn) |
| 5B | A A Ron attacks with 1,000 of his FC6 T1 Infantry, no hero, in place of Colonel Müller | clock, burst, any Crystal Shield count on A A Ron's side | the size of Crystal Shield's offset on a victim wall, against the clock his panel predicts without it |

Everything at army scale stays a distribution check (2B).

## 6. T12 troop skills

Gap: Indomitable Wall, Meridian Phalanx and Starfire have levels in the reports and no text in the repo.

6A, screenshots only: the three skill pages on the main, with the full level table. Once the text is known, each skill
is read by its wording; the T12 rungs of 1A and 1B already measure T12 troops as fielded, skills included. A separate
size check needs the same T12 rung before and after a skill-level upgrade (fight the 1A or 1B T12 rung right before and
right after you upgrade one).

## 7. Garrison mechanics

| Test | Setting | Read | Decides |
|---|---|---|---|
| 7A | the baseline with the 10 T5 Marksmen sent by a DIFFERENT account (ordinary, no FC badge) instead of minimart | clock | same clock: reinforcements fight on the garrison leader's panel; different clock: on their own |
| 7B | the baseline plus ONE T1 Infantry sent by a much stronger account (the main) | Bonus Source screen, whose heroes appear in Skill Details | who leads a garrison of many players, and whose panel it uses |
| 7C | Colonel Müller's city attacked twice within one minute by the same march (the 1A T10 march) | the defender's Troops in the second report | 5,000: nothing is lost between hits; 3,250: lightly injured return, injured do not; fewer: neither returns |

## 8. Hero items

| Test | Change from the baseline | Frozen prediction | Decides |
|---|---|---|---|
| 8A | TaMouThee's Mia level 3 joins Mr Garvey | 216.5 turns at the face value 1.15; 211.0 at the 1.18 read behind the shield | Mia's size with no shield in the way |
| 8B-1 | one Wayne level 4 joins | 211.2 turns | the clean single-copy value |
| 8B-2 | two Wayne level 4 join | 183.4 turns if copies add; 189.6 if the second is worth 0.75 | how Wayne copies combine |
| 8C | after test 4B: Sonya level 5 alone | (1 + p + 0.20) over (1 + p), p the new pet component from 4B | Sonya's pile identity |
| 8D | screenshots only: each captain widget's page with its full level table (Ursar, Dominic, Viveca, Seigel, Aisling, Estrella, Hank, Sonya); Ling Xue's first skill page at level 5 | none | widget inputs below the catalog level; Elif 25 against Ling Xue 20 |
| 8E | the 6 percent residual | test 2A-4 | role or account |

## 9. Order of play

| Session | Tests | Battles |
|---|---|---|
| any time | 4A, 6A, 8D screenshots | none |
| 1 | baseline, 1A (three rungs, the T10 rung twice for 7C), 1B (three rungs) | 8 |
| 2 | baseline, 3A, 3B, 3D, 8A, 8B-1, 8B-2 | 7 |
| 3 | baseline, 7A, 7B, 5A, 5B | 5 |
| 4 | 2A-1 to 2A-4 | 4 |
| when it happens | 4B and 8C around a pet upgrade; 3C around a Gatot upgrade on Müller; the T12 skill check around a T12 skill upgrade | 2 to 4 each |

## 10. What each gap gets

| Gap | Closed by these tests | Left open |
|---|---|---|
| 1 Tiers above 10 | Infantry dealer cells T10 to T12; Marksman target cells T10 to T12 | Lancer cells; Infantry targets only on average (1C) |
| 2 Scale | pooling at unequal sizes to 3,000; the residual's cause | anything above 20,000 a side, which only the 13 real battles can check |
| 3 Shield | its size, its flatness, its level scaling, how it pools | none |
| 4 Panel | which sources sit apart from the big pile | the pet component of accounts no longer available |
| 5 Chance | Gunpowder and Crystal Shield sizes and streams | every proc at army scale stays a distribution check |
| 6 T12 skills | their text; their size only around an upgrade | none once the text is known |
| 7 Garrison | panel source, leadership, what survives between hits | healing over hours |
| 8 Hero items | Mia, Wayne copies, Sonya's pile, widget inputs, the residual | none |
