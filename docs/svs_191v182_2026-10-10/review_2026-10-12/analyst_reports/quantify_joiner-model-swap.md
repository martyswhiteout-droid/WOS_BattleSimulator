THE JOINER MODEL'S VERDICT ON THE LANCER SLOT (Seigel / X / Aisling, X = Karol, Dominic, Ursar, Estrella, Flora)

These are outputs of the red-team army model (docs/joiner_redteam_2026-10-07/final/fmodel.py). It is not the battle engine, it measures nothing at army scale, and no number was fitted. Settings: divisor reading only (the signed reading is retired), procs on, cfg ampform product (one target-damage-taken factor per hero), Dominic S2 expected value 0.6, all skills level 5, every widget at 0.15. Nothing in the project was edited. Flora, the generation-15 copies, the ablation copies and one diagnostic are registered only in the scratch script.

Check that the setup matches the earlier runs: my imports reproduce the per-variant ln B values of "enemy garrison (Seigel/Karol/Aisling + their four)" in results_enemy_karol_20261011.json exactly, 4 of 4 variants.

How to read the percent. Each percent is the model's "robust break-even" of the X line against Karol's line under the same conditions: how much larger an enemy (same composition, same panels) the X side can still beat than the Karol side can. The robust value takes the worst case over the standard variants:
- Garrison: against the owner's R_S1new at 5-1-4 and 4-3-3, and R_S2new at 5-1-4 and 5-2-3, both pooling scopes (8 variants).
- Rally: against G_S3new at 5-1-4, 4-0-6 and 5-2-3, both scopes (6 variants).
The worst variant was R_S1new 5-1-4 stack (garrison) and G_S3new 5-1-4 stack (rally) in almost every case. By the owner's convention about 2.5 points equal one skill level.

VERDICT (MODEL output; inputs ADOPTED or ASSUMED, nothing MEASURED at army scale)

1. As a garrison: I don't think Karol is a better pick than Estrella or Flora. With the 182 joiners, Estrella beats Karol by 10 percent at 64-0-36 and by 12 to 14 percent at 55-6-39. Flora beats him by 9 percent and by 12 to 13 percent. This holds on both stat-block bases and with or without joiners. Karol's widget is rally-only, so it does nothing in a garrison. Ursar is 2 percent behind Karol at 0 Lancers but 9 to 12 percent ahead at 6 percent Lancers. Dominic is 13 percent behind at 0 Lancers and 3 to 4 percent ahead at 6 percent Lancers.

2. As a rally (55-5-40 against the owner's S3 garrison): I don't think Karol should have been a better pick than Ursar. Ursar is 9 percent ahead with generation-15 blocks and 12 percent ahead with own blocks. Dominic is level within about one skill level (2 to 4 percent ahead). Karol does beat Estrella (by 1 to 3 percent) and Flora (by 3 to 4 percent). That edge is entirely his rally widget (Rally Attack +15, worth 8 percent in the model). Skills alone, with no widgets, Estrella is 4 percent better than Karol and Flora 4 percent better.

3. The model ranks Karol first in only one setting: a RALLY with ZERO Lancers. At 60-0-40: Ursar -2, Estrella -5, Flora -5, Dominic -13 percent against Karol.
   - The reason is mechanical. None of Karol's rows is tied to Lancers. Dominic S2, Ursar S3, Estrella S3 (Lancer part) and Flora S2 (joint attack) all need Lancers.
   - The 182 rallies fielded Lancer shares of 0.068 (B00014), 0.120 (B00022), 0.067 (B00023), 0.023 (B00024), 0.070 (B00025) and 0.047 (B00026) (COMPOSITION.csv attacker Lancer share). In the model, that is enough to switch on Dominic's and Ursar's Lancer riders.

4. Karol's Gen-12 stat block (an ASSUMED extrapolation of the wiki ladder) costs almost nothing at the 182 formations, because it lands only on the Lancers: 0 percent at 64-0-36, about 2 percent at 55-5-40 and 55-6-39, and 3.5 to 4 percent at 4-2-4. That is the only sense in which "the old generation does not matter" is true. Karol still does not come out ahead in the comparisons above.

5. The Lancer slot cannot explain the 182 rally wins. Under the model, the Karol rally with the 182 four (own blocks, equal panels) breaks even against the owner's S3 garrison only when that garrison is 0.67 of its size. Yet B00023, B00025 and B00026 were won at 1,855,468 against 1,849,516 (REPORT_INDEX attacker_troops / defender_troops, winner = attacker). The best captain swap (Ursar) moves the break-even by 12 to 16 percent, not by 50 percent. The cause of those wins lies outside the captain choice: panels, procs, the Gatot shield on the 191 side, or the part-1 mystery.

Table 1. What each Lancer captain's kit is in the model

| Hero | Generation | Skill 1 | Skill 2 | Skill 3 | Widget | Rows that need Lancers |
|---|---|---|---|---|---|---|
| Karol | 12 | own damage taken -20 percent, all classes | damage dealt +25 percent on every hit | Attack +15 percent, Defense +10 percent | Rally Attack +15 percent | none |
| Dominic | 14 | damage dealt +20 percent | Lancer extra damage 60 percent per attack, poisoned target takes +25 percent | Infantry and Marksman damage taken -15 percent, damage dealt +15 percent | Rally Lethality +15 percent | Skill 2 |
| Ursar | 16 | enemy Attack -25 percent | Lancer and Marksman Lethality +30 percent, enemy Defense -30 percent half the time | Lancer extra damage 100 percent every 2 attacks, target +25 percent half the time | Rally Attack +15 percent | Skill 3 |
| Estrella | 15 | enemy Defense -25 percent | Attack +15 percent, Defense +10 percent | Infantry damage taken -25 percent, Lancer damage dealt +25 percent | Garrison Attack +15 percent | Skill 3 Lancer part |
| Flora | 13 | target curse 25 percent expected | Infantry damage taken -25 percent, Lancer joint attack +25 percent | enemy Infantry damage taken +30 percent, enemy Marksman damage dealt -30 percent, half the time | Garrison Health +15 percent | Skill 2 joint attack |

Labels:
- Kit texts are ADOPTED from wording (wos_sim/data/skill_display/hero_skills.json).
- Karol S3 and Estrella S2 are the same skill. OBSERVED in SKILLS.csv: B00002 defender Karol skill_3 "Increases all allied troops attack by 15% and defense by 10%", and B00004 defender Estrella skill_2 with the same text.
- The pile forms rest on these: enemy stat cuts divide (MEASURED, Hendrik M02 and Test E E02 / E03); damage taken divides (MEASURED, Ahmose AV01-AV03); damage dealt is one additive pile (MEASURED for Jasser, ADOPTED for the rest); a target curse is one factor per hero (MEASURED for Gwen x Mia, M06 / M07; Flora ADOPTED; Flora copies share one status, MEASURED in the G-series of 2026-09-30).
- Flora's encoding is the one the task specified:
  - Skill 1: amp 0.25.
  - Skill 2: Infantry damage taken (dt) I 0.25, plus a burst on Lancers with expected value 0.25. Cadence is ASSUMED to be every Lancer attack, because the text gives none.
  - Skill 3: Hank-S3 encoding (tamp and foedd, duty 0.5).
  - Widget: kits.md "Garrison Health +0.15".

Table 2. GARRISON: percent stronger than the Karol garrison (negative = weaker)

| Formation | Stat blocks | Joiners | Karol break-even | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|---|---|---|
| 64-0-36 | all generation 15 | none | 0.60 | -13 | -3 | +10 | +6 |
| 64-0-36 | all generation 15 | 182 four | 0.98 | -13 | -2 | +10 | +9 |
| 64-0-36 | own generation | none | 0.60 | -13 | -3 | +10 | +6 |
| 64-0-36 | own generation | 182 four | 0.98 | -13 | -2 | +10 | +9 |
| 55-6-39 | all generation 15 | none | 0.63 | +3 | +8 | +12 | +9 |
| 55-6-39 | all generation 15 | 182 four | 1.02 | +3 | +9 | +12 | +12 |
| 55-6-39 | own generation | none | 0.62 | +5 | +12 | +14 | +10 |
| 55-6-39 | own generation | 182 four | 1.00 | +4 | +12 | +14 | +13 |
| 5-1-4 | all generation 15 | 182 four | 1.01 | +3 | +10 | +12 | +12 |
| 5-1-4 | own generation | 182 four | 0.98 | +5 | +13 | +15 | +13 |
| 4-2-4 | all generation 15 | 182 four | 0.95 | +3 | +11 | +12 | +12 |
| 4-2-4 | own generation | 182 four | 0.91 | +6 | +16 | +16 | +13 |

Notes on Table 2:
- The 182 four is Ligeia, Nora, Elif and Jessie: exactly B00024 attacker, JOINER_SKILLS.csv flaghero.
- The no-joiner rows at 5-1-4 and 4-2-4 give the same ranking: Estrella +12 to +17, Ursar +9 to +16, Flora +9 to +10, Dominic +3 to +6.
- Using only the 5-1-4 enemy shapes (the convention of the earlier Karol scripts) changes one cell: Flora at 64-0-36 becomes +11.
- The mean over variants gives the same ranking.

Table 3. RALLY against the owner's S3 garrison: percent stronger than the Karol rally

| Formation | Stat blocks | Joiners | Karol break-even | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|---|---|---|
| 55-5-40 | all generation 15 | none | 0.42 | +3 | +8 | -3 | -6 |
| 55-5-40 | all generation 15 | 182 four | 0.68 | +2 | +9 | -3 | -4 |
| 55-5-40 | own generation | none | 0.41 | +4 | +11 | -1 | -6 |
| 55-5-40 | own generation | 182 four | 0.67 | +4 | +12 | -1 | -3 |
| 5-1-4 | all generation 15 | 182 four | 0.68 | +3 | +9 | -3 | -3 |
| 5-1-4 | own generation | 182 four | 0.66 | +5 | +13 | 0 | -2 |
| 4-2-4 | all generation 15 | 182 four | 0.64 | +2 | +10 | -3 | -3 |
| 4-2-4 | own generation | 182 four | 0.62 | +5 | +16 | 0 | -2 |

Table 4. Where the ranking changes as the Lancer share grows (182 four, own generation blocks; Infantry to Marksman held at 60 to 40)

| Formation | Garrison Dominic | Garrison Ursar | Garrison Estrella | Garrison Flora | Rally Dominic | Rally Ursar | Rally Estrella | Rally Flora |
|---|---|---|---|---|---|---|---|---|
| 60-0-40 | -13 | -2 | +10 | +10 | -13 | -2 | -5 | -5 |
| 57-5-38 | +4 | +11 | +13 | +13 | +4 | +12 | -1 | -3 |
| 54-10-36 | +5 | +14 | +15 | +11 | +3 | +11 | -1 | -3 |
| 51-15-34 | +5 | +15 | +15 | +10 | +4 | +13 | -1 | -1 |
| 48-20-32 | +6 | +17 | +15 | +10 | +5 | +15 | +1 | 0 |
| 42-30-28 | +8 | +21 | +18 | +10 | +7 | +20 | +3 | 0 |
| 36-40-24 | +10 | +24 | +21 | +11 | +9 | +24 | +5 | +1 |

Crossovers, read from Table 4:
- Garrison: Karol is never first. He is 3rd at 0 Lancers (behind Estrella and Flora) and last from 5 percent Lancers on. Ursar overtakes Estrella at 20 percent Lancers with own blocks.
- Rally: Karol is first only at 0 Lancers. From 5 percent Lancers on, Ursar and Dominic lead. Estrella and Flora overtake Karol only from about 20 to 30 percent Lancers (own blocks).
- With all generation-15 blocks the pattern is the same, with smaller Ursar and Dominic margins (garrison Ursar +9 to +13, rally Ursar +8 to +13; Estrella and Flora stay -1 to -5 in a rally).

Table 5. What each part is worth (generation-15 blocks, 182 four; percent lost when that part is removed; "over empty" = the line against an empty Lancer slot)

| Role | Formation | Captain | Over empty | Skill 1 | Skill 2 | Skill 3 | Widget |
|---|---|---|---|---|---|---|---|
| garrison | 64-0-36 | Karol | 41 | 10 | 10 | 17 | 0 |
| garrison | 64-0-36 | Dominic | 22 | 7 | 0 | 13 | 0 |
| garrison | 64-0-36 | Ursar | 38 | 10 | 25 | 0 | 0 |
| garrison | 64-0-36 | Estrella | 55 | 13 | 17 | 10 | 7 |
| garrison | 64-0-36 | Flora | 54 | 16 | 9 | 13 | 8 |
| garrison | 55-6-39 | Karol | 41 | 10 | 10 | 17 | 0 |
| garrison | 55-6-39 | Dominic | 45 | 8 | 20 | 12 | 0 |
| garrison | 55-6-39 | Ursar | 54 | 10 | 26 | 11 | 0 |
| garrison | 55-6-39 | Estrella | 58 | 13 | 17 | 12 | 7 |
| garrison | 55-6-39 | Flora | 59 | 16 | 11 | 14 | 8 |
| rally | 55-5-40 | Karol | 52 | 10 | 10 | 17 | 8 |
| rally | 55-5-40 | Dominic | 56 | 8 | 19 | 12 | 8 |
| rally | 55-5-40 | Ursar | 65 | 10 | 26 | 11 | 8 |
| rally | 55-5-40 | Estrella | 47 | 13 | 17 | 12 | 0 |
| rally | 55-5-40 | Flora | 47 | 16 | 11 | 14 | 0 |

What Table 5 says about Karol (MODEL):
- His largest piece is Skill 3, Attack +15 and Defense +10 (17 percent). Estrella has exactly the same skill as her Skill 2.
- His Skill 1 and Skill 2 are 10 percent each with the 182 four, and 11 and 13 without joiners. The 182 joiners dilute them: Nora shares the damage-taken divisor; Jessie, Nora and Aisling S1 share the damage-dealt pile.
- The same joiners dilute Estrella's Skill 1 (Ligeia: 16 to 13) and Ursar's Skill 1 (Elif: 12 to 10).
- Flora's Skill 1 is not diluted (16), because a target curse is its own factor.
- So the 182 joiner choice does not favour Karol over the alternatives.
- Dominic's 20 percent and Ursar's 26 percent come from Lancer-tied rows (Dominic S2's poison rider, Ursar S3). The model switches these on whenever any Lancer is present at the start; that is the -13 to +3 jump between 0 and 5 percent Lancers.

Table 6. Sensitivity of the readings (182 four; percent against the primary encoding)

| Role | Formation | Karol S2 as a separate factor on Infantry targets | Karol S2 lab reading | Flora S2 as Lancer damage dealt |
|---|---|---|---|---|
| garrison | 64-0-36 | +3.7 | -0.5 | 0.0 |
| garrison | 55-6-39 | +3.4 | -0.8 | +0.1 |
| rally | 55-5-40 | +3.5 | -0.7 | +0.3 |

The three readings:
- Separate factor: EK's KarolTamp. It is an upper bound for the catalog-style product reading.
- Lab reading: this script's diagnostic. It implements the lab engine's DAMAGE_DEALT_TO_CLASS for Karol S2: +25 into the damage-dealt pile against Infantry, +30 against Lancers, nothing against Marksmen, adding with the other damage-dealt rows. It is ADOPTED by wording; no battle separates it from the product reading. It runs through a patched copy of race_state, which calls the original whenever no such row exists.
- Flora S2 as Lancer damage dealt: the kits.md "owner reading", compared with Flora's primary burst encoding.

Even at the upper bound (+3.5 percent for Karol), the garrison verdict stands: Estrella and Flora are about 6 percent ahead at 64-0-36 and about 8 to 9 percent at 55-6-39, and Ursar still leads the rally by about 5 percent. Only the rally comparison with Estrella and Flora widens, to about 6 to 7 percent in Karol's favour.

OBSERVED in the reports (supports or limits the model):
- Widgets are role-gated in the special bonuses (SPECIAL_BONUSES.csv):
  - Hero Boy's Karol rallies show "Rally Troops' Attack 15" in B00014 and B00022-B00026 (attacker). Karol is the only one of Seigel, Karol and Aisling with a rally Attack widget, so the attribution is SUPPORTED.
  - The Karol garrisons show "Rally Troops' Attack 0", "Defender Troops' Defense 15" and "Defender Troops' Lethality 15", and no Defender Attack row (B00002 and B00008 defender). Those 15s are Aisling's and Seigel's widgets.
  - The 182 Estrella garrison of Hachuling shows "Defender Troops' Attack 15" (B00004 defender).
  - So in a garrison Karol brings no widget, as the model assumes.
- Karol sides accept a weak Lancer panel (STATS.csv, Lancer Attack minus Infantry Attack):
  - Karol sides: -1161 (B00002 defender: Infantry 4222.7, Lancer 3062.0), -944 (B00005-B00008 defender), -754 (B00009 / B00018 defender), -840 (Hero Boy rallies, B00024 attacker: 4602.1 against 3761.7).
  - Estrella sides: -240 to -481. Ursar sides: -136 to +184. Dominic (B00016 attacker): -591.
  - The wiki ladder's Gen-12 against Gen-16 gap is only 681 points (ASSUMED extrapolation), so part of the observed gap is something else (gear or research).
- Karol's skills are recorded at level 5, triggers 1, kills 0 (SKILLS.csv, e.g. B00002 defender skill_1 to skill_3). They are passives, so the reports give no direct reading of his contribution.
- 182 players did field alternatives:
  - Estrella as a garrison captain (B00004, UNI Hachuling, a garrison win).
  - Dominic in a rally (B00016, UNI Kuhmuk Jin, a rally win).
- The reports cannot tell us why Hero Boy and Solchani chose Karol (hero ownership, investment).
- Possible capture gap. The 0-Lancer garrison formations come from the replay's bar reading (B00002 and B00008: 64-0-36; also B00007, B00010, B00018, B00019 and B00021). The capture rows show the Lancer tile as "not captured" (TROOP_GROUPS B00018 defender) and "not_displayed" (B00021 defender). "Zero Lancers" may therefore be a capture gap rather than a zero, which matters because the verdict at 0 percent and at 5 percent Lancers differs for Dominic and Ursar. Estrella and Flora lead the garrison either way.

MODEL LIMITS:
- No Gatot shield. The 191 garrisons in B00022-B00026 fielded Gatot plus two Noras (JOINER_SKILLS defender), not the model's G_S3new four (Hank, Gwen, Gisela, Mia).
- No class spread of all-enemy bursts (the new register gap).
- Single races: no sequential rallies, no healing.
- Procs are expected values.
- Equal base panels on both sides; only the generation block differs, and only on the captain's class.
- Lancer-tied rows switch on at any non-zero starting Lancer count and never switch off when the Lancers die.
- Per-target damage-dealt rows (Karol S2) are not native to the model; handled as the bracket in Table 6.
- Widget levels are ASSUMED at 0.15 for all five. Karol's (rally) and Estrella's (garrison) are OBSERVED at 15 in these reports; Dominic's, Ursar's and Flora's on the 182 side are not observed.
- Proc variance is about one skill level.

FILES:
- Script: C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/lancer_slot_model.py
- Tables: same folder, lancer_slot_tables.py
- Results: same folder, results_lancer_slot_20261012.json
- Log: same folder, run_main.log
- Cache: same folder, cache_lancer_slot_20261012.pkl

No project file was modified, nothing was committed, and pytest was not run.

CLAIMS
[C1] (MODEL output (inputs ADOPTED/ASSUMED; not MEASURED at army scale)) As a garrison, Estrella beats Karol by 10 percent at 64-0-36 and by 12 to 14 percent at 55-6-39. Flora beats him by 9 and 12 to 13 percent. This holds on both stat-block bases, with and without the 182 joiners.
    evidence: results_lancer_slot_20261012.json main records, role garrison, pct_vs_karol; Table 2
[C2] (MODEL output) As a rally at 55-5-40 against the owner's S3 garrison, Ursar beats Karol by 9 percent (generation-15 blocks) and 12 percent (own blocks). Dominic beats him by 2 to 4 percent.
    evidence: main records, role rally, own 55-5-40; Table 3
[C3] (MODEL output) As a rally, Karol beats Estrella by 1 to 3 percent and Flora by 3 to 4 percent, and the edge is entirely his rally widget (worth 8 percent). On skills alone, Estrella is 4.3 percent and Flora 3.6 percent ahead of Karol.
    evidence: ablation rally 55-5-40 182 four: Karol loss without widget 7.6; widget-free comparison run: Estrella +4.3, Flora +3.6 against Karol without widget
[C4] (MODEL output) The model ranks Karol first only in a rally with zero Lancers (60-0-40: Ursar -2, Estrella -5, Flora -5, Dominic -13). As a garrison he is never first.
    evidence: sweep records; Table 4
[C5] (ADOPTED (wording)) None of Karol's rows is tied to Lancers. Dominic S2, Ursar S3, Estrella S3 (Lancer part) and Flora S2 (joint attack) are.
    evidence: hero_skills.json texts; fmodel CAPTAINS 'needs' fields
[C6] (OBSERVED) Karol S3 and Estrella S2 are the same skill (Attack +15 percent, Defense +10 percent).
    evidence: SKILLS.csv B00002 defender Karol skill_3 and B00004 defender Estrella skill_2, both 'Increases all allied troops attack by 15% and defense by 10%'
[C7] (OBSERVED) Widgets are role-gated in the reports: Karol's rally Attack widget shows in his rallies and is absent from his garrisons; Estrella's garrison Attack widget shows in an Estrella garrison.
    evidence: SPECIAL_BONUSES.csv: B00014 and B00022-B00026 attacker 'Rally Troops' Attack' 15; B00002 defender 'Rally Troops' Attack' 0, 'Defender Troops' Defense' 15, 'Defender Troops' Lethality' 15, no Defender Attack row; B00004 defender 'Defender Troops' Attack' 15
[C8] (OBSERVED) On Karol sides the Lancer panel is 754 to 1161 Attack points below the Infantry panel. Estrella sides are 240 to 481 below, and Ursar sides are within -136 to +184.
    evidence: STATS.csv, e.g. B00002 defender Infantry Attack 4222.7 and Lancer 3062.0; B00024 attacker 4602.1 and 3761.7
[C9] (MODEL output (block ASSUMED)) Karol's Gen-12 block costs 0 percent at 0 Lancers, about 2 percent at 5 to 6 percent Lancers, and 3.5 to 4 percent at 20 percent Lancers.
    evidence: own-block against generation-15 Karol robust values in the results JSON; the Gen-12 block is the wiki-ladder extrapolation in enemy_karol_20261011.py
[C10] (MODEL output) The 182 four (Ligeia, Nora, Elif, Jessie) dilutes Karol S1 (11 to 10) and S2 (13 to 10), Estrella S1 (16 to 13) and Ursar S1 (12 to 10), but not Flora S1 (16). The joiner choice does not favour Karol.
    evidence: ablation records with and without joiners; pile rules: cuts divide (MEASURED, Hendrik M02 and Test E), damage dealt is additive (MEASURED for Jasser, ADOPTED for the rest), the curse is its own factor (MEASURED for Gwen x Mia, ADOPTED for Flora)
[C11] (MODEL output plus OBSERVED sizes) The Lancer-slot choice cannot explain the 182 rally wins. The Karol rally breaks even only against a garrison 0.67 of its size, yet it won at equal size; the best swap moves the break-even by 12 to 16 percent.
    evidence: Karol rally robust break-even 0.67 (own blocks, 182 four, 55-5-40); REPORT_INDEX B00023 / B00025 / B00026: attacker 1,855,468 against defender 1,849,516, winner attacker
[C12] (OBSERVED (flag)) The zero-Lancer 182 garrison formations may be a capture gap rather than a true zero.
    evidence: TROOP_GROUPS.csv B00018 defender Lancer 'not captured'; B00021 defender Lancer 'not_displayed'; features.json 'form' 64-0-36 for B00002 and B00008 comes from the replay's bar reading
[C13] (MODEL output (Karol S2 pile OPEN)) Under every Karol S2 reading (separate factor +3.5 percent, lab reading -0.8 percent), the garrison verdict and the Ursar rally verdict stay the same.
    evidence: Table 6 sensitivity: KarolTamp and KarolLab records
[C14] (OBSERVED (reproduction check)) My setup reproduces the 2026-10-11 enemy-garrison numbers exactly, 4 of 4 variants.
    evidence: cross-check against results_enemy_karol_20261011.json 'enemy garrison (Seigel/Karol/Aisling + their four)' per-variant ln B

OPEN
Karol S2 pile: is it the damage-dealt pile per target class (lab ADOPTED: adds with Jessie, Nora and Aisling) or a separate damage-taken factor on the enemy (catalog)? This moves Karol by -1 to +4 percent and decides the size of his rally edge over Estrella and Flora.
Did the 182 garrisons of B00002, B00007, B00008, B00010, B00018, B00019 and B00021 really field zero Lancers, or is the Lancer tile a capture gap ('not captured' or 'not_displayed' in TROOP_GROUPS.csv)? Dominic's and Ursar's garrison standing flips between 0 and 5 percent Lancers.
Does a token Lancer group really switch on Dominic's S2 poison rider and Ursar's S3 rider for all damage into the poisoned target, and do the riders stop when the Lancers die? The model switches them on for the whole race whenever Lancers are present at the start.
What heroes, skill levels and widget levels do the 182 players own? The reports show Karol at level 5 and his rally widget at 15, but not whether Estrella, Flora or Ursar were available at the same investment.
The Gen-12 stat block is a wiki-ladder extrapolation (ASSUMED). The observed Lancer panel gaps on Karol sides (754 to 1161 Attack points) exceed the ladder's 681.
What is the cadence of Flora S2's joint attack? ASSUMED every Lancer attack; negligible (at most 0.3 percent) at 0 to 7 percent Lancers.
Model gaps that could change army-scale rankings: the Gatot shield (the 191 garrisons in B00022-B00026 fielded Gatot plus two Noras), the class spread of all-enemy bursts, and sequential rallies.

TESTS
Karol S2 pile (Gatot clock): Killer side with Karol in the captain trio, victim a single T1 Infantry behind a Gatot shield. Battle A: Karol captain, no damage-dealt joiner. Battle B: the same plus one Jessie L5 joiner (damage dealt +25). Control: the same pair with a captain trio that has no damage-dealt row (Jessie alone should give 1.25). Compare damage per turn from the clocks.
   if hypothesis: Lab reading (Karol S2 adds into the damage-dealt pile against Infantry): the B over A damage ratio is 1.50/1.25 = 1.20, against 1.25 in the control.
   if not: Separate-factor reading (catalog: enemy damage taken): the B over A ratio stays 1.25, the same as the control.
Token-Lancer rider (Dominic S2): Gatot clock with Dominic in the killer captain trio. Battle A: Infantry only. Battle B: the same Infantry plus a small Lancer group (for example 1 to 5 percent T1 Lancers that survive behind the wall). Read the clocks and the Dominic S2 trigger counters.
   if hypothesis: The poisoned-target rider amplifies all damage into the target. B's damage per turn is about 1.25 times A's, plus the Lancers' own small hits, and the triggers run every turn.
   if not: The rider rides only the Lancers' own hits. B's damage per turn is about equal to A's, plus the small Lancer packet. The model's 0 to 5 percent Lancer jump for Dominic (-13 to +3 against Karol) and Ursar (-2 to +9) is then overstated.
Garrison captain swap (army scale, Type-2, distribution only): One 182-like garrison: same players, troops (about 64-0-36) and joiners (Ligeia, Nora, Elif, Jessie). Captain trio Seigel / X / Aisling with X = Karol, then Estrella (or Flora). Hit each version with the same rally composition at least 3 to 5 times. Record garrison survivors and attacker losses. Never fit; compare distributions only.
   if hypothesis: The Estrella or Flora garrison keeps clearly more survivors, or inflicts more attacker losses, against the identical rally. That would match a break-even edge of about 10 percent.
   if not: No difference beyond the proc spread, or Karol does better. The model then over-credits Estrella's enemy-Defense cut or garrison widget, or Flora's curse, or under-credits Karol's damage-taken cut.
Lancer count in the 182 garrisons: Re-open the source screenshots of B00002, B00008, B00018 and B00021 (defender troop tiles and participant rows) and read the Lancer count directly. This is an OCR check before any theory.
   if hypothesis: Zero Lancers. Karol's standing above Dominic (+13) and Ursar (+2) as a garrison holds at those formations.
   if not: A small Lancer group is present. The model then puts Ursar (+9 to +12) and Dominic (+3 to +4) above Karol as well, and Karol is last of the five as a garrison.