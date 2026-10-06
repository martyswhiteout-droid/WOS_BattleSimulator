R2: ACCEPT WITH CONDITIONS

# STAGE 8R / R2, evaluation (eval-R2, 2026-10-02)

- **What was evaluated:** the uncommitted R2 on HEAD `0ca7e48`, compared with a clean `git archive 0ca7e48`.
- **Where the evidence is:** my scripts and their outputs are in the session scratchpad under `stage8r/eval_r2/`.

## Gates

| Gate | Result (worktree vs 0ca7e48) |
|---|---|
| `backtest` | byte-identical, PASS 39/39 |
| `regression` | byte-identical, ALL GREEN |
| `stage6_validate` | byte-identical (exit 1, the standing D6 / W6 FAILs) |
| scoreboard | first 956 lines byte-identical; sections [9] / [9b] added |
| full `pytest` | 1371 passed / 7 skipped / 21 xfailed (base 1352 / 7 / 21) |

The avatars manifest was restored after pytest (md5 unchanged).

## 1. Reuse and the army engine

**The reuse is real.** `heroes.py` calls 34 distinct `pvp_turn_engine` names, among them `_hero_rows`, `_make_hero_skill`, `_trigger_count_for_skill`, `_status_key`, `_add_active_effect`, `_Mods`, `_apply_row_to_mods` and `_stat_multiplier`.

**The army engine is unchanged:**
- `pvp_turn_engine.py`, `models.py`, `loader.py`, `wos_sim/data`, `predictor/` and `prototype/` have no diff.
- `r2_misc_check.py` ran the 13 real army battles through `api.predict` (n = 200, fixed seed) before and after every channel battle in the same process: the results are identical.

**MINOR: three pieces are re-encoded, not called.**
- `Channels.packets` copies the row selection of `_skill_packets`.
- `instant_dt` copies `_instant_target_dt`.
- `_add_effect` re-implements `_add_active_effect`, with the highest-level change.
- The cut window deliberately starts on the trigger turn, not `_effect_start_turn` (PRESUMED, the lab kit's reading).

## 2. Statuses

**MAJOR: one rule is labelled MEASURED beyond what was measured.** The rule "copies of a timed or chance skill share ONE status (the highest level that fired)" is labelled MEASURED (`heroes.py:391-392`).
- Measured only for Ahmose S1 (timed, A01–A06) and Flora S1 (chance, G-series).
- "Highest level" cannot be told apart from "captain wins". L2 captain + 2 × L1 joiners = 705 fits both; the 2026-09-29 ladder notes leave this open (the deciding test: a level-1 captain with a level-2 joiner).
- The generalisation to every timed or chance skill, and the level choice, should be ADOPTED.

**Every other MEASURED label matches the design table.**

**No headline is affected.** Every channel answer carries the DERIVED roles rule, so `confident_headline_allowed` is False on all 181 channel answers (both paths).

## 3. The level parser

- **The 14 heroes checked:** `ladder[L-1]` matches the skill text exactly. It agrees with the lab kits' measured ladders (Eleonora, Patrick, Ahmose) and the recorded levels:
  - Ahmose L1–3 Infantry cut: 10 / 25 / 40 %;
  - Seo-yoon L3: 15 %;
  - Gatot 3/2/2: 18 / 12 / 10 %.
- **Patrick S2 and Jessie S2 have no catalog row.** They are UNMODELLED (reported).
- **Across all 57 heroes (429 catalog rows), 12 rows cannot be levelled** and keep the level-5 value at every level, flagged ASSUMED: Gregory S2, Hector S2 ×2, Reina S2, Sonya S2, Wayne S3.
- **Two text typos are read verbatim:**
  - Gordon S3 (6/12/**15**/24/30): this is used on the ENIF rows (S3 L3);
  - Wu Ming S1 (6/12/18/**34**/30).

## 4. Vulcanus (`vulcanus_check.py`)

**The cause of the loss is the level default, not catalog errors.** The corpus records no Vulcanus level (all 255 slots are null), so the channels apply level 5 (S1 20 %, S2 +100 %, S3 60 %). The frozen folds encode level 1. At level 1 the channels reproduce **19 of the frozen kit's 20**; the one loss is a Gatot-guard abstain. The report's explanation needs correcting.

**Catalog discrepancies against the measured mechanics (evidence for R4 / R5):**
1. **S2 cadence:** fires on strikes 5, 10, 15 (`(attacks_made+1) % 5`); measured: every 6th attack.
2. **S2 counter:** kept per class stack; measured: per unit, summed.
3. **S2 extra row:** a "next attack" target damage-taken +5 % at L1, which the measured +20 % fold does not contain.
4. **S3 duration:** the Defense cut lasts 3 turns. The 2026-10-01 True Strike finding says 1 turn in 3; the frozen fold shares this.

S1 matches; the only difference there is the reading (divide vs 1 − x).

## 5. Packets

Each packet is skill % × that stack's law rate × the SKILLS channel factor. There is no K_skill anywhere. A packet aimed at another class is skipped and flagged, so none reaches a non-front class.

MINOR: packets that fire during the mop-up phase are dropped without a flag.

## 6. Elif

Both answers that carry Elif's MISENCODED row have `confident_headline_allowed` False, on both paths.

## 7. Section [9] (`r2_rows_check.py`, my own arithmetic)

My own arithmetic matches the engine on every row I recomputed:

| Row | My result | Engine | Observed | Without the hero |
|---|---|---|---|---|
| Nora N02 / N03 / N04 | 290 / 298 / 307 | 290 / 298 / 307 | 289 / 297 / 306 | 281 |
| Elif | 44 | 44 | 44 | 45 |
| Ursar | 278 | 278 | no turns recorded | 295 |
| Gordon Inf-v-Inf | 286 | 286 | 285–287 | 295 |

**MAJOR: only 2 of the 6 "evidence" rows are out-of-sample evidence for the channels.**
- **Elif and Ursar do not discriminate.** Their hero-free answers already REPRODUCE (Elif 45 is within ±1; Ursar records only winner and survivors). Ursar's 139 skill-2 triggers do imply turn 278–279, which matches the engine, but the gate does not score it.
- **N03 / N04 are construction rows.** "Passive copies stack" was read off these rows (2026-09-29), so they should be tagged CONSTRUCTION, as C's rows were.
- **All four Nora reproductions are one turn slow.** They pass only through the ±1 tolerance, matching the recorded −2.75 % / copy vs −3 % residual.
- **Genuine out-of-sample gains:** N02 and Gordon Inf-v-Inf, 2 rows.

## Conditions for committing

1. Relabel the shared-status rule: MEASURED for Ahmose S1 and Flora S1 only. The generalisation and "highest level" become ADOPTED.
2. Correct the Vulcanus explanation in the report (the level default; 19/20 at level 1) and list the four catalog discrepancies.
3. In [9]: mark Elif and Ursar non-discriminating, tag N03 / N04 CONSTRUCTION, and state that the evidence is 2 rows.
