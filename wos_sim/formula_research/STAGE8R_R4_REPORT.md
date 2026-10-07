# Stage 8R / R4: troop skills and the T12 layer in lab_engine (builder report, 2026-10-07; eval-R4 conditions applied)

Worktree `agent-a38883ac0913ae879` on `184427d` (R3). Uncommitted. **Not wired:** the router's reading keeps
`troop_skills=False` (`bridge.router_options`), so no answer of `api.predict` changes; every R1 router input is
identical with the layer on or off (test). Design v2.1 section 5 row R4: items M1-M4, M7, A9, with ratchet rule 2
enforced in code.

The evaluator (`STAGE8R_R4_EVAL.md`) accepted R4 with three conditions; all three are applied here, with the
coordinator's decisions:
1. **Ambusher with no enemy Marksmen** (MAJOR): the strike now lands on the rearmost standing class (DECIDED,
   ASSUMED); `"front"` and `"none"` are branches; RAW_07 contradicts `"none"` (sections 2, 4.3, 4.5).
2. **[11e] confound** (MAJOR): the Ambusher gap is confounded by the extrapolated G_l(MM) above T6 and by the
   army-scale rate; the held-cell counterfactual is printed; lab test T4b is named (design v2.2) (section 4.5).
3. **Labels** (MINOR): the pooled cuts are SUPPORTED; the Crystal Shield split is not identified by the law; the
   Incandescent default is pinned in a test (sections 2, 3, 6).

## 1. Files

| file | change |
|---|---|
| `lab_engine/troops.py` | **New.** The troop-skill and T12 layer of one battle (`TroopLayer`): passive clock factors, per-CLASS attack events and their rolls (CRN), received-hit rolls, the T12 rows and their pooling, the kill-share bookkeeping. `cell_passives()`: ratchet rule 2, what each frozen cell's own source rows carried. Every number is read from `troop_catalog`, `wos_sim.t12` or the frozen tables. |
| `lab_engine/engine.py` | `Options.troop_skills` (default on), `ambusher` ("extra" / "redirect"), `ambusher_no_mm` ("rearmost" / "front" / "none", eval-R4), `incandescent` ("half" / "divisor"), `beyond_table` ("refuse" / "t10_standin"), `g_l_hold` (report-only counterfactual, eval-R4). `Result.troop_triggers`, `Result.damage_by_source`, `Result.ambush_strikes` (strikes landed and troops' worth, by struck class). The passive factor inside `rate_onto`; `_troop_inc` (per class attack event: multipliers, received procs, the one pooled divisor, the Crystal Shield offset); the Ambusher stream in the front regime (R3's redirect machinery); `_troop_layer`. **Army-scale landing:** `_land_class` jumps whole cycles of R3's per-troop landing exactly (`_bulk_cycles`); `_land_class_ref` keeps the per-troop loop as the reference. |
| `lab_engine/heroes.py` | `Channels.extra_rows` (the T12 rows enter the channels' modifier sums), Volley's extra events advance the attack counters (`end_turn`), `dt_cut()`. |
| `lab_engine/cells.py` | `TABLE_TOP_TIER` (10, read from the G_l table); a tier above it raises unless `beyond_table="t10_standin"` (report only: the T10 rung, status extrapolated, flagged). `last_measured_g_l`; `g_l_cell(hold=...)`: the report-only held-cell counterfactual. |
| `lab_engine/kits.py` | Gate path: `t12_levels` from `construct.t12_levels` (the army engine's gate). |
| `lab_engine/adapters.py` | `real_army`, `battle_from_real`: the 13 real battles, REPORT ONLY (section 4.1). |
| `lab_engine/bridge.py` | `router_options()` sets `troop_skills=False`. |
| `stage8r_scoreboard.py` | New section [11]; `--real-runs`, `--real-runs-branch`. |
| `test_lab_engine_r4.py` | New, 30 tests. |
| `STAGE8R_DESIGN.md` | v2.2: one changelog row and lab test T4b in section 6 (eval-R4 condition 2); nothing else changes. |

## 2. The troop-skill table

Values: `troop_catalog.TROOP_SKILL_CATALOG`. Receivers: the game text (GAME_RULES section 5: "for damage effects the
TARGET class, for Defense the ATTACKER class"; `troop-passives.md`). Streams: STAGE7A section 4.2, PROC_CATALOG 2a.

| skill (unlock) | receiver | value | stream | status | source |
|---|---|---|---|---|---|
| Master Brawler / Charge / Ranged Strike (T1) | the counter pair Inf->Lan / Lan->MM / MM->Inf | +10 % | static | inside the MEASURED K cell of the pair; never added | game text; K cells |
| Bands of Steel (T7, by stack tier) | T7+ Infantry when the ATTACKER is a Lancer | Defense +10 %: t_unit x 1.10 | static | ADOPTED (face value) | text "Defense against Lancers"; M2 |
| Body of Light I / II (FC8 / FC10) | Infantry only | Defense +4 / 6 %: t_unit x 1.04 / 1.06 | static | ADOPTED | text; M3 |
| Body of Light extra | the Infantry hit on which Crystal Shield fired | damage-taken cut 10 / 15 % | that hit | pooled in the one divisor: **SUPPORTED** (s.6u: pooling chosen after H01-H10; the single-cut divide form is MEASURED) | text |
| Flame Charge I / II (FC8 / FC10) | Marksman dealer | "basic attack +4 / 6 %" read as **ATTACK**: t_unit / 1.04 / 1.06 | static | **ADOPTED** (the catalog's encoding; the other reading, normal-attack damage dealt, differs only on hero packets) | catalog |
| Flame Charge extra | the Marksman event on which Gunpowder fired | x 1.25 / 1.375 | that event | ADOPTED (increases multiply, A3) | text |
| Ambusher (T7) | the enemy Marksmen; with **no Marksmen standing, the rearmost standing class** (eval-R4, DECIDED) | the whole stack's normal attack, as an EXTRA attack (owner rule); branch `redirect` | 0.20 per own Lancer attack event | stream MEASURED; extra attack = owner rule; magnitude unmeasured (A12, lab test T4b); the no-Marksmen target **ASSUMED** (branches `front`, `none`; RAW_07 contradicts `none`) | STAGE7A 4.2; GAME_RULES s.4 |
| Volley (T7) | the enemy front | a second attack event (re-rolls Gunpowder, advances the hero counters) | 0.10 per own Marksman event | ADOPTED (weak N) | STAGE7A 4.2; troop_catalog |
| Crystal Lance I / II (FC3 / FC5) | - | that event x 2 (its Ambusher strike too) | 0.10 / 0.15 per own Lancer event | ASSUMED stream | PROC_CATALOG 2a |
| Crystal Gunpowder I / II (FC3 / FC5) | - | that event x 1.5 | 0.20 / 0.30 per own Marksman event | ASSUMED stream; Gunpowder I only in troop_catalog (flagged) | PROC_CATALOG 2a, 2c |
| Crystal Shield I / II (FC3 / FC5) | the struck Infantry | **36 damage** off the event: 36 / (K D_t H_t G_w G_l) troops | 0.25 / 0.375 per received class attack event | ASSUMED (stream; the conversion is **not identified by the law**) | text; M4 |
| Incandescent Field I / II (FC8 / FC10) | the struck Lancers | that hit x (1 - 0.5) ("half damage"); branch `divisor`: a 50 % cut in the pooled divisor | 0.10 / 0.15 per received event | ADOPTED (text) / A11 branch | text |
| T12 Meridian Phalanx | own Infantry: damage taken -1 % x L; own Marksmen: damage dealt +1 % x L | turns 1-5 | the cut pooled in the ONE damage-taken divisor: **SUPPORTED** (the single-cut divide form is MEASURED); the increase: ADOPTED | `wos_sim.t12`; s.6e, s.6u |
| T12 Indomitable Wall | the ENEMY's damage dealt -0.6 % x L | turns 1-5 | a cut in the enemy's damage-dealt divisor: ADOPTED | `wos_sim.t12` |
| T12 Starfire | own Marksmen: damage dealt +0.5 % x L per 5-turn tick | ramp | an increase: ADOPTED | `wos_sim.t12` |

**FC unlocks are account-gated** (GAME_RULES s.6l, PROC_CATALOG 0: "once an account has FC, its FC skills proc for
ALL troop tiers"); the army engine opens them at tier >= 10 only. Flagged. T12 levels are clamped at 24 (owner cap).

**Crystal Shield conversion: not identified by the law (ASSUMED split).** The law fixes only the ratio
t_unit = K D_t H_t G_w G_l / (A_d L_d). This layer reads the numerator as a troop's pool of damage units, so 36
damage is 36 / (K D_t H_t G_w G_l) = 36 / (t_unit A_d L_d) of one struck troop, taken off each hit, never below 0.
Moving K G_w to the dealer's side instead changes the offset by K G_w, **12.5-567x** across the K cells. The split
is therefore ASSUMED. It is negligible at army scale either way (10^-7 to 10^-6 troops a hit in the 13 real battles)
and decisive only in a shield lab test. When a class attacks with several stacks, the offset comes off the event
once, each stack's part converted at its own clock.

**Ambusher with no enemy Marksmen standing (eval-R4 condition 1, DECIDED).** The strike lands on the REARMOST
standing class in the absorption order Infantry -> Lancer -> Marksman: the Marksmen while any stand (unchanged), else
the Lancers, else the front. ASSUMED: a generalisation of the text ("bypassing the front line"), measured only where
Marksmen stand; named in provenance whenever the rearmost class is not the Marksmen. Branches:
`ambusher_no_mm="front"` (the normal target) and `"none"` (nowhere, the R4 build). **RAW_07 contradicts "none"**: its
attacker's Ambusher fired 7 times and killed 12,584 (1,798 a proc, inside the 693-7,677 of the rows where Marksmen
stand) against a side that deploys no Marksmen, so "none" makes the report IMPOSSIBLE. The redirect branch moves the
attack to the same target class (under "front" and "none" it stays on its normal target). Because the rule follows
the STANDING classes, the default also changes the 12 other battles once their Marksmen have fallen in a run: the
strike then lands on the Lancers or the front.

## 3. No double count: the proof

1. **The counters enter once, through the measured K cells.** Each counter pair has a MEASURED K cell
   (Inf->Lan 22.43, Lan->MM 488.71, MM->Inf 90.11) whose own-pair source rows all carried the counter
   (`cell_passives`). The layer therefore never multiplies a counter. Test: every class pair, T1-T10,
   FC 0/2/3/5/8/10, the factor holds only the non-counter passives, so **no battle gets x1.21**. A K cell stripped of
   its counter gets x1/1.10 exactly once (test).
2. **The two factorised K cells** (Lan->Lan 149.83, MM->Lan 167.56; design 4.3) are not counter pairs, so the layer
   adds nothing to them. Whether the frozen factorisation absorbed the counters of its source cells is design L5
   (with the passive: 179.67 / 193.18; T5a / T5c, R6). R4 moves no cell.
3. **Bands of Steel, Body of Light, Flame Charge enter once, at face value.** "Carried" means ACTIVE in the cell's
   own-pair source rows. A conditional passive whose condition never arose is not inside the cell. G_l Infantry
   T7-T10's rows are T1 Infantry striking the T7-T10 Infantry, so Bands of Steel is not in them. No cell's rows have
   a Lancer attacking T7+ Infantry, and none reaches FC8. Cell roles are read from the cell key (K A->B: the
   class-A side deals; G_w: the dealer; G_l: the struck side).
4. **Conflicts** (a passive active in some of a cell's own-pair rows, not all): on the cells the layer reads they are
   only T1 counters in G_w Infantry T2-T6 (rows against Lancers and against Infantry). Each row's solve divides by
   its own pair's K cell, which carries the same counter, so it cancels in the tier ratio.
5. **Damage-taken cuts are one divisor** (SUPPORTED, GAME_RULES s.6u; the divide form of a single cut is
   MEASURED): lab-kit cuts + the T12 cut + Body of Light's extra, 1/(1 + sum) (tests: 1/(1 + 0.2 + 0.1), not
   1/(1.2 x 1.1)). With the hero channels, the T12 rows enter the channels' modifier
   sums and the hit's own cut pools with them, (1 + C)/(1 + C + x). Damage dealt: increases multiply, cuts divide,
   pooled with the hero rows (A3, A9).
6. **One roll per class attack event.** The stacks of a class share it, and a proc reaches the stacks that have the
   skill. The same troops filed in different stacks fight the same battle (test, with procs on).
7. **No lab row moves.** 29 corpus rows have a T7+ class or FC >= 3. Every T7+ class in them is Infantry (Bands of
   Steel needs a Lancer attacker, and none faces one) and none reaches FC3. R4 equals `troop_skills=False` on all 76
   comparisons (both paths, R3's default and the R2 reading). Every other row has no skill beyond the counters. The one row where a passive would
   apply is RELATIVE ONLY: v9c_7500, T6 Lancers attack T7 Infantry, so Bands of Steel x1.10 on that clock. It is
   not replayed.

## 4. Scoreboard [11]

### 4.1 How the 13 real battles enter (REPORT ONLY)

`adapters.battle_from_real` + `Options(beyond_table="t10_standin")`:
- a fractional tier tau = k + f is (1 - f) of the class at T_k and f at T_k+1 (ASSUMED);
- the displayed base above T10 comes from `troop_catalog`, which equals the law's table at T10 for every FC;
- the cells above T10 are the T10 rung's (extrapolated, flagged: m(tau) above T10 is unmeasured);
- T12 levels as recorded (the army engine's gate drops T12_01's six levels: its classes average below T12).

Observed clocks: RAW = STAGE7A 4.1 (T band); T12_0n = anchor_eval A1-A5.

### 4.2 [11a] / [11b]: the corpus

- **29 corpus rows** have a T7+ class or FC >= 3 (10 of them RELATIVE ONLY). R4 equals `troop_skills=False` on all
  **76 comparisons**: both paths, R3's default and the R2 reading.
- **No newly applying passive** on any replayed row, so there is no before / after to list. The only such row is
  RELATIVE ONLY (v9c_7500), not replayed.
- **[11b]** prints the passives each K cell carries, the conflicts and the two factorised cells (section 3), and the
  layer's factors:
  - T1 FC0: all 1;
  - T7: Lan->Inf 1.10 (Bands of Steel);
  - T10 FC10: Inf->Inf 1.06, Lan->Inf 1.166 (Bands x Body of Light), MM->Lan and MM->MM 1/1.06 (Flame Charge).

### 4.3 [11c]: the 13 real battles

n = 50 runs for the R4 default and 25 for each comparison reading, CRN seeds 0..n-1. "Real" is the share of runs the
REAL winner wins. Turns are the median [p10, p90] end turn. Regenerated after the eval-R4 conditions (the Ambusher
strikes the rearmost standing class once a side's Marksmen are gone, so every battle with Lancers moves a little
against the pre-condition run; RAW_07 is the only battle whose struck side never had Marksmen).

| battle | real winner, clock | R4 default | Ambusher redirect | R3 (no troop skills) |
|---|---|---|---|---|
| T12_01 | att, 15-17 | 8 %, 18 [16, 29] | 8 %, 19 [16, 36] | 0 %, 20 |
| T12_02 | att, 23-27 | 8 %, 59 [34, 97] | 8 %, 65 [37, 125] | 0 %, 37 |
| T12_03 | att, 17-22 | **90 %**, 46 [38, 84] | 92 %, 51 [39, 108] | 100 %, 43 [40, 45] |
| T12_04 | att, 14-18 | 34 %, 19 [17, 21] | 44 %, 19 [17, 21] | **76 %**, 22 |
| T12_05 | def, 20-45 | 0 %, 15 [13, 18] | 0 %, 15 [12, 18] | 0 %, 17 [16, 19] |
| RAW_01 | def, 28-29 | **72 %**, 49 [31, 75] | 72 %, 66 [30, 99] | 0 %, 34 |
| RAW_02 | att, 12-14 | **96 %**, 12 [10, 14] | 100 %, 12 [10, 13] | 100 %, 14 [14, 16] |
| RAW_03 | def, 18-20 | 0 %, 11 [10, 15] | 0 %, 11 [10, 14] | 0 %, 12 |
| RAW_04 | att, 42-43 | 14 %, 52 [26, 108] | 16 %, 68 [27, 134] | 0 %, 28 [26, 30] |
| RAW_05 | att, 45-47 | 0 %, 37 [22, 89] | 0 %, 42 [22, 112] | 0 %, 24 [22, 26] |
| RAW_06 | att, 32-35 | **96 %**, 25 [19, 29] | 96 %, 23 [19, 28] | 100 %, 29 [27, 30] |
| RAW_07 | def, 40-43 | 4 %, 31 [26, 60] | 4 %, 30 [27, 73] | 0 %, 30 [28, 30] |
| RAW_08 | att, 40-43 | **88 %**, 29 [25, 78] | 88 %, 29 [26, 124] | 100 %, 34 [34, 36] |

- **Real winner called** (more than half the runs): **5 / 13** under every reading. R4 gains RAW_01 and loses
  T12_04 against R3.
- **Median end turn inside the clock band:** **1 / 13** under every reading (RAW_02).
- **RAW_07, the attacker's Ambusher against a garrison with NO Marksmen deployed** (eval-R4 condition 1; the
  report: 12,584 kills in 7 procs = 1,798 per trigger, inside the 693-7,677 of the 13 report sides where Marksmen
  stand):

  | reading | real winner | turns | att Ambusher Kills per trigger (report 1,798) |
  |---|---|---|---|
  | rearmost standing class (default, ASSUMED) | 4 % (n 50) | 31 | 3,211 |
  | front (branch) | 4 % (n 25) | 29 | 1,807 |
  | none (branch; the pre-condition behaviour) | 12 % (n 25) | 30 | 0 in every run: **IMPOSSIBLE** |

  The `front` branch lands within 0.5 % of the report's per-trigger figure and the default is 1.8x high. That is ONE
  Type-2 sample and is reported, not used: the no-Marksmen target stays ASSUMED (the text's "bypassing the front
  line"), and a lab test decides it (T7 Lancers against ONE Gatot-led T1 Infantry + 10 T1 Lancers, no Marksmen: the
  Lancer casualties say whether the strike lands behind the front or on it).
- **The troop layer makes battles longer and wider** (RAW_01 median 49 against R3's 34; observed 28-29). A RAW_01
  trace, seeds 0-4: the whole-stack Ambusher strikes wipe the defender's Marksmen by turns 10-37 (all 5 seeds) and
  the attacker's by turns 13-29 (4 of 5), and their output with them; under the default the strikes then continue
  onto the Lancers. Under R3 the attacker's Marksmen are never touched, and the defender's last Marksman dies on
  turn 34, the battle's end.
- **Nothing here is scored or ratcheted.** The army scale is unvalidated (R5): the T10 rung stands in above T10,
  the pooling at 10^5-10^6 troops is rule C beyond its measured range, and the panels are scouted.

### 4.4 [11d]: triggers against the reports (STAGE7A telemetry, RAW_01-08)

Rates are per turn of the battle: the report's n over its clock midpoint, the sim's median count over its own end
turn.
- **Ambusher** (14 report sides): sim 0.17-0.21 per turn (its 0.20 stream while the Lancers live). The reports show
  0.07-0.26 (median 0.18). Same order.
- **Volley** (identified on RAW_01 / RAW_02 friendly): sim 0.02 and 0.09 per turn against 0.11 and 0.23. In the sim
  the Marksmen die early to the enemy's Ambusher.
- **Candidates only** (STAGE7A 4.6):
  - "fiery gate" vs Crystal Shield (16 sides): sim 0.48-1.00 per turn against 0.65-1.69 (median 1.32);
  - "blue blade" vs Crystal Lance (12): 0.09-0.17 against 0.13-0.32;
  - "gun" vs Crystal Gunpowder (9): 0.07-0.35 against 0.12-0.37.
  - The identities stay open. The fiery-gate median (1.32 per turn) is above the most that Crystal Shield II can
    reach per received class event: 0.375 x 3 enemy classes = 1.125 (with Volley's second events, a little more).

### 4.5 [11e]: kill shares in the report's Kills unit (Losses + Injured)

Units (eval-R4 Q4): a report's Kills for a skill are compared with the sim's casualties from that skill x the struck
side's (Losses + Injured) / all its casualties, read from the same report, per class attack event.

| family | report sides | report share of the struck side's L + I | sim share of the side's damage | sim / report Kills per trigger, median (range) |
|---|---|---|---|---|
| Ambusher | 13 (+ RAW_07 att, the no-Marksmen case, listed separately) | 0.5-11.1 % | 5-61 % | **7.3x (3.3x-11.9x)** |
| Volley | 3 | 2.2-10.8 % | 5-7 % | 2.4x (2.0x-3.1x) |
| Crystal Gunpowder ("gun" candidate) | 10 | 0.7-11.7 % | 2-21 % | 2.0x (0.5x-2.9x) |

- **The Ambusher gap is CONFOUNDED** (eval-R4 condition 2) and cannot yet speak to the strike's size (A12):
  - (a) the struck Marksmen's G_l above T6 is the stage-6 geometric extrapolation (T6 0.0846, the last measured
    rung, -> T10 0.0201, which stands in for T11 / T12);
  - (b) the army-scale damage rate is unvalidated: without troop skills (R3) the median end turn is SHORTER than the
    real clock in 6 of 8 RAW battles (real / sim median 1.30x, up to 1.92x).
- **Held-cell counterfactual** (REPORT ONLY; `Options.g_l_hold`: G_l(MM, T > 6) held at the T6 value 0.0846, the R4
  default otherwise): troops per Ambusher strike that landed on the Marksmen fall by **4.36x** (median; 4.02x-5.03x
  over 22 sides). Against the reports' per-trigger Kills the per-strike figure is then **2.0x** (0.7x-4.3x) instead of
  9.2x (3.4x-18.9x) with the default cells. So most of the gap is the extrapolated cell, not the owner rule.
- **Volley and Gunpowder** strike the front, where G_l(Infantry) is measured; their ~2x sits largely inside the
  army-scale rate error (b). Volley rests on 3 report sides.
- **Lab test T4b** (design v2.2, section 6) measures ONE Ambusher strike: Gatot-clocked, no FC, T7 Lancers attack ONE
  Gatot-led T1 Infantry + 10 T1 Marksmen. Every Marksman casualty is an Ambusher kill (the front absorbs the normal
  attack); compare kills per trigger with 1 / t_unit(Lan->MM) from measured cells (K 488.7, G_l MM T1 = 1); N = 1
  against N > 1 Lancers shows how the strike pools.
- **RAW_07** (no Marksmen deployed on the struck side): see section 4.3; `none` is IMPOSSIBLE, the default and the
  `front` branch are reported.
- Reported, never tuned.

## 5. Gates

All on the worktree, sequential, re-run after the eval-R4 conditions were applied. The reference is a clean archive
of `184427d` (the evaluator's `m_*.txt` outputs).

- `py -m wos_sim.backtest`: **PASS 39/39** (0 IMPROVED, 0 DROPPED); output byte-identical to 184427d.
- `py -m wos_sim.regression`: **ALL GREEN**.
- `py -m pytest wos_sim`: **898 passed**, 7 skipped, 21 xfailed (R3: 868 passed + the R4 tests, two of them added
  for the eval-R4 conditions). The avatars manifest was restored afterwards.
- `stage6_validate`: **byte-identical** (exit 1, the standing D6 / W6 FAILs).
- Scoreboard: **[1]-[10] byte-identical** (1358 lines with `--rows`); **[11] new** (regenerated after the conditions).
- Literal audit of the R4 code: no new constant. Every value is read from `troop_catalog`, `wos_sim.t12`, the frozen
  tables or STAGE7A. The literals left are 0 / 1 identities, the percent-to-fraction unit and string slicing.

## 6. Choices and deviations (each labelled)

- **Flame Charge** read as Attack (ADOPTED, the catalog's encoding).
- **Incandescent Field** "half damage" = x (1 - 0.5) on the hit (ADOPTED, the text). `incandescent="divisor"` is
  the army engine's 1/1.5 reading (A11), a tested branch. The default is pinned in a test (eval-R4 condition 3).
- **Labels (eval-R4 condition 3):** the pooled T12 damage-taken cut and Body of Light's extra cut are SUPPORTED, not
  MEASURED (GAME_RULES s.6u).
- **FC account-gated** (GAME_RULES s.6l); the army engine uses tier >= 10. Flagged.
- **Crystal Shield's conversion** is not identified by the law; the split is ASSUMED (above). In the 13 real
  battles it is 10^-7 to 10^-6 troops per hit, so it is negligible. The army engine took 36 troops (M4).
- **Per-class attack events** (STAGE7A convention A1). Received-hit procs roll for the class an event strikes; the
  overflow into the next class carries no roll (ASSUMED).
- **Hero damage packets** are never rolled as received hits (simplification, flagged).
- **Ambusher with no enemy Marksmen:** the rearmost standing class (DECIDED, ASSUMED; above). Branches "front" and
  "none"; RAW_07 makes "none" IMPOSSIBLE.
- **Not wired:** the router reading keeps `troop_skills=False`. The only troop skill in its domain is Bands of
  Steel on T7 Infantry against a T<=6 Lancer, a pair no corpus row tests.
- **T12 levels:** the gate path keeps the army engine's gate (class average tier >= 12); the report path reads them
  as recorded.
- **Army-scale landing:** the per-troop loop of R3 stepped every death (10^5-10^6 per battle). `_land_class` jumps
  whole cycles with exactly the same Fractions and focus state (equivalence test on 400 random states). The R3 rows
  are byte-identical.
