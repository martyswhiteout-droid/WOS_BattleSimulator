# Stage 8R / R2: every hero through the measured channels (builder report, 2026-10-02; eval-R2 conditions applied)

Worktree `agent-a38883ac0913ae879`, rebased onto `38e5c59` (R4b: army-scale rows, RELATIVE ONLY status). Uncommitted. Not wired: no router answer and no app path changes. The channels are reached only through `adapters.battle_from_corpus(row, channels=True)` / `battle_from_matchup(m, channels=True)`.

## 1. Files

| file | change |
|---|---|
| `lab_engine/heroes.py` | **new.** The skill definitions are the army engine's; this file adds the level ladders, the measured overrides, the packets, the provenance and the spec builders. |
| `lab_engine/engine.py` | `Options.seed`; `kit["hero_channels"]` builds `heroes.Channels` per battle. The passive stat rows are folded into the effective stats at set-up. Per turn, each dealer stack's damage is multiplied by its class's channel factor; paused classes deal nothing; packets are added. No jump with channels (every turn stepped, the mop-up phase included); `until_wiped` with channels is refused. A packet that fires in the mop-up phase is flagged, not dropped silently. `Result.hero_triggers` counts each skill's fire events. |
| `lab_engine/adapters.py` | `channels=` / `frozen_captains=` options; the default paths are unchanged. |
| `lab_engine/provenance.py` | two rule statuses: `STRUCTURAL` (grade derived) and `MISENCODED` (grade assumed). |
| `stage8r_scoreboard.py` | new sections [9] and [9b], printed after the existing ones; R4b's RELATIVE ONLY rows are skipped there as in the rest of the scoreboard. |
| `test_lab_engine_r2.py` | 23 tests. |

## 2. What is reused, and what is added

The army engine (`wos_sim/pvp_turn_engine.py`) supplies everything below, called rather than copied:

- **Catalog rows and context filter:** `_hero_rows`.
- **SkillDef:** `_make_hero_skill` decides passive, damage-bearing, cadence and first fire at N.
- **Triggers:** `_trigger_count_for_skill` handles turn cadences, own-class strike counters, side attack events, received hits and chance rolls.
- **Status rules:**
  - `_status_key` / `_add_active_effect`: copies share one status, and a re-fire refreshes the window.
  - `_effect_procced_classes`: a per-attack chance effect belongs to the classes that rolled.
- **Channel accounting:** `_Mods`, `_apply_row_to_mods`, `_apply_per_attack_row_to_mods`, `_stat_multiplier`, `dd_factor`, `dt_factor`, `_cut_split`.
- **Packet rows and next-attack curses:** `_row_is_direct_damage_for_skill`, `_is_next_attack_dt_row`.

**Re-encoded, not called (eval-R2 MINOR):** three pieces repeat army-engine logic with a change.
- `Channels.packets` repeats the row selection of `_skill_packets`, because the army function computes the damage with its own formula.
- `Channels.instant_dt` repeats `_instant_target_dt` on the level rows.
- `Channels._add_effect` re-implements `_add_active_effect`, with one change: the shared status keeps the highest level.

The cut window deliberately starts on the trigger turn, not on the army engine's `_effect_start_turn` (PRESUMED, the lab kit's reading).

Added in `heroes.py`:

- **Levels.**
  - A row's level-L value is `ladder[L-1]`, from the hero's own skill text (`hero_skills.json`). The ladder used is the one whose last entry equals the row's level-5 value; when several match, the attribute named before the ladder decides.
  - Chance ladders are the ones followed by "chance".
  - The SkillDef keeps the level-5 rows, so the army classification never changes with the level; only the applied value does.
  - An unrecorded level means level 5, flagged **ASSUMED**.
- **Measured overrides.**
  - Ahmose S1 first trigger turn 4 (`stage6_lab_kits.SKILLS`; the army engine uses 5). Its window is the trigger turn and the next (PRESUMED).
  - The STAGE7A §4.2 roll streams: Lloyd S3 and Gisela S2/S3 per turn; Gregory S2 and Rufus S3 per attack event.
- **Shared status level.** A status shared by copies carries the highest level that fired; the army engine keeps the newest copy. This is ADOPTED: L2 captain + 2 × L1 joiners = the L2 captain alone (705) fits "highest level" and "the captain's level wins" alike. The deciding test is an L1 captain with an L2 joiner.
- **Packets.** Skill % × that stack's law rate onto the target, in the SKILLS channel, with no K_skill. They pool like the attack.

## 3. Channels and their statuses

| channel | rule applied | status |
|---|---|---|
| stat increase | one pile per (side, class, stat), face value, multiplying the panel | MEASURED for a captain's passive Health; ADOPTED for A/D/L, joiners, copies and timed rows |
| widget | special pile, only when not in the panel; corpus and final panels carry it, so it is not applied | MEASURED (s.6t) |
| stat cut / self-penalty | one divisor 1/(1+Σ) | ADOPTED (Test E) |
| damage-taken cut | one pooled divisor per (side, class, channel), per-turn schedule | MEASURED up to 0.40 (`SKILLS[ahmose,1].ladder[2]`); ADOPTED beyond |
| damage-taken increase ("takes more") | product | ADOPTED |
| damage-dealt cut | its own divisor | ADOPTED |
| damage increase | product | ADOPTED (Test C) |
| row ≤ −100 % | ×0 (negation) | STRUCTURAL |
| damage skill | packet = skill % × the stack's law damage on its fire events, no K_skill; pools like the attack | ASSUMED (T4) |
| turn cadence | first fire at N, then every N | MEASURED for Ahmose S1 (turn 4) and Vulcanus S3 (frozen); ADOPTED otherwise |
| window refresh | a re-fire refreshes the window | ADOPTED |
| copies of a timed or chance skill | one status | MEASURED for Ahmose S1 (A01–A06) and Flora S1 (G-series) only; ADOPTED for every other skill |
| the level a shared status carries | the highest level that fired | ADOPTED (undecided against "the captain's level") |
| passive copies of one skill | each copy adds its row at face value | ADOPTED; constructed on Norah N03 / N04 (those rows are CONSTRUCTION) |
| chance procs | the STAGE7A stream where measured, otherwise the army's reading; CRN-seeded with `Options.seed` | MEASURED / ADOPTED |
| "the target" rows | the struck (front) class only | ADOPTED (owner rule 2026-07-25) |
| Ahmose S1 pause | the Infantry attack pauses on the trigger turn | ADOPTED (game text; the turn is not measured) |
| roles | captain: skills 1–3 (+ widget); joiner: skill 1; at most 4 joiners | DERIVED (game rules) |
| level not recorded | level 5 | ASSUMED |
| a battle skill missing from the catalog (e.g. Patrick S2) | not applied | UNMODELLED |

### Shields

- **Gatot.** The budget stays off ("mechanism unknown"). Gatot captains keep their frozen kit (§5).
- **Elif S3 and other shields.**
  - **Applied:** the catalog's proxy row exactly as coded: Infantry Defense +6/12/18/24/30 % (vs Infantry) for 1 turn after each Infantry strike.
  - **Not applied:** any absorb. The damage-to-HP conversion is unmeasured.
  - **Label:** MISENCODED.

## 4. MISENCODED rows

These are carried as coded and labelled; nothing is reinterpreted. Source: QA 2026-10-02 (`PATCH_NOTES.md`, GAME_RULES s.6t); owner decision: face value.

| skill | catalog row | the game text |
|---|---|---|
| Gatot S2 | Infantry Defense +30 % | a shield = Attack × 6–30 % per attacking troop, 1 turn |
| Elif S3 | Infantry Defense +30 % vs Infantry (1 turn per Infantry strike) | a shield = Attack × 6–30 %, 1 turn |
| Lloyd S2 | Lancer Attack +150 % every 3 turns | a proxy row (×2.5 at L5) |
| Sonya S2 | Lancer Attack +100 % | a damage bonus |
| Rufus S2 | Attack | a damage bonus |
| Cara S2 | Attack | a damage bonus |

## 5. Frozen kits against the channel code (scoreboard [9b])

| hero | test | result | decision |
|---|---|---|---|
| Eleonora, Patrick, Ahmose | the rows the frozen lab kits model (Health piles, damage-taken cuts), no pause | **identical on 30/30 rows**, both paths | through the channels |
| Seo-yoon | S1 Attack pile instead of the fold | **identical on 112/112** | through the channels |
| Vulcanus | catalog rows through the channels instead of the averaged folds, at level 5 (no Vulcanus level is recorded) | 69/95 answers change; REPRODUCED 20 → 10 | **frozen kit kept** |
| Vulcanus | the same at level 1, the folds' level | 36/95 answers change; REPRODUCED 20 → 19 (the one loss is a Gatot-guard abstain) | (information) |
| Gatot | catalog rows added on top of the frozen kit (the double application the cells avoid) | 19/168 answers change; REPRODUCED 67 → 69: gains AV01–AV03 and A04, loses two MuellerAlpaca T2 rows | **frozen kit kept** |

- **Why the Vulcanus channels lose rows:** the level default, not the catalog. The corpus records no Vulcanus level (all null), so the channels take level 5 (S1 20 %, S2 +100 %, S3 60 %). The frozen folds are level 1, and at level 1 the channels reproduce 19 of the frozen kit's 20.
- **The catalog's Vulcanus rows against the measured mechanics** (`heroes.VULCANUS_CATALOG_DISCREPANCIES`). These are inputs to R4 / R5; nothing is changed here, and the frozen kit stays until they are settled.
  1. S2 fires on own-class strikes 5, 10, 15 (`(attacks_made + 1) % 5`); measured: every 6th attack.
  2. The S2 counter is kept per class stack; measured: per unit, summed.
  3. S2 carries an extra "next attack" target damage-taken row (+5 % at L1) that the measured +20 % fold lacks.
  4. The S3 Defense cut lasts 3 turns; the 2026-10-01 True Strike finding is 1 turn in 3. The frozen fold shares this one, so it is open for both.
- **Why Gatot stays frozen:** the cells were solved on Gatot-led instruments, so they already contain Gatot's kit, and the shield mechanism is unknown.
- **Why the router keeps the frozen lab-kit dicts:**
  - The answers would be identical.
  - The router's `until_wiped` clocks need R1's exact period jump, which the channel code does not have yet.

With all their rows (offense included), AV01–AV03 abstain under the channels, while the frozen kits reproduce them:
- Ahmose S2/S3 levels are not recorded, so they are taken at level 5.
- That makes the Ahmose side's naive clock into the Gatot attacker the decisive one, and the Gatot guard abstains.

H10/H11 still reproduce; H01–H09 abstain both ways.

## 6. New scoreboard section [9]

The section covers every absolute row (R4b's RELATIVE ONLY rows are not replayed) that the R0/R1 adapters left with an UNMODELLED hero or joiner: **27 rows**. These are the 26 of R2's first pass plus R4b's exp4c, clocked by Gordon.
- Status uses the gate's REPRODUCED definition.
- SOURCE / EVIDENCE uses the gate's leave-one-out rule (`lab_gate.resolve_cell` / `_CellsOverridden`, read only) run on the channel engine.
- **CONSTRUCTION:** a channel reading was read off the row.
- **NON-DISCRIMINATING:** the same battle without the channel heroes reproduces too.
- **+/-1:** the turn count passes only on the gate's one-turn widening.
- The report's per-skill trigger counts are printed beside the engine's; the gate does not score them.
- Nothing is added to `lab_baseline.json`.

| path | REPRODUCED (SOURCE / CONSTRUCTION / EVIDENCE; non-discriminating) | NOT REPRODUCED | ABSTAIN | not expressible |
|---|---|---|---|---|
| validator | 9 (3 / 2 / 4; 4) | 15 | 3 | 0 |
| gate | 2 (2 / 0 / 0; 2) | 9 | 3 | 13 (joiners; panels not captured) |

**The out-of-sample evidence for the channels is 2 rows:**
- Nora N02 (290 against 289);
- Gordon Inf-v-Inf L1 (286 against 285–287).

**Not evidence, with the reason:**
- *Elif L1 (44) and Ursar L2:* NON-DISCRIMINATING. Their hero-free answers already reproduce: Elif 45 is within ±1, and Ursar records only the winner and survivors. Ursar's 139 skill-2 triggers imply turn 278–279, which matches the engine (278, 139 triggers), but the gate does not score triggers.
- *Nora N03 / N04 (298 / 307 against 297 / 306):* CONSTRUCTION. The "passive copies stack" reading was taken from them (2026-09-29).
- *ENIF3 R09 / R10 and the Gordon MM battery:* SOURCE (the cells they reproduce on were solved from them). R09 / R10 are also non-discriminating.

All three Nora reproductions (N02–N04) run one turn slow and pass only through the ±1 tolerance. This matches the ladder's recorded residual: about −2.75 % per copy against −3 % nominal.

**Not reproduced:**
- *Gordon rows (ENIF1b, ENIF3 R08, the LabRat Gordon L1 MM/Lan rows).* The `overlap` column shows Gordon is inside the source rows of K(Mar→Inf), K(Lan→Mar) and K(Mar→Mar). The channels apply him on top of cells that already contain him: a double count, reported and not corrected.
- *exp4c (R4b):* Gordon S1 / S3 levels are not recorded (level 5 ASSUMED). The engine runs 149 turns against 93–95, with S2 triggers 49 against the report's 31.
- *Lloyd / Ling Xue Lancer captains on Gatot rows:* 277 / 296 against 232 / 237, at level 5 ASSUMED.
- *The Gordon level 64 / 51 rows:* these are hero levels, not skill levels, so level 5 is ASSUMED.
- *N02 on the gate path:* a profile cannot say Nora S2/S3 are locked, so they are taken at level 5; 0/25 seeds reproduce.

**Abstain:** A02 / A03 / A05 (the Gatot guard, with Ahmose's offense in).

## 7. Literal audit (numeric tokens in code, `heroes.py` and the R2 lines of the other files)

| literal | where | source |
|---|---|---|
| 3 captains, 4 joiners | `heroes.py` | game rules (army engine `joiners[:4]`) |
| level 5 default, levels 1–5 | `heroes.py` | the catalog rows are level 5; level is a 1–5 game field |
| 100.0 | ladder parse | percent → fraction |
| 12 / 60 | ladder parse | text windows (characters), not physics |
| measured cut range 0.40 | `channel_of` | `stage6_lab_kits.SKILLS[("ahmose", 1)].ladder[2]` |
| tolerance | ladder match, cut range | `stage6_lab_kits.EPS` |
| Ahmose first 4 / period 5 | `heroes.py` | `stage6_lab_kits.SKILLS` |

Everything else is an index, a counter or 0 / 1. There is no physics literal and no residual factor. The scoreboard uses `lab_gate.N_RUNS` (25) for proc distributions.

## 8. Gates (final tree, rebased on `38e5c59`)

| gate | result |
|---|---|
| `py -m wos_sim.backtest` | PASS 39/39 (SOURCE 4/4, EVIDENCE 35/35); 279 rows = REPRODUCED 39 / NOT REPRODUCED 180 / NOT EXPRESSIBLE 50 / RELATIVE ONLY 10; output byte-identical to master `38e5c59` |
| `py -m wos_sim.regression` | ALL GREEN |
| `py -m pytest wos_sim -q` | 842 passed, 7 skipped, 21 xfailed (master: 819; +23 R2 tests); `manifest.json` restored |
| `stage6_validate` | byte-identical to master (exit 1, the standing D6 / W6 FAILs) |
| scoreboard | the first 721 lines, sections [1]–[7] including R4b's RELATIVE ONLY listing, are byte-identical to master; [9] / [9b] appended |
| R1 pin test (`test_r1_lab_engine_router.py`) | passes; the router never builds channels (test) |

**Labelling note.** The following are labelled ADOPTED, not MEASURED:
- "window refresh": it is the army engine's rule (the GEN16 QA fix), and no lab battle measures it;
- "copies share one status" for any skill other than Ahmose S1 and Flora S1;
- "the highest level that fired".

Ahmose's first trigger (turn 4) is labelled MEASURED.

## 9. Open (not R2)

- Cells whose instruments carried a hero (Gordon in the K(MM→Inf), K(Lan→MM), K(MM→MM) sources): a re-solve with the channels is R6.
- Multi-class packet targets (a packet aimed at a non-front class is not applied, flagged): R3.
- No exact jump with channels: `until_wiped` clocks are refused.
- The Vulcanus channel reading needs the fold-offset question (design L18) settled.
- The Gatot shield needs T2 / T3.
