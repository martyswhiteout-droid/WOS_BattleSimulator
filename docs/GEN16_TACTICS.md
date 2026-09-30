# Gen-16 heroes (Seigel, Ursar, Aisling): tactical assessment

> **Update 2026-09-30:** the Norah/Ahmose ladders (`PATCH_NOTES.md`) showed that duplicate copies of a TIMED skill share one status: Ahmose ×N is worth Ahmose ×1 (the engine now models this), and the engine now applies the same one-status rule to chance-based copies such as Flora ×2 (by extension, unmeasured — a Flora ×2 ladder would settle it), so this report's Flora/Molly/Ahmose duplicate-joiner numbers are stale. Passive joiners (Norah, Wu Ming, Reina S1) stack as this report assumed. Re-read §9's Ahmose and Flora ×2 lines with that in mind.
>
> **Update 2026-09-28 (later the same day):** Martin decided the repeating interpretation is correct and the refresh-window
> fix is now APPLIED to the repo engine (`PATCH_NOTES.md`). In this report every table labelled **FIXED** describes the
> engine as it now ships; **SHIPPED** describes the pre-fix engine and is kept only for comparison.


**Date:** 2026-09-28 · **Scope:** Seigel (Infantry), Ursar (Lancer), Aisling (Marksman), as added to the working tree (uncommitted) · **Engine:** authoritative turn engine via `construct.build` → `pvp_turn_engine.run_batch_construct` (the path `api.predict` runs for `engine="turn"`) · **Status:** simulation study, not yet confirmed by Gen-16 battle reports (§11 lists the reports that would confirm or refute it).

**Contents:** 1 Executive summary · 2 How to read the numbers · 3 What the Gen-16 kits do · 4 Q1 garrison · 5 Q2 rally · 6 Q3 garrison without Aisling · 7 Q4 garrison without Seigel · 8 Q5 rally without Ursar · 9 Joiners · 10 Assumptions, caveats, engine limitations · 11 What to verify in-game · Appendix A (method and reproduction)

## 1. Executive summary

All calls use the **refresh-fixed engine (FIXED, correct mechanics)**. Each is the minimax choice across the calibrated model (M1) and the stat-skills-at-face-value model (M2), with both chance-roll readings (§2). Where the live app (**SHIPPED**) disagrees, the last column says so.

| Scenario | Formation (Inf-Lan-MM) | Captains (Inf / Lan / MM) | Joiners (4 flags, Skill 1 only) | Confidence | The single most important reason | Live app (SHIPPED) says |
|---|---|---|---|---|---|---|
| **Q1 Garrison** | **5-1-4** (4-1-5 equivalent) | **Seigel / Flora / Vulcanus** | **Flora + Nora ×3** (Flora ×2 + Nora ×2 close) | Medium. Seigel high; Lancer/Marksman split low–medium | Seigel S3 × Flora S2 make the wall take 0.56× normal damage, and Vulcanus S3 permanently strips 60% of the rally wall's Defense. It is the only line that is top-tier in both models (worst-case regret 11; next best 38). | Aisling over Vulcanus (+31–37 in M1), 5-5-0, Nora/Reina-only joiners |
| **Q2 Rally** | **4-1-5** (5-1-4 equivalent) | **Seigel / Dominic / Vulcanus** | **Flora + Nora ×3** | Medium–low. Dominic vs Ursar is model-dependent | Vulcanus S3 melts the garrison's wall. Dominic's per-strike +25% damage-taken poison needs only a 10% Lancer screen and is credited in full by every model. Ursar wins only if stat skills act at face value (+14–17). | Estrella / Karol + Viveca-type lines, Lancer-free or Lancer-heavy formations |
| **Q3 Garrison with Seigel, no Aisling** | = Q1 (**5-1-4**) | **Seigel / Flora / Vulcanus** (Vulcanus replaces Aisling) | = Q1 | Medium | The Q1 answer already excludes Aisling. Vulcanus beats her by 66 at face value and trails by only 4–11 under compression. Next replacement: Rufus, fragile under single rolls. | Aisling is the better garrison Marksman there (Vulcanus S3 dark after turn 3) |
| **Q4 Garrison with Aisling, no Seigel** | **5-5-0** (hedge 5-4-1). Nearly flat once the dropped-Ambusher artefact is corrected (§7) | **Hervor / Flora / Aisling** | **Flora ×2 + Reina ×2** (Nora wasted without Marksmen) | **Low** | Hervor S2 copies Seigel S3's wall exactly. **But at face value any Aisling garrison holds only 0–10% against Vulcanus rallies**: the fix is Vulcanus, not a better Infantry captain. | Estrella over Flora; Nora ×4 at 4-1-5 |
| **Q5 Rally with Seigel, no Ursar** | = Q2 (**4-1-5**) | **Seigel / Dominic / Vulcanus** (Dominic replaces Ursar) | = Q2 | Medium–low | Dominic's value is all DD/DT, so giving up Ursar costs 0 under compression. At face value it costs 14–40, and more with more Lancers. Next replacement: Flora. | same as Q2 |

**If you insist on the all-Gen-16 trio (Seigel / Ursar / Aisling):**
- Run it **4-6-0 on rally**: regret ≤ 2 in every reading, FIXED and SHIPPED.
- On garrison, 4-6-0 wins the core FIXED columns (regret 5). **4-1-5** is the more robust choice once Ambusher-as-redirect or SHIPPED is included: 11 vs 13–14.
- Even at that formation it is 39–77 margin points behind the Q1 garrison (same-panel sweeps) and 16–61 behind the Q2 rally (FINAL2), in FIXED.
- The recommended lines beat it 90–100% of the time in either role.
- Ursar's widget is dead on garrison, and Seigel's and Aisling's are dead on rally.

**Key mechanical insights**

1. **Seigel is the only Gen-16 hero in the best lineups, in both roles, every model and both engine variants.**
   - S3 (Infantry −25%/−30% damage taken, uncompressed) is the single most valuable Gen-16 skill.
   - S2's −35% on the enemy's Lancer and Marksman Attack hits the classes that kill. Its −20% own-Infantry Attack costs only 1–6 points.
   - His widget is garrison-only.
2. **Ursar is a stat-skill hero.**
   - Most of his value (S1 −25% enemy Attack; S2 +30% Lethality and −30% Defense) sits in the channel the calibrated engine compresses.
   - His widget is rally-only.
   - Worth a rally slot only if stat skills act at face value (test 1, §11). As a joiner, his −25% Attack runs into the engine's 0.40 stat floor once Seigel and Vulcanus already debuff Attack.
3. **Aisling is a damage-dealt and home-widget hero.**
   - S1 +20% damage dealt; S2's −30% enemy damage dealt for 1 turn in 3; +15% Defense on garrison only.
   - Her Marksman bursts are credited at 15%.
   - She has no answer to a Vulcanus Defense shred, which is why she loses the Marksman slot in both roles under correct mechanics. As a joiner she is a Sonya (+20%), below Jessie (+25%) and Reina (+30% normal).
4. **Vulcanus (Gen 13) remains the best Marksman captain in both roles.**
   - His S3 re-fires every 3 turns for 3 turns: −60% Defense on the enemy's Infantry and Lancers, continuously.
   - It is the most decisive skill in these matchups, and exactly the one the shipped refresh-window defect switches off.
5. **The engine variant flips several calls, and the live app shows the flipped ones.**
   - Vulcanus S3, Dominic S2, Ursar S2 and Flora S1's consecutive procs go dark in SHIPPED.
   - Every table here gives `FIXED / SHIPPED`.
6. **Formation.**
   - 40–50% Infantry is robust everywhere.
   - The rally's 4-1-5 is robust, with regret 2 in FIXED and 10 in SHIPPED.
   - The garrison's Lancer/Marksman split is the model-dependent part: it tracks how much Vulcanus S3 is worth. With the recommended Nora joiners, which buff Infantry and Marksmen only, 5-1-4 / 4-1-5 lead.
7. **Joiners.**
   - Nora (+15% damage dealt and −15% damage taken for Infantry and Marksmen) is the most robust flag: it works under either stacking rule and in both variants, and a real 5-0-5 + Nora ×4 win is on record.
   - Flora has the highest ceiling but depends on her chance-roll reading.
   - Mixing the two beats stacking one.

**Caveats that matter most:**
- Equal-stat paired comparisons, not predictions.
- No Gen-16 PvP battle report exists yet.
- The stat-compression question (M1 vs M2) is open, and one Lab Rat pair settles it (§11 test 1).
- Lancer-heavy garrisons and 0-Marksman lines rest on engine behaviours that are unverified in-game (§10).

## 2. How to read the numbers

**Two engine variants: every table says which one it shows.**

- **FIXED** means refresh-window defect corrected. `pvp_turn_engine._add_active_effect` was monkeypatched in the study process, with `max(existing.starts_at, effect.starts_at)` replacing `min(...)` — the same change is in the repo engine since 2026-09-28 (`PATCH_NOTES.md`). A skill that re-fires while its window is still open then refreshes its window instead of going dark. This is the correct mechanic: the catalogue sweep leaves 0 dark and 0 over-applied rows, the Lab Rat Ursar report counts 139 S2 triggers against 138 predicted, and the stage-6 deterministic law measured Vulcanus S3 as a continuous effect. The fix is **withheld from the repo** until Martin decides (`ENGINE_HANDOFF_refresh_window.md` §5). **All recommendations use FIXED.**
- **SHIPPED** means the PRE-FIX engine (HEAD `0f35431` as it was when the study ran; the working tree now carries the fix). A re-fire merges into the open window but keeps the first start, so every skill whose cadence is no longer than its duration goes dark after its first window. This hits 26 skills. It includes Ursar S2, Vulcanus S3, Dominic S2, Rufus S2, Elif S3, Ahmose S3 and Logan S1. Chance skills that proc on consecutive turns are also hit, so Flora S1 and Mia S1 lose most of their uptime. **The live app computes SHIPPED numbers.**
- Table cells read **`FIXED / SHIPPED`**, with FIXED in bold. Where a cell reads `(NN%)`, that is the FIXED hold or win rate.
- Provenance was checked. Results produced before the variant was pinned explicitly were re-run under both variants with the same seed and n: 13 of 13 probed files reproduce **exactly** under FIXED on today's code (Appendix A.3).

**Three models, because three fitted engine knobs decide what each *kind* of skill is worth.**

| Model | `def_k` | Hero stat skills (Attack/Defense/Lethality/Health) | What it stands for |
|---|---|---|---|
| **M0: app** | 0.45 | compressed, (1+x)^0.30 (`mod_gamma`) | The live app's parameters. `def_k` 0.45 scales garrison output down (the documented attacker-bias fudge), so every equal-stat garrison loses and every rally wins. Use it for rankings *within* a role only. |
| **M1: calibrated, symmetric** | 1.0 | compressed, (1+x)^0.30 | The anchor-calibrated engine without the attacker-bias fudge. DD/DT skills act at face value (multiplicative since 2026-09-16); stat skills are compressed, so **the engine favours DD/DT kits**. |
| **M2: stat skills at face value** | 1.0 | linear; Defense modifiers at gamma 0.75, so −x% Defense ≈ 1/(1−x) damage | Type-1 physics: stat skills act linearly (`GAME_RULES` §6l, §6m, §6o). Both knobs are fudges under `ENGINE_CHANGE_CHECKLIST.md`. |

- Each model is also run with **single-roll chance skills** (`single-roll` columns). The engine rolls "all troops … p% chance" skills once per alive class and applies the effect side-wide if any roll hits, so uptime is 1−(1−p)^3: 87.5% for Flora S1 and Mia S1, 48.8% for Reina S2. Single-roll instead rolls once per turn, so uptime is p.
- What the knobs are worth in practice. In M1, Seigel S1 (+25% HP) acts as ×1.07, Ursar S1 (−25% enemy Attack) as ×0.92, and Vulcanus S3 (−60% Defense) as ≈×1.44 damage. Aisling S1 (+20% DD) and Flora S1 (+50% enemy damage taken) act in full. In M2 the stat skills also act in full; Vulcanus S3 becomes ≈×2.5 damage into the wall.
- **Real-battle check (G12, 13 real battles, winner match, displayed call / raw-sim call).** No model is validated for PvP magnitudes, so mechanism carries as much weight as the numbers.

  | Model | FIXED | SHIPPED |
  |---|---|---|
  | M0 | 7 / **9** | 7 / 7 |
  | M1 | 5 / 5 | 7 / 7 |
  | M2 | 6 / 6 | 7 / 7 |

**Metric: never the headline win%.**
- The displayed win% collapses to 25%/75% inside the ±20% near-even band, so this report uses raw simulation outputs instead: hold or win rate, own and enemy losses %, the exchange ratio and turns.
- One ranking number, **margin = enemy losses % − own losses %**, averaged over a panel of strong opponents. It is continuous across wins and losses: +100 is a flawless win, −100 is being wiped without a kill.
- Standard errors: about 0.2–0.6 points for a panel-averaged cell at n = 600, and about 1 point at n = 200. Paired comparisons share common random numbers (CRN seed 4471), so differences are tighter than that.

**Robustness rule for every recommendation.** Take the FIXED option with the smallest worst-case regret across M1, M1 single-roll, M2 and M2 single-roll. Regret is the margin lost against the best option in that column. The text says where M0, M2 alone, or SHIPPED would choose differently.

**Setup.**
- 1,000,000 v 1,000,000, every class T12 / FC10 / T12-stack 24.
- Stat panel built as the app's Base mode builds it (`GAME_RULES` §2 / §6s), per class and stat: `(1 + 40.00 input + lead-hero generation block + max gear) × (1 + 0.30 items/pets + active widgets) / (1 + enemy penalties) − 1`.
  - Enemy penalties on both sides: Atk 0.20, Def 0.30, Leth 0.05, HP 0.05. These are Martin's `Gen15_50_10_40` assumptions.
  - Generation blocks: Gen 16 is 2131.70% / 532.50% (Atk/Def, Leth/HP), Gen 15 is 1961.56% / 490%. An older captain pays its own smaller block in its class (§6q: generation changes stats, never skills).
  - Widgets count only where their scope is active.
- Captain skills are applied in battle (`panel_is_final=False`, `widgets_in_panel=True`).
- Every skill is at max level.

These are equal-stat paired comparisons: they say which *choice* is better, not whether a given real battle is won.

## 3. What the Gen-16 kits actually do

Sources: wiki-verbatim text in `wos_sim/data/skill_display/hero_skills.json`, engine rows in `wos_sim/loader.py` `_SUPPLEMENTAL_SKILL_ROWS`, rules in `GAME_RULES.md` §3, §4, §6l, §6o and §6q. All values are max level.

### 3.1 Seigel (Infantry): best in slot in both roles

| Skill | Effect | Channel | What it does in a fight |
|---|---|---|---|
| S1 Armor of Night | +25% Health, all troops | stat (HP) | Every class needs 25% more damage per kill (§6l: hero stat skills multiply the stat; §6m: Health enters survival about linearly). |
| S2 Night's Defense | own Infantry Attack −20%; **enemy Lancer and Marksman Attack −35%** | stat (Attack) | Cuts the two enemy classes that do the killing. In real reports (`pvp_t12_report_003/004`) Infantry kill 0.035–0.045 troops per troop, Lancers 0.50–0.72 and Marksmen 0.32–0.45, so the self-debuff lands on the class that matters least. |
| S3 Vanguard of Eternity | own Infantry take −25% from normal attacks, −30% from skills | damage taken (DT, uncompressed, multiplicative) | Same numbers as a Wu Ming joiner or Hervor S2. All hits go to Infantry first (§4 absorption order Infantry → Lancer → Marksman), so a harder wall protects everything behind it for longer. |
| Widget | +15% Lethality | special pool, **garrison only** | +15 points in the item/pet pool, ≈×1.115 Lethality. Dead on a rally: an Infantry hero's widget is always garrison-scoped (§3). |

**The −20% own-Infantry-Attack trade-off is cheap.** Removing only that half of S2 improves the margin by 1.4–2.4 points on garrison and on rally in M1, and by 6.1 on rally in M2 (FIXED, table 3.4). Removing the −35% enemy Lancer/Marksman half costs 18–40 points. Net, S2 is strongly positive in both roles. The self-debuff would only bite in an Infantry-heavy line whose Infantry do the killing, and no recommended formation is like that.

### 3.2 Ursar (Lancer): most of his value sits in the stat channel the models disagree on

| Skill | Effect | Channel | Note |
|---|---|---|---|
| S1 Forest Spores | enemy Attack −25%, all classes | stat | Same numbers as Elif S1. Worth ≈×0.92 on enemy Attack in M1 and ×0.75 in M2. |
| S2 Horn of the Ancients | Lancer and Marksman Lethality +30% for 2 turns; enemy Defense −30% for 1 turn | stat | The wiki gives no cadence. It is encoded as every 2 turns, which the Lab Rat report `FarSeer_1v1_…_Ursarlvl2_…` supports (139 triggers vs 138 predicted; every-1 and every-3 are rejected). Lethality is therefore up all the time and the Defense debuff every other turn. **SHIPPED applies nothing after turn 2**: S2 is worth 22–45 margin points in FIXED and 0–2 in SHIPPED (table 3.4). |
| S3 Poison Tips | Lancers +100% extra damage every 2 attacks; target +25% damage taken for 1 turn | burst + DT | The burst is credited at 15% of face value (`K_skill` 0.15, fitted so skill kills match the real reports' skill-kill columns) and is worth 0.6–5 points. The +25% damage taken on the struck class is worth 3–26. |
| Widget Typhoon Drums | +15% Attack | special pool, **rally only** | Dead on a garrison, so an Ursar garrison runs one widget short. |

### 3.3 Aisling (Marksman): a clean DD kit, half of it credited in-engine, widget home-only

| Skill | Effect | Channel | Note |
|---|---|---|---|
| S1 | +20% damage dealt, all troops | DD (uncompressed) | Same numbers as a Sonya joiner. Jessie, Jasser and Jeronimo give +25%; Reina gives +30% on normal attacks. |
| S2 Rock Storm | every 3 turns: Marksmen +150% extra damage; enemies −30% damage dealt for 1 turn | burst + enemy DD | The burst counts at 15% (0.225 of one Marksman volley). The −30% enemy damage is up 1 turn in 3, about −10% on average; it is most of S2's value. |
| S3 Forest Fury | every 3 turns: Marksmen +40% extra damage | burst | Worth about 0 in-engine (0.1–2.5 points). |
| Widget | +15% Defense | special pool, **garrison only** | Dead on a rally, so an Aisling rally has no Marksman widget. |

### 3.4 In-engine value of every Gen-16 skill (ablation)

Setup:
- Own side: the Gen-16 trio at 5-2-3, no joiners.
- Enemy: Gen-15 captains with no joiners, so removing a skill touches only our side. Hank/Dominic/Viveca rally; Hank/Estrella/Cara garrison.
- n = 400, seed 4471.

Each cell is the margin lost when that skill is removed (positive = the skill helps), shown as **FIXED / SHIPPED**.
- Only Ursar S2 is hit directly by the refresh defect.
- The other FIXED/SHIPPED gaps are regime effects. For example, the SHIPPED rally in M2 is already losing by 52, so each skill moves it less.
- In SHIPPED, removing only S2's Lethality rows *raises* the margin. S2's remaining 1-turn rows then no longer overlap the next firing, so they stop being merged away. This is a symptom of the defect, not a real effect.

| Skill removed | Garrison M0 | Garrison M1 | Garrison M2 | Rally M0 | Rally M1 | Rally M2 |
|---|---|---|---|---|---|---|
| *(baseline margin, all skills on)* | -68 / -65 | +8 / +21 | +57 / +51 | +64 / +60 | -13 / -35 | -8 / -52 |
| Seigel Skill 1 | +1.9 / +1.9 | +16.9 / +14.3 | +11.8 / +19.0 | +2.5 / +2.8 | +13.5 / +6.7 | +33.8 / +9.0 |
| Seigel Skill 2 | +2.6 / +2.7 | +23.2 / +19.8 | +19.8 / +32.4 | +3.5 / +3.9 | +16.8 / +8.0 | +38.3 / +11.1 |
| Seigel Skill 3 | +6.6 / +6.9 | +46.7 / +48.0 | +14.4 / +20.5 | +10.1 / +11.3 | +30.4 / +16.2 | +33.6 / +9.0 |
| Seigel Widget | +3.3 / +3.6 | +27.6 / +25.5 | +4.0 / +6.9 | +0.0 / +0.0 | +0.0 / +0.0 | +0.0 / +0.0 |
| Ursar Skill 1 | +2.4 / +2.5 | +20.9 / +18.6 | +16.9 / +28.0 | +3.1 / +3.5 | +16.1 / +7.9 | +37.1 / +10.7 |
| Ursar Skill 2 | +4.0 / +0.4 | +31.4 / +1.6 | +26.7 / +2.4 | +4.5 / +0.5 | +21.6 / -0.0 | +45.3 / +2.0 |
| Ursar Skill 3 | +3.2 / +3.8 | +28.0 / +28.4 | +4.1 / +8.9 | +4.4 / +5.8 | +19.4 / +10.3 | +19.8 / +5.1 |
| Ursar Widget | +0.0 / +0.0 | +0.0 / +0.0 | +0.0 / +0.0 | +3.7 / +4.5 | +19.9 / +10.3 | +22.0 / +5.0 |
| Aisling Skill 1 | +5.4 / +5.8 | +41.5 / +41.5 | +7.2 / +14.1 | +6.7 / +8.1 | +28.2 / +14.6 | +30.8 / +8.1 |
| Aisling Skill 2 | +4.0 / +4.5 | +33.0 / +31.3 | +6.5 / +9.9 | +5.1 / +5.9 | +23.4 / +11.8 | +26.5 / +6.2 |
| Aisling Skill 3 | +0.2 / +0.3 | +2.5 / +0.6 | +0.1 / +0.4 | +0.3 / +0.4 | +0.7 / -0.4 | +1.3 / +0.4 |
| Aisling Widget | +4.2 / +4.5 | +33.5 / +31.9 | +6.9 / +9.8 | +0.0 / +0.0 | +0.0 / +0.0 | +0.0 / +0.0 |
| Seigel S2 self-debuff part | -0.3 / -0.4 | -1.7 / -2.5 | -1.4 / -2.3 | -0.5 / -0.5 | -2.4 / -1.5 | -6.1 / -1.5 |
| Seigel S2 enemy-L/M part | +2.9 / +3.0 | +25.2 / +23.3 | +23.0 / +40.3 | +4.0 / +4.5 | +18.0 / +8.9 | +39.8 / +12.2 |
| Ursar S2 Leth part | +2.1 / -2.0 | +16.7 / -9.5 | +9.2 / -6.2 | +2.1 / -1.9 | +13.5 / -8.0 | +35.4 / -8.0 |
| Ursar S2 enemy-Def part | +2.1 / +0.2 | +17.2 / +1.3 | +6.7 / +1.3 | +2.2 / +0.2 | +13.4 / +0.8 | +30.0 / +1.0 |
| Ursar S3 burst part | +0.5 / +0.6 | +5.0 / +4.3 | +0.6 / +1.3 | +0.6 / +0.7 | +4.3 / +2.1 | +3.9 / +0.8 |
| Ursar S3 target-DT part | +2.8 / +3.3 | +26.1 / +25.3 | +3.4 / +7.5 | +3.8 / +4.9 | +18.7 / +9.7 | +18.8 / +4.4 |
| Aisling S2 burst part | +0.9 / +1.0 | +7.2 / +5.8 | +1.1 / +1.9 | +0.8 / +1.1 | +6.8 / +3.3 | +7.1 / +1.4 |
| Aisling S2 enemy-DD part | +3.3 / +3.5 | +28.0 / +25.9 | +5.4 / +7.3 | +4.2 / +4.6 | +19.8 / +10.0 | +22.1 / +4.9 |

Reading: in the calibrated model (M1) the three most valuable Gen-16 skills on garrison are Seigel S3, Aisling S1 and the Aisling widget, all in the uncompressed DD/DT channel or the special pool. At face value (M2), and especially on rally, Ursar S2, Ursar S1 and Seigel S2 lead: stat skills. Where these two orderings disagree is exactly where the recommendations below are uncertain.

### 3.5 Widget scoping and trio widget counts

| Captain line | Active widgets on garrison | Active widgets on rally |
|---|---|---|
| Seigel / Ursar / Aisling | 2 (Seigel Lethality, Aisling Defense); Ursar's is dead | **1** (Ursar Attack); Seigel's and Aisling's are dead |
| Seigel / Flora / Vulcanus (Q1) | 2 (Seigel Lethality, Flora Health); Vulcanus's is rally-only | — |
| Seigel / Dominic / Vulcanus (Q2) | — | 2 (Dominic Lethality, Vulcanus Attack) |
| Hervor / Flora / Aisling (Q4) | 3 (Hervor Defense, Flora Health, Aisling Defense) | — |

Each active widget adds +15 to the special pool, ≈×1.115 on that stat with max items and pets. A rally can never have more than two (§3).

## 4. Q1: Garrison (defence), best overall

### 4.1 Recommendation

| | Choice | Confidence |
|---|---|---|
| Captains | **Seigel** (Inf, Gen 16) / **Flora** (Lan, Gen 13) / **Vulcanus** (MM, Gen 13) | Seigel **high**; Flora and Vulcanus **medium** |
| Formation | **5-1-4** (4-1-5 equivalent). The robust part is 40–50% Infantry, a thin Lancer screen, and Marksmen for the rest. With the recommended Nora joiners, which buff only Infantry and Marksmen, 5-1-4 and 4-1-5 lead the complete-lineup check (table 4.e); 4-2-4 and 5-2-3 trail by 7–12. | Infantry share **high**; Lancer/Marksman split **low–medium** |
| Joiners | **Flora + Nora ×3**. It is the best set at 5-1-4 / 4-1-5 (table 4.e) and the most robust to the chance-roll and stacking questions. Flora ×2 + Nora ×2 is close. Reasoning in §9. | medium–low |

What it buys (FIXED, tables 4.c–4.e). The complete lineup (5-1-4, Flora + Nora ×3) against five strong rallies, including a Nora ×4 rally:
- It holds **95–96%** with per-class chance rolls and **80–84%** with single rolls.
- It loses 49–69% of its troops while killing 96–99% of the rally (median exchange 1.6–2.3).
- **Against the all-Gen-16 rally it holds 97–100%.**
- In SHIPPED (the live app) the same lineup holds 72–92%.

### 4.2 Why: the mechanics

1. **A garrison fight is a wall-durability race decided behind the wall.**
   - Every normal hit lands on Infantry first (§4 absorption order). Only the rally's Ambusher procs (20% of its Lancer volleys) reach the Marksmen.
   - The garrison wins if its wall outlasts the rally's damage window while its own Lancers and Marksmen chew through the rally's wall into the rally's damage dealers.
2. **Seigel pulls both levers.**
   - Durability: S3 cuts wall damage by 25% (normal) and 30% (skills) in the uncompressed DT channel. It is the single most valuable Gen-16 skill in M1, worth 47 margin points (table 3.4). S1 adds +25% Health, all classes.
   - Suppression: S2 takes 35% off the Attack of the rally's Lancers and Marksmen, the classes that do the killing.
   - His Lethality widget is garrison-scoped. His S2 self-debuff costs about 2 points.
3. **Flora beats Ursar and Estrella in the Lancer slot.**
   - Flora S2 (own Infantry −25% normal damage taken) composes multiplicatively with Seigel S3, so the wall takes 0.5625× normal damage. Flora S2 also gives her Lancers +25% normal damage.
   - Flora S1 (50% chance, enemy +50% damage taken) and S3 (enemy Infantry +30% damage taken and enemy Marksmen −30% damage dealt, 2 turns in 4) sit in the uncompressed DD/DT channels. Her Health widget is garrison-scoped.
   - **Ursar on a garrison runs a dead widget** (Typhoon Drums is rally-only). His S1 (−25% enemy Attack) stacks with Seigel S2 and Vulcanus S1 into the engine's 0.40 stat floor: 0.65 × 0.80 × 0.75 = 0.39 on the rally's Lancers and Marksmen. His S2 and S3 are offensive.
   - Result (FINAL2): Flora +55 vs Ursar −8 in M1, and +61 vs +52 in M2.
   - **Estrella** (enemy Defense −25%, +15% Atk / +10% Def, Infantry −25% damage taken) is stat-heavy. She beats Flora in M2 single-roll (+47 vs +39) but loses in M1 (+21 vs +55).
4. **Vulcanus beats Aisling in the Marksman slot. This is the real fork.**
   - Vulcanus S3 re-fires every 3 turns for 3 turns from turn 3, so it is continuous once the refresh fix is in. It strips 60% of the rally's Infantry *and Lancer* Defense, which is exactly the wall the garrison has to break. His S1 adds −20% enemy Attack. His widget is rally-only, so it is dead here.
   - Aisling brings +20% damage dealt (S1), −30% enemy damage dealt 1 turn in 3 (S2) and a garrison Defense widget. All real, all smaller.
   - M1 (stat skills compressed): Aisling is ahead by 4–11 points.
   - M2 (face value): Vulcanus is ahead by **66**. Against the Vulcanus-led rallies an Aisling garrison holds only 2–10% on average, because it has no Defense shredder of its own (27–44% against the full panel, which includes the weak Gen-16 rallies).
   - The minimax choice is Vulcanus (worst-case regret 11, vs 74 for Aisling).
5. **Rufus** matches Vulcanus when chance skills roll per class: +55 vs +55 in M1, +52 vs +61 in M2. His S3 (a 20% chance of −50% enemy Lethality) is exactly the kind of skill whose uptime the engine inflates, and with single rolls he falls 9 and 37 points behind (+22 vs +31, +2 vs +39).
6. **The all-Gen-16 trio is 39–66 points worse.** Seigel / Ursar / Aisling (4-1-5) holds 35–57% where the recommended line holds 82–99%. The reasons compound:
   - two garrison-dead or weak pieces: Ursar's widget and Aisling's bursts at 15% credit;
   - no second Infantry damage-taken reducer;
   - no Defense shred against the rally's wall.
7. **Formation (table 4.b).**
   - 4–5 Infantry out of 10 is robust. Walls of 2 (worst-case regret 51–52) and of 7–8 (25–66) are clearly worse in every model.
   - The Lancer-vs-Marksman split is decided by how much Vulcanus S3 and the Ambusher are worth:
     - M1 (compressed Defense shred, Ambusher as an extra volley) leans Lancer-heavy (4-4-2, 5-5-0);
     - M2 (face value) and the Ambusher-as-redirect sensitivity lean Marksman-heavy (4-1-5, 5-0-5);
     - SHIPPED, where Vulcanus S3 is dark, wants 5-5-0.
   - **With Flora/Reina joiners, 4-2-4 / 5-1-4 / 5-2-3 keep worst-case regret at 15–17 across all FIXED models, including redirect.** Lancer-only backlines rise to 26–29 with redirect; Marksman-only backlines to 20. In the FINAL2 matrix (n = 600, five rallies), 4-2-4 beats 5-1-4 in every model: +60 vs +55 (M1), +34 vs +31 (M1 single-roll), +63 vs +61 (M2), +40 vs +39 (M2 single-roll). The earlier sweep with a different joiner set agreed, ranking 5-1-4 (17.3) and 4-2-4 (18.9) as the two most robust. This matches the Gen-15 garrison study's minimax hedge (4-3-3 / 4-2-4) and its finding that the Lancer-heavy ridge is not robust.
   - Correcting the engine's dropped-Ambusher artefact (`amb_fallback`, §10 item 9) *strengthens* the call. 5-1-4 / 4-1-5 / 4-2-4 lead at regret 12–13 (table 4.b, fallback column), while the Lancer-only backlines 5-5-0 and 4-6-0 fall to 31–33: part of their apparent strength was the rally's Ambusher volleys being dropped against a Marksman-less garrison.
   - **With the recommended Nora-based joiners, the balance tips one step toward Marksmen** (table 4.e, the complete-lineup check). Nora's +15% damage dealt and −15% damage taken cover Infantry and Marksmen only, so every Lancer beyond a thin screen is a troop she does not buff.
     - Flora + Nora ×3: 4-1-5 regret 5, 5-1-4 7, 4-2-4 12, 5-2-3 14, 5-5-0 56.
     - **5-1-4 is the recommendation**: 4-1-5 is equivalent within noise, and 5-1-4 keeps one more Infantry in the wall, which also made it the most robust formation in both joiner-agnostic sweeps.

### 4.3 Evidence

**Table 4.a: Captain lines (FINAL2).**

Setup:
- Engine and models: **FIXED / SHIPPED**, models as columns.
- Own formation 5-1-4 (4-1-5 for the Gen-16 trio); joiners Flora + Reina×3; n = 600; seed 4471.
- Margin averaged over 5 rallies:
  - Seigel/Dominic/Vulcanus at 4-1-5 and at 5-2-3, joiners [R,R,R,A];
  - Seigel/Dominic/Vulcanus at 5-1-4, joiners Jessie×4;
  - Seigel/Ursar/Aisling at 5-2-3 (Jessie×4) and at 4-6-0 ([R,R,R,A]).
- Regret is computed within this block.

| Lineup | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret (M1/M2) |
|---|---|---|---|---|---|---|
| **Seigel / Flora / Vulcanus** 5-1-4 | **-37** (14%) / -69 | **+55** (99%) / +11 | **+31** (82%) / +22 | **+61** (99%) / +26 | **+39** (86%) / +34 | 11 |
| Seigel / Flora / Aisling 5-1-4 | **-28** (21%) / -56 | **+60** (100%) / +48 | **+42** (92%) / +53 | **-5** (44%) / +25 | **-27** (27%) / +36 | 74 |
| Seigel / Estrella / Vulcanus 5-1-4 | **-61** (0%) / -71 | **+21** (70%) / -4 | **+4** (50%) / +2 | **+58** (98%) / +51 | **+47** (93%) / +52 | 38 |
| Seigel / Flora / Rufus 5-1-4 | **-37** (16%) / -71 | **+55** (98%) / -5 | **+22** (72%) / +4 | **+52** (95%) / -3 | **+2** (52%) / +2 | 45 |
| Seigel / Ursar / Vulcanus 5-1-4 | **-70** (0%) / -79 | **-8** (39%) / -50 | **-23** (26%) / -47 | **+52** (96%) / -3 | **+40** (88%) / +1 | 67 |
| Hervor / Flora / Aisling 5-1-4 | **-39** (14%) / -61 | **+54** (99%) / +40 | **+31** (83%) / +46 | **-31** (24%) / -35 | **-52** (8%) / -23 | 99 |
| Elif / Flora / Aisling 5-1-4 | **-49** (6%) / -67 | **+46** (97%) / +16 | **+17** (70%) / +26 | **-15** (35%) / -33 | **-38** (18%) / -22 | 85 |
| Seigel / Ursar / Aisling (all Gen-16) 4-1-5 | **-67** (0%) / -71 | **+9** (57%) / -4 | **-8** (39%) / +3 | **-5** (44%) / -8 | **-16** (35%) / -1 | 65 |

**Table 4.b: Formation for Seigel / Flora / Vulcanus.**

Setup:
- Joiners Flora×2 / Reina×2; n = 200 per formation and opponent; seed 4471; FIXED margins by model.
- 4 rallies: Seigel/Dominic/Vulcanus at 4-1-5 (F2R2), 5-2-3 (Jessie×4) and 4-4-2 (Reina×4); Seigel/Ursar/Aisling at 4-6-0 (F2R2).
- "Worst-case regret" = margin points lost against the best formation in the worst column.

| Formation (Inf-Lan-MM) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret | + Ambusher-redirect columns | + 0-Marksman fallback | SHIPPED worst-case regret |
|---|---|---|---|---|---|---|---|---|
| 4-2-4 | +51 | +23 | +57 | +30 | 17 | 17 | 13 | 37 |
| 5-1-4 | +49 | +23 | +54 | +30 | 17 | 17 | 12 | 39 |
| 5-2-3 | +49 | +25 | +53 | +27 | 15 | 16 | 15 | 36 |
| 4-3-3 | +53 | +25 | +55 | +26 | 15 | 18 | 18 | 34 |
| 5-3-2 | +50 | +27 | +51 | +26 | 14 | 21 | 21 | 31 |
| 4-1-5 | +51 | +22 | +59 | +33 | 18 | 18 | 12 | 40 |
| 4-4-2 | +54 | +27 | +54 | +24 | 15 | 24 | 23 | 29 |
| 5-5-0 | +51 | +39 | +42 | +26 | 18 | 26 | 31 | 0 |
| 4-6-0 | +52 | +39 | +41 | +24 | 19 | 29 | 33 | 4 |
| 5-0-5 | +37 | +19 | +48 | +35 | 20 | 20 | 18 | 31 |
| 4-0-6 | +39 | +20 | +52 | +38 | 20 | 20 | 15 | 35 |
| 3-3-4 | +51 | +16 | +56 | +23 | 24 | 24 | 20 | 41 |
| 6-2-2 | +44 | +20 | +47 | +22 | 19 | 22 | 22 | 38 |
| 7-2-1 | +39 | +15 | +41 | +15 | 25 | 30 | 31 | 40 |

**Table 4.c: Raw simulation metrics for the recommendation.**

Setup: Seigel / Flora / Vulcanus 5-1-4, joiners Flora + Nora ×3, the 5 rallies of table 4.e, n = 400 per rally, seed 4471.

| Engine / model | hold or win rate | own losses % | enemy losses % | exchange (median, enemy lost / own lost) | turns |
|---|---|---|---|---|---|
| FIXED M1 | 96% | 51.9 | 99.4 | 2.09 | 10.4 |
| FIXED M2 | 95% | 48.6 | 99.4 | 2.27 | 10.9 |
| FIXED M1 single-roll | 80% | 68.7 | 96.2 | 1.57 | 13.1 |
| FIXED M2 single-roll | 84% | 65.2 | 97.8 | 1.70 | 14.2 |
| SHIPPED M1 | 72% | 72.4 | 93.1 | 1.45 | 20.3 |
| SHIPPED M2 | 81% | 65.4 | 96.2 | 1.63 | 31.1 |
| SHIPPED M1 single-roll | 83% | 66.4 | 97.4 | 1.60 | 19.2 |
| SHIPPED M2 single-roll | 92% | 59.8 | 98.9 | 1.77 | 29.2 |

**Table 4.d: Per opponent (Seigel / Flora / Vulcanus 5-1-4 with Flora + Nora ×3, FINAL3, n = 400, seed 4471; FIXED / SHIPPED, FIXED hold rate in brackets; SDV = Seigel/Dominic/Vulcanus, G16 = Seigel/Ursar/Aisling; joiners F2R2 = Flora ×2 + Reina ×2, N4 = Nora ×4, Jx4 = Jessie ×4, R4 = Reina ×4).** The hardest opponent is the Nora ×4 rally when chance skills roll once per turn.

| Opponent | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll |
|---|---|---|---|---|---|
| R SDV 4-1-5 F2R2 | **-66** (0%) / -60 | **+33** (83%) / +54 | **+29** (76%) / +55 | **+28** (78%) / +56 | **+19** (75%) / +58 |
| R SDV 5-1-4 N4 | **-61** (0%) / -74 | **+49** (98%) / -21 | **+4** (52%) / +3 | **+45** (98%) / -15 | **+4** (53%) / +8 |
| R SDV 5-2-3 Jx4 | **-46** (0%) / -65 | **+59** (100%) / +34 | **+41** (96%) / +43 | **+61** (100%) / +44 | **+44** (98%) / +50 |
| R SDV 4-4-2 R4 | **-55** (0%) / -72 | **+50** (100%) / +9 | **+22** (78%) / +23 | **+57** (100%) / +29 | **+37** (94%) / +37 |
| R G16 4-6-0 F2R2 | **-32** (10%) / -63 | **+47** (99%) / +27 | **+43** (97%) / +32 | **+63** (100%) / +39 | **+59** (100%) / +43 |

**Table 4.e: Complete-lineup check (FINAL3)**: captains × formation × the two recommended joiner sets.

Setup:
- Seigel / Flora / Vulcanus; n = 400; seed 4471; FIXED / SHIPPED, FIXED hold rate in brackets.
- 5 rallies: Seigel/Dominic/Vulcanus at 4-1-5 (Flora ×2, Reina ×2), 5-1-4 (Nora ×4), 5-2-3 (Jessie ×4) and 4-4-2 (Reina ×4); Seigel/Ursar/Aisling at 4-6-0 (Flora ×2, Reina ×2).
- Regret is within this block.
- Reading: Flora + Nora ×3 beats Flora ×2 + Nora ×2 at every formation in SHIPPED. In FIXED at 5-1-4 / 4-1-5 it wins on worst-case regret, winning the single-roll columns while trailing by 4–5 with per-class rolls.

| Lineup | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret (M1/M2) |
|---|---|---|---|---|---|---|
| Seigel / Flora / Vulcanus 4-1-5 — Flora, Nora ×3 | **-54** (1%) / -67 | **+49** (95%) / +19 | **+25** (76%) / +29 | **+53** (96%) / +31 | **+35** (86%) / +39 | 5 |
| **Seigel / Flora / Vulcanus 5-1-4 — Flora, Nora ×3** | **-52** (2%) / -67 | **+47** (96%) / +21 | **+28** (80%) / +31 | **+51** (95%) / +31 | **+33** (84%) / +39 | 7 |
| Seigel / Flora / Vulcanus 5-1-4 — Flora ×2, Nora ×2 | **-46** (5%) / -72 | **+51** (97%) / -8 | **+20** (70%) / +9 | **+55** (97%) / +6 | **+27** (76%) / +20 | 8 |
| Seigel / Flora / Vulcanus 4-1-5 — Flora ×2, Nora ×2 | **-47** (4%) / -73 | **+53** (96%) / -10 | **+19** (67%) / +5 | **+58** (96%) / +5 | **+30** (80%) / +17 | 9 |
| Seigel / Flora / Vulcanus 4-2-4 — Flora, Nora ×3 | **-57** (0%) / -69 | **+44** (91%) / +11 | **+17** (65%) / +22 | **+46** (91%) / +20 | **+24** (71%) / +30 | 12 |
| Seigel / Flora / Vulcanus 5-2-3 — Flora, Nora ×3 | **-56** (0%) / -68 | **+44** (92%) / +12 | **+20** (69%) / +23 | **+44** (90%) / +20 | **+21** (67%) / +30 | 14 |
| Seigel / Flora / Vulcanus 4-2-4 — Flora ×2, Nora ×2 | **-50** (2%) / -73 | **+51** (95%) / -15 | **+13** (60%) / -1 | **+53** (94%) / -4 | **+20** (67%) / +8 | 15 |
| Seigel / Flora / Vulcanus 5-2-3 — Flora ×2, Nora ×2 | **-50** (2%) / -73 | **+50** (97%) / -13 | **+14** (63%) / +3 | **+51** (95%) / -5 | **+17** (63%) / +11 | 17 |
| Seigel / Flora / Vulcanus 4-3-3 — Flora, Nora ×3 | **-60** (0%) / -70 | **+39** (86%) / +2 | **+8** (52%) / +13 | **+37** (81%) / +8 | **+10** (53%) / +19 | 25 |
| Seigel / Flora / Vulcanus 4-3-3 — Flora ×2, Nora ×2 | **-53** (1%) / -73 | **+49** (94%) / -20 | **+8** (53%) / -6 | **+48** (90%) / -15 | **+9** (53%) / -1 | 25 |
| Seigel / Flora / Vulcanus 5-5-0 — Flora ×2, Nora ×2 | **-57** (0%) / -68 | **+38** (81%) / -1 | **+10** (52%) / +5 | **+20** (60%) / -12 | **-6** (33%) / -6 | 41 |
| Seigel / Flora / Vulcanus 5-5-0 — Flora, Nora ×3 | **-65** (0%) / -67 | **+18** (60%) / +10 | **+2** (43%) / +13 | **+2** (43%) / -0 | **-12** (27%) / +3 | 56 |

### 4.4 What flips the answer

| Assumption changed | Effect on the Q1 answer |
|---|---|
| Stat skills compressed (M1 only) | Aisling edges Vulcanus by 4–11 points. With Flora/Reina joiners, formations lean Lancer (4-4-2, 5-5-0) by 1–4 points; with Nora joiners 4-1-5 / 5-1-4 still lead (table 4.e). Captains otherwise unchanged. |
| Stat skills at face value (M2 only) | Vulcanus's lead grows to 66. Estrella matches Flora (ahead in M2 single-roll, +47 vs +39). Formations lean Marksman (4-1-5). |
| Chance skills roll once per turn | Flora's value roughly halves as captain and as joiner, so shift joiners to Flora + Nora ×3 (§9). Captains unchanged: Flora keeps the minimax even in the single-roll columns. |
| Duplicate joiners stack additively | Joiners go Nora-heavy (Nora ×4, Flora + Nora ×3); Flora ×2 + Reina ×2 drops out (§9). |
| SHIPPED engine (the live app) | Aisling over Vulcanus by 31–37 (M1); 5-5-0 / 4-6-0 formations; Nora / Reina-only joiners. |
| `K_skill` 0.15 → 1.0 | No flip. Aisling gains in M1; Vulcanus keeps a 45–48 lead in M2. |
| Stat floor 0.40 → 0.10 | No captain flip. Attack- and Defense-debuff joiners (Ursar, Hendrik) become worth a slot. |
| Ambusher as a redirect | Pushes the formation toward Marksmen (5-1-4 / 4-1-5), the same direction as the recommendation. |

### 4.5 Ranked alternatives (garrison captains, FIXED worst-case regret from table 4.a)

1. **Seigel / Flora / Vulcanus** (11).
2. Seigel / Estrella / Vulcanus (38): the pick if test 1 shows stat skills act at face value.
3. Seigel / Flora / Rufus (45): if Vulcanus is unavailable; fragile if chance skills roll once per turn.
4. Seigel / Ursar / Aisling, all Gen-16 (65): 4-6-0 or 4-1-5 (§1).
5. Seigel / Ursar / Vulcanus (67): good only at face value.
6. Seigel / Flora / Aisling (74): best in M1 and in SHIPPED, collapses at face value against Vulcanus rallies.
7. Elif / Flora / Aisling (85) and Hervor / Flora / Aisling (99): see Q4.

## 5. Q2: Rally (offence), best overall

### 5.1 Recommendation

| | Choice | Confidence |
|---|---|---|
| Captains | **Seigel** (Inf, Gen 16) / **Dominic** (Lan, Gen 14) / **Vulcanus** (MM, Gen 13) | Seigel and Vulcanus **high–medium**; Dominic over Ursar **medium–low**, because it is decided by the stat-compression model (§5.2 point 4) |
| Formation | **4-1-5**, or 5-1-4 (equivalent) | **high** in FIXED; also the best combined choice with SHIPPED |
| Joiners | **Flora + Nora ×3**; Nora ×3 + Ahmose if Flora's chance skill rolls once per turn. Reasoning in §9. | medium–low |

What it buys (FIXED, tables 5.c–5.e). The complete lineup (4-1-5, Flora + Nora ×3) against five strong garrisons:
- It wins **49–78%** depending on the model (M1 49%, M1 single-roll 59%, M2 63%, M2 single-roll 78%).
- **Against the all-Gen-16 garrison it wins 100%.**
- Rally is the harder role. Against the strongest garrison in the panel (the Q1 captains at 4-2-4 with Flora ×2 + Reina ×2) it wins only 13–64%, so a real rally needs a stat edge.
- In SHIPPED it wins only 25–39%, because Vulcanus S3 and Dominic S2 go dark there.

### 5.2 Why: the mechanics

1. **A rally wins by breaking the garrison's wall before its own wall breaks.** Its killers are its Marksmen and Lancers; its Infantry buy time.
2. **Seigel is still the best rally Infantry captain in every model and both engine variants**, although his widget is dead on a rally.
   - S2 takes 35% off the garrison's Lancer and Marksman Attack, i.e. off the classes that kill the rally's wall.
   - S3 and S1 make that wall last.
   - The −20% own-Infantry Attack costs 2 points (M1) to 6 (M2).
3. **Vulcanus is the best rally Marksman in every FIXED model.**
   - S3 permanently strips 60% of the garrison's Infantry and Lancer Defense, so the garrison's wall melts. S1 adds −20% garrison Attack. His rally Attack widget is live.
   - Aisling on a rally has a dead widget and bursts at 15% credit. Seigel/Dominic/Aisling trails by 7 points (M1) and **68** (M2).
4. **Dominic over Ursar is the model-dependent call.**
   - Dominic's value is almost all damage dealt / damage taken, which every model credits in full:
     - S1: +20% normal damage for all troops;
     - S2: +60% on each Lancer strike, plus +25% damage taken on the struck class for a turn. It is re-applied on every Lancer strike, so the garrison's front class is permanently poisoned while his Lancers live. In SHIPPED it is dark after turn 1.
     - S3: −15% damage taken and +15% damage dealt for Infantry and Marksmen;
     - a live rally Lethality widget.
   - Ursar's value is mostly stat: S1 −25% enemy Attack, S2 +30% Lancer/Marksman Lethality and −30% enemy Defense every other turn. Only S3's +25% target damage taken is uncompressed.
   - Results (FINAL2, 4-1-5):
     - M1 (compressed): Dominic wins by 23; with single-roll by 37.
     - M2 (face value): Ursar wins by 14–17, and by 35–40 in the Q5 matrix, whose 4-3-3 / 5-2-3 rallies are 20–30% Lancers.
   - Minimax regret: Dominic 17 vs Ursar 37. This is the single most model-sensitive call in the report, and in-game test 1 (§11) settles it.
5. **Formation 4-1-5.**
   - The Marksmen carry the damage: Vulcanus S3's Marksman Attack pulses and the T12 Starfire ramp (+12% Marksman damage dealt per 5-turn step) both scale with Marksman count.
   - A **10% Lancer screen is enough** to keep Dominic's S2 poison on the garrison's front (it re-applies on every Lancer strike) and to throw Ambusher volleys at the garrison's Marksmen.
   - 40% Infantry absorbs the return fire.
   - Worst-case regret is 2 across all FIXED models (3 with Ambusher-as-redirect) and 10 in SHIPPED. Lancer-heavy rallies (5-5-0, 4-6-0) are worst in FIXED (32–39). Lancer-free rallies (5-0-5, 4-0-6) are worst in M1 (31–32): without Lancers there is no Dominic S2 poison. SHIPPED rates them best, consistent with the poison being dark there.
   - Walls of 2 or 7–8 cost 31–63 regret points (earlier sweep).
   - Correcting the dropped-Ambusher artefact (`amb_fallback`) keeps 4-1-5 on top (regret 1.8, or 2.5 with redirect). Lancer-containing rallies gain 1–5 points, because their Ambusher volleys now land on Marksman-less garrisons.

### 5.3 Joiners (rally)

**Flora + Nora ×3.**
- Nora's +15% damage dealt and −15% damage taken cover the 90% of a 4-1-5 rally that are Infantry and Marksmen.
- One Flora adds the enemy-damage-taken channel.
- Worst-case regret 29 across FIXED models, roll modes and both stacking rules; table 9.d. With it the rally wins 49–78% against the five-garrison joiner panel (FIXED).
- Rally joiner advice is the most model-sensitive in the report: the best set moves from Flora ×4 (per-class rolls, multiplicative stacking) to Nora ×3 + Ahmose (single rolls or additive stacking).

### 5.4 Evidence

**Table 5.a: Captain lines (FINAL2).**

Setup:
- Engine and models: **FIXED / SHIPPED**, models as columns.
- Own formation 4-1-5 (the Gen-16 trio also at its own best, 4-6-0); joiners Reina×3 + Ahmose; n = 600; seed 4471.
- 5 garrisons: Seigel/Flora/Vulcanus at 5-1-4, 5-2-3 and 5-5-0 (all Flora + Reina×3); Seigel/Flora/Aisling 5-1-4 (Flora + Reina×3); Seigel/Ursar/Aisling 4-1-5 (Ahmose, Wu Ming, Bahiti, Nora).

| Lineup | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret (M1/M2) |
|---|---|---|---|---|---|---|
| **Seigel / Dominic / Vulcanus** 4-1-5 | **+60** (100%) / +67 | **-34** (21%) / -27 | **-10** (40%) / -33 | **-5** (45%) / -22 | **+21** (70%) / -28 | 17 |
| Seigel / Flora / Vulcanus 4-1-5 | **+63** (100%) / +65 | **-28** (22%) / -34 | **-23** (26%) / -35 | **+0** (46%) / -30 | **+9** (54%) / -33 | 26 |
| Seigel / Ursar / Vulcanus 4-1-5 | **+34** (88%) / +56 | **-57** (7%) / -58 | **-47** (8%) / -59 | **+11** (61%) / -29 | **+35** (88%) / -36 | 37 |
| Seigel / Estrella / Vulcanus 4-1-5 | **+41** (93%) / +64 | **-54** (7%) / -43 | **-44** (8%) / -47 | **-1** (47%) / +22 | **+22** (70%) / +14 | 35 |
| Seigel / Dominic / Aisling 4-1-5 | **+55** (99%) / +72 | **-41** (19%) / +4 | **-25** (27%) / -5 | **-73** (0%) / -38 | **-65** (1%) / -44 | 100 |
| Seigel / Ursar / Aisling (all Gen-16) 4-6-0 | **+40** (94%) / +72 | **-50** (3%) / -10 | **-37** (8%) / -16 | **-54** (3%) / -18 | **-40** (13%) / -26 | 75 |
| Seigel / Ursar / Aisling (all Gen-16) 4-1-5 | **+20** (75%) / +65 | **-63** (3%) / -38 | **-55** (3%) / -44 | **-64** (1%) / -41 | **-53** (6%) / -48 | 88 |

**Table 5.b: Formation for Seigel / Dominic / Vulcanus.**

Setup:
- Joiners Flora×2 / Reina×2; n = 200 per formation and opponent; seed 4471; FIXED margins by model.
- 4 garrisons: Seigel/Flora/Vulcanus at 4-2-4 (F2R2), 5-1-4 (Reina×4) and 5-5-0 (Ahmose, Wu Ming×2, Nora); Seigel/Ursar/Aisling at 4-6-0 (Ahmose, Wu Ming, Bahiti, Nora).

| Formation (Inf-Lan-MM) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret | + Ambusher-redirect columns | SHIPPED worst-case regret |
|---|---|---|---|---|---|---|---|
| 4-1-5 | +5 | -5 | +18 | +13 | 2 | 3 | 10 |
| 5-1-4 | +7 | -7 | +17 | +9 | 7 | 7 | 10 |
| 3-1-6 | -2 | -10 | +16 | +14 | 9 | 9 | 13 |
| 4-2-4 | +4 | -9 | +13 | +4 | 11 | 12 | 13 |
| 5-2-3 | +4 | -10 | +11 | +0 | 15 | 17 | 13 |
| 4-3-3 | +1 | -12 | +6 | -4 | 20 | 22 | 16 |
| 5-3-2 | -0 | -13 | +5 | -8 | 24 | 26 | 17 |
| 4-0-6 | -24 | -20 | +3 | +11 | 31 | 31 | 7 |
| 5-0-5 | -24 | -23 | -2 | +2 | 32 | 32 | 5 |
| 5-5-0 | -7 | -6 | -14 | -13 | 32 | 38 | 12 |
| 4-6-0 | -10 | -6 | -17 | -13 | 35 | 39 | 13 |
| 6-2-2 | -3 | -14 | +6 | -6 | 21 | 23 | 17 |
| 7-1-2 | -6 | -18 | +5 | -5 | 21 | 21 | 17 |

**Table 5.c: Raw simulation metrics for Seigel / Dominic / Vulcanus 4-1-5** (joiners Flora + Nora ×3, the 5 garrisons of table 5.e, n = 400 per garrison, seed 4471).

| Engine / model | hold or win rate | own losses % | enemy losses % | exchange (median, enemy lost / own lost) | turns |
|---|---|---|---|---|---|
| FIXED M1 | 49% | 82.3 | 78.7 | 1.13 | 14.3 |
| FIXED M2 | 63% | 74.1 | 86.7 | 1.58 | 15.4 |
| FIXED M1 single-roll | 59% | 81.2 | 86.2 | 1.24 | 16.5 |
| FIXED M2 single-roll | 78% | 72.5 | 94.1 | 1.59 | 17.7 |
| SHIPPED M1 | 25% | 95.1 | 65.4 | 0.71 | 24.9 |
| SHIPPED M2 | 39% | 91.3 | 72.3 | 0.81 | 40.8 |
| SHIPPED M1 single-roll | 25% | 95.7 | 65.6 | 0.69 | 24.1 |
| SHIPPED M2 single-roll | 37% | 90.7 | 71.2 | 0.84 | 39.2 |

**Table 5.d: Per opponent (Seigel / Dominic / Vulcanus 4-1-5 with Flora + Nora ×3, FINAL3, n = 400, seed 4471; FIXED / SHIPPED, FIXED win rate in brackets; SFV = Seigel/Flora/Vulcanus, G16 = Seigel/Ursar/Aisling; joiners F2R2 = Flora ×2 + Reina ×2, N4 = Nora ×4, R4 = Reina ×4, A = Ahmose, WM = Wu Ming, B = Bahiti, N = Nora).** It crushes the Gen-16 garrison in FIXED, but not in SHIPPED. Against Aisling garrisons (FINAL2), it wins only when stat skills act at face value (M2: 91–100%, M1: 0–11%).

| Opponent | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll |
|---|---|---|---|---|---|
| G SFV 4-2-4 F2R2 | **+62** (100%) / +74 | **-42** (13%) / +12 | **-3** (56%) / -2 | **-34** (19%) / +10 | **+3** (64%) / -0 |
| G SFV 5-2-3 N4 | **+71** (100%) / +66 | **-17** (36%) / -51 | **-11** (45%) / -51 | **+1** (64%) / -51 | **+6** (73%) / -52 |
| G SFV 5-1-4 R4 | **+69** (100%) / +65 | **-22** (30%) / -47 | **-14** (39%) / -47 | **-17** (33%) / -50 | **-6** (50%) / -51 |
| G SFV 5-5-0 A,WM,WM,N | **+71** (100%) / +61 | **+2** (65%) / -55 | **-5** (57%) / -53 | **+40** (100%) / -28 | **+35** (100%) / -28 |
| G G16 4-6-0 A,WM,B,N | **+83** (100%) / +68 | **+62** (100%) / -7 | **+57** (100%) / +3 | **+73** (100%) / +25 | **+69** (100%) / +33 |

**Table 5.e: Complete-lineup check (FINAL3)**: captains × formation × the two recommended joiner sets.

Setup:
- Seigel / Dominic / Vulcanus; n = 400; seed 4471; FIXED / SHIPPED, FIXED win rate in brackets.
- 5 garrisons: Seigel/Flora/Vulcanus at 4-2-4 (Flora ×2, Reina ×2), 5-2-3 (Nora ×4), 5-1-4 (Reina ×4) and 5-5-0 (Ahmose, Wu Ming ×2, Nora); Seigel/Ursar/Aisling at 4-6-0 (Ahmose, Wu Ming, Bahiti, Nora).
- Regret is within this block.
- Reading: 5-1-4 and 4-1-5 are equivalent (11–13). With Flora + Nora ×3, the SHIPPED margins are 19–29 points better than with Flora ×2 + Nora ×2.

| Lineup | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret (M1/M2) |
|---|---|---|---|---|---|---|
| Seigel / Dominic / Vulcanus 5-1-4 — Flora, Nora ×3 | **+69** (100%) / +63 | **-2** (50%) / -26 | **+6** (61%) / -25 | **+11** (59%) / -15 | **+18** (70%) / -15 | 11 |
| Seigel / Dominic / Vulcanus 4-1-5 — Flora ×2, Nora ×2 | **+73** (100%) / +57 | **+6** (58%) / -52 | **-6** (47%) / -49 | **+19** (69%) / -46 | **+14** (67%) / -43 | 12 |
| **Seigel / Dominic / Vulcanus 4-1-5 — Flora, Nora ×3** | **+71** (100%) / +67 | **-4** (49%) / -30 | **+5** (59%) / -30 | **+13** (63%) / -19 | **+22** (78%) / -20 | 13 |
| Seigel / Dominic / Vulcanus 5-1-4 — Flora ×2, Nora ×2 | **+70** (100%) / +54 | **+9** (62%) / -50 | **-5** (47%) / -47 | **+17** (66%) / -44 | **+10** (62%) / -40 | 14 |
| Seigel / Dominic / Vulcanus 3-1-6 — Flora ×2, Nora ×2 | **+74** (100%) / +56 | **-1** (52%) / -54 | **-10** (43%) / -53 | **+20** (72%) / -50 | **+17** (73%) / -49 | 16 |
| Seigel / Dominic / Vulcanus 3-1-6 — Flora, Nora ×3 | **+72** (100%) / +68 | **-9** (42%) / -36 | **+0** (54%) / -37 | **+14** (67%) / -28 | **+24** (81%) / -30 | 19 |
| Seigel / Dominic / Vulcanus 5-2-3 — Flora, Nora ×3 | **+67** (100%) / +60 | **-15** (34%) / -38 | **-9** (40%) / -38 | **-4** (43%) / -32 | **+1** (47%) / -32 | 25 |
| Seigel / Dominic / Vulcanus 4-2-4 — Flora ×2, Nora ×2 | **+71** (100%) / +54 | **-3** (47%) / -56 | **-16** (35%) / -54 | **+7** (55%) / -55 | **-1** (48%) / -51 | 25 |
| Seigel / Dominic / Vulcanus 4-2-4 — Flora, Nora ×3 | **+70** (100%) / +64 | **-16** (33%) / -40 | **-9** (40%) / -40 | **-1** (47%) / -34 | **+7** (57%) / -34 | 26 |
| Seigel / Dominic / Vulcanus 5-0-5 — Flora, Nora ×3 | **+63** (100%) / +66 | **-19** (35%) / -9 | **-6** (48%) / -14 | **+8** (59%) / +3 | **+19** (77%) / -2 | 28 |
| Seigel / Dominic / Vulcanus 5-0-5 — Flora ×2, Nora ×2 | **+62** (100%) / +59 | **-20** (34%) / -39 | **-17** (36%) / -40 | **+4** (56%) / -30 | **+10** (66%) / -31 | 29 |
| Seigel / Dominic / Vulcanus 5-2-3 — Flora ×2, Nora ×2 | **+69** (100%) / +51 | **-0** (50%) / -56 | **-16** (34%) / -53 | **+6** (52%) / -54 | **-5** (41%) / -50 | 29 |

### 5.5 What flips the answer

| Assumption changed | Effect on the Q2 answer |
|---|---|
| Stat skills at face value (M2 only) | **Ursar becomes the rally Lancer**: +14–17 at 4-1-5, +35–40 with 20–30% Lancers. Take Seigel / Ursar / Vulcanus, and consider 5-2-3 / 4-3-3 to feed Ursar's Lancer-scaled S2 and S3. |
| Stat skills compressed (M1 only) | Dominic by 23–37; Flora is level with Dominic (+6 with per-class rolls, −13 with single rolls). |
| Chance skills roll once per turn | Dominic's edge over Flora grows; joiners go to Nora ×3 + Ahmose. |
| Duplicate joiners stack additively | Joiners go to Nora ×3 + Ahmose (§9). |
| SHIPPED engine (the live app) | Estrella / Karol with Viveca-type lines; Lancer-free (5-0-5) or Lancer-heavy formations; Nora-heavy joiners. |
| `K_skill` 0.15 → 1.0 | No flip: Dominic leads Ursar by 42–50 in M1; Ursar leads by 14–22 in M2. |
| Ambusher as a redirect | No change (4-1-5 regret 3). |

### 5.6 Ranked alternatives (rally captains, FIXED worst-case regret from table 5.a)

1. **Seigel / Dominic / Vulcanus** (17).
2. Seigel / Flora / Vulcanus (26): if Dominic is unavailable; loses 12–13 when chance skills roll once per turn.
3. Seigel / Estrella / Vulcanus (35): the face-value alternative.
4. Seigel / Ursar / Vulcanus (37): the best rally if stat skills act at face value (test 1).
5. Seigel / Ursar / Aisling, all Gen-16, at 4-6-0 (75); Seigel / Dominic / Aisling (100). **Aisling does not belong on a rally**: her widget is dead there, and she has no Defense shred.

## 6. Q3: Garrison with Seigel but without Aisling

### 6.1 Recommendation

**Same line as Q1: Seigel / Flora / Vulcanus, 5-1-4, same joiners (§9).**
- The Q1 answer already leaves Aisling out: Vulcanus is the more robust garrison Marksman under correct mechanics (§4.2 point 4).
- Q3 costs nothing in FIXED.
- **In SHIPPED (the live app), however, Aisling is the better garrison Marksman.** There, Seigel / Flora / Aisling beats Seigel / Flora / Vulcanus by 31–37 margin points in M1 and ties it in M2 (FINAL2), because Vulcanus S3 goes dark after turn 3. Martin will see the app disagree with this section until the refresh fix lands.

**Marksman replacement ranking** (table 6.a):

1. **Vulcanus** (worst-case regret 15). Best or near-best in every FIXED model, and the only Marksman with a permanent Defense shred on the rally's wall.
2. **Rufus** (regret 67 in this matrix, 45 in FINAL2).
   - Level with Vulcanus when chance skills roll per class.
   - His S2 (+60% Marksman Attack per strike, target +25% damage taken) is uncompressed.
   - His S3 (a 20% chance of −50% enemy Lethality) is a per-class-rolled chance skill, so with single rolls he loses 24–53 points, where Vulcanus loses 13–24.
   - Rufus S2 is also one of the skills the refresh defect darkens, so in SHIPPED he looks worse still.
3. **Everyone else trails Vulcanus by 77–94 points in the face-value model (M2): Cara, Bradley, Ligeia, Xura, Viveca, Hendrik.**
   - Their best skills are ±20–25% stat buffs or debuffs, and several carry rally-only widgets.
   - Cara S3 (a bypass burst on enemy Lancers and Marksmen) is credited at 15% of face value. That is the known under-modelled mechanic from the Gen-15 study, so treat Cara's rank as a floor.
4. **Aisling**, for reference: best in M1 (+49), collapses in M2 (−49) against Vulcanus rallies.

If you prefer to keep **Ursar** instead of Flora (Seigel / Ursar / Vulcanus): +52 in M2 but −8 in M1 (FINAL2). The dead rally-only widget and the missing second Infantry damage-taken reducer put it 63 points behind Seigel / Flora / Vulcanus in M1.

### 6.2 Evidence

**Table 6.a: Marksman replacements (`sG_Q3`, FIXED / SHIPPED).**

Setup:
- Own formations 4-3-3 and 5-2-3, averaged; joiners Flora, Reina, Ahmose, Wu Ming; n = 200; seed 4471.
- 2 rallies: Seigel/Dominic/Vulcanus 5-2-3 (Flora×2, Reina, Ahmose) and 5-1-4 (Jessie×4).
- Regret is against the best line in this matrix.

| Captains | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret (M1/M2) |
|---|---|---|---|---|---|---|
| Seigel / Flora / Vulcanus | **-58** (0%) / -61 | **+38** (85%) / +34 | **+25** (75%) / +43 | **+33** (82%) / +35 | **+16** (65%) / +44 | 15 |
| Seigel / Estrella / Vulcanus | **-68** (0%) / -61 | **-11** (33%) / +26 | **-12** (30%) / +27 | **+31** (81%) / +58 | **+31** (80%) / +58 | 59 |
| Seigel / Estrella / Rufus | **-68** (0%) / -62 | **-9** (35%) / +17 | **-24** (16%) / +17 | **+18** (66%) / +54 | **-23** (23%) / +50 | 63 |
| Seigel / Flora / Rufus | **-57** (0%) / -62 | **+37** (83%) / +24 | **+13** (61%) / +35 | **+18** (64%) / +27 | **-35** (12%) / +32 | 67 |
| Seigel / Flora / Cara | **-62** (0%) / -54 | **+14** (60%) / +46 | **-10** (31%) / +50 | **-44** (3%) / +53 | **-54** (0%) / +56 | 85 |
| Seigel / Flora / Aisling | **-52** (0%) / -41 | **+49** (94%) / +62 | **+39** (88%) / +64 | **-49** (1%) / +49 | **-56** (0%) / +55 | 87 |
| Seigel / Estrella / Aisling | **-64** (0%) / -39 | **+10** (56%) / +60 | **+9** (56%) / +60 | **-47** (2%) / +62 | **-49** (0%) / +62 | 81 |
| Seigel / Flora / Bradley | **-56** (0%) / -49 | **+34** (79%) / +54 | **+15** (61%) / +54 | **-47** (3%) / +45 | **-57** (0%) / +49 | 88 |
| Seigel / Flora / Ligeia | **-60** (0%) / -53 | **+24** (69%) / +49 | **+8** (54%) / +53 | **-51** (1%) / +40 | **-57** (0%) / +48 | 88 |
| Seigel / Flora / Xura | **-56** (0%) / -48 | **+37** (82%) / +56 | **+21** (69%) / +58 | **-55** (0%) / +36 | **-62** (0%) / +45 | 93 |
| Seigel / Flora / Viveca | **-64** (0%) / -56 | **+11** (56%) / +45 | **-14** (30%) / +49 | **-57** (0%) / +30 | **-63** (0%) / +41 | 95 |
| Seigel / Flora / Hendrik | **-69** (0%) / -64 | **-15** (30%) / +14 | **-35** (6%) / +28 | **-61** (0%) / +7 | **-65** (0%) / +22 | 97 |

**What flips Q3:**
- In M1 alone, Aisling edges Vulcanus by 4–11, so Q3's constraint would cost that much.
- In SHIPPED (the live app), Aisling is clearly better (31–37 in M1).
- Under M2, or with the refresh fix and a minimax view, Vulcanus. Nothing else in the Marksman pool comes close under any assumption tested.

## 7. Q4: Garrison with Aisling but without Seigel

### 7.1 Recommendation

| | Choice | Confidence |
|---|---|---|
| Captains | **Hervor** (Inf, Gen 12) / **Flora** (Lan, Gen 13) / **Aisling** (MM, Gen 16) | Hervor **medium**; the line as a whole **low** (see the warning) |
| Formation | **5-5-0** (hedge: 5-4-1, see 7.2 point 4) | low–medium |
| Joiners | **Flora ×2 + Reina ×2**. Nora is wasted without Marksmen. | low–medium |

**Warning, and the key insight for Q4.**
- This garrison is only safe if hero stat skills are compressed (M1). There it holds 74–92% against Seigel/Dominic/Vulcanus rallies.
- If stat skills act at face value (M2), **Aisling garrisons hold on average 0–10% against Vulcanus-led rallies**, and never more than 23% in any single matchup. That holds whatever the Infantry captain, formation or joiners, and with or without Seigel: margins run −21 … −83 across about 500 such cells in six matrices.
- Nothing in an Aisling line answers Vulcanus's permanent −60% Defense on the wall and the Lancers.
- If the Q4 constraint is "no Seigel", the change that protects the garrison is **Vulcanus in the Marksman slot**, not a better Infantry captain. Test 1 (§11) tells you whether this matters.

### 7.2 Why: the mechanics

1. **Hervor is the closest copy of Seigel's wall.**
   - Hervor S2 has exactly Seigel S3's numbers: Infantry −25% damage taken from normal attacks, −30% from skills.
   - His S3 adds another Infantry −15% damage taken (+10% normal damage), and his +15% Defense widget is garrison-scoped.
   - He lacks Seigel S2 (−35% on the rally's Lancer and Marksman Attack) and S1 (+25% Health). He brings +25% Lethality instead.
   - Losing Seigel costs 12–15 margin points in M1 (+37 vs +49; +24 vs +39) and 11–14 in M2 (table 7.a).
2. **Next best Infantry captains:**
   - Hank (29; his S1 is +25% Lethality) and Gisela (31).
   - Elif (43): the best non-Seigel captain in M2, through S1's −25% enemy Attack and S3's per-strike +30% Infantry Defense, but weak in M1.
   - Wu Ming (45).
   - Gatot, Magnus, Edith, Gregory and Ahmose trail at 66–76.
3. **Flora over Estrella** (regret 18 vs 55) for the same reasons as Q1. In SHIPPED, Estrella is better, because Flora S1 is partly dark there.
4. **Formation: Lancer-heavy.** This is the one line in the report that wants few Marksmen, and the reason is Vulcanus's absence.
   - Without a Defense shredder, the garrison's Marksmen have no dedicated payoff. Aisling's Marksman bursts are credited at 15%, while her S1 (+20% damage dealt) and her Defense widget apply to every class.
   - Flora's S2 (+25% Lancer normal damage) and S3 reward Lancer contact.
   - 50% Lancers behind 50% Infantry make a deep double wall.
   - 5-5-0 and 4-6-0 have worst-case regret 4 in every FIXED model, including Ambusher-as-redirect, and 4–10 in SHIPPED (table 7.b).
   - **The dropped-Ambusher artefact flattered them** (§10 item 9). With a Marksman-less target the engine drops the rally's Ambusher volleys. Corrected (`amb_fallback`: they strike the front), every formation with 4–5 Infantry and at least one Lancer lands within 6–8 regret points of the best (5-0-5: 14).
   - Across *all* readings (FIXED core, redirect, fallback, SHIPPED), 5-5-0 (worst case 8) and 4-6-0 (10) remain the most robust choices, ahead of 5-4-1 (17) and 4-4-2 (24). The formation choice is flat under correct mechanics and Lancer-heavy under everything else.
   - The other assumption in a 0-Marksman line is that Aisling's all-troops skills and widget stay live with no Marksmen (§10 item 11). Real-game support for it: Martin's meta note in `GAME_RULES` records 6-4-0 garrisons led by a Marksman hero (Bradley) "because his skills are class-agnostic". Only her Marksman bursts, credited at 15% anyway, are lost.
   - **Hedge:** 5-4-1 keeps a 10% Marksman screen at a FIXED worst-case regret of 8–10, against 4–8 for 5-5-0.
   - In the joiner matrix (table 7.c), 4-1-5 with the same joiners is level with 5-5-0 (regret 20 vs 21). Several formations are nearly interchangeable here; what matters more is the M2 warning above.
5. **Three live widgets** (Hervor Defense, Flora Health, Aisling Defense): the most of any line in this report, and Aisling's widget is the reason she belongs on a garrison rather than a rally.

### 7.3 Evidence

**Table 7.a: Infantry replacements (`sG_Q4`, FIXED / SHIPPED).**

Setup:
- Own formations 4-3-3 and 5-2-3, averaged; joiners Flora, Reina, Ahmose, Wu Ming; n = 200; seed 4471.
- 2 rallies: Seigel/Dominic/Vulcanus 5-2-3 (Flora ×2, Reina, Ahmose) and 5-1-4 (Jessie ×4).
- Regret is against the best line in this matrix, which includes the Seigel reference.

| Captains | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret (M1/M2) |
|---|---|---|---|---|---|---|
| Seigel / Flora / Aisling *(reference, uses Seigel)* | **-52** (0%) / -41 | **+49** (94%) / +62 | **+39** (88%) / +64 | **-49** (1%) / +49 | **-56** (0%) / +55 | 7 |
| Hervor / Flora / Aisling | **-57** (0%) / -48 | **+37** (85%) / +57 | **+24** (74%) / +60 | **-63** (0%) / -14 | **-67** (0%) / -3 | 18 |
| Hank / Flora / Aisling | **-59** (0%) / -52 | **+28** (74%) / +53 | **+10** (60%) / +56 | **-64** (0%) / -30 | **-69** (0%) / -25 | 29 |
| Gisela / Flora / Aisling | **-59** (0%) / -57 | **+28** (75%) / +41 | **+8** (56%) / +46 | **-63** (0%) / -39 | **-68** (0%) / -34 | 31 |
| Elif / Flora / Aisling | **-61** (0%) / -57 | **+21** (68%) / +41 | **-4** (41%) / +46 | **-55** (0%) / -9 | **-62** (0%) / -3 | 43 |
| Wu Ming / Flora / Aisling | **-63** (0%) / -56 | **+13** (62%) / +42 | **-5** (39%) / +49 | **-73** (0%) / -54 | **-75** (0%) / -51 | 45 |
| Eleonora / Flora / Aisling | **-65** (0%) / -58 | **+5** (52%) / +40 | **-19** (23%) / +44 | **-70** (0%) / -44 | **-74** (0%) / -43 | 58 |
| Gregory / Flora / Aisling | **-68** (0%) / -61 | **-8** (38%) / +27 | **-26** (16%) / +35 | **-73** (0%) / -53 | **-76** (0%) / -51 | 66 |
| Ahmose / Flora / Aisling | **-69** (0%) / -71 | **-8** (41%) / -20 | **-32** (12%) / -19 | **-79** (0%) / -73 | **-81** (0%) / -73 | 71 |
| Gatot / Flora / Aisling | **-70** (0%) / -65 | **-19** (28%) / +10 | **-37** (6%) / +22 | **-67** (0%) / -27 | **-70** (0%) / -19 | 76 |
| Hervor / Estrella / Aisling | **-67** (0%) / -47 | **-6** (38%) / +55 | **-11** (30%) / +55 | **-62** (0%) / +26 | **-63** (0%) / +27 | 55 |
| Elif / Estrella / Aisling | **-72** (0%) / -58 | **-28** (15%) / +33 | **-32** (7%) / +36 | **-56** (0%) / +30 | **-56** (0%) / +34 | 77 |
| Hank / Estrella / Aisling | **-69** (0%) / -52 | **-15** (32%) / +50 | **-16** (25%) / +52 | **-65** (0%) / +13 | **-64** (0%) / +16 | 64 |

**Table 7.b: Formation for Hervor / Flora / Aisling.**

Setup:
- Joiners Flora ×2 / Reina ×2; n = 200 per formation and opponent; seed 4471; FIXED margins by model.
- Same 4 rallies as table 4.b: Seigel/Dominic/Vulcanus at 4-1-5 (F2R2), 5-2-3 (Jessie ×4) and 4-4-2 (Reina ×4); Seigel/Ursar/Aisling at 4-6-0 (F2R2).

| Formation (Inf-Lan-MM) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret | + Ambusher-redirect columns | + 0-Marksman fallback | SHIPPED worst-case regret |
|---|---|---|---|---|---|---|---|---|
| 5-4-1 | +51 | +27 | -44 | -58 | 10 | 10 | 8 | 17 |
| 4-4-2 | +52 | +25 | -48 | -61 | 12 | 12 | 6 | 24 |
| 4-5-1 | +53 | +27 | -45 | -59 | 10 | 10 | 7 | 20 |
| 5-3-2 | +49 | +25 | -45 | -60 | 12 | 12 | 7 | 21 |
| 4-1-5 | +52 | +24 | -44 | -59 | 13 | 13 | 6 | 24 |
| 4-3-3 | +51 | +23 | -47 | -61 | 13 | 13 | 7 | 26 |
| 4-2-4 | +52 | +23 | -46 | -61 | 14 | 14 | 7 | 26 |
| 5-5-0 | +49 | +37 | -46 | -55 | 4 | 4 | 8 | 4 |
| 4-6-0 | +50 | +36 | -47 | -56 | 4 | 4 | 6 | 10 |
| 6-4-0 | +47 | +33 | -45 | -56 | 7 | 7 | 10 | 5 |
| 5-1-4 | +49 | +22 | -44 | -60 | 14 | 14 | 8 | 23 |
| 5-2-3 | +48 | +23 | -44 | -60 | 14 | 14 | 8 | 23 |
| 5-0-5 | +40 | +25 | -47 | -58 | 13 | 13 | 14 | 15 |
| 3-7-0 | +45 | +29 | -52 | -58 | 9 | 12 | 12 | 19 |

**Table 7.c: Formation × joiners for Hervor / Flora / Aisling (FIXED / SHIPPED).**

Setup: n = 400, seed 4471, same 5 rallies as table 9.b. Regret is within this block.

| Lineup | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret (M1/M2) |
|---|---|---|---|---|---|---|
| Hervor / Flora / Aisling 5-5-0 — Flora ×2, Reina ×2 | **-47** (2%) / -49 | **+47** (92%) / +48 | **+27** (74%) / +51 | **-49** (3%) / -27 | **-59** (1%) / -25 | 21 |
| Hervor / Flora / Aisling 5-5-0 — Flora ×4 | **-40** (6%) / -64 | **+54** (94%) / +13 | **+16** (62%) / +20 | **-43** (7%) / -52 | **-62** (0%) / -50 | 22 |
| Hervor / Flora / Aisling 5-5-0 — Reina ×4 | **-53** (0%) / -18 | **+39** (87%) / +65 | **+38** (85%) / +65 | **-56** (1%) / +13 | **-54** (1%) / +13 | 27 |
| Hervor / Flora / Aisling 5-5-0 — Reina ×2, Nora ×2 | **-64** (0%) / -41 | **+16** (58%) / +60 | **+13** (56%) / +60 | **-65** (0%) / -4 | **-65** (0%) / -4 | 48 |
| Hervor / Flora / Aisling 5-5-0 — Nora ×4 | **-70** (0%) / -55 | **-9** (32%) / +48 | **-13** (26%) / +50 | **-72** (0%) / -22 | **-72** (0%) / -24 | 73 |
| Hervor / Flora / Aisling 4-1-5 — Flora ×2, Reina ×2 | **-48** (3%) / -62 | **+52** (96%) / +28 | **+18** (68%) / +40 | **-48** (6%) / -47 | **-62** (1%) / -40 | 20 |
| Hervor / Flora / Aisling 4-1-5 — Flora ×4 | **-25** (21%) / -72 | **+64** (99%) / -10 | **+5** (53%) / +3 | **-29** (20%) / -62 | **-66** (0%) / -58 | 33 |
| Hervor / Flora / Aisling 4-1-5 — Reina ×4 | **-59** (0%) / -37 | **+35** (87%) / +57 | **+25** (78%) / +58 | **-58** (1%) / -12 | **-60** (1%) / -9 | 29 |
| Hervor / Flora / Aisling 4-1-5 — Reina ×2, Nora ×2 | **-60** (0%) / -32 | **+40** (92%) / +61 | **+30** (85%) / +62 | **-58** (1%) / +8 | **-60** (1%) / +11 | 29 |
| Hervor / Flora / Aisling 4-1-5 — Nora ×4 | **-58** (0%) / -23 | **+47** (96%) / +65 | **+38** (92%) / +66 | **-57** (2%) / +27 | **-59** (2%) / +31 | 28 |

**What flips Q4:**
- If stat skills act at face value, no Aisling garrison holds against Vulcanus rallies, and the right move is to drop the constraint.
- In SHIPPED, Estrella beats Flora, and 4-1-5 with Nora ×4 is the app's best Q4 line: it scores +27 / +31 margin in M2 there, because the rally's Vulcanus S3 is dark.
- Among Infantry captains, Elif overtakes Hervor only in M2, by 5–8 points, and there every line is losing anyway.

## 8. Q5: Rally with Seigel but without Ursar

### 8.1 Recommendation

**Same line as Q2: Seigel / Dominic / Vulcanus, 4-1-5, same joiners (§9).** The Q2 answer already leaves Ursar out. Dominic is the Lancer replacement.

**Lancer replacement ranking** (table 8.a; FINAL2 at 4-1-5 in table 5.a):

1. **Dominic** (regret 41 here, 17 in FINAL2).
   - Best in M1 single-roll. In the other columns it is within 19–21 points of the best non-Ursar line, setting aside Reina, whose value is an artefact.
   - His value (S1 +20% normal damage; S2 per-strike +60% Lancer damage plus a +25% damage-taken poison; S3 damage-taken and damage-dealt for Infantry and Marksmen; a live Lethality widget) sits in channels every model credits in full.
2. **Flora** (54).
   - 16–20 points *better* than Dominic with per-class rolls, 9–13 points worse with single rolls, because her S1 is a chance skill. At 4-1-5 (FINAL2) the swing is +5–6 / −12–13.
   - Her Health widget is garrison-only, so it is dead on a rally.
3. **Estrella** (57) and **Karol** (57).
   - Estrella is good at face value (M2 +15, the best non-Ursar line apart from Reina) but weak under compression (M1 −33). Her Attack widget is garrison-only.
   - Karol's S1 (−20% damage taken, all troops) is solid but brings no damage.
4. **Reina** (73) looks strong in M1 (+25) only because her S2 dodge (a 20% "all troops" chance) is inflated to 49% uptime. With single rolls she collapses (−49). Do not use her as the Lancer captain.
5. **Ursar**, for reference: best in M2 (+29) and M2 single-roll (+22), near the bottom in M1 (−45).
   - This is the model split described in §5.2 point 4.
   - The cost of giving Ursar up is **zero under compression and 14–40 margin points if stat skills act at face value** (the gap grows with the Lancer share: 14–17 at 10% Lancers in FINAL2, 35–40 at 20–30% here).

Formation stays 4-1-5. Dominic's poison needs only a 10% Lancer screen, and his value does not grow with Lancer count the way Ursar's S2 and S3 do.

### 8.2 Evidence

**Table 8.a: Lancer replacements (`sG_Q5`, FIXED / SHIPPED).**

Setup:
- Own formations 4-3-3 and 5-2-3, averaged; joiners Flora×2, Reina, Ahmose; n = 200; seed 4471.
- 2 garrisons: Seigel/Flora/Vulcanus 4-3-3 (Flora, Reina, Ahmose, Wu Ming) and 5-2-3 (Ahmose, Wu Ming, Bahiti, Nora).
- Regret is against the best line in this matrix, including the Ursar reference and Reina's inflated M1 value.

| Captains | M0 (app) | M1 | M1 single-roll | M2 | M2 single-roll | FIXED worst-case regret (M1/M2) |
|---|---|---|---|---|---|---|
| Seigel / Dominic / Vulcanus | **+70** (100%) / +57 | **-4** (51%) / -47 | **-18** (30%) / -46 | **-6** (48%) / -51 | **-18** (30%) / -50 | 41 |
| Seigel / Flora / Vulcanus | **+72** (100%) / +55 | **+16** (72%) / -47 | **-27** (18%) / -42 | **+10** (64%) / -51 | **-31** (14%) / -47 | 54 |
| Seigel / Estrella / Vulcanus | **+63** (100%) / +57 | **-33** (13%) / -43 | **-40** (5%) / -41 | **+15** (71%) / -10 | **+1** (53%) / -4 | 57 |
| Seigel / Karol / Vulcanus | **+65** (100%) / +59 | **-33** (14%) / -46 | **-40** (7%) / -45 | **-6** (48%) / -33 | **-17** (30%) / -30 | 57 |
| Seigel / Renee / Vulcanus | **+64** (100%) / +58 | **-32** (14%) / -44 | **-38** (10%) / -40 | **-43** (3%) / -50 | **-48** (2%) / -48 | 72 |
| Seigel / Reina / Vulcanus | **+76** (100%) / +58 | **+25** (72%) / -48 | **-49** (3%) / -55 | **+23** (72%) / -51 | **-51** (3%) / -58 | 73 |
| Seigel / Fred / Vulcanus | **+55** (100%) / +44 | **-57** (0%) / -61 | **-59** (0%) / -60 | **-49** (2%) / -57 | **-52** (1%) / -56 | 81 |
| Seigel / Gordon / Vulcanus | **+55** (100%) / +44 | **-55** (0%) / -59 | **-57** (0%) / -59 | **-57** (0%) / -62 | **-59** (0%) / -61 | 85 |
| Seigel / Ursar / Vulcanus *(reference, uses Ursar)* | **+60** (100%) / +45 | **-45** (4%) / -58 | **-48** (2%) / -56 | **+29** (87%) / -50 | **+22** (85%) / -48 | 69 |
| Seigel / Dominic / Aisling | **+65** (100%) / +64 | **-32** (14%) / -33 | **-40** (7%) / -32 | **-72** (0%) / -55 | **-73** (0%) / -54 | 101 |
| Seigel / Estrella / Aisling | **+59** (100%) / +64 | **-41** (6%) / -27 | **-48** (1%) / -24 | **-64** (0%) / -20 | **-67** (0%) / -16 | 93 |

**What flips Q5:**
- If Dominic is also unavailable, take Flora (+6 / −13 around Dominic at 4-1-5).
- If stat skills act at face value, the Q5 constraint costs 14–40 points. Estrella then matches Dominic at 4-1-5 and beats him with 20–30% Lancers (+15 vs −6).
- In SHIPPED, Estrella- and Karol-type lines top the table because Dominic S2's poison is dark there.

## 9. Joiners (Q1–Q5)

**Rules** (`GAME_RULES` §3):
- Each joiner contributes only its flag hero's **Skill 1**. Slots 2–3 and joiner widgets do nothing.
- The game keeps the 4 highest-levelled first skills.
- Duplicates stack. §3 literally says *additively*; the engine composes damage-dealt and damage-taken multiplicatively, which is measured for damage-taken reductions and assumed for increases.
- Every joiner answer below is chosen to be robust to **both** stacking rules, to both chance-roll readings, and to M1 vs M2 (FIXED).

### 9.1 Recommendation

| Role | Joiners | Worst-case regret (FIXED: M1, M2, both roll modes, both stacking rules) | Switch to … if … |
|---|---|---|---|
| **Garrison** (Q1, Q3) | **Flora + Nora ×3**; Flora ×2 + Nora ×2 is close | 19 vs 16 at 4-2-4 (table 9.b). At the recommended 5-1-4 / 4-1-5, Flora + Nora ×3 is the best set outright (table 4.e) | **Nora ×4** or Nora ×3 + Reina if test 2 (§11) shows Flora S1 rolling once per turn and test 3 shows additive stacking. Flora + Nora ×3 is also the better choice when planning in the live app (SHIPPED regret 27 vs 54) |
| **Rally** (Q2, Q5) | **Flora + Nora ×3** | 29 (next: Nora ×3 + Ahmose at 33; Flora + Reina + Nora ×2 at 34; Flora ×2 + Nora ×2 at 36) | **Nora ×3 + Ahmose** if Flora S1 rolls once per turn or duplicates stack additively. It is best in both of those worlds and in SHIPPED |
| **Garrison without Seigel** (Q4, 5-5-0) | **Flora ×2 + Reina ×2** | 21 in the Q4 joiner matrix (§7) | Nora is wasted in a 0-Marksman line: her buff covers only Infantry and Marksmen |

**One set for both roles: Flora + Nora ×3.**

### 9.2 Why: the mechanics

- **Three joiner channels, and they multiply with each other:** own damage dealt (Reina, Jessie, Aisling, half of Nora), own damage taken (the other half of Nora, Wu Ming, Bahiti …), and enemy damage taken (Flora, Mia, Gwen).
  - Stacking one channel is best only if duplicates multiply.
  - Spreading the four slots over channels costs almost nothing when they multiply, and wins big when they add.
  - Measured on the garrison: Flora ×2 + Reina ×2 drops from regret 12 (multiplicative) to 25 (additive), while Flora ×2 + Nora ×2 goes only from 11 to 16.
  - The earlier Nora-free joiner mixes, re-run under additive increases (`sH_JMIXADD_*`), agree. The best garrison set becomes Reina ×2 + Wu Ming ×2 and the best rally set Flora ×2 + Reina + Ahmose, while Flora ×4 falls to regret 48 (garrison) and 34 (rally).
- **Nora is the only flag that pushes two channels at once:** +15% damage dealt *and* −15% damage taken for Infantry and Marksmen.
  - That is 80–90% of a 4-2-4 or 4-1-5 army.
  - Her damage-taken half is the kind measured to stack multiplicatively, so she is insensitive to the stacking question. Nora-heavy sets are the best of all under additive stacking and in SHIPPED: Nora ×4 on garrison, Nora ×3 + Ahmose on rally.
  - Real-game precedent: `GAME_RULES` report_006, a 5-0-5 attacker with Nora ×4 won, and Martin notes Nora ×4 / 5-0-5 as a common meta.
- **Flora is the strongest single flag when her 50% chance rolls once per alive class** (87.5% uptime): +20 / +27 for one copy. Her value roughly halves with single rolls (+10 / +15).
  - She is also the flag most damaged by the SHIPPED refresh defect: consecutive procs merge and go dark, so four copies are worth +37 instead of +128.
  - Two copies capture most of the upside; Nora covers the downside.
- **Reina** (+30% normal-attack damage) is the best pure damage flag. Normal attacks are nearly all of the damage, because skill packets are credited at 15%. Jessie (= Gwen in-engine) at +25% and Aisling at +20% trail her.
- **Ahmose stacks badly.** All copies fire on the same turns (2 of every 4), so four copies still leave the wall unprotected half the time: +22 for four copies vs +8 for one (M1). The old "Ahmose is the best garrison joiner" rule holds for a single copy at most.
- **Reconciling with the Gen-15 study**, which ranked Ahmose, then Wu Ming, then Bahiti / Karol / Sergey as garrison joiners:
  - It still holds that durability flags beat pure damage flags once stacking may be additive (Reina ×2 + Wu Ming ×2 is the best Nora-free garrison set under additive increases).
  - Three things change:
    - Ahmose does not stack.
    - Nora, absent from that shortlist, carries durability and damage at once.
    - With Seigel S3 and Flora S2 already cutting wall damage to 0.56×, a third pure Infantry damage-taken reducer (Wu Ming) is worth less than a flag that multiplies a different channel.

### 9.3 The Gen-16 heroes as joiners

| Flag | Same numbers as | Verdict (table 9.a) |
|---|---|---|
| **Aisling** (+20% damage dealt) | Sonya | One copy is worth +8 (M1) / +12 (M2). That is below Reina (+13 / +19) and Jessie (+11 / +16); four copies give +65 vs +102 for Reina. **Never a top-4 pick.** |
| **Ursar** (−25% enemy Attack) | Elif S1 | One copy: +3 (M1) / +21 (M2). Four copies: +17 / +29. With Seigel S2 and Vulcanus S1 on the captain line, enemy Lancer and Marksman Attack already sits at 0.52, and the engine's **0.40 stat floor** absorbs any further Attack debuff. With the floor at 0.10, Ursar ×4 goes from −55 to +26 margin (M2 single-roll). **Only worth a slot if stat skills act at face value and the real game has no floor.** |
| **Seigel** (+25% Health) | Patrick, Eleonora | One copy: +3 (M1) / +17 (M2). Four copies: +12 (M1) / +84 (M2), about the same as Hank's +25% Lethality at face value (+82). **A good joiner only if stat skills act at face value** (test 1). |

- The all-Gen-16 set [Seigel, Ursar, Aisling, Seigel] is the worst non-empty set tested in both roles. FINAL2 (FIXED), M1:
  - garrison −30 vs +55 for Flora + Reina ×3;
  - rally −71 vs −34 for Reina ×3 + Ahmose.
- A Gen-16 hero belongs in the captain line (Seigel), not in the joiner slots.

### 9.4 Evidence

**Table 9.a: Value of each joiner flag on garrison.**

Setup:
- Margin gained vs **no joiners**, one copy and four copies.
- Seigel / Flora / Vulcanus 4-2-4; FIXED; n = 250; seed 4471.
- 3 rallies: Seigel/Dominic/Vulcanus 4-1-5 (F2R2) and 5-2-3 (Jessie ×4); Seigel/Ursar/Aisling 4-6-0 (Reina ×4).
- The last column is SHIPPED.

Reading notes:
- Pairs that are mathematically identical under multiplicative composition give identical numbers (Jessie = Gwen, Bahiti = Xura).
- At face value, +25% Lethality (Hank) equals +25% damage (Jessie) for four copies. That is a consistency check, not a coincidence.

| Flag (Skill 1) | 1 copy: M1 | M1 single | M2 | M2 single | 4 copies: M1 | M1 single | M2 | M2 single | 4 copies SHIPPED (M1 / M2) |
|---|---|---|---|---|---|---|---|---|---|
| Nora (Inf+MM: +15% DD, −15% DT) | +12 | +10 | +19 | +17 | +103 | +103 | +98 | +99 | +109 / +119 |
| Reina (+30% normal DD) | +13 | +11 | +19 | +16 | +102 | +101 | +97 | +98 | +109 / +117 |
| Flora (50%: enemy +50% DT) | +20 | +10 | +27 | +15 | +128 | +81 | +122 | +82 | +37 / +46 |
| Mia (50%: target +50% DT) | +19 | +9 | +27 | +14 | +128 | +79 | +122 | +81 | +35 / +45 |
| Jessie (= Gwen in-engine) | +11 | +9 | +16 | +13 | +85 | +83 | +82 | +83 | +92 / +100 |
| Wu Ming (Inf −25/−30% DT) | +10 | +8 | +15 | +12 | +93 | +95 | +86 | +89 | +93 / +97 |
| Bahiti (= Xura, Sergey, Karol) | +10 | +8 | +17 | +14 | +87 | +85 | +82 | +84 | +90 / +98 |
| Hector (40%: −50% DT) | +11 | +9 | +17 | +15 | +87 | +83 | +83 | +83 | +36 / +38 |
| Ahmose (Inf −70% DT, 2 turns in 4) | +8 | +8 | +16 | +14 | +22 | +18 | +30 | +30 | +19 / +20 |
| **Aisling** (Gen 16, +20% DD) | +8 | +7 | +12 | +11 | +65 | +60 | +66 | +64 | +66 / +73 |
| **Seigel** (Gen 16, +25% HP) | +3 | +3 | +17 | +14 | +12 | +11 | +84 | +86 | +11 / +100 |
| **Ursar** (Gen 16, −25% enemy Atk) | +3 | +3 | +21 | +17 | +17 | +14 | +29 | +25 | +16 / +17 |
| Hendrik (enemy Def −25%) | +5 | +4 | +22 | +18 | +31 | +26 | +32 | +28 | +28 / +101 |
| Hank (+25% Lethality) | +3 | +2 | +16 | +13 | +14 | +11 | +82 | +83 | +12 / +100 |

**Table 9.b: Garrison joiner sets.**

Setup:
- Seigel / Flora / Vulcanus 4-2-4; n = 400; seed 4471.
- 5 rallies: Seigel/Dominic/Vulcanus at 4-1-5 (F2R2), 5-1-4 (Nora ×4), 5-2-3 (Jessie ×4) and 4-4-2 (Reina ×4); Seigel/Ursar/Aisling at 4-6-0 (F2R2).
- Margins are FIXED with the engine's multiplicative stacking (hold rate in brackets).
- Regret columns: FIXED multiplicative; FIXED with the `add_incr` patch (increases add, reductions multiply); the worse of those two (the ranking criterion); SHIPPED.

| Joiners (4 flags) | M1 | M1 single-roll | M2 | M2 single-roll | Regret, multiplicative (engine) | Regret, additive increases | **Worst of the two** | SHIPPED regret |
|---|---|---|---|---|---|---|---|---|
| Flora ×2, Nora ×2 | +51 (95%) | +13 (60%) | +53 (94%) | +20 (67%) | 11 | 16 | **16** | 54 |
| Flora, Nora ×3 | +44 (91%) | +17 (65%) | +46 (91%) | +24 (71%) | 19 | 6 | **19** | 27 |
| Flora, Reina, Nora ×2 | +43 (90%) | +18 (65%) | +45 (89%) | +24 (72%) | 20 | 10 | **20** | 27 |
| Flora ×2, Reina, Nora | +51 (94%) | +14 (61%) | +53 (93%) | +21 (68%) | 12 | 20 | **20** | 50 |
| Flora ×2, Reina ×2 | +50 (94%) | +15 (62%) | +53 (93%) | +21 (68%) | 12 | 25 | **25** | 45 |
| Nora ×4 | +35 (84%) | +23 (72%) | +38 (85%) | +28 (78%) | 27 | 1 | **27** | 0 |
| Nora ×2, Reina, Wu Ming | +32 (81%) | +19 (66%) | +35 (79%) | +23 (70%) | 31 | 3 | **31** | 5 |
| Nora ×3, Reina | +34 (83%) | +22 (71%) | +38 (85%) | +27 (77%) | 28 | 5 | **28** | 2 |
| Reina ×2, Nora ×2 | +33 (84%) | +22 (71%) | +37 (84%) | +28 (77%) | 29 | 11 | **29** | 3 |
| Reina ×3, Nora | +33 (82%) | +23 (72%) | +36 (82%) | +28 (77%) | 30 | 20 | **30** | 3 |
| Reina ×4 | +34 (83%) | +23 (72%) | +38 (85%) | +29 (77%) | 28 | 28 | **28** | 2 |
| Nora ×2, Reina, Ahmose | +27 (76%) | +16 (63%) | +29 (77%) | +20 (66%) | 36 | 6 | **36** | 6 |
| Flora ×4 | +62 (98%) | +2 (48%) | +65 (97%) | +9 (55%) | 22 | 54 | **54** | 78 |

**Table 9.c: Value of each joiner flag on rally.**

Setup:
- Margin gained vs no joiners, one copy and four copies.
- Seigel / Dominic / Vulcanus 4-1-5; FIXED; n = 250; seed 4471.
- 3 garrisons: Seigel/Flora/Vulcanus at 4-2-4 (F2R2) and 5-5-0 (Ahmose, Wu Ming ×2, Nora); Seigel/Ursar/Aisling at 4-6-0 (Ahmose, Wu Ming, Bahiti, Nora).
- The last column is SHIPPED.

| Flag (Skill 1) | 1 copy: M1 | M1 single | M2 | M2 single | 4 copies: M1 | M1 single | M2 | M2 single | 4 copies SHIPPED (M1 / M2) |
|---|---|---|---|---|---|---|---|---|---|
| Nora (Inf+MM: +15% DD, −15% DT) | +8 | +9 | +26 | +27 | +77 | +103 | +89 | +108 | +103 / +119 |
| Reina (+30% normal DD) | +8 | +9 | +22 | +24 | +68 | +88 | +79 | +98 | +76 / +85 |
| Flora (50%: enemy +50% DT) | +12 | +7 | +29 | +19 | +110 | +70 | +110 | +81 | +12 / +15 |
| Mia (50%: target +50% DT) | +12 | +7 | +29 | +19 | +110 | +70 | +110 | +81 | +12 / +14 |
| Jessie (= Gwen in-engine) | +6 | +7 | +19 | +20 | +55 | +68 | +65 | +82 | +52 / +59 |
| Wu Ming (Inf −25/−30% DT) | +6 | +7 | +22 | +23 | +52 | +71 | +68 | +85 | +68 / +91 |
| Bahiti (= Xura, Sergey, Karol) | +6 | +6 | +21 | +22 | +56 | +72 | +72 | +90 | +66 / +93 |
| Hector (40%: −50% DT) | +6 | +7 | +20 | +21 | +59 | +76 | +73 | +90 | +18 / +21 |
| Ahmose (Inf −70% DT, 2 turns in 4) | +8 | +9 | +27 | +28 | +31 | +34 | +40 | +49 | +17 / +24 |
| **Aisling** (Gen 16, +20% DD) | +5 | +5 | +15 | +16 | +45 | +51 | +50 | +63 | +31 / +34 |
| **Seigel** (Gen 16, +25% HP) | +1 | +2 | +21 | +22 | +8 | +9 | +74 | +91 | +7 / +97 |
| **Ursar** (Gen 16, −25% enemy Atk) | +2 | +2 | +25 | +26 | +12 | +13 | +28 | +30 | +8 / +10 |
| Hendrik (enemy Def −25%) | +2 | +3 | +23 | +24 | +17 | +18 | +31 | +34 | +11 / +56 |
| Hank (+25% Lethality) | +1 | +2 | +19 | +20 | +8 | +9 | +65 | +82 | +6 / +59 |

**Table 9.d: Rally joiner sets.**

Setup:
- Seigel / Dominic / Vulcanus 4-1-5; n = 400; seed 4471.
- 5 garrisons: Seigel/Flora/Vulcanus at 4-2-4 (F2R2), 5-2-3 (Nora ×4), 5-1-4 (Reina ×4) and 5-5-0 (Ahmose, Wu Ming ×2, Nora); Seigel/Ursar/Aisling at 4-6-0 (Ahmose, Wu Ming, Bahiti, Nora).
- Columns as table 9.b.

| Joiners (4 flags) | M1 | M1 single-roll | M2 | M2 single-roll | Regret, multiplicative (engine) | Regret, additive increases | **Worst of the two** | SHIPPED regret |
|---|---|---|---|---|---|---|---|---|
| Flora, Nora ×3 | -4 (49%) | +5 (59%) | +13 (63%) | +22 (78%) | 29 | 25 | **29** | 48 |
| Nora ×3, Ahmose | -8 (44%) | +21 (78%) | +7 (55%) | +29 (82%) | 33 | 0 | **33** | 0 |
| Flora, Reina, Nora ×2 | -8 (43%) | +1 (54%) | +10 (62%) | +19 (74%) | 33 | 34 | **34** | 53 |
| Flora ×2, Nora ×2 | +6 (58%) | -6 (47%) | +19 (69%) | +14 (67%) | 27 | 36 | **36** | 70 |
| Nora ×2, Reina, Ahmose | -14 (39%) | +12 (67%) | +3 (52%) | +25 (77%) | 39 | 16 | **39** | 11 |
| Nora ×4 | -13 (38%) | +16 (74%) | +7 (57%) | +29 (85%) | 38 | 20 | **38** | 11 |
| Flora ×2, Reina, Nora | +5 (56%) | -9 (42%) | +18 (68%) | +10 (63%) | 31 | 44 | **44** | 72 |
| Flora ×2, Reina ×2 | +2 (56%) | -10 (42%) | +16 (66%) | +9 (62%) | 31 | 52 | **52** | 74 |
| Nora ×3, Reina | -17 (34%) | +11 (66%) | +3 (54%) | +25 (82%) | 42 | 31 | **42** | 20 |
| Reina ×2, Nora, Ahmose | -18 (35%) | +7 (63%) | -2 (49%) | +20 (73%) | 44 | 32 | **44** | 21 |
| Reina ×2, Nora ×2 | -20 (31%) | +6 (60%) | +1 (51%) | +22 (77%) | 45 | 41 | **45** | 26 |
| Nora ×2, Reina, Wu Ming | -24 (27%) | +3 (55%) | -5 (44%) | +19 (71%) | 49 | 30 | **49** | 28 |
| Reina ×3, Nora | -21 (30%) | +3 (57%) | -2 (49%) | +20 (75%) | 46 | 52 | **52** | 31 |
| Reina ×4 | -22 (31%) | +1 (55%) | -3 (48%) | +19 (74%) | 47 | 62 | **62** | 36 |
| Flora ×4 | +25 (77%) | -17 (37%) | +33 (80%) | +1 (53%) | 39 | 62 | **62** | 88 |

## 10. Assumptions, caveats and engine limitations

1. **These are equal-stat paired comparisons, not battle predictions.**
   - Every number compares two choices under identical stats, troops and luck (CRN). It says which choice is better, not whether a real battle is won.
   - Real battles are decided first by stat gaps (`ENGINE_CHANGE_CHECKLIST.md`).
   - Absolute hold and win rates are model artefacts; the *differences* are the evidence.

2. **Engine variant (read this).**
   - The **SHIPPED** engine (the pre-fix engine at HEAD `0f35431`, which the deployed testing instance still runs until the next deploy) keeps the first firing's start when a skill re-fires into its open window. Every skill whose cadence is no longer than its duration therefore goes dark after its first window, while its trigger counter and the UI keep showing it firing.
   - This covers 26 skills (70 timed rows; 29 skills / 73 rows with T10+ troops): Ursar S2, Vulcanus S3, Dominic S2, Rufus S2, Elif S3, Ahmose S3, Logan S1, plus the consecutive procs of chance skills (Flora S1, Mia S1, Hector S1, Reina S2 …).
   - The **FIXED** variant (a one-line `max` for `min`) is what the wiki text, the Lab Rat Ursar trigger count and the stage-6 MiniMart law describe. The catalogue sweep leaves 0 dark and 0 over-applied rows.
   - It was held back at the time of the study because the win% display layer then turns RAW_05 into a confident, unflagged wrong call (`ENGINE_HANDOFF_refresh_window.md` §3–§5); Martin applied it on 2026-09-28 with that consequence recorded (`PATCH_NOTES.md`).
   - **All recommendations use FIXED.** Until the fixed engine is deployed, **the live app will disagree with this report in predictable ways**:
     - it prefers Aisling over Vulcanus on garrison (by 31–37 in M1);
     - it prefers Lancer-heavy formations (5-5-0 / 4-6-0 garrisons; Lancer-free or Lancer-heavy rallies);
     - it prefers Estrella / Karol / Viveca-type rallies over Seigel / Dominic / Vulcanus;
     - it rates Flora and Mia joiners as poor: Flora×4, the best garrison joiner set in FIXED with per-class rolls (+69 / +73), scores −35 … −47 in SHIPPED.
   - The size of each disagreement is in the `/ SHIPPED` half of every table cell.

3. **Stat-skill compression (`mod_gamma` 0.30) is the biggest open modelling question.**
   - Since 2026-09-16 damage-dealt and damage-taken modifiers act at face value and compose multiplicatively, while stat skills (Attack, Defense, Lethality, Health) are raised to the 0.30 power (M0/M1). That makes **the engine favour DD/DT kits**.
   - Type-1 beast data say stat skills act linearly (`GAME_RULES` §6l, §6m, §6o; that is M2). The knob exists because near-even PvP anchors showed smaller edges than raw kits predict, and it was fitted while 25 skills were partly dark.
   - It decides:
     - **Ursar vs Dominic on rally** (Ursar +14–40 in M2, −23–37 in M1);
     - **Vulcanus vs Aisling on garrison** (M1 Aisling +4–11, M2 Vulcanus +66);
     - **Estrella vs Flora**;
     - **whether the Gen-16 stat joiners (Seigel, Ursar) are worth a slot**.
   - Every recommendation here is the minimax over M1 and M2. In-game test 1 (§11) settles it.

4. **`def_k` 0.45 (M0, the app)** scales garrison output down, so every equal-stat garrison loses and every rally wins. M0 columns are shown for within-role ranking only. On the 13-battle G12 set, the FIXED engine's own sim call is best in M0 (9/13) but its display layer is not (7/13). No model is validated for PvP magnitudes.

5. **Burst skills are credited at 15% (`K_skill` 0.15**, fitted so skill-attributed kills match real kill columns).
   - Affected: Aisling S2/S3, Ursar S3's burst, Vulcanus S2, Cara S3.
   - Sensitivity at K = 0.15 / 0.50 / 1.00, single-roll, n = 500:
     - **garrison Marksman:** no flip. In M1 Aisling's lead over Vulcanus grows (+15 → +23); in M2 Vulcanus leads by 45–48.
     - **rally Lancer:** no flip. Dominic leads Ursar by 42–50 in M1; Ursar leads by 14–22 in M2.
   - Raising K helps Aisling and Ursar a little but changes no call.

6. **The Defense response elasticity is −1.34** (beast-fitted kernel plus the armour-penetration term). At face value that over-rewards Defense debuffs; M2 tempers Defense modifiers (gamma 0.75, ≈ linear response).

7. **Chance-skill uptime.** "All troops … p% chance" skills roll once per alive class in the engine (uptime 1−(1−p)^3). The `single-roll` columns bracket this, and recommendations are minimax over both.
   - Flora S1: 87.5% vs 50% uptime.
   - Mia S1: 87.5% vs 50%.
   - Reina S2: 49% vs 20%.
   - Hector S1: 78% vs 40%.
   - Rufus S3: 49% vs 20%.
   - In-game test 2 (§11) measures Flora's real uptime.

8. **Stat floor 0.40.** A composed stat multiplier cannot fall below 0.40.
   - With Seigel S2 and Vulcanus S1 on the captain line, enemy Lancer/Marksman Attack sits at 0.52. One more Attack debuff (Ursar S1, an Ursar joiner) reaches the floor, and further copies are wasted.
   - With Vulcanus S3 live, enemy Infantry/Lancer Defense is at 0.40 already, so Hendrik/Ligeia Defense joiners are wasted in FIXED (worth +101 in SHIPPED, +32 in FIXED, M2 4-stacks).
   - Whether the real game has a floor is unknown. With floor 0.10, Ursar×4 goes from −55 to +26 margin (M2 single-roll, `sG_FLOOR`).
   - Diversifying debuff channels (damage taken, damage dealt, Defense, Health) is right either way.

9. **Ambusher** is modelled as an extra 20% volley on top of the normal Lancer volley. `PROC_CATALOG` describes a redirect.
   - The redirect columns (formation tables) move garrisons slightly toward Marksmen and do not change the rally answer.
   - **Newly found artefact:** an Ambusher packet aimed at a side with **no Marksmen is dropped**. A 0-Marksman formation therefore never takes the extra volley, and under the redirect reading it would even delete the enemy's Lancer volley on proc turns. This flatters x-y-0 formations. The `amb_fallback` sensitivity (the packet strikes the front instead) costs 0-Marksman lines 0.5–6 margin points and moves others by ≤1–3 (tables 4.b and 7.b). It strengthens the Q1 formation call and flattens the Q4 one; no recommendation flips.

10. **Duplicate joiners.**
    - The engine composes damage-dealt and damage-taken multiplicatively: measured for damage-taken reductions, adopted by symmetry for increases.
    - `GAME_RULES` §3 literally says duplicates stack **additively**.
    - The `add_incr` sensitivity (increases add, reductions multiply) favours Nora-heavy joiner sets and punishes Flora and Reina stacks. The joiner recommendations are chosen to be robust to both rules (§9).
    - (A first version of that patch lost passive contributions across `_build_mods`' per-turn copy; its outputs were discarded and re-run.)

11. **A Marksman captain in a 0-Marksman line** (Q4's 5-5-0, the Gen-16 trio's 4-6-0) keeps its all-troops skills and widget: the engine keeps a captain's skills live while any own class lives. Its Marksman-only bursts simply do nothing. This is unverified in-game; §7 gives a hedge formation.

12. **The Gen-16 stat block** (2131.70% / 532.50%) is wiki max-star and not yet confirmed from a Gen-16 panel (`GEN16_QA_GATE.md` MINOR-2). It moves older captains' class penalties (e.g. −5.1 Atk/Def points on a Gen-13 Vulcanus's Marksmen), not rankings.

13. **The live app suppresses captain stat rows.** The UI sends `panel_is_final=True`, which suppresses captain Friend stat rows, so Seigel S1 and the own-side half of S2 never apply there (`GEN16_QA_GATE.md` NOTE-4). This study applies them in battle.

14. **Not modelled:**
    - hero skill levels below max;
    - SvS and territory buffs;
    - the "Defending own city +5%" rows;
    - the top-4-by-level joiner selection when more than four joiners send a flag;
    - real Gen-16 battle data (only the Lab Rat Ursar report exists).
    The corpus also has no garrison above 41% Lancers, so Lancer-heavy garrison results are extrapolation.

## 11. What to verify in-game (highest decision value first)

Capture every report with **Stat Bonuses** (plus the "!" special-bonuses popup), **Skill Details** (triggers and kills per hero skill) and the per-class kill and loss columns. Ingest with the `wos-battlereport-ingestion` skill.

**Already in hand.** The refresh-window question (FIXED vs SHIPPED) is largely settled by existing data.
- The Lab Rat Ursar report `FarSeer_1v1_…_Ursarlvl2_…` ran long enough for 139 S2 triggers: 138 predicted when S2's Defense debuff keeps re-applying, 148 predicted by the SHIPPED behaviour.
- The MiniMart law measured Vulcanus S3 as continuous.

So the tests below target the remaining open questions.

| # | Report to capture | Setup | What the numbers decide |
|---|---|---|---|
| 1 | **Stat-skill linearity: M1 vs M2.** Decides Ursar vs Dominic on rally, Aisling vs Vulcanus on garrison, and whether Seigel or Ursar are worth a joiner slot. | Lab Rat / NanoMart Type-1 pair: 1× T1 Lancer attacker vs 1× T1 Infantry defender. The defender is led once by **Seigel** alone and once with no hero; everything else identical. Read the attacker's time-to-kill (turn clock). | Seigel's kit on the defender predicts **≈2.6×** the no-hero time-to-kill at face value (1.25 HP × 1/0.65 enemy Attack × 1/0.75 damage taken). It predicts only **≈1.6×** if stat skills are compressed (`mod_gamma` 0.30). The damage-taken factor (×1.33) is the same in both, so the gap isolates the stat channel. ≥2.3× → trust M2: take **Ursar** as the rally Lancer (Q2/Q5), keep Vulcanus, consider Seigel joiners. ≤1.8× → M1: keep Dominic; Aisling becomes the closer garrison alternative. |
| 2 | **Flora S1 real uptime.** Decides whether Flora keeps a joiner slot, and her captain value. | Any rally or garrison report with Flora as captain or joiner flag: read *Enmiring Vines* triggers vs the battle's turn count. | ≈0.5 triggers per turn means one roll per turn (the `single-roll` columns): consider **Nora ×4** or Nora ×3 + Reina (garrison) / **Nora ×3 + Ahmose** (rally), especially if test 3 also shows additive stacking. ≳0.9 per turn means every class rolls (the engine's reading): keep **Flora + Nora ×3** in both roles (Flora ×2 + Nora ×2 becomes a close alternative). |
| 3 | **Duplicate-joiner stacking: additive vs multiplicative.** Decides how much to spread joiner channels. | Two rallies on the same beast (Type-1, no procs) with identical troop counts, differing only in joiner flags: **4× Jessie** vs **2× Jessie + 2× a flag whose Skill 1 is inert in that battle** (e.g. a Lancer-only skill such as Gordon's in a Lancer-free rally). | The damage ratio is **1.56×** if duplicates multiply (1.25² / 1) and **1.33×** if they add ((1+1.0)/(1+0.5)). Additive → Nora-heavy sets (table 9.b column "additive"). |
| 4 | **Garrison Lancer/Marksman split.** Decides 5-1-4 (FIXED's pick) vs 5-5-0 (the live app's pick). | Two garrison reports against the same rally leader: Seigel / Flora / Vulcanus with Flora + Nora ×3 at **5-1-4** vs **5-5-0**. A friendly SvS or event rally makes this controllable. | FIXED predicts 5-1-4 clearly ahead with Nora joiners (table 4.e: +47…+51 vs +2…+18 in M1/M2). If 5-5-0 matches or out-holds 5-1-4, Vulcanus S3 is worth less in-game than the refresh-fixed engine credits, i.e. the game behaves more like SHIPPED. Also read Marksman vs Lancer kills per troop. |
| 5 | **Gen-16 cadence and burst sanity.** Free from any report where Aisling or Ursar lead. | Read triggers and kills per skill. | Ursar S2 triggers ≈ turns/2; Aisling S2 and S3 triggers ≈ turns/3. Aisling S2's kills as a share of Marksman kills: ≈5% means the 15% burst credit (`K_skill`) is right; ≳30% means bursts are near face value, and Aisling gains, mostly in M1 (the no-flip range is in §10.5). |

## Appendix A. Method details and reproduction

Everything below lives in the session scratchpad `C:\Users\Martin\AppData\Local\Temp\claude\E--WOS-Battle-Simulator\38bd991b-2bb4-4b40-88e3-d13b59ca5393\scratchpad\tactics\`, which is not committed. **Nothing in the repo was modified except this document**: no engine file, no `TURN_PARAMS`, no workbook. The study was begun by a first analyst and resumed after an interruption. All numbers were re-checked against the result files (A.3).

### A.1 Harness and in-process patches

`tac.py` (panel builder, `SideProfile` factory, `run_cell`) and `tac2.py` (two further patches) call `construct.build` → `pvp_turn_engine.run_batch_construct`. Every patch below is applied inside the worker process for one cell and reverted afterwards.

| Patch (`engine_fix`) | What it does | Used for |
|---|---|---|
| `refresh` | `_add_active_effect` re-anchors a refreshed window on the newest firing (`max` instead of `min` on `starts_at`), exactly the one-line fix in `ENGINE_HANDOFF_refresh_window.md` §2 | every **FIXED** cell |
| `shipped_merge` | the HEAD merge (`min`), pinned explicitly so a cell never depends on the working-tree state | every **SHIPPED** cell |
| `single_roll` | "all troops … p% chance" skills roll once per turn (uptime p) instead of once per alive class | `single-roll` columns |
| `ambush_redirect` | an Ambusher proc replaces that turn's Lancer volley instead of adding one (`PROC_CATALOG` reading) | redirect sensitivity |
| `amb_fallback` | an Ambusher packet aimed at a side with no Marksmen strikes the front instead of being dropped | 0-Marksman sensitivity (§10) |
| `add_incr` | DD/DT *increases* from several sources add (`GAME_RULES` §3 "duplicates stack additively"); reductions still multiply (measured) | stacking sensitivity (§9) |
| `gamma_stat` / `def_k` / `mod_gamma` | model presets M1 (`def_k` 1.0) and M2 (`def_k` 1.0, `mod_gamma` 1.0, Defense modifiers at 0.75) | models |
| `ablate` | removes named skill rows from the cached SkillBook for one cell | §3.4 |

### A.2 Result files (seed 4471 throughout; CRN: battle *i* depends only on (seed, *i*))

| Study | FIXED file(s) | SHIPPED file(s) | n per cell |
|---|---|---|---|
| Kit ablation (§3.4) | `sB4_ablate_ev_n400.json` (both variants in one file) | same | 400 |
| Captain matrices (§4–§5) | `sG_FINAL2_{G,R}_FIXED.json` | `sG_FINAL2_{G,R}_SHIPPED.json` | 600 |
| Earlier captain matrices (replication, other joiner sets) | `final_fixed/sG_FINAL_{G,R}_4471.json` | `final_shipped/sG_FINAL_{G,R}_4471.json` | 1,000 |
| Trio factorial vs the Gen-16 trio | `sD2_r2.json` | `sD2_r2_SHIPPED.json` | 200 |
| Slot replacements Q3/Q4/Q5 | `sG_Q{3,4,5}.json` | `sG_Q{3,4,5}_SHIPPED.json` | 200 |
| Formation sweeps, first joiner sets | `sE2_Q1_SFV.json`, `sE2_Q2_SDV.json`, `sE2_Q1_G16.json`, `sE2_Q2_G16.json` | `sE2_Q1_SFV_SHIPPED.json`, `sE2_Q2_SDV_SHIPPED.json`, `sH_Q{1,2}_G16_SHIPPED.json` | 200 |
| Formation sweeps, final joiner set | `sH_FG_SFV_FIXED.json`, `sH_FR_SDV_FIXED.json`, `sH_FG_HFA_FIXED.json` (+ `_FB` = `amb_fallback`) | `sH_FG_SFV_SHIPPED.json`, `sH_FR_SDV_SHIPPED.json`, `sH_FG_HFA_SHIPPED.json` | 200 |
| Formation sweeps, 0-Marksman Ambusher fallback | `sH_FG_SFV_FIXED_FB.json`, `sH_FG_HFA_FIXED_FB.json`, `sH_FR_SDV_FIXED_FB.json` (the Gen-16-trio fallback sweeps were stopped unfinished: CPU throttled, low priority) | — | 200 |
| Recommended-lineup confirmation (captains × formation × final joiners) | `sH_FINAL3_{G,R}_FIXED.json` | `sH_FINAL3_{G,R}_SHIPPED.json` | 400 |
| Per-flag joiner ranking (§9) | `sH_JR_{G,R}_FIXED.json` | `sH_JR_{G,R}_SHIPPED.json` | 250 |
| Joiner mixes | `sG_JMIX_{G,R}_FIXED.json`, `sH_JMIX2_{G,R}_FIXED.json` | `sG_JMIX_{G,R}_SHIPPED.json`, `sH_JMIX2_{G,R}_SHIPPED.json` | 500 / 400 |
| Additive-stacking sensitivity | `sH_JMIXADD_{G,R}_FIXED.json`, `sH_JMIX2ADD_{G,R}_FIXED.json` | — | 500 / 400 |
| `K_skill` 0.15 / 0.50 / 1.00 | `sG_K{G,R}_FIXED.json` | `sG_K{G,R}_SHIPPED.json` | 500 |
| Stat floor 0.40 vs 0.10 | `sG_FLOOR_FIXED.json` | `sG_FLOOR_SHIPPED.json` | 500 |
| Greedy joiner search | `sF_greedy_F{1,2}.json` | — | 200 |
| G12 per model and variant | `g12ev_M{0,1,2}_{fixed,shipped}.json` | same | 40 |

Files prefixed `INVALID_buggy_addincr_` come from the first additive-stacking patch, which lost passive contributions across the per-turn `_Mods` copy. They are superseded by the re-runs above and must not be used.

Drivers: `sG_matrix.py` / `sH_matrix.py` (own × enemy × model matrices), `sE2_forms.py` / `sH_forms.py` (formation sweeps), `sD2_trios.py`, `sB4_ablate_ev.py`, `sF_greedy.py`, `g12_ev.py`. Tables: `rep_tables.py`, `an_*.py`.

### A.3 Provenance check (why pre-pinning results can be trusted)

- The first analyst's early runs carried no explicit engine pin. They ran on whatever `pvp_turn_engine.py` held at the time, and it held the refresh fix until the revert at 03:01.
- One cell from each of the 13 unpinned result files was re-run today under **both** pins with the identical spec, seed and n. **All 13 reproduced exactly under FIXED** and differed under SHIPPED; for example, the M1 garrison cell Seigel/Flora/Vulcanus vs the Seigel/Dominic/Vulcanus rally reads +13.7 FIXED vs +45.1 SHIPPED.
- The files are `sD2_r2`, `sG_GJsets`, `sG_RJsets`, `sG_Q3`, `sG_Q4`, `sG_Q5`, the four `sE2_*` sweeps, `sG_FINAL_G/R_4471` and `sD_trios_r1`.
- Three explicitly pinned controls reproduced their own variant.
- They are therefore FIXED results on today's code, and are labelled FIXED in this report. Script: `probe_prov.py`.
