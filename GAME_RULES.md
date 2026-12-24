# WoS Battle Simulator — Game Rules (source of truth)

Confirmed rules for the battle-formula derivation project. Every rule here was
either confirmed by Martin directly or verified against cited sources. Update
this file whenever a rule is confirmed, corrected, or added.

**Ultimate objective**: ingest many battle reports and decipher the underlying
battle formula — how Attack/Defense/Lethality/Health and all modifiers produce
the report outcomes (Losses / Injured / Lightly Injured / Survivors).

Data sources: `WoS battle simulator.xlsx` (tabs: Hero Stats, Hero Profile,
Hero Skills, Troop Stats, Current Stats - Self/Enemy), whiteoutsurvival.wiki
(hero pages, stat-bonus article, rally article), wostools.net (troop pages).
Code: `wos_sim/` package loads the workbook into typed models.

---

## 1. Troops

- Three classes: Infantry, Lancer, Marksman. Four combat stats: Attack,
  Defense, Lethality, Health. (Power/Load/Speed are non-combat.)
- **Troop tier config is PER PLAYER**: each participant (captain or joiner)
  brings their own tier/FC mix, even across classes (e.g. FC10 T11 Infantry
  with FC9 T10 Lancers). Full T10 & T11 FC0-FC10 tables are codified in
  `wos_sim/troop_catalog.py` (`troop_base_stats(tier, fc, class)`).
- Primary configs in current data: **T11 FC9, T11 FC10** (**T12** later).
  Verified against wostools.net — workbook "Troop Stats" tab matches exactly:

  | Tier | Class | Atk | Def | Leth | HP |
  |---|---|---|---|---|---|
  | FC9 T11 | Infantry | 18 | 27 | 17 | 26 |
  | FC9 T11 | Lancer | 27 | 19 | 25 | 18 |
  | FC9 T11 | Marksman | 28 | 19 | 26 | 18 |
  | FC10 T11 | Infantry | 19 | 28 | 18 | 27 |
  | FC10 T11 | Lancer | 28 | 21 | 26 | 20 |
  | FC10 T11 | Marksman | 30 | 21 | 27 | 20 |

- Stat bonuses are percentages **multiplying these base stats** ("troops are
  the avatar of the stats").

## 2. Stat-bonus aggregation (CONFIRMED, verified to 5 decimals)

```
Displayed stat (scout / battle-report panel) = TroopBase × (1 + Σ standard bonuses) × (1 + Σ special bonuses, net)
Effective stat IN BATTLE = Displayed stat × (1 + Σ hero skill increases on that stat) × (1 + Σ troop-skill rows)
                           ÷ (1 + Σ enemy cuts + self-penalties on that stat)               [s.6t, decided 2026-10-02]
```

**[Corrected 2026-10-02.]** Until this date the standard-pool bullet below also
listed "hero expedition-skill stat buffs". That was wrong: hero expedition skills
are NEVER inside any displayed panel (captains' included - s.6g "Hero SKILLS never
appear in the panel", re-measured by the Health ladder H01-H11, s.6t) and they are
not in the standard pool. They form a THIRD pile that is applied at battle time:
the heroes' increases on the same stat ADD to each other inside it (MEASURED for
two different captains' Health skills; the engine adopts the same rule for joiner
first-skills such as Bradley +25% Attack, copies, timed rows and the other stats,
unmeasured), and the pile multiplies the displayed stat. The two-factor formula
above is exactly what the PANEL shows; the engine adds the third factor in battle
(`pvp_turn_engine`, 2026-10-02).

- **Standard pool (additive)**: research, chief gear, chief charms, hero gear,
  hero base-stat contributions ("Heroes Effect"; the exclusive gear's own stat
  too). Everything sums. Hero expedition SKILLS are not part of it (see above).
- **Special pool (multiplicative layer)**: ONLY two source types —
  **exclusive widget skills** ("Rally/Defender Troops X +15%") and **buff
  items** ("Troops Attack Bonus +20%"). These pool additively *with each
  other*, then apply as one factor. Verified from wiki worked examples:
  541.6 + (20+5) + 541.6×0.25 = 702 (single pooled factor, NOT compounding).
- **Hero skill pile (third factor, battle time, in NO panel)**: the SUM of the
  heroes' positive stat increases on that stat, applied as ONE factor on the
  displayed stat, at face value (a +20% Health skill is x1.20 of Health).
  MEASURED (s.6t, Health ladder): two different CAPTAINS' passive Health skills
  add (Eleonora S1 + Patrick S1), beside one widget and one buff item, and the
  pile is not in the panel. ADOPTED by the engine on the same rule, NOT
  measured: joiners' skills, copies of one skill, timed rows, and Attack /
  Defense / Lethality.
- **Cuts of an ENEMY stat and self-penalties (every negative hero stat row),
  decided 2026-10-02**: they ADD inside ONE divisor per (side, class, stat), the
  stat is divided by 1 + sum of the cuts (a -25% Attack cut is x0.80, two are
  x0.667, a +25% buff and a -25% cut cancel exactly). No exponent, no floor: the
  divisor cannot reach zero. ADOPTED, not measured for hero stat cuts - every cut
  measured so far is a divisor (the panel's enemy penalties, STAT_PANELS_FORMULA.md;
  damage-taken cuts, s.6u); Test E of EXPERIMENT_SKILL_POOLS.md (a buff against a
  cut) decides the form and whether a cut nets against the target's own buff.
  This replaces the s.6l product of (1 - x) and the mod_gamma squeeze. Troop-skill
  stat rows (Bands of Steel, Body of Light, Flame Charge) are their own factor at
  face value (ADOPTED). In a RAW profile a widget ADDS to the own item / pet pool
  (MEASURED, s.6t).
- **Enemy debuff items net against the special pool before applying**:
  +20% buff vs −20% enemy debuff → net 0.
- Verified against Martin's own calculator (Current Stats - Self):
  Scouted = (Base + HeroesEffect + Gear×Fudge) × (1+Buff) + Buff — exact.
- Scout/battle report "Stat Bonuses" panel: green column = own, red = enemy.
  "Scouted Stats" 29.78573 means +2978.573%.

## 3. Expedition skill activation (CONFIRMED)

- Only **Expedition** skills exist in this model. Exploration skills are
  always ignored.
- **Every battle is Rally vs Garrison** — rally-vs-rally and field battles
  do not exist in this model.
- **Captain (rally lead / garrison leader)** — identical rules for rally and
  garrison: march has one hero per class; ALL 9 skills (3 heroes × 3) +
  all 3 widget skills activate.
- **Widget asymmetry (confirmed)**: Infantry heroes' widgets are ALWAYS
  Garrison-scoped (except irrelevant gen-1), so a rally captain can trigger
  at most TWO widgets (Lancer + Marksman heroes) while a garrison captain
  with three defensive heroes can trigger all THREE. There is no other
  intrinsic defender bonus — no wall/city freebies.
- **Joiners (rally or garrison)**: per joiner only the slot-1 (flag) hero
  matters, and only that hero's FIRST expedition skill. Slots 2-3 and joiner
  widgets contribute nothing. Cap: 4 joiner contributions — the game keeps
  the 4 highest-leveled first-skills among all joiners. Duplicates STACK
  (dedup removed 2026-07-09) — but NOT additively: same-skill Damage-Taken
  reductions compose multiplicatively, `Π(1 − x_i)` (MEASURED 2026-09-11,
  Wu Ming ladder, see §6 note) **[SUPERSEDED 2026-10-02 — kept as history: a
  cut is a DIVIDER, 1/(1+x), MEASURED to x = 0.40 by the Ahmose ladder
  AV01-AV03 (the literal 1−x is rejected by 11 turns), and cuts active on the
  same turn add inside ONE divisor, 1/(1+Σx) — SUPPORTED by Eleonora's pair and
  by the Wu Ming rungs re-read this way (worst error 0.7 % against 4.8 % for
  `Π(1 − x_i)`; `formula_research/dt_pooled_divisor_wuming_20261002.py`). The
  09-11 acceptance of `Π(1 − x_i)` came from a ±5 % rule that could not tell
  the forms apart. See §6u. DECIDED 2026-10-02 and IMPLEMENTED: the ARMY
  engine now pools damage-taken cuts in one divisor (and damage-dealt cuts in
  their own); increases keep the product; PATCH_NOTES.md.]**; Damage-Dealt increases are multiplicative by
  symmetry only (UNMEASURED — Nora/Reina/Jessie ladders pending). The
  earlier "additively" wording here pre-dated the measurement (fixed 2026-09-28).
  **Timed same-skill copies do NOT stack (MEASURED 2026-09-29 on Ahmose S1,
  a timed buff):** duplicate copies put ONE status on the troops (1/2/3
  Ahmose copies = 673 turns; Lv2 captain + 2×Lv1 joiners = Lv2 alone = 705)
  although every copy logs its own triggers. **Chance-based copies behave the
  same (MEASURED 2026-09-30, Flora S1 Lv1 on the killer side, victim = 1 T1
  Infantry behind a Gatot shield): 0/1/2/3 copies → 52/44/41/39 turns with
  22/46/59 procs; each copy rolls independently (~0.50 per turn) and the
  report counter is the SUM, but the extra damage scales with the number of
  turns having AT LEAST ONE proc (1.48× and 1.83× rung 1; one-status
  predicts 1.6×/1.8×, additive 2.2×/3.0×, multiplicative 2.3×/3.2×).** The
  engine applies the one-status rule to all timed and chance-based Skill-1s
  (Gordon, Logan; Alonso, Flora, Greg, Hector, Lynn, Mia, Molly, Natalia) -
  scoped per attacking class for the per-attack skills (next bullet group).
  PASSIVE copies (Norah S1: 281/289/297/306 for 0-3 Lv1 copies; Wu Ming S1)
  DO stack.
- Hero generation ≈ server age: gen 1 at day 0, +1 per 100 days; competitive
  captains field gen / gen−1. SR & legacy heroes are joiner-flags only —
  hence the workbook records only their Skill 1.
- Proc-skill math: simulator computes expected effects **from raw fields**
  (probability J, per-proc amount K, cadence L/M, duration N/O); column H
  ("Average Amount %") is display-only.
- **Counting units** for cadence (col M) and duration (col O) — confirmed:
  - **Turns**: battle turns; side- and troop-type-agnostic.
  - **Attacks**: attack events on the skill owner's side, any troop type
    (my Inf → my Lancer → my Marksman counts 1, 2, 3).
  - **Strikes**: attack events by the skill's OWN troop type only, own side
    (Infantry "every 5 strikes" counts only that Infantry's attacks).
  - **Received**: recipient-gated — as a trigger it counts hits received;
    as a duration/effect scope the effect only applies to units that were
    actually hit by the skill (a Lancer never touched is never affected).
- **Per-attack chance skills affect THAT ATTACK ONLY (owner rule, Martin
  2026-10-01).** A hero skill worded "all troops' attack has an X% chance of
  …" (or "grants all troops an X% chance of …") is ATTACK based, not turn
  based: each attacking class rolls it per attack (about 1.5 rolls a turn at
  p = 0.5 with three classes alive - the report counters agree), and when it
  procs it affects THAT ATTACK ONLY, never the whole side for the turn.
  Corollaries: (a) a curse on the target (Mia S1 "cursing the target", Flora
  S1 "increasing enemies' Damage Taken") is extra damage on the attack of the
  class that rolled it, not a Damage-Taken status on the enemy; (b) a dodge
  (Reina S2, "dodging normal attacks") protects only the class that rolled it,
  from NORMAL attacks only - skill damage still lands; (c) several copies of
  one skill still share ONE status per turn - the classes that rolled are
  unioned, so a class's attack is affected once, with chance 1-(1-p)^k for k
  copies (what the Flora ladder above measured). Per-attack skills whose text
  GIVES a duration (Greg S2, Alonso S2, Rufus S3: "for 2 turns") are genuine
  multi-turn statuses and last as written. Skills worded the same way that deal
  damage directly (Molly S2, Alonso S3, Philly S2, Gregory S2, and Mia S2 "Lucky
  Charm" - the T12_05 report credits it 23 triggers / 32,814 direct kills) are
  direct-damage procs. Engine since 2026-10-01
  (`pvp_turn_engine._is_per_attack_effect`; `PATCH_NOTES.md`); before that the
  engine turned any one class's proc of Mia S1/S2, Flora S1 and Reina S2 into a
  side-wide status for the whole turn (83-84 % / 79 % of turns; Reina's 20 %
  dodge made her whole side immune to all damage on 46 % of turns).

## 4. Battle mechanics (CONFIRMED)

- Turn-based. Per turn each surviving troop class on each side makes its
  normal attack(s) (**6 normal attacks** total when all types are alive: 3
  classes x 2 sides).
- **RESOLUTION IS SIMULTANEOUS (Martin, domain-authoritative — CONFIRMED
  2026-07-09).** The attacker (rally) and defender (garrison) BOTH compute their
  damage from the SAME start-of-turn troop counts; procs/skills are calculated;
  then casualties are removed TOGETHER at the END of the turn (reducing counts
  for the NEXT turn only). There is **NO first-strike and NO within-turn
  retaliation** — a side's losses this turn do NOT reduce its own output this
  turn, and the defender does NOT fire with an already-thinned army. Any earlier
  "attacker first, then defender retaliates" wording was WRONG. (The turn engine
  already resolves this way: both sides' damage packets are built from the
  current counts, then both applied — `pvp_turn_engine.py` turn loop.)
  Corollary: with EXACTLY equal stats on both sides a battle is a mutual
  annihilation (both wiped the same turn). Real reports never have exactly equal
  stats — each player's chief gear / island / expert / research bonuses differ,
  so every real battle is decided by the stat + proc gap, not a role advantage.
- **Damage absorption order: Infantry → Lancer → Marksman.** All attacks hit
  Infantry while any Infantry lives; then Lancers; then Marksmen.
- **Exception — Ambusher (LANCERS ONLY)**: Lancer attacks have a 20% chance
  to strike Marksmen directly from turn 1, bypassing the front line. The
  ambush is an EXTRA attack by the whole Lancer stack on the Marksmen - the
  Lancers ALSO make their normal attack on the front that turn (owner-confirmed
  2026-10-01; this is what the engine does: a second whole-stack packet aimed at
  the backline on top of the Lancers' normal packet).
- **Damage-scope convention**: any effect described as plain "damage"
  applies to BOTH normal and skill damage. Only effects explicitly scoped
  ("normal attack", "skill damage") are category-restricted. (E.g. Crystal
  Shield's offset applies to skill damage too.)
- **Damage Dealt / Damage Taken are not stats** — they exist only inside
  battle resolution. How they combine with Attack/Defense/Lethality/Health
  is UNKNOWN and is the formula to be derived. Working hypothesis (MAIN
  PAGE): TroopLoss ~ Attack×Lethality×(1+DD)×(1+enemy DT) vs (Def×HP)/unit HP.
- **"Attacks" counters count the skill owner's side only** by default; the
  engine has a `count_enemy_attacks` flag for the occasional exception.
- **Timed skills REPEAT (owner-confirmed 2026-09-28).** A skill that re-fires
  while its previous effect window is still live REFRESHES that window - the
  window is re-anchored on the newest firing, never stacked - so "every N
  turns, X for N turns" is up for the whole battle (Ursar S2, Vulcanus S3, the
  per-strike 1-turn rows of Rufus S2 / Dominic S2 / Elif S3 / Ahmose S3 / Logan
  S1, consecutive chance procs). The pre-2026-09-28 engine kept the first
  firing's start and went dark after the first window (`PATCH_NOTES.md`).
- **"Every N turns" skills fire at the END of each cycle (turns N, 2N, 3N …),
  not on turn 1** — measured on Vulcanus S3 (3, 6, 9; the Type-1 clock) and
  Ahmose S1 (5, 10; 673 turns → 134 fires). Engine default since 2026-09-30
  (`PATCH_NOTES.md`); per-strike/per-attack cadences count attack events
  from 0 and are unaffected.

### Battle formula hypotheses (sources reviewed 2026-07-02, to be FITTED)

Codified in `wos_sim/battle.py`; every choice is a parameter.

- **H1 "ratio kernel"** — community consensus (kingshotguides.com, Reddit
  r/whiteoutsurvival "What is lethality?", Google snippet; Kingshot ≈ WoS):
  `kills ≈ k × N^0.5 × (Atk × Leth) / (EnemyDef × EnemyHP) × SkillMod`,
  divided by target unit base Health. √troop scaling; Attack & Lethality
  multiply with equal weight; NO attack-vs-defense / lethality-vs-health
  pairing (explicitly called a myth by the community). Same shape as
  Martin's MAIN PAGE hypothesis.
- **H2 "two-channel"** — WoS Customer Service explanation: Attack damage =
  calculated damage mitigated by target Defense (+ damage-reduction
  effects); Lethality = TRUE damage, ignores Defense and all defensive
  modifiers, reduces Health exactly. Kept as alternative kernel.
  (H1 and H2 are algebraically close; reports will discriminate.)
- **SkillMod composition**: Kingshot guide claims same-hero joiner stacks
  add (4×25% → 2.0×) but DIFFERENT heroes' buffs multiply (1.5×1.5).
  Martin confirmed additive for same-skill stacks; cross-source
  composition is a fittable engine option (modifier_stacking).
- **MEASURED 2026-09-11 (first pass, six Gatot-clock battles, Wu Ming S1 Lv2/Lv3 — `wos_sim/formula_research/EXPERIMENT_DT_STACKING.md` §8):** same-hero Damage-Taken stacks **multiplicatively** (accepted at ±5%); raw additive REJECTED (−7.5% on the two-source rung); the engine's `mod_gamma=0.30` compression on DT REJECTED (+8.9% single-source). A consistent 3–4.5% shortfall below pure multiplicative hints at mild compression (recorded, not fitted; max-level rungs infeasible — owner 2026-09-11). **ENGINE 2026-09-16:** `TURN_PARAMS["modifier_stacking"] = "multiplicative"` — DT by measurement, Damage-Dealt by symmetry (owner decision; hypothesis, unmeasured). Retires the additive −100% floor that made a class immune. **[SUPERSEDED 2026-10-02: the "mild compression" this pass hinted at is the divider (s.6u). The default mode now composes a channel as (product of the increases) / (1 + sum of the cuts) for DT (measured) and DD (adopted); `mod_gamma` is read only by the non-default modes.]**
- **Casualty split**: incapacitated = damage received / unit health, then
  split killed / severely injured / lightly injured by parameterized
  shares (context-dependent; fit from reports). RNG = optional
  multiplicative noise per attack event (rng_sigma).
- Modifiers can be scoped by damage category: Normal attacks / Skills / Both.
- Report outcome categories: Losses, Injured, Lightly Injured, Survivors.

## 5. Troop skills (from wostools.net; verified vs "Troop Stats" tab)

Innate to troop class at the given unlock. Proc skills recorded with raw
mechanics; expected value (EV) shown as the workbook encodes it.

| Class | Unlock | Skill | Raw effect | EV encoding |
|---|---|---|---|---|
| Infantry | T1 | Master Brawler | +10% attack damage to Lancers | DD +0.10 vs Lancer |
| Infantry | T7 | Bands of Steel | +10% Defense against Lancers | Def +0.10 vs Lancer |
| Infantry | FC5 | Crystal Shield II | 37.5% chance to offset 36 damage | −13.5 flat damage per attack |
| Infantry | FC8/FC10 | Body of Light I/II | Defense +4%/6%; extra 10%/15% damage reduction while Crystal Shield active | see contradiction A |
| Lancer | T1 | Charge | +10% attack damage to Marksmen | DD +0.10 vs Marksman |
| Lancer | T7 | Ambusher | 20% chance to strike Marksmen behind Infantry | targeting rule, no stat |
| Lancer | FC5 | Crystal Lance II | 15% chance of double damage | DD +0.15 |
| Lancer | FC8/FC10 | Incandescent Field I/II | 10%/15% chance of half damage taken | DT −0.05 / −0.075 |
| Marksman | T1 | Ranged Strike | +10% attack damage to Infantry | DD +0.10 vs Infantry |
| Marksman | T7 | Volley | 10% chance to strike twice | engine: literal 2nd attack event (re-rolls procs, advances counters); tab keeps DD +0.10 shorthand |
| Marksman | FC5 | Crystal Gunpowder II | 30% chance of +50% damage | DD +0.15 |
| Marksman | FC8/FC10 | Flame Charge I/II | basic attack +4%/6%; extra 25%/37.5% damage while Crystal Gunpowder active | Atk +0.06; DD +0.1125 (=0.375×0.30) |

Version note: FC9 troops still use the version-I skills where the II unlock
is FC10 (Body of Light, Incandescent Field, Flame Charge). FC5-unlocked IIs
(Crystal Shield/Lance/Gunpowder II) apply from FC5 up.

"Against" direction depends on the attribute: for damage effects it is the
TARGET class (Charge: vs Marksman targets); for Defense effects it is the
ATTACKER class (Bands of Steel: when attacked by Lancers).

## 6. Workbook encoding conventions

- "Hero Skills" tab: one row per atomic effect; a skill = rows grouped by
  (hero, skill source). Column H = max-level amount (decimal); negative =
  reduction. Foe = debuff on enemy troops.
- "The target" of per-attack procs is materialized as the front line
  (enemy Infantry), or Inf+Marks for Lancer attackers (Ambusher leak).
  - **CORRECTION (Martin 2026-07-25):** "the target" means only the UNIT(S)
    ACTUALLY STRUCK, scaled by attacker count — 1 Lancer hitting 100 Infantry
    debuffs 1, not the whole class. This is §3's "Received" semantics. The old
    "materialized as the whole front line" shorthand OVER-COUNTS class-wide; the
    struck-unit reading supersedes it (Stage-8 hero layer uses `Target.TARGET`).
- Widget rows are the ±15% Rally/Garrison stat skill only (the widget's
  other skill is exploration-only).

## 6b. Battle report extraction (procedure confirmed on report_001)

Friendly side is ALWAYS the left column; friendly may be attacker or
defender. White sword icon = attacker, white shield = defender.

1. **Overview**: Troops, Losses, Injured, Lightly Injured, Survivors per
   side. Killed = Losses + Injured. Identity: Troops = Killed + Lightly
   Injured + Survivors. The side reaching 0 survivors first loses.
2. **Troop comparison**: per-class share %, FC badge (10 = 100% FC10;
   badge 9 = NOT all FC10, treat as ~FC9 average), tier level (e.g. 11.0;
   a 10.5 is a weighted average - use as a triangulation reference only;
   exact per-tier counts come bottom-up from the joiner panels).
3. **Stat Bonuses (scouted)**: 12 params per side. CONFIRMED: displayed
   values ALREADY NET the enemy's debuff items and pet penalties.
   Back-calc (divisor form, 6h): std = (1+Scouted)(1+P_enemy)/(1+S_own)-1.
   Hero skills are NOT included. SUPERSEDED (2026-07-03 set 5): hero
   stat skills are MULTIPLICATIVE factors on the stat, NOT additive with
   the panel - Seo-yoon +25% attack on a +850% panel account moved kills
   x1.2506 (additive predicted x1.026). See 6l.
4. **Special Bonuses panel**: composition of the special pool per side -
   war items (+-20%), widget skills (role-scoped: Rally/Defender rows),
   pet bonuses (+10% own stats) and pet enemy-penalties (Def -10%,
   Leth -5%, HP -5%). Reconciles exactly with the Hero Skills tab widget
   rows and the context-scoping rule (verified on report_001).
5. **Lead skill details**: per captain hero - his 3 expedition skills plus
   his class's troop skills. Stats-based rows show Triggered=1; PER-ATTACK
   procs (cadence 1) ALSO display Triggered=1 (game hides turn counts).
   Kills column records DIRECT damage kills only (indirect stat-boost
   contributions are never recorded). Per the CS explanation, Lethality is
   true unmitigated damage - the Kills rows likely isolate that channel.
6/7. **Joiners** (per side): flag hero (Skill 1 relevance), troops sent,
   kills, losses+injured, lightly injured, survivors, per-tier breakdown.
   Joiner universality: all troops share the rally's stats and activated
   skills; only troop type/quality/quantity differ per joiner.
   **Captain identification**: in a RALLY the captain is always the first
   block. In a GARRISON the game auto-selects the STRONGEST player as
   captain regardless of display position (the overview name is the CITY
   OWNER, not necessarily the captain; the skill-details panel always
   shows the actual captain's trio). Garrison joiners = the first four
   non-captain blocks from the top. When the captain isn't obvious from
   the screenshots, ask Martin (it's their strongest whale).

Turn-count triangulation (no turn display in reports): intersect cadence
skills' trigger counts, e.g. every-3-turns x9 => 27-29 and every-4-turns
x7 => 28-31, giving ~28-29 turns for report_001.

### Empirical discoveries from report_003 (defender win, Dec-2025 era; identities exact)

- **The injured share is LOCATION/STRUCTURE-dependent, not era-dependent**
  (revised after report_006): Oct-2025 fortress X:597 = 35%, Dec-2025
  X:117 structure = 30%, 2026 city + fortress battles = 35%. Constant
  within a report and across both sides; read it per report.

### Empirical discoveries from report_006 (Oct-2025, class-omission battle)

- **Composition experiment**: attacker (Smarty, won) brought ZERO Lancers
  (51% Inf + 49% Marks); defender brought ZERO Marksmen (61% Inf + 39%
  Lancers). Omitting a class removes its troop-skill rows from the battle
  panel entirely (friendly Lloyd's lancer rows and enemy Bradley's
  marksman rows are empty) - independent confirmation of class scoping.
- **Joiners tailored to composition**: Nora x4 = Inf+Marks DT -15% / DD
  +15% each -> EV -60% damage taken / +60% damage dealt covering the
  ENTIRE no-lancer army. Won despite conceding the untouchable-lancer
  class and the bypass channel.
- Defender pets all zero (older account/era). Specials panel top cropped -
  items/widgets rows missing, pending re-crop.
- Collapsed participant blocks (totals only, no per-class rows) are valid
  and handled; side totals and kills still reconcile exactly.
- **Losses vs Injured is NOT battle mechanics** (Martin): losses occur only
  when the infirmary overflows; with enough healing nothing ever dies.
  Treat Losses + Injured as one "killed" bucket driven by battle mechanics;
  their split is external.
- **New special-bonus category: "Appointment-based Troop's X"** (president/
  minister appointments; e.g. +7.5% all stats). Special pool sources are now
  item / widget / pet / appointment.
- Older-era panel has no pet enemy-penalty rows.
- Composition panel can show ABSOLUTE COUNTS (preferred over %); Martin can
  send counts in future reports.
- Winner's lancers untouched AGAIN (3/3 reports).
- Row-class assignment check works: AngerR's "marksman" row was actually
  Lancers (caught by panel-count reconciliation + kill-rate signature).
- Widget reconciliation now 6/6 (Defender Atk/Def/Leth +15% = Lloyd +
  Hervor + Ligeia garrison widgets exactly).

### Joint fit status (v0 ratio kernel, e=0.6, k=100, four reports, 2026-07-02)

- report_002: MATCH (within 10%). reports 001/003: sim favors attacker,
  actual defender won. report_004: sim favors DEFENDER (like Martin's own
  expectation), actual attacker won. No garrison freebie exists (Martin) -
  so the misses are NOT a side bonus; the static-EV kernel misses the
  BATTLE DYNAMICS that actually decide outcomes:
  1. The battle is a front-line race - whoever's Infantry falls first
     loses the absorption shield and collapses (4/4 reports).
  2. Lancers are STRUCTURALLY UNTOUCHABLE while infantry lives (nothing
     bypasses to them) - winner's lancers took zero casualties 4/4.
     Marksmen are erodible from turn 1 via Ambusher bypass. Damage
     invested in lancers is safe; in marksmen it degrades over the battle.
  3. Additive-pool dilution: stat-type skills (+30% Def) land on ~+3000%
     pools => <1% relative effect. DD/DT-type skills multiply OUTSIDE the
     pools => full effect. DD/DT joiner picks are ~25x more potent.
  4. v1 engine must therefore model: per-turn proc scheduling (not static
     EV), damage-category channels (not averaged), the marksman-erosion
     feedback loop, and check DT stacking form (Marty's Wu Ming x2 +
     Ahmose stack would be -90% additive - his infantry still fell, so
     DT reduction likely stacks multiplicatively or is capped).
     [2026-09-11: MEASURED — multiplicative, additive rejected; see §148 note.]

### Empirical discoveries from reports_004/005 (the fortress pair, 2026-03-28/29)

- Same fortress, same defender army (healed), 48 minutes apart; both lost
  despite superior stats, quality, and numbers. Attackers used the same
  recipe: captains Gisela/Flora/Vulcanus + Jessie/Renee flags, lancer-heavy.
- **Formula framing CORRECTED by Martin (and it reconciles r5)**: the
  right comparison is not class-vs-class stats but WALL-CENTRIC - enemy's
  damage-dealer (Lancer+Marksman) Attack x Lethality volume vs my
  Infantry's Defense x Health. Infantry's own damage output is nearly
  negligible; its role is to hold the line - once it falls the army is
  squishy. Redone this way with EQUAL stat weights: r5 stats-only =
  0.63x (Marty should win); adding joiner DD multipliers = 1.33x enemy
  favor (observed 1.66x; erosion dynamics plausibly cover the rest).
  The lethality-downweight hypothesis is therefore DEMOTED - the
  equal-weights kernel + wall framing + skill multipliers largely works.
  Exponents stay as fit dials, but expected ~1.
- **Class output coefficients - REFINED by the first kernel fit**: the
  huge per-unit kill-rate gaps (Lancers 9-60x Infantry) are mostly the
  SQRT LAW acting on stack sizes (per-unit output ~ N^(e-1); big infantry
  stacks dilute), not a hidden class multiplier. Fitted coefficients are
  mild: k_Inf ~0.6, k_Lancer ~1.5, k_Marks = 1.

### First kernel fit results (6 reports, static wall-centric model, 2026-07-02)

Model: G = sum_c k_c N_c^e Atk_c Leth_c^b (1+dd_c) / (WallDef x WallHP)
x (1+wall_dt); fitted on damage ratios + within-side kill shares.

- **e = 0.50 recovered from the data** - the community's sqrt-troops law
  confirmed independently.
- **Lethality weight b = 1 confirmed** (freeing b moves it UP, never
  down) - Martin's wall-centric correction empirically vindicated; no
  lethality downweighting.
- k_Inf 0.6 / k_Lancer 1.5 / k_Marks 1.0.
- Kill-share observables mostly within ~2x; systematic misses are all
  the same shape: DEFENDER lancer shares under-predicted wherever that
  side's marksmen got bypass-eroded (static model uses initial counts;
  reality integrates a decaying marksman force while lancers never
  decay), and r4/r6 damage ratios miss for the same reason.
- CONCLUSION: the static skeleton is right; the missing layer is TIME
  INTEGRATION - the v1 per-turn engine with bypass erosion and proc
  scheduling is the next build.
- Formation meta (Martin): 5-0-5 (no lancers, Nora x4 or Mia/Molly-style
  lancer-free flags) vs 6-4-0 (no marksmen, Bradley favored on defense -
  his skills are class-agnostic) were common strategies; more such
  reports incoming.
- **The marksman duel decides the erosion war**: near-equal marksman
  counts (369k vs 371k), Marty's better stats - yet her marks produced
  221,079 kills vs his 41,318 (5.4x per unit). Her larger lancer mass
  (451k vs 309k) eroded his marks faster via bypass while her Vulcanus
  (20 procs, 56,872 + 33,827 direct kills) outperformed his Ligeia
  (3 procs). Marksman output is an integral of a decaying force.
- Winner's lancers zero casualties: now 5/5 reports.
- Joiner meta confirmed again: DD-multiplier flags (Jessie x3 + Renee)
  beat stat/defensive flags (Gatot diluted to +0.9% relative).
- report_004 attacker panel completed via re-crop (BingChangSIR block);
  RiceCake confirmed stray. All five reports' identities exact.

- **35% injured share CONFIRMED across reports**: 0.35001 on all four
  side-observations so far, and it holds per-class too (attacker Inf
  0.35005, Marks 0.35007). Treat killed:lightly = 35:65 as a constant of
  this battle type.
- **Winner's back rows stay untouched**: the winning side's Lancers took
  ZERO casualties in both reports (r1 defender 603k, r2 attacker 144k)
  while posting the highest per-unit kills (0.81-0.93/unit). Marksman-heavy
  defense (52.6%) collapsed; lancer-heavy compositions have won twice.
- **Pro-rata attribution refined**: per-unit kill rates are identical
  across participants only when their troop quality matches (r1); with
  mixed tiers (r2: Lv 10.7-11.0) rates vary slightly per participant -
  attribution follows damage contribution, not raw unit count.
- **Two-row participant blocks are not always Inf+Marks** - assign classes
  by reconciling against the composition panel shares and per-unit kill
  rates (r2: three blocks carried Lancers in unexpected rows).
- **Widget reconciliation 4/4**: both reports' special panels match the
  captains' widget scopes exactly (r2: Defender Health +15% = Eleonora's
  Garrison Health widget; Rally Attack +30% = Fred + Rufus).
- Mixed tiers (Lv 10.7/10.9): panels do NOT show per-participant tier
  mix; aggregate weighted tier is the only tier signal - open question
  how to bottom-up exact T10/T11 counts.

### Empirical discoveries from report_001 (all identities verified to the digit)

- **Fixed 35% injured share**: Injured / (Injured + Lightly Injured) =
  0.35001 on BOTH sides — the killed-vs-lightly split appears to be a
  constant, not RNG (Losses were 0 in this garrison battle).
- **Pro-rata kill attribution**: within each class, every participant's
  kills-per-unit is identical (e.g. Infantry 5.13% for all 8 attackers) —
  the game resolves battle at SIDE-CLASS aggregate level and distributes
  kills to participants proportionally. Side-level simulation is correct.
- **Absorption confirmed hard**: defender's 603k Lancers took ZERO
  casualties (infantry never fell) while contributing 80.6% of defender
  kills. Defender Marksmen were wiped despite the front line holding —
  only reachable via Ambusher bypass; per-unit kill rates (Lancer 3.08/u
  at 17k vs 0.81/u at 603k) suggest troop exponent ~0.5-0.65.
- **v0 sim status** (assemble.py + fit_report.py): pipeline reproduces
  casualty magnitude and absorption structure, but favors the attacker -
  actual battle favored the defender 2:1. Leading suspects: unknown
  defender joiner first-skills (not in any panel; need hero IDs), v0
  omissions (Crystal Shield flat offset, damage-category channels,
  targeted troop skills), kernel form. To resolve with more reports.

## 6c. Data wishlist & open rule questions (assessment after 8 reports)

Confidence: accounting/activation layer ~95% (fully reconciled);
structural skeleton ~80% (validated incl. r6/r8 A/B); per-turn damage
engine ~40-60% (the frontier - residuals systematic, not random).

Most valuable next reports: (1) any battle NOT ending in a full wipe
(end-condition + uncensored damage), (2) more same-army A/B pairs like
r6/r8, (3) a near-even close fight, (4) an extreme mismatch, (5) more
30%-split structures (X:117 type).

Rule answers (Martin, 2026-07-02) — ALL CONFIRMED:
1. Hit units leave the battlefield IMMEDIATELY (out of commission). The
   35%/65% severe/light classification is post-battle bookkeeping for the
   infirmary economy - zero effect on battle mechanics. This anchors the
   erosion model: damage removes fighting units in real time.
2. Every battle ends in a wipe of at least one side - NO exceptions, no
   turn cap, no retreat. Mutual wipes (both sides 0 survivors) exist but
   are rare.
3. Ambusher proc = the WHOLE lancer stack's damage strikes the marksmen
   that attack event; the 20% is the chance per event, not a damage slice.
   **Clarified 2026-10-01 (owner):** it is an EXTRA attack - the Lancers also
   make their normal attack on the front line that turn; the ambush is not a
   redirect that replaces it (the engine models it as an additional
   whole-stack packet).
4. Mid-turn retargeting is immediate when a class falls; Ambusher still
   procs when marksmen are already the front (no practical difference).
5. r8 specials panel was erroneous - corrected to mirror r6 (data fixed).

Key untapped identification lever: the ~50 direct-kill proc rows
(kills + proc count + stack size + stats known) allow near-algebraic
solution of damage-per-attack-event, independent of aggregate fitting.

## 6d. Battle-type taxonomy & beast hunts (2026-07-02)

- **Battle types**: player city / fortress (X:597-style) = 35% injured
  share; **Foundry** (X:117 map, event-driven, siloed) = 30% share and
  "small nuances" per Martin - report_003 is a Foundry battle, treat as a
  special case (may explain its residuals). **Territory/banner battles**
  exist too (BattleReportData p4): specials include "Territory Defender
  Attack/Defense +10%", shares observed 45%/35%. Beast hunts: severe
  share tiny (~0.2-1%) - shares are bookkeeping, type-dependent.
- **Beast hunts run the SAME battle engine**: beast armies = tiered unit
  groups (unit levels 4.1-10.0 shown like troop tiers) with a flat %
  bonus on all stats (Lv13 +18.5%, Lv18 +57%, Lv25 +257%, Lv30 +455%),
  and they proc troop skills (beast-side Crystal Lance / marksman gun
  procs observed). Beasts appear to never lightly-injure: all beast
  casualties are Losses.
- **beast_hunts.json** holds 11 controlled experiments (no heroes, no
  pets, no buffs, exact troop counts): class isolation (100 inf / 100
  lancer / 100 marks solo each wiping the same Lv18 beast), N-ladder
  (1/1/1 up to 10,000), a wall-size threshold bisection (900+600 loses,
  1,000+600 wins vs Lv30), and defeat-side (uncensored damage)
  observations. Key qualitative results already visible:
  - A single unit per class (1/1/1) wipes a 2,460-unit Lv13 beast with
    zero casualties - per-unit damage at N=1 is observable.
  - Class damage in isolation: marks wipe Lv18 in ~1/10th the turns
    infantry need (proc-count inference) - class output differences in
    isolation are far larger than stat products suggest.
  - 3,000 pure infantry LOSE to Lv30 while 1,000 inf + 600 lancers WIN:
    infantry buy time, lancers/marks convert time into damage.
  - Winner-side lancers untouched in mixed hunts (absorption also
    applies vs beasts).

## 6e. T12 "Exalted" (stats CONFIRMED 2026-07-04; core kernel unchanged)

- T12 base combat stats = same troop's T11 stats at matching FC level +3
  each. VERIFIED ALL THREE CLASSES against in-game screenshots (2026-07-04):
  model troop_base_stats(12,10,x) == screenshot exactly:
    Infantry  A22 D31 L21 H30  | Lancer A31 D24 L29 H23 | Marksman A33 D24 L30 H23.
  Power 178, Load 420, Speed 11 uniform. Owner confirms: core damage
  kernel UNCHANGED - T12 is just stronger stats + the three tier-3 skills.
- Research: Exalted (+3%/lv, +15%/stat + deploy capacity) + Molten
  (+1%/lv up to +120%/stat) - ADDITIVE stat pool, visible in panels.
  Troop counter unchanged.
- THREE T12 tier-3 SKILLS - exact in-game text + per-level values
  (screenshots 2026-07-04), all battle-start, 5 turns, "up to 8 rally
  members active when rallying OR garrisoning, higher skill level priority":
  * Indomitable Wall (Infantry): "reduces enemy Troops' damage inflicted
    by X% for 5 turns" - X = 0.6/1.2/1.8% at L1/2/3 (0.6%/level). Active
    members' levels SUM (Polar Terror: Total Level 4 -> 2.4% = 4x0.6).
  * Meridian Phalanx (Lancer): "reduces Infantry damage received by X%
    and increases Marksman damage dealt by X%, 5 turns" - X = 1/2/3% at
    L1/2/3 (1%/level). Two separate effects (own-inf DT down, own-marks
    DD up), levels sum across active members.
  * Starfire (Marksman): "increases Marksman damage dealt by X% every 5
    turns" - X = 0.5/1/1.5% at L1/2/3 (0.5%/level), STACKABLE every 5
    turns (i.e. +X% at turn 1, +2X at turn 6, +3X at turn 11, ...).
- RE-CONFIRMED 2026-10-17 (owner screenshots of the Exalted Infantry, Lancer and Marksman research pages, FC10): the
  three tooltips read 1.8 % (Indomitable Wall), 3 % (Meridian Phalanx) and 1.5 % every 5 turns (Starfire) = the level-3
  values above; base stats A22 D31 H30 L21 / A31 D24 H23 L29 / A33 D24 H23 L30 = troop_base_stats(12, 10, x) exactly.
  Wording: only Starfire's tooltip says "its effect stackable"; the other two say "up to 8 rally members can have this
  skill active at the same time" without that word (the level SUM above is from the July Polar Terror report: measured
  for Indomitable Wall, ADOPTED for Meridian Phalanx). The battle effect of all three is NOT measured: no lab battle has
  isolated it (test 6 of EXPERIMENT_GAP_TESTS_2026-10-12.md checks whether Starfire builds up every 5 turns).
- ACTIVATION RULE (answers the old open Q): each of the three skills
  independently activates on the TOP-8 rally members by that skill's
  level; the active members' levels SUM; applies to rally AND garrison.
  A NEW channel beyond captain+top-4-joiner - the T12 skills poll up to
  8 members. Engine TODO (when simulating T12): battle-start 5-turn
  buff windows + Starfire's every-5-turn stacking ramp.
- HARD CAP (Martin, 2026-07-04): the summed skill level is CLAMPED at
  MAX 24 per rally, per skill - no higher. This equals 8 members x L3
  (the natural ceiling) but is an EXPLICIT clamp the engine must apply:
    total_level = min(sum of active members' levels, 24)
  before computing the effect. => Effect maxima:
    Indomitable Wall  24 x 0.6% = -14.4% enemy damage inflicted
    Meridian Phalanx  24 x 1.0% = -24% own-inf DT and +24% own-marks DD
    Starfire          24 x 0.5% = +12% marks DD per 5-turn increment
                                  (still ramps additively each 5 turns).
- NOTE: earlier "T12 Crystal Shield" was a mis-note - Crystal Shield is
  the pre-existing FC3-FC10 infantry skill (25%/37.5% chance to offset
  36 damage), NOT a T12 addition. T12 adds only the three skills above.
- => T12 is now FULLY specified at the data level. No more T12 field
  experiments needed for the engine; remaining work is pure engine
  implementation of the 5-turn windows + Starfire ramp.

## 6f. Beast units == troop tiers (VERIFIED 2026-07-03)

Beast unit groups ARE troop-tier units: power-per-unit matches tier power
EXACTLY at integer levels (Lv6.0=20, Lv8.0=38, Lv5.0=13) and linear
interpolation at fractional levels (Lv2.4=4.8, Lv3.2=6.6). Residual
mismatches = my 0.1 badge misreads (Lv20 observed 23.199 = exactly 6.4);
the solver infers exact levels by inverting group power. Beast stats =
interpolated tier stats x (1 + beast bonus). Beast bonus ladder:
Lv5/8/10/13/15/18/20/25/30 -> +1.8/5.3/8.5/18.5/26.5/57/87/257/455%.
=> Every quantity in every beast hunt is now KNOWN except the damage
formula itself - the system is fully determined for fitting.
Calibration harness: wos_sim/calibrate.py.

## 6g. Calibration set 2 + Polar Terror (2026-07-03 morning, CONFIRMED)

Data: wos_sim/data/beast_hunts_marlinman2.json, polar_terror_rally.json.

BUFF ALGEBRA - EXACT (12/12 panel readings, <0.1 pct-point error):
  displayed_panel = (1 + permanent_bonuses) x (1 + SUM temporary_buffs) - 1
  Temporary buffs (buff items + pet skills) are ADDITIVE with each other
  inside one pool; that pool MULTIPLIES the permanent panel. Same algebra
  as the PvP special pool S_net - two independent confirmations of:
  Final = Base x (1 + additive) x (1 + special/buffs).

HERO PANEL INJECTION - a hero in a class slot injects their hero-card
  military stats as ADDITIVE pct-points into their OWN class's panel rows
  only (measured: Sonya lancer +780.6 Atk/+780.6 Def/+189.1 Leth/+175.1 HP;
  Rufus marksman +1321.0/+1321.0/+597.7/+597.7). Atk/Def deltas equal
  within a hero. Hero SKILLS never appear in the panel. Both heroes ->
  both class rows boosted, no interaction. => Reports self-document hero
  stat contributions; simulating a lineup from scratch needs hero cards.

HERO LAYERING (100 lancers vs Lv18, incapacitated): none 12.2 avg |
  Rufus-only 7.3 | Sonya-only 0.7 | both 0.7. Rufus had ZERO marksman
  troops -> his 40% casualty cut is battle-time skills only, and his S1
  (+25% attack additive ~ +2.6% relative here) is too small to explain it:
  the working driver is S3 (enemy Lethality -50%, 2 turns, 20% proc -
  9/5/3 procs observed). Sonya = panel injection on the actual troops
  (Def x1.85, HP x1.24, Atk x1.81) + S1 DD+20% + S2/S3 lancer amps.

STOCHASTIC SPREAD at N=300 vs Lv25: 3692/4140/2961/3553/4390 (sd ~16%).
ATTACK ELASTICITY: +10% attack (multiplicative) -> +17% beast losses;
  +17% -> +36% vs baseline mean. Elasticity ~2 = survival-time
  compounding signature (more damage -> beast dealer stacks erode
  faster -> even more relative output). Noisy (sd 16%) but directional.
MARKSMAN WALL: 600 marks + 400 inf vs Lv25 = 25,926 beast losses vs
  8,334 for 1,000 pure lancers - protected marksmen ~3.1x lancer output.
ABSORPTION CONFIRMED ON RECEIVING SIDE: beast lancer group takes ZERO
  losses while beast inf front stands; beast marks losses = our Ambusher
  bypass only. In the marks-wall run (no lancers on our side): beast inf
  WIPED -> our attacks moved to beast LANCER group; beast marks untouched.
  => absorption order Inf -> Lancer -> Marks, bypass goes to Marksmen.
BEAST-SIDE TROOP-SKILL PROCS now visible in skill panels (right columns).

POLAR TERROR (rally-only beast, Lv8 Abyssal Shelldragon, 750k units):
  - Beast units = tier units here too: power/unit 66.0 = EXACT T10.
  - Separate bonus ladder: +660% at Lv8 (field beasts: +5.3% at Lv8).
  - T12 skills CONFIRMED with in-game text: Indomitable Wall "reduces
    enemy damage inflicted by 2.4% for 5 turns" at Total Level 4
    (0.6%/level); Meridian Phalanx "reduces Infantry damage taken by 2%
    and increases Marksman damage by 2% for 5 turns" at Total Level 2
    (1%/level); Starfire "increases Marksman damage dealt every 5 turns
    by 2%" at Total Level 4 (0.5%/level, stacking). "Total <skill>
    Level: N" = SUMMED across rally members -> additive total-level
    stacking confirmed in-game (cap 8 members per wostools).
  - Rally composition panel shows FRACTIONAL tier levels (Inf 11.5 /
    Lancer 11.3 / Marks 11.4) = troop-weighted average of the T11+T12
    mix - same interpolation convention as beast units.
  - The report's Stat Bonuses panel = the VIEWER'S own panel (captain
    Marlinman's, incl. his active buffs, though he sent only 3 troops).
    Rally stat aggregation NOT visible -> open question; controlled farm
    rallies are the right probe.
  - Widgets inert for Polar Terrors (Martin) - neither rally nor
    garrison context applies. Joiner flag-hero skills invisible as usual.

## 6h. Enemy penalties + Bradley skill ladder (2026-07-03, CONFIRMED)

Data: wos_sim/data/enemy_penalty_ab.json, bradley_skill_ladder.json.

THE COMPLETE STAT FORMULA (all pieces now measured exactly):
  Effective stat = TierBase
                   x (1 + permanent panel)      [account research/gear/etc
                                                 + hero-card injection]
                   x (1 + SUM own special buffs) [items + pets + widgets,
                                                  additive within pool]
                   / (1 + SUM enemy penalties)   [DIVISOR - not subtraction]
  Enemy-penalty A/B panels: divisor RMS ~0.03-0.11 pct-points (0.11 when
  recomputed from the 1-decimal rounded JSON; QA 2026-07-04) vs 3.75
  (subtractive) and 2.02 (multiplicative 1-p) across 6 affected rows -
  a DECISIVE divisor win regardless of rounding.
  At small PvP percentages divisor ~= subtraction (why old fits worked).
  Code updated: reports.standard_pool(), assemble.assemble_battle().
  Battle-time hero skill stat buffs join the PERMANENT (additive) pool.

BRADLEY LADDER (weak farm MatiBlizzard, 30 fixed troops vs Lv13 Tapir,
one run per config, then 120-troop finale):
  - Hero card Expedition stats SCREENSHOT (+144.69 Atk/Def, +4.83 Leth/HP)
    == panel deltas to the display digit. Card injection PROVEN by
    document, not just inference. Stars grow the card (2-star: +206.7);
    skill levels change the panel NOT AT ALL.
  - Bradley skill ladders captured from in-game tooltips:
    S1 Veteran's Might: Attack +5/10/15/20/25% (all troops)
    S2 Power Shot: DD to Lancers +6%/lv, to Infantry +5%/lv (all troops)
    S3 Tactical Assistance: DD +6/12/18/24/30% for 2 turns every 4 turns
    (unlocks at 2 stars)
  - Trajectory (beast losses): none 160 | 1* 253 | +S3L1 263 | S3L2 297 |
    S1L3 287 | S2L3 324. The no-hero->1-star jump (marks kills 81->170)
    is a clean big signal; per-skill-LEVEL increments (3-6% EV) are BELOW
    single-run RNG noise (lancer kill column swings 59-95 with no
    lancer-relevant change). Skill-ladder resolution needs ~5 repeats
    per config - repeats are free (no upgrade), do them BEFORE upgrading.
  - Power Shot's Lancer component is INVISIBLE vs beasts (front is
    always infantry; bypass hits marksmen) - only the Infantry component
    acts. Needs PvP/wall-order variation to measure.
  - Lv13 Tapir refined: SIX groups (Inf 150+590, Lan 170+690,
    Mar 170+690). Absorption + bypass reconfirmed (beast lancer groups
    zero losses in every 30-troop run).
  - 120-troop finale (100-inf wall): DEFEAT->VICTORY, 2,460 wipe.

## 6i. Far Seer pure-infantry ladder (2026-07-03 midday, CONFIRMED)

Data: wos_sim/data/farseer_infantry_ladder.json (8 battles, weak farm,
pure T7/T2/T1 infantry vs Lv12 Musk Ox, no heroes, NO PROC SKILLS on
either side).

THE ENGINE IS DETERMINISTIC WITHOUT PROC SKILLS. Three identical
  T7 N=1000 runs produced identical results TO THE UNIT (252/252/252
  beast losses, 2/2/2 injured, identical power losses). All previously
  measured variance (10-16% sd) is proc-skill RNG. Consequences:
  (a) proc-free configs need ONE run per data point - arbitrarily small
  effects are resolvable; (b) the v1 engine core is deterministic with
  RNG only in the proc scheduler.

N-EXPONENT CROSS-VALIDATED: T7 N-ladder 900/1000/1100/1200 ->
  214/252/291/332 kills => kills ~ N^1.525. Survival time ~ N^1 (own
  wipe), so per-event exponent e = 0.525 - EXACTLY the static-fit value
  from the 8 PvP reports. Two independent derivations agree.

TIER LADDER at N=1000: T1 11 / T2 26 / T7 252 kills - clean kernel-shape
  constraints (naive per-event A*L-linear x survival-time overpredicts
  T7/T2 42x vs observed 9.7x -> kernel shape is NOT plain product-linear;
  solver must discriminate forms with these points).

BOOKKEEPING: own power loss = injured x tier power EXACTLY (lightly
  injured cost no power; also identifies attacker tier unambiguously).
  Beast power loss = kills x unit power exactly. Lv12 Musk Ox = Lv4.0
  units (9.0 power), bonus +14.4%, groups 570/670/670.

## 6j. Far Seer set 3 - Seo-yoon/Jassier ladders + kernel facts (2026-07-03)

Data: wos_sim/data/farseer_set3.json (22 battles, deterministic).
Confirmed skill tooltips: Seo-yoon "Rallying Beat" = all-troop Attack
+5/10/15% (L1/2/3); Jassier "Tactical Genius" L2 = +10% damage dealt.

LOCKED KERNEL FACTS (deterministic, exact):
1. ATTACK ELASTICITY = 1.0. When own survival time is unchanged, +x%
   attack -> +x% kills EXACTLY (Seo L1/L2/L3: x1.048/x1.102/x1.153 vs
   predicted 1.05/1.10/1.15; both beasts; integer rounding only).
2. ATTACK SKILL == DAMAGE-DEALT SKILL per point: Jassier +10% DD -> 257
   kills; Seo-yoon +10% attack -> 257 kills, identical config. (Cannot
   yet separate "skill multiplies attack" from "additive-with-panel with
   damage exponent 1.116" because the farm panel is tiny (12.1%). BIG-
   PANEL discriminator experiment: on Marlinman (+858% attack panel),
   additive predicts +1%, multiplicative predicts +10% - one run pair.)
3. N-EXPONENT e = 0.525 (third independent derivation: Seo-L2 Tapir
   ladder N^1.51-1.55; baselines compose: 257/1.10 = 177 x 1.2^1.525).
4. DETERMINISM extends to 3-class armies and hero configs (two exact
   replicate pairs).
5. Composition >> tier: 500 T7I + 200 T6L + 300 T6M kills 1,466 vs 252
   for 1,000 T7 infantry (marks per-unit output ~14x infantry).
6. Compounding reconciliation: Far Seer attack elasticity = 1.0 (beast
   damage sources barely erode -> fixed own survival) vs Marlinman
   elasticity ~1.7 (his marks/lancers erode beast dealers -> longer
   survival). Same engine, endogenous difference.
7. Lv13 Tapir groups are ALL Lv4.2 (power arithmetic 9.797/unit exact).

KERNEL FORM STATUS: the pure multiplicative power law
k N^e A^pa L^pl/(D^qd H^qh) is REJECTED - with pa=1 fixed by fact 1,
no exponents reconcile the T1/T2/T7 tier ladder with the mixed-class
kill splits (T7 overpredicted ~50%, lancer split underpredicted).
Subtractive/floor forms (max(A - qD, cA)-style) are the leading
candidates - they also EXPLAIN attack linearity (a floor proportional
to A keeps damage linear in A even when A < D). Structure sweep in
wos_sim/farm_fit.py (families: power, sub_floor, sub_floor_LD,
saturate, two_stage).

## 6k. Far Seer set 4 - tier rungs, single-class, beast ladder (2026-07-03)

Data: wos_sim/data/farseer_set4.json. All deterministic, all power
identities exact (own power loss = injured x tier power identifies the
attacking tier: 12=T3, 18=T4, 26=T5, 40=T6, 56=T7).

TIER LADDER (N=1000 infantry vs Lv12 Musk Ox):
  T1 11 / T2 26 / T3 51 / T4 87 / T5 125 / T7 252.
SINGLE-CLASS (N=1000 T6 vs Lv12): Lancers 185, Marksmen 202
  (202/185 = 1.092 ~ the marksman-vs-infantry +10% counter).
BEAST LADDER (T7x1000): Lv10 VICTORY (wipe 1,070; OWN 563/1000
  incapacitated - first uncensored own-casualty point) / Lv12 252 /
  Lv13 177 / Lv15 83 (x13 power = Lv5.0 units exact).
Lv10 Musk Ox = SIX groups (65+255 / 75+300 / 75+300 @ Lv3.2).
SEO-YOON IS A MARKSMAN HERO - her card injected +140.1/+148.1/+5.4/+5.4
  into Marlinman's Marksman panel rows (third documented card injection).
  Rallying Beat L5 tooltip: +25% (ladder 5/10/15/20/25 complete).
MARLINMAN DISCRIMINATOR: inconclusive as run - his +850% panel wipes
  the Lv13 Tapir even with 2,000 T1 troops (6 casualties); kills fully
  censored. FIX: defeat configs (200-300 T1/T7 inf vs Lv20-25 field
  beast, no-hero vs Seo-yoon pair; T1/T7 have no procs so runs stay
  deterministic on his account too).

## 6l. Set 5 - skill pool VERDICT + turn clocks (2026-07-03 evening)

Data: wos_sim/data/farseer_set5.json.

STAT SKILLS ARE MULTIPLICATIVE (question closed): Marlinman (+849.8%
  attack panel), 300 T7 infantry vs Lv23 Giant Elk: no hero 830 kills,
  Seo-yoon (+25% attack, marksman card inert for infantry) 1,038 kills
  = x1.2506. Additive-with-panel predicted x1.026 - DEAD. T1 pair
  (36 -> 43) consistent within integer quantization. So: every hero
  stat skill = its own multiplicative factor:
  Effective stat = Base x (1+panel) x (1+Sum buffs)/(1+Sum penalties)
                   x Prod(1 + skill_i).
  (Supersedes the old "skills join the additive pool" assumption in s.2.)
  [2026-10-01: several skills on ONE stat ADD inside one skill pile, then that pile multiplies - s.6t.]

FC PROC SKILLS ARE ACCOUNT-GATED (Martin): once an account has FC,
  Crystal Shield etc. proc for ALL troop tiers, even T1. FC accounts are
  never fully proc-free.

TURN CLOCKS WORK AND CROSS-VALIDATE: Bradley S3 (every 4 turns) and
  Renee S1 (every 2 turns, fires on odd turns from turn 1) agree:
  Tapir13 vs ~300 T7 inf: T = 31; vs ~1000: T = 57-58.
  => Duration scales ~N^0.58, NOT ~N: the beast's kills-per-turn GROW
  with our count (~N^0.42-0.49) - the DEFENDER's count enters the
  damage kernel (engagement-width behavior). Consequently the N-ladder
  exponent 1.525 decomposes as ~N^0.95-1.0 per event x ~N^0.53 duration,
  NOT N^0.525 x N^1. Earlier "per-event e=0.525" reading corrected.

T6 CLASS TRIPLE at N=1000 vs Musk12: Inf 174 / Lan 185 / Mar 202.

SINGLE-DEALER PROBE (Renee +1 lancer): 1 T6 lancer killed 14 (T=31,
  300-wall) and 54 (T=57.5, 1000-wall) - 0.45 vs 0.94 kills/turn. Same
  lancer, same beast: per-turn output doubled with the bigger own-side
  wall -> another own-side-count coupling in the kernel (side-level
  pooling?). Renee card injects Lancer rows (+111.3 Atk/Def) - third
  hero card documented.

BRADLEY MULTIPLIERS vs beast: 1000 T7 Tapir: 213/177 = 1.2034 =
  S1(x1.15) x S3-EV(~1.046). His S2 Power Shot (+15% DD to Infantry)
  apparently did NOT act against beast units - open question (class-
  targeted DD may not apply to beasts, or "Infantry" scoping differs).

## 6m. Set 6 - lethality linear, D*H survival, composition check (2026-07-03 night)

Data: wos_sim/data/farseer_set6.json. All vs Lv13 Tapir. Far Seer panel
CHANGED (Lethality +10% -> +20% all classes) = accidental lethality A/B.

- LETHALITY LINEAR: eff leth x1.0909 -> kills x1.0997 (3 probes).
- ENEMY-LETH DEBUFF (Lloyd EV -6%) -> our survival +5.2%: incoming
  damage ~linear in attacker lethality. Lloyd S1 "enemy Lethality -4%"
  + S2 "every 3 turns ... all enemy lethality -6% for 1 turn" (verbatim
  tooltips, L1). Lloyd offensively inert for pure-inf armies.
- T2 WALL DURATIONS: 300 -> ~9.5-10 turns, 1000 -> ~17.5 turns.
  T7/T2 survival ratio 3.26 ~ own DxH ratio 3.43 -> DEFENSE and HEALTH
  enter survival ~linearly as a PRODUCT.
- DUAL CLOCKS in one battle agree (Lloyd every-3, Bradley every-4).
- GRAND COMPOSITION CHECK: Lloyd+Bradley 1000 T7 = 246 observed =
  177 x 1.10 (leth) x 1.2034 (Bradley) x 1.052 (duration ext) = 246.4.
  The multiplicative layer stack is right end-to-end.
- Bradley baseline check closed: no-hero 300 T7 = 32 (new panel) ->
  29.1 old-panel = 35/1.2034 EXACT.
- THE remaining kernel puzzle: A and L each LINEAR at the margin, but
  across tiers per-turn output ~ (A*L)^0.44 - a large tier-linked
  suppressor (same family as the solo-vs-mixed dealer factor ~10 and
  the N_def^~0.45 coupling) is still unidentified.

## 6n. Set 7 - tier durations, prediction test, emerging kernel shape

Data: wos_sim/data/farseer_set7.json (2026-07-03 22:10-22:12).
- PREDICTION PASSED: T7-1000 vs Musk = 72-75 turns (predicted 75-84).
- Multiplier stack validated x4 more (Bradley 1.2034 x leth 1.0997
  reproduces set-4 no-hero kills exactly: 51/87/125/252-family).
- DURATION LAWS: T ~ N^0.515 (locked across N=100..1000, two beasts);
  T ~ (own DxH)^0.8-1.0 across tiers (T3..T7: 33.5/41.5/49.5/73.5).
- EMERGING KERNEL SHAPE: total battle kills ~ c x A_eff x L_eff x f(N),
  c ~ 4.2-5.3 across T2-T7 vs same wall - duration nearly cancels out
  of TOTAL output while marginal elasticities of A and L stay exactly
  1.0. Candidate mechanisms: retaliation-paced exchange or side-level
  damage pooling. NOT closed: the protected single-lancer runs (never
  struck, output scales with battle length AND wall size) contradict
  pure retaliation. The sim structure-hunt now has: A,L,DD linear;
  DxH-product survival; T~N^0.515; T~(DxH)^0.85; total ~ A*L; solo-vs-
  mixed factor; N_def^0.485. One mechanism must generate ALL of these.
- The +10% lethality was the state-wide Supreme President buff (24h,
  expires 2026-07-04 ~19:00): panels self-document it, comparability
  unaffected; it appears in the TEMP-BUFF pool fold (like items/pets).

## 6o. Set 8 - debuffs, stacking, second blind prediction (2026-07-03 late)

Data: wos_sim/data/farseer_set8.json.
- BLIND PREDICTION #2 PASSED: Ling Xue (-4% enemy attack at her L1) ->
  predicted 14 Bradley procs / 244 kills; observed 14 / 242.
- Enemy-ATTACK debuff multiplies the enemy's attack stat (duration-
  verified); enemy-DEFENSE debuff divides the wall's defense in our
  output (Estrella check exact). Both ~linear.
- SAME-STAT STACKING: two -5% defense debuffs (Estrella+Ligeia) stack
  ~fully (x1.047 obs vs x1.053-1.056 predicted); additive-pool vs
  multiplicative indistinguishable below 5% magnitudes. The community
  "diminishing returns" lore = the divisor algebra (each added point
  divides against a bigger denominator), not a stacking penalty.
- New cards: Elif (INFANTRY, +457.3 Atk/Def - huge), Estrella (lancer,
  +404.1), Ligeia (marksman, +200.1), Ling Xue (lancer, +17.7).
- Ligeia S1 "Nerf Poison" = enemy DEFENSE -5% per tooltip (not
  lethality as commonly believed). Trust tooltips.
- CORRECTION (Martin, 2026-07-04): DD skills (e.g. Jessie S1) apply to
  the ENTIRE rally side, same as all captain/joiner skill activations -
  never just the owner's march. DD vs DT distinction is only: DD = own
  side's output pool; DT = target's received-damage pool; the pools
  multiply with each other.
- First T7-1000 VICTORY vs Tapir (3 heroes incl. Elif) - flagship
  engine regression battle (compounding + wipe dynamics).

## 6p. PvP casualty kernel from 3 controlled ladders (2026-07-04, CONFIRMED)

Data: wos_sim/data/pvp_ladder_v9.json (symmetric), _v9b.json (fixed-attacker),
_v9c.json (mirror). 8 unique (N_att,N_def) count-pairs, all attacker-VICTORY
with the defender FULLY WIPED, attacker MARKS untouched (all attacker casualties
= infantry). Attacker T10 inf + T6 marks (Bradley only) vs defender T7 inf + T6
marks, both 50/50. No procs => deterministic (3 identical 6Kv6K confirmed).

PROC-UNLOCK PRINCIPLE (Martin, 2026-07-04): a proc exists ONLY if the skill is
actually on the troop/hero panel - NEVER assume one from the troop class. Procs
are gated by their real unlock tier: Ambusher (lancer 20% bypass) = T7+; Crystal
Lance (double-dmg) = Fire-Crystal/T11+. A T6 lancer has NEITHER, so a T6-lancer
army is DETERMINISTIC. (A mixed 40/20/40 rung with T6 lancers, 7500 vs 6000,
gave inf_incap 485 - deterministic, ~-4% vs a same-size 50/50 army: the
total-count kernel is roughly composition-robust.) Engine gates:
mechanics.AMBUSHER_MIN_TIER=7, CRYSTAL_LANCE_MIN_TIER=11.

The three ladders (varying both counts / fixing attacker / fixing defender)
jointly IDENTIFY what 8 uncontrolled whale reports could not. A design-panel
workflow (4 kernel families, adversarial leave-one-rung-out CV) + independent
refit converged on ONE 2-parameter homogeneous law (module wos_sim/pvp_kernel.py):

    survivors_total = (N_att^E - K * N_def^E)^(1/E) ,  att_inf_incap = N_att - survivors
    E = 1.4291  (homogeneity = own_exp - enemy_exp + 1)
    K = 0.1308  (the T10-vs-T7 strength ratio kD/kA)

Equivalent per-turn kill-rate kernel: R_side = k * N_own * N_enemy^(ed-1),
ed = 3-E = 1.5709. Each side's kill rate is LINEAR in its OWN live count and
carries a target-abundance exponent (ed-1)=0.571 on the ENEMY count. This gives
the observed casualty law att_inf_incap ~ N_att^-0.465 * N_def^1.451:
  * bigger ATTACKER -> FEWER own casualties (wider wall + faster wipe);
  * bigger DEFENDER -> SUPER-linear (^1.45) more attacker casualties (lives
    longer AND fires with more shooters -> compounding). NOTE ed>1: this is
    target-abundance, NOT a <1 frontage cap - do not import beast ed=0.483.

VALIDATION: train log-RMSE 0.0286 (max 5.6%), LORO-CV 0.0400 (beats the plain
OLS baseline CV 0.0434); params rock-stable across folds. Independently
re-derived from scratch -> identical E,K. Weakest corner: very attacker-heavy
(16k vs 6k) +5.6% high (shared by every model - a data-coverage gap).

REGIME BOUNDS (do NOT extrapolate): 50/50 comp only; T10-vs-T7 only (K bakes in
that tier gap); attacker-wins-full-wipe only (kernel flags attacker-loss when the
inf wall would breach); no proc/RNG (deterministic mean, ~10-15% real variance).

NOT UNIFIED WITH THE WHALE-REPORT ENGINE. The r6/r8 anchors are ~1.6M troops;
transplanting ed=0.571 at that scale (with the small-battle `rate`) blows the
damage up and mutual-wipes turn 1 - a scale mismatch across a 100-1000x count
gap. So pvp_engine keeps its own r6/r8 calibration (enemy_ab defaults OFF); the
ladder kernel is a validated STANDALONE predictor for the farm/garrison-rally
regime. Cross-regime unification needs controlled ladders at other scales/tiers.

## 6q. Hero GENERATION affects STATS only, never skills (2026-07-05, CONFIRMED)

Source: workbook 'Hero Stats' x 'Hero Profile' tabs + the 'Current Stats - Self'
aggregation formula. Module wos_sim/hero_stats.py.

- A LEAD hero's four stat values depend ONLY on its GENERATION (not the hero or
  class). Exact per-gen table (x100 = %; Attack==Defense, Lethality==Health):
  g17 (23.0184, 5.75; wiki hero page, PROVISIONAL pending a captured Gen-17
  stat panel, 2026-12-09)
  g16 (21.317, 5.325; wiki hero page, PROVISIONAL pending a captured Gen-16
  stat panel, 2026-09-28) g15 (19.6156, 4.9; wiki-sourced, later confirmed by
  a panel capture) g14 (17.9143, 4.475) g13 (16.2129, 4.05) g12 (14.5116,
  3.625) g11 (12.8102, 3.23) g10 (11.1088, 2.775) g9 (9.4075, 2.32) g8
  (7.8062, 1.93) g7 (6.5052, 1.605) g6 (5.4043, 1.335) g5 (4.4435, 1.11) g4
  (3.7029, 0.925) g3 (2.9023, 0.7) g2 (2.4019, 0.6) g1 (2.0016, 0.5). Verified
  EXACT for gen 2-14 vs every workbook hero; gen 15-17 have no workbook row
  (supplemental wiki values -- wos_sim/hero_stats.py GEN_STAT / loader.py
  _SUPPLEMENTAL_HEROES); gen 1 is a mixed SR/legacy bucket (joiner-only, never
  leads).
- AGGREGATION (workbook formula, per class per stat):
  Scouted = (Base + HeroesEffect + Gear*Fudge) * (1 + Buff) + Buff,
  where HeroesEffect = the lead hero's gen value. So the hero enters ADDITIVELY
  in the same units as the panel, INSIDE the buff multiplier -> net panel
  contribution = gen_value * (1 + buff[stat]).
- CROSS-CHECK (controlled report, 20 min apart, only lancer lead swapped):
  Mia g3 -> Fred g9 moved lancer Attack by (9.4075-2.9023)*1.15 = +748% (attack
  buff 0.15) and lancer Defense by *1.0 = +650% (defense buff 0). The
  attack-vs-defense gap IS the per-stat buff factor - model reproduces it.
- GENERATION NEVER SCALES SKILLS. Skill effect amounts come from the skill book
  verbatim (assemble.py); a gen-14 hero's skill == a gen-1 hero's skill. Only the
  STAT contribution grows with generation. (Verified: no gen multiplier on any
  skill amount in the code.)
- USE (predictor, Martin's method): for a PRE-ASSUMED symmetric matchup (front-end
  supplied identical stats both sides), hero_stats.relayer_panel strips the
  highest-gen hero (assumed baked into all classes) and re-applies each class's
  ACTUAL lead-hero generation. When the two sides have DIFFERENT real scouted
  stats, use them as-is (no relayering). assemble.py (report replay) is unchanged
  - the scouted panel there already includes the heroes.

## 6r. Duration calibration - rate 320 -> 168 (2026-07-05, CONFIRMED)

The general PvP engine's clock ran ~2x too fast: `rate=320` was fit to r6/r8
CASUALTIES, which are ~rate-invariant (winner stays A, defender fully wiped,
attacker losses move <8% across a 4x rate change), so the fit barely constrained
`rate` and the TURN COUNT fell out unconstrained (r006=17t, r008=22t).

Ground truth (Martin, from the Bradley Skill-3 "Tactical Assistance" counter,
cadence ~4 rounds/proc): r006 counter 8 -> ~32-35 rounds; r008 counter 10 ->
~40-43. Fit `rate=168` -> engine now gives r006=33t, r008=42t, winner still A
both. Casualties/winner unchanged (rate-invariant on these pre-T12 anchors), so
this ONLY corrects the clock. DEFAULT_PVP_PARAMS rate=168; regression check #4
now guards the turn count (r006 30-36, r008 38-45).

WHY IT MATTERED BEYOND COSMETICS: T12 skills fire in FIXED 5-turn windows. At the
too-fast 15-round clock those 5 turns were ~1/3 of the battle vs ~1/7 of a real
~35-round fight - OVER-weighting T12 ~2x and DISTORTING the winner (with T12 off
the winner is rate-stable at every rate; with T12 on it flips at low rate). The
duration fix therefore also corrects T12-battle outcomes. Example: the
60/30/10 1.5M scenario went from ~15 rounds to ~26.5 at rate 168.

CAVEAT: this calibrates DURATION (and thereby T12 weighting) on the r6/r8
anchors. The general path's absolute OUTCOME magnitude for near-even T12 matchups
is still uncalibrated (engine_meta calibrated=False) - trust direction, not the
exact win%. (Also removed a fragile simulate_pvp winner!='D' guard from
_kernel_box - it was rate-dependent and redundant vs the stat-range checks.)

## 6s. Three stat panels — one deterministic mapping (2026-08-05, CONFIRMED)

Bonus Overview vs scout "Stat Bonuses" vs battle-report "Stat Bonuses" are the
SAME account state through different inclusion sets + the §2 multiplicative
special fold with §6h divisor penalties. Confirmed zero-fudge on 2026-08-05
same-state captures (worst residual 0.054 pct-points over 24 predicted cells):

  std(c,s)   = BO_troops(s) + BO_class(c,s) + U(s)
  Scout+1    = (1+std)(1+S_scout)
  Battle+1   = (1+std)(1+S_battle)/(1+P_enemy)

- S_scout = always-on specials (pet self-buffs +10%; defender-widget rows +15%
  Atk/HP). S_battle adds territory rows (+10% Atk/Def). "Defending Own City +5%"
  rows are LISTED in the special panel but provably NOT folded into the shown
  rows (open item).
- Enemy pet/expert penalty rows enter the opponent's displayed rows as DIVISORS
  (re-confirms the §6h back-calc form).
- U = per-class lead-hero block: generation injection (§6o) + that hero's
  hero-gear block. Expert war buffs (Romulus/Gareth-3) sit inside Bonus
  Overview's global "Troops' X" rows, NOT in U (pinned by an Atk=Def/Leth=HP
  symmetry discriminator). Bonus Overview excludes heroes and all special rows.
- Naive additive panel arithmetic misses by 100-360 pct-points — the fold is
  multiplicative; this was the "three different numbers" illusion.

Full derivation, raw data tables, verification, and the OCR conversion recipes
(battle-report → scout-net engine input): docs/STAT_PANELS_FORMULA.md.
Expert skill tables + worked totals: docs/EXPERTS_RULES.md.

ADDENDUM 2026-08-06: independently CONFIRMED on a second account ([LnS]MaTiX —
Gen-13 trio, non-maxed experts, NO pets: law holds with zero adjustments, worst
residual 0.064 pp; experts-inside-Bonus-Overview upgraded inferred→MEASURED via
the two-account symmetry discriminator; own-city +5 exclusion re-confirmed
independently). Details: docs/STAT_PANELS_FORMULA.md §9.

## 6t. Health ladder - three piles: standard, special (widget + item), hero skills (2026-10-01, CONFIRMED)

Data: `wos_sim/data/experiments/Health_Eleanora_Patrick_2026-10-01` (H01-H09 the ladder; H10-H11 the
2026-10-02 follow-up below; all Type-1). Script: `py -m wos_sim.formula_research.health_pools_20261001`.
Test plan: `wos_sim/formula_research/EXPERIMENT_SKILL_POOLS.md` (Test A; its section 9 holds the results).
Setup: attacker MatiSparks 1 x FC2 T10 Infantry + Gatot 3/2/2 (panel identical in all nine); defender MatiLife
1 x T9 Infantry + Eleonora 4/4/4 (Scorching Sun L4 = Health +20%), Patrick in the Lancer slot in H04/H06/H08 (Super
Nutrients L1 = +5%) and H09 (L2 = +10%). Clock = Gatot S2 count: 605 / 719 / 788 / 820 / 879 / 916 / 956 / 995 / 1035.

MEASURED LAW (one fitted constant, all nine counts within 0.7 turns):

    effective Health = Base x (1 + standard pile) x (1 + widget + items) x (1 + SUM of hero Health skills)
    turns = 207.83 x (1 + standard) x (1 + widget + item) x (1 + Eleonora + Patrick)

- STANDARD pile (additive): research, gear, charms, hero card, and the EXCLUSIVE GEAR'S OWN STAT. Upgrading
  Eleonora's exclusive gear added exactly +32.0 points to Infantry Health AND Infantry Lethality, twice (H02, H05);
  Lancer / Marksman rows did not move. 1 + standard = 2.426 -> 2.746 -> 3.066.
- SPECIAL pile: the widget (+5% Health, all three classes) and the buff item (+10%, then +20%) ADD to each other:
  1.05 / 1.15 / 1.25. Panel-exact on all three classes (215.7 displayed; 1.05 x 1.10 would show 217.1).
- SKILL pile: two different heroes' Health skills ADD to each other: 1.20 (Eleonora alone), 1.25 (+ Patrick L1),
  1.30 (+ Patrick L2). Patrick's +5% moved the clock x1.0406 / x1.0421 / x1.0408 (predicted 1.25/1.20 = 1.0417), his
  +10% x1.0826 (predicted 1.0833). "Each skill its own multiplier" (x1.05, x1.10) misses by 7 to 17 turns.
- FOLLOW-UP 2026-10-02 - Patrick with NO Eleonora in the march (H10, H11; same attacker, MatiLife's T9 Infantry,
  the +20% Health item on, no widget row because her gear is not deployed). Gatot S2 count 117 (H11, no hero)
  -> 128 (H10, Patrick S1 level 2 = +10%) = x1.094. A count is a whole number of turns, so the true ratio lies
  between 127/117 = 1.0855 and 128/116 = 1.1034. The three-pile law predicts exactly x1.10 (Patrick alone in the
  skill pile, 128.7 turns): INSIDE. Patrick inside the widget + item pile would be (1.20 + 0.10)/1.20 =
  x1.0833 (126.8 turns): OUTSIDE. Level 1 (+5%) would be x1.05 (122.9 turns): OUTSIDE. This is the one
  prediction the ladder had left weakest (Patrick's step was measured only beside Eleonora's skill); it now
  holds alone. Without Eleonora the Infantry rows lose her hero card (Attack and Defense -772.5 points) and her
  exclusive gear (Lethality and Health -32.0 points against H01): the standard pile is 2.106, one more
  32.0-point step below the ladder's three values. Patrick as a captain moves NO row of the panel (Health
  215.7 / 134.1 / 174.9 identical in H03 and H04; only his card's Lancer Attack / Defense +89.0) while moving the
  clock: the skills are not in the panel.
- The three piles MULTIPLY. Rejected on the same data: skills inside the special pile (worst miss 18.6 turns; Patrick
  alone inside it 2.5 turns, and the pile he adds into measures 1 + 0.21 +/- 0.02 = Eleonora's 0.20, not the
  widget + item 0.15 or 0.25); skills inside the standard pile (36.3 turns).
- Supersedes, for several skills on ONE stat, the `Prod(1 + skill_i)` of s.6l: same-stat skills add inside one
  pile; the pile is still its own factor on the panel, as s.6l measured for a single skill.
- Consequences: a widget never dilutes a hero skill of the same stat (different piles); it is diluted only by items
  and pets of that stat (same pile). MEASURED between two CAPTAINS' Health skills. PRESUMED for a joiner (not
  measured): a joiner's stat skill would be diluted by a captain's skill on the same stat - beside a +25% Health
  captain skill, a +25% Health joiner worth x1.20, a +25% skill on a stat no captain skill touches worth x1.25.
- NOT measured here: Attack / Defense / Lethality skills (same panel algebra, presumed alike), damage dealt and
  damage taken skills across heroes, copies of one skill, and cuts of an enemy stat
  (`wos_sim/formula_research/EXPERIMENT_SKILL_POOLS.md`, tests B to E).
- ENGINE STATUS (2026-10-02, `PATCH_NOTES.md`): IMPLEMENTED through the gate - the engine's STAT MULTIPLIER now follows
  the law; the engine does NOT yet replay the lab battles. `pvp_turn_engine._Mods` keeps the hero SKILL pile (the sum
  of every captain's and joiner's positive Friend stat row, copies included) and the SPECIAL pile (widget rows of a
  raw profile) apart from the old accumulator, and `_stat_multiplier` applies the skill pile at FACE VALUE; at the
  recorded skill levels it returns the law's effective-Health factor, which fits the eleven clocks. A final panel no
longer hides a captain's stat skill (hero skills are in no panel, which is why). [SUPERSEDED 2026-10-02, later: enemy
  stat cuts / self-penalties are now ONE divisor and troop-skill rows their own face-value factor, with no `mod_gamma`
  and no floor, see the DECIDED paragraph below and s.2; the sentence this replaces kept their old product / additive
  arithmetic AND the `mod_gamma` compression.] A captain's own penalty (Seigel S2) now applies on a final panel
  (the suppression used to drop it). Only Health is measured; the rest of the pile is adopted (above). The
  displayed-win% fold counts the same pile and the captains.
  NOT mirrored yet: replaying H01-H11 through construct.build -> skill_defs_from_matchup -> simulate_turns gives
  9-96 turns against 117-1035 observed, and the defender wins H04-H09 (strict xfail
  `test_the_engine_replays_h01_to_h11`). Needs: (a) skill levels (SideProfile / SkillDef carry none; catalog rows are
  level 5); (b) Gatot S2, the clock instrument, is a shield coded as Infantry Defense +30% (no absorb mechanic);
  (c) Patrick S2 is missing from the catalog; (d) the single-troop clock is about 9-13x too fast and the Type-1
  router declines these battles.
  UPDATE 2026-10-02 (later, `PATCH_NOTES.md`): the deterministic Type-1 ROUTER (law layer, not the army engine) now
  carries `SideProfile.hero_levels`, the Eleonora / Patrick / Ahmose kits and one measured cell. Through `api.predict`
  it DECIDES H10 and H11 (winner and turns within 1); for H01-H09 (within 2 turns) and AV01-AV03 (within 1) it gives the
  target's death clock inside an abstain note and calls no winner (s.6u). The ARMY engine is unchanged: it still
  ignores levels and still does not replay these battles (items (a)-(d) above stand for it); on an abstain the facade
  shows the army engine's forecast.
  DECIDED 2026-10-02 (owner, Martin: "never apply fudge factors ever, use deterministic algorithms"; PATCH_NOTES.md):
  (1) the face-value pile is correct for EVERY hero stat row, the proxy rows included (Gatot S2 and Elif S3 shields coded
  as +30% Defense, Lloyd S2 Attack +150%, Sonya S2 +100%, Rufus S2 / Cara S2 damage bonuses coded as Attack; a Gatot
  captain on a final panel x1.00 -> x1.60 Infantry Defense stands); (2) the remaining squeeze on stat cuts was a fudge
  and is gone: cuts add inside one divisor, so the BUFF / CUT ASYMMETRY is gone (+25% buff x1.25, -25% cut x0.80,
  reciprocals); (3) the damage-taken stacking is the pooled divisor (s.6u). IMPLEMENTED in the army engine and the
  display fold. Still open: Test E (a buff against a cut) is the lab test that decides the cut form for HERO stat cuts.
  Gate: G12 7 -> 8 of 13 at the gate's n = 25 (RAW_05 reads right there but is a sampling outcome, not locked),
  regression ALL GREEN (the A1-A4 ranking line is now a PASS).
  Gate of the 2026-10-02 no-fudge change (later): G12 9 of 13 (RAW_04, RAW_05 read right), regression ALL GREEN,
  `stage6_validate` byte-identical; the stat-only stage alone failed the A1-A4 ranking line (A4 to the defender at
  30 turns). RAW_03 now displays 0.000 directional where it was a 0.250 coin flip (PATCH_NOTES.md).

## 6u. Lab-battle law extension: the divide rule, Ahmose's trigger, the linear count rule, the T10 cell (2026-10-02)

Data: `wos_sim/data/experiments/Ahmose_ViperFormation_2026-10-02` (AV01-AV03, Type-1), the Health ladder (s.6t), and the
hero-less 1-vs-N rows of the corpus, and the Wu Ming ladder of 2026-09-11 (`wos_sim/data/experiments/Wu Ming Experiments`).
Scripts: `py -m wos_sim.formula_research.ahmose_viper_20261002`, `...health_pools_20261001`,
`...dt_pooled_divisor_wuming_20261002`, `...stage6_lab_kits` (derives the cell). Replay:
`wos_sim/predictor/tests/test_lab_law.py` (every claim of a replay goes through `api.predict`).

- **A damage-taken cut x passes 1/(1+x) - MEASURED up to x = 0.40** (the ARMY engine uses it since 2026-10-02). Ahmose Viper Formation level 1 / 2 / 3 (Infantry
  cut 10 / 25 / 40 %, 2 turns in 5) against 4 x T1 Infantry: 264 / 277 / 287 turns. ONE pool of 254.00-254.43
  undefended turns reproduces all three counts under the divide rule; the literal (1 - x) form has no common pool
  (the three levels need 252.6-253.6, 248.5-249.5 and 240.4-241.4: a gap of 11.2 turns) - REJECTED. Eleonora S2 L4 (-8 %,
  always on) is consistent with the same form (H01-H09). Levels 4 and 5 (-55 %, -70 %) were not fought: PRESUMED.
- **Ahmose's counter is floor((turns + 1) / 5), so the first trigger is on turn 4 - MEASURED** (53 / 55 / 57 here; 134 at
  673 turns and 141 at 705 in the 2026-09-29 ladder; the engine's turn-engine cadence of 5 is not changed here). The
  cut lasts 2 turns. Which two (the trigger turn and the next, or the two after) is PRESUMED: the counts cannot tell
  (identical pool intervals); it moves a prediction by at most 1 turn. Eleonora S3 (-20 % for 2 turns every 5 Infantry
  attacks): counter floor(turns / 5) - MEASURED (H01-H09).
- **Cuts active on the SAME turn add inside ONE divisor, 1/(1 + SUM x) - SUPPORTED by two independent ladders, but the
  reading was CHOSEN after seeing H01-H10.** (1) Eleonora's pair (8 % always + 20 % on 2 turns in 5): with G_w taken from
  H11 (the one battle with no cut) the pooled reading puts H01-H10 within 0 to +2 turns, one divisor per cut +3 to +6,
  the literal form up to +28. (2) The Wu Ming ladder of 2026-09-11 (captain + joiner Wu Ming at -10 / -15 %, five rungs,
  PERMANENT cuts only; `py -m wos_sim.formula_research.dt_pooled_divisor_wuming_20261002`, which re-reads that folder
  and does not edit the 09-11 script): observed multiples of the kill clock 1.143 / 1.085 / 1.123 / 1.044 / 1.036;
  pooled 1/(1 + SUM x) worst error 0.7 %, one divisor per cut 2.4 %, the product of 1/(1 - x) 4.8 %. So the 09-11 verdict
  (PROD(1 - x) accepted under a +-5 % rule, with every rung 2.8-4.5 % below that curve) is superseded: the "mild
  compression" it hinted at is the divider. A timed cut overlapping a permanent one is measured by Eleonora's pair alone.
- **DECIDED 2026-10-02 (owner) and IMPLEMENTED - the army engine's damage-taken stacking.** `pvp_turn_engine`
  `TURN_PARAMS["modifier_stacking"] = "multiplicative"` implemented the product of (1 - x_i) (the 2026-09-16 change on
  the Wu Ming rungs). The Ahmose ladder, Eleonora's pair and the Wu Ming recheck all point at the pooled divisor, and the
  owner ruled "never apply fudge factors ever, use deterministic algorithms": cuts active on the same turn on one
  (side, class, channel) now add inside one divisor 1/(1 + sum x) (two 20% cuts 0.64 -> 0.714; Ahmose level 5 0.30 ->
  0.588). Cuts to the enemy's damage dealt use the same divisor in their own channel (ADOPTED, unmeasured); increases
  (damage dealt +x, "target takes +x more") keep the product (unmeasured, Test C); a row of -100% or more (Reina S2's
  dodge) is a negation of the hit, not a cut. Gate G12 and the checklist were run: PATCH_NOTES.md 2026-10-02 (latest).
- **N units of one target that is not Gatot-led take N x t_unit - MEASURED** on the five hero-less corpus rows with
  several targets (FarSeer 1v18 beasts at T1 / T2 / T6 as ceil of the linear sum: obs / linear 0.999-1.001; A04 458 vs
  458.0; N01 281 vs 280.9) and, with the Ahmose cut applied, AV01-AV03 (pool 4 x 63.676 = 254.70, +0.1 to +0.3 % over the
  fitted interval). The sequential-tanking factors (0.423 / 0.692 / 0.731 x t_solo) were measured against GATOT-led
  defenders (the N-Infantry ladder 78 / 90 / 144 / 198 / 252) and predict 0.62-0.68 of the observed turns on the
  hero-less rows: they are the Gatot-led regime, not a general count law. The law applies the linear rule only through
  `predict_battle(count_law="linear_unless_gatot")` (the router); the validators keep the old behaviour byte for byte.
  The largest measured N is 18.
- **G_w for a T10 FC2 Infantry dealer (Gatot 3/2/2) against ONE ordinary T9 Infantry = 16.658, band [16.587, 16.730],
  MEASURED for that configuration only** (`stage6_tables.PAIR_CELLS`, status `measured_pair`; NOT a row of `G_W`, so T8 /
  T9 dealers and every other pairing keep the T6-anchored extrapolation, which gives 20.69 for T10 and overshoots all
  eleven H battles by ~25 %). Derivation: for each H battle the observed count n fixes G_w in (S(n-1)/u, S(n)/u] (u = the
  law's undefended turns per unit G_w, S = cumulative pass); the JOINT band over all eleven under the pooled-divisor
  reading is EMPTY by 0.0024 (H03 needs > 16.6411, H10 needs <= 16.6387 - inside the panels' 0.1-pp print rounding),
  so the cell is taken from H11's band (no skill on either side) at its midpoint, the convention of the T7 cell
  (14.285 = the midpoint of [14.097, 14.473]). Tier, FC2 and the G_w x G_l factorisation are NOT separable: these are the
  only battles in the repo with a T8+ dealer, and all pair T10 FC2 with T9. Whether the dealer's Gatot levels matter is
  PRESUMED not to (the cell is gated on 3/2/2 anyway).
- **Winners.** Of the 14 battles the router DECIDES two (H10, H11: one unit per side, reverse clock 9.4x / 10.4x the
  winner's, every offense level of the loser recorded or no hero) and gives the TARGET's death clock in an abstain note
  for the other twelve: H01-H09 (within 2 turns) and AV01-AV03 (within 1). Where an Infantry dealer with a hero faces a
  Gatot-shielded unit (H01-H09) the law's naive clocks name the defender (281 -> 223 turns against 605-1035 observed):
  the Gatot S2 shield is worth at least 2.2x (H01) to 4.6x (H09) and grows with the defender's Lethality (MEASURED bound,
  not a model); no shield model exists (the Gatot shield ladder, `EXPERIMENT_GATOT_SHIELD.md`, is not fought).
  Where the LOSING side has several units (AV01-AV03, N01, FarSeer 1v18) the winner call would rest on its reverse clock
  - sqrt(N) pooling, measured on winners only, LINEAR in the Gatot-shield regime (`stage6_tables`), under which the AV
  margins fall to 1.15 / 1.10 / 1.06x and N01 / FarSeer flip - and, in AV, on Ahmose S2 / S3 levels that are not
  recorded (up to x4.0 offense at the catalog maximum): the attacker's wins there are right because of the Gatot shield,
  which the law does not model. The router abstains (`loser_clock_unsupported`, `count_dealer_clock_unvalidated`,
  `winner_offense_not_in_clock`, `loser_offense_unrecorded`, `loser_offense_could_close_gap`) with both clocks in the note;
  it does not use the `coin_flip` tier, whose p = 0.5 and "near-even clock gap <= 10 %" wording would assert a closeness
  the law did not compute. The lab heroes' OFFENSE skills are not in the law; they shorten their own side's clock, which is
  the REVERSE clock when the hero loses and the ANSWERED turn count when it wins. A winner is therefore not validated when
  the winning side carries a lab hero, and a losing hero's call is validated only if its offense levels are recorded and
  the law's clock margin exceeds the largest multiplier those skills could give at them (Patrick S2 x(1 + 0.05 L),
  Eleonora S3 <= x(1 + 0.05 L), Ahmose x(1 + 0.20 L2)(1 + 0.12 L3)(1 + 0.05 L3); ladders from the hero catalog rows): a
  validity guard, not a model, that never changes a clock. H10: Patrick S2 level 1 = x1.05 against 9.4.
- **What the router accepts** (`type1_router.py`): the measured pairing above; a non-Gatot-led Infantry side of 2-18 units
  facing ONE enemy unit, for its death clock only (no winner is validated for it); Eleonora, Patrick, Ahmose at levels a
  recorded battle exercised (Eleonora 4/4/4, Patrick S1 1 or 2, Ahmose S1 1 / 2 / 3) with `hero_levels` recorded;
  Infantry deployments only. Everything else - T8 / T9 dealers, other T10 pairings, FC3+, other levels, joiners, copies,
  a lab hero beside Gatot / Vulcanus / Seo-yoon - is declined and runs as before. On an abstain the facade shows the
  ARMY engine's forecast (H01-H09: a flagged coin flip, p(win) 0.50-0.72, 65-96 turns against 605-1035 observed; AV01-AV03:
  0.75, 12 turns against 264-287; n = 200, seed 0). The browser does not send `hero_levels`, so the lab domain is
  reachable only through the API.

## 6v. Attack vs Lethality: the customer-support texts against the lab (2026-10-07)

Martin's support transcripts (screenshots, 2026-10-07; agents EN119 / EN127 / EN171 / EN198), recorded verbatim in
substance because the H2 hypothesis in the "Battle formula hypotheses" block above came from the same source:
- EN119: Attack damage "is adjusted by the target's Defense ... the higher the enemy's Defense, the lower the actual
  Attack damage"; Lethality is "pure, unmodified damage that directly reduces the enemy unit's Health ... completely
  ignores the enemy's Defense stats, damage reduction buffs, or any defensive modifiers ... usually rare and often
  attached to specific skills, items, or special effects".
- EN127: Sergey's "Defender's Edge" damage-taken reduction "applies to Lethality damages ... all damage types -
  including Lethality damages - are covered". (Contradicts EN119's "ignores damage reduction buffs".)
- EN171: "Lethality refers to the FINAL damage received by the enemy. The damage dealt ... is the value BEFORE the
  calculation of defense attributes; the damage received ... is the final damage value after the calculation of
  defense attributes."
- EN198: "The numerical value of lethality is not affected by attack power or defense power"; "Attack and lethality
  are independent; ... in a single turn you may receive damage effects from both".

**What the lab measured (all before these texts arrived; nothing re-fitted):**
1. Lethality multiplies NORMAL attack damage, not only skill damage: Set 6 (6m), beast battles with no damage skill,
   effective Lethality x1.0909 -> kills x1.0997; Lloyd's -6 % enemy-Lethality cut -> our survival +5.2 %. The beast's
   normal hits scale with its Lethality.
2. Attack and Lethality each have exponent +1 on the kill clock, and Defense and Health each -1: the four Gatot
   isolation ladders (36 Type-1 rows within 0.4 turn; Lethality band [0.954, 1.106]; STAGE8R_DESIGN L1). Under the
   two-channel reading (Attack damage reduced by Defense PLUS Lethality damage that ignores it) the Attack and
   Lethality elasticities would have to add up to about 1, not be 1 each, and the Defense exponent would be weaker
   than -1 by the Lethality share. Both are rejected by the ladders.
3. Defense cuts divide ALL of a side's output (6o: Estrella's -5 % Defense cut exact; Estrella + Ligeia stack as one
   divisor); damage-taken cuts divide ALL incoming damage (6u, Ahmose ladder). That matches EN127 and EN171 and
   contradicts EN119's "ignores ... damage reduction buffs".
4. EN171's wording IS the product law: damage received = (Attack against Defense) x Lethality, divided by Health. That
   is turns = K D_t H_t / (A_d L_d) x G_w G_l (6u). Nothing in the measured law has Lethality as a separate channel.

**Why this matters for the "widget direction vs skill stat" question (JOINER_WIDGET_REDTEAM_2026-10-07.md):** under the
two-channel reading a Lethality widget (+15 %) would amplify a Lethality skill's gain (0.25 x 1.15) and not an Attack
skill's, so widget direction and skill stat would interact; under the product law the widget multiplies both equally,
so it is irrelevant to the choice of stat. The product law is MEASURED for normal attacks (items 1-3).

**OPEN (not measured): hero DAMAGE PACKETS (bursts, procs with Kills rows).** Whether a packet scales with Lethality only
and ignores Defense, as EN119's "attached to specific skills" suggests, or with the law's A L / (D H) as the engine
assumes (lab test T4, STAGE8R_DESIGN section 6), is undecided. Bound on the stake: skill-attributed kills are ~7 %
(T12_04) to ~16-20 % (T12_05) of casualties in the real reports, so any Attack-vs-Lethality asymmetry is worth at
most that share of a buff. Decisive cheap test **T4c**: the 7c pair (one Gatot-clock instrument, Seo-yoon L3 Attack
vs Blanchette L3 Lethality, equal %) fought WITH a Kills-row hero on the dealer side (Gordon S2 / S3 on the Mueller
account, already in the corpus: exp4c, ENIF1b), reading the clock AND the skill Kills row under each buff, then once
more against a Defense-buffed target. Product law: clock and Kills row move by the same factor under either buff.
Two-channel for skills: the Kills row moves only under the Lethality buff and is untouched by the target's Defense.
Until T4c: for burst-heavy captains (Aisling S2 / S3, Ursar S3, Viveca S2) break a tie between the two offense piles
toward Lethality; the widget still does not enter that choice (it is a different pile, 6t).

**RESULT (fought the same evening, 2026-10-07): the Lethality / Attack / damage joiner ladder,
`wos_sim/data/experiments/Lethality_Attack_Joiners_2026-10-07/` (12 Type-1 reports, OCR by Codex, corpus rows L01-L12).**
Setup: attacker 2,000 T1 Infantry + Gatot 1/1; defender 4 T7 Infantry + 100 FC1 T6 Marksmen + three one-troop
reinforcements, Gatot 3/3/3 + Aisling 1/1/3 (S3 Forest Fury L3 = Marksman attacks +24 % extra damage every 3 turns, a
Kills row). Clock = Gatot S2 count. Only the defender's joiner Skill 1 (level 1, +5 % per copy) changes: Lethality
(Hervor, Hank), Attack (Seo-yoon), damage dealt (Jasser); R11 / R12 raise the Lethality panel (gear x1.172 on the
Marksmen; +10 % buff = x1.10 on every displayed Lethality).
- **Twins are byte-identical:** +5 % Lethality / Attack / damage all give 21 turns and 57 S3 kills; +10 % all give 21
  and 53; +15 % Lethality and damage both give 20 and 56. A 5 % buff on any of the three stats is the same multiplier
  on every hit, the burst included. That is the product law's signature, and it holds for Aisling's burst: under the
  two-channel reading the Attack rungs would lag their Lethality twins by 2-6 burst kills (engine arithmetic).
- **Lethality on the burst, model-free:** rows whose last turn is not a burst turn (R04, R10, R11) give a Lethality
  exponent on S3 kills per firing of 1.08-1.10, interval [0.98, 1.19]; the clock exponent is 1.0-1.2. The +5 % / +10 %
  rungs carry no information on the burst (their seventh firing lands on the dying turn: 57 / 53 against 56).
- **R07 (3 x Seo-yoon: 18 turns, 50 kills)** is +25 % Attack, not +15 %: the owner confirmed on 2026-10-08 that
  nanomart's Seo-yoon is Skill 1 LEVEL 3 (+15 %). With that, ONE continuous wipe time T0 in (22.0, 22.05] turns
  reproduces all twelve clocks as ceil(T0 / m) with m = the product multiplier (1.05, 1.10, 1.15, 1.25, 1.172,
  1.483), and R07's five full firings give 10.0 burst kills each = 8.00 x 1.25: the burst scales with ATTACK with
  exponent 1.00, against 1.08-1.10 for Lethality (R04, R11) and 1.10 for damage dealt (R10). Under the two-channel
  reading R07's burst total could not exceed 6 x 8.0 = 48; it is 50 with the sixth firing on the dying turn.
  Partial last firings (R02 6.6, R03 0.2, R07 ~0, R12 ~4.5 kills) follow from where the wipe falls inside the final
  turn, within +-3 kills. The burst's absolute size (8.0 per full firing) is 24 % of a normal Marksman event to
  within ~15 %, so Aisling S2's +30 % (kill dash) is not inside the S3 row.
- **Engine (lab_engine, R4):** abstains on all 12 (`gatot_shield_mechanism_unknown`); its shield-free clock runs 0-2
  turns short; its burst is 6.94 kills per firing against 8.00 observed; it treats Aisling S2 as its own kill packet
  although the report shows a kill dash for S2 (hypothesis: S2 is a +30 % boost on its turn that also lifts that
  turn's S3 burst). A single shield value of any of three readings (fraction absorbed 0.072-0.080; flat budget 8.0-8.3
  troops per turn; per-troop 0.0074-0.0076) reproduces all eleven clocks: DIAGNOSTIC ONLY, nothing is fitted, and this
  ladder cannot tell per-troop from pooled shields (design T3).
- **Verdict (MEASURED 2026-10-07/08):** for normal hits AND for Aisling's burst, Attack, Lethality and damage dealt
  enter as one multiplier each with exponent 1 (Attack 1.00, Lethality 1.08-1.10, damage 1.10, all within +-10 %);
  the two-channel reading (Lethality as a separate true-damage channel that drives skills) is REJECTED by the
  identical twins and by R07. Still untested on a Kills row: whether the TARGET's Defense divides the burst as it
  divides normal hits (vary the attacker's Infantry Defense and read the S3 row), and packets whose text is not
  a percentage of the dealer's own attack (T4). The widget's stat therefore does not interact with the
  joiner's stat (section 6t piles); add the stat the captains left empty. T4c is answered for this burst type; a hero
  whose packet is NOT a percentage of its own class's attack (a flat "damage equal to X" skill) would still need its
  own row.

**Gwen rung (2026-10-08, `wos_sim/data/experiments/Gwen_TargetDT_2026-10-08/`, G01 / G02, corpus rows 298-299).** Same
instrument in the gear state (Marksman Lethality 307.0 %). G01 (no joiners) reproduces L11 exactly: 19 turns, 6 / 6
Aisling firings, 57 S3 kills. G02 adds ONE joiner, Gwen Skill 1 level 2 ("target damage taken +10 %"), who brought a
single Infantry while the captain held every Marksman: 18 turns, 6 / 6 firings, 52 S3 kills.
- MEASURED: Gwen's row is PERMANENT and covers the WHOLE struck stack (the clock moved by the full 10 %: 18.77 / 1.10 =
  17.06 -> 18; a one-unit effect would have left 19), and a joiner's skill covers the whole side whatever troop the joiner
  brings. With a single enemy stack, "whole stack" and "all enemies" cannot be told apart; for rally purposes the row is a
  side-wide multiplier on everything that hits the enemy front.
- SUGGESTED (one battle, about 1.6 sigma): the bonus reaches Aisling's burst: five full firings x 9.5 x 1.10 = 52.3 (+ ~0.5
  from the sixth firing on the dying turn) against 47.5 (+ 0.5) if it did not; observed 52. Confirmation rung: gear state +
  Gwen L2 + one Hervor L1 -> 17 turns, five full firings, none on the dying turn: 55 kills if the burst is reached, 50 if not.
  Fight Reina and Jessie in the same state for the three-way comparison (Jessie moves clock and burst; Reina the clock and,
  if normal-only, not the burst).
- Not visible: the joiner's T6 Infantry (the troop comparison shows the same 4 x Lv 7 + 100 x Lv 6 FC1 roster as G01):
  owner to confirm whether it replaced one of the one-troop reinforcements.
- **G03 (12:43:52, Gwen L2 + Hervor L1): 17 turns, 5 / 5 firings, 54 S3 kills.** Predicted 17 turns (18.77 / 1.155 =
  16.25) and, with every firing on a full stack, 54.9 kills if Gwen reaches the burst against 49.9 if not: MEASURED, the
  bonus multiplies the burst (two independent battles, each ~4 kills above the alternative, each within 1 of the
  prediction). Engine replay (lab_engine, shield-free): burst per full firing G02 / G01 = 1.100 and G03 / G01 = 1.155
  exactly, clock ratios 0.909 / 0.866 = the law; the catalog row (Foe all three classes, damage taken +25 % at L5,
  permanent, product) is RECONCILED and its scope flag is cleared. The absolute level stays off (engine clock 1-2 turns
  short, burst 14 % low): the Gatot shield and the G_w(MM) extrapolation, not the rule. Still unknown and < 0.5 % here:
  whether her factor is its own pile (product) or adds into the damage-dealt pile.

**G04 / G05 (2026-10-08 12:51 / 12:56, same gear state; corpus rows 301-302).**
- G04, two Reina copies (S1 level 1 = +10 % and level 2 = +15 % normal-attack damage): 16 turns, 5 / 5 firings, 47 S3
  kills. Copies ADD (+25 %: 18.77 / 1.24 = 15.1 -> 16; multiplying, x1.265, would give 15) and Reina's bonus does NOT
  reach the burst (5 x 9.5 = 47.5 against 59 if it did): MEASURED. "Normal-attack damage" is exactly that.
- G05, Jessie L1 + Jasser L1 (+5 % damage dealt each) + Gwen L2: 16 turns, 5 / 5 firings, 57 S3 kills. Jessie and Jasser
  add in the damage-dealt pile beside Aisling S1 (+4 %), Gwen multiplies on top: x1.206 -> 15.6 -> 16 turns and 57.3
  kills (MEASURED: all three reach the burst). Gwen's own factor vs the same pile (x1.192, 56.6 kills) is NOT separated
  (0.7 of a kill): ADOPTED, < 1 % either way.
- The participants screens show the three reinforcements as T6 Infantry (badge VI), which settles the G02 question; the
  troop comparison groups them under the captain's "Lv 7.0" icon (the replay uses the displayed composition: a 3-troop
  T6 / T7 difference, negligible).
- Engine replay (lab_engine): Reina copies add (1.04 + 0.10 + 0.15) in the normal pile only, burst x1.000, clock x1.24;
  G05 burst x1.2058 (Gwen own factor), clock x1.21: the arithmetic already matched; only provenance labels changed
  (Reina normal-only MEASURED; Gwen permanent / whole-stack / bursts MEASURED, own-factor ADOPTED). Absolute levels stay
  1-2 turns short and ~15 % low on the burst in all five battles (the Gatot shield, T3).
- Rule for flags: Reina (+30 %) beats Jessie (+25 %) only while skill-credited damage is under one sixth of the side's
  output; Jessie / Jasser and Gwen reach every burst; Gwen sits in a pile no captain fills.

**The 1033-turn instrument (2026-10-09, `wos_sim/data/experiments/Gwen_Joiners_2026-10-09/`, G01-G08, Codex OCR,
analysis `joiners_0909_fit.py` in the folder).** Attacker Colonel Mueller 5,000 T1 Infantry + Gatot 2/2/2; defender
Mr Garvey, Gatot 5/5/5 + Aisling 1/1/4 (S3 +32 % every 3 turns), 3 T1 Infantry (FC8 / FC6 / FC5: Crystal Shield, so the
files declare Type 2, but the defender takes no damage, so the clock and the burst are deterministic) + 10 T5 Marksmen
that make every kill. Clock = Gatot S2 count: 1,033 turns at baseline, so one turn is 0.1 %. Joiners (level in the
heading): G02 Gwen 4 (+20 % target damage taken) 850 turns; G03 Gwen 4 + Jasser 5 (+25 % damage dealt) 671; G04 Jasser 5
813; G05 Jasser 5 + Sonya 5 ("Increases Damage by 20 %") 659 with FOUR defender Infantry (flagged); G06 Sonya 5 +
Hendrik 4 (-20 % enemy Defense) 717; G07 Wayne 3 (extra attack every 4 turns dealing 60 %) 903; G08 Wayne 3 + Jasser 5
712. Aisling S3 kills per firing (the burst stick): x1.198 / x1.498 / x1.239 / x1.487 / x1.370 / x0.988 / x1.240.
- **Gwen and Jasser are DIFFERENT piles (product).** G03 = G02 x G04 on the clock (1.5395 observed; product 1.538-1.544
  under either clock model; one pile 1.484, off by 3.6 %) and on the burst (1.498 observed; product 1.49-1.50; one pile
  1.433). MEASURED. A level-5 Gwen beside a level-5 Jessie is worth the full x1.25, not x1.20.
- **Jasser +25 % reads x1.24 on the burst** (G04 1.239, G08 1.240; x1.2404 = adding beside Aisling S1's +4 %, x1.25 if
  not): captain and joiner "damage dealt" rows add in one pile, as ADOPTED. The clock reads x1.27, see the next point.
- **Every damage multiplier over-delivers on the clock by ~1.5 % at x1.2** (Gwen x1.215 for +20 %, Jasser x1.271 for +25 %),
  an exponent of 1.07-1.09 - the same excess the Lethality instrument showed (burst exponents 1.08-1.10) and July's beast
  ladder (x1.0909 -> x1.0997). A flat absorb of ~8 % of the baseline damage per turn (the attacker's Gatot shield) fits
  both instruments with one number, but so does an exponent, and the beast ladder had no Gatot: STRUCTURAL, OPEN. One
  Gatot-free rung (the same garrison against 5,000 T1 Infantry with no Gatot) decides. Ratios between flags are
  unaffected; absolute predictions carry the 1.5 %.
- **Sonya "Increases Damage by 20 %" is NOT a whole-event multiplier.** Burst x1.14 beside Hendrik (1.370 / 1.20) and the
  clock x1.17: neither "all damage" (x1.20 / x1.20) nor "normal only" (x1.00 on the burst). Consistent with her 20 %
  ADDING into Aisling's own extra-damage percentages (S2 +30 / S3 +32 / S1 +4): burst (1.34 + 0.20) / 1.34 = x1.149,
  clock x1.42-1.44 beside Hendrik against 1.441 observed. SUPPORTED on one battle; G05 (with Jasser, four Infantry) runs
  5 % faster than any reading and is flagged. A Sonya-alone and a Hendrik-alone rung would separate the two.
- **Hendrik -20 % enemy Defense:** x1.20 (divisor) to x1.22 (signed beside the attacker's Gatot +12 % Defense), not
  separable from Sonya here.
- **Wayne level 3, "extra attack every 4 turns dealing 60 %":** a separate multiplicative factor x1.13-1.14 on the clock
  (0.6 of a normal event every 4 turns = +15 % before the shield; predicted 1.134-1.162), bursts untouched (x0.988), and
  it multiplies with Jasser (G08 1.451 against 1.436-1.471 predicted). MEASURED as a separate factor; the exact size
  sits between "extra attack carries the bursts" and "does not".
- Rule for flags: Gwen multiplies on top of every damage-dealt pile; Jasser / Jessie add with the captain's damage-dealt
  rows; Sonya adds with the captain's extra-damage rows (weaker beside a burst captain like Aisling, full x1.20 beside a
  captain with none); Wayne is its own x1.13-1.15; Reina is normal-only.

**The second 1,027-turn batch (2026-10-09 evening, `wos_sim/data/experiments/More_Joiner_Tests_2026-10-09/`, M01-M11,
Codex OCR, Type-2 records; analysis `more_joiners_fit.py` in the folder).** Same instrument (defender Gatot 5/5/5 +
Aisling 1/1/4, 10 T5 Marksmen make every kill; attacker 5,000 T1 Infantry + Gatot 2/2/2), within-batch baseline M04
1,027 turns / 342 firings / 206 S3 kills. Clock ratio / burst-per-firing ratio to M04:
- M02 Hendrik L4 (-20 % enemy Defense) alone: 1.2154 / 1.1994. The divisor reading x1.20 on everything, the same clock
  pattern as Gwen's +20 % (1.2153); the signed reading (x1.2174) would read 1.234. MEASURED.
- M11 two Rufus L5 (+25 % Attack each): 1.5420 / 1.4957; M10 Wayne L4 + Rufus: 1.5103 / 1.2415. Attack copies ADD to
  +50 % and Attack multiplies the burst fully (exponent 1), as the Lethality ladder said. MEASURED.
- M09 Wayne L4 ("extra attack every 4 turns dealing 80 %"): 1.1928 / 0.9950. The burst is untouched; the implied extra
  damage per turn is 0.216 of a normal event: 0.8 / 4 = 0.200 as a plain extra normal attack, 0.220 if the extra attack
  also carries Aisling S2's +30 % kill-dash extra on the burst turns it lands on (every third). L3 (G07) gave 0.161
  against 0.150 / 0.165 the same way. MEASURED: the extra attack carries the kill-dash extras, never fires S3 again.
- M08 two Wayne L4: 1.3372 / 1.0052: the second copy adds 0.75 of the first (additive would be 2.0, a shared status 1.0).
  MEASURED, mechanism open (test: three copies).
- M06 Gwen L4 + Mia L3 (50 % chance per attack, target takes +30 %): 1.4630 / 1.4190 = 1.20 x 1.18: Gwen and Mia
  MULTIPLY (the same-pile reading would read 1.35). M07 Wayne L4 + Mia L3: 1.4756 / 1.1807: Mia's own factor is x1.18 on
  the burst in both battles and ~x1.19 on the clock, ABOVE the face expectation 1 + 0.5 x 0.30 = 1.15 (candidates: the
  three defender Infantry also attack and can curse; or the curse persists; open). M07's clock is 2-3 % above "Wayne x
  Mia independent": the extra attack probably re-rolls Mia's curse. SUPPORTED.
- M01 Sonya L4 (+16 % "Damage") alone: 1.1488 / 1.1532. The burst equals the damage-dealt-pile reading beside Aisling S1
  ((1.04 + 0.16) / 1.04 = 1.1538) and rejects the extra-damage-pile reading (1.123); the clock sits 1.5 % under the
  damage-dealt prediction. G06 (Sonya L5 beside Hendrik) read the other way (burst 1.142 against 1.192 for the
  damage-dealt reading). The two Sonya battles disagree at the 3 % level: OPEN. The engine keeps her in the extra-damage
  pile for now; a Sonya L5 alone at 13 troops decides.
- M03 Dominic L5 (+20 % damage dealt) with a FOURTH defender Infantry (A A Ron sent two): 1.2359 / 1.1807. The burst
  matches the damage-dealt pile beside Aisling S1 (1.192, within 1 %), i.e. Dominic = Jessie / Jasser as his wording
  says; the clock is 2.4 % above that reading, the size of the extra troop's effect in G05. Whether a 14th troop lifts
  the clock only (shield share) or the burst too (rule C's side-total term) is OPEN: G05's burst wants it, M03's does
  not. Test: a 14-troop baseline with no flags.
- **M05, the attacker without Gatot** (panel Infantry Defense 491.7 -> 189.7 %, Golden Guard +12 % and Royal Legion
  -10 % enemy Attack gone, no shield): clock x2.7169, burst x2.4903. The burst equals the panel arithmetic:
  (1 + 4.917) / (1 + 1.897) x 1.12 x 1.10 = 2.516 (Defense exponent -1, Golden Guard in the skill pile, Royal Legion a
  divisor on the defender's Attack). The clock exceeds the burst by x1.091: the flat-shield model predicts the shield's
  removal adds x1.077, an exponent reading (clock = burst^1.09) x1.086. Both fit: the structural 1.5 % over-delivery is
  either the attacker's Gatot shield or a true exponent; a FLAG on the Gatot-free attacker (M05 state + Gwen L4 or
  two Rufus) separates them (shield: clock = burst exactly; exponent: clock = burst^1.09).
- Aisling's own rows: S1 (+4 % damage dealt) sits in the joiners' damage-dealt pile (Jasser 1.2404, Dominic 1.19);
  S2 (+30 % kill dash) lifts S3's credit x1.30 and rides Wayne's extra attack; every damage-dealt, Attack and
  damage-taken flag multiplies her bursts; Wayne, Reina do not.

**Test E settled: an enemy stat cut DIVIDES, whatever sits in the target's own pile (2026-10-10 11:46 / 11:48, the pair
E02 / E03 in `wos_sim/data/experiments/TestE_Hendrik_2026-10-10/`; E01 11:32 = E03 with A A Ron holding two Infantry).**
Same Mr Garvey instrument, attacker Colonel Mueller WITHOUT Gatot (the M05 state: Infantry Defense +189.7 %, no hero
Defense row, no shield); defender Gatot 5/5/5 + Aisling 1/1/4, 10 T5 Marksmen + 3 FC T1 Infantry (FC8 own, FC6 A A Ron,
FC5 Timothee), fought after a chief-gear / charm upgrade (Marksman Lethality 525.4 -> 578.6, Health 442.4 -> 495.6), so
with its OWN baseline. E02 no joiner: 249 turns, Aisling S3 83 firings, 236 kills. E03 Hendrik L4 (-20 % enemy Defense):
207 turns, 69 firings, 236 kills. Hendrik = x1.2029 on the clock and x1.2029 on the burst per firing.
- The DIVIDE rule for enemy stat cuts is MEASURED on two Defense-pile states of the target: x1.2029 with no hero Defense
  row (E03) and x1.1994 beside Golden Guard +12 % (M02, burst). The signed form (the cut subtracted inside the target's
  hero pile, 1 + b - x) predicts 1.25 and 1.217: REJECTED; the whole-panel form predicts 1.07: rejected. The joiner
  model's "second reading" (docs/joiner_redteam_2026-10-07) is retired; the Vulcanus True Strike reading "additive with
  Golden Guard" (2026-10-01, shield-amplified, 5 % residual) is superseded by these two shield-free rungs.
- Shield vs exponent SETTLED: with no shield on the dying side the clock ratio equals the burst ratio exactly (1.2029 =
  1.2029). The ~1.5 % clock over-delivery of every earlier rung at x1.2 (Gwen 1.215, Hendrik 1.215, Jasser 1.271 for
  +25) was the attacker's Gatot shield, a flat per-turn absorb (T9d closed: flat shield); M05's clock / burst 1.091 is the
  shield's share. Ratios between flags are unaffected; absolute clock predictions behind a shield need the absorb.
- The S3 Kills row reads 236 in all three battles (13.5 % of the 1,750 kills): a uniform multiplier leaves the credited
  share unchanged, as the credit rule says.
- The fourth row under the Gatot card (101 / 78 / 85 triggers, about 40 % of the turns) is the Infantry troop skill
  Crystal Shield II of the defender's FC Infantry (37.5 % chance of offsetting 36 damage), exactly as the 9 October
  records carry it (M01-M11: 0.35-0.40 of the turns); not a Gatot skill, not new (an earlier reading of these screens
  called it new: corrected 2026-10-10). It cancels in the pair. E01 (11:32) is E03 with A A Ron holding TWO FC6 Infantry
  and TaMouThee absent (FC8 + 2 x FC6 against FC8 + FC6 + FC5), same 207 / 69 / 236. The new baseline is x1.52 faster
  than M05 while the 12-row panel explains x1.085 (Marksman Lethality; Infantry Defense +1.0 and Lancer Defense +2.5
  points also moved): the "Notes on Special Bonuses" popup was not captured; OPEN, requested.

**Sonya decider fought (2026-10-10 12:24 / 12:25 / 12:27, same setup as E02 / E03, screens: overview + Skill Details only;
not yet ingested).** Against E02 (249 turns, 83 firings, 236 kills): A A Ron's Sonya L5 alone 222 / 74 / 228 = clock x1.122,
burst x1.084; A A Ron's Sonya L5 + TaMouThee's Hendrik L4 185 / 61 / 227 = x1.346 / x1.309, i.e. x1.119 / x1.088 after
Hendrik's measured 1.2029 (the product holds); TaMouThee's Sonya L4 alone 226 / 75 / 232 = x1.102 / x1.088.
- NONE of the three readings fits: reading A (Jessie's pile) predicts 1.154 / 1.192, reading B (Aisling's extra-damage
  pile) 1.123 / 1.154, an own factor 1.16 / 1.20. Sonya delivers 10-12 % on the clock and 8-9 % on the burst for 16-20
  nominal points, with almost no level dependence (L4 1.102 vs L5 1.122 on the clock; bursts equal within noise), and
  the clock exceeds the burst by 1-3 % although the attacker carries no shield (so the normal hits gain more than the
  credited burst).
- On 9 October, before Mr Garvey's chief-gear / charm upgrade, the same two heroes read 1.19 (L5, clock, G06) and 1.15
  (L4, M01): Sonya's delivered value FELL with the city upgrade while every hero row stayed the same. A flag that loses
  value when the captain's city gains bonuses is a flag that ADDS into a pile the city fills: if her points simply add,
  the clock implies a pile already holding +57-64 % today (the 12-row panel cannot hold it: Marksman Attack is unchanged
  and Lethality moved 53 points on a +525 base). HYPOTHESIS, not fitted: "increasing Damage" = the special-bonus damage
  pile of the "Notes on Special Bonuses" popup, which the city upgrade enlarged (the same unexplained x1.40 sits in the
  E02-vs-M05 baseline shift beyond the Lethality change). OPEN. Decider: the specials popup (both days if any 9 October
  screenshot exists) and a Jasser L5 control on the same setup (unchanged 1.2404 -> Sonya's pile is not Jessie's; a drop
  to ~1.13 -> the specials fold into the hero damage-dealt pile too), plus a Gwen L4 control (own factor, 1.20 expected).
- RESOLVED THE SAME DAY (owner's specials popup: "No Special Stats Bonuses"; Jasser L5 and Gwen L4 confirmed on their
  skill screens). One sub-pile size per day explains all four Sonya CLOCKS to 0.3 %: Sonya adds her points into a pile
  that held +7.5 % on 9 October (G06 L5: 0.075; M01 L4: 0.075, two batches, two heroes) and +0.57-0.68 today (mean
  0.63), i.e. the pile GREW BY 0.53-0.56 = the Marksman Lethality panel change +53.2 points of the charm upgrade. The
  same two sizes predict the E02-vs-M05 baseline speed-up: (1 + 0.60) / (1 + 0.074) = 1.49 against 1.518 observed,
  where the 12-row panel (one additive pile) predicts only 1.085. Reading: the Stat Bonuses panel is a plain SUM of
  sources, but the battle composes the charm Lethality as its own multiplicative sub-pile (as the three-pile law does
  for widgets and items), the big standard pile stays at +518-519 % on both days, and Sonya's "increasing Damage" adds
  into that charm sub-pile: her value is diluted by the captain's charms (full 1.20 beside a captain with none, 1.12
  beside Mr Garvey today). SUPPORTED (four clocks + the baseline shift; owner statement that the upgrade was chief
  gear + charms and Marksman Attack unchanged, so the +53 points are the charms). Bursts: Sonya's credited burst runs
  3 % under her clock today (1.084-1.088) and the S3 share rose from 10.8 % (M05) to 13.5 % (E02) with the charm
  change: a sub-pile change does not move the Kills row like a uniform multiplier; OPEN for the credit rule.
  Controls to confirm the pile identity, same setup, own baseline: Jasser L5 alone (1.2404 if the hero damage-dealt
  pile is untouched by charms), a Lethality flag alone (Hank / Hervor / Blanchette: x1.25 at L5 if hero Lethality
  rows have their own sub-pile, (1.60 + 0.25) / 1.60 = 1.156 if they share the charm pile), Gwen L4 alone (1.20),
  Sonya L5 + the Lethality flag together (1.406 separate piles, 1.281 one pile). Engine: not yet encoded (needs a
  charm sub-pile in the panel composition and Sonya in it): ENGINE MISMATCH, builder item.

**Gwen control (2026-10-10 14:04:45, same setup, panels identical to E02 on both sides; screens: overview, stats, skills,
participants).** A A Ron's Gwen L4 alone: 207 turns / 69 firings / 236 kills -> x1.2029 on the clock and x1.2029 on the
burst, the same digits as Hendrik L4 (E03). Gwen's own factor is NOT diluted by the captain's charms: 1.20 for 20 points
on the 9th (1.198 burst, G02) and today. MEASURED.
- The owner's objection to "Sonya is diluted by charms" (charms only ever grow; a skill should grow with the city):
  the lab's wording is about additive stacking, not about the skill shrinking. Sonya's 20 points are fixed; the pile
  they are added to grew from 0.075 to 0.60, so the extra multiplier she adds ON TOP fell from 1.186 to 1.122 while the
  side's total damage rose. That is how every flag that shares a pile behaves (Hank beside another Lethality flag is
  worth 1.20, not 1.25). Forward prediction for any captain: Sonya = (1 + charm pile + 0.20) / (1 + charm pile).
- What is established without Sonya: the +53.2 Marksman Lethality points of the charm upgrade sit in a SMALL separate
  multiplier (the garrison sped up x1.518; one additive panel pile predicts x1.085; a sub-pile 0.075 -> 0.60 predicts
  x1.49). OPEN and now the most important question for the joiner table: whether hero LETHALITY rows share that
  sub-pile (then Hank / Hervor / Blanchette are diluted on a charmed captain: (1.60 + 0.25) / 1.60 = 1.156 on Mr
  Garvey today, not 1.25) or have their own pile (1.25). The Lethality ladder (L01-L12) was fought on the Alpaca lab
  account, which may carry no charms, so it cannot answer. Attack is already answered for Mr Garvey: two Rufus L5 gave
  x1.4957 on the burst (M11, 9 October), undiluted by his chief gear. Decider: one Lethality flag alone on the E02
  setup (any level, level stated), and the owner's charm screen (Marksman Lethality from charms, today and if known
  on the 9th: the sub-pile says about 60 % and 7.5 %).

**Correction and two more rungs (2026-10-10 afternoon, owner screens).** (1) The upgrade between the 9th and the 10th was
PETS, not charms (owner; the chief-gear / charm screens of 00:16 on the 9th and of today are identical). Pet Stat Bonuses
today: Marksman Lethality +110.82 %, Marksman Health +105.58 %, Infantry Lethality / Health +108.87 / +104.47, Lancer
+108.49 / +109.02, Troops' Attack / Defense +230.22 each. Bonus Overview (city): Marksman Lethality 443.57 %, Attack
337.50 %, Health 382.08 %, Defense 271.75 %; the battle panel (578.6) exceeds the city overview by 135 points (hero block
and the rest). Everything written above as "charm sub-pile" reads "a pile fed by the pet Lethality upgrade". It is NOT the
whole pet Lethality bonus: Sonya's pile is 0.075 on the 9th and ~0.60 today against pet Lethality 0.576 and 1.108 on those
days (a constant 0.50-0.51 of the pet bonus sits elsewhere, in the big pile); if the whole pet bonus were her pile she would
read 1.127 on the 9th (observed 1.186). Which component of the pet bonus she shares is OPEN. [2026-10-17: that the pile is
fed by the pets at all is REOPENED -- the 10 -> 17 October step of the same +53 points moved the standard battle exactly
as the panel predicts; see "The gap tests of 2026-10-17".]
(2) Blanchette L5 added beside A A Ron's Gwen L4 (14:25:48, panels identical to E02; TaMouThee's Blanchette): 166 turns /
55 firings / 238 kills -> x1.500 on the clock, x1.522 on the burst; Gwen's measured 1.2029 divided out: Blanchette =
x1.247 on the clock, x1.265 on the burst, against 1.25 for an own hero Lethality pile and 1.156 if hero Lethality rows
shared Sonya's pile. MEASURED: hero Lethality rows have their own pile and are NOT diluted by the captain's pets
(Mr Garvey's pet Marksman Lethality is +110 %); Gwen x Blanchette is the product (1.504 predicted, 1.500 observed). The
joiner table's stat flags stand. Sonya is therefore not a Lethality skill either.
(3) Joiner verdict: Sonya is strictly inferior to Gwen (1.20 at L4 on any captain, both days) and to Jessie / Jasser
(1.24 beside Aisling) and to a Lethality flag (1.25): at best 1.20 beside a captain whose pet component is empty, 1.19 on
Mr Garvey on the 9th, 1.12 today.

**Sonya as CAPTAIN with her widget (2026-10-10 14:42:14, attacker's mail; same setup as the Gwen + Blanchette rung with
Sonya L5 added as Mr Garvey's Lancer captain, no Lancers; screens: overview, Bonus Source, stats, specials popup, skills,
participants).** 141 turns / 47 firings / 227 kills -> x1.766 on the clock vs E02, x1.177 vs the Gwen + Blanchette rung
(burst x1.699 / x1.116). Four piles, four different behaviours, one product: Gwen L4 1.2029 (own factor) x Blanchette L5
1.25 (hero Lethality pile) x Sonya S1 1.125 (the pet-fed pile, the same 1.125 she gave as a JOINER today) x her garrison
widget "Defender Troops' Lethality +5 %" 1.05 = 1.776 against 1.766 observed (0.6 %). MEASURED:
- A captain's Skill 1 lands in the same pile as the same skill brought by a joiner (Sonya 1.125 both ways); her S2 / S3
  (Lancer-based) show 0 triggers with no Lancers.
- The widget is side-wide, role-gated (garrison widget active while defending) and a FACTOR on the whole stat: the
  panel lists it under "Notes on Special Bonuses" (Defender Troops' Lethality +5.00 %) and every Lethality row is
  (1 + row) x 1.05: Infantry 417.5 -> 443.3, Marksman 578.6 -> 612.6, Lancer (1 + 4.425 + 0.440) x 1.05 = 515.8. It
  delivered x1.05 on the clock and diluted nothing (Sonya's own S1 unchanged beside it): "widgets never dilute skills"
  holds for Lethality as it did for Health.
- Lethality exponent 1 on the clock once more (5 % special -> 5 % damage).
- Sonya's hero block in the Lancer slot (Lv 80, S8 badge): Attack = Defense +576.4 %, Lethality = Health +44.0 %
  (hero_stats data point for an S8 hero; the three-panel law reproduces all 12 rows).
- Open as before: Sonya's credited burst lags her clock (1.116 against 1.177 here, 1.084 against 1.122 alone); which
  component of the pet bonus her pile is (the pet upgraded on the 10th and its own Marksman Lethality contribution,
  ~60 % if it is the pile, would identify it).

**The gap tests of 2026-10-17 (sheet `wos_sim/formula_research/EXPERIMENT_GAP_TESTS_2026-10-12.md` version 3; data
`wos_sim/data/experiments/Lab tests for the eight open gaps/`, 22 reports B00002-B00026, Codex OCR, validator PASS;
owner confirmations and the lab-engine update the same day, below; round 2: the same sheet, version 10).**
Standard battle S0 (11:55): 231 turns, Aisling 77 firings, 237 kills.
- **Gatot shield (gap 3) CLOSED for its form:** Müller WITH Gatot 2/2/2: 607 turns (flat absorb predicted 601-606, share
  628); plus Hendrik L4: 502 (predicted 500 from the absorb fitted on 607); 2,500 instead of 5,000: 304 (predicted 303.5
  = half). Bursts per firing 1.238 / 1.486 / 1.238 = S0 / 2.487, x1.200, same. MEASURED: the shield blocks a fixed amount
  ONCE PER TURN for the whole Infantry class (not per troop): about 0.45 of a T1-Infantry kill per turn here (s = 0.103 of
  a 9-October normal turn; 5,000 / 231 / 2.487 - 5,000 / 607 = 0.47 T1 Infantry removed per turn); its growth with skill
  level and Attack is ADOPTED from the text (no second level fought). Its SIZE in the lab law's units stays OPEN: the
  text ("a shield with protection equal to Attack x 12 % for 1 turn" at level 2, 30 % at level 5) does not convert into
  them -- the law fixes only the ratio Attack x Lethality / (Defense x Health), not an absolute damage scale, and the
  conversion the engine uses for Crystal Shield's 36 damage turns 12 % of Müller's Infantry Attack (5.91) into about
  0.00003 of a troop per turn against the ten T5 Marksmen, 1/18,000 of the measured absorb (bounded probe, 2026-10-17).
  The lab engine therefore applies no absorb and keeps the abstain `gatot_shield_mechanism_unknown` (name unchanged).
- **Buff item (gap 4):** a 10 percent Lethality item multiplies every Lethality row of the panel (Infantry 417.5 -> 469.2,
  Marksman 631.9 -> 705.1 = (1 + row) x 1.10) and the bursts x1.101: a whole-stat factor like a widget, MEASURED. The
  clock (162 turns) equals test 8C's 178 / 1.10 = 161.8. **Owner confirmed 2026-10-17:** test 4 was fought with BOTH
  Wayne joiners still in Mr Garvey's encampment (A A Ron's Wayne L4 and TaMouThee's Wayne L4; the defender participant
  screen was not captured). So the item multiplies the whole stat on the turn count too, as on the stat panel and on
  Aisling's bursts. MEASURED.
- **The standard moved one pile:** Mr Garvey's Marksman Lethality 578.6 -> 631.9 (and Health +53.3) between 10 and 17
  October; the clock moved x1.078, the normal hits x1.077 and the bursts x1.082 against one-pile panel arithmetic
  x1.0785. The SAME size of step (+53.2) between 9 and 10 October gave turns x1.518, normal hits x1.472 and bursts
  x1.896 against the panel's x1.0851: beyond the panel x1.357 on the normal hits and x1.747 on the bursts, bursts over
  normal x1.287 (Aisling S3 level 4 -> 5, 32 -> 40 percent, would give x1.25; numbers from
  `wos_sim/formula_research/gap_tests_round2_predictions.py`). That jump is NOT explained by the panel, and the "pet-fed
  separate pile" reading built on it (Sonya, 10 October) is REOPENED: the lab engine keeps Sonya's pile (its code, field
  names and mechanism -- one pile base per day explains every Sonya clock) but calls p "the pile's base on that day
  (identity OPEN)", no longer a pet component; its flag now reads "pile base unknown: ...". Aisling's levels 1/1/4 have
  never been read from a skill page: owner to check (round 2 asks for her three skill pages and what changed that night).
- **Wayne copies (gap 8):** one Wayne L4 197 turns (predicted 196); two 178: the second adds 0.725 of the first (9 Oct:
  0.75). MEASURED twice; mechanism open. Bursts untouched (x1.005 / x1.013). The lab engine keeps two copies ADDITIVE
  (ASSUMED), now marked CONTRADICTED by both measurements; never fitted.
- **Mia (gap 8):** with TaMouThee's Mia 186 turns: x1.242 clock, Aisling kills per firing 3.078 -> 3.774 = x1.226.
  **Owner confirmed 2026-10-17: TaMouThee's Mia is level 3** (skill page "Bad Luck Streak Lv. 3": a 50 percent chance,
  the target takes 30 percent more damage; ladder 10/20/30/40/50). Reading: the binomial noise on the cursed share is
  0.3 x sqrt(p (1 - p) / n) (n = 62 firings for the bursts, 186 turns for the clock). Own-class coverage -- only the
  Marksmen's own roll counts for their hits, x1.15 -- is REJECTED: 4 sigma on the bursts, about 8 sigma on the clock.
  Cross-class coverage -- a class whose attack rolled the curse curses the struck class for the REST of the turn, and
  every later hit on that class that turn by any friendly class is x(1 + x); the defender's Infantry attack before its
  Marksmen, so the Marksmen are covered on 1 - 0.5^2 = 3 turns in 4, x1.225 -- fits the bursts (1.226) and the clock
  within 1.9 sigma (1.242 against 1.224, the Infantry's 1.9 percent of the normal kills at their own x1.15). SUPPORTED.
  The 9 October readings (More_Joiner_Tests M06 Gwen + Mia, M07 Wayne + Mia, both with Müller's Gatot on the attacker:
  Mia's burst factor about x1.18) fit NEITHER coverage: flagged, not fitted. Candidates: hits fully blocked by the
  attacker's Gatot shield (the defender's three Infantry made 0 kills in every 9 October battle with the attacker's Gatot)
  do not roll or do not curse. (Wayne's extra attacks would add rolls: that can only raise M07's clock, it cannot
  explain the shortfall; M06 has no Wayne.) **Lab engine (2026-10-17):** cross-class coverage is the
  default (`heroes.curse_covered`, `Options.curse_coverage`; SUPPORTED for Mia, ADOPTED by wording for Flora S1), the old
  own-class reading a branch (`curse_coverage="own_class"`); the order of the attacks inside a turn, Infantry -> Lancer ->
  Marksman, is ASSUMED (section 4 measures the ABSORPTION order, not which class attacks first; 8A supports "Infantry
  before Marksmen" only together with the coverage). Replayed over 40 seeds (shield-free, the defender dealing) the
  engine gives 8A x1.2270 on the bursts and x1.2226 on the clock (own-class branch x1.1501 / x1.1495), M07 x1.2245 and
  M06 x1.4718 on the bursts (observed 1.181 / 1.419). Round 2 (sheet version 10): 8D (Mia with one T1 Lancer added to
  the garrison: x1.2625 if the Lancer's roll also covers the Marksmen, x1.225 if not). The 9 October x1.18 is not
  tested further: a class whose every hit is blocked happens in this small lab set-up, not at army size.
- **Troops above T10 (gap 1):** the whale's single FC10 Infantry with Gatot against Müller's 5,000 (no hero), same panel:
  kills per turn T10 2.997 (stopped by the 1,500-turn cap, 4,496 out), T11 3.514, T12 4.156. T11 / T10 = 1.172 (base
  Attack x Lethality 1.1875); T12 / T11 = 1.183 (base 1.351): MEASURED, T12 gains about half of what its displayed stats
  promise. Marksmen FC7, ten as killers, no shield on the dying side: T10 x3.667 clock and x3.063 bursts over ten T5;
  T11 x4.529 and x3.574; T11 / T10 1.235 clock, 1.167 bursts (base 1.186). CONTRADICTION recorded (register section D):
  `troop_catalog.troop_base_stats` makes T12 = T11 + 3 on every stat, so T12's displayed base over-promises its damage by
  about 1.14 (1.351 / 1.183) for anything that uses it at T12, the production engine included; nothing changed. Not wired
  in the lab engine: a tier law above T10 also needs the toughness rungs (round 2: 1A battle 2, 1D redone).
- **Troop chance skills (gap 5):** Crystal Gunpowder II fired 0.25-0.29 per turn and Volley 0.075-0.105 per turn with
  five or ten Marksmen: ONE roll per Marksman attack per turn, not per troop (MEASURED, three battles). Gunpowder has its
  own Kills row: 1.02-1.05 times Aisling's third-skill kills per firing per proc. Crystal Shield II on Mr Garvey's three
  Infantry: 0.37-0.39 per turn (37.5 percent, one roll per turn). Alpaca's Infantry are FC1 (no Crystal Shield): test 5
  measured none. Every count of the battles with a turn count is binomially consistent with the catalog's chance (none
  beyond 3 sigma; the largest B00004's Crystal Shield, 70 in 153 turns, +2.1 sigma), so the lab engine's streams for
  Volley, Crystal Gunpowder and Crystal Shield (one roll per class attack event / per received attack event) are
  MEASURED (`lab_engine/troops.py` STREAMS); the chances are unchanged; the Gunpowder Kills-row ratio stays a magnitude
  note (OPEN).
- **Product law at whale panels:** the whale's Infantry without Gatot (Attack 1598.7 / Lethality 1537.5) killed 2,747 in
  1,500 turns against 4,496 with Gatot (2379.3 / 1735.8): ratio 0.611 = the panels' Attack x Lethality ratio 0.611.
  MEASURED (recorded at the lab engine's per-unit clock, `lab_engine/cells.py` `t_unit`).
- **Battle cap:** a battle stops at 1,500 turns and the defender is declared the winner with both sides alive (B00007,
  B00021). MEASURED (the lab engine's cap rule cites both).
- **What survives between hits (gap 7):** a second hit 17 seconds later met 2,253 defenders = the first hit's
  survivors: injured AND lightly injured stay out. MEASURED for an encampment.
- **Role (gap 2):** Alpaca (FC1) and Müller (ordinary) T1 Infantry, 1,000 each, no heroes: identical casualties in both
  roles (Müller keeps 164). NO role term, MEASURED. The lab engine (role-free) gets both winners and keeps 253: the engine
  favours Müller, as in July; the same direction shows in test 5 (Alpaca's troops 1.7 percent tougher per troop than
  Müller's on the same killers where the panels say 3.4 percent weaker). An account-level difference, OPEN (register
  section D; the lab engine's docstring records the role-free rule and this residual).
- **Garrison lead:** in A A Ron's encampment with Mr Garvey's 11 troops and heroes, the stats and heroes were Mr Garvey's
  (B00005, B00006): the strongest participant leads, not the owner.
- **Failed or missing:** 1D (whale Marksman against Mr Garvey's garrison) broke the safety stop (5 and 6 defender
  injured; the Gatot count stopped when the Infantry fell): unusable. 1A battle 2 (T11), test 6 and 1B-2's Marksman
  troop-skill rows were not captured. 1B-1 was fought with Gatot on the attacker (the T10 control without it is clean).

**Round 2 of the gap tests (2026-10-17 / 18; data: the same folder, B00027-B00031, Codex OCR; analysis
`wos_sim/formula_research/gap_tests_round2_analysis.py`; all Type 2, nothing fitted).**
- **T11 Marksmen are about 17 % harder to kill than T10 (1A battle 2, B00027, fought 2026-10-17 12:03, against
  B00002):** A A Ron's 5 FC7 Marksmen against Müller's 5,000 T1 Infantry with Gatot 2/2/2, both panels identical: T10
  67 turns, T11 79; Müller lost 115 and 160, so the killers' work is x1.174 (one turn of rounding +-2.8 %). Base stats
  FC7: Defense x Health x1.360, Defense + Health x1.167. MEASURED (the dying Marksmen have no protective chance skill):
  T11 gains about half of what Defense x Health promises.
- **T12 Marksmen are harder to kill than T11 by x1.08 (linear count reading) to x1.18 (square-root reading), OPEN which (1D redone, B00028 / B00029, 2026-10-18 09:31 / 09:32; round 3 below):** the whale's
  single FC10 Marksman, no hero, against Müller's 5,000 with Gatot 2/2/2, panels identical: T11 284 turns (Müller lost
  1,323), T12 374 (lost 3,279). T12 / T11 = x1.021 if Müller's losses came evenly, x1.080 if the T12 battle's losses grew
  with Starfire. Base stats FC10: Defense x Health x1.314, Defense + Health x1.146. SUPPORTED, and the reading depends on how Müller's
  output falls with his standing count: the square-root attrition reading gives x1.18 (even losses x1.15), the linear
  reading x1.08 (even x1.02); OPEN which (round 3 leans to the square root; test 13 of sheet version 12 settles it).
  The earlier "at most about 8 %" was the linear reading alone.
- **T12 Marksmen as dealers (the same two battles):** with Crystal Gunpowder's own kills taken out (73 procs / 80 kills;
  108 / 215) Müller lost 3.85 and 7.12 a turn (x1.849); if Starfire keeps stacking for all 374 turns it averages x1.569,
  which leaves x1.179 for the T12 Marksman itself -- the T12 Infantry's x1.183 of test 1C (base Attack x Lethality
  x1.222 Marksmen, x1.351 Infantry). Adding Müller's flat shield absorb back (about 0.47 a turn) gives about x1.12.
  SUPPORTED, not measured alone.
- **Starfire builds up at its stated rate in a NORMAL attack (test 6, B00030 / B00031, 2026-10-18 09:49 / 09:51):** the
  whale's 1 FC10 T12 Infantry and 1 FC10 T12 Marksman with Gatot 5/5/5 (owner), a normal attack, not a rally, against
  Müller with no hero: 5,000 in 158 turns, then 500 in 20 (the sheet planned 2,500; a 10 to 1 ladder). Per turn 31.65
  against 25.00, x1.266 (without any build-up the two are equal). Crystal Gunpowder fired 46 times in 158 turns (0.29 a
  turn, 266 kills) but 3 in 20 (0.15, 14 kills); with its kills and the T12 Infantry's own 4.16 a turn (test 1C-3) taken
  out, the Marksman's normal damage ran x1.204 in the long battle (x1.167 to x1.240 for 19.5 to 20.5 turns). Starfire
  level 3, 1.5 % every 5 turns, predicts x1.200 (with either tick convention). SUPPORTED: Starfire works outside a rally
  and stacks at its stated rate with no cap reached in 158 turns; `wos_sim/t12.py` models it this way (its clamp 24 is
  on the summed LEVEL of up to 8 members, not on the stacks).
- **Owner answers (2026-10-18):** Colonel Müller's and Alpaca's T1 Infantry both have the standard base stats Attack 1,
  Defense 4, Health 6, Lethality 1; Alpaca's FC1 badge changes nothing at T1. So the Alpaca / Müller residual (register
  row 30) is not a base-stat difference: still OPEN. Mr Garvey's only bonuses outside the stat rows are his widgets:
  Gatot's at level 1 (the special popup's "Defender Troops' Defense +5 %") and Aisling's at level 2 (not in the popup);
  no timed boost. So the 9 -> 10 October jump is NOT a timed boost: it stays with that night's permanent upgrade (pets,
  per the owner), recorded and no longer chased; the 9 October joiner readings stay tied to the 9 October state.
- **Where the joiner battles were fought (owner, 2026-10-18):** an encampment holds ONE character only. The standard
  battle and every battle with joiners (9, 10, 17 and 18 October) were fought in the RTS headquarters, the alliance
  building, led by Mr Garvey; reports and rules that say "Mr Garvey's encampment" for those battles mean the RTS
  headquarters. Single-character defences (Colonel Müller alone) are encampments. Nothing in the analysis changes.
- **The state buff of 18 October (owner):** the +10 points on every Lethality row of both sides is the president's
  24-hour Lethality buff for the whole state. The battles of 18 October (1D redone, test 6, test 8D at 14:54:35: 171
  turns, Aisling 57 firings / 235 kills) compare only with battles of the same day; test 8D's reference is a standard
  battle under the same buff (about 228 turns if the buff acts as the stat screen shows, about 210 if like a 10 % item).
- **No repeat screenshots needed:** the missing special popups of B00029 / B00031 are covered by their stat panels
  (identical to B00028 / B00030), and the null participant kills of B00027-B00029 are not used.

**Round 3 of the gap tests (2026-10-19; data B00032-B00049, `wos_sim/data/experiments/Lab tests for the eight open gaps/`, Codex OCR, 17 reports; analysis `wos_sim/formula_research/gap_tests_round3_*.py` and the table `wos_sim/tier_steps.py`; sheet version 12; all Type 2, nothing fitted).** Each analysis module reads the reports only. Two independent checkers recomputed every number; no headline number was wrong, and where a checker objected to a label the more cautious label is carried here.
- **Tiers above T10, every class, as dealers and as victims (`wos_sim/tier_steps.py`; register rows 25, 32, 33).** Every tier step above T10 is about x1.17 to x1.18 in every class, for how hard a troop hits and for how hard it is to kill, where the displayed stats promise x1.19 to x1.36. The net steps (T11 over T10, then T12 over T11) of the whale's FC10 troops, one troop at a time:
  - **Dealers** (troops removed per turn): Infantry 1.172 and 1.183, MEASURED (1C = B00007-B00009, no chance element, the dealer is never hit; displayed Attack x Lethality 1.1875 and 1.351). Marksman 1.168 and 1.169, SUPPORTED (1F = B00036-B00038, 241 / 216 / 162 turns, with Crystal Gunpowder's kills and the Infantry's share taken out; if the Infantry hits only as it does alone the steps are 1.151 and 1.128; Starfire's average x1.251 over the T12 Marksman's battle is divided out, band +-3.8 %; displayed about 1.20 and 1.222). Lancer 1.180 and 1.172, SUPPORTED (1H = B00042-B00044, 368 / 334 / 297 turns; alternative 1.143 and 1.141; displayed about 1.17 and 1.235).
  - **Victims** (turns survived, with Müller's attrition taken out): Infantry 1.180 and 1.174, SUPPORTED (1G = B00039-B00041, 122 / 144 / 169 turns; the whale's single Infantry loses nothing, so no attrition; the T12 step is 1.119 if Crystal Shield's 36-damage block swallows whole hits, OPEN; displayed 1.16 and 1.230). Marksman 1.172 and 1.182, SUPPORTED (1E = B00033 and B00035, 251 and 301 turns, Müller losing 1,004 and 1,399, with 1D-R = B00028 / B00029; FC7 1A measured 1.174; alternative on the linear count reading 1.147 and 1.080; displayed 1.300 and 1.314). Lancer 1.179 and 1.185, SUPPORTED (1I = B00045-B00047, 311 / 364 / 438 turns, Müller losing 660 / 906 / 1,296; alternative 1.163 and 1.160; displayed 1.300 and 1.314).
  - **T12 over T10:** dealers about 1.39 (Infantry, MEASURED), 1.37 (Marksman) and 1.38 (Lancer) against the catalog's 1.60, 1.47 and 1.44 (about 1.30 for both on the alternative reading); victims about 1.39 to 1.40 in all three classes against 1.709 displayed for Marksman and Lancer and 1.431 for Infantry.
  - **What the displayed T12 = T11 + 3 over-promises:** damage about x1.14 for Infantry (1.351 over 1.183), x1.05 for Marksman and Lancer; toughness about x1.11 for Marksman and Lancer at both T11 and T12, about x1.05 for Infantry at T12 (x1.10 if the shield blocks whole hits). Defense x Health, Defense + Health, Health alone and Defense alone are each rejected as one reading for all steps.
  - **The one unsettled assumption (`tier_steps.CONDITION`):** the lab engine's pooling rule C (`lab_engine/pooling.py`): a side's output goes with the square root of its standing count, normalised to the side's starting total. ASSUMED there; supported only for 2 to 5 dealers on a one-unit target, never measured at 5,000. It enters twice. For the dealers it fixes the Infantry's share inside a two-troop army (square root of 2 times its lone rate, 5.87 a turn, against the lone 4.15: both fit the data). For the victims it fixes how Müller's output falls with his standing count (square root, or in step with it: the linear alternative). The checkers' cautions are carried: the Marksman T12 victim step spans 1.08 to 1.32 with the count exponent and the loss shape, the least certain number of the table; "one shared step of about 1.17 to 1.18 a tier" is descriptive, not a mechanism; the Marksman and Lancer dealer values are the high end of two readings, not a midpoint. Settling battles (sheet version 12): test 12 (the whale's T12 and T10 Infantry together, Gatot 5/5/5, a normal attack on Müller's 5,000 with no hero: 5,000 / (4.156 + 2.997) = about 700 turns if each hits as alone, 5,000 / ((4.156 + 2.997) x sqrt 2) = about 495 if a second troop lifts both; the earlier design, the T12 Infantry plus one plain T1 Infantry, which `tier_steps.CONDITION` still names, gives about 1,199 against about 849; the rate 4.156 is the lone T12 battle's and 2.997 the lone T10 battle's, which ran into the 1,500-turn cap) and test 13 (the whale's T10 Lancer alone against Müller's 2,500 with Gatot 2/2/2: 311 turns x sqrt 2 = about 440 if his output falls with the square root of his count, 311 x 2 = about 620 if in step with it). Until they are fought the alternative values stand beside the primary ones.
  - **Starfire, again:** the Lancer's T12 step (no Starfire) agrees with the Marksman's T12 step once Starfire's average x1.251 is divided out, so 1.5 % per 5-turn tick (level 3) stands (SUPPORTED; a one-equation, two-unknown argument, so no new proof). 1F-3 (162 turns) against test 6 (B00030, 158): the 4 extra turns are Volley luck (+0.81 sd); neither the panel nor the state buff shows.
  - **Troop chance skills, carried with their conditions:** Crystal Lance II's Kills row equals one normal event at face value, and Crystal Gunpowder II plus Flame Charge II ADD (0.875 of one event) rather than multiply (1.0625): SUPPORTED, but only if Müller's flat shield absorbs nothing in the lone-troop battles (with the 0.47 a turn absorb of 3A-3C the credits read 0.77 to 0.82 and neither reading holds). Ambusher with no Marksman to strike adds nothing: SUPPORTED on one reading of the Infantry's share, OPEN on the other (a whole extra strike fits if the Infantry hits only as alone).
- **Gatot's first skill is outside the panel; the shield at level 2 and 3 (3A-3D, B00048 = 3D; `gap_tests_round3_gatot_shield_size.py`).** Gatot S1 (Defense +x %) is NOT inside the stat panel: with Gatot on the attacker Defense rises exactly as much as Attack on the screens (Müller +302.0 / +301.9 points, Alpaca +337.9 / +337.9), so an engine applies it on top; S3 divides. MEASURED. At level 2 the shield-free burst factor equals panel x (1 + S3) x (1 + S1) within 0.5 % (SUPPORTED; the three factors are not separated). The shield is applied after Defense, in Health units (the "before every modifier" reading is rejected at 4.5 sigma), is flat once per turn for the whole class, and is independent of the troop count and of the attacker's Defense cut (3B / 3A 1.010 +- 0.042). Size: about 0.41 to 0.45 T1 Infantry a turn at level 2 and about 0.50 at level 3, SUPPORTED, not measured (the sizes ride on the burst-to-normal ratio carrying over from the Gatot-free battles; the checkers' ranges are 0.29 to 0.47 and 0.40 to 0.54 for the two levels). 3D (Alpaca's Gatot, the sheet's levels 3, 3, 3, with 1,000 T1 Infantry badge 1): 153 turns, Aisling 51 firings. **Growth with the level: OPEN.** Level 3 over level 2: the share route 1.21 +- 0.12, the law route 1.53 +- 0.5, the text 1.58, "the same" 1.00; the first analysis leaned to "less than the text" at 3.1 sigma, but the checkers showed the lean moves with the account's reference (1.43 +- 0.26 or 0.94 +- 0.18), so no lean is carried. **Alpaca's 3/3/3 is unverified:** the level-3 burst factor sits 3.4 % (against her own Gatot-free battle B00020) to 5.9 % (against the standard battle) above the face value of 3/3/3, while level 2 matches to 0.5 %; a level 4 on S1 or S3 would fit (x1.416 or x1.426 against x1.357). Alpaca's three Gatot skill pages are asked for (sheet version 12). The engines' abstain `gatot_shield_mechanism_unknown` stays where a shield decides the clock. Settling evidence (sheet version 12): the three Gatot skill pages of Alpaca (screenshots, no battle); optional and low priority, Alpaca's Gatot 3/3/3 with 4,000 to 5,000 T1 Infantry against Mr Garvey's garrison (the growth with the level).
- **Mia with three classes (8D-R = B00032, 2026-10-19 17:47, and the 18 October 8D; `gap_tests_round3_mia_three_classes.py`).** The standard garrison plus minimart's 1 T1 Lancer (14 troops), TaMouThee's Mia (skill level 3 from the sheet; only the 17 October level 3 was seen on a skill page): **174 turns**, Aisling 58 firings and 234 kills, against 231 (standard) and 186 (8A, two classes): clock x1.3276, credit per firing x1.31. The 18 October 8D (171 turns, 57 firings, 235 kills, under the state buff, README numbers not yet ingested) gives x1.3325 with the buff read as the screen shows. Cross-class coverage predicted x1.2625 (x1.261 to x1.279 after the Lancer's 1 to 1.8 % share of the normal hits); **the observation is 6 to 8 sigma above it, and above full coverage (x1.300) unless the Lancer carries 2.4 % or more** (its share rests on one unmeasured cell, Lancer onto Infantry 90.38, edge-implied; the burst share excludes only a large Lancer). REJECTED as the whole story: class coverage 0.875, per-troop rolls (-6.4 and -18.7 sigma on 8A), stacking (additive or multiplicative), full coverage (-23.5 sigma on 8A), the Lancer attacking last. **The only reading that fits 8A and 8D-R needs an extra x1.04 for the fourteenth troop**; the lab engine produces it through the side-size term sqrt(14/13) = 1.0377 of rule C's normalisation (ASSUMED, untested): +0.4 sigma on 8D-R, -1.3 on the 18 October 8D; with plain square-root pooling it misses by 12 sigma. The Aisling kills per firing (x1.3108 against x1.2625 predicted, +3.7 sigma) are a second, Lancer-free reading of the Marksmen's coverage and point the same way; the 18 October 8D is no independent confirmation (its buff reading was chosen to match 8D-R; its credit per firing is x1.32 once the buff is read as the screen shows). So Mia's coverage, the Lancer's damage and a side-size term are CONFOUNDED (no same-day 14-troop battle without Mia exists; the engine's absolute S0 clock is 306 against 231, so only ratios count). Decision: the lab engine's Mia reading stays as it is (cross-class, order Infantry-Lancer-Marksman, p 0.5, +30 %, no stacking), SUPPORTED for two classes and OPEN for three; 8D-R and the 18 October 8D are report-only rows, never a calibration. Settling battle: test 10 in sheet version 12 (the standard garrison plus minimart's Lancer, no Mia: 228 to 231 turns if the Lancer adds only its own hits, about 220 if a side with more troops hits harder).
- **The state buff of 18 October acts as the stat screen shows (SUPPORTED by the two 8D battles).** Reading A (+10 points inside each Lethality row) fits 8D-R's replicate within -0.4 sd; reading B (the whole stat x1.10, like an item) is REJECTED at 9.0 sigma; reading C (no effect) is strained at -2.1 sigma and 2.4 turns away from A. One replicate carries it. 19 October has no state buff (Müller's Lethality is 9.9 points lower than on 18 October).
- **Wayne copies (8B, 8C, 8E = B00025, B00026, B00049; `gap_tests_round3_wayne_copies.py`).** One Wayne 197 turns, two 178, three (A A Ron, TaMouThee, JayKwalynn, all level 4 on the sheet, plus JayKwalynn's 1 T1 Infantry, badge 8) **152 turns**, Aisling 50 firings and 162 kills. The extra attack adds (Infantry-corrected) 0.1726, 0.2978 and 0.5114 to the normal hits. The second copy adds **0.725 +- 0.022 (17 Oct) and 0.749 +- 0.005 (9 Oct)** of the first: MEASURED twice. Three copies add **2.96 x** the first, so the third adds about 1.24 x the first (+-0.1: each 1 % of 8E's unknown base moves it 0.09): more than the first, which no diminishing rule can give. REJECTED: copies add at equal levels (8C +6.3 turns, M08 +26.8), the second at 0.725 and each further the same (8E -9.4), each further shrinking by the same ratio (-13.4), one shared status. **SUPPORTED, not measured: copies add, each weighted by its own level (extra attack 20 / 40 / 60 / 80 / 100 % at levels 1 to 5), A A Ron level 4, TaMouThee level 3, JayKwalynn level 5** (4 / 3 / 5): it fits all five battles within a turn, but 8B and M09 are inputs, 8C and M08 are one copy twice, and 8E fits "copies add at equal levels" equally well (1 + 0.75 + 1.25 = 3). 4 / 3 / 4 fits only if 8E's base ran about 2 % slow. A timing rule at equal levels is not excluded. **The levels of TaMouThee's and JayKwalynn's Waynes are unread** (JOINERS.csv carries the sheet's level 4 for all three); two skill pages decide (sheet version 12). 8E has no same-day standard battle, and its 14 defenders carry the same untested side-size term as 8D-R. The 9 October one-copy fraction (x1.093 of face value) is untested (perhaps the attacker's Gatot shield); the copy ratios agree across the days. The lab engine already weights each copy by its own level, so its "copies add" note is contradicted only if the sheet levels are right.
- **The Müller / Alpaca residual (register row 30; `gap_tests_round3_attrition_count_law.py`).** The count law is NOT the cause. The engine's damage ~ n^0.5 (rule C) gives 253 of Müller's 1,000 at the printed panels (strength ratio 1.1466) and reproduces the three NanoMart unequal-army rows to the troop (those rows are the rule's source, so no independent test). Alpaca's equal-army battles with Müller (8 July exp1, exp2, exp7; 17 October B00012 / B00014) each need Alpaca about 7 % stronger than the panels say: **one constant of about 1.07 (1.068 to 1.070) on Alpaca's side of the strength ratio** (ln R residual +0.066 to +0.068), and the engine errs in the same direction on all of them. SUPPORTED, with the checkers' cautions: exp1 and exp2 have identical panels and keep fractions (0.24185 / 0.24200), so there are three independent rows for two free numbers; Lanchester (damage in step with the count) fits exp1 and exp2 at the printed panels and is rejected by B00012 and the NanoMart T6 rows (100 to 300 troops) only; the July panels were captured the day after the battle. Not a panel stat (the July and October panels differ by 15 % in Müller's Defense yet need the same constant). Test 5 puts about 1.04 of it on toughness and 1.03 on hitting (diagnostic; the split depends on the baseline). Ruled out: a role term (B00012 = B00014), a front-line cap (exp1 / exp2 keep one fraction at 20,000 and 2,000 troops), a toughness exponent, an enemy penalty on Müller's side (the whale's panel rows are identical against Müller and Mr Garvey). **Alpaca's panel points differ by her alliance tag, not by any penalty:** [Lab] gives Defense / Lethality / Health 179.0 / 119.7 / 111.3, [RTS] 172.0 / 109.7 / 109.3 (D +7, L +10, H +2), the same shift as Müller's July-to-October (+10 Lethality, +2 Health) (SUPPORTED; confounded, since every battle against Müller has her in [RTS]); the tag does not produce the constant. OPEN: the mechanism of the 1.07; whether q = 0.5 holds at T1 with 1,000 or more troops; Alpaca's Marksman Health (129.0, 134.0, 135.0 on three reports; irrelevant to Infantry battles). Recorded as an OPEN entry (register row 30 and section D), never as a fitted factor. Settling battle: test 11 in sheet version 12 (Müller 1,000 against Alpaca 500, Alpaca in [RTS]): Müller keeps about 765 if the engine's rule plus the 7 % holds, about 825 at count exponent 0.75, 870 to 885 if damage grows in step with the standing count (Lanchester, 869 at the 17 October fit and about 884 when calibrated on July), about 641 for a free exponent of 0.138, 600 to 640 if only a front line fights.
- **Crystal Gunpowder II fires less often than the catalog's 30 % (OPEN).** Pooled over six Marksman reports of this round: 370 procs in 1,356 turns (0.273 a turn, 0.251 a roll, z -2.2 per turn); over the seven dealer reports 304 procs in 1,166 rolls (0.261 a roll; 0.287 a turn on 1,060 turns). "p 0.30 and Volley's second event re-rolls Gunpowder" is disfavoured at 2.9 sigma (one roll a turn: z -0.94), but an unchanged re-roll with p about 0.26 fits equally well, so neither the chance nor the re-roll rule is settled (register row 26 had z -1.7 with the re-roll). The tier steps above are unaffected (observed losses are used). Not changed.
- **Owner facts of 2026-10-19:** the Bonus Overview page equals the stat panel -- a battle panel row is Troops' line plus the class line -- and no bonus outside the 12 rows exists (Colonel Müller's and Alpaca's pages, commit 3477d47; Alpaca's page sits above her 17 October panel by D +7 / L +10 / H +2, her alliance tag); the Lancer in 8D is minimart's; JayKwalynn's Infantry is badge 8; 19 October has no state buff.
- **Engine wiring (2026-10-19):** Both engines now take the T10 base above T10 and multiply by the measured step (wos_sim/tier_steps.py); production's Wayne copies add. The SUPPORTED values enter at their primary reading and carry the condition above (the builders' commits are in PATCH_NOTES.md).

## 7. Open items

- Encoding consistency (flagged in audit, not yet resolved): "X deals +N% to
  enemy Y" appears both as Friend-X DD-with-target and as Foe-Y DT; "deals
  +N% more damage" appears both as Attack and as Damage Dealt. Decide during
  formula derivation.
- Ahmose Viper Formation duration: tab N=1, wiki says 2 turns.
- Blank duration-unit (col O) on a few chance/turn-based rows (Greg S1/S2,
  Alonso S2, Natalia S1, Molly S1): engine defaults blank O to Turns —
  documented assumption. Legacy heroes' Skill 2/3 blanks stay (never
  activated per Rule 2, agreed with Martin).
- Next step agreed: Martin feeds "Scouted Stats" (includes pet buff, +20%
  item buff, widget, gears; EXCLUDES hero skills). Derive Base Stats by
  inverting the aggregation: Σstd = (Scouted − S)/(1 + S) with S = special
  pool, then subtract gear (and hero stat effect) so hero skills can be
  applied cleanly in battle. Component list per feed to be confirmed.
- T12 stats/skills: to be added when available.

## 8. Data fixes applied to the workbook

- 2026-07-02: Jesse→Jessie (5 cells); K18 0.25→0.6 (by Martin);
  Xura H201/H202 swap, Renee K279/K280 1.5→0.75, Fred K190:K192 sign
  (by Martin, verified); Patrick/Jessie Skill 2 intentionally absent
  (joiner-irrelevant).
- 2026-07-02: Flame Charge Against Marksman→ALL (by Martin, verified) —
  self-buff applies regardless of target.
- 2026-07-02: Volley ruled a literal second attack event in the engine
  (catalog special="extra_attack"); tab intentionally keeps the +10% DD
  Excel shorthand.
- 2026-07-02: Body of Light E18 0.0225→0.06 (by Martin, verified 0.06);
  Ahmose Viper Formation duration 1→2 Turns (by Martin, verified); M/O
  unit vocabulary Turns/Attacks/Strikes/Received populated by Martin.
- 2026-07-02: legacy heroes' skills rewritten by Martin to current game
  mechanics (game changed them since the sheet was first built): Logan,
  Flint, Natalia, Molly, Greg, Alonso reworked; Xura units filled.
  Recaptured and verified loading clean (506 effect rows).
