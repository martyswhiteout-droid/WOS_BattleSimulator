# Hero kit registry — expedition skills + stat auras (per COPY)

> **Why this file exists (2026-07-18):** agents cannot read anything in-game;
> every skill effect must come from a Martin-provided tooltip screenshot or
> statement, and every aura from a controlled panel comparison. This registry
> accumulates them so nobody re-asks. **Effects and auras are PER COPY** (level
> / stars / gear of that account's hero) — never assume two copies match.
> Add provenance for every number. Unknown = absent, never guessed.
>
> **Aura = the flat panel-percentage-point contribution the hero adds to its
> class's Stat Bonuses screen when assigned.** Auras ARE captured in per-battle
> stat panels (the corpus is safe); the danger is CROSS-battle reasoning that
> reuses a hero-led panel capture for a hero-less setup or vice versa — that
> error voided the first "splitter" analysis (naked-MM clock estimated with
> Vulcanus-aura'd panels, ~6.3x too strong).

## Gatot (Infantry hero)

Common structure: S1 own-Infantry Defense buff; S2 "King's Bestowal" — fires
once per attack (`triggers == rounds`, THE exact turn clock) and grants a
shield; S3 "Royal Legion" — instills fear, static enemy-Attack debuff (fires
once at battle start). Royal Legion scale: L2 = −10%, L3 = −15%.

| Copy | Skills | Aura on Infantry (A/D/L/H pp) | Skill effects | Provenance |
|---|---|---|---|---|
| **Alpaca** (沃草泥的馬) | S1 **L2** / S2 **L2** / S3 **L3** | **+360.9 / +360.9 / +10.0 / +10.0** | S1 +12% own Inf Defense; S2 shield with protection = **Attack x 12%, each time they attack, for 1 turn**; S3 Royal Legion **−15%** enemy Attack | Levels+effects: Martin 2026-07-18 (S3 corrected L2→L3 same day — "the other way round"). Aura: v5 defender panels (537.1/529.9/119.7/119.3) minus same-day Gatot-removed panels (176.2/169.0/109.7/109.3), battles 20260712 vs 20260718_161706 |
| **Colonel Mueller** | S2 **L2** (= Alpaca's, Martin 2026-07-19 — exonerates S2 level for the B ×4.4 spread; stars/hero-level remain), S3 **L2**; S1 unconfirmed | **+301.9 / +302.0 / 0 / 0** | S3 Royal Legion **−10%** enemy Attack; S1/S2 as structure above (percentages at Mueller's levels unconfirmed) | S3: Royal Legion Lv.2 tooltip screenshot, Martin 2026-07-18. Aura: 20260718_162413 attacker Inf panels (481.0/481.7/112.0/108.7) minus no-hero loadout (179.1/179.7/112.0/108.7) |
| **Far Seer (Lab Rat)** | **S1/S2 only — NO S3** | unmeasured | as structure above | Skill-slot audit 2026-07 (`FarSeer_Gatot_S12_L1` budget key) |

### Gatot hero sheets (Martin's hero-screen screenshots, 2026-07-18/19)

| Copy | HeroAtk | HeroDef | HeroHP | EscAtk | EscDef | EscHP | Escorts | **Expedition Inf A/D** |
|---|---|---|---|---|---|---|---|---|
| Mueller | 2,608 | 3,403 | 51,067 | 868 | 1,134 | 17,022 | 8 | **+301.93%** |
| Alpaca | 3,091 | 4,028 | 60,447 | 1,026 | 1,343 | 20,149 | 9 | **+337.85%** |
| Far Seer | 1,686 | 2,200 | 33,003 | 559 | 733 | 11,001 | 7 | **+186.45%** |

**AURA = the hero's Expedition stat block, verified at source:** Mueller
+301.93% vs the measured battle-panel aura +301.9/+302.0 (EXACT). Alpaca's
cross-date measured +360.9 = 337.85 (Expedition) + 23.05 (alliance A/D delta
between capture dates); the apparent +10 L/H was likewise the alliance L/H
buff — the aura itself carries NO L/H (matches Mueller's same-day 0/0).

**Kit-state law (2026-07-18 shield test, `gatot_shield_test.py`):**
- **Un-aura'd Gatot** (unit's panels at its no-hero baseline) = **INERT**: no
  absorption, no Royal-Legion fold — 12 corpus rows fit the plain law ±3.2%.
- **Aura'd Gatot vs HERO-LESS dealers** = budget absorb, B measured 201.95
  (Mueller) / 30.15 (FarSeer) / ≥6.3 bound (Alpaca). Hero-led (Vulcanus)
  dealers bypass the budget (S-curve regime).
- **B_Alpaca MEASURED = 1419–1543** (K(Lan→Inf) = 91 / 83.7 branch) by the
  2026-07-19 knife-edge: 204× hero-less T6 Lancers CAPPED at 1500 rounds
  (defender untouched), 205× kill at turn 575 — the one-Lancer edge at N≈205
  plus the kill-time self-consistency is the LINEAR subtractive-budget
  signature at 10× the previous largest pooled test. **The (A·L × Expedition%)
  composite predicted 257 — REFUTED (×5.5-6 low).** Cross-copy scaling is
  OPEN: hero sheets scale only ×1.12–1.19 Alpaca/Mueller while B scales ~×7;
  remaining candidates = S2 skill level and STARS (Alpaca S8; Mueller's
  S1/S2 levels + all star counts unconfirmed).
- Static skill folds (S1 1.12 × S3 1/0.85 ≈ 1.32) do NOT explain the old
  "v5 M ≥ 2.58" — that cluster is DISSOLVED into the budget gate (no M
  constant exists).
- **Gatot-DEALER slowdown = INERT-STATE-EXCLUSIVE (settled 2026-07-19, E3a/E3b):**
  the AURA'D Gatot-led T7 dealer killed the discriminator target at **37 turns
  = the plain-law prediction EXACTLY** (`..._121104`), and a GORDON-led T7 was
  also on-law ([72,74] ≈ no-hero −3%, `..._121239`). Only the INERT/un-aura'd
  Gatot dealer (`151127`) runs ~4× slow. Under the production maxed-hero
  policy the inert state is OUT OF DOMAIN — the anomaly is quarantined to one
  historical instrument configuration (mechanism unknown, Stage-7 curiosity,
  no longer a production blocker).

- **Shield vs INFANTRY dealers — UNMEASURED; ladder DESIGNED 2026-10-01**
  (`wos_sim/formula_research/EXPERIMENT_GATOT_SHIELD.md`): the kit-state law
  above covers Lancer/Marksman mobs only; the G01 rung (30 T6 Infantry kill
  minimart's Gatot-led T1 Infantry in 52 turns) fixes a 72 % per-turn absorb
  from ONE rung, and the engine still encodes S2 as +30 % Infantry Defense.
  An N-ladder (30 → 20 → 25 → 10 → 15, then the knife edge) separates a
  subtractive budget from a multiplier (budget models CAP below N* 21.6 or
  15.6) and linear from √N pooling; the per-unit law + √N + 72 % budget
  reproduces G01 (50.7 vs 52) with nothing fitted. No engine change until it
  is fought.

## Vulcanus (Marksman hero)

| Copy | Skills | Aura on Marksman (A/D/L/H pp) | Skill effects | Provenance |
|---|---|---|---|---|
| **MiniMart** | **all L1** | unmeasured | S1 −4% enemy Troops Attack (once, start); S2 every 6th attack EVENT of its side, +20% that attack, CAN kill; S3 "True Strike" (turns 3,6,9,…): −12% enemy Inf/Lan Defense for 3 turns AND +12% own Marksmen's Attack for 1 turn | Levels: Martin 2026-07-18. Cadence: triangulation 2026-07-18. Effects: True Strike tooltip (L4 = 48%/48% ⇒ L1 = 12%/12%) |
| **Alpaca** | levels unconfirmed (an Alpaca-side attacker copy was seen WITHOUT S3 in one battle — slots vary per copy) | **+873.3 / +873.3 / +118.1 / +21.6** | as structure above | Aura: 20260718_164811 defender MM panels (1049.5/1039.3/247.2/150.6) minus Vulcanus-removed same-day panels (176.2/166.0/129.1/129.0, 20260718_162413) |

## Seo-yoon (attacker instrument)

S1: +5% / +10% / +15% own Troops Attack at L1/L2/L3. Aura unmeasured
(NanoMart panels always captured per battle). Provenance: NanoMart program.

## Gordon (Lancer hero)

Class-locked aura CONFIRMED LIVE (E3b, 2026-07-19): Gordon on an Infantry
march added NOTHING to the Infantry panel; his aura lands on LANCER only.

| Copy | Aura on Lancer (A/D/L/H pp) | Cadences (first model, 2026-07-19) | Provenance |
|---|---|---|---|
| Mueller (Lv 51) | +236.6 / +236.7 / +5.3 / +4.3 (L/H source unconfirmed — gear?) | S2 every 3rd turn, S3 every 4th (floor(T/n)); S1 showed 0 procs while leading an OFF-CLASS (Infantry) march | E3b battle `..._121239` (24/18 procs at T∈[72,74] vs the Vulcanus clock); E5 `..._122337` |
| Alpaca (Lv 64) | +251.6 / +251.6 / 0 / 0 | S1 every 2nd, S2 every 3rd, S3 every 4th (10/7/5 at T=21 — triple intersection) | E5 battle |

Kit effects = small enemy debuffs (E3b: −3% on the dealer's clock vs no-hero;
matches the old Gordon-target batteries' 2–5%). Effect tooltips still
uncaptured. NOTE the S1 on/off difference between an on-class and off-class
march — hero skills may require leading their own class.

**Production-domain policy (Martin, 2026-07-19):** the simulator assumes
heroes are MAXED on both sides, so per-copy aura/B spreads (hero level, gear,
stars) are CONTROLLED-EXPERIMENT INSTRUMENT artifacts — in production,
symmetric maxed hero sheets are the modeling assumption. Real marches carry
THREE heroes (one per class) so every class panel gets its aura; the law
consumes per-battle panels, so auras enter automatically.

## Elif

Target-side debuff instrument (E-NIF batteries). Tooltips not yet captured.

## Ursar (Lancer hero, Gen-16)

Wiki kit, level 5 / max (whiteoutsurvival.wiki/heroes/ursar/, captured 2026-09-28 —
no controlled panel capture yet, so per-copy level/star/gear variance is unknown;
same provisional status as the rest of the Gen-16 trio, see MINOR-2 in
`docs/GEN16_QA_GATE.md`):

| Slot | Name | Effect (L5) |
|---|---|---|
| S1 | Forest Spores | reducing enemy troops' Attack by 25% (passive, all classes) |
| S2 | Horn of the Ancients | increasing Lancer and Marksman Lethality by 30% for 2 turns and reducing enemy troops' Defense by 30% for 1 turn (cadence not stated on the wiki page; encoded every 2 turns per house convention, corroborated by the Lab Rat report — `docs/PROC_CATALOG.md` §4) (Engine: the refresh-window defect that silenced this after turn 2 was FIXED 2026-09-28 - `PATCH_NOTES.md`.) |
| S3 | Poison Tips | Lancers deal 100% extra damage every 2 attacks and increase damage received by targets by 25% for 1 turn |
| Widget | Typhoon Drums | increasing Rally Troops' Attack by 15% |

Encoding: `wos_sim/loader.py` `_SUPPLEMENTAL_SKILL_ROWS` (Ursar block).

## Aiden (Infantry hero, Gen-17)

Wiki kit, level 5 / max (https://whiteoutsurvival.wiki/hero/aiden, captured 2026-12-09; exclusive gear "Burning Fist").
Lab status: not measured (no Gen-17 battle report exists; nothing in the Type-1 corpus). Per-copy level/star/gear
variance is unknown; same provisional status as the rest of the Gen-17 trio.

| Slot | Name | Effect (L5) | Engine encoding (2026-12-09) |
|---|---|---|---|
| S1 | Starfire Wall | Infantry under Aiden's command have a 40% chance to activate a protective energy field, increasing troops' Defense by 50% for 1 turn | chance-based: one 40 % roll per turn, +50 % Defense on all three classes for that turn (Gisela S2, field for field; the text says "troops'" where Gisela's says "all Troops'", and the catalog stores "troops'" without "all" on all three classes, as for Elif S2 and Wu Ming S3); average 0.20. Keeps rolling while any of the side's troops stand, Infantry or not, as Gisela S2 does |
| S2 | Scarlet Brigade | Adapted versions of Aiden's arm technology increase troops' Attack by 15% and Defense by 10% | passive Attack +15 % and Defense +10 %, all three classes (Estrella S2, field for field) |
| S3 | Rush | Every 2 turns, Aiden increases all troops' Attack by 50% for 1 turn | timed: fires on turns 2, 4, 6, ..., +50 % Attack on all three classes for that turn (Hendrik S2's form, a stat buff for all troops on a turn cadence); average 0.25. Goes on without Infantry, as S1 does |
| Widget | Guardians of Iron | Aiden's resolve boosts Defender troops' Attack by 15% | Garrison-only Attack +15 %, all classes (Estrella widget, field for field) |

Encoding: `wos_sim/loader.py` `_SUPPLEMENTAL_SKILL_ROWS` (Aiden block: S1 3 rows, S2 6, S3 3, Widget 3).

## Bertha (Lancer hero, Gen-17)

Wiki kit, level 5 / max (https://whiteoutsurvival.wiki/hero/bertha, captured 2026-12-09; exclusive gear "Adjudicator").
Lab status: not measured (no Gen-17 battle report exists; nothing in the Type-1 corpus).

| Slot | Name | Effect (L5) | Engine encoding (2026-12-09) |
|---|---|---|---|
| S1 | Dissection | Bertha's sense for weakness increases friendly Squad Lethality by 25% | passive Lethality +25 %, all three classes (Hank S1, field for field) |
| S2 | Vengeance | Empowers every 2nd Lancer attack, increasing its damage by 125% and granting Marksmen 30% Attack for 1 turn | every 2nd Lancer strike (turns 2, 4, 6, ...): a skill packet worth 125 % of that attack (Ursar S3's packet row) and Marksman Attack +30 % for that turn (Sonya S2's Attack rows); averages 0.625 and 0.15. Never fires without Lancers. OPEN: read word for word ("increasing its damage by 125%"), that attack would deal 2.25 strikes at full weight; as a packet (weighted 0.15) it counts 1.1875, so the word-for-word reading would give the Lancers about 49 % more damage over the two-turn cycle (1.625 against 1.094 strikes a turn). Not measured. The lab engine reads two older texts that way, Ligeia S3's "increasing Marksmen's damage by 20%/40%/60%/80%/100% against the target every 2 attacks" and Sonya S2's "making her Lancers deal 15%/30%/45%/60%/75% more damage every 2 attacks" (`lab_engine.heroes.NORMAL_CHANNEL_ROWS`); the army engine runs Ligeia S3's row as a packet and holds Sonya S2's as a Lancer Attack lift for the turn, a proxy row. `PATCH_NOTES.md` 2026-12-09, four open readings |
| S3 | Lethal Precision | Her Lancers deal 60% bonus damage per attack and inflict Weakness for 1 turn; weakened targets take 25% increased damage | on every Lancer strike's turn: the Lancers' damage dealt +60 % on BOTH channels, a status and not a packet (Ahmose S3's row, the one row of this game template that works as a damage-dealt increase in the army engine: Dominic S2's row is never applied and Rufus S2's is an Attack row), so it also lifts S2's packet; and the struck target (the enemy front class) takes +25 % damage on both channels for that turn (Ursar S3's target row). A target's damage-taken increase multiplies bursts too: MEASURED on Gwen S1's (G02 / G03, `GAME_RULES.md` section 6v). Never fires without Lancers. OPEN: older heroes carry this game template under three different encodings, and which of them the game runs is not measured (`PATCH_NOTES.md` 2026-12-09, four open readings) |
| Widget | Antibodies | Increases Defender Troops' Lethality by 15% | Garrison-only Lethality +15 %, all classes (Seigel widget, field for field) |

Encoding: `wos_sim/loader.py` `_SUPPLEMENTAL_SKILL_ROWS` (Bertha block: S1 3 rows, S2 2, S3 2, Widget 3).
Dominic S2 has the same two figures as S3 (12..60 % per attack, then 5..25 % more damage taken by the target for 1 turn) and the same value labels on the second reference site, but is NOT the model: his bonus row lasts "1 Attacks"
and the army engine never applies it (`PATCH_NOTES.md` 2026-12-09).

## Eleanor (Marksman hero, Gen-17)

Wiki kit, level 5 / max (https://whiteoutsurvival.wiki/hero/eleanor, captured 2026-12-09; exclusive gear "The Warden").
Lab status: not measured (no Gen-17 battle report exists; nothing in the Type-1 corpus).

| Slot | Name | Effect (L5) | Engine encoding (2026-12-09) |
|---|---|---|---|
| S1 | Theoretical Advantage | Reduces enemy Defense by 25% | enemy Defense -25 %, all three classes (Estrella S1, field for field; a stat cut divides, Test E 2026-10-10) |
| S2 | Pierce Caliber | Marksmen have a 50% chance of dealing 100% extra damage to targets with each attack and increase Marksman damage inflicted by 40% for 1 turn | one 50 % roll per Marksman attack; on a hit a skill packet worth 100 % of the attack (Viveca S2's row) and a second packet worth 40 % of it on the same roll, because the owner rule of 2026-10-01 makes a per-attack chance of more damage a direct-damage proc (Molly S2); averages 0.50 and 0.20. On a side with no Marksmen of her own it still rolls, and kills nothing, as Viveca S2 does. OPEN: the same rule has a per-attack skill whose text gives a duration last as written, and this skill's rows cannot hold a one-turn status (the army engine runs a friendly damage-dealt increase lasting one turn as a packet, as it runs Hendrik S3's row; its exceptions, a damage-taken row in the same skill or a hero it names, do not apply to this skill); such a status would also lift the first packet and carry no packet weight (`PATCH_NOTES.md` 2026-12-09) |
| S3 | Trajectoids | Her Marksmen deal 60% increased damage to enemy Marksmen per 2 attacks | every 2nd Marksman strike (turns 2, 4, 6, ...): an extra skill packet worth 60 % of the attack that goes past the front to the enemy Marksmen only, while the normal attack still lands on the front (the engine's form for Wayne S2 and Cara S3, whose rows aim at one enemy class the same way); while no enemy Marksmen stand it still triggers on its turns and deals nothing; average 0.30. Never fires without Marksmen of her own. OPEN: the repository already holds this form to be unmeasured and probably too small for Cara S3 (another reading is a redirect of the whole attack at the stated bonus), and Eleanor S3 inherits that (`PATCH_NOTES.md` 2026-12-09, four open readings) |
| Widget | Doom Patrol | Increases Rally Squad Lethality by 15% (the wiki's text drops the first letter: "leanor's ...") | Rally-only Lethality +15 %, all classes (Viveca widget, field for field) |

Encoding: `wos_sim/loader.py` `_SUPPLEMENTAL_SKILL_ROWS` (Eleanor block: S1 3 rows, S2 2, S3 1, Widget 3).

**Gen-17 packets in the army engine.** Packet sizes above are the text's. The army engine multiplies every hero damage
packet by `TURN_PARAMS["K_skill"]` = 0.15 (engine-wide, still fitted), so Bertha S2's packet lands as 0.1875 of a Lancer
strike, Eleanor S2's two as 0.15 and 0.06 of a Marksman strike, Eleanor S3's as 0.09. Stat rows and Bertha S3's two
statuses are applied in full. Every hero is weighted this way; nothing is special to Gen-17.

---

**Maintenance rule:** any new tooltip screenshot or Martin statement about a
hero skill/aura gets added HERE (with date + provenance) in the same session.
The ingestion skill's troop-passives.md points here for hero kits.

## Ahmose (Infantry hero, Gen-4) — Viper Formation ladder 2026-09-29

Source: `wos_sim/data/experiments/Norah_Ahmose_2026-09-29` (A01–A06, Type-1 Gatot-clock, attacker 1× T6 Infantry vs 3× T1 Infantry garrison). Tooltips at the tested levels (from the reports): S1 Viper Formation Lv1 = Infantry pause the attack once every four times, −10 % damage taken for Infantry (−10 % Lancers/Marksmen) for 2 turns; Lv2 = −25 % Infantry / −15 % Lancers+Marksmen. S2 Prayer of Flame Lv1 = Infantry damage +20 %. S3 Blade of Light Lv1 = Infantry damage per attack +12 %, target damage taken +5 % for 1 turn.

| Copy | Captain card (Inf Atk/Def/Leth/HP pp) | Measured | Provenance |
|---|---|---|---|
| Colonel Müller / nanomart Ahmose, hero Lv.51, no exclusive gear | **+117.6 / +117.7 / 0 / 0** (Atk 189.1 → 306.7, Def 181.7 → 299.4; Leth/HP unchanged) | S1 fires on turns 5, 10, 15 … (673 → 134, 705 → 141); law-corrected skill factor Lv1 **1.036**, Lv2 **1.086** (2-of-5 model 1.042 / 1.111); duplicate copies add nothing (673/673/673; Lv2+2×Lv1 = Lv2 = 705) while the aggregate trigger counter scales with the copies (134 → 268 → 402) | Martin 2026-09-29; A05 panel corrected 2026-09-30 |

## Flora (Lancer hero, Gen-13) — Enmiring Vines ladder 2026-09-30

Source: `wos_sim/data/experiments/Flora_2026-09-30` (F01–F04, Type-2, attacker [Lab]minimart 1× T1 Infantry + Gatot vs a 3× T1 Infantry garrison; Flora copies on the GARRISON as captain/joiner flags; skill level not shown — record it next time).

| What was measured | Result | Reading |
|---|---|---|
| S1 trigger counter with 1 / 2 / 3 / 1 copies over 307 / 383 / 383 / 383 turns | 156 / 381 / 575 / 180 | the report's counter is the SUM over copies; each copy rolls independently at ≈0.50 per turn (0.508 / 0.497 / 0.500 / 0.470). Only Infantry were alive on Flora's side, so "once per turn" and "once per alive class" coincide here |
| Turn count vs copies (same garrison panel, F02–F04) | 383 / 383 / 383 | NOT evidence about stacking: the skill raises the ENEMY's damage taken, and the Gatot-clock attacker took 0 losses in all four battles, so the effect had nothing to act on. F01 → F02 turns (307 → 383) match the Defense×Health ratio of the two garrison panels exactly (1.2476 vs 1.2476), i.e. no Flora contribution to the clock either way |
| Damage-effect stacking, killer-side ladder G01–G04 (same evening): garrison 30 T6 Infantry + Gatot + 0/1/2/3 Flora Lv1 flags vs minimart's 1 T1 Infantry + Gatot (victim) | 52 / 44 / 41 / 39 turns, procs 0 / 22 / 46 / 59 | ONE status per side: extra damage tracks turns-with-≥1-proc (1.48× / 1.83× rung 1; one-status 1.6× / 1.8×, additive 2.2× / 3.0×, multiplicative 2.3× / 3.2×). Victim's Gatot shield absorbs ≈72 % of gross damage (fitted from rung 1), which is why +10 % on half the turns moved the clock 18 %. Engine's shared-status rule (2026-09-30) reproduces it: 40.2 / 39.4 predicted vs 41 / 39 |

**Effect scope (owner rule, Martin 2026-10-01).** S1 "granting all troops a 50% chance of increasing enemies' Damage Taken" is attack based: each attacking class rolls it per attack and the extra damage belongs to THAT attack. Engine since 2026-10-01: the class that rolled deals the extra damage (+50 % per proc, normal channel, against every enemy class) — no Damage-Taken status is put on the enemy; before, any one class's proc cursed the enemy side-wide for the whole turn (79 % of turns with three classes alive; `PATCH_NOTES.md`). The ladders above are unaffected: Flora's side had ONE class alive (Infantry), where "once per turn" and "once per alive class" coincide, and several copies still share one status (the classes that rolled are unioned: per class the chance is 1−0.5^k).

## Mia (Lancer hero, Gen-3) — per-attack procs, owner rule 2026-10-01

Skill text (skill-display data): S1 Bad Luck Streak "grants all troops' attack a 50% chance of cursing the target, increasing their damage taken by 10%/20%/30%/40%/50%"; S2 Lucky Charm "granting all troops' attack a 50% chance of dealing 10%/20%/30%/40%/50% more damage"; S3 Ritual Deciphering "a 40% chance of reducing damage taken by 10%/20%/30%/40%/50% for all troops".

| Slot | Engine encoding (since 2026-10-01) | Provenance |
|---|---|---|
| S1 | Foe Target Damage Taken +50 % per proc, p 0.5 — **per attack**: the class that rolled deals +50 % on its own normal attack against the enemy front class; nothing is put on the enemy (was a whole-side status on ~84 % of turns) | Owner rule, Martin 2026-10-01 |
| S2 | Friend Damage Dealt +50 % per proc, p 0.5, all three classes — a direct-damage proc **field-for-field like Molly S2 / Alonso S3** (`loader._normalize_skill_effect`; the workbook had Friend Attack stat rows, which the engine ran as a side-wide Attack buff on ~83 % of turns) | Same wording as Molly S2 / Alonso S3; T12_05 report `skill_kill_oracle`: 23 triggers / 32,814 direct kills |
| S3 | Friend all classes −50 % Damage Taken, p 0.4 — ONE roll per turn (the text does not say "all troops' attack"), a side-wide one-turn status | unchanged |

## Reina (Lancer hero, Gen-4) — Swift Jive dodge, owner rule 2026-10-01

S1 Assassin's Instinct: +30 % normal-attack damage for all troops (passive). S2 Swift Jive: "grants all troops a 4%/8%/12%/16%/20% chance of dodging normal attacks" — encoded Friend Damage Taken −100 % per proc on each class, p 0.2, category **Normal** (the workbook said Both, so a dodge also nullified skill damage) and **per attack**: only the class that rolled the dodge takes no NORMAL damage that turn, skill damage still lands, so the front class takes about 80 % of its normal damage in expectation. Before 2026-10-01 any class's roll made the WHOLE side immune to ALL damage (46 % of turns with three classes alive; `PATCH_NOTES.md`). S3 Shadow Blade: Lancers have a 25 % chance of an extra attack of 200 % damage (a direct-damage proc).

## Eleonora (Infantry hero) and Patrick (Lancer hero) — Health ladder 2026-10-01, follow-up 2026-10-02

Source: `wos_sim/data/experiments/Health_Eleanora_Patrick_2026-10-01` (H01–H11, Type-1 Gatot-clock battles: MatiSparks 1 × FC2 T10 Infantry + Gatot 3/2/2 against MatiLife 1 × ordinary T9 Infantry with Eleonora and/or Patrick; levels below are read from the reports' own skill panels, `SKILLS.csv`). Analysis: `py -m wos_sim.formula_research.health_pools_20261001`; law: `GAME_RULES.md` §6t.

| Copy | Skills | Aura (panel pp, MEASURED) | Skill effects | Provenance |
|---|---|---|---|---|
| **Eleonora** (MatiLife, Infantry slot) | S1 **L4** / S2 **L4** / S3 **L4** | Infantry **+772.5 Attack / +772.5 Defense** (the hero card: H01 952.0 / 937.4 against H11 without her 179.5 / 164.9); exclusive gear **+32.0 Lethality / +32.0 Health per gear level** on Infantry (three levels in H01 / H02 / H05; H11 sits one more step down). Lancer and Marksman rows do not move | S1 Scorching Sun **Health +20 % for all troops** (passive); S2 Solaris Nexus Infantry damage taken −8 %, Marksman damage dealt +8 %; S3 Soaring Flame every 5 Infantry attacks all troops' damage dealt +20 % and damage taken −20 % for 2 turns (her trigger counter equals floor(Gatot S2 / 5) in all nine ladder reports) | Martin 2026-10-01 (H01–H09), 2026-10-02 (H10, H11) |
| **Patrick** (MatiLife, Lancer slot as a captain; no Lancer troops) | S1 **L1** (H04, H06, H08) and **L2** (H09, H10), S2 **L1** | Lancer **+89.0 Attack / +89.0 Defense** only (H03 → H04: 187.0 → 276.0 and 169.2 → 258.2). **No Health row moves** (Infantry 215.7, Lancer 134.1, Marksman 174.9 in both H03 and H04) | S1 Super Nutrients **Health +5 % (L1) / +10 % (L2) for all troops**; S2 Caloric Booster Attack +5 % for all troops (L1) | Martin 2026-10-01 / 10-02; level 2 confirmed by the tooltip `sources/patrick_s1_tooltip.png` |

**Skills are in no panel, captains' included.** Patrick's Health skill moved the clock ×1.041 / ×1.042 / ×1.041 per +5 % step (H03→H04, H05→H06, H07→H08) while every Health row of the panel stayed identical to the digit; alone, with no Eleonora (H11 → H10), it moved 117 → 128 turns = ×1.094, the whole-turn counts allowing a true ratio between 1.0855 and 1.1034. The engine composes it as the SKILL PILE: every hero's Health increases ADD (Eleonora 0.20 + Patrick 0.05 = ×1.25, + 0.10 = ×1.30) and the pile multiplies the displayed Health, at face value (`GAME_RULES.md` §6t; `PATCH_NOTES.md` 2026-10-02). MEASURED only for two captains' passive Health skills (Eleonora S1 beside Patrick S1); joiners, copies of one skill, timed rows and Attack / Defense / Lethality skills follow the same rule on adoption, unmeasured. The army engine's catalog rows hold the level-5 values (+25 %), so it applies +25 % where these accounts have +5 % to +20 % — the known no-skill-level gap: the ARMY engine has no skill-level concept and ignores `SideProfile.hero_levels`. Levels exist only in the Type-1 lab-law path (`type1_router`, `stage6_lab_kits`, `ENGINE_INTERFACE.md` §10), which reads Eleonora 4/4/4, Patrick S1 1 or 2 and Ahmose S1 1/2/3 and declines every other level.

