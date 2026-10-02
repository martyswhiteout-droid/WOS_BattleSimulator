# Experiment — how hero skills combine with each other and with buff items (pre-registered)

**Date:** 2026-10-01 · **Owner:** Martin (fights the battles) · **Analysis:** the decision rules in §6, frozen now
**Status:** Test A FOUGHT 2026-10-01 (nine battles, §9: answered; it also answers Test C for the one case it contained, two different CAPTAINS' Health skills), confirmed by the two-battle follow-up of 2026-10-02 (H10, H11; §9). The law is in the engine since 2026-10-02 (`PATCH_NOTES.md`, `GAME_RULES.md` §6t). Tests B, C (damage dealt), D and E designed, not fought.
**Trigger:** the Gen-16 tactics study (`docs/GEN16_TACTICS_DESIGN.md`, readings R-k, R-l, R-t, R-u). Which joiners fit
Seigel or Hank depends on five rules that no lab battle has measured at a useful size. Each test below settles one of
them with three or four battles.

---

## 1. The five questions, in plain words

| Test | Question | Why it matters |
|---|---|---|
| **A** | A hero skill gives "+x% Health". A buff item gives "+y% Health". Together, do they **multiply** (×(1+x)×(1+y)) or **add** (×(1+x+y))? | A widget sits in the same pile as buff items. If skills add into that pile, Seigel's Lethality widget makes a Lethality joiner worth less. |
| **B** | Ahmose's shield says "−70% damage taken" at level 5. The ladder at levels 1–2 fits "divide by 1 + x". Does that keep holding at −40% and beyond? | If −70% were literal, Ahmose would beat Gatot as an Infantry protector. Under the divide rule he does not. |
| **C** | Two **different** heroes with the same kind of skill (Jessie and Jasser, both "+damage dealt"). Add or multiply? | If they add, joiners should cover kinds the captains lack. If they multiply, the kind does not matter. |
| **D** | Two **copies** of the same skill (two Patricks). Add or multiply? | Decides whether Jessie ×4 is worth ×2.0 or ×2.44. Measured so far only for damage-taken cuts. |
| **E** | One side raises a stat with a skill, the enemy cuts the same stat with a skill. Is the result (1+a)/(1+x), or 1+a−x? And is a single cut of x worth 1/(1+x) or 1−x? | If cuts work as 1−x and net against buffs, stacking enemy-Attack cuts gets stronger with every cut, and Seigel should be paired with more of them. |

## 2. The instrument (the same in every test)

This is the Ahmose-ladder setup of 2026-09-29, where the clock is the attacker's Gatot Skill 2 count.

| | **Attacker: wins, never dies** | **Defender: dies; its death turn is the measurement** |
|---|---|---|
| account | [Lab]minimart | one lab city (the same city in tests A, C, D and E) |
| troops | 1 × ordinary T6 Infantry | **6 × ordinary T1 Infantry** (expected base ≈ 916 turns: A04 gave 458 for 3) |
| heroes | **Gatot in the Infantry slot, always** (same hero level, stars and skill levels throughout) | none, unless the test says so |
| clock | Gatot Skill 2 "King's Bestowal": triggers = turns | — |

Rules that keep it deterministic:
- Only ordinary T1–T6 troops, no FC badge on any troop icon, on either side.
- No hero with a chance skill anywhere (so **never Bahiti as a captain**: her Skill 2 is a 50% chance).
- A test hero goes in a slot whose class has **no troops** on that side (Lancer or Marksman slot, since both sides field
  Infantry only). Its hero card then changes no stat row that matters, and only its skills act.
- Nothing else changes between the battles of one test: same accounts, same troops, same gear, same pets, same alliance
  and state buffs. If a timed buff is running, finish the test before it expires.
- The round cap is 1500. No battle here should pass about 1,400.

Why 6 troops and not 3: the tests look for differences of 1–3% between two formulas. On a 458-turn base that is 5–14
turns; on a 916-turn base it is 10–28 turns, against a clock that is exact to ±1 turn.

## 3. The tests

In every table, "✓" means present and "—" means absent. Fight the battles of a test in the order given.

### Test A — skill and buff item on the same stat (the widget question)

Defender side. **Patrick** (Lancer hero; Skill 1 = Health +5/10/15/20/25% for all troops) and a **Troops Health buff**
from the special-bonus pile: a buff item (+10% or +20%), or a pet skill that raises troops' Health.

| Battle | Patrick in the defender's Lancer slot | Health buff active on the defender | Expected turns (Patrick level 3, +20% item, base 916) |
|---|---|---|---|
| A1 | — | — | 916 (base) |
| A2 | ✓ | — | 1,053 |
| A3 | — | ✓ | 1,099 |
| A4 | ✓ | ✓ | **1,264 if they multiply · 1,237 if they add** |

- Fight A1 and A2 first, then switch the buff on, then A3 and A4 (a buff item cannot be switched off).
- The defender's Stat Bonuses panel must show the Health row rise in A3 and A4 and nothing else change. That is the
  proof the buff is in the special pile.
- Minimum for a clear answer: Patrick's % times the buff's % at least 1% (for example 5% × 20%, or 10% × 10%).
  Higher is better.
- Patrick's Skill 2 (Attack) raises the defender's own Attack only, which does not move the defender's death turn.
- With no Health buff to hand, the same test works on the attacker: Seo-yoon in minimart's Marksman slot and a Troops
  Attack buff on minimart. The battles then get shorter instead of longer, and the rule of Test C applies.

### Test B — a bigger cut (Ahmose)

Exactly battle A06 of 2026-09-29 (defender 3 × T1 Infantry, Ahmose as the only captain, no Ahmose joiners, attacker
minimart 1 × T6 Infantry with Gatot), with **Ahmose Skill 1 one level higher than before**. A06 at level 2 gave 705.

| Ahmose Skill 1 level | Infantry cut | Divide rule (÷(1+x)) | Literal (x% less damage) |
|---|---|---|---|
| 2 (measured) | −25% | 705 | 721 (measured: **705**) |
| 3 | −40% | **733** | **773** |
| 4 | −55% | 756 | 832 |
| 5 | −70% | 777 | 901 |

One battle at level 3 is enough: the two readings are 40 turns apart. A second at level 4 would confirm the curve.
The defender's panel should read as in A06 (Infantry Attack 306.7%, Defense 299.4%); if it has moved, the prediction is
corrected through the panel, so capture it.

### Test C — two different heroes, the same kind of skill

Attacker side. **Jessie** (Lancer; Skill 1 = damage dealt +5/10/15/20/25%) and **Jasser** (Marksman; Skill 1 = the same)
join Gatot in minimart's march.

| Battle | Jessie in the attacker's Lancer slot | Jasser in the attacker's Marksman slot | Expected turns (both level 3, base 916) |
|---|---|---|---|
| C1 | — | — | 916 (base; the same battle as A1) |
| C2 | ✓ | — | 797 |
| C3 | — | ✓ | 797 |
| C4 | ✓ | ✓ | **693 if they multiply · 705 if they add** |

- Minimum for a clear answer: the two percentages multiplied at least 1% (level 2 each, or better).
- Jessie's Skill 2 (damage taken) protects the attacker only, which does not move the clock.
- If minimart lacks one of them, any two different heroes whose skill raises the same thing work the same way:
  Seo-yoon (Marksman slot) with Patrick (Lancer slot, his Skill 2) are both "+Attack".

### Test D — two copies of the same skill

Defender side, with one reinforcing account. The city holds 5 × T1 Infantry and the reinforcement sends 1 × T1 Infantry
in **every** battle, so the troop count never changes.

| Battle | Patrick in the city's Lancer slot | Patrick as the reinforcement's first hero | Expected turns (both level 3, base 916) |
|---|---|---|---|
| D1 | — | — (reinforcement with no hero) | 916 (base for this test) |
| D2 | ✓ | — | 1,053 |
| D3 | — | ✓ | 1,053 |
| D4 | ✓ | ✓ | **1,191 if they add · 1,211 if they multiply** |

- The garrison's stat panel must be the same in all four (same stats-source account).
- Minimum: the two percentages multiplied at least 1%.
- If both Patricks are level 5, use 4 + 1 troops instead of 5 + 1, so that D4 stays well under the 1500-turn cap.

### Test E — a buff against a cut on the same stat

**Seo-yoon** (Marksman; Skill 1 = Attack +5/10/15/20/25%) on the attacker, **Ling Xue** (Lancer; Skill 1 = enemy Attack
−4/8/12/16/20%) on the defender.

| Battle | Seo-yoon in the attacker's Marksman slot | Ling Xue in the defender's Lancer slot | Expected turns (both level 3, base 916) |
|---|---|---|---|
| E1 | — | — | 916 (base; the same battle as A1) |
| E2 | ✓ | — | 797 |
| E3 | — | ✓ | **1,026 if a cut divides (÷(1+x)) · 1,041 if it is literal (×(1−x))** |
| E4 | ✓ | ✓ | 892 (ratio) · 889 (one signed sum) · 905 (literal product) |

- E3 is the rung that matters most: a single cut of 12% or more separates "divide" from "literal" by 15 turns.
  Ling Xue below level 3 (−12%) cannot separate them.
- E4 then separates "one signed sum" (889) from "literal product" (905).

## 4. Order, and how many battles

Tests A, C and E share one base battle (A1 = C1 = E1) and one defender city. A buff item cannot be switched off, so
every battle without the buff is fought before it goes on.

| Step | Battles | Note |
|---|---|---|
| 1 | A1, A2 | base, then Patrick |
| 2 | C2, C3, C4 | Jessie, Jasser, both (attacker side) |
| 3 | E2, E3, E4 | Seo-yoon, Ling Xue, both |
| 4 | A1 again | replicate of the base; must match the first within one turn |
| 5 | switch the Health buff on, then A3, A4 | buff alone, then Patrick with the buff |
| 6 | B | Ahmose, one level higher, in the A06 setup |
| 7 | D1, D2, D3, D4 | with the reinforcing account |

Total: 16 battles (A 4, B 1, C 3, D 4, E 3, one replicate). If time is short, the order of value is A, B, C, E, D.

## 5. Capture (unchanged project rules)

Per the `wos-battlereport-ingestion` skill, for every battle:
- the overview (both sides, timestamps);
- BOTH stat panels, and the "Notes on Special Bonuses" popup of both sides;
- the skills panel with the trigger counts (Gatot Skill 2 = the clock);
- every participant card.

Once per hero used: the hero screen with the skill tooltips, so that each skill's level and % are read, not assumed.
For Test A also note which buff was used and its %.

Name the reports with the rung (`SP_A1_…`, `SP_C4_…`). Validate with `scripts/validate_report.py`, register the folder
in `_corpus/build_corpus.py` as Type-1, rebuild the corpus.

## 6. Decision rules — frozen now, applied later

Write t for the turn count of a battle. The rules use only the measured counts, so they do not depend on the skill
levels or on the base length.

**Validity first.** The replicate of the base must match within one turn. Every panel must be identical inside a test
except for the one row the test changes on purpose. Otherwise stop and flag to Martin (OCR-anomaly rule).

**Tests A and D (two things that make the defender tougher).**
- *Multiply* predicts t₄ = t₂ × t₃ / t₁.
- *Add* predicts t₄ = t₂ + t₃ − t₁.
- The observed t₄ is assigned to the prediction within 2 turns of it, provided the other is at least 4 turns away.
  If the two predictions are less than 6 turns apart, the test is INCONCLUSIVE at those levels: report it, fit nothing.

**Test C (two things that make the attacker hit harder).**
- *Multiply* predicts t₄ = t₂ × t₃ / t₁.
- *Add* predicts 1/t₄ = 1/t₂ + 1/t₃ − 1/t₁.
- Same assignment rule.

**Test B.** With T_c = 649 (the level-1 and level-2 rungs both give 649 for "Ahmose captain, skill off") and the shield
up 2 turns in 5: *divide* predicts T_c × 5 / (3 + 2/(1+x)), *literal* predicts T_c × 5 / (3 + 2(1−x)), x read from the
tooltip. Assigned to the prediction within 1% of the observed count.

**Test E.**
- Single cut (E3), with x read from Ling Xue's tooltip: *divide* predicts t₃ = t₁ × (1+x); *literal* predicts
  t₃ = t₁ / (1−x).
- Both (E4): *ratio* predicts t₄ = t₂ × t₃ / t₁. *One signed sum* predicts 1/t₄ = 1/t₂ + 1/t₃ − 1/t₁.
- Same assignment rule; "literal product" is the ratio formula applied when E3 came out literal.

**No formula is fitted to these battles.** If a test matches neither candidate, the result is reported as "matches
neither", with the numbers, and the tactics study keeps both readings.

## 7. What happens with the answers

| Result | Consequence for the tactics study | Consequence for the engine |
|---|---|---|
| A: multiply | Widgets do not change which joiner fits. The first joiner table stands. | none (this is what the engine does for scouted panels) |
| A: add | A widget dilutes joiners of its own stat; damage-type joiners (Jessie, Gwen, Nora, Cara) rank above stat joiners. | a change to how stat skills meet the panel, through `ENGINE_CHANGE_CHECKLIST.md` and gate G12 |
| B: divide holds | Gatot stays ahead of Ahmose for Infantry protection. | the divide form for damage-taken cuts is confirmed up to −40% |
| B: literal at −40% | Ahmose becomes the stronger Infantry protector at high level. | the cut's form depends on its size: recorded, then re-examined |
| C, D: add | "Cover the kinds your captains lack" is the joiner rule; Jessie ×4 is ×2.0. | the engine multiplies today: a change, gated |
| C: multiply, D: add | Use four different heroes; the kind matters little. | pools per skill |
| E: divide and ratio | Enemy-Attack cuts on top of Seigel's own cut are his weakest partners. | none |
| E: literal or signed sum | Cuts strengthen as they stack; enemy-Attack cutters become Seigel's best partners. | a change to stat debuffs, together with the Vulcanus ladder |

## 8. Not in scope

The Gatot shield ladder (`EXPERIMENT_GATOT_SHIELD.md`, designed, not yet fought), chance skills, timed bursts, anything
above T6 or with FC troops, and the army-scale question of how much skills count in real rallies.

## 9. Results — Test A, fought 2026-10-01 as a nine-battle Health ladder

Fought with a different line-up from §3 (`wos_sim/data/experiments/Health_Eleanora_Patrick_2026-10-01`, H01–H09):
attacker MatiSparks 1 × FC2 T10 Infantry with Gatot 3/2/2; defender MatiLife 1 × T9 Infantry with Eleonora 4/4/4
(Health skill +20%), her widget (0, then Health +5%), a Health buff item (0, +10%, +20%), and Patrick in the Lancer
slot (absent, level 1 = +5%, level 2 = +10%). Analysis: `py -m wos_sim.formula_research.health_pools_20261001`.

| Battle | 1 + standard | Widget | Item | Eleonora | Patrick | Predicted | Observed |
|---|---|---|---|---|---|---|---|
| H01 | 2.426 | 0 | 0 | 20% | — | 605.0 | 605 |
| H02 | 2.746 | 5% | 0 | 20% | — | 719.0 | 719 |
| H03 | 2.745 | 5% | 10% | 20% | — | 787.3 | 788 |
| H04 | 2.745 | 5% | 10% | 20% | 5% | 820.1 | 820 |
| H05 | 3.065 | 5% | 10% | 20% | — | 879.1 | 879 |
| H06 | 3.065 | 5% | 10% | 20% | 5% | 915.7 | 916 |
| H07 | 3.066 | 5% | 20% | 20% | — | 955.7 | 956 |
| H08 | 3.066 | 5% | 20% | 20% | 5% | 995.5 | 995 |
| H09 | 3.066 | 5% | 20% | 20% | 10% | 1,035.3 | 1,035 |

Predicted = 207.83 × (1 + standard) × (1 + widget + item) × (1 + Eleonora + Patrick). One constant is fitted;
every count is within 0.7 turns.

**Verdict.**
- The widget and the buff item **add** to each other (one pile), exactly as the stat panel shows.
- A hero's Health skill is **not** in that pile: it multiplies it. Putting the skills inside the widget and item pile
  misses by up to 18.6 turns. *Test A's question is answered: multiply.*
- Two different heroes' Health skills **add** to each other (a second pile). Each skill as its own multiplier misses
  by 7 to 17 turns. *This answers Test C's question for two different CAPTAINS' passive Health skills: add. Joiners'
  skills and the other stats were not in the ladder.*
- The exclusive gear's own stat sits in the standard pile: each of two gear upgrades added +32.0 points to Infantry
  Health and Lethality, separate from the widget's +5%.

**Follow-up, fought 2026-10-02 (H10, H11).** The two-battle confirmation proposed here: the same attacker against
MatiLife's T9 Infantry with **no Eleonora**, the +20 % Health item on in both, Patrick S1 level 2 in H10 only.
Gatot S2 counts: H11 (no hero) **117**, H10 (Patrick) **128**: ×1.094. A count is a whole number of turns, so the
true ratio lies between 127/117 = 1.0855 and 128/116 = 1.1034.

| Reading | Predicts | Turns from 117 | Inside (1.0855, 1.1034)? |
|---|---|---|---|
| three piles: Patrick alone in the skill pile | ×1.10 | 128.7 | **yes** |
| Patrick inside the widget + item pile ((1.20 + 0.10)/1.20) | ×1.0833 | 126.8 | no |
| Patrick at level 1 (+5 %) | ×1.05 | 122.9 | no |

The weakest link of the ladder (Patrick's step had only been measured beside Eleonora's skill) holds alone. Without
Eleonora the Infantry panel loses her hero card (Attack and Defense −772.5 points) and her exclusive gear
(Lethality and Health −32.0 points against H01), so the standard pile is 2.106 (`GAME_RULES.md` §6t).

**What is left.** Test B (Ahmose one level higher), Test E (a cut of an enemy stat, and a buff against a cut), and
Test C on damage dealt (Jessie with Jasser), which is a different kind of skill from a stat. Test D (two copies of one
skill) is still open for stats: the ladder contained only two DIFFERENT captains' skills, so copies, joiners' skills, timed
rows and Attack / Defense / Lethality are unmeasured (the engine adds them on the adopted rule, four copies of a +25 % skill =
+100 %); it is no longer needed to know whether skills stand outside the panel, but it still decides copies.

**Engine status (2026-10-02).** `pvp_turn_engine` composes a stat as the panel × (1 + the sum of every hero's positive
increase on it) × (1 + the sum of widget rows, raw profiles only), and a final panel no longer hides a captain's
stat skill. The engine's stat multiplier reproduces the law's effective-Health factor at the recorded skill levels
(`test_stat_skill_piles.py`, `TestStatMultiplierMatchesTheLawsHealthFactor`: every H01–H09 count within one turn with the
one fitted constant, H11 → H10 inside the interval above). **The engine does not yet replay these battles:** run end to
end they last 9–96 turns against 117–1035 observed, and the defender wins H04–H09. Missing: (a) skill levels (the
catalog rows are level 5); (b) Gatot S2 is a shield coded as Infantry Defense +30 %, with no absorb mechanic; (c)
Patrick S2 is absent from the catalog; (d) the turn engine's single-troop clock is about 9–13× too fast and the Type-1
router declines these battles (`test_the_engine_replays_h01_to_h11`, strict xfail). **Later 2026-10-02 (owner ruling, "never apply fudge factors ever, use deterministic algorithms"):** cuts of an enemy
stat and a hero's own penalties ADD inside one divisor, ÷ (1 + Σ cuts), with no exponent and no floor (ADOPTED, not
measured for hero stat cuts); damage-taken cuts pool the same way in the engine (MEASURED, §9b and `GAME_RULES.md` s.6u),
damage-dealt cuts in their own divisor (adopted), increases keep the product. The buff / cut asymmetry of the first
change (+25 % buff ×1.25 against −25 % cut ×0.917) is gone: ×1.25 against ×0.80. Test E (a buff against a cut) is the
lab test that decides the cut form for hero stats and whether a cut nets against the target's own buff.

## 9b. Results — Test B (a bigger cut, Ahmose), fought 2026-10-02 as AV01–AV03

Fought with a different line-up from §3 (`wos_sim/data/experiments/Ahmose_ViperFormation_2026-10-02`, Type-1): attacker
[Lab]minimart 1 × T6 Infantry with Gatot (constant), defender [RTS]MartysOtherFarm **4** × T1 Infantry (not 3) with Ahmose
as the only hero, Viper Formation at **level 1 / 2 / 3** (Infantry cut 10 / 25 / 40 % for 2 turns, tooltip). Both stat
panels are identical in the three reports (defender Infantry Attack 155.2 %, Defense 145.2 %). Clock = Gatot S2 count =
**264 / 277 / 287**; Ahmose's counter reads 53 / 55 / 57 = floor((turns + 1) / 5), as 134 at 673 and 141 at 705 did on
2026-09-29: the skill triggers on turn 4, 9, 14 … Not captured: Gatot's levels, Ahmose S2 / S3 levels, the special-bonus
popup. The pre-registered 3 × T1 battle at level 3 (733 vs 773) was not fought as such; this ladder answers the same
question with three rungs. Analysis: `py -m wos_sim.formula_research.ahmose_viper_20261002`.

| Ahmose S1 level | Cut x | Observed | Divide rule (÷(1+x)) with the law's T_c = 254.70 | Literal (1 − x) with the same T_c |
|---|---|---|---|---|
| 1 | 10 % | 264 | 264.3 | 265.3 |
| 2 | 25 % | 277 | 276.9 | 283.0 |
| 3 | 40 % | 287 | 287.6 | 303.2 |

T_c (the length with no cut) is not measured in this ladder (no battle without Ahmose). The §6 rule needs it, so it is taken
from the law, not fitted: 4 × t_unit = 4 × 63.676 = 254.70 (K × D·H / (A·L) × G_w(6) × G_l(1), all frozen cells;
`GAME_RULES.md` s.6u). Under the §6 rule (the prediction within 1 % of the observed count): level 2 and level 3 are
assigned to DIVIDE; level 1 is inconclusive (both within 1 %: the two readings are 1 turn apart there).

**Verdict.**
- **MEASURED:** a cut x of damage taken passes 1/(1 + x) up to x = 0.40. ONE pool of 254.00–254.43 undefended turns fits
  all three counts under the divide rule; the literal form has NO common pool (the levels need 252.6–253.6, 248.5–249.5
  and 240.4–241.4: a gap of 11.2 turns). The literal form is rejected by 11 turns.
- **MEASURED:** the first trigger is on turn 4 (counter floor((turns + 1) / 5)).
- **MEASURED:** four units of a target that is not Gatot-led take 4 × t_unit (the sequential-tanking factors do not apply).
- **PRESUMED (not fought):** levels 4 and 5 (−55 %, −70 %): the divide rule predicts about 297 and 305; the placement of
  the 2 shielded turns (the trigger turn and the next, vs the two after) — the counts cannot tell, ≤ 1 turn.
- Test B's second purpose (does the engine's multiplicative composition hold?) is not answered by AV: nothing here combines
  two cuts. It is bearing evidence from two OTHER ladders that cuts active together add inside ONE divisor, 1/(1 + SUM x):
  **SUPPORTED, not fought for it, and the reading was chosen after seeing H01–H10.** Eleonora's pair (8 % always + 20 % on
  2 turns in 5) fits H01–H10 within 2 turns pooled, up to 6 turns one divisor per cut; and the Wu Ming ladder of
  2026-09-11 (captain + joiner, five rungs, permanent cuts only) re-read with cuts as dividers
  (`py -m wos_sim.formula_research.dt_pooled_divisor_wuming_20261002`; observed multiples 1.143 / 1.085 / 1.123 / 1.044 /
  1.036): pooled worst error 0.7 %, one divisor per cut 2.4 %, the product of 1/(1 − x) 4.8 %. This supersedes the 09-11
  verdict that PROD(1 − x) was accepted (`GAME_RULES.md` s.3 note, s.6u). The ARMY engine's `modifier_stacking` still
  implemented the product until the later 2026-10-02 ruling; it now pools damage-taken cuts in one divisor (DECIDED and
implemented, `PATCH_NOTES.md`).

**Law status.** The deterministic router gives the TARGET's death clock of these three through `api.predict` (265 / 277 /
288 in the abstain note, +1 / 0 / +1, `test_lab_law.py`) and calls NO winner: the losing side has four units (its reverse
clock is sqrt(N) pooling measured on winners only, linear in the Gatot-shield regime, under which the margins fall to
1.15 / 1.10 / 1.06x), and Ahmose S2 / S3 levels are not recorded here (up to x4.0 offense at the catalog maximum), so the
winner call is a strict xfail (`loser_clock_unsupported`). The ARMY engine still treats Ahmose S1 as a catalog row at
level 5, does not use the divide rule, and is what the facade shows on that abstain (p(win) 0.75, a flagged coin flip,
12 turns against 264–287).
