# Lab findings register, 7 to 10 October 2026: what was measured, where it is recorded, where the engines stand

Audit written 2026-10-11 (owner request). One row per finding. "Lab engine" = `wos_sim/formula_research/lab_engine/`
(Stage 8R, the no-fudge rebuild; NOT yet on the production path). "Production engine" = `wos_sim/pvp_turn_engine.py`
behind `wos_sim/predictor/api.py`, the engine the app and testing.wostests.com use. Labels: MEASURED (a lab battle
fixes it), SUPPORTED (fits several battles, one reading not excluded), ADOPTED (taken from the wording or by analogy),
ASSUMED (a modelling choice), OPEN (not decided). Rules of record: `GAME_RULES.md` section 6v (every block dated).
Data: `wos_sim/data/experiments/<folder>/` (each folder has a README, REPORT_INDEX.csv and `sources/` screenshots).

## A. The instruments

| Instrument | Folder, ids | What it reads |
|---|---|---|
| Lethality ladder (Alpaca account) | `Lethality_Attack_Joiners_2026-10-07`, L01-L12 (commit ca7b7f8) | one wipe clock plus Aisling S3 Kills per firing under Lethality, Attack and damage-dealt flags |
| Gwen rungs, farm levels | `Gwen_TargetDT_2026-10-08`, G01-G06 (80ff255) | Gwen L2 alone and beside Hervor, Reina copies, Jessie + Jasser + Gwen |
| Mr Garvey 1,033-turn instrument | `Gwen_Joiners_2026-10-09`, G01-G08 (62de0b3) | clock = Gatot S2 count, burst = Aisling S3 kills per firing; Gwen, Jasser, Sonya, Hendrik, Wayne |
| Mr Garvey 1,027-turn batch | `More_Joiner_Tests_2026-10-09`, M01-M11 (0e4a408) | Sonya L4, Hendrik L4, Dominic L5, no-Gatot attacker, Gwen + Mia, Wayne + Mia, two Waynes, Wayne, Wayne + Rufus, two Rufus |
| Test E, Gatot-free attacker | `TestE_Hendrik_2026-10-10`, E01-E03 (39f93cd) | Hendrik L4 pair with its own baseline; no shield on the dying side |
| Joiner controls 2026-10-10 | `Joiner_Controls_2026-10-10`, C01-C06 (ingestion 2026-10-11) | Sonya L5 alone, L5 + Hendrik, L4 alone; Gwen L4 alone; Gwen + Blanchette L5; the same with Sonya as captain and her widget |

## B. The findings

| # | Finding | Label | Lab evidence | Rules | Lab engine | Tests | Production engine |
|---|---|---|---|---|---|---|---|
| 1 | Attack, Lethality and damage dealt are ONE product, exponent 1 each, for normal hits AND for own-event bursts (Aisling S3); the "two-channel / true damage" reading is rejected | MEASURED | L01-L12: +5 and +10 rungs byte-identical across the three stats; one wipe time reproduces all 12 clocks; burst exponents Attack 1.00, Lethality 1.08-1.10 (interval includes 1.0), damage dealt 1.10 | 6v, 2026-10-07 block | `heroes.MEASURED_BURSTS`; the product law in `engine.Channels` (ca7b7f8) | `test_lab_engine_lethality_ladder.py` | not applied: the production engine keeps its own stat weighting (fitted exponents, see STAGE8R_DESIGN 1a) |
| 2 | Gwen S1 "target's damage taken +x" is a permanent factor on every hit of the side, bursts included, not diluted by anything | MEASURED | G01-G03 (10-08): 19 -> 18 turns for +10, bursts moved; G02 (10-09) x1.198 burst for +20; C04 (10-10) x1.2029 clock = burst for +20 beside a petted captain | 6v | `heroes.TARGET_DT_ROWS`, own factor (80ff255, 3791ac4) | `test_lab_engine_extra_damage.py` (G-series replay) | catalog row "Foe all-3 Damage Taken +25 % passive", OPEN flag; the production engine pools it with other rows |
| 3 | Target-damage-taken factors of DIFFERENT heroes multiply: Gwen x Jasser (different piles) and Gwen x Mia (same kind) are products | MEASURED | G03 = G02 x G04 (10-09) to 0.3 %; M06 1.419 = 1.20 x 1.18 | 6v | `TARGET_CURSES` separate factors; `LabMods.curse_factor` (2181a8b) | `test_lab_engine_mia_curse.py` | not applied |
| 4 | Damage-dealt rows ("damage dealt +x") of captains and joiners ADD in one pile, both channels: Jasser beside Aisling S1 = 1.2404, Dominic L5 = 1.19 | MEASURED | G04, G08 (10-09); M03 (10-09) | 6v | `DAMAGE_DEALT_REREAD`, `Channels` pile (3791ac4, 484884a) | `test_lab_engine_extra_damage.py`, `test_lab_engine_wording_families.py` | partially: the catalog has the rows, some tagged Normal-only (Dominic S1/S3, Hervor S3); the production composition is the two-pool accumulator (see memory stat-composition-two-pool-bug) |
| 5 | Reina S1 "normal attack damage" moves normal hits only; copies add | MEASURED | G04/G05 (10-08): two Reina copies, burst 1.000 under +25 | 6v | `NORMAL_ATTACK_ROWS` (80ff255; Cara S2 joined by wording in 484884a) | wording-families test | catalog: Attack +30 % dmg=Normal (a stat proxy) |
| 6 | Wayne S1 = an extra normal attack every 4 turns carrying the damage-dealt pile, the damage-taken factors and the kill-dash extras, never a Kills-row burst; two copies = 1.75 x one | MEASURED (L3, L4); copies additive ASSUMED, flagged | G07, G08 (10-09); M08, M09, M10 (10-09) | 6v | `EXTRA_ATTACK_SKILLS`, `Channels.event_weight` (3791ac4, 4fcce0d) | `test_lab_engine_more_joiners.py` | catalog: flattened to Damage Dealt +100 % every 4 turns, OPEN |
| 7 | Mia S1 = a target curse (the struck target takes +x for that class's hits, 50 % per class attack event), reaches bursts, multiplies with Gwen; measured x1.18 at L3 against the face x1.15 | MEASURED (form); face size ASSUMED, the 1.18 not fitted | M06, M07 (10-09) | 6v | `TARGET_CURSES`, `LabMods.add_curse` (2181a8b) | `test_lab_engine_mia_curse.py` | catalog: per-attack +50 % p 0.5 on normal hits (the old guardrail) |
| 8 | Attack copies add and Attack reaches bursts: two Rufus L5 = +50 %, burst x1.4957 | MEASURED | M11 (10-09) | 6v | stat pile rules (R2/R3) | `test_lab_engine_more_joiners.py` | production stat piles: the two-pool accumulator bug |
| 9 | An enemy stat cut DIVIDES the stat whatever the target's own pile holds: Hendrik L4 = 1.1994 beside Golden Guard +12 and 1.2029 with no hero Defense row; the subtractive ("signed") form is rejected | MEASURED on two pile states | M02 (10-09); E02/E03 (10-10) | 6v, Test E block | `STAT_CUT_MEASURED`; all 19 cut rows on the divisor path (484884a) | wording-families test (family 6) | production engine: cuts compose as divisors since the 2026-10-02 "divide rule" commit; verify per row (builder) |
| 10 | The dying side's Gatot shield is a FLAT per-turn absorb, not an exponent: with no shield the clock ratio equals the burst ratio exactly; the ~1.5 % clock over-delivery of every earlier rung was the attacker's Gatot L2 shield; M05's clock/burst 1.091 is the shield's share | MEASURED (mechanism); magnitude law OPEN | E02/E03 (10-10); M04/M05 (10-09); the Lethality-ladder residual | 6v, Test E block | the engine abstains where a Gatot shield decides ("gatot_shield_mechanism_unknown"); T9d closed as "flat absorb, magnitude unmeasured" (v2.8); the Gatot shield ladder (c41b128 design) is still the test that measures the magnitude | design 4.4 / 4.11 text | production engine: no shield model |
| 11 | The joiner model's "second reading" (cut subtracted inside the hero pile) is retired; the main (divisor) reading stands | MEASURED consequence of 9 | E02/E03, M02 | 6v | n/a (joiner model `docs/joiner_redteam_2026-10-07/final`, f458d97) | n/a | n/a |
| 12 | Every hero row with one of six measured wordings reads the measured way (Flora S1 = target curse like Mia; riders to the struck class; "damage dealt" rows both channels; "extra damage every N" rows in the extra-damage pile; "normal attack damage" normal-only; "extra attack" packets; stat cuts divisors) | ADOPTED by wording from the MEASURED families | the families' measurements above | 6v | `heroes.lab_rows`, the family tables, `WORDING_LEFT` (484884a) | `test_lab_engine_wording_families.py` (17) | not applied; catalog rows unchanged |
| 13 | Sonya S1 "increasing Damage by x" adds into a pile FED BY THE CAPTAIN'S PET LETHALITY BONUS (one component of it, not the whole), not into any hero pile: 1.186 (L5) and 1.149 (L4) on 9 Oct with that pile at 0.075; 1.122 and 1.102 on 10 Oct with it at about 0.60; the growth equals the +53.2 Marksman Lethality points of the pet upgrade; the same two sizes reproduce the garrison's 1.518 speed-up between the days (one summed panel pile predicts 1.085). Readings A (Jessie's pile) and B (extra-damage pile) rejected. Her credited burst runs about 4 % under her clock (open) | SUPPORTED (four clocks, two days, the baseline shift); the pile's identity within the pet bonus OPEN | G06, M01 (10-09); C01-C03, C06 (10-10); specials popup empty; charm screens identical both days; Pet Stat Bonuses screen | 6v, 2026-10-10 blocks | WAS reading B (3791ac4); re-encoded 2026-10-11 as a pet-fed pile with a declared per-side, per-class input `pet_component` (None -> flagged unvalidated, upper bound x1.20) | replay tests C01-C03, C06 on the clock | catalog: Damage Dealt +20 % (Jasser-type): WRONG on a petted captain |
| 14 | The Stat Bonuses panel SUMS every source, but the battle composes the pet Lethality component as its own multiplicative pile (big pile 5.18 on both days; small pile 0.075 -> 0.60) | SUPPORTED (same evidence as 13) | as 13 | 6v | NOT modelled: the engine folds the panel as one pile; re-composing needs the pet component of the accounts the K cells were measured on (OPEN, needs a pet ladder on a lab account) | none | same gap |
| 15 | A captain's widget is a factor on the WHOLE stat, side-wide, role-gated, shown by the panel as a "Special Bonus" line and already inside the panel rows (Infantry 417.5 -> 443.3, Marksman 578.6 -> 612.6 for +5 %); it dilutes no hero skill | MEASURED (Lethality; Health on 2026-10-01) | C06 (10-10); Health ladder H01-H11 (10-01) | 6v, 6t | `SkillSource.WIDGET`, "special pile, its own factor" (R2) | widget test (builder to confirm) | production: widgets baked into the scouted panel (correct when the panel is final) |
| 16 | A captain's Skill 1 lands in the same pile as the same skill brought by a joiner (Sonya 1.125 both ways); Lancer-based S2/S3 show 0 triggers with no Lancers | MEASURED | C01 vs C06 | 6v | roles: captain fires 1-3, joiner 1 (R2) | existing role tests | same rule |
| 17 | Hero Lethality rows have their own pile, undiluted by the captain's pets: Blanchette L5 beside Gwen L4 = 1.247 clock / 1.265 burst on a captain with +110 % pet Lethality; Gwen x Blanchette = product | MEASURED | C05 (10-10) | 6v | stat piles separate from the panel (R2) | replay C05 | production stat piles |
| 18 | Four different piles multiply: Gwen 1.2029 x Blanchette 1.25 x Sonya 1.125 x widget 1.05 = 1.776 against 1.766 observed | MEASURED | C06 | 6v | the product structure of `Channels` | replay C06 | n/a |
| 19 | The fourth row under the Gatot card is the Infantry troop skill Crystal Shield II (0.35-0.41 of the turns), not a Gatot skill | documentation | M01-M11, E01-E03 notes | 6v | `engine` Crystal Shield offset (R4) | existing | troop passive table |
| 20 | Ahmose S1 (divide rule, 5-turn cadence, one status across copies, the pause) is weak beside Seigel S3 / Estrella S3 because the Infantry damage-taken pile is already filled; Wu Ming is the same pile without the pause | MEASURED (Ahmose ladder 2026-10-02, Wu Ming ladder 2026-09-11) + model | AV01-AV03, Wu Ming experiments | 6u, 6v; joiner table Note 11 | Ahmose kit (R3/R4) | existing ladder tests | production: cadence 5 fix applied 2026-09-30 |
| 21 | Hero stat blocks seen on the owner's screens: Sonya S8 (Lv 80) Attack = Defense +576.4 %, Lethality = Health +44.0 % (on her class); Ursar with a level-4 widget +2331.7 / +813.0; Dominic with a full widget +1991.43 / +1047.5 | observed (gear and stars included, not generation constants) | C06 panel; owner statement 2026-10-10 | 6v | not used (the engine reads the panel); the joiner model used them for the captain comparison (771073b) | n/a | n/a |

## C. What the production engine on testing.wostests.com does NOT carry

None of rows 1-18 is on the production path. The production engine is the pre-rebuild engine with its fitted factors
(STAGE8R_DESIGN section 1a lists them); the rebuild (R0-R4) lives in `lab_engine` and reproduces the Type-1 corpus
(gate: `py -m wos_sim.backtest`, 39 of 39 ratchet rows) but is NOT wired into `api.predict`. The wiring is build step
R5 ("army switch", design 4.9 / 4.10, brief drafted 2026-10-07), which also replaces the coin-flip label and the
honesty badge by provenance text and therefore needs the owner's CLAUDE.md rule-4 decision. On the 13 real battles the
lab engine's report-only replay calls 5 of 13 winners (2026-10-10 scoreboard [11c]); the production engine's fitted
factors call 7 of 13. Neither number is a calibration target.

## D. Open items that this register leaves

- Sonya's burst lag (about 4 % under her clock); which component of the pet bonus her pile is (the pet upgraded on
  2026-10-10 and its own Marksman Lethality contribution would identify it).
- The pet component of the lab accounts whose K cells calibrate the engine (needed before the panel can be re-composed).
- The Gatot shield magnitude law (the pre-registered shield ladder c41b128).
- Mia's measured 1.18 against the face 1.15; cross-class coverage of the curse (T9e).
- Wayne copies (1.75 x one); three copies would decide.
- The 14th-troop effect (G05 against M03).
- Elif 25 against Ling Xue 20 points at level 5 (catalog values; owner to confirm in game).
