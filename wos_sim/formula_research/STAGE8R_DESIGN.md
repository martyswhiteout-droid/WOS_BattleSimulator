Status: v2.9 (2026-10-17, the gap tests of 2026-10-17 and the owner's two confirmations in lab_engine: Mia S1's curse covers the struck class for the rest of the turn -- the rolling class's hits and every later-attacking class's, CROSS-CLASS, SUPPORTED by 8A; the own-class reading rejected and kept as a branch; the attack order inside a turn ASSUMED --; Volley, Crystal Gunpowder and Crystal Shield roll once per class attack per turn, MEASURED; the Gatot shield is a flat absorb once per turn for the whole class whatever its troop count, MEASURED, its size law OPEN because the text does not convert into the law's units -- the abstain kept --; Wayne copies additive ASSUMED, CONTRADICTED twice; Sonya's pile base p no longer read as a pet number, identity OPEN; the 1,500-turn cap, the product law at whale panels, no role term, the buff item and T11 / T12 dealers recorded; T12's base stats over-promise its damage, recorded; the catalog, the army engine, the router and the gate unchanged. v2.8 2026-10-11, the owner's joiner controls of 2026-10-10 in lab_engine: Sonya S1 is a PET-FED pile -- her points add into one component p of the captain's pet Lethality bonus, the class's damage x (1 + p + x) / (1 + p), p a declared input, SUPPORTED; readings A and B REJECTED --; the Gatot shield is a flat per-turn absorb, MEASURED (Test E), its magnitude unmeasured, the abstain kept, test T9d closed; a widget is a factor on the whole stat, MEASURED, the engine's widget path confirmed exactly; class-tied skills (a class's own damage packet or attack / strike counter) need troops of that class, MEASURED on C06 (Sonya S2 / S3) and Gordon S1, turn-cadenced buffs not tied (Gordon S2); the catalog, the army engine, the router and the gate unchanged. v2.7 2026-10-10, the wording sweep: every hero row with one of the six measured wordings -- target damage taken, damage dealt, extra damage every N, normal attack damage, extra attack, enemy stat cut -- read the same way in lab_engine; 17 skills re-read, table below; the catalog, the army engine, the router and the gate unchanged. v2.6 2026-10-10, later: Mia S1 read by its text as a TARGET CURSE in lab_engine -- it reaches bursts and multiplies with Gwen, MEASURED on M06 / M07; the rolling class's own hits ADOPTED; cross-class coverage OPEN, test T9e; the face value x1.15 against the measured x1.18 ASSUMED, not fitted. v2.5 2026-10-10: More_Joiner_Tests M01-M11 -- Wayne's extra attack carries the extra-damage pile's kill-dash members, MEASURED at levels 3 and 4; Wayne copies additive ASSUMED; Mia S1's measured x1.18 against the face x1.15 OPEN. v2.4 2026-10-09: the 1,033-turn joiner instrument G01-G08 -- the extra-damage pile, Sonya S1, the Wayne extra attack, Dominic / Hervor damage-dealt rows on both channels, Gwen S1's own factor MEASURED; tests T9a-T9d added. v2.3 2026-10-08: the Lethality / Attack joiner ladder L01-L12 measures own-event bursts on the dealer side; T4 narrowed, T4d added. v2.2 2026-10-07: test T4b added after eval-R4; otherwise v2.1, reviewed (SOUND WITH CORRECTIONS, corrections applied) 2026-10-02)

# STAGE 8R: rebuilding the army engine on the lab law (design v2, 2026-10-02)

**v2** answers the independent review ("DESIGN: SOUND WITH CORRECTIONS"; its scripts are `review/rv01`–`rv04`). v1 is kept unchanged as `STAGE8R_DESIGN_v1.md`. I re-checked every finding that changes a number in `probe10_v2_checks.py`.

## Change log (v2.8 → v2.9), 2026-10-17: the gap tests of 2026-10-17 and the owner's two confirmations

The owner's lab battles of 2026-10-17 (`GAME_RULES.md` §6v, "The gap tests of 2026-10-17"; data `wos_sim/data/experiments/Lab tests for the eight open gaps/`, 22 reports B00002-B00026, eb21c4f; register `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` rows 6, 7, 10, 13, 14, 19 and 23-31) and two confirmations the same day: test 4 (the 10 % Lethality item, B00019) was fought with both Wayne L4 joiners still in Mr Garvey's encampment, and TaMouThee's Mia is level 3 ("Bad Luck Streak Lv. 3": 50 %, +30 %). **lab_engine only** (`heroes.py`, `engine.py`, `troops.py`, `cells.py`, `battle.py`, `bridge.py`); the catalog, the army engine, the router, the gate and its baseline are unchanged; no fitted number is added; no Type-2 report is fitted.

| item | v2.9 reading | status |
|---|---|---|
| **Mia S1 / Flora S1 coverage** (register row 7; §4.7 "target curses") | a class whose attack rolled the curse curses the struck class for the REST of the turn: every later hit on it that turn by the class that rolled and by every friendly class attacking after it is × (1 + x), once (`heroes.curse_covered`, `CURSE_COVERAGES`, `_add_curse`; `Channels(curse_coverage=)`, `Options.curse_coverage`, default "cross_class"). With p = 0.5 the Marksmen behind the Infantry are covered on 3 turns in 4 (× 1.225 at L3), behind Infantry and Lancers on 7 in 8 (× 1.2625). The 2026-10-10 reading (the rolling class's own hits only, × 1.15 on the Marksmen) stays as the branch `curse_coverage="own_class"`. The attack order inside a turn is the engine's CLASS_ORDER / the army engine's ORDER, Infantry → Lancer → Marksman | the form MEASURED (M06 / M07, unchanged); the cross-class coverage SUPPORTED for Mia by 8A (B00024 against S0 B00003: turns 231 → 186, ×1.242; Aisling S3 kills per firing 3.078 → 3.774, ×1.226; against ×1.225 bursts / ×1.224 clock within 1.9 σ, σ = 0.3 √(p(1 − p)/n), n = 62 firings / 186 turns), ADOPTED by wording for Flora; own-class REJECTED (4 σ on the bursts, about 8 on the clock); the attack order ASSUMED (GAME_RULES §4 measures the ABSORPTION order; 8A supports Infantry before Marksmen only jointly with the coverage); the face size ASSUMED; the 9 October ×1.18 (M06 / M07, the attacker's Gatot on) fits neither: OPEN, never fitted (`CHANCE_FACE_VALUE_OPEN`: blocked hits may not roll or not curse; Wayne's extra attacks may roll) |
| **troop proc streams** (register row 26; §4.8) | `troops.STREAMS`: Volley, Crystal Gunpowder, Crystal Shield ASSUMED / ADOPTED → MEASURED. Verified in code first: `TroopLayer.begin_turn` rolls each own-attack proc once per CLASS per turn (Volley's second event re-rolls Gunpowder), `received` once per dealer-class event (one a turn against one attacking class) | MEASURED: Volley 0.075-0.105 and Gunpowder II 0.25-0.29 a turn with five or ten Marksmen (B00002, B00004, B00006), Crystal Shield II 0.37-0.40 a turn on three or one Infantry (15 battles); every count within 3 σ of the catalog's p (largest z +2.1), so no p is flagged or changed. Magnitude note, no engine change: each Gunpowder proc's Kills row is 1.02-1.05 × Aisling S3's kills per firing (1.20 or more at face value if the row credits the +50 % alone): OPEN. Crystal Lance and Incandescent Field unchanged |
| **the Gatot shield** (register row 10; §4.4) | 3A / 3B / 3C (B00015 / B00016 / B00018: 607 / 502 / 304 turns): a flat absorb ONCE PER TURN for the whole shielded class, not per troop, its size independent of the shielded side's troop count (2,500 instead of 5,000: exactly half the turns), about 0.47 T1 Infantry a turn at Mueller's Gatot L2. Bounded investigation (report only): the text ("a shield with protection equal to Attack × 12 % for 1 turn", L2) does not give the absorb in the engine's units -- the law fixes only the ratio A·L / (D·H), no absolute damage scale, and the Crystal Shield conversion (damage / (t_unit · A_d · L_d)) turns 12 % of Mueller's Infantry Attack 5.91 into 0.00003 of a troop per turn against the ten T5 Marksmen, 1/18,000 of the measured absorb; any conversion that reproduced 607 would be a constant chosen to fit it. So no absorb is implemented; the abstain and the flag name `gatot_shield_mechanism_unknown` stay; the texts in `engine.py`, `battle.py`, `bridge.py`, `heroes.FROZEN_CAPTAINS` and the extra-attack shield rule now say "a flat absorb once per turn for the whole shielded class, size law OPEN" | the form MEASURED (10-10, 10-17); the size law OPEN (a second Gatot level and another Infantry Attack would show how it grows) |
| **Wayne copies** (register row 6) | the engine keeps two copies ADDITIVE; `EXTRA_ATTACK_SKILLS["wayne", "skill_1"]["copies"]` now says CONTRADICTED by both measurements: the second copy adds 0.75 of the first (M08, 9 October) and 0.725 (8C, B00026 against B00025 and S0: (231/178 − 1) / (231/197 − 1) = 1.725) | ASSUMED, CONTRADICTED; mechanism OPEN; never fitted |
| **Sonya S1's pile** (register rows 13, 14, 24) | code, field names (`SideSpec.pet_component`, `pet_inc`, `pet_fed`) and mechanism unchanged (one pile base per day explains every Sonya clock); p is now "the pile's base on that day (identity OPEN)": the 10 → 17 October step of the same +53.3 Marksman Lethality and Health points moved the standard battle exactly as the panel predicts (turns ×1.078, bursts ×1.082, panel ×1.0785), while the 9 → 10 October step ran turns ×1.518 and bursts ×1.896, beyond the panel ×1.357 on the normal hits and ×1.747 on the bursts (bursts over normal ×1.287; Aisling S3 level 4 → 5 would give ×1.25). The flag now reads "pile base unknown: Sonya S1 upper bound x(1 + x); unvalidated" (was "pet component unknown ...") and the declared-p rule "the pet-fed pile holds the declared base p = ..." | the pile SUPPORTED; its identity OPEN (REOPENED); the 9 → 10 October jump OPEN |
| **recorded, no code change** (register rows 23, 25, 27-31) | the 1,500-turn cap (B00007, B00021: both sides alive, the defender declared the winner) in the cap rule's source; the product law at whale panels (B00021 against B00007: 2,747 / 4,496 = 0.611 = the panels' A·L ratio) at `cells.t_unit`; no role term (Type 1 B00012 / B00014: identical casualties in both roles; the engine keeps 253 where Mueller keeps 164, OPEN) in the engine docstring; the buff item (a whole-stat factor on the turn count too) at the special pile's label; T11 / T12 dealers (whale FC10 Infantry 2.997 / 3.514 / 4.156 kills a turn: T11 / T10 1.172 against base 1.1875, T12 / T11 1.183 against 1.351; FC7 Marksmen T11 / T10 1.235 clock, 1.167 bursts against 1.186) beside the beyond-table option in `cells.py`, not wired; the garrison led by its strongest participant and only survivors between two hits (register only) | MEASURED; T12's base stats (`troop_base_stats`: T12 = T11 + 3) over-promise its damage by about 1.14 -- a CONTRADICTION recorded in register section D, nothing changed |

The 8A replay (`test_lab_engine_mia_curse.py`, Mia added from the folder's JOINERS.csv at its owner-confirmed level 3; 40 CRN seeds, the shield-free one-direction run, ratios to S0): the default gives bursts ×1.2270 (5-95 % [1.1988, 1.2494]) and clock ×1.2226 ([1.2047, 1.2339]), cursed share 0.757; the own-class branch ×1.1501 / ×1.1495, share 0.500; observed ×1.2262 / ×1.2419 -- printed, not asserted (a chance battle). The M-series under the new default: M07 bursts ×1.2245 (was ×1.1514), M06 ×1.4718 (was ×1.3806), against the observed ×1.181 / ×1.419. New tests: the exact expected factor (two classes → the Marksmen ×1.225, the Infantry ×1.15; three → ×1.2625 / ×1.225 / ×1.15; the branch ×1.15 for every class) and the coverage cases (a later class covered, an earlier one not, the struck class only, applied once). The scoreboard (`py -m wos_sim.formula_research.stage8r_scoreboard`): sections [1]-[10] unchanged but for [9b]'s printed Gatot reason; [11c] (the 13 real battles, report only) still calls 5 of 13 (2 of 13 median turns in the clock band) -- only the six battles with a Mia or Flora captain move (the real winner's share of 50 runs: T12_03 47 → 49, T12_04 3 → 1, RAW_02 49 → 45; T12_05, RAW_04, RAW_05 unchanged at 0 / 7 / 0), and with `curse_coverage="own_class"` they return exactly to the v2.8 numbers; [11d] / [11e] (trigger and kill-share diagnostics) move with them.

## Change log (v2.7 → v2.8), 2026-10-11: the joiner controls of 2026-10-10

The owner's lab battles of 2026-10-10 (`GAME_RULES.md` §6v, the blocks dated 2026-10-10; `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` rows 9, 10, 13, 15-18) settled three things. Data: Test E (`wos_sim/data/experiments/TestE_Hendrik_2026-10-10/`; E02 the baseline, 249 turns / 83 Aisling S3 firings / 236 kills; E03 Hendrik L4) and the joiner controls C01-C06 on the same set-up (`wos_sim/data/experiments/Joiner_Controls_2026-10-10/`, cfe4dcf; Type-2 records like the E-series; C01-C03 carry the E02 panel on the owner's statement, C06 its own panel with the widget's ×1.05). **lab_engine only** (`heroes.py`, `engine.py`); the catalog, the army engine, the router, the gate and its baseline are unchanged.

| item | v2.8 reading | status |
|---|---|---|
| **Sonya S1** "increasing Damage by 4/8/12/16/20 % for all troops" (register row 13) | a family of its own, the **PET-FED pile** (`heroes.PET_FED_DAMAGE_ROWS`, FAMILY 7): her points add into a per-(side, class) pile that holds ONE component p of the side's (its captain's) pet Lethality bonus, and the class's damage is × (1 + p + Σ the pile's rows) / (1 + p) -- the normal hits, an extra attack and, through the credit rule, every packet of the class (the Kills-row bursts). p is a declared input per side and class (`SideSpec.pet_component`, a Fraction; `LabMods.pet_inc`, `Channels.pet_fed`); a class without one is read at p = 0 -- the face value, an UPPER bound -- ASSUMED and flagged "pet component unknown: Sonya S1 upper bound x(1 + x); unvalidated". A captain's row and a joiner's row land in the same pile (one rule, no captain special case). Readings A (Jessie's damage-dealt pile) and B (the extra-damage pile: the engine's encoding since 3791ac4 -- Sonya S1 leaves `EXTRA_DAMAGE_ROWS`, `MEASURED_LIFTS` and `WORDING_LEFT`) are REJECTED: each predicts the same factor on both days | SUPPORTED: one p per day explains every Sonya clock (0.075 on 10-09 -- G06, M01 --; about 0.60 on 10-10 -- C01-C03, C06); the growth 0.53 is the +53.2 Marksman Lethality points of the owner's pet upgrade, and the same two sizes reproduce the garrison's 1.518 speed-up between the days. OPEN: which component of the pet bonus the pile is (the Pet Stat Bonuses screen's Marksman Lethality +110.82 % is the whole bonus, not p: no screen gives p); the burst's lag -- Sonya's credited burst runs ~4 % under her clock (C01 1.084 against 1.122) while the engine applies one factor to both (ASSUMED), never fitted. Captain = joiner: MEASURED (C06 = C01) |
| **the Gatot shield** (register row 10; test **T9d** closed) | Test E (E02 / E03: the Gatot-free attacker, no shield on the dying side) gives clock ratio = burst ratio = ×1.2029 exactly: the ~1.5 % clock over-delivery of every earlier rung (the v2.4 row "every damage multiplier over-delivers") was the attacker's Gatot L2 shield, a FLAT per-turn absorb, and M05's clock / burst 1.091 is the shield's share. The engine keeps abstaining where a Gatot shield decides (the flag keeps its name, `gatot_shield_mechanism_unknown`); its wording (design 4.4, 4.11, `engine.py`, `battle.py`, `heroes.FROZEN_CAPTAINS`) now reads "a flat per-turn absorb, magnitude unmeasured"; no absorb is applied | the mechanism MEASURED; the magnitude law OPEN (the pre-registered Gatot shield ladder, c41b128) |
| **class-tied skills** (register row 22) | a non-passive skill whose own damage packet or attack / strike counter belongs to a class does not trigger and is not counted when its side deployed none of that class (`heroes.tied_classes`, `Channels._triggers`); turn-cadenced or chance buffs without a packet of their own are not tied (paragraph below) | MEASURED (C06: Sonya S2 / S3 0 and 0; Gordon S1 0 in seven reports), ADOPTED for the other tied skills; the not-tied side MEASURED (Gordon S2 fires in 15 reports) |
| **a captain's widget** (register row 15) | C06's panel shows every defender Lethality row = the E02 row × 1.05 with the widget listed as a Special Bonus, and the battle delivered ×1.05, diluting nothing. The engine's widget path (`SkillSource.WIDGET`: the special pile, its own factor on the panel) on a side whose panel is NOT final gives exactly the run whose panel carries the widget, on normal hits and bursts, and a hero Lethality row beside it multiplies (×1.25, not one pile): confirmed by an exact test, no code change | MEASURED (Lethality, C06; Health, the 2026-10-01 ladder) |

The replays (`test_lab_engine_joiner_controls.py`, from the two folders' own JSON files): the shield-free one-direction run (the defender dealing; these battles have no Gatot on the attacker, so the engine's clock is the right observable), ratios to E02, p = 0.60 declared on the Marksmen; the Infantry's p is not declared, so their share runs at Sonya's upper bound, flagged. Acceptance (the 2026-10-11 brief): every engine clock within 0.5 % of the observed one -- met.

| battle | the defender's heroes added to E02 | observed turns / S3 firings / kills | clock: engine / observed | burst per firing: engine / observed | observed burst / clock |
|---|---|---|---|---|---|
| E03 | Hendrik L4 | 207 / 69 / 236 | ×1.2000 / ×1.2029 (−0.24 %) | ×1.2000 / ×1.2029 | 1.000 |
| C01 | Sonya L5 | 222 / 74 / 228 | ×1.1263 / ×1.1216 (+0.42 %) | ×1.1250 / ×1.0836 | 0.966 |
| C02 | Sonya L5 + Hendrik L4 | 185 / 61 / 227 | ×1.3525 / ×1.3459 (+0.48 %) | ×1.3500 / ×1.3088 | 0.972 |
| C03 | Sonya L4 | 226 / 75 / 232 | ×1.1000 / ×1.1018 (−0.16 %) | ×1.1000 / ×1.0879 | 0.987 |
| C04 | Gwen L4 | 207 / 69 / 236 | ×1.2000 / ×1.2029 (−0.24 %) | ×1.2000 / ×1.2029 | 1.000 |
| C05 | Gwen L4 + Blanchette L5 | 166 / 55 / 238 | ×1.5000 / ×1.5000 (0.00 %) | ×1.5000 / ×1.5219 | 1.015 |
| C06 | C05 + Sonya L5 as Mr Garvey's Lancer captain (no Lancers) + her widget (+5 %, in the panel) | 141 / 47 / 227 | ×1.7742 / ×1.7660 (+0.47 %) | ×1.7720 / ×1.6986 | 0.962 |

The engine's burst ratios are its reading exactly (Hendrik's divisor ×1.20, Gwen's own factor ×1.20, Blanchette's hero Lethality pile ×1.25, Sonya's pet-fed ×1.125 at L5 / ×1.10 at L4 with p = 0.60, the C06 panel's ×1.05 -- its Marksman Lethality row 612.6 % against 578.6 % --: one product). Every Sonya row's observed burst lags its clock (0.962-0.987) and the others' do not (C04 1.000, C05 1.015): the lag is OPEN, printed, never fitted. With p = 0.60 declared on the Infantry as well, C01 / C02 come within 0.07 % (their residual above is the Infantry's upper bound); C06's +0.47 % is the reading's own +0.34 % (the face-value product ×1.7720 against the observed ×1.766; §6v reads 1.776 with Gwen's measured 1.2029) plus the whole-turn clock (330 / 186). The engine's own E02 clock is 330 turns against the observed 249 -- the panel is folded as one pile (register row 14: the pet component's own pile is not modelled) -- so only ratios are compared. The 9 October Sonya battles at p = 0.075 (information only: their attacker carries Gatot L2's shield, not modelled): G06 clock ×1.4233 / observed ×1.4407, burst ×1.4233 / ×1.3695; M01 clock ×1.1480 / ×1.1488, burst ×1.1488 / ×1.1532.

**Class-tied skills need troops of that class** (register row 22; the coordinator's follow-up of 2026-10-11). C06 records Sonya's Lancer-based S2 / S3 with 0 triggers and no level; the engine built them (level 5, ASSUMED) and they dealt nothing (the replay without them is identical), but S3's turn cadence was counted -- 37 triggers in 186 turns -- because the army engine's trigger function falls back to the captain's class slot when no candidate class stands (`pvp_turn_engine._trigger_count_for_skill`, unchanged for the army engine). The lab rule (`heroes.tied_classes`, `CLASS_TIED_MEASURED`, `Channels.untied`, checked in `Channels._triggers`): a non-passive skill whose trigger needs troops of a class -- its own damage packet dealt by that class (`is_packet_row`: "her Lancers deal X % damage every 5 turns") or a counter of that class's attacks / strikes ("every 2 attacks, Lancers ...") -- does not trigger and is not counted when its side deployed no troops of that class (at the start of the battle). Labels: MEASURED for Sonya S2 / S3 (C06: 0 and 0) and Gordon S1 (seven Gordon-led reports with no Lancers read 0: LabRat 1v1 ×5, FarSeer 1v1, MuellerAlpaca 1v1); ADOPTED by analogy for every other tied skill. The reports also DELIMIT the rule: Gordon S2 ("increasing Lancer's Damage Dealt ... for 1 turn, every 3 turns", no damage packet of its own) fires with no Lancers in 15 reports (2 to 95 triggers: LabRat ×5, FarSeer, MuellerAlpaca, ENIF1b R01-R04, ENIF3 R08-R10, exp4c), so a turn-cadenced or chance BUFF is not class-tied even when its row names one class; passive rows never trigger. The army engine's strike counters already needed a live stack of the counted class (Sonya S2, Gordon S1 counted 0 before); the change is the class-scoped packet on a turn cadence or a chance (Sonya S3, Aisling S3, Hendrik S3, Reina S3, Nora S2, Viveca S2, Freya S2 when their class is absent). No Type-1 corpus row has such a skill with its class absent (the only rows with a class-tied captain skill and none of its class are the Gordon S1 rows, already counted 0), so no number moves (gates: PATCH_NOTES 2026-10-11). OPEN: a class wiped mid-battle (the engine keeps its reading; unmeasured).

## Change log (v2.6 → v2.7), 2026-10-10: the wording sweep

The owner's lab tests of 2026-10-07 .. 10-09 (`GAME_RULES.md` §6v; commits ca7b7f8, 3791ac4, 4fcce0d, 2181a8b) settled how six skill WORDINGS behave. The sweep read every hero text (`data/skill_display/hero_skills.json`) and every catalog row (`wos_sim/loader.py`, the workbook) and brings each row of each family onto the measured rule, in lab_engine only: `heroes.lab_rows` re-reads a skill's catalog rows (the catalog itself, the army engine, the router, the gate and its baseline are unchanged); the families are tables in `heroes` (`TARGET_DT_ROWS`, `TARGET_CURSES`, `DAMAGE_DEALT_REREAD`, `DAMAGE_DEALT_TO_CLASS`, `EXTRA_DAMAGE_ROWS`, `PROXY_REENCODED`, `NORMAL_ATTACK_ROWS`, `EXTRA_ATTACK_SKILLS`, `STAT_CUT_MEASURED`, `WORDING_LEFT`), pinned by wording in `test_lab_engine_wording_families.py` (a new hero row with a family's wording fails there until it is listed).

| family (wording) | the rule | rows re-read (old → new) | status |
|---|---|---|---|
| 1 TARGET damage-taken increase ("increasing target's / enemies' Damage Taken by", "cursing the target ... their damage taken", "the target takes / receives X % more damage for 1 turn", "X % extra damage to the next attack") | the struck target's OWN product factor on every hit it takes -- normal hits, bursts, Kills-row credits; different heroes' factors multiply, never one additive pile; by kind: permanent / chance (a target curse: rolled per attacking class, that class's hits that turn, copies one status) / timed (its stated duration) / next attack (the side's next attack event) | **Flora S1**: the army engine's per-attack guardrail (+x on the rolling class's NORMAL attack, added into its damage-dealt pile, bursts untouched) → a target curse (`TARGET_CURSES`, as Mia S1); **Dominic S2** rider ("Poisoned targets receive X % more damage for 1 turn"): Normal channel → both; **Flora S3** (enemy Infantry damage taken, 2 turns every 4): Normal → both (Hank S3 / Gordon S3, the same words, were Both); **Ahmose S3, Xura S2, Ligeia S2** riders ("the target's damage taken", "make their target take", "target damage received", 1 turn): the enemy Infantry → the struck (front) class; **Gwen S2** ("X % extra damage to the next attack from any source") and **Vulcanus S2** ("damage taken for the target ... in the next attack"; Skills → both): a multiplier on the skill's OWN packet (the army engine's `_instant_target_dt`) → a factor on the side's NEXT attack event after the firing one (`Channels._resolve_riders`: the next class in the attack order that turn, else the first class next turn), its normal hit and the bursts on its event. Unchanged (already the rule): Gwen S1, Fred S2, Mia S1, Ursar S3, Rufus S2, Hank S3, Gordon S3 | form MEASURED (Gwen S1 permanent, G02-G05 / G03; Mia S1 chance-gated, M06 / M07; Gwen × Mia the product, M06); every re-read ADOPTED by wording; Flora S1's copies MEASURED (the G-series); the attack order that decides "the next attack" ASSUMED |
| 2 damage-dealt increase ("increasing (their / all troops') damage dealt by X %") | the damage-dealt pile, (1 + Σ) / (1 + Σ cuts), additive across sources, on BOTH channels | **Gordon S2** ("increasing Lancer's Damage Dealt by 30-150 % ... for 1 turn, every 3 turns"): a damage PACKET (the army duration rule) → the Lancers' pile on its turns; **Flint S1** ("increases his infantry's Damage Dealt by 20-100 %"): a packet every turn → the Infantry's pile; **Dominic S2** Lancer row ("damage dealt per attack"): INERT (lasting "1 Attacks" it was never an active status, and never a packet) → the Lancers' pile on every Lancer attack, both channels (Ahmose S3's "damage per attack", the same words, already so); **Bradley S2 / Karol S2** ("Damage Dealt to Lancer / Infantry"): enemy damage-TAKEN factors (a product with the pile) → every friendly class's pile against that class (`LabMods`' per-target part), adding. Unchanged: Dominic S1 / S3 and Hervor S3 (`RETAGGED_BOTH`, v2.4) and every row tagged Both | MEASURED Jasser (R09 / R10, G04 / G08); ADOPTED by wording |
| 3 own-event extra damage ("X % extra / additional / more damage every N", "for each attack"; Sonya S1's "increasing Damage by") | the extra-damage pile with the credit rule (v2.4): credited-to-the-normal-attack members add into P, Kills-row bursts lifted e × (1 + P) | **Fred S3, Xura S2** ("additional damage every N strikes", missed by the v2.4 sweep): plain packets → Kills-row bursts in the pile (lifted by a credited member on their class; Fred S3's Kills rows are in report_002 / report_007); **Rufus S2** ("12-60 % extra damage for each attack"): the catalog's Marksman Attack +60 % proxy → a credited pile row (+60 % into the Marksmen's P every attack; report_001 / 002 show no Kills value for it); **Sonya S2** ("Lancers deal 15-75 % more damage every 2 attacks and Attack +5-25 % for all troops for 1 turn"): the Lancer Attack +100 % proxy → Attack +25 % for all three classes plus a credited +75 % Lancer pile row (`PROXY_REENCODED`; the split takes the Attack share from the catalog's Infantry / Marksman rows and must land on a ladder of the text) | ADOPTED by wording (the pile MEASURED for Aisling S2 / S3); Sonya S2's credited (not Kills-row) reading ASSUMED |
| 4 "normal attack damage +X %" | the normal channel of the damage-dealt pile, never a burst | **Cara S2**: the catalog's Attack +30 % proxy (a stat: every hit and burst) → Damage Dealt +30 % on the NORMAL channel, Reina S1's encoding | MEASURED Reina S1 (G04); ADOPTED Cara S2 |
| 5 "an extra attack ... dealing X % damage" | the extra-attack packet: X of the class's normal event × (1 + P) × the piles and factors, never a Kills-row burst; gated by its chance; extra attacks on one class add | **Reina S3** ("25 % chance of performing an extra attack, dealing 120-200 % damage"): a Lancer chance packet (Skills channel, no pile) → Wayne S1's extra attack on its 25 % roll per Lancer attack event | MEASURED Wayne S1 (G07 / M09); ADOPTED Reina S3; copies / sums additive ASSUMED (M08's 1.75 × one copy flagged) |
| 6 enemy stat cut ("reducing (all) enemy troops' Defense / Attack / Lethality by X %") | one divisor 1 / (1 + Σ) per (side, class, stat) | none: every such catalog row (19 skills) was already on the divisor path; Hendrik S1's label ADOPTED → MEASURED | MEASURED Hendrik S1 (M02, x1.20); ADOPTED the others |

The three "damage bonus coded as Attack" proxies (Sonya S2, Rufus S2, Cara S2) leave `MISENCODED`: the owner's 2026-10-02 decision kept their SIZE at face value, which they keep; their channel now follows their wording (the 2026-10-10 brief, stated for Cara S2; applied to the other two as the same decision). Left as they are (`heroes.WORDING_LEFT`, each with its reason): **Sonya S1** (its two battles disagree, held for a deciding battle); **Molly S2** (the owner rule of 2026-10-01, GAME_RULES §3: a per-attack "chance of increasing damage dealt" that deals damage directly, as Mia S2 whose Kills row is in T12_05); Bahiti S2 (no catalog row); Wu Ming S3 (skill damage only, by its text); Hector S2 (a decaying boost); Renee S2 / S3 (marked targets); the chance bursts Viveca S2 / Nora S2, Flora S2's passive "joint attacks"; Hendrik S3, Freya S2 (a Kills row in report_007), Hector S3, Sonya S3 (not "an extra attack"). Noted, not a family of this sweep: Flora S3's Marksman damage-dealt CUT stays on the Normal channel (Hank S3 / Gordon S3's same cut is Both).

Gates (PATCH_NOTES 2026-10-10, latest): the ratchet's path never reads the hero channels -- backtest PASS 39/39 and regression byte-identical, stage6_validate byte-identical; scoreboard [1]-[8], [10], [11a], [11b] byte-identical; [9] one row moves (the two-Gordon Lancer mirror, R2 t15 → t14 against the observed t21, NOT REPRODUCED either way: Gordon S2 now in the pile lifts Gordon S1's burst); [9b] Vulcanus through the channels at level 1 now equals the frozen folds on 82 of 95 rows (was 59; REPRODUCED 20 → 19 unchanged): the S2 rider off its own packet; [11c] moves on the 12 real battles with a re-read hero (T12_05 identical), called 5/13 unchanged, median turn in band 3/13 → 2/13. Tests: `test_lab_engine_wording_families.py` (17; each synthetic test fails when its family's re-encoding is undone).

## Change log (v2.5 → v2.6), 2026-10-10

Mia S1 "Bad Luck Streak" ("Grants all troops' attack a 50% chance of cursing the target, increasing their damage taken by 10/20/30/40/50 %") is re-encoded in lab_engine by its text (`heroes.TARGET_CURSES`, `LabMods.add_curse / curse_factor`, `Channels.curse`; `engine._channel_inc / _channel_packets / _redirects / _troop_inc`). Evidence (`GAME_RULES.md` §6v "The second 1,027-turn batch", `more_joiners_fit.py` [6]; Type 2, never fitted): M07 (Wayne L4 + Mia L3; Wayne leaves the burst alone) Aisling S3 kills per firing x1.181 -- the curse reaches the burst; M06 (Gwen L4 + Mia L3) x1.419 = Gwen's x1.20 × 1.18 -- the two damage-taken increases MULTIPLY (one pile x1.35). v2.5 kept the army engine's per-attack guardrail (+30 % on the rolling class's NORMAL attack, in its damage-dealt pile: x1.000 on the burst), which contradicts both the measurement and the text (the text names the target's damage taken).

| item | v2.6 reading | status |
|---|---|---|
| the curse's form | a target-damage-taken increase: its own product factor on the cursed class's damage -- normal hits, an extra attack and bursts (the Kills-row credit) alike -- multiplying the damage-dealt pile, the extra-damage pile and the other damage-taken factors (Gwen S1's kind) | MEASURED (M06 / M07) |
| the roll | each attacking class rolls p = 0.5 on its attack event, once per turn (the per-attack-event stream MEASURED for Gregory S2 / Rufus S3, STAGE7A §4.2); a roll curses the struck (front) class for the rest of the turn | ADOPTED |
| coverage | the rolling class's own hits on the cursed class that turn | ADOPTED |
| cross-class coverage | an earlier-attacking class's curse also covering a later class's hits that turn: with two attacking classes the later class's cursed share goes from p to 1 − (1 − p)², x1.15 → x1.225 at L3; the measured x1.18 sits between | OPEN (the engine: not, ASSUMED); test **T9e** |
| size | the text's value at the skill's level (L3 +30 %), EV 1 + p·x = x1.15 for one class's hits; the measured x1.18 is not fitted | ASSUMED |
| copies | one shared status: a class is cursed when any copy rolled for it (1 − (1 − p)^k), the curse applied once | ADOPTED (the convention MEASURED for Flora S1) |
| levels | the text's ladder 10/20/30/40/50 % | ADOPTED |
| two damage-taken increases together | a product: Gwen × Mia (M06) | MEASURED (was "unmeasured, Test C") |

The CRN replay (`test_lab_engine_mia_curse.py`, 40 seeds, the shield-free one-direction run): every Aisling S3 firing is M04's credit (× Gwen's 1.20 in M06) or that × 1.30 exactly; burst ratio M06 mean x1.3806, 5-95 % [1.3505, 1.3975] (the engine's expectation 1.20 × 1.15 = x1.380; observed x1.419), M07 mean x1.1514, [1.1383, 1.1652] (expectation x1.150; observed x1.181) -- both observations lie above the engine's 95th percentile for one battle: the game runs ~3 points above the face value, OPEN. The engine's shield-free clock: M06 x1.380 [1.365, 1.394], M07 x1.352 [1.340, 1.363] (observed x1.463 / x1.476; v2.5 seed 0: x1.350 / x1.338). Flora S1 ("a 50 % chance of increasing enemies' Damage Taken": no target named) keeps the army engine's per-attack reading. The army engine, the catalog, the router, the gate and its baseline are unchanged.

## Change log (v2.4 → v2.5), 2026-10-10

More_Joiner_Tests_2026-10-09 (M01-M11, the same instrument at 1,027 turns; `more_joiners_fit.py`; Type 2, never fitted): **Wayne's extra attack carries the kill-dash members of the extra-damage pile** -- the packet is (1 + P) × (1 + X) of the normal event, was (1 + P) + X -- MEASURED on two battles (M09 Wayne L4: 0.216 of a normal Marksman event per turn against 0.200 plain / 0.220 carrying Aisling S2's +30 % on every third Wayne turn; G07 Wayne L3: 0.161 against 0.150 / 0.165; the burst x0.995 / x0.988, no Kills row of its own); the Attack buff rides on it (M10, already so); **two copies ADD in the engine, ASSUMED** (M08 measured 1.75 × one copy, not fitted; deciding test: three copies); **Mia S1 L3 measured x1.18 on the burst and ~x1.19 on the clock against the face EV x1.15**, Gwen × Mia a product (M06 x1.419) -- the engine keeps the army's per-attack guardrail (the rolling class's normal attack only: x1.000 on the burst), ASSUMED, OPEN; the extra attack does not re-roll Mia (ASSUMED; M07's clock 2-3 % above Wayne × Mia independent). Labels only besides the Wayne packet (§4.7.1); lab_engine only.

## Change log (v2.3 → v2.4), 2026-10-09

The eight-report **1,033-turn instrument** `wos_sim/data/experiments/Gwen_Joiners_2026-10-09/` (G01-G08, `GAME_RULES.md` §6v "The 1033-turn instrument", analysis `joiners_0909_fit.py`): attacker 5,000 T1 Infantry + Gatot 2/2/2; defender Gatot 5/5/5 + Aisling 1/1/4, 3 T1 Infantry (FC8 / FC6 / FC5: Crystal Shield, so the files declare Type 2 and stay out of the Type-1 corpus; the defender takes no damage, so clock and burst are deterministic) + 10 T5 Marksmen that make every kill; clock = the Gatot S2 count, 1,033 turns at baseline. Only the defender's joiners change. **lab_engine only; the army engine, the router, the gate and its baseline are unchanged.**

| finding | change |
|---|---|
| Aisling S2's +30 % (a kill dash) LIFTS S3's credited kills x1.30 on both instruments: L01 8.0 per firing = 24 % × 1.30 of the normal-turn kills (644 / 25.1); G01 44 % against 32 % × 1.30 = 41.6 % (the excess: the attacker's shield on the normal hits) | §4.7 / §4.7.1: the **extra-damage pile** (`heroes.EXTRA_DAMAGE_ROWS`, `LabMods.extra_inc`). Members credited to the normal attack (S2, Sonya S1) add into P per (side, class, turn); the normal attack × (1 + P), its own factor; a Kills-row member (S3) is credited e × (1 + P). S2 leaves the damage-dealt pile; v2.3's "S2 does not lift the burst" (ASSUMED) is reversed: MEASURED |
| Jasser L5 reads x1.239 / x1.240 on the S2-lifted burst (G04 / G08) = (1.04 + 0.25) / 1.04 = x1.2404 | the damage-dealt pile across a captain's and a joiner's rows MEASURED; the extra-damage pile is a factor of its own (x1.187 if S2 sat in the damage-dealt pile): MEASURED on the burst, ADOPTED on the normal attack |
| Gwen L4 + Jasser L5 = the product on the clock (1.5395 against 1.538-1.544; one pile 1.484) and on the burst (1.498 against 1.49-1.50; one pile 1.433) | Gwen S1's damage-taken factor is its own factor: MEASURED (`heroes.DT_INCREASE_MEASURED`); the OPEN / scope flags on her row are cleared; every other "takes more" row ADOPTED by analogy. No arithmetic change |
| Sonya L5 ("increasing Damage by 20 %", not "damage dealt") beside Hendrik L4: burst x1.370, clock x1.441 -- neither all-damage (x1.20 / x1.20) nor normal-only (x1.00 on the burst); the 20 % adding into the extra-damage percentages gives (1.34 + 0.20) / 1.34 = x1.149 on the burst. G05 (with Jasser, four defender Infantry) runs 5 % faster than any reading | Sonya S1 → the extra-damage pile, SUPPORTED (one battle, G06); G05 FLAGGED, never fitted. No other "increasing Damage by" text exists in the catalog. **v2.8: REJECTED** (reading B) -- the Sonya battles of 2026-10-10 make her a PET-FED pile (change log v2.8) |
| Wayne L3 ("all troops launch an extra attack every 4 turns, dealing 60 %"): clock x1.144, bursts x0.988, a separate factor that multiplies with Jasser (G08 x1.451); both Gatot S2 counters equal (903 / 712) | `heroes.EXTRA_ATTACK_SKILLS`: an extra NORMAL attack of each firing class every 4 turns (first at 4), X % of its normal event without the extra-damage pile, credited to the normal attack, not counted by the attack counters. Level-3 size MEASURED; other levels by the text; the catalog's flattened packet (+100 %, Skills) is no longer a packet in lab_engine |
| Dominic S1 / S3 and Hervor S3 say "increasing (their) damage dealt by" -- Jasser / Jessie's wording, whose rows reach bursts -- but the catalog tags them Normal (the joiner red team's OPEN items, `docs/joiner_redteam_2026-10-07/kits.md`) | `heroes.RETAGGED_BOTH`: read on both channels, ADOPTED by wording (Hervor S3 found by the new catalog sweep); deciding test T9c |
| Every damage multiplier over-delivers on the clock by ~1.5 % at x1.2 (Gwen x1.215, Jasser x1.271): a shield (flat absorb ~8 % per turn) or an exponent 1.07-1.09 fit equally | STRUCTURAL, OPEN, not modelled; new test T9d (a Gatot-free rung). The burst ratios are what the lab engine reproduces. **v2.8: CLOSED** -- T9d fought as Test E (E02 / E03 2026-10-10, Hendrik L4 on the Gatot-free attacker): clock = burst = ×1.2029, so the excess was the attacker's Gatot L2 shield, a FLAT per-turn absorb (MEASURED), not an exponent; its magnitude is unmeasured (the Gatot shield ladder, c41b128), not modelled |
| Still open | Sonya alone and Hendrik alone (T9a / T9b); the target's Defense on a burst (T4d); flat packets (T4); the Gatot shield (T3); the total on a burst turn, (1 + P)(1 + e) here against the fit script's (1 + P + e), 2.6 % on the baseline burst turn (§4.7.1) |

## Change log (v2.2 → v2.3), 2026-10-08

The 12-battle Type-1 ladder `wos_sim/data/experiments/Lethality_Attack_Joiners_2026-10-07/` (corpus rows L01-L12; `GAME_RULES.md` §6v). Attacker 2,000 T1 Infantry + Gatot 1/1; defender 4 T7 Infantry + 100 FC1 T6 Marksmen, Gatot 3/3/3 + Aisling 1/1/3; clock = Gatot S2; only the defender's joiner Skill 1 changes (Lethality, Attack, damage dealt), plus a Lethality gear step and a +10 % Lethality buff.

| finding | change |
|---|---|
| The +5 % and +10 % rungs are byte-identical across Lethality, Attack and damage dealt (21 turns / 57 Aisling-S3 kills; 21 / 53), the +15 % Lethality and damage rungs too (20 / 56); one wipe time T0 in (22.0, 22.05] gives all twelve clocks as ceil(T0 / m), m the product multiplier | Attack × Lethality × (1 + damage dealt) is ONE product, exponent 1 each, for the normal hit (MEASURED, as L1 already said) |
| Aisling S3's Kills row per full firing is 8.0 × m: exponent Attack 1.00 (R07, +25 %), Lethality 1.08-1.10, damage dealt 1.10 | §4.7 / §4.11: an **own-event burst** ("X % extra damage" on the class's own attack) is X % of that event's law damage, dealer side **MEASURED**; the target side (Defense × Health divides the burst) **ADOPTED** until the new test **T4d**; the "two-channel" reading (Lethality a separate true-damage channel driving skills) is REJECTED. `lab_engine.heroes.MEASURED_BURSTS` |
| R07 (3 × Seo-yoon) is +25 % Attack: nanomart's Seo-yoon is Skill 1 level 3 (owner, 2026-10-08) | corpus correction through `_corpus/corrections.json` (`defender_hero_levels`, a new minimal key); the source JSON is left as OCR'd |
| Aisling S2 shows a KILL DASH in every report, and the S3 row is 24 % of a normal Marksman event to within ~15 % | S2's "30 % extra damage every 3 turns" is an increase on the Marksmen's normal attack on its turns, credited to that attack (ASSUMED reading of the dash). The catalog row is re-encoded Skills → Normal (`wos_sim/loader.py`); the lab engine reads a NORMAL-channel +damage row as an increase, never a packet (`heroes.is_packet_row`). That reading also moves Ligeia S3 (coded Normal in the workbook): **ASSUMED**, on weak evidence -- real reports 003-005 show no Kills value for its S3 row, but the rows were read by position and the icons are unidentified (owner check in §6). It shifts the report-only scoreboard [11] on the five Ligeia-captained real battles (T12_03, T12_04, RAW_03-05). Whether S2 lifts the S3 burst on the same turn is ASSUMED no (the NORMAL channel) and not separable while the Gatot shield's share is unknown. The army engine still makes both rows packets by duration (unchanged) |
| Two / three Jasser copies (R09 / R10) are byte-identical to the stat rungs, and ceil(T0 / 1.10) = 21 = R09 with T0 in (22.0, 22.05] while the product ×1.1025 gives 20 | lab_engine: damage-dealt INCREASES ADD in one pile per (side, class, channel), (1 + Σ increases) / (1 + Σ cuts) (`heroes.LabMods`; the T12 rows too, `troops.t12_sums`). MEASURED for copies of one skill from different owners; ADOPTED across heroes (Aisling S1 beside the Jassers) by analogy with the Health ladder (§6t). With Aisling S1 in the pile the Jasser rungs are ×(1.04 + 0.05k) / 1.04, which every clock still fits (T0 narrows to (22.0, 22.0096]). Cuts stay one divisor; damage-TAKEN increases keep the product. The army engine is unchanged. Report-only effects: scoreboard [9] AV01-AV03 now reproduce under the all-channels reading (Ahmose S2 + S3 add); [11] moves slightly on every real battle |
| Still open | the TARGET's Defense on a burst (T4d); packets whose text is a flat amount, or not a percentage of the dealer's own attack (T4); the Gatot shield (T3) |

## Change log (v2.1 → v2.2), 2026-10-07

| finding | change |
|---|---|
| eval-R4: the Ambusher's kills per trigger in the real reports cannot speak to the strike's size (A12): the struck Marksmen's G_l above T6 is extrapolated and the army-scale rate is unvalidated | new lab test **T4b** in §6 (one Ambusher strike, Gatot-clocked) |

## Change log (v2 → v2.1): the review's targeted recheck (`review/rv05_v2_recheck.py`), applied 2026-10-02

| finding | change |
|---|---|
| R5 (b) made the ×0.936 residual a protected gate constant (it would also block its own explanation) | R5 (b) replaced: no residual factor exists in the engine, the display or the gate; a row that does not reproduce is listed NOT REPRODUCED with the factor it would need printed for information only, never read by code, never ratcheted |
| §4.9's "margin in r smaller than the factor" is the deleted COIN_FLIP_GAP pattern | replaced by a provenance item "strength-ratio residual open"; no numeric band derives from any residual |
| R5 (a) used an unexplained ±5 % tolerance that C fails (4 of 7 rungs) and "≥ 8 of 9 windows" admitted the known miss | R5 (a) replaced by a comparative criterion (C closer than L on every rung; misses listed NOT REPRODUCED); one strength constant for v9 / v9b / v9c together |
| M2 Marksman rebuttal: v2 left out the second Inf→MM instrument (ENIF1b R01/R04 77.15, ENIF2 R05 76.84); with it the Marksman check reverses | the whole factorisation (both halves) is UNRESOLVED; new test T5c measures a K column on ONE instrument so instrument offsets cancel; T5a (iii) now decides only the 111.3 candidate |
| T7 at 2k v 2k is a knife-edge for the role reading (r = 0.9937; +1 % in r flips the winner) | T7 is fought as Müller 1,800 attacking Alpaca 2,000: Alpaca wins under all three readings, keeping 0.394 (account term) / 0.337 (no term) / 0.271 (role term) |
| T6b's 56 / 111 / ... holds only if no duo troop dies before the last attacker | the prediction is the full C turn loop on the actual panels (freeze it from rung 1); the closed numbers are the limit case |
| T3 is not decisive (both readings assume a flat budget, which cannot produce 21/22 under C) | T3 held until T2 and the Gatot shield ladder (`EXPERIMENT_GATOT_SHIELD.md`) |
| B1 minor: "constant to 0.03 % across three battles" | exp1 and exp2 share one panel set: two independent ratios, not three |
| B2 notes | exp4c has a clock (Gordon S2, 93–95 turns): ingest it as a clocked row; v9 / v9b / v9c share accounts and rungs: one strength constant for all three |
| R5 leans on unmeasured cells (T10 offense by extrapolation; Bradley S3's window time-average) | the v9 rows are labelled "unvalidated" until T8 |

## Change log (v1 → v2): each finding and the section that answers it

| finding | verdict | where |
|---|---|---|
| **B1** v9 ladders and the clocked N-v-N mirrors were missing; L is refuted; C fits | **AGREE**, with three listed exceptions. probe10 A: C reproduces 2v2 Inf 311–322 (obs 318–320), 2v2 Lan 36–39 (36–38), 10v10 395–422 (402–404); L gives 384–399 / 44–48 / 593–778. probe10 B: v9 survivor exponent E = 1.42 (log-RMSE 0.028; E = 1.5 gives 0.062, E = 2 gives 0.452); Bradley-clock durations inside the window for C 8/9, for L 3/9. **New:** C also explains the tanking ladder's per-death interval (78/√2 = 55.2 against 54 / 57). Exceptions: the v9c 3k-attacker rung (C 34.2 against window 28–31); the tanking ladder's first death (33); the Gatot knife-edges | §3 rewritten; §4.4 rewritten (C primary, L diagnostic only) |
| **B2** the deciding army rows are invisible to the gate | **AGREE** (exp1/exp2 parse to empty classes, probe02; exp7, X1, X2, v9* are not corpus rows) | §5: new stage **R4b** (ingestion) and an R5 acceptance criterion |
| **M1** R0 criterion | **AGREE**: the lab gate's REPRODUCED definition over its 39 baseline rows + kit-free rows | §5 R0 |
| **M2** the factorisation claim depends on cell choice | **AGREE for the Lancer cells; PARTLY REBUT for the Marksman cells.** The Marksman check holds under every choice (with the passive 2.2–3.4 %, without it 6.4–7.7 %). The Lancer check reverses with Lan→MM 516.3 and fails with Lan→Inf 111.3 (probe10 G). L5 is downgraded to UNRESOLVED (Lancer) | §2 L3, L5, the probe08 paragraph |
| **M3** fits carried forward unlabelled | **AGREE**: the S-curve is FITTED (off by default); each budget B is valid only for its copy; Lan→MM is a single-row cell; "linear pooling vs Gatot" contradicts C, so the budget model is the suspect | §2 L2, L3, L17; §4.7; T3 restated |
| **M4** inventory gaps | **AGREE**: D10–D11 (router COIN_FLIP_GAP / LAW_MODEL_ERROR; 11 of the 16 W6 coin-flip rows name the wrong winner, probe10 H), A14 (T12 = T11 + 3), M8 (Ahmose first trigger 4, not 5), G1 reworded; note on the Gatot proxy (M5) | §1 |
| **M5** R4 must not re-apply passives already inside a measured cell; the ratchet must not protect solve sources | **AGREE** | §5 R4, ratchet rules |
| **M6** fraction of runs is proc noise only | **AGREE**: no probability is shown unless every cell and rule is MEASURED | §4.9 |
| **M7** the T2 Gatot counter may tick per troop | **AGREE**: four readings pre-registered | §6 T2 |
| minor: hidden-base circularity; "no tier acceleration"; probe07 on Lv6; F2 overclaim; exp7 glyph; T4 N > 1; T5b clock; T6; C's army definition | all **AGREE** | §2, §1 F2, §3, §4.4, §6 |
| test list | **ADOPT** the corrected priority, with one addition (T5a gains an inert-Gatot Lan→Inf cell, which decides M2) | §6 |

Research and design only. Nothing in `E:\WOS\Battle Simulator` was modified. The repo was read at
master `6a1a208`, with another session's uncommitted corpus edits on disk (273 corpus rows).

Every number below comes from a script in this folder. To reproduce:
`set PYTHONPATH=E:\WOS\Battle Simulator`, then `py probeNN_*.py`. Each script's saved output is the
`probeNN_*.out.txt` file beside it. `stage6_validate.out.txt` is the repo's own validator, run
read-only.

> **Repo copy (2026-10-02, eval-R0 condition 5).** The scripts cited here as `probeNN_*.py` / `review/rvNN_*.py` are
> in the repo at `wos_sim/formula_research/stage8r_evidence/probes/` and `.../stage8r_evidence/review/`, each with its
> saved `.out.txt` (and `probes/stage6_validate.out.txt`). Only their path lines were changed (the hard-coded
> checkout path became the repo root). Run any of them from the repo root, e.g.
> `py -m wos_sim.formula_research.stage8r_evidence.probes.probe03_pooling` or
> `py -m wos_sim.formula_research.stage8r_evidence.review.rv04_small_mirrors`.
> Re-run on the committed 267-row corpus, every script reproduces its saved output except `probe01_counts` (row
> counts: the design ran on the main checkout's 273 rows, 6 of them the then-uncommitted Vulcanus True-Strike
> battles) and blank-line formatting in `rv05`.

| script | what it establishes |
|---|---|
| `probe01_counts.py` | count structure of the Type-1 corpus: every multi-unit row, and the largest N |
| `probe02_bigN_rows.py` | full dump of the rows with ≥10 units and of the legacy army-scale rows |
| `probe03_pooling.py` | the dealer-pooling exponent, tested on NanoMart N-vs-200 rows, the army-scale lab battles and the Vulcanus clocks |
| `probe04_law_structure.py` | frozen versus re-derived K/G cells; the factorisation with and without the counter passive; the "hidden base" reading |
| `probe05_real_durations.py` | how long the 13 real battles would last under the lab law (hero-free) |
| `probe06_army_engine.py` | runs the production army engine: its 1v1 clock, the doubled counter, the Ambusher packet, def_k |
| `probe07_lab_vs_army_R.py` | does the lab law predict the army-scale class-pair constants? |
| `probe08_passive_factorization.py` | out-of-sample test of the passive-corrected K cells (the repo's validator, patched in memory) |
| `probe09_test_predictions.py` | frozen predictions for the proposed lab tests |
| `probe10_v2_checks.py` | v2 re-checks: clocked mirrors; v9 ladders (survivor exponent, durations); tanking interval under C; T1' / T2 / T3 predictions; factorisation per cell choice; W6 coin-flip rows |

Each claim carries one of four labels:
- **MEASURED**: a Type-1 battle pins it.
- **DERIVED**: arithmetic on measured values or game text, with no new number.
- **ASSUMED**: a choice that no battle pins.
- **FITTED**: tuned so that battles come out right. Banned.

---

## 0. Summary

1. **Inventory (section 1).** 52 items on the production path need action:
   - 12 fitted engine factors;
   - 11 display-layer fits (two on the router's deterministic path);
   - 8 mechanisms implemented against game text or a lab measurement;
   - 14 structural assumptions;
   - 7 inert or off-path constants.

   Ten game values and measured rules stay. Probe06 confirms by execution:
   - the army engine's 1v1 T1 mirror ends in **30 turns** (lab: 264 to 301), at every N from 1 to 100,000;
   - a perfect mirror is won by the attacker (def_k);
   - the counter is applied **×1.21** (cm and Master Brawler both);
   - an Ambusher proc adds a full extra packet.
2. **The lab law's own constants (section 2).**
   - The panel-space form t = C·D·H/(A·L), with exponents +1 +1 −1 −1, is measured.
   - The K, G_w and G_l cells are per-cell measurements, not derivations.
   - Read together, the cells say the **displayed base-stat table is not what the game multiplies**. Effective offense and toughness rise by about the same factor per tier (×1.45–1.49 at T2, ×2.0–2.4 at T3, ×3.4–4.4 at T6), while the displayed table products rise ×1.5 to ×49 over the same tiers.
     - Independent content: the Infantry offense/toughness parity at T2–T6 (equivalent to the flat same-class mirrors) and one Lancer cell (0.646 predicted against 0.654 measured).
     - The rest re-expresses the cells; it is not new evidence.
   - **There is no tier acceleration relative to the displayed table.** G_w > 1 means higher tiers kill slower than the table says. In absolute terms higher tiers are of course stronger.
   - **K factorisation: supported for the Marksman-dealer cells, UNRESOLVED for the Lancer cells (v2).**
     - With the +10 % counter passive, the Marksman check is 2.2–3.4 % under every cell choice, against 6.4–7.7 % without it.
     - The Lancer check depends on which Lan→MM and Lan→Inf values are used, and Lan→Inf 90.38 rests on linear pooling against Gatot, which C contradicts.
     - A clean Lan→Inf cell against an inert-Gatot target decides it (T5a).
3. **Scale (section 3, rewritten in v2).**
   - Largest counts:
     - clocked: 300 per side (NanoMart) or 205 dealers against Gatot;
     - deterministic: 20,000 (exp1);
     - deterministic with a clock: 3k–20k (the v9 ladders, Bradley clock).
   - **L (P = N) is refuted.** It misses all three clocked N-v-N mirrors (2v2 Inf 384–399 against 318–320; 10v10 593–778 against 402–404) and 6 of 9 v9 durations, and gets the v9 survivor exponent wrong (2 against 1.42).
   - **The literal √N law is refuted:** about 3,500 turns for NanoMart 300v200 (observed 297) and 10⁴ turns for the real battles.
   - **C, rate ∝ √(N_dealer · min(N_A0, N_B0)), is primary.**
     - It fits every clocked or panel-free count row: the small-N rows, the 1-vs-N rows, the three clocked mirrors, NanoMart N-v-200 (survivors to 0.3 troops), the v9 survivor exponent, v9 durations 8/9, and the tanking interval 55.2 against 54 / 57.
     - It is still a **constructed** rule with **no known mechanism**.
     - Real hero-free battles under C last 32–58 turns, against 12–47 observed.
   - Open:
     - a strength-ratio residual at large panels: ×0.936 in r for Alpaca–Müller exp1 / exp2 / exp7, about ×0.74 for X2;
     - the Gatot shield mechanism: under C the budget-linear reading becomes a contradiction;
     - the v9c 3k-attacker duration;
     - the tanking ladder's first death.
4. **One engine (section 4).** A turn loop with per-target HP accumulators whose per-turn damage *is* the law's rate:
   - deaths land on whole turns;
   - front-class absorption;
   - C pooling (L kept only as a diagnostic);
   - a 1,500-turn cap at which the attacker loses;
   - hero skills enter through the measured channels;
   - procs are rolled per the measured streams.

   **No probability is shown unless every cell and rule used is MEASURED.** Otherwise the outcome is shown labelled "unvalidated", with the list of what is not measured. Provenance flags replace every error band and the router's 10 % coin-flip band.
5. **Build plan (section 5).** R0, R1, R2, R3, R4, **R4b (ingest the army-scale lab rows)**, R5 (needs Martin's decision under CLAUDE.md rule 4), R6, R7.
   - R0 acceptance is the lab gate's REPRODUCED definition.
   - R4 never re-applies a passive already inside a measured cell.
   - The ratchet never protects solve-source rows.
6. **Lab tests (section 6, the review's priority adopted).**
   - T0: screenshots + nanomart/minimart L/H panels;
   - T1' + T7: exp1's accounts at 3:2 and 2:3, then roles swapped;
   - T2: four readings;
   - T5a: plus an inert-Gatot Lan→Inf cell;
   - T4: with an N > 1 rung;
   - T6b;
   - T3: restated, after T2;
   - T8.

   Dropped: T5b and the 30k rung. Deferred: T6.

---

## 1. Inventory of non-measured constants on the army production path

Production path:
- `server.py` hardcodes `engine="turn"`.
- `api.predict` (`predictor/api.py:62-182`) calls `construct.build`, then `kernel.engine_meta` (turn-engine near-even probe), then `kernel.run_batch`, then `pvp_turn_engine.run_batch_construct`.
- `simulate_turns` reuses `pvp_engine.base_strike_damage` with `farm_engine.BEST_PARAMS`.
- Display: `winprob.hybrid_win_prob_ex` and `kernel.call_stability`.

"Origin" gives the first commit that contains the string (`git log --reverse -S`). `8d29414` (2026-07-06) is the initial import of pre-git work; its true provenance is in the cited comment.

### 1a. Fitted engine factors (12): all are deleted

| # | constant = value | file:line | what it does | origin | replacement |
|---|---|---|---|---|---|
| F1 | `rate` = 168 | `pvp_turn_engine.py:80`, used `:1907-1909` | multiplies every packet of both sides | 8d29414; `kernel.py:40-45`: fitted 2026-07-05 to the r6/r8 real-battle durations (GAME_RULES §6r) | **deleted**: per-turn damage = the law's rate (target-unit HP pools per turn). Probe06(1): the 1v1 T1 mirror ends at 30 turns against the lab's 264–301 |
| F2 | `def_k` = 0.45 | `:85`, `:1909` (line numbers before the removal) | defender output ×0.45 | 01be32a / fd08ace, 2026-07-08 (the A4 lock) | **deleted** -- and **REMOVED FROM PRODUCTION 2026-10-18** (owner approval; `TURN_PARAMS` and the turn loop no longer have it: no role term, MEASURED by the role swap 2-1 / 2-2 = B00012 / B00014; PATCH_NOTES.md 2026-10-18). (v2 wording: a residual remains). NanoMart N-vs-200 needs no role term (r = 0.997 under C). Under C, the Alpaca-attacking-Müller mirrors exp1 / exp2 / exp7 need r × 0.936: an unexplained ~6.4 % on the attacker (or Alpaca) side. That is an order of magnitude from def_k's ×0.45 on the defender, and is open (T1' / T7). Probe06(4): an exact 1000v1000 mirror leaves the attacker 539 survivors |
| F3 | `fire_mode` = "start" (+ `fire_blend`) | `:90`, `:1643-1649` | each stack fires at its starting size until wiped ("wounded keep fighting") | ab857b8, 9a009ad, 2026-07-08 | **HP mode** (section 4.6): output comes from live whole units. A unit fights at full strength until its HP pool is spent (MEASURED: the 1v1 Gatot clocks and the linear target rule) |
| F4 | `mod_gamma` = 0.30 | `:100`; read only by the legacy modes `:1195`, `:1203` | squeeze exponent | ab857b8 | deleted, with the `legacy` / `dt_multiplicative` modes |
| F5 | `K_skill` = 0.15 | `:128`; used `:1767`, `:1787` | scales every hero damage-skill packet by 0.15 | fd08ace, 2026-07-08 | **deleted**: a packet is the skill's % of that class's law damage for the event (game text). Measure once (T4) |
| F6 | `q_def` = 0.7, `q_def_ref` = 400,000 | `:131`; `pvp_engine.py:94-98` | compresses the defense denominator toward 400k | fd08ace | deleted: Defense and Health exponents are 1 (MEASURED, Defense and Health ladders) |
| F7 | `ki`/`kl`/`km` = 2.7046 / 2.3338 / 1.2057 | `farm_engine.py:275-277`; `pvp_engine.py:38`, `:99` | per-dealer-class coefficient | 8d29414; round-4 beast-battle differential-evolution fit (`farm_engine.py:268-274`) | Off(class) and Tough(class) from the measured K cells (section 2, L5) |
| F8 | `qd` = 0.4967 | `farm_engine.py:276`; `pvp_engine.py:94` | exponent on target Defense | 8d29414 (beast fit) | exponent 1 (MEASURED) |
| F9 | `qh` = 1.4531 | same | exponent on target Health | 8d29414 (beast fit) | exponent 1 (MEASURED) |
| F10 | `so` = 1.3028 with `TIER_POWER` | `farm_engine.py:277`; `pvp_engine.py:100`; `troop_catalog.py:82` | divides by power(tier)^1.30 | 8d29414 (beast fit) | the measured tier cells G_w / G_l, or m(τ) (section 2) |
| F11 | `pin` = 0.8186 | `pvp_engine.py:104-105` | the targeted front stack fires at 82 % | 8d29414 (beast fit) | **deleted, nothing needed**: no Type-1 row needs it |
| F12 | `pc` = 1.1239 | `pvp_engine.py:106-107` | penetration base_A / (base_A + pc·D) | 8d29414 (beast fit) | **deleted**: Defense enters once, exponent −1 (MEASURED) |

### 1b. Display-layer fits (11): all are deleted. Win% follows section 4.9

| # | constant = value | file:line | what it does | origin |
|---|---|---|---|---|
| D1 | `engine_meta` model_error 0.5 / 0.35 | `kernel.py:330-342` | error band attached to the turn engine | ab857b8 |
| D2 | near-even probe band 0.20, swing 0.05 | `kernel.py:194-229` | coin-flip flag | ddabff4, fd08ace |
| D3 | `STABILITY_MULTS` 0.800–1.200 (17 points) + `call_stability` | `kernel.py:232-292` | own-strength sweep | 41a17ea, 2026-09-10 |
| D4 | strength index n·(off·tough)^0.25 | `kernel.py:295-305`; `winprob.py:329-335` | static strength | fd08ace |
| D5 | `K_SLOPE` = 10 | `winprob.py:121`, `:364` | sigmoid slope | 7c78048, 2026-07-09 |
| D6 | `BAND` = 0.20 | `winprob.py:122`, `:399` | near-even band | 7c78048 |
| D7 | `NEAR_EVEN_HIT_RATE` 0.750, giving `DAMP` 0.5 | `winprob.py:131-132`, `:412` | maps the sim's call onto the old engine's 15/20 accuracy | 41a17ea |
| D8 | `PARITY` = 0.5 | `winprob.py:133` | sigmoid centre (an exact mirror is a mutual wipe by game rule, GAME_RULES §4 corollary) | 7c78048 |
| D9 | joiner fold (`_fold_amount`, `_joiner_mults`), the `hybrid_win_prob_ex` branch rules, `winprob_calibrated.py` + `winprob_calibration.json` (turn a/b; army σ 0.0197) | `winprob.py:136-…`; `winprob_calibrated.py:61-91` | display transforms | 7c78048 … 41a17ea … 6a1a208 |
| D10 | `COIN_FLIP_GAP` = 0.10 (v2) | `type1_router.py:76` | labels a deterministic law call "coin flip, p = 0.5" when the two clocks are within 10 %. In `stage6_validate` W6, 16 rows are left ungraded this way and **11 of them name the wrong winner** (probe10 H) | 3849b2e, 2026-07-23 |
| D11 | `LAW_MODEL_ERROR` = 0.03 (v2) | `type1_router.py:79` | an error band attached to deterministic answers | 3849b2e |

D10 and D11 are replaced by provenance (section 4.9). A deterministic call whose margin is smaller than the instrument spread of the cells it uses is shown as "law error exceeds the margin", with no probability.

### 1c. Mechanisms implemented against game text or a lab measurement (8)

| # | item | file:line | what it does now | origin | replacement |
|---|---|---|---|---|---|
| M1 | `cm` = 1.10 counter in `base_strike_damage`, **on top of** the Master Brawler / Charge / Ranged Strike damage-dealt rows | `pvp_engine.py:108-109`; `pvp_turn_engine.py:1309-1318` | counter applied twice: **×1.2100** (probe06(2); ×1.1000 with cm = 1) | 8d29414 (`farm_engine.py:266` "wostools counter") | applied once, through the troop passive, exactly as the passive-corrected factorisation reads the K cells |
| M2 | Bands of Steel receiver | `troop_catalog.py:149-150`; `pvp_turn_engine.py:1307-1316` | +10 % Defense on **own Lancers** | 8d29414 | +10 % Infantry Defense **when struck by Lancers** (text) |
| M3 | Body of Light receiver | `troop_catalog.py:157-168`; same lines | +4 / 6 % Defense on **all three** own classes | 8d29414 | Infantry only (text: "Infantry Defense +4 %") |
| M4 | Crystal Shield "offsetting 36 damage" | `troop_catalog.py:151-156`; `pvp_turn_engine.py:1601-1618`, `:1972-1974` | subtracts **36 troops** from every packet on a per-side-turn roll | 8d29414 | 36 *damage* converted to HP-pool units by the law. The damage-to-HP scale is unmeasured: flag it. Roll per incoming attack event (STAGE7A_REPORT §4.6 lead; identity of the icon open) |
| M5 | Gatot S2 King's Bestowal as +30 % Defense (catalog proxy; the owner kept face value on 2026-10-02) | catalog rows; PATCH_NOTES 2026-10-02 decision (1) | Defense multiplier | workbook | text: "Shield … equal to Attack × 6–30 % each time they attack, for 1 turn". Lab: budget absorb, measured per copy and state (`stage6_gatot`). **v2 note:** on 2026-10-02 the owner chose face value over the squeeze for proxy rows. Keeping +30 % today is consistent with that decision. Replacing the proxy with a real shield is a further step that needs the shield mechanism (open: §3, T3) and his agreement; it is not a contradiction of his decision. **Production 2026-10-18 (owner approval):** the proxy (Gatot S2 and Elif S3) has no stat effect on the army path and no absorb is modelled -- the absorb is MEASURED flat, once per turn for the whole class, about 0.47 T1 Infantry a turn at L2 (3A / 3B / 3C, register row 10), negligible at army size |
| M6 | Ahmose S1 as an attack pause | `pvp_turn_engine.py:752-760`, `:1889-1891` | own Infantry skips its attack | 8d29414 | lab kit: damage-taken cut 1/(1+x), 2 turns in 5, first trigger turn 4, counter floor((t+1)/5) (MEASURED AV01–AV03, `stage6_lab_kits`) |
| M7 | T12 Indomitable Wall (1 − 0.006L) and Meridian Phalanx Infantry damage-taken (1 − 0.01L) | `t12.py:32-34`; applied `pvp_turn_engine.py:1696-1698`, `:1764-1766`, `:1905-1906` | literal (1−x) cuts, in a separate multiplied channel | 8d29414 | the pooled divisor 1/(1+Σx) in the damage-dealt-cut and damage-taken-cut channels (MEASURED for damage taken, GAME_RULES §6u; ADOPTED for damage dealt) |
| M8 | Ahmose S1 first fire at turn 5 (v2) | `pvp_turn_engine.py:752-755` | fires on turns 5, 10, … | 8d29414 | measured first trigger on **turn 4**, counter floor((t + 1)/5) (AV01–AV03; `stage6_lab_kits`). The 673 → 134 count cannot tell 4 from 5; the AV clocks can |

### 1d. Structural assumptions (14)

| # | item | file:line | origin | replacement / status |
|---|---|---|---|---|
| A1 | `max_turns` = 4000; at the cap the larger army wins | `pvp_turn_engine.py:1856`, `:2012-2013` | 8d29414 | **cap 1500, and the attacker loses at the cap** (MEASURED: rows end at exactly 1500 Gatot triggers. AlpacaMueller_21v1: the attacker keeps 11 of 21 and still loses). GAME_RULES 2026-07-02 "no turn cap" is superseded by this later measurement; real battles never get near it. **Production 2026-10-18 (owner approval):** `CAP_TURNS` = 1500, the defender wins at the cap (B00007, B00021; register row 28) |
| A2 | overflow cascades to the next class inside a turn | `:1804-1828` | 8d29414 | unmeasured. The lab measured a *cadence-limited* backline mop-up in one regime (`stage5_composition.py:15-23`). Test T6 |
| A3 | damage-dealt / damage-taken *increases* multiply | `_Mods.dd_factor/dt_factor` `:352-375` | 6a1a208 | ADOPTED. Test C of `EXPERIMENT_SKILL_POOLS.md` |
| A4 | hero stat cuts as one divisor | `_stat_multiplier` `:1129-1152` | 6a1a208 | ADOPTED. Test E (designed, not fought) |
| A5 | FC defaults to 10 when the profile omits it | `:1081` | 8d29414 | require FC; decline if missing |
| A6 | base stats from `troop_catalog` (wostools snapshot), which **diverges** from `docs/TroopStats` (used by the law). T6 Infantry: 6/9/6/11 against 7/10/6/12 | `troop_catalog.py:18-96`; `stage6_tables.py:37-42` | 8d29414 | one source: the law's measured cells (section 2: they absorb the base) |
| A7 | fractional tier = linear interpolation of base stats | `construct.py:65` | 8d29414 | per-tier stacks (a mixed-tier class is several stacks) |
| A8 | every hero at skill level 5 (`SideProfile.hero_levels` ignored) | `mechanics.py:33` | 8d29414 | per-level ladders + `hero_levels`. Army default "L5" is flagged ASSUMED |
| A9 | T12 multipliers in their own channel | `:1696-1698`, `:1764-1766` | 8d29414 | pool with hero cuts in the same channel (ADOPTED) |
| A10 | Lynn S3 self-stacking; Cara S3 targets Lancer/Marksman from turn 2 | `:738-751`, `:763-764` | 8d29414 / 11d71e0 | unmeasured; keep, flagged |
| A11 | Incandescent Field "half damage" now passes the divisor as ×0.667 | `troop_catalog.py:181-186`; `_cut_split` `:229-249` | 6a1a208 | undetermined: is the proc internally "damage taken −50 %" (giving 1/1.5) or a literal halving? Flag it |
| A12 | Ambusher = one roll per side-turn, an extra whole-stack attack | `:1485-1488`, `:1728-1729` | 8d29414 | stream MEASURED (0.20 per own-Lancer strike, STAGE7A §4.2). "Extra attack" is an owner rule (GAME_RULES §4, 2026-10-01). Magnitude (whole stack) unmeasured |
| A13 | casualties are continuous fractions (no whole-unit deaths) | `_apply_packets_full` `:1794-1828` | 8d29414 | per-target HP accumulators, deaths on whole turns (section 4.6) |
| A14 | T12 base stats = T11 at the same FC + 3 per stat (v2) | `troop_catalog.py:61-63` | 8d29414 | screenshot-verified for all three classes **at FC10 only** (GAME_RULES §6e). Other FC levels follow the rule by ASSUMPTION; the docstring itself says Lancer / Marksman are "derived". Under §2 the displayed base does not enter the law directly anyway; T12 needs its own m(τ) rung (T8) |

### 1e. Inert or off-path (7): delete

| # | item | file:line |
|---|---|---|
| I1 | `def_ed` = 1.0 (inert at 1.0) | `pvp_turn_engine.py:86`, `:1910-1913` |
| I2 | `cara_burst` = 1.0 | `:140`, `:1768-1769` |
| I3 | `enemy_ab` (default 0.0) | `:1920-1926` |
| I4 | `q_off` / `q_off_ref` 300,000 (q_off = 1) | `pvp_engine.py:84-93` |
| I5 | `kb`, `ed`, `bpow` (beast incoming) | `farm_engine.py:275-277` (farm path only) |
| I6 | `kernel.DEFAULT_PVP_PARAMS` (168 / 1000 / 0.483), the `pvp_kernel` box, `proc.BatchKernel` | `kernel.py:46`, `:134-191`, `:403-442`: general engine only, never reached because `server.py` hardcodes the turn engine (`kernel.py:450-457`) |
| I7 | `army_router.R_TABLE` (fitted on exp4…X2) | opt-in only, `api.py:35-57` |

### 1f. Game values and measured rules that stay (10)

| item | where | status |
|---|---|---|
| G1 | Ambusher 20 % (`ambush_proc` `:138`; `mechanics.py:55`) | **game text**. The real reports are consistent with 0.20 but only bound the rate to about 0.16–0.33 (76 triggers over an interval of 229–470 Lancer strikes, STAGE7A §4.2). Not a lab measurement (v2) |
| G2 | troop-skill percentages (`troop_catalog.py:145-214`) | game text |
| G3 | T12 per-level values, 5-turn window, Starfire ramp, clamp 24 (`t12.py:17-35`) | tooltips (GAME_RULES §6e) + owner cap |
| G4 | `severe_fraction` 0.35 (`summary.py:378`) | game bookkeeping (GAME_RULES 2026-07-02 rule 1). Every lab report shows it, e.g. exp1 5,308/15,163 = 35.0 % |
| G5 | one attack event per class per turn (`mechanics.py:38`) | MEASURED (STAGE7A §4.3) |
| G6 | joiner cap 4; joiners fire skill 1 only (`mechanics.py:32`) | game rule |
| G7 | simultaneous resolution | owner rule, GAME_RULES §4 |
| G8 | absorption order Infantry → Lancer → Marksman (`pvp_engine.py:34`) | game rule + MEASURED in the lab composition rows |
| G9 | per-attack chance skills affect that attack; windows refresh; copies of a timed skill share one status; passive copies add; every-N-turn skills fire first at turn N | MEASURED (PATCH_NOTES 2026-09-28 to 10-01). Exception (v2): "first at N" is measured for Vulcanus S3 (3, 6, 9), but Ahmose S1 first triggers at **turn 4** (AV01–AV03), so the rule is per skill, not universal (see M8) |
| G10 | hero stat pile (sum), widget + item pile, damage-taken cut divisor | MEASURED (GAME_RULES §6t, §6u) |

---

## 2. Is the lab law itself free of fits?

The law (`stage6_tables.py:5-10`):

turns(dealer kills one target) = K(c_d, c_t) · D_t·H_t / (A_d·L_d) · G_w(c_d, τ_d) · G_l(c_t, τ_t) · count rule.

Effective stats = base × (1 + panel), plus the hero piles.

The classes used below:
- **(a)** derived from base stats and game rules;
- **(b)** a per-cell constant MEASURED from Type-1 rows;
- **(c)** an extrapolation, factorisation or assumption.

| # | element | values | class | evidence and caveats |
|---|---|---|---|---|
| L1 | panel-space form; exponents (A, L, D, H) = (+1, +1, −1, −1); the dealer's own Health is irrelevant | — | **(b) settled** | four Gatot isolation ladders (36 rows ≤ 0.4 turn); Lethality exponent in [0.954, 1.106]; MuellerAlpaca ±3 % with captured L/H |
| L2 | K cells: Inf→Inf 12.524, Inf→Lan 22.43, Inf→MM 73.16, MM→Inf 90.11, MM→MM 566.66, Lan→MM 488.71 | | **(b)** | probe04(a) re-derives them from the corpus: 12.524 (39 rows, spread 12.13–12.89), 22.431, 73.304, 91.159, 566.655. **Lan→MM is a single-row cell** (ENIF3 R08, 488.71); the corpus median over the Gordon rows is 516.3 (+5.6 %), and which one is used decides the Lancer factorisation check (L5) |
| L3 | Lan→Inf 90.38 | band [90.38, 91.04] | **FITTED-conditional (v2)** | solved through the Gatot budget gate *assuming linear pooling at N = 40 / 41*. Under C (section 3) that assumption fails, so the cell is not usable as evidence. The T3 "ordinary" edge gives 111.29 (+23 %) |
| L4 | Lan→Lan 149.83, MM→Lan 167.56 | | **(c)** factorised | stage6_validate D6 FAILs: Lancer mirrors −14 % / −19 % |
| L5 | factorisation K = f(d)·g(t) with the +10 % counter passive | — | **v2: supported for the Marksman dealer; UNRESOLVED for the Lancer dealer** | probe10 G, every choice of the uncertain cells. **Marksman check** (MM→Inf with MM→MM): 2.2–3.4 % with the passive against 6.4–7.7 % without, so the passive reading holds whichever MM→Inf value is used. **Lancer check:** 1.8 % with the passive (8.0 % without) only with Lan→MM 488.7 and Lan→Inf 90.38. With Lan→MM 516.3 it reverses (2.3 % without, 7.6 % with). With Lan→Inf 111.3 it fails both ways (20.9 % / 33 %). Lan→Inf 90.38 rests on the linear-pooling reading against Gatot (L3), which C contradicts. Tough / Off below are therefore T1 bookkeeping, not a law: T1 Tough Inf 300.6, Lan 98.7, MM 73.2; Off Inf 1, Lan 2.75, MM 3.83 (probe04 d). **What decides it:** a clean Lan→Inf cell against an **inert-Gatot** Infantry target (the D4 state, `stage6_hero_state.py:37-41`: plain law within ±3.2 %, no shield), plus Lan→MM re-measured on a second instrument (T5a) |
| L6 | G_w Infantry T1–T7 | 1, 2.680, 4.323, 5.884, 9.791, 10.889, 14.285 | **(b)** | FarSeer ×2 + beasts (≤ 6 %); T7 on a different instrument. Open tension: the same instrument gives G_w(6) = 12.7–13.0 against 10.889 (×1.17–1.19) |
| L6' | G_w Infantry T8–T10 | cube-root interpolant anchored at T6 | **(c)** | the T10 FC2 pair cell 16.658 (b, one configuration) sits about 20 % below the extrapolation (20.69) |
| L7 | G_w Lancer T1 / T3 / T6 | 1, 1.091, 1.625 | **(b)** with wide bands ([0.94, 1.26], [1.43, 1.83]) | T2/T4/T5 geometric fill and > T6: **(c)** |
| L8 | G_w Marksman | 1.0, band [1, 1.17] | **(c)** bounded | entangled with the Gatot kit |
| L9 | G_l Infantry T1–T10 | 1 … 0.777 | **(b)** | v5 ladder, T1 dealer only |
| L10 | G_l Lancer T2 | 0.654 | **(b)** (2 rows) | every other Lancer tier is **(c)**: Infantry fallback (0.748 at T6) |
| L11 | G_l Marksman T3 / T6 | 0.2488, 0.0846 | **(b)** (one row each) | other tiers: **(c)** |
| L12 | count: sqrt(N) dealers | | **(b)** for N = 2, 3, 5 against one target; **(c)** beyond | NanoMart 2v1 / 3v1 / 1v2 / 1v3 / 1v5 (STAGE3_REPORT §5: g/√N 1.000 / 1.004 attacker side, 0.94–0.96 defender side); ENIF1b R03 −1.6 %. v2: beyond N ≈ 5 the C rule (section 3) is primary and supported. Against a Gatot budget, N = 21–205 "needs linear" only under the budget model. A pooling rule that changes with the target's hero is a red flag, so v2 treats the **budget model** as the suspect (L17) |
| L13 | linear target count | | **(b)**, N ≤ 18 | FarSeer 1v18 ×3, A04, N01: obs/linear 0.999–1.001; AV01–AV03 +0.1 to +0.3 % |
| L14 | sequential tanking 33/78, 54/78, 57/78 | | **(b)** in ONE regime; **(c)** anywhere else | one defender duo (Alpaca FC1 Infantry + Gatot, FC1 Marksman + Vulcanus), N ≤ 5 (`stage5_composition.py:32-37`). **v2, DERIVED from C:** for N ≥ 2 attackers, C = min(N, 2) = 2, so each 1-unit duo stack fires at √2 × its solo rate, giving a per-death interval of 78/√2 = **55.2**, against the measured 54 (middle) and 57 (last). C does **not** explain the first death at 33 |
| L15 | mop-up 4/3 turns per backline unit; latency MM 2 / Lan 3 | | **(b)** same duo | 16/16 exact; throughput does not scale with the target's HP. Mechanism unknown |
| L16 | 1,500-turn cap; the attacker loses at the cap | | **(b)** | capped rows end at exactly 1500 triggers |
| L17 | Gatot kit: budget B per copy and state (Mueller 201.95, FarSeer 30.15, Alpaca 879.3); linear volley pooling against B; hero-led S-curve S(d) = 1 + a·e^(−d/d0) | | **v2 labels.** Each B is a **one-battle solve, valid only for the copy and state it was solved from** (the bracket rows are consistency checks, not independent measurements). **The S-curve is FITTED** (a 2-parameter family solved from 2 points) and **off by default** in R0. "Linear volley pooling against B" is a consequence of the budget model; under C it is a contradiction, so the **shield mechanism is unknown** | the S2 text "shield = Attack × 6–30 % per attack, 1 turn" is a derivation lead, not checked. Under √N (C) pooling, a 22-vs-21 knife-edge needs a single Marksman about 1.8× stronger than the law's clock (t1 ≤ 17.6 against 31.3 turns), or a shield that is not a flat per-turn budget. T2, then T3 |
| L18 | Vulcanus folds (S1 ×0.96, S2 ×31/30, S3 −12 % Defense every 3 turns) | | **(a)**, from text + measured cadence | −6.5 % Vulcanus-dealer systematic: **(c)**, open |
| L19 | Seo-yoon +15 %; Health pile; damage-taken divisor; Ahmose / Eleonora cadences | | (a) / **(b)** | GAME_RULES §6t, §6u |

### The owner's 12 July objection, confronted

Is there an "accelerated kill rate as tier increases"? **Not relative to the displayed table; the data say the opposite.** In absolute terms a higher tier is stronger, as it should be. Probe04(c) converts every measured G cell into an effective-stat ratio:
- effective offense O(τ)/O(1) = [A·L(τ)/A·L(1)] / G_w;
- effective toughness T(τ)/T(1) = [D·H(τ)/D·H(1)] · G_l.

| tier | displayed table ratio | effective ratio (all measured cells) |
|---|---|---|
| T2 | Inf A·L ×4.00, Inf D·H ×1.46, Lan D·H ×2.25 | **×1.49, ×1.45, ×1.47** |
| T3 | Inf A·L ×9, Inf D·H ×2.25, Lan A·L ×2.4, MM A·L ×2.4, MM D·H ×9 | **×2.08, ×2.03, ×2.20, ×2.40 (G_w^MM = 1), ×2.24** |
| T6 | Inf A·L ×42, Inf D·H ×5, Lan A·L ×5.5, MM A·L ×4.4, MM D·H ×49 | **×3.86, ×3.74, ×3.38, ×4.40, ×4.15** |
| T7 | Inf A·L ×56, Inf D·H ×5.96 | ×3.92, ×4.42 |
| T9 / T10 | Inf D·H ×8.1 / ×9.3; T10 FC2 offense | ×6.15 / ×7.25; offense ×7.92 |

Three things follow.
1. **The panel percentages multiply in full** (L1, measured). The displayed base numbers do **not** enter the formula the way the panels do. Across tiers, a class's A·L or D·H changes by ×1.5 to ×49, while what the game actually uses changes by about the same factor (×1.5, ×2.1, ×3.4–4.4) **for every class and for offense and toughness alike**. G_w > 1 and G_l < 1 *damp* the table: they do not accelerate anything.
2. Martin's statement "a troop has a base stat, modified by the hero and chief stats" holds. **The base stat the game multiplies is a hidden per-(class, tier, FC) number, not the wiki table.** K, G_w and G_l are measurements of it.
   - Hidden-base reading (DERIVED, approximate to ±12 %): per-unit clock = Tough(c_t)·m(τ_t) / (Off(c_d)·m(τ_d)) × [(1+pD)(1+pH)/((1+pA)(1+pL))] / 1.10^[counter], with one class-independent tier factor m(τ).
   - **v2: what is independent and what is circular.** Dividing a table product by a G cell only re-expresses that cell, so the per-cell "effective ratios" are not evidence on their own. What *is* independent:
     - **Infantry offense/toughness parity at T2–T6** (×1.49 / 1.45, 2.08 / 2.03, 2.72 / 2.65, 3.06 / 3.18, 3.86 / 3.74). G_w and G_l come from different ladders, and the parity is equivalent to the flat same-class mirrors (264–266 at T1–T6).
     - **One cross-class prediction:** m taken from the Infantry toughness column gives **G_l^Lancer(2) = 0.646 against the measured 0.654** (1.2 %; probe09 T4).

     Everything else is weaker. Marksman toughness is about 10 % off the Infantry m at T3 and T6; Lancer offense at T6 is −12 %. Class-independence of m is therefore a flagged gap-filler, not a law.
3. **What K = 12.5 / 22.4 / 73.2 implies.** The target's D·H is already in the formula, yet Inf→Lan and Inf→MM need ×1.79 and ×5.84 more turns per unit of displayed D·H than Inf→Inf.
   - The ±10 % passives cannot explain that. It means the displayed T1 table under-states Lancer and Marksman toughness relative to Infantry.
   - Effective T1 toughness is Inf 300.6 : Lan 98.7 : MM 73.2 (displayed D·H 24 : 4 : 1).
   - Effective T1 offense is Inf 1 : Lan 2.75 : MM 3.83 (displayed A·L 1 : 20 : 30).
   - The +10 % counter passive accounts for what the factorisation leaves over for the **Marksman dealer**. For the Lancer dealer this is unresolved (L5, v2).
   - Side observation: Off × Tough per class is 300.6 / 271.1 / 280.3, so the classes are balanced to ±5 % (with the L5 caveat).

**Probe08 (v2 status: weak support, not out-of-sample evidence).** The repo's own `stage6_validate` was patched in memory with the passive-corrected cells (Lan→Lan 179.67, MM→Lan 193.18):
- NanoMart_1v1_T1LanvT1Lan: −14.3 % → +2.7 % (in band);
- NanoMart_SetB Lancer mirror: −19.1 % → −3.0 % (in band);
- D6 factorised gate FAIL → PASS;
- W6 wrong winners 3 → 2.

The review is right that this is weak:
- the two NanoMart rows are **one cell measured twice in one regime** (Seo-yoon / Vulcanus);
- the third Lancer-mirror row (Gordon regime) wants about 126 (the stage5 corpus-derived Lan→Lan) and gets worse (+18.7 % → +42.3 %);
- the passive-corrected cells themselves depend on the contested Lancer cells.

So: **Lan→Lan is contested between two instruments by about 40 %; UNRESOLVED.**

**Already settled by the corpus:**
- L1;
- the cap (L16);
- the linear target count up to 18 (L13);
- √N with ≤ 5 dealers against one target (L12);
- C pooling for every clocked or panel-free count row (section 3, v2: supported, mechanism unknown);
- the damage-taken divisor to 0.40;
- the Health pile;
- the cadences;
- the counter passive on the Marksman-dealer cells (L5).

**The simplest tests that turn each (b)/(c) into a mechanism** (section 6):

| question | test |
|---|---|
| the Lancer factorisation and the factorised cells (L3, L4, L5) | T5a: a Lan→Inf cell against an **inert-Gatot** target + Lan→MM on a second instrument. T5b is dropped (no clean Lancer clock) |
| class-independent m(τ) (L7, L8, L10, L11) | T5a: Lancer-target rungs T3/T6 + Marksman-dealer rungs |
| m above T7 and the FC dimension (L6') | T8 |
| tanking and mop-up (L14, L15) | T6b: the N-Infantry ladder against a **hero-less** duo. C predicts deaths every t_solo/√2 *including the first*; if the first is still fast (33/78), the duo's kit causes it |
| Gatot shield (L17) | T2 first (the pooling rule against one target, four readings), then T3 restated |
| count law at army scale (L12) | T1' + T7 (exp1's accounts, unequal counts, roles swapped) |

---

## 3. Scale (rewritten in v2)

**Largest N.**
- Clocked, non-Gatot: **300** per side (NanoMart 300v200, Vulcanus clock).
- Clocked, deterministic, two-class armies: **3,000–20,000** (the v9 / v9b / v9c ladders, `wos_sim/data/pvp_ladder_v9*.json`).
  - Alpaca: T10 Infantry + T6 Marksmen 50/50, Bradley as the only hero.
  - Müller: T7 Infantry + T6 Marksmen 50/50.
  - No procs: three identical 6k-v-6k repeats.
  - Clock: Bradley S3, at ×4-turn resolution.
- Clocked against a Gatot target: **205** dealers.
- Deterministic, unclocked, with full panels: **20,000** (exp1, exp7).
- The router's count ceiling is 18 (`type1_router.py:82`).

**v1 left out** the v9 ladders and the clocked N-v-N mirrors (NanoMart SetC 2v2 T1 Infantry 318–320, SetC 2v2 T1 Lancer 36–38, 10v10 T6 Infantry 402–404). The review is right; with them the picture changes.

**What the counts mean** (unchanged).
- Counts are individual troops.
- Casualties are whole troops, split 35 / 65 injured / lightly injured (bookkeeping).
- **HP mode** (MEASURED): full strength until the pool is spent; deaths on whole turns; 1 dealer vs N targets kills them one at a time.

### The count rules against every count row

Candidates:
- **L**: P = N;
- **S** (literal √N): P = √N with the 1v1 normalisation;
- **C**: P = √(N_dealer-stack · min(N_A0, N_B0)), where N_X0 = side X's total troops at battle start.

| family | rows | L | S | C |
|---|---|---|---|---|
| 1 dealer vs N targets (FarSeer 1v18 ×3, A04, N01, AV01–03) | 8 | ✓ | ✓ | ✓ (min = 1) |
| N dealers vs 1 target, no Gatot (NanoMart 2v1, 3v1, 1v2, 1v3, 1v5; ENIF R03) | 6 | ✗ (2v1 → 132 against 186–188) | ✓ | ✓ (min = 1) |
| **clocked N-v-N mirrors** (probe10 A, discrete, t1 swept over the 1v1 band, edge 0–2 %) | 3 | ✗: 384–399, 44–48, 593–778 | ✗: 440–454, 50–55, 1249–1335 | **✓: 311–322 (obs 318–320), 36–39 (36–38), 395–422 (402–404)** |
| NanoMart N v 200, no heroes, survivors 149 / 4 / 109 / 178 | 4 | ✗ (no single r; 173 / 6 / 150 / 224) | ✓ rms 0.26 | ✓ (same survivor law) |
| NanoMart Vulcanus-clocked N v 200 (207 / 381 / 357 / 297 turns) | 4 | O(t1) | ✗ (> cap) | O(t1), within ±25 % before Vulcanus folds |
| **v9 ladders, survivor exponent** (8 unique points, strength constant K free; probe10 B) | 8 | ✗: E = 2, casualty log-RMSE **0.452** | E = 1.5: 0.062 | **best E = 1.42: 0.028** (E = 1.5: 0.062) |
| **v9 durations** (Bradley window [4p, 4p+3]; continuum race with K from the survivor fit, normalised at 10k v 10k = 16) | 9 | 3/9 | (∝ √N: refuted by the mirrors) | **8/9**. Miss: 3k attacker v 6k, 34.2 against [28, 31] |
| tanking ladder vs the duo (78 solo; deaths at 33 / +54 / +57) | 5 | (target rule) | — | **interval 78/√2 = 55.2** against 54 / 57; the first death at 33 is not explained |
| N dealers vs 1 **Gatot-led** target (knife-edges) | 10 | ✓ under the budget model | ✗ | ✗ under the budget model; **the budget model is the suspect** (L17) |
| equal-count army mirrors exp1 / exp2 / exp7 (full panels) | 3 | R = 0.9999 / 0.9998 / 1.0199 | — | needs **×0.936 in r** for all three (0.9357 / 0.9356 / 0.9359) |
| cross-class 10k pairs (full panels; probe03, probe07) | 6 | pair agreement 0.8 / 2.6 / 2.9 % | — | pair agreement 0.04 % (Inf→Lan); **X2 needs about ×0.74** against exp5; Lan→MM pair 6.6 % |

**Verdict (v2).**
- **L is refuted.** It misses all three clocked mirrors by 20–90 %, the v9 survivor exponent (2 against 1.42) and 6/9 v9 durations, plus the small-N rows and the NanoMart survivors. It survives only where a free strength constant absorbs everything (exp1/exp2) and under the Gatot budget model. **L is kept only as a diagnostic.**
- **S is refuted:** the mirrors, the NanoMart clocks, and the real lengths by 10³.
- **C is primary.**
  - **Supported:** it fits every clocked or panel-free count row except two (the v9c 3k-attacker duration +10 %; the tanking first death).
  - **Constructed:** it is my rule; the game text says nothing.
  - **Mechanism unknown:** why the per-stack rate scales with the smaller side's starting total is not understood.
  - The army definition is ASSUMED: N_X0 = all classes of side X at battle start (the v9 two-class ladders and the duo ladder were read with totals; T6 would test a three-class side).
- **Open residuals, not fitted:**
  - **strength-ratio residual at large panels.** Under C the Alpaca-attacking-Müller mirrors need r × 0.936, constant to 0.03 % across three battles, two panel sets and two contexts (encampment, garrison). X2 needs about ×0.74. Candidates:
    - an attacker / role term;
    - an Alpaca-account term (hidden research, FC base);
    - the panel exponent at large panel gaps.

    T1' and T7 separate these.
  - **the Gatot shield mechanism** (L17);
  - **the v9c 3k rung** and **the tanking first death**.

**Real battle lengths** (probe05: hero-free, proc-free, T12-free, buff-free; real compositions and final panels; m(τ) ratio = 1):

| battle | troops per side | observed turns | C | L (diagnostic) | S |
|---|---|---|---|---|---|
| RAW_01 | 1.72M / 1.48M | 28–29 | 53 | 84 | 65,500 |
| RAW_02 | 1.69M / 1.74M | 12–14 | 37 | 73 | 48,500 |
| RAW_03 | 1.50M / 1.82M | 18–20 | 38 | 68 | 46,500 |
| RAW_04 | 1.77M / 1.73M | 42–43 | 37 | 72 | 50,000 |
| RAW_05 | 1.77M / 1.68M | 45–47 | 32 | 65 | 42,500 |
| RAW_06 | 1.65M / 1.62M | 32–35 | 57 | 82 | 73,000 |
| RAW_07 | 1.51M / 1.59M | 40–43 | 47 | 85 | 58,000 |
| RAW_08 | 1.62M / 1.62M | 40–43 | 58 | 84 | 73,500 |
| T12_01 | 1.81M / 1.87M | 15–17 | 35 | 68 | 47,500 |
| T12_02 | 1.81M / 1.87M | 23–27 | 34 | 70 | 45,500 |
| T12_05 | 1.42M / 1.42M | 20–45 | 51 | 85 | 61,000 |
| T12_03 / T12_04 | 0.27M / 0.26M | no clock in repo | 39 / 47 | 66 / 62 | 18,500 / 21,500 |

Under C, hero-free real battles last 32–58 turns against 12–47 observed: within 0.7–3×. The gap is where hero damage skills, joiner damage-dealt / damage-taken rows, T12 and Crystal procs act. It must not be closed by a number.

Hero-free winners are 5/13 under C. That is not a prediction: heroes, joiners and the tier factors above T10 are omitted, and the panels of real armies sit far outside the measured panel range (+3,000–4,000 %, against ≤ +1,100 % in the lab), which is exactly where the ×0.936 / ×0.74 residual lives.

**What settles the rest:**
- **T1'** (exp1's accounts at 3:2 and 2:3) separates C × 0.936 (0.647 / 0.527) from L (0.763 / 0.727) and from C without the factor (0.619 / 0.563).
- **T7** (roles swapped) then separates a role term from an account term.
- **T2** fixes single-target pooling beyond N = 5 and the Gatot counter.
- **T3** then re-reads the shield.

---

## 4. One engine: the design

**Principle.** One code path, `lab_engine.simulate(battle, rng)`, runs a 1-troop lab row and a 1.8M-troop rally.
- A Type-1 row has no chance element, so one run equals every run and the result is reproduced exactly.
- A real battle adds proc rolls, so M runs give a distribution.
- The router becomes a provenance flag ("every cell used is MEASURED"), not a second engine.

### 4.1 State

Per side, per class stack (one stack per (class, tier, FC); a mixed-tier class is several stacks), the engine holds:
- `n`: whole troops alive;
- `hp_acc`: damage received toward the next death, in units of one troop's HP pool;
- effective stats = panel × piles (section 4.7);
- class attack-event counter and strike counter.

Per side, it also holds the hero state: shield pools, timed windows (refreshing), cadence counters, per-skill proc streams.

### 4.2 Turn loop (simultaneous, GAME_RULES §4)

```
for turn in 1..1500:
    fire cadence skills (first at turn N), roll chance procs per the MEASURED stream of
    each skill (per turn / per attack event / per own strike -- STAGE7A s4.2), refresh windows
    for each side X, for each live stack d of X (not paused):
        t  = target stack: X's enemy FRONT class (Inf -> Lan -> Mar), unless the event is
             redirected/added (Ambusher extra whole-stack attack on Marksmen; Cara S3; "the target")
        r  = P(n_d, context) / t_unit(d -> t)            # target-unit HP pools per turn
        r *= damage-dealt factor(d, event) * damage-taken factor(t)   # channels, 4.7
        queue r onto t's incoming (rates from several dealer stacks onto one target ADD)
        + hero damage-skill packets: skill% x (the same law damage of that dealer stack)
    apply shields (Gatot budget absorbs before HP), then for every target stack:
        hp_acc += incoming; deaths = min(n, floor(hp_acc)); hp_acc -= deaths; n -= deaths
        (overflow beyond the stack's last troop: see 4.5)
    remove casualties of BOTH sides together; battle ends when a side has n = 0
at turn 1500 with both sides alive: the attacker LOSES (MEASURED)
```

### 4.3 The per-unit clock t_unit(d → t), looked up in this order and always flagged

1. a MEASURED K cell with a MEASURED G_w / G_l cell, or a MEASURED pair cell (`stage6_tables.PAIR_CELLS`): exact;
2. otherwise a gap-filler, flagged, which makes the answer "unvalidated" (v2: these are no longer called DERIVED):
   - the factorisation for a missing K cell: Marksman-dealer cells with the passive; Lancer-dealer cells UNRESOLVED, so carry both factorised values (with and without the passive) as an interval (L5);
   - the hidden-base m(τ) for a missing G cell (section 2);
3. otherwise the stage-6 extrapolation, flagged "extrapolated", which also demotes the answer to "unvalidated".

Cells tied to a single solve battle carry their source: the T10 pair cell (H11), Lan→MM (ENIF3 R08), each Gatot budget (one knife-edge each). Lan→Inf 90.38 is used only inside the Gatot budget model, which is itself unvalidated under C.

The formula is the law's: K · D_t·H_t / (A_d·L_d) · G_w · G_l, with effective stats.
- `cm`, `pin`, `pc`, `so`, `qd`, `qh` and `q_def` do not exist.
- The counter enters once: through the K cell (measured counter cells already contain it) or through the passive in the factorised cell.

### 4.4 Pooling: P(N)

(Rewritten in v2.)

**Primary rule, C:** a dealer stack of n_d troops delivers P = √(n_d · C) unit-clocks of damage per turn onto its target, with C = min(N_A0, N_B0).
- N_X0 = the total troops of side X at battle start, all classes and tiers, the rally / garrison counted as one side (army definition ASSUMED; T6 tests a three-class side).
- C is fixed for the whole battle.
- C reproduces the measured special cases without a switch:
  - √N for several dealers against one target (C = 1);
  - the linear target count for one dealer against N (C = 1);
  - every clocked N-v-N mirror, the NanoMart N-v-200 rows, the v9 survivor exponent and 8/9 v9 durations, and the duo ladder's 55-turn interval (section 3).

Status:
- **Supported:** every clocked or panel-free count row but two.
- **Constructed:** not game text.
- **Mechanism unknown.**

**L (P = n_d) is a diagnostic only.** The scoreboard also runs it and prints the difference, so the refutation stays visible. It is never shown to the user.

**The Gatot budget model is not part of P.** Against Gatot-led targets the engine runs C plus the shield as a kit (4.7). Where the budget model would need linear pooling to reproduce a row (the knife-edges), the row is reported as **"Gatot shield: flat per-turn absorb, magnitude unmeasured"** (the abstain flag `gatot_shield_mechanism_unknown`; v2.8: the mechanism is MEASURED -- a flat per-turn absorb, Test E E02 / E03 2026-10-10, where the clock ratio equals the burst ratio with no shield on the dying side --, the magnitude and its pooling are not; v2.9: once per turn for the whole shielded class, whatever its troop count, MEASURED on 3A / 3B / 3C 2026-10-17, its size law still OPEN) until the Gatot shield ladder (c41b128) and T2 / T3 measure the magnitude. It is not forced: a pooling rule that changes with the target's hero would be a fit.

Rates from several dealer stacks onto one target add: ADOPTED (consistent with the v9 two-class ladders under C).

### 4.5 Deaths, targeting and absorption

**Deaths on whole turns.** The accumulator reproduces three measured rules by construction:
- ceil(t_unit) for 1v1;
- ceil(k·t_unit) for the k-th of N targets;
- ceil(t_unit/√N) for N dealers.

**Lab versus army engine.**

| question | lab (measured) | army engine now |
|---|---|---|
| order | front class takes all incoming, backline untouched until the front is gone (duo regime) | same order |
| overflow | backline mop-up at 4/3 turns per unit, latency MM 2 / Lan 3: cadence-limited, not HP-limited (one regime) | overflow cascades inside the turn, HP-limited (`:1804-1828`) |

In the rebuild:
- keep the order;
- treat overflow as ASSUMED HP-limited at army scale, and keep the measured cadence rule only in its regime (L15) until T6b shows whether it is the duo's kit;
- Ambusher stays an extra whole-stack attack (owner rule).

The real reports are consistent with the backline dying early (RAW_07: enemy Marksmen gone at about turn 24–25, Lancers at 40–43; STAGE7A §4.5). Distribution-check only.

### 4.6 HP mode instead of `fire_mode`

Output is computed from `n` (whole live troops) each turn. A troop with a partly filled `hp_acc` fires at full strength. This replaces "wounded keep fighting" (F3). At 10⁶ it is Lanchester-like; at 1 troop it is the lab's full-strength-until-death.

### 4.7 Hero skills and procs: the measured channels

| channel | rule | status |
|---|---|---|
| stat increases | one pile per (side, class, stat), at face value, multiplying the panel; widget + item in their own pile | MEASURED (Health, two captains); ADOPTED for A/D/L, joiners, copies, timed rows. v2.8: the widget a factor on the WHOLE stat, diluting nothing, MEASURED for Lethality too (C06 2026-10-10: every Lethality row × 1.05); hero Lethality rows their own pile, undiluted by the captain's pets (C05: Blanchette L5 ×1.25) MEASURED |
| stat cuts | one divisor 1/(1+Σ) | ADOPTED (Test E); v2.7: MEASURED for Hendrik S1's enemy-Defense cut (M02 2026-10-09, x1.20); every catalog row worded as an enemy stat cut is on this path (the wording sweep) |
| damage-taken cuts | one pooled divisor per (side, class, channel), per-turn schedule | MEASURED to x = 0.40 |
| damage-dealt cuts | own pooled divisor | ADOPTED |
| damage increases | v2.3 (lab_engine): damage dealt -- one added pile per (side, class, channel), (1 + Σ) / (1 + Σ cuts); damage taken -- product (each its own factor). v2.4: Dominic S1 / S3 and Hervor S3 ("increasing (their) damage dealt by", tagged Normal in the catalog) read on BOTH channels. v2.7 (the wording sweep): every "increasing ... damage dealt by" row in the pile on both channels -- Gordon S2 / Flint S1 (army packets) and Dominic S2's Lancer row (inert) re-read; Bradley S2 / Karol S2 ("Damage Dealt to Lancer / Infantry") in the per-target part of the pile, not an enemy damage-taken factor; every target damage-taken row on both channels (Dominic S2, Flora S3, Vulcanus S2 retagged) and, worded "the target", on the struck class (Ahmose S3, Xura S2, Ligeia S2) | damage dealt: MEASURED for copies of one joiner skill (R09 / R10) and across a captain's and a joiner's rows (v2.4: Aisling S1 + Jasser, G04 / G08 2026-10-09), ADOPTED across other heroes and T12; the Dominic / Hervor re-tag ADOPTED by wording; damage taken: its own factor beside the damage-dealt pile MEASURED for Gwen S1 (v2.4: G03 2026-10-09, the product; G02-G05 2026-10-08: permanent, whole stack, bursts), ADOPTED for the other rows; two damage-taken increases together: the product MEASURED for Gwen S1 × Mia S1 (v2.6: M06), ADOPTED for the others (Test C) |
| target curses (v2.6, §4.7.1) | a per-attack chance skill whose text curses the target (Mia S1) or raises the enemies' damage taken (Flora S1, v2.7): each attacking class rolls p on its attack event; a class that rolled curses the struck class for the rest of the turn and its hits on it -- normal, extra attack, bursts -- are × (1 + x), a damage-taken factor of its own; copies share one status (1 − (1 − p)^k) | the form MEASURED (M06 / M07: reaches the burst, multiplies Gwen), ADOPTED by wording for Flora S1 (v2.7; its shared status MEASURED, the G-series); own-class coverage and the stream ADOPTED; cross-class coverage OPEN (T9e), the engine's "not" ASSUMED; the face-value size ASSUMED (x1.15 against the measured x1.18, not fitted). **v2.9 (2026-10-17): the coverage is CROSS-CLASS** -- the struck class is cursed for the rest of the turn, the rolling class's hits and every later-attacking class's (`heroes.curse_covered`, `Options.curse_coverage`; the own-class reading a branch) -- SUPPORTED for Mia by 8A (B00024: x1.226 bursts, x1.242 clock against x1.225), own-class REJECTED, ADOPTED for Flora; T9e answered for Infantry before Marksmen; the attack order ASSUMED; the 9 October x1.18 fits neither, OPEN |
| next-attack riders (v2.7) | "X % extra damage to the next attack from any source" (Gwen S2), "damage taken for the target ... in the next attack" (Vulcanus S2): a target damage-taken factor of its own on the side's NEXT attack event after the firing one -- the next class in the attack order that turn, else the first class next turn -- its normal hit and the bursts on its event, both channels; never the firing skill's own packet (was the army engine's `_instant_target_dt` reading) | ADOPTED by wording (the factor path MEASURED for Gwen S1 / Mia S1); the event order ASSUMED; Vulcanus only through the channels (frozen kit) |
| normal-attack damage (v2.7) | "increasing normal attack damage by X %": the NORMAL channel of the damage-dealt pile, never a burst | MEASURED Reina S1 (G04); ADOPTED Cara S2 (rebuilt from its Attack proxy) |
| extra-damage pile (v2.4, §4.7.1) | rows worded "X % extra damage every N turns / attacks": those credited to the normal attack (Aisling S2) add into P per (side, class, turn); the normal attack × (1 + P), its own factor beside the damage-dealt pile; a Kills-row member (Aisling S3) is credited e × (1 + P). v2.7: the same form with "additional" / "more" / "for each attack" -- Fred S3, Xura S2 (Kills-row bursts), Rufus S2, Sonya S2 (credited members rebuilt from their Attack proxies). v2.8: Sonya S1 ("increasing Damage by X %", a member v2.4-v2.7) left for the pet-fed pile (next row) | Aisling S2 lifting S3 MEASURED (two instruments); the lift as its own factor MEASURED on the burst, ADOPTED on the normal attack; other members ADOPTED by wording |
| pet-fed pile (v2.8) | "increasing Damage by X %" (Sonya S1, `heroes.PET_FED_DAMAGE_ROWS`): the rows add into a per-(side, class) pile holding ONE component p of the side's pet Lethality bonus; the class's damage × (1 + p + Σ) / (1 + p) -- normal hits, extra attacks, and every packet of the class through the credit rule; p a declared input per side and class (`SideSpec.pet_component`), unknown → p = 0 (the face value, an upper bound), flagged unvalidated; a captain's and a joiner's rows in one pile | SUPPORTED (one p per day fits every Sonya clock: 0.075 on 10-09, ~0.60 on 10-10); captain = joiner MEASURED (C06 = C01); the pile's identity in the pet bonus OPEN (v2.9: REOPENED -- p is "the pile's base on that day", not shown to be a pet number: the 10 -> 17 October step of the same +53 points followed the panel; the flag reads "pile base unknown"); on the bursts ASSUMED (the observed burst lags the clock ~4 %, OPEN, not fitted); on extra attacks / Volley / Ambusher ASSUMED |
| extra attacks (v2.4, §4.7.1; v2.5; v2.7) | Wayne S1: X % of each firing class's normal event every 4 turns (first at 4) -- law rate × damage-dealt pile × damage-taken factors × (1 + P), P the extra-damage pile's kill-dash members active that turn (v2.5; v2.4: not the pile) -- credited to the normal attack, no Kills-row burst; not an attack for the counters; copies add. v2.7: Reina S3 ("25 % chance of performing an extra attack, dealing 120-200 %") the same, on its roll per Lancer attack event (was a Skills-channel packet) | levels 3 and 4 MEASURED (G07 / G08, M09), carrying the kill-dash pile MEASURED (M09 + G07, v2.5); other levels by the text (ADOPTED); counters MEASURED for King's Bestowal, ADOPTED for the channels' counters; no shield / troop-proc interaction, no re-roll of a per-attack chance skill, copies additive (M08 1.75 × one copy) ASSUMED; v2.9: copies CONTRADICTED twice (M08 1.75, 8C 1.725 × one copy), the additive rule kept, never fitted |
| negation (≤ −100 %, e.g. Reina's dodge) | ×0 | structural (row meaning) |
| shields | Gatot: the budget B **only for the copy and state it was solved from** (Mueller / FarSeer / Alpaca aura'd; inert = 0, MEASURED D4). The **S-curve is a FITTED branch, off by default.** Any other copy or level → "shield unmeasured", abstain on the winner. Other shields: the text's absorb, with the damage-to-HP conversion **unmeasured** (flag). v2.8: the Gatot shield's mechanism is a FLAT per-turn absorb (Test E, E02 / E03: no shield on the dying side → clock ratio = burst ratio = ×1.2029; the ~1.5 % clock excess of the earlier rungs and M05's clock / burst 1.091 are the attacker's Gatot L2 shield); its magnitude is unmeasured, so the engine applies none and keeps the abstain (`gatot_shield_mechanism_unknown`: "flat per-turn absorb, magnitude unmeasured") | one-battle solves (v2 label); the flat-absorb mechanism MEASURED (v2.8), its magnitude law OPEN (the Gatot shield ladder, c41b128); v2.9: once per turn for the whole class, independent of the troop count, MEASURED (3A / 3B / 3C); the text's "Attack × 12 %" does not convert into the law's units, so the size law stays OPEN and the abstain stays |
| cadence / timing | first fire per skill as measured (Vulcanus S3 at 3; Ahmose S1 at **4**, counter floor((t+1)/5)); windows refresh; copies of a timed skill share one status | MEASURED per skill; other skills' first fire at N is ADOPTED |
| class-tied skills (v2.8) | a non-passive skill whose trigger needs troops of a class -- its own damage packet dealt by that class ("her Lancers deal X % damage every 5 turns") or a counter of that class's attacks / strikes ("every 2 attacks, Lancers ...") -- does not trigger and is not counted when its side deployed none of that class at the start of the battle (`heroes.tied_classes`, `Channels.untied` / `_triggers`; the army engine's fallback to the captain's class slot is not taken). A turn-cadenced or chance BUFF without a packet of its own is not tied, even when its row names one class; passive rows never trigger | MEASURED: Sonya S2 / S3 (C06, 0 and 0), Gordon S1 (0 in seven reports with no Lancers); the not-tied side MEASURED: Gordon S2 fires with no Lancers in 15 reports; ADOPTED by analogy for every other tied skill; a class wiped mid-battle OPEN (the engine keeps its reading) |
| damage skills | skill % × that stack's law damage for the event (`K_skill` gone), × (1 + P) for an extra-damage burst (v2.4); a +damage row the catalog puts on the NORMAL channel is an increase on the class's normal attack on its turns, not a packet (v2.3) -- in the extra-damage pile when its text is an extra-damage row (Aisling S2, v2.4), else in the damage-dealt pile (Ligeia S3) | v2.3: own-event bursts MEASURED on the dealer side (L01-L12, Aisling S3), target side ADOPTED (T4d); other packets: T4. Aisling S2 credited to the normal attack MEASURED (the kill dash + the lift, v2.4); Ligeia S3's NORMAL-channel reading ASSUMED |
| "the target" debuffs | apply to the struck units only, scaled by the striking count (owner rule 2026-07-25) | owner rule |
| roles | captain: 3 skills + widget (garrison captain up to 3 widgets); joiner: skill 1, cap 4 | game rules |
| levels | `hero_levels` ladders; unknown level declines in the lab domain; army default L5, flagged | — |
| troop skills | text receivers (M2, M3); counter once (M1); Crystal / Volley / Ambusher procs per the measured streams. **Never re-apply a passive already inside the measured cell being used** (v2, the ×1.21 lesson). Each cell carries the troop-skill set of its source rows (e.g. the three counter K cells contain the T1 class passive), and the engine adds only skills absent from that set | game text |
| T12 | the same pooled channels (M7, A9) | — |

#### 4.7.1 The extra-damage pile and extra attacks (v2.4, 2026-10-09; lab_engine only)

Source: the 1,033-turn instrument (`wos_sim/data/experiments/Gwen_Joiners_2026-10-09/`, G01-G08, `GAME_RULES.md` §6v; Type 2 by the defender's Crystal Shield, but the defender takes no damage, so clock and burst are deterministic) and the L01 decomposition of the Lethality instrument. Code: `lab_engine.heroes` (`EXTRA_DAMAGE_ROWS`, `MEASURED_LIFTS`, `EXTRA_ATTACK_SKILLS`, `RETAGGED_BOTH`, `DT_INCREASE_MEASURED`, `LabMods.extra_inc`, `Channels.pile / lift / extra_attack / event_weight`), `lab_engine.engine` (`_channel_inc`, `_channel_packets`, `_redirects`, `_troop_inc`). Tests: `test_lab_engine_extra_damage.py`. The army engine is unchanged.

For a class c of one side on turn t, with base = the class's law damage (A × L over D × H in the clock, the fold plan, the damage-taken schedule), DD = the damage-dealt pile (1 + Σ) / (1 + Σ cuts), DT = the damage-taken factors (each "takes more" its own factor), P = the sum of the active extra-damage members credited to the normal attack:

- normal attack: base × DD_normal × DT × (1 + P) -- Aisling S2's +30 % on its turns adds into P (MEASURED, its burst lift read on two instruments; Sonya's +20 % sat in P from v2.4 to v2.7 -- v2.8: it is the PET-FED factor (1 + p + x) / (1 + p) on the class's whole event and its bursts, `heroes.PET_FED_DAMAGE_ROWS`, a factor of its own beside the ones here); P multiplies DD (MEASURED on the burst: Jasser reads x1.2404 on the S2-lifted S3 burst, x1.187 if S2 sat in DD; ADOPTED on the normal attack, which the clock cannot separate inside the shield's 1.5 %);
- an extra-damage burst e (a member with its own Kills row, Aisling S3): credited base × DD_skills × DT × e × (1 + P) -- "the other extra rows active that turn" (a packet never adds into P; two bursts on one turn do not lift each other, ASSUMED: no battle has two);
- an extra attack (Wayne S1) on its turns: base × DD_normal × DT × X × (1 + P), X = 20 / 40 / 60 / 80 / 100 % by level -- v2.5 (2026-10-10): it carries the KILL-DASH members of the extra-damage pile active that turn (Aisling S2 on the burst turns it lands on, every third Wayne turn; v2.8: a Sonya row's pet-fed factor rides on it on every turn, ASSUMED), never a Kills-row burst of its own (S3's credit does not move). MEASURED on two battles: M09 (More_Joiner_Tests, Wayne L4 alone) clock x1.1928, burst x0.995 → 0.216 of a normal Marksman event per turn, against 0.8 / 4 = 0.200 for a plain normal attack and 0.8 / 4 × (1 + 0.30 / 3) = 0.220 when it carries S2; G07 (Wayne L3) 0.161 against 0.150 / 0.165 (G07 clock x1.144 and bursts x0.988 observed, G08 x1.451 beside Jasser; M10 beside Rufus L5 x1.5103 / burst x1.2415: the Attack buff rides on it). The packet is (1 + P)(1 + X) of the normal event (v2.4: (1 + P) + X); the engine's shield-free clock now gives M09 x1.176 (was x1.161), G07 / G08 x1.133 / x1.404 (were x1.121 / x1.388). Credited to the normal attack, no troop proc or shield interaction of its own (ASSUMED), not an attack for the counters (King's Bestowal's count unchanged in G07 / G08 and M07-M10: MEASURED there, ADOPTED for the channels' counters);
- open with v2.5 (labels, no arithmetic): **Wayne copies** ADD in the engine (each copy launches its extra attack), ASSUMED -- M08 (two L4 copies) measured 1.75 × one copy's extra (clock x1.3372; additive 2.00, one shared status 1.00); the 1.75 is not fitted, the mechanism is open (deciding test: three copies). **Mia S1** (L3, 50 % chance per attack, target damage taken +30 %): measured x1.18 on the burst (M07 x1.181 beside Wayne, who leaves the burst alone; M06 x1.419 = Gwen's x1.20 × 1.18 -- Gwen and Mia MULTIPLY, one pile x1.35 rejected) and ~x1.19 on the clock, above the face EV x1.15. **v2.6: read by its text as a TARGET CURSE** (`heroes.TARGET_CURSES`; v2.5 kept the army engine's per-attack guardrail, x1.000 on every burst): each attacking class rolls p = 0.5 on its attack event, once per turn (ADOPTED, the per-attack-event stream); a class that rolled curses the struck class for the rest of the turn and ITS hits on it that turn -- the normal attack, the extra attack, its bursts (the Kills-row credit) -- are × (1 + x), a damage-taken factor of its own beside DD × DT × (1 + P) (the form MEASURED on M06 / M07; the own-class coverage ADOPTED); copies share one status, a class cursed with chance 1 − (1 − p)^k (ADOPTED); the size at face value, EV x1.15 at L3 (ASSUMED, `heroes.CHANCE_FACE_VALUE_OPEN`; the 1.18 is not fitted). **Cross-class coverage is OPEN** -- whether an earlier-attacking class's curse also covers a later class's hits that turn (on the Mr Garvey instrument the three Infantry attack before the ten Marksmen: x1.225 instead of x1.15; the measured x1.18 sits between); the engine applies the own-class reading (ASSUMED); test **T9e**: Mia alone on the 1,027-turn instrument with and without the three defender Infantry. Over 40 CRN seeds the engine gives M07's burst x1.151 (5-95 % [1.138, 1.165]) and M06's x1.381 ([1.351, 1.398]); both observations sit above the band. The extra attack carries the class's roll of the turn and does not re-roll it, ASSUMED: M07's clock x1.4756 sits 2-3 % above Wayne × Mia independent (x1.4255-x1.4383); **v2.9 (2026-10-17):** test 8A (Mia L3 alone, no attacker Gatot) answered T9e for Infantry before Marksmen -- cross-class coverage SUPPORTED and the engine's default (x1.225 on the Marksmen; the own-class x1.15 rejected, a branch); Wayne copies contradicted again (8C: 1.725 × one copy); see the v2.9 change log;
- the turn's total for c = the normal attack + every burst credit + the extra attacks: the credits sum to the damage. On an Aisling S2 + S3 turn (L4) that is (1 + 0.30)(1 + 0.32) = 1.716 normal events; `joiners_0909_fit.py`'s clock model sums S3 into the event instead (1 + 0.30 + 0.32 = 1.62) and credits S3 e × (1 + P) out of it. The burst credit is the same under both, and the L01 decomposition that gives "24 % × 1.30 exactly" (normal credit = 23 + 7 × 0.30 normal turns) is this reading's arithmetic; under the additive total S2's +30 % would not be fully credited to the normal attack. The two differ by 2.6 % in the baseline burst-turn total, below the shield's open structural term: NOT decided by these battles (printed, never fitted).

Members by wording (ADOPTED, each a Kills-row burst lifted only by a credited member on its class -- Aisling S2, Rufus S2, Sonya S2 -- when one shares it; v2.8: a Sonya S1 joiner no longer lifts through the pile, her pet-fed factor multiplies every packet of the class instead): Gordon S1, Gwen S2 / S3, Ligeia S2, Ursar S3, Blanchette S2, Vulcanus S2 (frozen kit); v2.7 (the wording sweep: "additional" / "more" for "extra", "for each attack" for "every N"): Fred S3 and Xura S2 (Kills-row bursts), Rufus S2 and Sonya S2 (credited to the normal attack, rebuilt from the catalog's Attack proxies, `heroes.PROXY_REENCODED`). Not members: the target-class bonuses Blanchette S3 / Cara S3 / Wayne S2, Ligeia S3 and Magnus S3 (class "damage" wordings), Cara S2 / Reina S1 (normal attack only), the chance bursts (Viveca S2, Nora S2) and Flora S2's passive "joint attacks". A catalog sweep fails on a new text of either member form.

### 4.8 Procs

CRN-seeded, rolled per the measured stream of each skill (STAGE7A §4.2: Lloyd S3 and Gisela per turn; Gregory and Rufus S3 per attack event; Ambusher 0.20 per own-Lancer strike). Copies of a chance skill roll independently but share one status (MEASURED, Flora). A Type-1 battle has none, so it is deterministic.

### 4.9 Displayed win%

(v2, after review M6.) The fraction of runs won measures **proc noise only**; it says nothing about whether the law is right. So:

- **Validated** (every cell and every rule used is MEASURED, the provenance is complete): show win% = runs won / M (M = 1000, seed-fixed); mutual wipes separately; median and 5–95 % range of turns and survivors. A deterministic battle reads 100 % / 0 % labelled "deterministic".
- **Unvalidated** (anything else: a gap-filled or extrapolated cell, C at an army scale it has not been checked at, the open ×0.936 / ×0.74 residual, an ADOPTED channel, a level-5 assumption, an unmeasured shield):
  - show **no percentage**;
  - show the simulated outcome (winner, turns, survivors) under the heading "unvalidated", with the list of the unmeasured items;
  - where an open residual applies (T1′ / T7), add the provenance item "strength-ratio residual open". No numeric band is derived from any residual (v2.1).

  Every real army battle is in this class today.
- No sigmoid, band, damp, strength index, coin-flip gap or model-error number anywhere: D1–D11 are deleted.

This conflicts with **CLAUDE.md rule 4** ("do not fix coin_flip labels"), so it needs Martin's explicit decision (stage R5).

### 4.10 The router

`type1_router` becomes `provenance == all measured`: the engine itself reports which cells and rules it used and their status. Its abstain guards stay as provenance rules, since they encode exactly where a clock is unsupported:
- `loser_clock_unsupported`;
- `winner_offense_not_in_clock`;
- `gatot_kit_unmeasured_inf_dealer`.

The router's `COIN_FLIP_GAP` 0.10 and `LAW_MODEL_ERROR` 0.03 (D10, D11) go. A small clock gap is not a coin flip in a deterministic game: it means the cells' instrument spread may exceed the margin. That is reported as provenance ("law error may exceed the margin"), not as p = 0.5. Today it hides 11 wrong law winners among 16 rows.

### 4.11 Where the lab data do not decide

| item | what the lab gives | derivation, or the simplest test |
|---|---|---|
| dealer pooling | C supported on every clocked or panel-free count row but two; mechanism unknown; checked only up to 20,000 per side | T1' (army scale, exp1's accounts), T2 (single target, N to 16) |
| Gatot shield | one-battle budgets per copy, read under linear pooling, which C contradicts. v2.8: the MECHANISM is a flat per-turn absorb (MEASURED, Test E E02 / E03 2026-10-10: with no shield on the dying side the clock ratio equals the burst ratio, ×1.2029; M05's clock / burst 1.091 is the shield's share); the MAGNITUDE (and how it pools) is unmeasured -- the engine applies no absorb and abstains where it decides ("flat per-turn absorb, magnitude unmeasured", flag `gatot_shield_mechanism_unknown`) | the pre-registered Gatot shield ladder (c41b128) for the magnitude; T2 first (pooling against one target, four readings). Then T3 restated under C: per-troop shields keep the knife-edge at 21/22; **pooled shields move it to (84, 88]** (√N against 2B); under the diagnostic L, (42, 44]. The Gatot S2 text (shield = Attack × x % per attacking troop, 1 turn) is the derivation lead |
| rally / garrison role, or an account term | under C: no role term in NanoMart (r = 0.997), but ×0.936 in r for all three Alpaca-attacking-Müller mirrors (encampment and garrison alike) | T1' then T7 (roles swapped): role term → Müller wins as attacker with 0.034 survivors; account term → Alpaca wins as defender with 0.242; neither → Alpaca wins with 0.151 (probe10 D) |
| multi-class targeting and overflow at scale | absorption order (one regime); mop-up cadence (one regime); the v9 two-class ladders (attacker Marksmen untouched behind their Infantry, consistent with front-only absorption) | T6b (hero-less duo ladder) now. T6 (3-class army) is deferred: under-determined until the pooling and the residual are settled |
| Lancer / Marksman dealers' tier factors | G_w^Lan T1/T3/T6 (wide bands); G_w^MM bounded | the hidden-base m(τ) predicts G_w^Lan(6) ≈ 1.45 and G_w^MM(6) ≈ 1.16, both inside the measured bands: T5a |
| tiers T8–T12 and FC | one T10 FC2 pair cell; cube-root extrapolation 20 % high | T8 |
| procs at scale | streams measured from real reports; magnitudes from text | distribution-only (no lab test can make them Type 1); Crystal Shield's damage-to-HP scale needs the law's damage unit (with T4) |
| a per-attack chance curse's coverage and size (v2.6: Mia S1) | M06 / M07: the curse reaches the burst and multiplies Gwen (the form, MEASURED); its size x1.18 at L3 against the own-class face value x1.15 (the engine: own-class coverage ADOPTED, cross-class OPEN / ASSUMED not, the size ASSUMED at face value; one battle's 5-95 % band ±0.013 on the burst ratio, so one rung separates 1.15 from 1.225) | **T9e**: Mia L3 alone on the 1,027-turn instrument, (i) with the three defender Infantry, (ii) without them (each against its own no-joiner baseline). Own-class: x1.15 in both; cross-class: x1.225 in (i), x1.15 in (ii); curse persistence or a larger size: above x1.15 in both |
| damage-skill magnitude | v2.3: **MEASURED for own-event bursts, dealer side** (L01-L12: Aisling S3's Kills row is X % of the event's law damage and moves with the dealer's Attack, Lethality and damage dealt, exponent 1; `K_skill` was the stand-in). The target side (Defense × Health divides the burst like the hit) is ADOPTED. v2.4: the burst is lifted by the class's extra-damage pile, × (1 + P) (S2 MEASURED, §4.7.1); Wayne's extra attack is X % of the normal event (level 3 MEASURED); v2.5: × (1 + P), the kill-dash pile active that turn (levels 3 and 4 MEASURED, M09 + G07), copies additive ASSUMED (M08). v2.8: Sonya S1 left the pile (the pet-fed factor, on the burst through the credit rule ASSUMED; her credited burst lags her clock ~4 %, OPEN) | **T4d** for the target side; **T4** (narrowed) for flat-amount packets and texts that are not a percentage of the dealer's own attack, with an N > 1 rung (does the packet pool like the attack?); **T9a-T9d** for the extra-damage pile and the clock's structural excess (v2.8: T9a, T9b and T9d fought -- §6); Sonya's burst lag: which component of the pet bonus her pile is (the pet upgrade's own Marksman Lethality contribution would identify it) |
| X2's ×0.74 | X2 (Alpaca Infantry vs minimart's near-naked Marksmen) against exp5 (Alpaca vs Müller); the panel gap is extreme | no test proposed until T1' / T7 say whether the residual follows panels, role or account |
| exp7's deployed class | inferred: the formation glyph was not legible | T0: one screenshot check |

---

## 5. Build plan (revised in v2)

These are one-commit stages. Every stage runs the new blocking gate: `py -m wos_sim.backtest` replays every Type-1 corpus row through `api.predict`, with a ratchet so that a row that reproduced may not stop reproducing. The 13 real battles are report-only, with an IMPOSSIBLE flag: the observed winner occurs in 0 of M runs.

**Ratchet rules added in v2 (review M5):**
1. **Solve sources are not evidence.** Every row a constant was solved from is tagged in the gate and excluded from the ratchet's protected set. A later change that replaces the fit with a mechanism may move such a row without being blocked. Tagged rows:
   - H11 (the T10 pair cell);
   - ENIF3 R08 (Lan→MM);
   - ENIF1b R02 (MM→Inf);
   - the knife-edge rows that solved each Gatot budget (M_MM_22, F_MM_33, 205v1);
   - the two S-curve points;
   - the T7 discriminator;
   - the measured-rung rows of each G column when used as cell sources.
2. **No double counting.** A troop passive is never added on top of a cell whose source rows already carried it (the ×1.21 lesson): the counter K cells contain the T1 class passive, and any cell measured at T7+ or with FC carries its tier-unlocked passives.

| stage | what changes | lab rows expected | 13 real battles (report only) |
|---|---|---|---|
| **R0** | `wos_sim/lab_engine/` library: state, turn loop, HP accumulators, C pooling (L diagnostic only), the 4.3 lookup chain over the frozen tables, cap 1500 / attacker loses. Gatot: per-copy budgets only; **S-curve FITTED and off by default**. Offline scoreboard with the gate's profile builder. Not wired | **acceptance = the lab gate's REPRODUCED definition** (not `stage6_validate`'s ≤ 3 % / band tolerances) over **its 39 baseline rows plus the kit-free rows**. Every miss is listed, never tuned. The scoreboard also prints L next to C for the count rows (diagnostic) | unchanged |
| **R1** | `api.predict` uses `lab_engine` for every input the router classifies; the router stays only as the domain classifier with its abstain guards. D10 / D11 are replaced by provenance | the rows the facade reproduces today are reproduced identically; rows the 10 % coin-flip band hid become "law error may exceed the margin" (no p) | unchanged |
| **R2** | hero kits as channels (Vulcanus, Seo-yoon, Eleonora, Patrick, Ahmose with first trigger at 4, Norah; Gatot per-copy budgets) + `hero_levels` | no new winner promised. The AV01–03 / H01–H09 clocks move into engine output; winners stay abstained until T2 / T3 | unchanged |
| **R3** | multi-class sides under C (front absorption; the duo's mop-up cadence only in its regime) | up to the composition-regime rows; the tanking ladder's intervals are predicted by C (55.2 against 54 / 57), but its first death (33) is a listed miss, not a fitted factor | unchanged |
| **R4** | troop skills fixed (M1–M4) and T12 in pooled form (M7, A9), with ratchet rule 2 enforced in code (cell troop-skill sets) | none move | unchanged |
| **R4b** (new, review B2) | **ingestion, no engine change.** Through the ingestion skill + `build_corpus`:<br>• full-panel army rows exp1, exp2 (fix the empty-class parse), exp7 (class flagged until T0), exp3a, exp4, exp4b, exp4c, exp5, X1, X2;<br>• **v9 / v9b / v9c as relative-only rows**: a strength constant free per ladder, solved from one declared source rung (10k v 10k, tagged non-evidence); the other casualty counts and the Bradley windows are the evidence;<br>• exp3b reclassified as the Type-2 twin of exp6b; exp6a / exp6b kept as a Type-2 distribution pair.<br>`legacy_unverified` is retired as a verdict: it is a format tag (exp1/exp2 panels were captured 2026-07-09 and the screenshots re-verified 2026-07-25) | the gate grows; nothing that reproduced before stops | unchanged |
| **R5** (**owner decision**: CLAUDE.md rule 4) | **army switch**: every non-router battle goes to `lab_engine`; F1–F12 leave the production path; display per 4.9 (no probability unless validated); D1–D11 deleted | **acceptance against the R4b rows:**<br>(a) v9 relative rows (v2.1): one strength constant for all three ladders, solved from the 10k v 10k rung (non-evidence). Every other rung's casualties and Bradley window are reported under C and under the L diagnostic. Acceptance is comparative: C must be closer than L on every rung. Misses are listed NOT REPRODUCED. The v9 rows stay "unvalidated" until T8 (they rest on the T10 offense extrapolation and Bradley S3's window average);<br>(b) (v2.1) exp1, exp2, exp7, exp3a, exp4, exp4b, exp4c, exp5, X1, X2: the engine takes the strength ratio from the captured panels only. No residual factor exists in the engine, the display or the gate. Each row is scored by the lab gate's REPRODUCED definition. A row that does not reproduce is listed NOT REPRODUCED, with the factor it would need printed for information only. That number is never read by any code and never ratcheted. A row enters the ratchet only once it reproduces with no factor.<br>(c) every lab row: ratchet | everything moves. Hero-free floor under C 32–58 turns against 12–47 observed. All 13 are "unvalidated", with no win%; report the outcome, turns against the clock, and IMPOSSIBLE flags. Never tuned |
| **R6** | lab results swapped in, one commit each:<br>• T1' / T7 → residual explained or bounded;<br>• T2 → single-target pooling and the Gatot counter;<br>• T3 → shield;<br>• T4 → skill packets;<br>• T5a → Lancer cells / m(τ);<br>• T6b → tanking;<br>• T8 → tiers / FC.<br>Each test's rows enter the corpus first (R4b procedure) | keep or grow the reproducing set; solve rows tagged | report movement |
| **R7** | delete the router (engine ⊇ router), the legacy modes, `winprob*`, the `engine_meta` bands, and the `pvp_engine` / `farm_engine` production imports | ratchet | unchanged |

R0–R4 touch only lab-shaped inputs. R4b only adds rows. R5 touches only army battles, so lab rows never get worse at any stage.

---

## 6. The owner's lab-test list (v2: the review's priority adopted)

All predictions are frozen and recomputed by me: `probe10_v2_checks.py` (D, E, F, F2, T4 / T6b), `probe09_test_predictions.py` (T5a, T8).

| # | setup | decides | frozen predictions |
|---|---|---|---|
| **T0** | screenshot re-check of NanoMart_100/200/250/300_NoHero, **capturing both nanomart and minimart Lethality / Health panels** (never captured), and exp7's formation glyph (class inferred) | that the p = ½ survivor rows and exp7 are recorded right | — |
| **T1'** | **exp1's accounts** (Alpaca attacking Müller), Lv1 Infantry, hero-free encampment, all panels captured:<br>1. 2,000 v 2,000 (re-reads the current panel ratio; exp2 repeated);<br>2. 3,000 v 2,000;<br>3. 2,000 v 3,000. | army-scale pooling and the ×0.936 residual in one pair | with exp1's panels (S = 0.9416):<br>• 2k v 2k: attacker keeps 0.242 under L and under C×0.936 (both reproduce exp1); C without the factor 0.151;<br>• **3k v 2k: L 0.763 (2,288) / C×0.936 0.647 (1,941) / C 0.619 (1,858)**;<br>• **2k v 3k: defender keeps L 0.727 (2,180) / C×0.936 0.527 (1,580) / C 0.563 (1,688)**.<br>If the panels have moved since July, recompute with the same formulas from rung 1 (probe10 D) |
| **T7** | after T1': roles swapped, fought as **Müller 1,800 attacking Alpaca 2,000** (v2.1: 2k v 2k is a knife-edge for the role reading) | role term vs Alpaca-account term | under C, Alpaca (defender) wins under all three readings and keeps **0.394 (789) with an account term / 0.337 (675) with no term / 0.271 (541) with a role term**; about 0.01 of drift per 1 % in r (review rv05) |
| **T2** | N ordinary T6 Infantry, **Gatot-led, as the attacking dealers**, against ONE hero-less T1 Infantry (+155 % A, +145 % D), N = 1, 2, 4, 8, 16. Read the Gatot S2 trigger count | single-target pooling beyond N = 5; whether the S2 counter ticks per turn or per troop | S2 count, readings sqrt-per-turn / sqrt-per-troop / linear-per-turn / linear-per-troop:<br>N = 1: 64 / 64 / 64 / 64<br>N = 2: 46 / 92 / 32 / 64<br>N = 4: 32 / 128 / 16 / 64<br>N = 8: 23 / 184 / 8 / 64<br>N = 16: 16 / 256 / 4 / 64.<br>All four readings are distinct for N ≥ 2. Use ratios t(N)/t(1), which are immune to the G_w(6) instrument tension (N = 1 may read about 75) |
| **T5a** | (i) Gatot-led T6 Infantry (AV01 panel) against ONE naked Lancer T3, then T6; (ii) naked Marksman T3 / T6 dealers against a Gordon-led T1 Infantry; (iii) **new: a T1 Lancer against an inert-Gatot Infantry target** (the D4 state) for a clean Lan→Inf cell | the Lancer target column / m(τ); the Marksman dealer column; **the Lancer factorisation (M2)** | (i) T3: 16 turns (hidden-base m) vs 29 (fallback); T6: 29 vs 82. (ii) G_w^MM(6) about 1.16 vs 1.0. (iii) candidate K(Lan→Inf) values:<br>• factorised from Lan→MM 488.7: 83.7 (no passive) / 92.0 (passive);<br>• from Lan→MM 516.3: 88.4 / 97.2;<br>• budget gate: 90.4;<br>• T3 edge: 111.3 (probe10 T5a-iii).<br>With about ±3 % instrument spread, one clean cell separates 111.3 from the rest and the passive / no-passive extremes. Telling 88–92 apart needs a second rung. Turns = K × D·H/(A·L) of the actual panels |
| **T4** (narrowed in v2.3) | one damage-skill hero whose packet is a **flat amount**, or whose text is not a percentage of the dealer's own attack (e.g. Hendrik S3's separate attack, Wayne S1's extra attack -- v2.4 / v2.5: its level-3 and level-4 size on ten Marksman dealers is MEASURED, its pooling is not; copies: three Wayne copies on the M-series instrument decide additive (3.0 × one copy) against M08's 1.75), on T1 Infantry dealers with a Gatot clock, against a fixed naked target, at **N = 1 and N = 4** dealers, each with and without the hero. (Own-event bursts on the dealer side are answered by L01-L12.) | the magnitude of those packets and whether a packet pools like the attack | packet = X % × the stack's law damage on fire turns (K_skill = 0.15 would give 0.15 × that). Pooled like the attack → the skill's share of the damage is the same at N = 1 and 4; a per-hero packet → its share halves at N = 4 |
| **T4d** (v2.3) | the L01-L12 instrument (attacker 2,000 T1 Infantry + Gatot 1/1; defender 4 T7 Infantry + 100 FC1 T6 Marksmen, Gatot 3/3/3 + Aisling 1/1/3, no joiners), fought again with the ATTACKER's Infantry Defense changed (one step up, e.g. a Defense buff or gear, the panel captured); read the Gatot S2 clock and the Aisling S3 Kills row | whether the TARGET's Defense divides a burst as it divides the normal hit | product law: the clock and the S3 Kills per full firing move by the same factor, 1 / (the Defense ratio). A burst that ignores the target's Defense keeps its Kills per firing while the clock lengthens |
| **T9a** (v2.4) | the 1,033-turn instrument (Gwen_Joiners_2026-10-09 G01 set-up, three defender Infantry), **Sonya L5 alone** | Sonya's pile, apart from Hendrik (G06) and Jasser (G05, flagged) | S3 burst per firing: x(1.30 + 0.20) / 1.30 = 1.154 (the engine: Aisling S1 in the damage-dealt pile) or x(1.34 + 0.20) / 1.34 = 1.149 (S1 in the extra pile); all-damage 1.20; normal-only 1.00. **v2.8: FOUGHT** (M01 2026-10-09 at L4; C01 / C03 2026-10-10, on Test E's Gatot-free set-up): none of these -- clock 1.122 (L5) / 1.102 (L4), burst 1.084 / 1.088, and 1.186 / 1.149 on the clock the day before: the PET-FED pile (change log v2.8) |
| **T9b** (v2.4) | the same, **Hendrik L4 alone** | the enemy-Defense cut's form beside the attacker's Gatot +12 % Defense | burst and clock x1.20 (a divisor on the panel) against x1.2174 (= 1.12 / (1.12 − 0.20), signed beside Golden Guard's +12 %); with T9a it closes G06 (x1.370 / x1.441). **v2.8: FOUGHT** (M02 2026-10-09: burst x1.1994; E03 2026-10-10 on the Gatot-free attacker: clock = burst = x1.2029): the divisor, MEASURED |
| **T9c** (v2.4) | the same, **Dominic L5 alone** (or as a joiner on the L01 set-up) | whether "increasing damage dealt by" tagged Normal reaches a burst | S3 per firing x(1.04 + 0.20) / 1.04 = 1.192 if Both (the engine's v2.4 reading, ADOPTED by wording), x1.000 if normal-only; the clock moves either way |
| **T9d** (v2.4) | a **Gatot-free** rung: the same garrison against 5,000 T1 Infantry with NO Gatot (no shield), baseline then Gwen L4 (and Jasser L5) | the ~1.5 % clock excess of every damage multiplier at x1.2 (Gwen x1.215, Jasser x1.271): the attacker's shield or an exponent | shield: the clock ratio falls to the burst ratio (x1.200 / x1.2404); exponent: it stays (x1.215 / x1.27). The baseline clock without the shield also reads the shield's share of the 1,033 turns. **v2.8: CLOSED** -- fought as Test E (E02 / E03 2026-10-10, Hendrik L4 on the Gatot-free attacker; the Gwen L4 control C04 the same): clock ratio = burst ratio = x1.2029, so the shield: a FLAT per-turn absorb (MEASURED), not an exponent; M05's clock / burst 1.091 is its share; the magnitude law OPEN (the Gatot shield ladder, c41b128) |
| **T9e** (v2.6) | the 1,027-turn instrument (More_Joiner_Tests M04 set-up), **Mia L3 alone**: (i) with the three defender Infantry, (ii) without them (the ten T5 Marksmen only), each against its own no-joiner baseline | a target curse's coverage: does an earlier-attacking class's curse also cover a later class's hits that turn (cross-class), or only the rolling class's own (the engine, ADOPTED) | S3 per firing: own-class x1.15 in (i) and (ii); cross-class x1.225 in (i), x1.15 in (ii); x1.18 in both (M06 / M07's size) points at persistence or a larger size instead. One battle's 5-95 % band on this instrument is about ±0.013 (the engine, 40 CRN seeds) |
| **T4b** (v2.2) | Gatot-clocked, no FC: T7 Lancers (N = 1, then N > 1) attack ONE Gatot-led T1 Infantry + 10 T1 Marksmen | the size of ONE Ambusher strike (A12) and how it pools | every Marksman casualty is an Ambusher kill (the front absorbs the normal attack). Compare kills per trigger with 1 / t_unit(Lan→MM) from measured cells (K 488.7, G_l MM T1 = 1); the owner rule (the whole stack's attack) predicts kills per trigger = P(N) / t_unit(Lan→MM) on the panels fought. N = 1 against N > 1 shows how the strike pools |
| **T6b** | N = 1–5 hero-less T1 Infantry against a **hero-less** Infantry + Marksman duo (no Gatot, no Vulcanus); measure t_solo (N = 1) in the same session | tanking: C, or the old duo's kit | (v2.1) the prediction is the full C turn loop on the panels actually fought, frozen from the N = 1 rung; the limit case (no duo troop dies before the last attacker) is, on the 78-turn scale: N = 2 → deaths at 56, 111; N = 5 → 56, 111, 166, 221, 276. The measured Gatot / Vulcanus duo gave 33, 87, 141, 195, 252. A fast first death against the hero-less duo means the composition has a mechanism C lacks; a first death at t_solo/√2 means it was the kit |
| **T3** (v2.1: HELD until T2 and the Gatot shield ladder) | after T2: 22 (and 21) T6 FC1 Marksmen against **two** Gatot-led T1 Infantry, then the predicted edge | Gatot's shield at scale | under C: **per-troop shields → edge stays 21/22; pooled shields → edge in (84, 88]**; (diagnostic L: 21/22 or (42, 44]). Note: under C with a flat budget, the existing 21/22 edge needs a Marksman 1.78× stronger than the law (t1 ≤ 17.6 vs 31.3, probe10 F2), so a non-flat shield is the likelier reading |
| **T8** | Gatot-led Infantry dealer at T8 / T9 / T10 (FC1), and T10 at FC1 / FC2 / FC5, against one fixed naked T1 target | m(τ, FC) above T7, needed for any T10–T12 army | cube-root extrapolation vs m(τ) from the Infantry G_l column (×5.2 / 6.2 / 7.3 at T8 / T9 / T10) |

- **New (v2.1): T5c**, a K column on ONE instrument: Inf→Inf, Inf→MM, Lan→Inf and Lan→MM against the same target instrument (and MM→Inf, MM→MM for the Marksman column), so the ±3–5 % offsets between instruments cancel in the factorisation ratio. Decides M2 (both halves). Not urgent: nothing in R0–R5 depends on the factorisation.
- **Dropped:** T5b (no clean Lancer clock; M2 is decided by T5a (iii) instead); the 30,000-per-side rung of T1 (v9 already covers 3k–20k).
- **Deferred:** T6 (a three-class army; under-determined until pooling and the residual are settled).
- Still designed and not fought: Tests B–E of `EXPERIMENT_SKILL_POOLS.md` and `EXPERIMENT_GATOT_SHIELD.md` (T3 complements it).
- **Owner check (v2.3):** identify the Ligeia S3 icon and whether it has a Kills row in RAW_03-05 (reports 003-005: S3 read by position, icons unidentified). The lab engine's reading of Ligeia S3 as an increase on the normal attack (not a packet) is ASSUMED until then.

---

## 7. What I could not determine (v2)

1. **Why C holds.** The rule fits every clocked or panel-free count row but two, but it is constructed. Why a stack's damage should scale with √(its size × the smaller army's starting total) is unexplained. It is also unchecked above 20,000 per side (real battles are about 1.5M).
2. **The strength-ratio residual:** ×0.936 for Alpaca–Müller (identical to 0.03 % in exp1 / exp2 / exp7) and about ×0.74 for X2. Possible causes: role, account, or the panel exponent at extreme panel gaps (real armies are at +3,000–4,000 %).
3. **The Gatot shield's magnitude** (v2.8: its mechanism is a flat per-turn absorb, MEASURED on Test E). The budgets are one-battle solves read under a pooling rule that C contradicts; the S-curve is a fit.
4. **The Lancer factorisation and the Lan→Lan cell.** The two instruments disagree by about 40 %.
5. **The tanking ladder's fast first death** (33 against C's 55), and the v9c 3k-attacker duration (+10 %).
6. **Mechanisms not resolved:** the mop-up cadence; the G_w(6) cross-instrument ×1.17–1.19 tension; the −6.5 % Vulcanus-dealer offset.
7. **T12_03 / T12_04 clocks:** none in the repo that I could map.
8. **How much of the remaining real-duration gap** (C: 0.7–3×) the omitted hero mechanics close. That needs the R5 engine and must not be closed by a constant.
