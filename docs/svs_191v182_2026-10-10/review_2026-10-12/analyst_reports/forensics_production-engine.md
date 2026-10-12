PRODUCTION ENGINE ON THE 191 v 182 SvS REPORTS: WHY SEVEN GARRISON WINS ARE IMPOSSIBLE AND SEVEN ARE CALLED

Scope: the app's engine only (api.predict, construct.py, kernel.py, pvp_turn_engine.py). All 25 reports are Type 2 (chance) battles, one sample each. Nothing here is fitted, no value is proposed, and no project file was changed. Every switched setting below is a diagnostic.

HOW THE RUNS WERE MADE
- Inputs: build() of docs/svs_191v182_2026-10-10/engine_replay.py, unchanged. 200 runs, seed 4471, params {"engine": "turn"} (lab_gate.FACADE_PARAMS). The runs use the facade's own construct and kernel path; for the as-is setting the records equal api.predict's on all 25 battles (checked battle by battle).
- How a setting is switched for one run: put it in the facade's params. api.predict lays params over construct's engine_params, and simulate_turns lays them over BEST_PARAMS and TURN_PARAMS, so def_k, K_skill, fire_mode, the T12 levels (a_t12, d_t12) and the troop-proc chances change for that run only. No monkeypatch is needed for those. Two extra diagnostics did monkeypatch inside the scratch script: one-sided clocks (pvp_turn_engine._apply_packets_full drops one side's damage) and an "every enemy class" reading of Aisling S3 and Viveca S2 (pvp_turn_engine._skill_packets).
- Scratch folder: C:/Users/Martin/AppData/Local/Temp/claude/E--WOS-Battle-Simulator/68e61b6c-b67e-4f12-8243-b9af4774b081/scratchpad/svs_review/prod_engine (scripts variants.py, clocks.py, ledger.py, deep.py, skillkills.py, classkills.py, exponents.py, t12obs.py; results variants_main.json, variants_extra.json, variants_gvar.json, variants_lvar.json, variants_svar.json, clocks_main.json, skillkills.json, classkills.json; ready tables in tables.md, bursts_final.md, skilltables_kills.md).
- Correction to the brief: B00002 is 0 of 200 as is and 1 of 200 with no joiners (both already in engine_replay_results.json); "2 of 200" was the old table rounding 0.5 percent to 1.
- B00015 and B00017 are garrison wins too (B00017 is B00011 captured twice; B00013 is B00009). All 25 rows are in the tables.
- Switch names: "def_k 1.0" = defender factor off. "T12 gate off" = T12 levels as recorded. "joiners off". "K_skill 1.0" = hero skill damage at face value. "procs off" = Crystal Gunpowder and Crystal Lance chance 0. "live firing" = fire_mode "live". "every-class bursts" = Aisling S3 and Viveca S2 hit every alive enemy class (wording reading, diagnostic only, needs K_skill 1.0).

1. SHORT ANSWER
(1) The engine is a race between two fixed clocks. Each class fires with its STARTING headcount until its last troop dies (fire_mode "start"), so each side kills at a constant rate and the side whose clock runs out first loses. Every garrison hit (normal attacks, hero bursts and troop procs alike) is multiplied by the defender factor def_k 0.45. A garrison therefore has to be more than 2.2 times as fast as the rally (1 / 0.45) to win in the engine.
(2) The impossible garrison wins are the narrow ones. In the seven the engine calls, the garrison lost 14 to 29 percent of its troops. In the seven it cannot produce, it lost 36 to 85 percent. Read through the engine's own constant-rate race, the real margin (turns the rally would need to wipe the garrison, divided by turns the garrison needed to wipe the rally) was 3.5 to 7.0 in the called ones and 1.2 to 2.8 in the impossible ones. The engine's margin is only 14 to 48 percent of the real one in every garrison win, so only the wide wins stay above 1.
(3) def_k is the main single ingredient. At 1.0: B00002 99, B00006 99, B00011 99, B00017 100, B00021 100, B00020 54, B00008 30.5, B00004 5 percent.
(4) The rally wins do not survive that change: all nine fall to 0 to 3 percent. Over def_k 0.45 to 1.0 there is no value at which every battle is possible: at every tested value at least five battles sit at or below 2.5 percent; B00023 is 0 for every value from 0.55 up and B00004 never exceeds 5.
(5) The deeper fault: the engine is too flat. Across the 23 distinct battles the real margins span 0.29 to 6.98 (a factor of 24); the engine's span 0.38 to 2.58 (a factor of 7). The engine's margin moves only about 30 percent as much as the real one (slope of log engine margin on log real margin 0.27 as is, 0.29 with def_k 1.0, 0.31 with def_k 1.0, T12 gate off and K_skill 1.0; rank correlation 0.50 to 0.68). def_k only slides the whole engine up or down: it can centre it on the rally wins (as is) or on the garrison wins (at 1.0), never on both.
(6) With def_k 1.0, the T12 gate off and K_skill 1.0 together, the engine gets the garrison wins right including the garrison's survivors (within 5 points in B00002, B00003, B00005, B00006, B00007, B00010, B00018, B00021) and every rally win wrong: the same split as the lab engine. B00004 (best of every combination tried 42 percent) and B00008 (best 66) stay hard.
(7) The report counters show where the engine's damage is wrong. One captain burst (Aisling S3 or Viveca S2) carries 14 to 59 percent of its side's Kills in these reports, and one firing is worth 0.85 to 3.1 turns of that side's average Kills. The engine as is makes one firing worth 0.01 to 0.06 of a turn. A single-target burst (Ursar S3) is right at face value, and the troop proc Crystal Gunpowder is right in proportion. The gap sits exactly on the two bursts worded "all enemy troops".

2. WHAT EACH FITTED OR GATING ITEM DOES, IN PLAIN WORDS

| Item | Value | What it does | Origin and status |
|---|---|---|---|
| rate | 168 | One global speed for both sides: how many troops die per turn per unit of strength. It sets how long a battle lasts; on its own it does not pick the winner. | FITTED 2026-07-05 to two old reports' round counts (GAME_RULES 6r) |
| def_k | 0.45 | Every garrison hit counts 45 percent: normal attacks, hero bursts, troop procs (simulate_turns: def_scale = rate x def_k, used for the garrison's base packets and its skill packets). | FITTED 2026-07-08 on four July anchors; TURN_PARAMS calls it a suspect attacker-bias fudge; GAME_RULES 4: simultaneous resolution, no first strike |
| def_ed | 1.0 | Would tie the garrison's output to its own size; at 1.0 it does nothing. | neutral |
| fire_mode | start | Each class keeps firing with its starting headcount until its last troop dies; a wounded army hits as hard as a fresh one. The battle becomes a race of two constant clocks, so any constant factor on one side moves the finish line directly. | FITTED (July anchors showed near-constant casualty rates) |
| mod_gamma | 0.30 | Compression exponent of the old legacy damage-dealt / damage-taken stacking. Not read on the production path since 2026-10-02 (modifier_stacking multiplicative never uses it). | FITTED, dead in these runs |
| K_skill | 0.15 | Every hero skill damage packet is multiplied by 0.15: Aisling S3's 40 percent extra damage deals 6 percent of a Marksman hit; Viveca S2's 100 percent deals 15; Aisling S2's 150 percent deals 22.5; Ursar S3's 100 percent deals 15. Troop procs (Crystal Gunpowder, Crystal Lance, Ambusher, Volley) are not scaled. | FITTED 2026-07-08 to one report's skill-kill columns with a known unit error (TURN_PARAMS note). Lab: Aisling's burst is its stated percent of a normal Marksman event at face value (MEASURED, GAME_RULES 6v) |
| q_def | 0.7 | Shrinks the target's toughness term (Defense to the power 0.50 times Health to the power 1.45, both beast-fitted) to its 0.7 power. With the armour-penetration term the effective exponents at these panels are Defense 1.32, Health 1.02, Attack 1.00, Lethality 1.00 (one stat times 1.25 on B00021's units). | FITTED (anchor A4). Lab product law: all four exponent 1 (MEASURED, GAME_RULES 6v) |
| Class constants (farm_engine BEST_PARAMS) | Infantry 2.70, Lancer 2.33, Marksman 1.21; front-class penalty 0.82; tier-power exponent 1.30; penetration 1.12; counter 1.10 | How hard a troop of each class hits. At B00021's garrison stats a Marksman deals 1.76 times an Infantry per troop. The tier-power term is neutral between T11 and T12 (both 80). | FITTED on beast and farm ladders; counter 1.10 is the real +10 percent troop passive |
| T12 gate (construct.t12_levels) | class average tier 12.0 or more | A class gets its T12 skill only if its displayed average tier is at least 12.0; any Lv 11.x mix gets nothing. | code rule; contradicted by the reports' own T12 counters (section 8) |
| ambush_proc, ambush_frac | 0.20, 1.0 | Lancer ambush chance; the ambush is an extra whole-stack Lancer hit on the Marksmen. | MEASURED / owner-confirmed |
| modifier_stacking | multiplicative | Damage-taken cuts add in one divisor (MEASURED, 6u). Damage-dealt increases multiply (unmeasured; the lab MEASURED damage-dealt rows adding in one pile, register row 4), so two Jessies give 1.5625 here against 1.50 in the lab. | mixed |

3. HOW THE NAMED SKILLS ARE APPLIED (production catalog, all level 5; numbers from the modifier ledger of B00021 and B00004)
- Aisling S2, the enemy damage cut: stored as Foe Damage Dealt -30 percent on all three enemy classes, both channels, 1 turn, every 3 turns, first on turn 3. The engine adds 0.30 into the enemy's damage-dealt cut divisor on turns 3, 6, 9 only: enemy damage = (product of its increases) / (1 + 0.30 + other cuts). B00021: the rally Infantry's damage factor is 1.438 on turn 1 and 1.106 on turn 3 (1.438 / 1.3); averaged over time -7.7 percent on the enemy. Her +150 percent Marksman part is a separate damage packet of 1.5 x 0.15 = 0.225 of a Marksman hit; every report shows a dash (0 kills) for Aisling S2.
- Aisling S3: one packet of 0.40 x 0.15 = 0.06 of a Marksman hit every 3 turns, aimed at the enemy front and spilling over in absorption order (Infantry, then Lancers, then Marksmen). "Against all enemy troops" is not spread. Aisling S1: own damage dealt +20 percent.
- Seigel S2: passive. -20 percent on his own Infantry's Attack and -35 percent on the enemy's Lancer and Marksman Attack, each entering a divisor (cuts on one stat add in one divisor). B00021: the rally's Lancer Attack factor is 1.40 / (1 + 0.35 Seigel + 0.25 Elif) = 0.875. Seigel S3: own Infantry damage taken -25 percent (normal), -30 (skill). Seigel S1: Health +25 percent. Hank-led rallies (B00002, B00004, B00008, B00010, B00018, B00019, B00020, B00021) take the -35 percent on their Marksmen and Lancers without cutting the garrison's; Seigel-led rallies make it mutual.
- Karol S2: stored as a status on the enemy, enemy Infantry damage taken +25 percent and enemy Lancers +30 (the wording says damage dealt TO Infantry and Lancers). In the engine it multiplies every hit the enemy Infantry or Lancers take, which is +25 percent on all of Karol's side's damage while the enemy Infantry is the front. B00021: the rally Infantry's damage-taken factor is 1.25 / (1 + 0.10 Viveca S3 + 0.25 Estrella S3 + 0.15 Nora) = 0.833; the rally Lancers 1.30. Beside Aisling S1 (+20) and one Jessie (+25) it gives 1.875 here; as a damage-dealt row in the lab's measured additive pile it would give 1.70. Which pile it belongs to is OPEN. Karol S1: own damage taken -20 percent, all classes. Karol S3: Attack +15, Defense +10.
- Ursar: S1 enemy Attack -25 percent, all classes. S2 every 2 turns from turn 2: own Lancer and Marksman Lethality +30 percent for 2 turns (always on once refreshed) and enemy Defense -30 percent for 1 turn, every other turn (through the 1.32 Defense exponent about +41 percent damage on those turns). S3 every 2 Lancer strikes: a Lancer packet 1.0 x 0.15 plus target damage taken +25 percent for 1 turn.
- Viveca: S1 Attack +25; S2 a 20 percent roll each turn for a Marksman packet 1.0 x 0.15 into the front; S3 Infantry damage taken -10, Marksman damage dealt +10.
- Hank: S1 Lethality +25; S2 every 5 Infantry strikes damage dealt +25 and taken -25 for that turn; S3 every 4 turns enemy Infantry damage taken +30 and enemy Marksman damage dealt -30 for 2 turns.
- Estrella: S1 enemy Defense -25 (about 1.34 times the damage through the 1.32 exponent); S2 Attack +15, Defense +10; S3 Infantry damage taken -25, Lancer damage dealt +25.

4. RESULTS

TABLE 1. Single switches: real winner's share, percent of 200 runs
| Battle | Real winner | As is | def_k 1.0 | T12 gate off | Joiners off | Rally's joiners off | Garrison's joiners off | K_skill 1.0 | Procs off | Live firing | K_skill 1.0 + every-class bursts |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | garrison | 0.0 | 99.0 | 0.0 | 0.5 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00003 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00004 | garrison | 0.0 | 5.0 | 0.0 | 0.0 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00005 | garrison | 100.0 | 100.0 | 99.5 | 99.5 | 100.0 | 0.0 | 100.0 | 100.0 | 99.5 | 100.0 |
| B00006 | garrison | 0.0 | 99.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00007 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00008 | garrison | 0.0 | 30.5 | 0.0 | 0.0 | 56.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00009 | rally | 100.0 | 0.0 | 100.0 | 99.5 | 0.0 | 100.0 | 100.0 | 100.0 | 100.0 | 99.5 |
| B00010 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00011 | garrison | 0.0 | 99.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00012 | garrison | 100.0 | 100.0 | 100.0 | 98.0 | 100.0 | 0.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00013 | rally | 91.5 | 0.0 | 100.0 | 99.5 | 0.0 | 100.0 | 67.0 | 99.0 | 96.5 | 67.0 |
| B00014 | rally | 100.0 | 0.0 | 100.0 | 100.0 | 0.5 | 100.0 | 100.0 | 100.0 | 99.0 | 100.0 |
| B00015 | garrison | 21.0 | 100.0 | 21.5 | 100.0 | 100.0 | 0.0 | 16.0 | 2.0 | 36.0 | 24.0 |
| B00016 | rally | 100.0 | 0.0 | 100.0 | 100.0 | 0.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00017 | garrison | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00018 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 40.5 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00019 | garrison | 69.5 | 100.0 | 34.5 | 100.0 | 100.0 | 0.0 | 97.0 | 78.5 | 58.5 | 95.5 |
| B00020 | garrison | 0.0 | 54.0 | 0.0 | 0.0 | 90.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00021 | garrison | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.5 | 0.0 | 0.0 | 0.0 |
| B00022 | rally | 100.0 | 0.0 | 100.0 | 100.0 | 0.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00023 | rally | 9.0 | 0.0 | 100.0 | 84.5 | 0.0 | 100.0 | 37.0 | 0.0 | 16.0 | 77.0 |
| B00024 | rally | 100.0 | 3.0 | 100.0 | 100.0 | 0.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00025 | rally | 100.0 | 0.0 | 100.0 | 100.0 | 0.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00026 | rally | 100.0 | 2.5 | 100.0 | 100.0 | 94.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |

TABLE 2. Combinations, all with def_k 1.0: real winner's share, percent
| Battle | Real winner | + T12 gate off | + joiners off | + T12 gate off + joiners off | + K_skill 1.0 | + T12 gate off + K_skill 1.0 | + T12 gate off + K_skill 1.0 + procs off | + T12 gate off + joiners off + K_skill 1.0 + procs off | + T12 gate off + K_skill 1.0 + every-class bursts | + T12 gate off + K_skill 1.0 + live firing |
|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00003 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00004 | garrison | 10.5 | 2.5 | 8.5 | 16.5 | 27.5 | 29.5 | 26.0 | 23.5 | 42.0 |
| B00005 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00006 | garrison | 94.5 | 100.0 | 99.5 | 100.0 | 99.5 | 100.0 | 100.0 | 97.5 | 100.0 |
| B00007 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00008 | garrison | 14.0 | 7.0 | 1.5 | 50.5 | 31.0 | 49.0 | 7.0 | 32.5 | 39.0 |
| B00009 | rally | 13.0 | 0.0 | 0.5 | 0.0 | 4.0 | 0.0 | 0.0 | 5.5 | 7.5 |
| B00010 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00011 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00012 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00013 | rally | 0.5 | 0.0 | 0.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00014 | rally | 0.5 | 5.0 | 11.0 | 0.0 | 0.0 | 0.0 | 6.5 | 0.5 | 0.5 |
| B00015 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00016 | rally | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00017 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00018 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00019 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00020 | garrison | 83.5 | 85.5 | 99.0 | 75.5 | 95.0 | 99.5 | 100.0 | 93.0 | 96.0 |
| B00021 | garrison | 100.0 | 97.5 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00022 | rally | 0.0 | 0.0 | 0.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.5 |
| B00023 | rally | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00024 | rally | 18.5 | 0.0 | 0.0 | 7.0 | 29.5 | 10.0 | 0.0 | 47.0 | 12.0 |
| B00025 | rally | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00026 | rally | 0.0 | 12.0 | 0.0 | 10.0 | 0.0 | 0.0 | 0.0 | 0.5 | 0.5 |
Note: without def_k 1.0, the combination T12 gate off + joiners off gives B00002 4.5, B00017 15.0, B00019 86.5, B00023 100, every other impossible battle 0. Live firing with def_k 1.0 alone: B00026 54.0 (the only rally win above 13 percent in any def_k 1.0 run besides B00024 47.0).

TABLE 3. Defender factor sweep, everything else as is: real winner's share, percent
| Battle | Real winner | 0.45 (as is) | 0.55 | 0.65 | 0.75 | 0.85 | 0.95 | 1.0 |
|---|---|---|---|---|---|---|---|---|
| B00002 | garrison | 0.0 | 0.0 | 13.0 | 49.5 | 85.5 | 96.5 | 99.0 |
| B00003 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00004 | garrison | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1.0 | 5.0 |
| B00005 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00006 | garrison | 0.0 | 0.0 | 7.5 | 51.0 | 83.0 | 98.5 | 99.0 |
| B00007 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00008 | garrison | 0.0 | 0.0 | 0.0 | 0.5 | 4.0 | 19.5 | 30.5 |
| B00009 | rally | 100.0 | 95.0 | 59.0 | 12.5 | 2.0 | 0.0 | 0.0 |
| B00010 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00011 | garrison | 0.0 | 0.0 | 1.0 | 20.5 | 75.0 | 96.5 | 99.0 |
| B00012 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00013 | rally | 91.5 | 30.0 | 3.5 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00014 | rally | 100.0 | 90.0 | 32.5 | 5.5 | 1.0 | 0.0 | 0.0 |
| B00015 | garrison | 21.0 | 83.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00016 | rally | 100.0 | 98.0 | 42.5 | 3.0 | 0.0 | 0.0 | 0.0 |
| B00017 | garrison | 0.0 | 10.5 | 76.0 | 98.0 | 100.0 | 100.0 | 100.0 |
| B00018 | garrison | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00019 | garrison | 69.5 | 97.5 | 99.5 | 100.0 | 100.0 | 100.0 | 100.0 |
| B00020 | garrison | 0.0 | 0.0 | 0.5 | 4.0 | 18.5 | 42.5 | 54.0 |
| B00021 | garrison | 0.0 | 2.5 | 46.5 | 92.5 | 98.5 | 99.5 | 100.0 |
| B00022 | rally | 100.0 | 99.5 | 51.0 | 1.0 | 0.0 | 0.0 | 0.0 |
| B00023 | rally | 9.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| B00024 | rally | 100.0 | 100.0 | 100.0 | 96.0 | 63.0 | 14.5 | 3.0 |
| B00025 | rally | 100.0 | 100.0 | 100.0 | 35.0 | 0.0 | 0.0 | 0.0 |
| B00026 | rally | 100.0 | 100.0 | 100.0 | 100.0 | 76.5 | 13.0 | 2.5 |
Note: battles at or below 2.5 percent per value: 0.45 eight, 0.55 eight, 0.65 five, 0.75 five, 0.85 eight, 0.95 eight, 1.0 eight. This sweep is a sensitivity reading only, never a proposed value.

TABLE 4. Race margin: turns the rally needs to wipe the garrison divided by turns the garrison needs to wipe the rally (above 1 = the garrison wins the race). Real = report totals read through the engine's constant-rate race (garrison win: garrison troops / garrison casualties; rally win: rally casualties / rally troops). Engine = its two one-sided clocks, 20 runs.
| Battle | Real winner | Garrison lost, percent | Real margin | Engine as is | Engine def_k 1.0 | Engine def_k 1.0 + T12 gate off + K_skill 1.0 | Engine as is, percent of real |
|---|---|---|---|---|---|---|---|
| B00002 | garrison | 43.5 | 2.30 | 0.54 | 1.24 | 1.43 | 24 |
| B00003 | garrison | 22.7 | 4.41 | 1.35 | 3.00 | 3.35 | 31 |
| B00004 | garrison | 35.7 | 2.80 | 0.38 | 0.84 | 0.94 | 14 |
| B00005 | garrison | 22.6 | 4.43 | 1.31 | 2.90 | 2.71 | 30 |
| B00006 | garrison | 52.4 | 1.91 | 0.60 | 1.26 | 1.38 | 31 |
| B00007 | garrison | 28.7 | 3.48 | 1.33 | 2.84 | 2.68 | 38 |
| B00008 | garrison | 84.8 | 1.18 | 0.40 | 0.84 | 0.89 | 34 |
| B00009 | rally | 100.0 | 0.91 | 0.67 | 1.34 | 1.20 | 73 |
| B00010 | garrison | 14.7 | 6.78 | 2.58 | 5.33 | 4.85 | 38 |
| B00011 | garrison | 49.0 | 2.04 | 0.56 | 1.23 | 1.44 | 28 |
| B00012 | garrison | 25.8 | 3.88 | 1.86 | 4.07 | 3.81 | 48 |
| B00013 | rally | 100.0 | 0.91 | 0.82 | 1.65 | 1.45 | 90 |
| B00014 | rally | 100.0 | 0.73 | 0.74 | 1.51 | 1.36 | 102 |
| B00015 | garrison | 14.6 | 6.84 | 0.95 | 1.93 | 1.88 | 14 |
| B00016 | rally | 100.0 | 0.29 | 0.68 | 1.47 | 1.67 | 238 |
| B00017 | garrison | 49.0 | 2.04 | 0.70 | 1.58 | 1.72 | 34 |
| B00018 | garrison | 14.3 | 6.98 | 2.00 | 4.17 | 3.89 | 29 |
| B00019 | garrison | 19.4 | 5.16 | 1.03 | 2.19 | 2.20 | 20 |
| B00020 | garrison | 38.9 | 2.57 | 0.44 | 0.97 | 1.32 | 17 |
| B00021 | garrison | 39.6 | 2.53 | 0.66 | 1.47 | 1.81 | 26 |
| B00022 | rally | 100.0 | 0.43 | 0.69 | 1.39 | 1.17 | 163 |
| B00023 | rally | 100.0 | 0.42 | 0.98 | 1.95 | 1.42 | 236 |
| B00024 | rally | 100.0 | 0.49 | 0.56 | 1.12 | 1.02 | 113 |
| B00025 | rally | 100.0 | 0.42 | 0.59 | 1.30 | 1.35 | 140 |
| B00026 | rally | 100.0 | 0.45 | 0.50 | 1.07 | 1.19 | 110 |
Note: def_k 1.0 multiplies the engine margin by 2.22 exactly (the garrison clock shrinks by 0.45; the rally clock is unchanged). With def_k 1.0 the engine margin is still 28 to 105 percent of the real one in the garrison wins (median about 60) and 147 to 507 percent in the rally wins.

TABLE 5. Kills per turn, thousands of casualties (real turns = Aisling S2 firings x 3)
| Battle | Real winner | Real turns | Real, rally | Real, garrison | Engine as is, rally | Engine as is, garrison | Engine def_k 1.0, garrison |
|---|---|---|---|---|---|---|---|
| B00002 | garrison | 12 | 53.5 | 134.0 | 103.7 | 61.4 | 139.7 |
| B00003 | garrison | 15 | 27.6 | 107.4 | 52.2 | 62.2 | 138.0 |
| B00004 | garrison | 9 | 66.0 | 197.8 | 260.5 | 107.1 | 234.1 |
| B00005 | garrison | 15 | 27.5 | 112.1 | 71.2 | 86.1 | 190.3 |
| B00006 | garrison | 21 | 35.3 | 86.1 | 101.1 | 77.0 | 163.0 |
| B00007 | garrison | 15 | 35.0 | 107.4 | 74.6 | 87.8 | 187.0 |
| B00008 | garrison | 15 | 53.1 | 118.7 | 127.5 | 95.6 | 202.2 |
| B00009 | rally | 66 | 28.1 | 24.6 | 110.0 | 70.5 | 141.1 |
| B00010 | garrison | 9 | 30.4 | 179.1 | 64.6 | 144.9 | 299.2 |
| B00011 | garrison | 21 | 34.6 | 82.4 | 68.6 | 44.9 | 98.5 |
| B00012 | garrison | 18 | 25.6 | 95.3 | 34.1 | 60.9 | 133.2 |
| B00014 | rally | 45 | 39.5 | 29.9 | 73.0 | 56.4 | 115.3 |
| B00017 | garrison | 21 | 34.6 | 82.4 | 78.2 | 63.9 | 144.1 |
| B00018 | garrison | 9 | 24.6 | 163.4 | 58.6 | 111.7 | 232.5 |
| B00019 | garrison | 15 | 15.9 | 106.4 | 80.1 | 106.3 | 226.6 |
| B00020 | garrison | 9 | 59.9 | 193.6 | 169.0 | 92.6 | 206.3 |
| B00021 | garrison | 21 | 15.7 | 75.5 | 44.5 | 55.4 | 124.3 |
| B00022 | rally | 42 | 35.7 | 18.8 | 42.6 | 36.5 | 73.6 |
| B00023 | rally | 60 | 30.8 | 12.8 | 35.3 | 34.6 | 69.1 |
| B00024 | rally | 48 | 37.7 | 19.1 | 67.8 | 38.9 | 77.7 |
| B00025 | rally | 60 | 30.8 | 13.1 | 40.1 | 23.9 | 52.2 |
| B00026 | rally | 69 | 26.8 | 12.1 | 43.1 | 21.5 | 46.4 |
Note: as is, the engine's rally kills 1.3 to 5.0 times its real rate in every garrison win, its garrison 0.46 to 1.0 times. B00015, B00016 have no turn counter; B00013 equals B00009.

TABLE 6. Winner's survivors, percent of its troops (engine: mean over 200 runs), and turns
| Battle | Real winner | Real survivors | Engine as is | Engine def_k 1.0 + T12 gate off + K_skill 1.0 | Real turns | Engine turns as is | Engine turns def_k 1.0 + T12 gate off + K_skill 1.0 |
|---|---|---|---|---|---|---|---|
| B00002 | garrison | 56.5 | 0.0 | 53.4 | 12 | 15 | 9 |
| B00003 | garrison | 77.3 | 47.5 | 81.1 | 15 | 27 | 10 |
| B00004 | garrison | 64.3 | 0.0 | 8.3 | 9 | 7 | 6 |
| B00005 | garrison | 77.4 | 48.4 | 78.4 | 15 | 20 | 9 |
| B00006 | garrison | 47.6 | 0.0 | 46.9 | 21 | 14 | 10 |
| B00007 | garrison | 71.3 | 46.9 | 75.3 | 15 | 19 | 9 |
| B00008 | garrison | 15.2 | 0.0 | 6.8 | 15 | 8 | 8 |
| B00009 | rally | 8.7 | 54.6 | 0.4 | 66 | 18 | 12 |
| B00010 | garrison | 85.3 | 74.8 | 88.9 | 9 | 12 | 5 |
| B00011 | garrison | 51.0 | 0.0 | 58.0 | 21 | 22 | 13 |
| B00012 | garrison | 74.2 | 67.9 | 86.7 | 18 | 29 | 11 |
| B00013 | rally | 8.7 | 32.5 | 0.0 | 66 | 22 | 12 |
| B00014 | rally | 27.5 | 47.0 | 0.0 | 45 | 25 | 16 |
| B00015 | garrison | 85.4 | 4.0 | 67.7 | none | 14 | 6 |
| B00016 | rally | 71.5 | 52.1 | 0.0 | none | 21 | 12 |
| B00017 | garrison | 51.0 | 0.0 | 61.1 | 21 | 20 | 10 |
| B00018 | garrison | 85.7 | 63.3 | 82.4 | 9 | 14 | 6 |
| B00019 | garrison | 80.6 | 15.7 | 67.1 | 15 | 17 | 6 |
| B00020 | garrison | 61.1 | 0.0 | 41.0 | 9 | 9 | 7 |
| B00021 | garrison | 60.4 | 0.0 | 58.3 | 21 | 19 | 10 |
| B00022 | rally | 57.5 | 53.9 | 0.0 | 42 | 36 | 23 |
| B00023 | rally | 58.5 | 0.5 | 0.0 | 60 | 54 | 25 |
| B00024 | rally | 50.7 | 62.2 | 2.2 | 48 | 27 | 22 |
| B00025 | rally | 57.6 | 57.9 | 0.0 | 60 | 47 | 29 |
| B00026 | rally | 54.9 | 65.8 | 0.0 | 69 | 44 | 31 |
Note: with the three items off, the garrison-win battles end in 5 to 13 engine turns against a real 9 to 21: the rate 168 clock was set with the 0.45 factor in place.

5. WHICH INGREDIENT FLIPS EACH IMPOSSIBLE BATTLE
- B00002 (rally Hank / Ursar / Viveca 1,607,662; garrison KRS Seigel / Karol / Aisling 1,476,648; 12 turns). Garrison lost 43.5 percent, real margin 2.30, engine 0.54. def_k 1.0 flips it (99); the rally's joiners off flips it too (100); T12 gate off alone 0. The garrison's Indomitable Wall 24 and Starfire 24 fired with 8 triggers each (TROOP_SKILL_COUNTERS) but are gated off at class average 11.9. Aisling S3: 4 firings, 60,005 Kills each, 43 percent of the garrison's Kills; the engine as is gives 445 per firing. Input: class counts from the three troop bars in screen order (ASSUMED Infantry, Lancer, Marksman; icons cropped).
- B00004 (rally RFJ Hank / Ursar / Viveca 1,779,812; garrison UNI Seigel / Estrella / Aisling 1,660,844; 9 turns). Garrison lost 35.7 percent, real margin 2.80, engine 0.38, the deepest squeeze of any battle. Never reproduced: def_k 1.0 gives 5, the best combination tried 42 (def_k 1.0 + T12 gate off + K_skill 1.0 + live firing). The engine's rally kills 260,500 per turn against a real 66,000 (3.9 times). The rally keeps its own Indomitable Wall 12 (Infantry average 12.0) while all three of the garrison's T12 skills, which fired in the report (Indomitable Wall 9, Meridian Phalanx 8, Starfire 14), are gated off (averages 11.6, 10.9, 11.7); Hendrik -25 and Ursar S2 -30 Defense act through the 1.32 Defense exponent; Hank S1 and Blanchette give +50 Lethality, Ursar S2 +30 more on Lancers and Marksmen. Aisling S3 is credited 656 Kills per firing against 80,646 in the report (39 percent of the garrison's Kills). Input: troop bars in screen order (ASSUMED). Check the bar icons before anything is built on this battle.
- B00006 (rally Seigel / Ursar / Viveca 1,809,100; garrison KRS 1,414,698; 21 turns). Garrison lost 52.4 percent, real margin 1.91, engine 0.60. def_k 1.0 flips it (99); rally's joiners off 100. The garrison's T12 is on in the engine (all classes 12.0), so the gate is not the issue here; the rally's Indomitable Wall 12, Meridian Phalanx 3, Starfire 4 are gated off. Aisling S3: 7 firings, 49,384 each, 55 percent of the garrison's Kills; engine 493.
- B00008 (rally Hank / Ursar / Viveca 1,779,812; garrison KRS 939,170; 15 turns). The closest real garrison win: garrison lost 84.8 percent, real margin 1.18, engine 0.40. def_k 1.0 gives 30.5 (possible, not called); best 66 (def_k 1.0 + K_skill 1.0 + procs off); rally's joiners off 56. Class counts of both sides are scaled from visible participants (335,436 of 939,170 garrison troops and 607,429 of 1,779,812 rally troops visible; ASSUMED representative).
- B00011 = B00017 (rally UNI Seigel / Ursar / Viveca 1,729,980; garrison RFJ Seigel / Estrella / Aisling 1,483,169; 21 turns). Garrison lost 49.0 percent, real margin 2.04, engine 0.56 (B00011 reading) and 0.70 (B00017 reading). def_k 1.0 flips both (99, 100). The garrison's Starfire 21 is gated off (Marksman average 11.9). The two captures are read differently (B00011: classes scaled from visible participants, 2 joiners a side; B00017: the composition screen, 4 and 3 joiners) and agree as is and at def_k 1.0; they disagree with the rally's joiners off (0 against 100).
- B00020 (rally Hank / Ursar / Viveca 1,742,720; garrison KRS 1,385,685; 9 turns). Garrison lost 38.9 percent, real margin 2.57, engine 0.44. def_k 1.0 gives 54; with the T12 gate off as well 83.5 (the garrison's Indomitable Wall 24 and Starfire 24 sit at class average 11.8); adding K_skill 1.0 gives 95.
- B00021 (rally Hank / Estrella / Viveca 1,584,820; garrison KRS 834,307; 21 turns). Garrison lost 39.6 percent, real margin 2.53, engine 0.66. def_k 1.0 flips it (100). The garrison's Indomitable Wall 24 and Starfire 24 are gated off (11.9). Aisling S3: 7 firings, 42,568 each, 54 percent of the garrison's Kills; engine 356. Rates: real garrison 75,500 casualties per turn and rally 15,700; engine as is 55,400 and 44,500, the rally 2.8 times too strong and the garrison at 0.73 of real.
- Joiners are a symmetric lever, not the cause: both sides' joiners off flips nothing (B00002 0.5); the rally's off flips B00002, B00006, B00017, B00021 to 100 but also flips 8 of the 9 rally wins to the loser; the garrison's off loses every called garrison win except B00010 (100) and B00018 (40.5).
- Constant against live firing is not the separating mechanism: live firing alone flips nothing, and with def_k 1.0 it behaves like def_k 1.0.

6. WHY THE ENGINE CALLS B00003, B00005, B00007, B00010, B00012, B00018, B00019
- They are the wide wins: the garrison lost 14.3 to 28.7 percent; real margins 3.48 to 6.98. The engine squeezes them like all the others (its margin is 20 to 48 percent of real) but they stay above 1: B00003 1.35, B00005 1.31, B00007 1.33, B00010 2.58, B00012 1.86, B00018 2.00, B00019 1.03 (a coin flip in the engine, 69.5 percent).
- What lifts them inside the engine: the garrison's T12 is ON in B00005 and B00007 (all three classes at 12.0) and in B00010, B00018, B00019 (Indomitable Wall 24 and Starfire 24 at 12.0), and only Meridian Phalanx 21 in B00003, while every rally's T12 is off. B00010, B00018 and B00019 faced the weakest rally panels of the set (Infantry Attack 3,860, 3,471, 3,471 percent against the garrisons' 4,116). B00012's RFJ garrison had the higher panel (Infantry Attack 4,628 against 4,050; Defense 4,301 against 3,721).
- They are called with too few survivors: as is the garrisons of B00003, B00005, B00007 keep 47 to 48 percent against 71 to 77 in the reports; with def_k 1.0, T12 gate off and K_skill 1.0 they keep 75 to 81.
- B00015, also a garrison win with a real margin of 6.84 (garrison lost 14.6 percent), is only 21 percent as is: its garrison's Viveca S2 fired 5 times for 308,605 Kills (51 percent of that side's Kills); the engine gives 1,740 per firing against 61,721.

7. THE SKILL AND PROC COUNTERS AGAINST THE ENGINE
Unit: a report's Kills are the enemy's losses plus injured. Losses plus injured are exactly 35.0 percent of casualties on all 50 sides (OBSERVED); visible participants' kills, scaled by the share of their side they cover (40 to 55 percent), come to 0.92 to 1.18 of the enemy's losses plus injured and only 0.25 to 0.46 of its casualties (SUPPORTED). The engine counts casualties, so engine numbers below are multiplied by 0.35.

TABLE 7. Share of each side's total Kills credited to one captain burst, percent (SKILLS.csv kills divided by the enemy's losses plus injured)
| Battle | Real winner | Rally burst | Rally share | Garrison burst | Garrison share |
|---|---|---|---|---|---|
| B00002 | garrison | Viveca S2 | 47 | Aisling S3 | 43 |
| B00003 | garrison | Viveca S2 | 57 | Aisling S3 | 51 |
| B00004 | garrison | Viveca S2 | 35 | Aisling S3 | 39 |
| B00005 | garrison | Viveca S2 | 44 | Aisling S3 | 49 |
| B00006 | garrison | Viveca S2 | 36 | Aisling S3 | 55 |
| B00007 | garrison | Viveca S2 | 53 | Aisling S3 | 54 |
| B00008 | garrison | Viveca S2 | 57 | Aisling S3 | 47 |
| B00009 | rally | Viveca S2 | 48 | Aisling S3 | 54 |
| B00010 | garrison | Viveca S2 | 49 | Aisling S3 | 40 |
| B00011 | garrison | Viveca S2 | 35 | Aisling S3 | 48 |
| B00012 | garrison | Aisling S3 | 59 | Aisling S3 | 45 |
| B00014 | rally | Aisling S3 | 52 | Aisling S3 | 44 |
| B00015 | garrison | Viveca S2 | 0 | Viveca S2 | 51 |
| B00016 | rally | Viveca S2 | 36 | Viveca S2 | 0 |
| B00018 | garrison | Viveca S2 | 30 | Aisling S3 | 48 |
| B00019 | garrison | Viveca S2 | 14 | Aisling S3 | 49 |
| B00020 | garrison | Viveca S2 | 21 | Aisling S3 | 41 |
| B00021 | garrison | Viveca S2 | 35 | Aisling S3 | 54 |
| B00022 | rally | Aisling S3 | 35 | Aisling S3 | 51 |
| B00023 | rally | Aisling S3 | 35 | Aisling S3 | 40 |
| B00024 | rally | Aisling S3 | 50 | Aisling S3 | 38 |
| B00025 | rally | Aisling S3 | 28 | Aisling S3 | 41 |
| B00026 | rally | Aisling S3 | 33 | Aisling S3 | 41 |
Note: B00015's rally Viveca S2 and B00016's garrison Viveca S2 never fired (0 triggers).

TABLE 8. One firing as a share of its own side's average Kills per turn (report: Kills per firing / side Kills per turn; engine as is: the same quantities inside the engine). Ranges over the battles where both exist.
| Burst or proc | Wording | Report, low | Report, high | Engine as is, low | Engine as is, high |
|---|---|---|---|---|---|
| Aisling S3 (20 winning sides) | extra damage against all enemy troops, every 3 turns | 0.85 | 1.64 | 0.014 | 0.030 |
| Aisling S3 (8 losing sides) | same | 2.05 | 4.13 | 0.008 | 0.024 |
| Viveca S2 (rallies, 15 battles) | 20 percent chance to deal extra damage to all enemy troops | 1.14 | 3.12 | 0.035 | 0.055 |
| Ursar S3 (13 battles) | Lancers deal 100 percent extra damage every 2 attacks | 0.05 | 0.24 | 0.011 | 0.026 |
| Crystal Gunpowder (12 sides, B00002-B00007) | troop proc, 30 percent chance of 50 percent more damage, not scaled by K_skill | 0.14 | 0.31 | 0.15 | 0.24 |
Note: hero packets scale linearly with K_skill, so at face value the engine's hero rows are 6.67 times larger: Ursar S3 0.07 to 0.17 (right), Viveca S2 0.23 to 0.37 (4 to 10 times short), Aisling S3 0.09 to 0.20 (8 to 20 times short). The troop proc is already in proportion.

TABLE 9. Aisling S3, the garrison's captain: Kills per firing
| Battle | Report firings | Report | Engine as is | Engine K_skill 1.0 | Engine def_k 1.0 + K_skill 1.0 + every-class bursts | Report divided by engine as is | Report divided by the last engine column |
|---|---|---|---|---|---|---|---|
| B00002 | 4 | 60,005 | 445 | 3,312 | 24,426 | 135 | 2.46 |
| B00003 | 5 | 57,880 | 417 | 2,772 | 21,121 | 139 | 2.74 |
| B00004 | 3 | 80,646 | 656 | 4,353 | 34,659 | 123 | 2.33 |
| B00005 | 5 | 57,721 | 740 | 4,573 | 33,759 | 78 | 1.71 |
| B00006 | 7 | 49,384 | 493 | 3,235 | 33,305 | 100 | 1.48 |
| B00007 | 5 | 61,362 | 749 | 4,557 | 28,567 | 82 | 2.15 |
| B00008 | 5 | 58,624 | 813 | 5,548 | 34,176 | 72 | 1.72 |
| B00010 | 3 | 75,945 | 1,312 | 8,969 | 52,317 | 58 | 1.45 |
| B00011 | 7 | 41,877 | 308 | 2,114 | 22,312 | 136 | 1.88 |
| B00012 | 6 | 45,076 | 298 | 2,140 | 22,654 | 151 | 1.99 |
| B00017 | 7 | 41,877 | 338 | 2,466 | 24,336 | 124 | 1.72 |
| B00018 | 3 | 83,201 | 1,125 | 7,300 | 40,391 | 74 | 2.06 |
| B00019 | 5 | 55,286 | 1,127 | 6,756 | 36,808 | 49 | 1.50 |
| B00020 | 3 | 84,035 | 800 | 5,540 | 31,000 | 105 | 2.71 |
| B00021 | 7 | 42,568 | 356 | 2,647 | 23,060 | 120 | 1.85 |

TABLE 10. Viveca S2 (the rally's captain; B00015 the garrison's): Kills per firing
| Battle | Report firings | Report | Engine as is | Engine K_skill 1.0 | Engine def_k 1.0 + K_skill 1.0 + every-class bursts | Report divided by engine as is | Report divided by the last engine column |
|---|---|---|---|---|---|---|---|
| B00002 | 5 | 21,285 | 1,642 | 11,466 | 29,110 | 13 | 0.73 |
| B00003 | 4 | 20,752 | 655 | 4,476 | 28,567 | 32 | 0.73 |
| B00004 | 1 | 72,028 | 3,194 | 24,503 | 99,048 | 23 | 0.73 |
| B00005 | 3 | 20,961 | 1,105 | 7,245 | 39,429 | 19 | 0.53 |
| B00006 | 4 | 23,581 | 1,710 | 12,305 | 40,387 | 14 | 0.58 |
| B00007 | 4 | 24,353 | 1,064 | 7,148 | 23,602 | 23 | 1.03 |
| B00008 | 6 | 26,490 | 2,027 | 11,158 | 28,018 | 13 | 0.95 |
| B00010 | 2 | 23,322 | 798 | 5,079 | 13,781 | 29 | 1.69 |
| B00011 | 3 | 29,731 | 1,266 | 7,598 | 32,814 | 23 | 0.91 |
| B00015 | 5 | 61,721 | 1,740 | 11,897 | 89,024 | 35 | 0.69 |
| B00017 | 3 | 29,731 | 1,487 | 8,494 | 45,245 | 20 | 0.66 |
| B00018 | 2 | 11,588 | 778 | 4,898 | 13,576 | 15 | 0.85 |
| B00019 | 1 | 11,476 | 1,267 | 7,443 | 18,987 | 9 | 0.60 |
| B00020 | 1 | 38,995 | 2,499 | 12,680 | 46,171 | 16 | 0.84 |
| B00021 | 3 | 13,668 | 722 | 5,156 | 12,978 | 19 | 1.05 |
Note: the every-class column is a diagnostic reading of the wording, not a fit. It lands Viveca S2 at 0.53 to 1.69 of the reports (median 0.73) and leaves Aisling S3 short by 1.45 to 2.74 (median 1.88), about the size of Aisling S2's +150 percent on the same turn (times 2.5): the lab's open hypothesis that S2 is a boost on its turn that also lifts S3 (GAME_RULES 6v, lab engine note). As a verdict switch the every-class reading changes little (B00023 37 to 77 with K_skill 1.0; B00024 29.5 to 47 with def_k 1.0, T12 gate off, K_skill 1.0).

Ursar S3 (rally) Kills per firing, report against engine as is and at K_skill 1.0: B00002 1,049 / 509 / 3,431; B00006 2,765 / 533 / 3,241; B00011 2,962 / 493 / 3,096; B00020 3,964 / 956 / 6,929 (full table in skilltables_kills.md: report divided by engine 2 to 6 at 0.15, 0.2 to 1.0 at face value).
Crystal Gunpowder Kills per trigger, report against engine as is: rally B00002 4,044 / 8,752, B00004 4,775 / 16,830; garrison B00002 14,680 / 4,428, B00004 15,537 / 5,595. The absolute gaps follow the engine's mis-rated side output (the rally over-credited, the garrison held down by def_k); relative to its side's turn the proc is in proportion (Table 8).

TABLE 11. Kills per troop by class, all visible participant rows of the 25 reports
| Class | Troops | Kills | Kills per troop |
|---|---|---|---|
| Infantry | 15,085,297 | 518,799 | 0.034 |
| Lancer | 1,941,141 | 338,606 | 0.174 |
| Marksman | 9,793,386 | 5,465,108 | 0.558 |
Note: per side, Marksman kills per troop divided by Infantry's: median 18.1 (49 sides, range 2.3 to 28.3). The engine as is: median 3.9 (50 sides, range 2.0 to 10.1); with def_k 1.0, T12 gate off, K_skill 1.0: 5.1. The kernel itself gives a Marksman 1.76 times an Infantry per troop against the same target (B00021 garrison stats). Part of the report ratio can be battle structure (the Infantry front dies first); the size of the gap is OPEN.

8. THE T12 GATE AGAINST THE REPORTS' OWN COUNTERS
TABLE 12. T12 skills that fired in the reports but are switched off by construct.t12_levels (counters exist for B00002-B00007 only)
| Battle | Side | Skill | Level | Triggers | Class average tier given to the engine | Engine |
|---|---|---|---|---|---|---|
| B00002 | rally | Indomitable Wall | 7 | 4 | 11.6 | off |
| B00002 | rally | Meridian Phalanx | 4 | 2 | 11.2 | off |
| B00002 | rally | Starfire | 12 | 5 | 11.6 | off |
| B00002 | garrison | Indomitable Wall | 24 | 8 | 11.9 | off |
| B00002 | garrison | Starfire | 24 | 8 | 11.9 | off |
| B00003 | rally | Indomitable Wall | 8 | 3 | 11.5 | off |
| B00003 | rally | Meridian Phalanx | 3 | 1 | 11.3 | off |
| B00003 | rally | Starfire | 3 | 1 | 11.3 | off |
| B00003 | garrison | Indomitable Wall | 24 | 8 | 11.9 | off |
| B00003 | garrison | Starfire | 23 | 8 | 11.9 | off |
| B00004 | rally | Meridian Phalanx | 7 | 3 | 11.5 | off |
| B00004 | rally | Starfire | 10 | 4 | 11.9 | off |
| B00004 | garrison | Indomitable Wall | 9 | 3 | 11.6 | off |
| B00004 | garrison | Meridian Phalanx | 8 | 3 | 10.9 | off |
| B00004 | garrison | Starfire | 14 | 6 | 11.7 | off |
| B00005 | rally | Indomitable Wall | 6 | 3 | 11.7 | off |
| B00005 | rally | Meridian Phalanx | 3 | 1 | 11.4 | off |
| B00005 | rally | Starfire | 6 | 4 | 11.7 | off |
| B00006 | rally | Indomitable Wall | 12 | 5 | 11.7 | off |
| B00006 | rally | Meridian Phalanx | 3 | 1 | 11.2 | off |
| B00006 | rally | Starfire | 4 | 2 | 11.5 | off |
| B00007 | rally | Indomitable Wall | 9 | 4 | 11.8 | off |
| B00007 | rally | Meridian Phalanx | 4 | 2 | 11.5 | off |
| B00007 | rally | Starfire | 4 | 2 | 11.7 | off |
Note: kept on by the gate: B00003 garrison Meridian Phalanx 21, B00004 rally Indomitable Wall 12, and all three skills of the B00005, B00006, B00007 garrisons. Every level-24 row shows 8 triggers and the level-21 rows 7: the trigger count is the number of contributing members (SUPPORTED). Removing the gate alone flips no garrison win because it gives more back to the rallies (B00019 69.5 to 34.5; rally win B00023 9 to 100, its rally's Meridian Phalanx 21 and Starfire 21 sit at averages 11.7 and 11.9).

9. THE RALLY WINS: WHAT def_k IS STANDING IN FOR
- As is the engine calls 7 of the 9 rally wins at 100 percent (B00013 91.5, B00023 9.0), and in B00022, B00024, B00025, B00026 its rally survivors land near the reports (53.9, 62.2, 57.9, 65.8 against 57.5, 50.7, 57.6, 54.9). That works only because def_k holds every garrison down: without it the losing garrisons of B00022-B00026 kill 46,400 to 77,700 casualties per turn in the engine against a real 12,100 to 19,100, while the KRS / UNI garrisons in the garrison wins really killed 75,500 to 197,800.
- So without def_k the engine under-rates the garrisons that won and over-rates the garrisons that lost: a battle-by-battle error, not a role error. A role factor cannot fix it.
- Differences between the two groups that the engine weighs weakly or not at all, all OPEN as causes: (a) Infantry share and Infantry killing power: Marty's garrisons in B00022-B00026 were 55 to 77 percent Infantry (composition counts), and the reports' class rows give Infantry about 1/18 of a Marksman's kills per troop against the engine's 1/4; (b) on all 8 distinct losing sides with an Aisling captain her S3 fired fewer times than her S2 (B00009 10 against 22, B00012 4 against 6, B00014 13 against 15, B00022 6 against 14, B00023 7 against 20, B00024 9 against 16, B00025 6 against 20, B00026 9 against 23), while S3 equals S2 on all 20 distinct winning Aisling sides; that burst carries 38 to 54 percent of a garrison's Kills, and the engine fires it to the end; (c) the size and class spread of the "all enemy troops" bursts (section 7); (d) duration: the rally wins lasted 42 to 69 turns, and Starfire ramps by 0.5 percent per level every 5 turns without limit in the engine.

NOTES
- Real turns = Aisling S2 firings x 3 (she fires on turns 3, 6, 9: MEASURED cadence); the battle may run up to 2 turns past the last firing (ASSUMED).
- Real margins are report totals (OBSERVED) read through the engine's constant-rate race (ASSUMED frame). Under a live-count reading the lopsided battles would show smaller margins.
- Engine per-firing burst sizes are means of 20 runs (200 for the every-class column) from engine battles that may themselves have the wrong winner; per-firing size depends mainly on the firing stack and its target.
- Joiners: the engine uses the first four identified joiner flags in screen order (95 of 279 joiners unidentified; ASSUMED). All expedition skills at level 5 (README: confirmed by Martin).
- B00009 = B00013 and B00011 = B00017 are counted once in every range and in the correlation.

CLAIMS
[P1] (OBSERVED (engine code)) The production turn engine is a constant-rate race: every class fires with its starting headcount until that class is wiped, so each side kills at a constant rate and the shorter clock wins.
    evidence: pvp_turn_engine._damage_for: fire_blend = 1.0 when p['fire_mode'] == 'start', n_eff = n + 1.0 x (n0 - n) = n0 while the stack is alive; TURN_PARAMS fire_mode 'start'.
[P2] (OBSERVED (engine code); the factor itself FITTED) def_k 0.45 multiplies every garrison damage packet: normal attacks, hero bursts and troop procs.
    evidence: simulate_turns: def_scale = rate x def_k; _base_packets('defender', ..., def_scale); skill packets use scale = def_scale for defender skills. TURN_PARAMS comment: 'FITTED, not measured (a suspect attacker-bias fudge, GAME_RULES.md s.4)'.
[P3] (OBSERVED totals + engine diagnostic; constant-rate reading of the totals ASSUMED) Called garrison wins are the wide ones (garrison lost 14.3-28.7 percent, real race margin 3.48-6.98); impossible ones the narrow ones (35.7-84.8 percent, margin 1.18-2.80). The engine's margin is 14-48 percent of the real one in every garrison win.
    evidence: SIDE_TOTALS.csv troops and survivors; clocks_main.json (one-sided clocks, 20 runs): e.g. B00021 real 2.53 engine 0.66, B00004 real 2.80 engine 0.38, B00010 real 6.78 engine 2.58.
[P4] (OBSERVED (engine diagnostic, not a game fact)) def_k 1.0 is the main single ingredient: B00002 99, B00006 99, B00011 99, B00017 100, B00021 100, B00020 54, B00008 30.5, B00004 5 percent of 200 runs.
    evidence: variants_main.json variant B (n 200, seed 4471, params engine turn + def_k 1.0).
[P5] (OBSERVED (engine diagnostic)) The rally wins do not survive def_k 1.0 (all nine at 0-3 percent), and no def_k from 0.45 to 1.0 makes every battle possible: at least five battles sit at or below 2.5 percent at every tested value; B00023 is 0 from 0.55 up and B00004 never exceeds 5.
    evidence: variants_main.json B; variants_extra.json K0.55, K0.65, K0.75, K0.85, K0.95 (Table 3).
[P6] (OBSERVED (engine diagnostic); real-margin frame ASSUMED) The engine is too flat: its race margin moves about 30 percent as much as the real one (slope of log engine margin on log real margin 0.27 as is, 0.29 def_k 1.0, 0.31 def_k 1.0 + T12 gate off + K_skill 1.0; rank correlation 0.50-0.68; 23 distinct battles). Real margins span 0.29-6.98, engine 0.38-2.58. def_k only shifts the line.
    evidence: clocks_main.json against SIDE_TOTALS.csv.
[P7] (OBSERVED) The class-average T12 gate is contradicted by the reports: 24 T12 counter rows in B00002-B00007 show the skill firing on sides whose class average is 10.9-11.9, and construct.t12_levels switches all of them off (B00002 garrison Indomitable Wall 24 and Starfire 24 with 8 triggers each at 11.9; B00004 garrison Indomitable Wall 9, Meridian Phalanx 8, Starfire 14 at 11.6, 10.9, 11.7).
    evidence: TROOP_SKILL_COUNTERS.csv against build() tiers; construct.t12_levels: levels[...] = t12_stack if q.tier >= 12 else 0.
[P8] (SUPPORTED) A T12 counter's trigger count is the number of contributing members: every level-24 row shows 8 triggers and level-21 rows 7.
    evidence: TROOP_SKILL_COUNTERS.csv B00002-B00007.
[P9] (OBSERVED (engine diagnostic)) Removing the T12 gate alone flips no garrison win; it hands the rallies their T12 back (B00019 69.5 to 34.5; rally win B00023 9 to 100). With def_k 1.0 it helps B00020 (54 to 83.5) and B00004 (5 to 10.5) and hurts B00008 (30.5 to 14).
    evidence: variants C and BC.
[P10] (SUPPORTED (the 35.0 percent split OBSERVED)) A report's Kills are the enemy's losses plus injured, which are 35.0 percent of casualties on every side.
    evidence: SIDE_TOTALS.csv: (losses + injured) / (troops - survivors) = 0.3500-0.3501 on all 50 sides; visible participants' kills scaled by coverage (40-55 percent) = 0.92-1.18 of enemy losses plus injured, 0.25-0.46 of enemy casualties; TURN_PARAMS K_skill note.
[P11] (OBSERVED (Kills unit SUPPORTED)) One captain burst carries 14-59 percent of its side's Kills in every report; Aisling S3 carries 39-55 percent of the garrison's Kills in every garrison win with an Aisling captain.
    evidence: SKILLS.csv kills divided by the enemy's losses plus injured (Table 7): e.g. B00006 Aisling S3 345,687 of 633,200; B00003 Viveca S2 83,008 of 145,066.
[P12] (OBSERVED + engine diagnostic) Relative to its own side's average Kills per turn, one firing of Aisling S3 is worth 0.85-1.64 turns on winning sides and one Viveca S2 firing 1.14-3.12 turns in the reports; the engine as is gives 0.014-0.030 and 0.035-0.055. At face value (K_skill 1.0) they are still 8-20 and 4-10 times short.
    evidence: skillkills.json (20 runs) and clocks_main.json against SKILLS.csv and SIDE_TOTALS.csv (Table 8).
[P13] (OBSERVED + engine diagnostic) The single-target burst Ursar S3 is right at face value (report 0.05-0.24 of a side's turn, engine at K_skill 1.0 0.07-0.17), and the troop proc Crystal Gunpowder is already in proportion (report 0.14-0.31, engine 0.15-0.24). The under-credit sits on the two bursts worded 'all enemy troops'. No single K_skill fits all three hero bursts.
    evidence: Table 8; skillkills.json.
[P14] (MEASURED) Lab: Aisling's burst is its stated percent of a normal Marksman event at face value (8.0 Kills per full firing = 24 percent at level 3).
    evidence: GAME_RULES.md 6v, 2026-10-07/08 block.
[P15] (OPEN (hypothesis from wording, ADOPTED reading; nothing fitted)) Every-class reading of the 'all enemy troops' bursts (diagnostic): with def_k 1.0 and face value it puts Viveca S2 at 0.53-1.69 of the reports per firing (median 0.73) and leaves Aisling S3 1.45-2.74 short (median 1.88), about Aisling S2's +150 percent on the same turn.
    evidence: variants_svar.json (BES bursts, 200 runs) against SKILLS.csv; hero_skills.json wording.
[P16] (OBSERVED (engine diagnostic); lab law MEASURED) The production kernel's effective exponents at SvS panels are Attack 1.00, Lethality 1.00, Health 1.02, Defense 1.32; the lab product law has all four at 1.
    evidence: exponents.py (one stat x1.25 on B00021's built units); GAME_RULES 6v verdict.
[P17] (OBSERVED (visible participants ASSUMED representative) + engine diagnostic) Marksmen kill about 18 times an Infantry per troop in the reports (per-side median, 49 sides; totals 0.558 against 0.034); the engine gives 3.9 as is, and its kernel 1.76 per troop against the same target.
    evidence: PARTICIPANT_CLASS_ROWS.csv; classkills.json; exponents.py.
[P18] (OBSERVED (engine diagnostic)) With def_k 1.0, T12 gate off and K_skill 1.0 the engine reproduces the garrison's survivors within 5 points in B00002, B00003, B00005, B00006, B00007, B00010, B00018, B00021, ends those battles in 5-13 turns against a real 9-21, and loses every rally win (best 47 percent).
    evidence: variants_extra.json BCE; Table 6.
[P19] (OBSERVED + engine diagnostic) As is, the engine lands the rally survivors of B00022, B00024, B00025, B00026 near the reports only because def_k holds the garrison down; without it the losing garrisons of B00022-B00026 kill 46,400-77,700 casualties per turn against a real 12,100-19,100.
    evidence: Table 6 (53.9, 62.2, 57.9, 65.8 against 57.5, 50.7, 57.6, 54.9); Table 5.
[P20] (OBSERVED; mechanism OPEN) On all 8 distinct losing sides with an Aisling captain her S3 fired fewer times than her S2; on all 20 distinct winning Aisling sides S3 equals S2. The engine fires S3 every 3 turns to the end.
    evidence: SKILLS.csv: B00009 10/22, B00012 4/6, B00014 13/15, B00022 6/14, B00023 7/20, B00024 9/16, B00025 6/20, B00026 9/23 (S3/S2); pvp_turn_engine._trigger_count_for_skill.
[P21] (OBSERVED (engine diagnostic)) Joiners are a symmetric lever in the engine, not the cause: both sides off flips nothing; the rally's off flips B00002, B00006, B00017, B00021 to 100 but also 8 of 9 rally wins; the garrison's off loses every called garrison win except B00010 and B00018.
    evidence: variants D, Dr, Dg.
[P22] (OBSERVED (engine diagnostic)) Live-count firing instead of start-strength firing changes no verdict alone or with def_k 1.0; it does not separate the two groups.
    evidence: variants_lvar.json L, BL, BCEL.
[P23] (OBSERVED (catalog); which pile it belongs to OPEN) Karol S2 is stored as enemy Damage Taken +25 (Infantry) and +30 (Lancer) while its wording is damage dealt to those classes; alone the two are equal, beside other damage-dealt rows they are not (x1.875 against x1.70 beside Aisling S1 and one Jessie under the lab's additive pile).
    evidence: catalog rows via pvp_turn_engine._hero_rows; hero_skills.json Karol skill_2; LAB_FINDINGS_REGISTER row 4.
[P24] (MEASURED (lab) / OBSERVED (engine code)) Production multiplies damage-dealt increases (two Jessies x1.5625) while the lab measured damage-dealt rows adding in one pile (x1.50); 191 rallies with two or three Jessies get 5-16 percent extra.
    evidence: TURN_PARAMS modifier_stacking comment ('increases still multiply, unmeasured'); LAB_FINDINGS_REGISTER_2026-10 row 4 (MEASURED, G04, G08, M03); ledger B00021 rally Marksman DD 1.581 = 1.25 x 1.15 x 1.10.
[P25] (OBSERVED) B00002 is 0 of 200 as is and 1 of 200 with no joiners; the earlier '2 of 200' was rounding.
    evidence: engine_replay_results.json B00002 prod 0.0, prod_nojoin 0.005; rerun through api.predict gives the same.

OPEN
Is there any rally-versus-garrison role factor in the game at all? GAME_RULES 4 says resolution is simultaneous with no first strike, and the Type-1 lab fits without one, but rally against garrison with reinforcers has never been tested; the production engine's def_k 0.45 is the only thing that makes the 9 rally wins come out.
Why does a losing Aisling's S3 stop before her S2 (8 of 8 losing sides) while it equals S2 on all 20 winning sides, and what does the game count as an S3 firing?
How big is an 'against all enemy troops' burst at army scale, and how does it split over the enemy classes? In the reports one Aisling S3 firing is worth 0.85-1.64 turns of the garrison's average Kills and carries 39-55 percent of its Kills; does Aisling S2's +150 percent lift the S3 burst on the same turn?
How much does an Infantry troop really kill against a Marksman at matched stats? The reports' class rows say about 1/18; the engine says about 1/2 to 1/4. Is the gap per-troop power or battle structure (the Infantry front dies first)?
Why did the RFJ garrisons of B00014, B00016 and B00022-B00026 (and the KRS garrison of B00009) kill only 12,100-29,900 casualties per turn while the KRS and UNI garrisons in the garrison wins killed 75,500-197,800?
Does a T12 skill on a mixed-tier side act at exactly the recorded summed level? The counters show it fires; the size is untested.
Which pile does Karol S2 belong to: damage dealt (its wording, which adds with Aisling S1 and Jessie in the lab's measured pile) or the enemy's damage taken (the catalog)?
Input checks before any theory: B00004's troop-bar class order (icons cropped), the true class counts of B00008 and B00011 (scaled from visible participants), and a report with every participant of one side visible to confirm that Kills = enemy losses plus injured.

TESTS
Role swap: is there a garrison factor?: Two accounts X and Y with recorded, repeatable armies built to avoid procs (no Lancers, so no Ambusher or Crystal Lance; troops below FC3, so no Crystal Shield or Gunpowder; captains with passive stat skills only, or none; no joiners; no pets). Battle 1: X rallies (alone or with one fixed member) against Y's garrison (Y plus one fixed reinforcer). Battle 2: the same armies with the roles swapped. Read both sides' Kills and casualties and a turn counter.
   if hypothesis: A role factor like def_k 0.45 exists: the same army inflicts about 0.45 times as many casualties per turn when it garrisons as when it rallies, and the rallying side does far better in both battles.
   if not: Casualties per turn follow the army, not the role: battle 2 is the mirror image of battle 1 (the stronger army wins both with the casualty totals swapped). def_k must then go with nothing replacing it as a role term.
Aisling S3 on a losing side: An Aisling-led side built to lose a Type-1 battle whose class wipe turns can be computed (for example an Infantry front plus Marksmen against a clearly stronger enemy); read Aisling S2 and S3 firing counts and compare with the turn each of her classes is wiped.
   if hypothesis: S3 depends on something the loser loses before the end (for example its Infantry front or her own Marksmen): S3 stops at the firing just before that event while S2 keeps counting to the end, as on all 8 losing SvS sides.
   if not: S3 equals S2 to the last turn; the SvS gap is then a counting artefact (for example S3 counted only when it kills) and not a lost burst.
Spread and size of 'all enemy troops' bursts: Aisling captain with known S2 and S3 levels against (a) an all-Infantry target and (b) a three-class target of the same total with the same Infantry front; read S3 Kills per firing and the target's per-class casualty rows. Repeat (b) with another Aisling whose S2 level differs but S3 is the same.
   if hypothesis: The burst hits every enemy class: in (b) Lancers and Marksmen lose troops while the Infantry still stands and S3 Kills per firing exceed (a); if S2 lifts S3, S3 per firing scales with (1 + S2 percent) between the two Aislings. (Production predicts one front packet of 0.06 of a Marksman hit, Infantry only.)
   if not: (a) and (b) give the same S3 Kills per firing, only the Infantry dies until it is wiped, and S3 equals the stated percent of a normal Marksman event whatever S2's level (the lab's face-value reading); the 0.85-1.64 turns per firing seen in the SvS would then need another explanation.
Infantry against Marksman killing power: Two Type-1 attackers identical except for class: N Infantry against N Marksmen, same tier and panel percentages, no hero skills, same defender; read the defender's casualties per turn (or the wipe clock). Check the lab engine's measured class tables first, they may already answer it.
   if hypothesis: Per-troop power gap: the Marksman attacker kills roughly 10-18 times as much per troop, as the reports' class rows suggest (0.558 against 0.034 Kills per troop).
   if not: The ratio is near the engine's (about 1.8 times at B00021 stats): the reports' gap then comes from battle structure (the Infantry front dies first and fires for fewer turns), and the class constants are not the cause.
T12 on a mixed-tier side: A rally in which only some members hold T12 Infantry (Indomitable Wall level L read from the report, for example 9) against a fixed Type-1 garrison; compare the garrison's casualties inflicted in turns 1-5 with turns 6-10, with no other timed effects in play.
   if hypothesis: The recorded level applies whatever the class average: the garrison's damage is 0.6 percent x L lower in turns 1-5 (5.4 percent at L 9) and steps back up on turn 6.
   if not: The class-average gate is right: no step at turn 6 (already unlikely, since the reports' counters show the skill firing on Lv 11.x sides).
Crystal Gunpowder size: FC5 or higher Marksmen (Crystal Gunpowder II) against a fixed target with no hero bursts; read the Crystal Gunpowder row's Kills per trigger and the side's normal Kills per turn.
   if hypothesis: The engine's proc is right in proportion: one trigger is worth about 0.15-0.24 of the side's turn (0.5 of a Marksman event plus Flame Charge's 37.5 percent), as both the engine and the reports (0.14-0.31) show.
   if not: A different size: the engine's troop-proc model needs revisiting (the SvS gives no sign of this; listed as a control for the burst tests).
Input and unit checks (no battle needed): Read B00004's three troop-bar class icons; find the composition screens of B00008 and B00011 if they exist; find one report in which every participant of one side is visible and sum that side's Kills.
   if hypothesis: If B00004's bars are not Infantry, Lancer, Marksman in screen order, its counts change and so may its verdicts; the full-side Kills sum equals the enemy's losses plus injured.
   if not: B00004's order holds and it remains a genuine engine miss; if the Kills sum equals all enemy casualties instead, every burst share in Table 7 shrinks to 35 percent of its value (still 5-21 percent of a side's casualties from one burst).