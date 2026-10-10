# Joiners and formations around a captain's skills and widget — red-teamed answer (2026-10-07)

**Owner's question (Martin, 2026-10-07):** for (1) rally Seigel / Ursar / Viveca, (2) rally Seigel / Dominic / Viveca,
(3) garrison Seigel / Estrella / Aisling, what are the ideal joiners and formation, and is it really right to lean
*away* from the stat the captain's widget leans towards? "It intuitively seems that the more you lean in to wherever
the widget leans, the more you heighten the multiplier effect of that stat."

**Method.** A hypothesis (`joiner_redteam_2026-10-07/HYPOTHESIS_v1.md`) was attacked by an independent red-team agent
over three rounds until aligned (`ROUND2_RESPONSE.md`, `redteam/ROUND3_TABLES.md`; every number is produced by a script
in `redteam/`, re-runnable from the repo root with `py` and PYTHONPATH set). The kit facts come from the catalog, cited
to the workbook row / loader line in `kits.md`.

**Status labels.** MEASURED = a lab ladder; DERIVED = algebra on measured laws; MODEL = the red team's model (the
measured T1 cells, rule C pooling, the owner's ambush rule, the measured / adopted pile algebra; no troop procs, no
Gatot shield, equal panels, every skill at level 5, enemy = the §3.6 line-c kit at four shapes); OPEN = a named lab
test decides. **No number here comes from the army engine** (it still carries fitted factors until Stage 8R step R5).

---

## 1. The short answer

- **For hero-skill joiners, the widget's direction is irrelevant.** A widget is a +15 % on ONE stat for ALL your troops
  (measured: Eleonora's widget moved all three classes' Health by exactly ×1.05), and it is gated by role: a *Defender*
  widget works only when that hero captains a garrison, a *Rally* widget only when rallying. Joiner widgets never
  activate. Attack × Lethality is your offense and Defense × Health your toughness, so a +25 % skill on either stat of a
  pair multiplies the pair by the same 1.25, and the widget's ×1.15 multiplies the result either way. The cross-term you
  are picturing is real, but you get it whichever of the two stats the joiner boosts.
- **What does decide a stat joiner is what your captains already stack on that stat.** Skills on one stat ADD inside one
  pile (measured on Health): +25 % on an empty stat is ×1.25, beside one +25 % captain skill ×1.20, beside two ×1.167.
  So: add what the captains lack. In set 2 the two active widgets both lean Lethality (+30 %) and the best stat joiner is
  also Lethality (Hank / Hervor / Blanchette) — but only because none of those three captains has a Lethality skill. Put
  Ursar in the trio (set 1) and his Skill 2 fills that pile; the same joiner drops to ×1.19 while the widgets have not
  moved.
- **For items, pets and a second widget the intuition is reversed.** They sit in the SAME pile as the widget and add to
  it, so a single-stat item on the widget's stat is worth (1 + w + i)/(1 + w) instead of 1 + i. On the main account's
  home-garrison pile (Attack +35 %, Defense +20 %, Lethality +10 %, Health +25 %) a +20 % source is ×1.148 on Attack but
  ×1.182 on Lethality. Your standard "+20 % all four stats" items are not a choice; a single-stat item is.
- **The widget creates no class lean either.** It multiplies every class alike. What tilts classes is the captains'
  own-class skills and their generation stat blocks (class-specific), the troop counts, the counter triangle and how
  long each class survives.
- **Three measured facts about classes decide more than any widget:** (a) your Infantry wall takes all the damage until
  it falls; (b) enemy T7+ Lancers ambush your Marksmen from turn 1 while nothing reaches your Lancers; (c) Infantry deal
  little damage per troop (effective offense Inf 1 : Lan 2.75 : MM 3.83, derived). So protect Infantry first, then
  Marksmen or Lancers according to the enemy's Lancer share; boost offense on Lancers and Marksmen; cut the offense of
  the enemy's Lancers and Marksmen, not their Infantry.

## 2. The widgets in your three sets (catalog; per-level ladder not recorded in the repo)

| Set | Role | Active widgets (+15 % each, all troops) | Inactive |
|---|---|---|---|
| 1 Seigel / Ursar / Viveca | rally | Ursar: Rally Attack; Viveca: Rally Lethality | Seigel: Defender Lethality |
| 2 Seigel / Dominic / Viveca | rally | Dominic: Rally Lethality; Viveca: Rally Lethality (= +30 %) | Seigel |
| 3 Seigel / Estrella / Aisling | garrison | Seigel: Defender Lethality; Estrella: Defender Attack; Aisling: Defender Defense | — |

## 3. The aligned principles (after three red-team rounds)

| | Principle | Status |
|---|---|---|
| A | Three piles per stat: standard × special (widgets + items + pets, side-wide, per role) × hero skills; within a pile effects add. Stat joiners go on the stat the captains left emptiest; the widget's stat is irrelevant to that; single-stat items go on the stat with the smallest special pile. | MEASURED (Health, two captains); adopted for the other stats |
| B | Classes: offense boosts and enemy-offense cuts aim at Lancers and Marksmen; protection at Infantry first, then Marksmen and Lancers ordered by the enemy's Lancer share. Class lean comes from the captains' class skills and stat blocks, never from the widget. | DERIVED + real reports (winners' Lancers took 0 casualties in 5 of 5) |
| C | Cuts: one divisor per enemy stat (ADOPTED), or a signed sum with the target's own buffs (OPEN, **Test E**). A cut on a stat no captain cuts is the low-variance pick; stacking on a captain's cut is a bet on the signed sum (it wins if that reading is more than ~1-in-3 likely; the one lab point, two −5 % Defense cuts = ×1.047, leans divisor). | OPEN |
| D | Permanent beats timed by the duty cycle. Behind an enemy shield that fully absorbs a normal turn, bursts win; behind a partial shield they are equal. None of your §3.6 opponents is shield-led, so this does not bind. | MEASURED (Flora, Vulcanus ladders) |
| E | Duplicates: timed copies add nothing (measured with the captain's copy at the higher level); chance copies raise the chance 1 − (1−p)^k (a second Flora ≈ half the first); passive copies of a STAT skill: Test D. Two DIFFERENT heroes with the same kind of skill add in one pile (×1.20 for the second) or multiply (×1.25): reading R-l, measured for stats, open for damage dealt (Test C). | mixed |
| F | Formation: the wall sets Infantry at 50–65 %; the rest depends on the pooling scope (per class: spread, ~1 Lancer : 2 Marksmen; per side: all into Lancers) and on the captains' class skills. The **pooling-scope ladder** decides the scope. | OPEN |

## 4. Per set: piles, picks, formation (MODEL numbers = mean ln B gain over four enemy shapes; ×1.25 on a side's whole strength ≈ +0.149; shown as "divisor reading / signed reading")

### What the captains already fill (level 5)
| Pile | Set 1 (Ursar) | Set 2 (Dominic) | Set 3 (garrison) |
|---|---|---|---|
| Attack (skill pile) | +25 all (Viveca); Infantry self-penalty −20 (Seigel S2) | +25 all; Inf −20 | +15 all (Estrella S2); Inf −20 |
| Lethality | +30 Lan + MM (Ursar S2); Infantry empty | **empty** | **empty** |
| Defense | **empty** | **empty** | +10 all (Estrella S2) |
| Health | +25 all (Seigel S1) | +25 | +25 |
| Own damage-taken cuts | Inf 0.35 / 0.40 skills; Lan, MM empty | Inf 0.50, MM 0.15 | Inf 0.50; Lan, MM empty |
| Damage dealt | MM +10 (Viveca S3); Ursar S3 Lancer bursts | all +20 (Dominic S1), Inf+MM +15; Lancers +60 % per attack (Dominic S2, by the game text; the army engine has that row inert) | all +20 (Aisling S1), Lancers +25 (Estrella S3), Marksman bursts (Aisling S2/S3) |
| Enemy Attack cut | 0.60 on Lan+MM, 0.25 on Inf | 0.35 on Lan+MM | 0.35 on Lan+MM |
| Enemy Defense cut | 0.30 at half duty (Ursar S2) | **empty** | 0.25 (Estrella S1) |
| Enemy Lethality cut | **empty** | **empty** | **empty** |

### Single-flag values (own 5-1-4; set 1 also at 6-4-0 where it differs; OPEN rows marked)
| Joiner Skill 1 | Set 1 | Set 1 at 6-4-0 | Set 2 | Set 3 |
|---|---|---|---|---|
| Gregory / Philly: Attack +15, Defense +10, all | +0.139 / +0.211 | +0.139 / +0.211 | +0.139 / +0.210 | +0.140 / +0.224 |
| Jessie / Jasser / Jeronimo: damage dealt +25, all | +0.142 / +0.142 | +0.149 | +0.114 | +0.121 |
| Hank / Hervor / Blanchette: Lethality +25, all | +0.120 | +0.120 | **+0.149** | **+0.149** |
| Ligeia / Hendrik / Estrella-type: enemy Defense −25 | +0.135 / +0.158 | +0.135 / +0.167 | +0.149 / +0.137 | +0.122 / **+0.270** |
| Gisela (Gatot S1 may be own-march only): Infantry Defense +30 | +0.128 / +0.162 | **+0.163 / +0.210** | +0.129 / +0.165 | +0.111 / +0.127 |
| Cara / Lloyd / Fred: enemy Lethality −20 | +0.122 / +0.149 | +0.122 / +0.149 | +0.122 / +0.149 | +0.122 / +0.113 |
| Seo-yoon / Rufus / Magnus / Bradley: Attack +25 | +0.122 / +0.201 | | +0.122 / +0.201 | +0.129 / +0.24 |
| Eleonora / Patrick: Health +25 | +0.122 | | +0.122 | +0.122 |
| Nora: Inf+MM damage taken −15, damage dealt +15 | +0.129 | | +0.112 | +0.131 |
| Elif / Ursar: enemy Attack −25 | +0.097 / +0.218 | | +0.114 / +0.247 | +0.114 / +0.215 |
| Reina: normal-attack damage +30 (pool structure unmeasured) | +0.146 | | | |
| Gwen: target damage taken +25 (row OPEN) | +0.134 | | +0.122 | +0.149 |
| Renee: Lancer burst (row OPEN) | +0.115 | **+0.200** | | |
| Edith: Lancer damage +20, Marksman damage taken −20 | +0.077 | +0.112 | +0.060 | +0.049 |
| Karol / Sergey / Bahiti: damage taken −20 | +0.100 | | +0.090 | +0.094 |

**Read the table this way.** Under the divisor reading the top tier is flat: ten effects within ~0.026 of each other, and
ONE SKILL LEVEL is worth ~0.025 (a level-4 flag keeps 82 % of its gain, level 3 keeps 63 %). So, within the top tier,
the joiner's skill level decides more than its kind. The game itself keeps the four highest-levelled first skills
(kits.md I4). Two rules on top: **one flag per pile** (a second flag on the same pile, Jessie + Jasser or Hank + Hervor,
drops to ×1.20 under the one-pile reading, ~+0.12), and **no flag whose catalog row is OPEN as a primary pick** (Gwen,
Renee, Wayne, Flint, Logan; Reina counts as OPEN too, because her +0.146 assumes her normal-attack row has a pool of its
own, which is unmeasured: pooled with damage dealt she is ~×1.21 in set 2). The top tier differs by set: in sets 2 and 3
Hank leads at +0.149 while Jessie falls to +0.114 / +0.121.

### Recommended fours (robust = best under the divisor reading AND no worse under the signed sum)
| Set | Own shape | Recommended four | Gain (div / signed) | Draft four (for comparison) | If Test E lands on the signed sum |
|---|---|---|---|---|---|
| 1 | **6-4-0** (its robust shape) | Gisela, Gregory, Jessie, Ligeia | +0.573 / +0.716 | +0.555 / +0.629 | Elif, Gregory, Renee (OPEN), Gisela +0.586 / +0.820 |
| 1 | 5-1-4 | Gregory, Philly, Jessie, Ligeia | +0.542 / +0.693 | Gisela, Jessie, Jasser, Cara +0.509 / +0.572 | Elif, Gregory, Philly, Gregory +0.477 / +0.769 |
| 2 | 5-1-4 | Hank, Gregory, Ligeia, Philly | +0.562 / +0.677 | Gisela, Hank, Ligeia, Cara +0.548 / +0.599 | Elif, Ursar, Gregory, Philly +0.476 / +0.855 |
| 3 | 5-1-4 | Hank, Gregory, Philly, Ligeia (strict maximin: Nora for Ligeia, +0.546 / +0.692) | +0.536 / +0.831 | Gisela, Hank, Cara, Jessie +0.502 / +0.510 | Ligeia, Seo-yoon, Elif, Ursar +0.464 / +1.050 |

**The four follows the formation.** If set 2 fights 6-4-0 (its per-side shape) it takes Gisela, as set 1 does (the robust
four there would be Renee, Gisela, Ligeia, Hank, but Renee's row is OPEN, so Gisela, Hank, Gregory, Ligeia). If set 3 fights
4-0-6 (its per-side shape) it takes Nora for the Marksmen (Hank, Nora, Gregory, Nora: two Noras, since passive copies of
her damage-taken rows are measured to stack).

The recommended fours beat the draft in every variant tested (per-class or per-side pooling, X1 or X2, enemy line a or c)
by ×1.01–1.04 in break-even size under the divisor reading and ×1.08–1.38 under the signed sum, and they are flat across
enemy shapes. Gregory / Philly appear in every four under both readings. Enemy-Attack cutters (Elif, Ling Xue, Ursar as a
joiner) are a bet on the signed sum: against your §3.6 garrisons, which all field Estrella S2, they are worth ×1.375 under
the signed sum but ×1.156 under the divisor in set 1.

### Formation (MODEL; robust = best worst case over the four enemy shapes)
| Set | Per-class pooling | Per-side pooling | Note |
|---|---|---|---|
| 1 | **6-4-0 or 7-3-0** (B 0.638 vs 0.556 for 5-1-4 with captains only; 1.104 vs 0.955 with the four) | **6-4-0** (0.736 vs 0.539; 1.273 vs 0.925) | Ursar's kit is all-Lancer; your Lancers sit untouched behind the wall and ambush the enemy's Marksmen; your own Marksmen would be the ones ambushed. Holds with the ambush read as a redirect and with K(Lan→Inf) = 111.3. |
| 2 | flat: 6-2-2 / 7-3-0 / 6-4-0 within 1 %, ~5 % above 5-1-4 (6-1-3 if Dominic S2 really is inert) | **6-4-0** (+29 %) | Dominic S2 (Lancers +60 % per attack, by the text) drives it; if a report shows that skill never fires, 6-1-3 / 7-3-0. |
| 3 | **5-1-4** (0.770; 1.316 with the four) | **4-0-6** (0.760 vs 0.632) | Aisling needs Marksmen; **6-4-0 is this set's worst shape (−24 %)**. |

**WITHDRAWN 2026-10-07 (evening), see section 8.** The 6-4-0 lines above rest on an ambush rule that a real report (RAW_07) contradicts, and on a single-rally objective. Rallies keep Marksmen.

## 5. What this rests on, and what would change it

- **Test E (R-u: one and two different enemy-Attack cutters, clocked lab battles; divisor predicts ÷1.25 then ÷1.5, the
  signed sum 0.75 then 0.50)** is now the largest lever: up to ×1.38 between fours. Do it before fixing joiner rules.
- **The pooling-scope ladder** (300 hero-less T1 attackers, Infantry/Marksmen 300/0, 270/30, 210/90, 150/150, against a
  hero-less city of 480 T1 Infantry; survivors decide; the 270/30 rung alone separates the readings: per-class pooling →
  attacker wins with 104 left, per-side → defender wins with 156 left; the 300/0 rung must give ~304 defender survivors
  or rule C's exponent itself is wrong). Decides formation for sets 2 and 3.
- **Two cheap checks of the principles:** (7a) G01 with Seo-yoon in minimart's empty Marksman slot on the Gatot side: 52
  turns at every level if the shield ignores skill Attack, 60 / 70 / 85 / 146 at L1 / L2 / L3 / L5 if it reads Attack
  (then Attack is a toughness stat for Gatot / Elif captains); (7c) the Gatot-clock instrument with Seo-yoon L3, then
  Blanchette L3 in the same slot: 797 turns both if Attack and Lethality are truly equal (785–802 across the exponent band).
- **Dominic S2 in the game:** do Lancer trigger or kill rows show it firing? It decides set 2's formation.
- **Tooltips to read:** Ursar S2's cadence (R-m; at 1 turn in 2 the set-1 Lethality joiner is ×1.221, not ×1.192),
  Renee S1, Gwen S1's scope ("the target" = one struck unit, or all?), Gatot S1 as a joiner ("his Infantry").
- **The owner's inputs:** the lines he actually meets (captains, joiners, shape: under the signed sum their skills and
  their cuts on his stats move the picks; line a instead of c drops the Attack buffs from +0.20 to +0.14), his alliance's
  Skill-1 flags with their levels, and whether he can choose which flags join at all.
- **Model limits:** T1 cells (class ratios ±12 %), no troop procs, no Gatot shield, no T12, equal panels, level 5, one
  enemy line. The rebuilt army engine (Stage 8R R5) replaces these numbers; the rankings' ORDER is what to trust, and
  only where gaps exceed ~0.03.

## 6. Where the owner's intuition stands
- **Hero skills:** leaning into the widget's stat is never better than its partner stat (DERIVED, checked three ways: the
  injured split is fixed bookkeeping; Attack and Lethality elasticities are both ≈1; the standard pile dilutes nothing).
  Dilution then makes the partner stat better whenever the captains fill the widget's stat.
- **Items / pets / second widget:** leaning in is the measured diluting choice.
- **Classes:** no lean from the widget; lean comes from the captains' class skills (set 1 → Lancers; set 3 → Marksmen).
- **What survives of "lean in":** concentrate effects ACROSS piles and across the two stats of a pair (they multiply);
  spread them WITHIN a pile (they add); behind a fully absorbing shield, concentrate bursts in time.

## Appendix: red-team log
- Round 1 (`HYPOTHESIS_v1.md` attacked): 8 attacks; conceded 7 (widget side-wide, backline order, offense classes, cut
  form a bet, pooling scope, special-pile dilution, labels); held P1 / P2.
- Round 2 (`ROUND2_RESPONSE.md`): ALIGNED ON CORE with six amendments (maximin label, enemy buffs in the signed sum,
  bursts-vs-shields narrowed, Marksmen / Lancers by the enemy's Lancer share, special pile per role, timed-copy level
  caveat); frozen tests for the pooling-scope ladder, 7a, 7c.
- Round 3 (`PER_SET_DRAFT_v1.md` attacked; `redteam/ROUND3_TABLES.md`): ten corrections to the draft's piles; the
  Gregory / Philly finding; formation per set; the recommended fours above.
- Final round: ALIGNED, with the one-flag-per-pile rule, Reina treated as OPEN, and "the four follows the formation"
  (all three folded into sections 4 and 5).
- Re-running the evidence (`redteam/README.md`): run each script from its own folder with PYTHONPATH set to the repo
  root; `rt09b_tables.py` generates the tables; `rt06_rank*.out.txt` are empty because those runs were stopped at their
  60-minute limit; `rt06_results.json` predates the one-status fix (its single values stand; Gwen's X1 values are the
  rt09b ones).

## 8. Correction (2026-10-07, evening): the rally formation line is withdrawn

The owner objected: "a 6-4-0 Viveca rally doesn't even make sense because marksman kills infantry and you need marksman to
wind down the enemy's defensive formation"; real garrison hits are double or triple rallies, "so you almost certainly need
to bring marksman into a rally". He is right, for two reasons the model got wrong:

1. **The ambush vanished against a side with no Marksmen.** In `rt06_model.race()` the enemy Lancers' ambush landed only
   while the struck side still had Marksmen (`A["M"] > eps`), so a 0-Marksmen rally made the enemy's ambush disappear.
   RAW_07 (the owner's garrison, 70.7 % Infantry / 29.3 % Lancers / 0 Marksmen) contradicts that: the attacker's
   Ambusher killed 12,584 in 7 procs (1,798 per trigger, inside the 693-7,677 per-trigger range of the 13 rows where
   Marksmen stand). The engine's default (Stage 8R / R4, eval condition 1) is now: the ambush strikes the REARMOST
   standing class (ASSUMED; branches `front`, `none`).
2. **A single race to the wipe** was the objective. Multi-rally sequencing (the garrison's survivors fight the next
   rally) was not modelled.

### Re-run (`recheck/`, model-based, captains only, divisor reading, X1; `shape_summary.txt`, `multirally.out.txt`)
Robust break-even B (best worst case over the four garrison shapes); higher is better.

| Set, scope | `none` (the original) | `rearmost` (engine default) | `front` |
|---|---|---|---|
| 1 rally, per class | 6-4-0 0.638; 5-1-4 0.556 | 5-5-0 0.615; 6-4-0 0.608; 5-4-1 0.600; 5-1-4 0.555 | 6-4-0 0.620; 5-3-2 0.598 |
| 1 rally, per side | 6-4-0 0.736; 5-1-4 0.539 | 4-6-0 0.742; 4-5-1 0.715; 6-4-0 0.570 (16th of 44) | 5-5-0 = 6-4-0 0.714 |
| 2 rally, per class | 6-2-2 0.538; 6-4-0 0.535 | 6-2-2 0.538; 5-1-4 0.513; 6-4-0 0.497 | 6-2-2 0.538 |
| 2 rally, per side | 6-4-0 0.647 | 4-6-0 0.598; 5-1-4 0.503; 6-4-0 0.473 | 6-4-0 0.622 |
| 3 garrison, per class / side | 5-1-4 0.770 / 4-0-6 0.760 | 5-1-4 0.787 / 4-0-6 0.757 | 5-1-4 0.787 / 4-0-6 0.760 |

With Marksmen standing the three rules agree to 0.001, and `none` reproduces `rt07a_results.json` exactly (1,056 cells).
Multi-rally (k identical rallies in sequence, garrison survivors carried over, B = 1.0 / 1.5 / 2.0): under `rearmost`
Marksmen-including shapes wind the garrison down fastest in three of the four rally cells (set 1 per side: 4-3-3 leaves
0.29 of an equal-size garrison after two rallies against 0.44 for 6-4-0; set 2 per side 4-3-3 0.46 against 0.61; set 2
per class 5-2-3 0.48 against 0.55); set 1 per class is a tie within 0.005. Under `none` / `front` 6-4-0 still winds down
fastest, and the k = 1 and k = 2 / 3 answers coincide. At B = 2.0 no shape wipes the garrison within three rallies.

### What the model still omits (why it under-rates Marksmen)
- Every troop proc. At the owner's FC level these favour Marksmen: Crystal Gunpowder (x1.5 on 20-30 % of attacks), Volley
  (a second attack on 10 %), Flame Charge (+4-6 % Attack): roughly +25-35 % Marksman output against +10-15 % for Lancers
  (Crystal Lance). Lancers' Ambusher is the only proc the model has.
- T1 class ratios (+-12 %) used at T11; equal panels; a static kit; pooling scope unmeasured (the ladder in section 5).
- Under `none` the ambush also disappears mid-battle once the struck side's Marksmen die (a second instance of the same
  artefact; `rearmost` removes it).
The gaps between the Marksmen-including shapes (a few per cent) are smaller than these uncertainties, so the model has no
measured basis for a Marksmen-free rally, and the owner's reasons are contradicted by nothing measured.

### Corrected verdict
- Infantry 50-65 % as the wall in every variant.
- **Rallies keep Marksmen.** The Lancer share follows the captains' Lancer skills (Ursar S3; Dominic S2 if it fires) and the
  enemy's Marksmen share (the target of the own ambush). Between 5-1-4, 5-2-3 and 4-3-3 the model cannot choose; the
  pooling-scope ladder decides spread versus lean.
- Set 3 garrison: Marksmen-heavy (around 5-1-4) in every variant; 6-4-0 is its worst shape in every variant.
- "The four follows the formation": with 6-4-0 withdrawn, set 1's four is the 5-1-4 four (Gregory, Philly, Jessie,
  Ligeia); Gisela drops out. Sets 2 and 3 unchanged (section 4).
- Principles A-E (section 3) do not depend on the formation and stand; the owner confirmed the widget premise (all three
  classes; joiner widgets never apply).

### Owner questions added
- RAW_07: did the garrison really field zero Marksmen (Bradley recorded as the Marksman lead hero)?
- Do consecutive rallies fight the garrison's survivors of the previous rally (the multi-rally model assumes so)?

## 9. Owner challenge (2026-10-07, late): Attack vs Lethality as two damage channels

The owner sent WoS customer-support texts (GAME_RULES 6v): Attack damage is reduced by the target's Defense; Lethality is
"true damage" that ignores Defense, "often attached to specific skills"; he reads skill damage as Lethality-driven and
therefore disputes principle A ("the widget's stat is irrelevant to the skill's stat"). Resolution:
- Under that two-channel reading his intuition is RIGHT: a Lethality widget would amplify only a Lethality skill's gain
  (0.25 x 1.15), so widget direction and skill stat would interact. Under the product law they do not.
- For NORMAL attacks the lab decided this in July (GAME_RULES 6m, 6o, the Gatot ladders): Lethality moves normal kills
  one-for-one with no damage skill present, Attack and Lethality each have exponent +1 and Defense -1 on the clock, and
  Defense cuts divide all output. The two-channel reading would need the two elasticities to add to ~1 and Defense to
  spare the Lethality share. Principle A stands for normal damage, as a MEASURED result.
- For hero DAMAGE PACKETS it is OPEN (T4; engine assumption = the law). Stake bounded by the packets' share of output
  (skill-attributed kills ~7-20 % of casualties in the real reports). Decisive test T4c (GAME_RULES 6v). Provisional
  tie-break for burst-heavy captains (Aisling S2 / S3, Ursar S3, Viveca S2): Lethality over Attack when the piles are
  otherwise equal. The widget still does not enter (different pile, 6t).

**Measured the same evening (GAME_RULES 6v, result):** the owner fought a 12-battle ladder (Lethality / Attack / damage
joiners at level 1 on a Gatot clock with Aisling's S3 burst as the Kills row). The +5 % and +10 % rungs are byte-identical
across the three stats (21 turns / 57 kills; 21 / 53), the +15 % Lethality and damage rungs too (20 / 56); the burst's
Lethality exponent is 1.08-1.10 [0.98, 1.19]. The product law holds for the burst as well, so principle A stands for
bursts too and the provisional "tie-break to Lethality" is withdrawn. The one deviating row (R07, 3 x Seo-yoon, 18 / 50)
is +25 % Attack (nanomart's Seo-yoon is level 3, owner-confirmed 2026-10-08) and fits the product law exactly: the
burst scales with Attack with exponent 1.00. Reading A (two channels) is rejected; Reading B (product) is measured.

## 10. Owner questions on the fours (2026-10-08) and the answers from the single-flag table (section 4)

Gains are ln break-even (divisor reading / signed reading); one skill level is worth ~0.025; the top tier is flat.
- **Why Gregory / Philly beside Viveca's Attack +25 (sets 1, 2)?** Their Attack +15 is diluted to x1.12, but their Defense +10
  lands on an EMPTY pile for all three classes (x1.10) and Defense counts twice: the wall and the ambushed Marksmen. Together
  +0.139, against Hank +0.120 in set 1 (Ursar's Lan + MM Lethality dilutes him to x1.19) and +0.149 in set 2 (empty pile,
  which is why Hank IS in set 2's four). The second of the pair (Philly after Gregory) drops to ~+0.12 (one-flag-per-pile),
  so the fourth slot is a toss-up between Philly, Nora (+0.129), Fred / Cara / Lloyd (+0.122 / +0.149) and, in set 1, Hank.
- **Why Ligeia rather than Fred?** The game gives the cut skills 20 points and the buffs 25 at level 5: enemy Defense -25
  (Ligeia) = x1.25 on our output, enemy Lethality -20 (Fred, Cara, Lloyd) = x1.20 on their output. Both land on empty enemy
  piles beside Seigel; Fred is 1-2 % behind and robust under both readings (+0.122 / +0.149): a fine fourth.
- **Why not Nora in set 1?** +0.129 against the four's weakest +0.135: 0.6 % apart. Her rows cover Infantry + Marksmen only,
  and Ursar's kit (S3 Lancer burst, S2 Lan + MM Lethality) pushes set 1's output to the Lancers, which she does not touch.
  In set 3 (Marksmen-heavy) she edges Ligeia under the divisor (+0.131 vs +0.122) and is the stated alternative; her
  copies stack (two Noras in a 4-0-6).
- **Why not Gatot in set 3?** Infantry Defense +30 = +0.111, the lowest of the tier: Estrella S2 already gives Defense +10
  (x1.273 instead of x1.30), the wall's damage-taken pile is 0.50 (Seigel S3 + Estrella S3), the garrison's problem is
  killing, not holding, and his Golden Guard is flagged scope OWN (may cover only his own march; Gisela's is side-wide).
- **Why not Ling Xue / Elif (enemy Attack cuts) in set 3?** Seigel S2 already cuts enemy Lancer / Marksman Attack by 35 %,
  so a second Attack cut is diluted to x1.15-x1.19 under the divisor (+0.097 / +0.114) but is the BEST flag under the
  signed sum (+0.215-+0.247). It is the Test-E bet, not a safe pick.
- **Rule that survives all of this:** within the top tier bring the flag you own at the HIGHEST level; a level-3 Fred loses
  to a level-5 Philly and a level-5 Fred beats a level-3 Philly.

## 11. Final re-run (2026-10-08): the owner's enemy assumptions, the S4 softener, level-5 flags, troop procs on

MODEL-BASED (`final/`: `fmodel.py` reproduces rt06 exactly; `FINAL_TABLES.md`, `results_*.json`, `singles_*.csv`). Owner
inputs: S1 / S2 / S4 fight the owner's S3 garrison (Seigel / Estrella / Aisling + Hank, Gregory, Philly, Ligeia at L5;
shapes 5-1-4, 4-0-6, 5-2-3); S3 fights the owner's S1 rally (Gregory, Philly, Jessie, Ligeia; 5-1-4, 4-3-3) and S2 rally
(Hank, Gregory, Ligeia, Philly; 5-1-4, 5-2-3); all flags level 5. PRIMARY case = troop-proc expected values on both
sides (Marksmen x1.33, Lancers x1.15 and damage taken x0.925, Infantry toughness x1.06 and x1.10 against Lancer hits;
ASSUMED expected values of the catalog / STAGE7A streams). Robust = worst case over enemy variants and both pooling
scopes; divisor reading first, signed second; one skill level ~0.025. Dominic S2 at 0.6 and at 0 give the same fours.

| Set | Shape | Four (robust) | Robust gain div / signed | Equal alternatives (within one skill level) |
|---|---|---|---|---|
| S1 rally Seigel / Ursar / Viveca | 5-1-4 | Gisela, Gregory, Ligeia, Nora | +0.559 / +0.770 | Reina for Gregory (+0.003 div, -0.056 signed); Jessie, Mia, Gatot, Seo-yoon for the 4th slot within 0.005 |
| S2 rally Seigel / Dominic / Viveca | 5-1-4 | Gisela, Hank, Ligeia, Gregory | +0.580 / +0.755 | Mia, Gatot, Eleonora, Cara, Hendrik, Hervor, Seo-yoon, Nora for the 4th slot within 0.005 |
| S3 garrison Seigel / Estrella / Aisling | 5-1-4 (per class) / 5-0-5 (per side) | Hank, Seo-yoon, Gisela, Nora | +0.546 / +0.727 | Gregory for Seo-yoon (-0.002); the section-4 four Hank, Gregory, Philly, Ligeia is +0.536 / +0.806 and best under the signed sum |
| S4 softener Hank / Dominic / Viveca | 5-1-4 (6-1-3 within 0.013) | Mia (fixed) + Gisela, Eleonora, Ligeia | +0.665 / +0.840 in ln(enemy Infantry killed), about x1.9 over captains + Mia | Elif for Eleonora or Ligeia (-0.002) |

Why these (marginal gains, divisor / signed): S1: Gisela +0.142 / +0.240 (the Defense pile is empty and the enemy's Ligeia
cuts our Defense: under the signed sum a buff where the enemy cuts is worth most), Gregory +0.127 / +0.187 (Defense +10
on the empty pile; Attack +15 diluted by Viveca), Ligeia +0.135 / +0.163 (the kit's only Defense cut is Ursar S2, half the
time), Nora +0.143 / +0.142 (the Marksmen carry the x1.33 procs; her Inf + MM rows cover the wall and the dealers).
S2: Hank +0.149 (empty Lethality pile), Ligeia +0.149 (no Defense cut in the kit), Gisela +0.143 / +0.241, Gregory
+0.127 / +0.186. S3: Hank +0.149, Seo-yoon +0.131 / +0.246 (Attack pile holds only Estrella's +15 against Seigel's -20
Infantry penalty), Gisela +0.138 / +0.204, Nora +0.128 (Aisling's Marksmen). S4: Gisela +0.223 / +0.406, Eleonora +0.220,
Ligeia +0.220 / +0.211: the softener kills more Infantry by LIVING LONGER (all-defensive Mia + Gisela + Eleonora + Elif kills
0.225 of its size in enemy Infantry; all-offensive Mia + Ligeia + Hervor + Seo-yoon 0.208; defensive flags about double
its life); Ligeia / Hendrik is the one offensive flag that pays.

Owner-named heroes, single-flag robust gain (divisor; S4 in ln kills): Wu Ming .100 / .091 / .088 / .151; Ahmose .087 /
.078 / .078 / .125; Karol .096 / .087 / .089 / .146; Hector .079 / .073 / .074 / .119; Xura catalog reading (enemy damage
dealt -20) .122 / .122 / .114 / .165, wording reading (own damage taken -20) = Karol; Mia .125 / .126 / .108 / fixed;
Reina pooled with damage dealt .143 / .112 / .112 / .165 (own pool, OPEN: .153 / .154 / .139 / .234); Gwen all-enemy
(OPEN) .134 / .122 / .149 / .163, else 0; Renee (OPEN) .043 / .035 / .037 / .043; Gordon (OPEN) .024 / .020 / .037 / .027.
Why the damage-taken cutters (Wu Ming, Ahmose, Karol, Hector, Xura-as-wording) sit at +0.08-0.10: Seigel S3 (+ Viveca S3 /
Dominic S3 / Estrella S3) already fill the Infantry damage-taken pile, so a further cut is diluted, while the DEFENSE pile is
empty: protect through Defense (Gisela, Gregory / Philly), not through another damage-taken cut. Why Renee and Gordon are
small: Lancer-scoped bursts in a 5-1-4 shape act on 10 % of the troops; Dominic S2 on or off does not change it.

Sequences (size-1 rallies, garrison survivors carried over, no healing; ASSUMED): S4 then S1 at B = 1.5 leaves 0.64 / 0.43
of the garrison (worst / best) with no wipe in 6 cases; S1 then S1 leaves 0.59 / 0.00 and wipes 1 of 6; S1 alone 0.79 / 0.72.
A softener of equal troop quality does not finish a garrison a full rally cannot; a second full rally does more. If the
softener uses troops that would not otherwise fight, its ~0.23-0.28 x size in enemy Infantry kills is a bonus. S3 at
B = 1.0 beats the first rally with 0.50-0.67 left and loses to the second in all 8 cases.

Procs on vs off: the fours change only in S1 (no-proc: Gisela, Jessie, Ligeia, Gregory) and S3 (no-proc: Hank, Gregory,
Nora, Philly); the robust shapes move S1 from 5-3-2 / 5-5-0 (no procs) to 5-1-4 and the softener from 6-1-3 to 5-1-4.
Enemy change vs section 4: Gisela enters S1 and S2 because the owner's S3 garrison is all offense with a Defense cut.

Still outside the model: the Gatot shield, T12 skills, panels other than the owner's own, healing / reinforcement between
rallies, the real proc variance (about one skill level). OPEN rows used only in the OPEN tier.

## 12. Owner constraint (2026-10-08): no Defense / Health flags on rallies; "conventional" fours

The owner will not field Gisela / Gatot or Eleonora / Patrick on rallies (rarely done, frowned upon), finds Gregory odd,
and asks for Hank in S1. Re-read of the single-flag tables (`final/singles_*_proc.csv`, procs on, robust divisor / signed):
- A rally's total damage before it dies is rate x lifetime, so a +25 % Health flag and a +25 % Lethality flag are worth the
  same to a suicide rally in principle; the model's defensive edge (0.01-0.03 in ln B, under one or two skill levels under
  the divisor reading) comes from the game's points (Gisela +30 vs +25) and from the enemy garrison's Ligeia cutting our
  Defense (the signed-sum reading makes a Defense buff worth +0.28 there: Test E decides whether that is real).
- Hank in S1: +0.119 against Gregory +0.139, Mia +0.125, Seo-yoon / Fred +0.122: within one skill level. Ursar S2 (Lancer +
  Marksman Lethality +30 %, modelled as permanent) dilutes him; if the buff is really on half the time he is +0.13-0.14.
Conventional fours (offensive buffs, enemy cuts, Nora and Mia allowed; one flag per pile), with the loss against the model
optimum:

| Set | Conventional four | Sum of gains div / signed | Model optimum (section 11) | Loss div / signed |
|---|---|---|---|---|
| S1 5-1-4 | Reina (or Jessie), Nora, Ligeia, Hank | +0.540 / +0.568 | Gisela, Gregory, Ligeia, Nora +0.559 / +0.770 | 0.02 / 0.20 |
| S1 alt | Reina (or Jessie), Nora, Ligeia, Mia | +0.546 / +0.574 | | 0.01 / 0.20 |
| S2 5-1-4 | Hank, Ligeia, Mia, Seo-yoon | +0.546 / +0.579 | Gisela, Hank, Ligeia, Gregory +0.580 / +0.755 | 0.03 / 0.18 |
| S3 garrison | unchanged (defensive flags are normal in a garrison) | | Hank, Seo-yoon, Gisela, Nora +0.546 / +0.727 | - |
| S4 softener | Mia + Ligeia, Elif, Seo-yoon (or Hervor) | +0.620 / +0.642 | Mia + Gisela, Eleonora, Ligeia +0.665 / +0.840 | 0.045 / 0.20 (about 4-5 % fewer Infantry kills) |
| S4 without Elif | Mia + Ligeia, Seo-yoon, Hervor | +0.581 / +0.625 | | 0.08 (about 8 % fewer kills) |

Sums of single-flag gains (different piles: no dilution); greedy totals differ by < 0.02. Verdict: the conventional fours
cost about one skill level under the divisor reading and are a legitimate choice; the 0.2 loss under the signed reading is
the Test-E question, the one lab test that would justify Gisela on a rally.

**Addendum (owner, 2026-10-08): Reina vs Jessie, and one four for S1 and S2.**
- Reina's +30 % is NORMAL-attack damage; Jessie's +25 % is all damage dealt (the ladder showed a damage-dealt flag moves a
  burst one-for-one; a Reina rung has not been fought, and the game credits bursts to the skill's Kills row, so the natural
  reading is that Reina does not reach them). Break-even: Reina wins while skill-credited damage is under about one sixth of
  the side's damage (0.30 x (1 - b) = 0.25 -> b = 1/6; the same 1/6 with Dominic's +20 in the pile). The real reports put
  skill-credited kills at 7-20 % of casualties, so S1 / S2 sit on the line and Aisling's S3 is clearly above it: Jessie-type
  for burst-heavy captains, Reina for normal-hit captains, Jessie if one rule is wanted (never worse by more than 5 points).
  One-battle test: the Lethality-ladder instrument with Reina as the joiner, reading the S3 Kills row.
- One conventional four for both rallies (max-min over S1 and S2, one flag per pile): **Hank, Ligeia, Mia, Nora** = S1
  +0.522 / +0.550, S2 +0.545 / +0.538 (vs each set's own conventional best +0.546 / +0.546): S1 gives up one skill level, S2
  nothing. Same 5-1-4 shape in both, so the rally differs only by its captain.

**Addendum 2 (owner, 2026-10-08): Jessie vs Gwen; Sergey / Walis Bokan / Karol / Fred for S3; the owner's shared four.**
- Jessie (+25 % own damage dealt, all damage) and Gwen (+25 % damage taken by the target, row OPEN) are the same size but
  in different piles: Jessie sits in the own damage-dealt pile beside Dominic S1 / S3 and Viveca S3 (diluted in S2 / S4),
  Gwen in the enemy damage-taken pile (empty, multiplies everything) IF her row is all-enemy and permanent; if it is the one
  struck unit she is worth nothing at army scale. Test: a three-rung damage-flag ladder on the Lethality instrument (Jessie,
  Gwen, Reina as the joiner), reading the clock AND the Aisling S3 Kills row: Jessie moves both; Gwen moves both (all-enemy)
  or neither (one unit); Reina moves the clock and, if normal-only, not the Kills row.
- S3 candidates by pile (procs on, robust divisor / signed): Fred enemy Lethality -20 % (enemy-stat pile, empty) +0.121 /
  +0.114; Walis Bokan enemy damage dealt -20 % (enemy damage-dealt pile, empty; the catalog row reads "Lumak Bokan")
  +0.114; Karol = Sergey own damage taken -20 % (own damage-taken pile, filled by Seigel S3 + Estrella S3 on the Infantry)
  +0.089. Fred + Walis may be run together (different piles). Conventional S3 four without Gisela / Nora: Hank, Seo-yoon,
  Fred, Walis Bokan +0.515 (model optimum +0.546).
- Owner's shared four Hendrik, Mia, Hank, Jessie: S1 +0.518 (best conventional +0.546), S2 +0.533 (+0.546): one skill level
  or less. In S4 Hank is a captain (use Hervor) and Jessie is diluted by Dominic's two damage rows (+0.156): Mia + Hendrik,
  Hervor, Elif (+0.219) or Seo-yoon (+0.180) is better than Jessie there. Nora withdrawn from the shared four at the owner's
  request (her rows duplicate Dominic S3 in S2 / S4; S1 +0.143 -> Jessie +0.139 is a wash).

**Addendum 3 (2026-10-08, G01 / G02):** Gwen's row is MEASURED permanent and whole-stack (the clock moved by her full
10 %), so she leaves the OPEN tier: at level 5 a side-wide x1.25 in a pile nobody else fills, better than Jessie where
Dominic's rows dilute the damage-dealt pile (S2, S4) and equal in S1. Burst reach suggested (52 vs 48), confirmation rung
named in GAME_RULES 6v. Shared conventional four for S1 / S2: Hendrik, Mia, Hank, Gwen; S4: Mia, Hendrik, Hervor, Gwen or
Elif.

**Addendum 4 (2026-10-08, G04 / G05):** Reina is normal-attack only (burst x1.000 under +25 %; copies add) and Jessie /
Jasser / Gwen all reach the burst (x1.206 in one battle) -- the Reina-vs-Jessie rule in Addendum 2 is MEASURED. Gwen's
own-pile reading is consistent (57 vs 56.6 for the same-pile reading: not separable). Shared conventional four for S1 / S2
stays Hendrik, Mia, Hank, Gwen; Reina only for captains whose skill-credited damage is under one sixth of output.

**Addendum 5 (2026-10-09, the 1033-turn instrument, GAME_RULES 6v):** Gwen and Jasser are separate piles (product,
MEASURED): the shared four Hendrik, Mia, Hank, Gwen keeps Gwen at her full x1.25 beside any damage-dealt flag. Sonya's
"Damage +20 %" adds into the captain's extra-damage rows (x1.14-1.17 beside Aisling; ~x1.20 beside a captain with no
bursts): below Jasser / Jessie beside burst captains. Wayne L3 is a separate x1.13-1.15 (level 5 would be ~x1.25 by the
text, 100 % every 4 turns: OPEN until fought). All damage multipliers over-deliver ~1.5 % on the clock (open structural
item; ratios between flags unaffected).

## 13. The owner's table, redone (2026-10-10): one factor per hero for target damage taken, Wayne and Mia as the lab reads them

MODEL-BASED (`final/update_20261010.py`, `final/make_table_20261010.py` -> `final/JOINER_TABLE_2026-10-10.md`, singles in
`final/singles_S*_20261010_product_proc.csv`). Changes against section 11: (1) target-damage-taken rows are one factor per
hero (`fmodel.AMP_FORM = "product"`, cfg key `ampform`): Gwen x Mia is a MEASURED product (M06), the captains' riders (Ursar
S3, Dominic S2, Hank S3) are ASSUMED to behave the same; the 2026-10-08 additive pile under-credited Gwen beside those
captains (S2 0.122 -> 0.149, S4 0.163 -> 0.221). (2) Wayne level 5 = an own-pool x1.25 on normal damage, bursts untouched
(MEASURED at levels 3 / 4, level 5 by the text): 0.130 / 0.130 / 0.117 / 0.193 against the old flattened row's 0.099 /
0.100 / 0.087 / 0.153. (3) Mia level 5 = the target curse at its face average x1.25 on all damage, bursts included
(MEASURED M06 / M07): 0.149 in S1-S3 against the per-attack row's 0.125 / 0.126 / 0.108; the fixed softener Mia uses the
same encoding. Every undiluted 25-point flag reads 0.149 (x1.25 on the side); the table shows gains as percent
(e^gain - 1) and keeps the signed reading in a separate table.

Fours (gain over the captains alone, main / second reading, percent):
- S1 rally: Gwen, Mia, Hendrik + Reina 78 / 83 = Nora 78 / 83 = Jessie 77 / 82 > Wayne L5 76 / 81 > Hank 74 / 79 (Ursar S2
  dilutes Lethality). The 2026-10-08 defensive optimum Gisela, Gregory, Ligeia, Nora is 75 / 116 (Test E question).
- S2 rally: Gwen, Mia, Hendrik, Hank 81 / 80 (Dominic dilutes Jessie: 74 / 73); Wayne L5 78 / 77.
- One shared rally four for S1 and S2: **Gwen, Mia, Hendrik, Hank** (S1 gives up 4 points, under two skill levels; S2 best).
  Blanchette and Hervor are Hank's skill; Jessie is the S1-only alternative.
- S3 garrison: Hank, Gwen, Gisela, Mia 79 / 92; Hank, Gwen, Mia, Seo-yoon 78 / 100; Hank, Gwen, Gisela, Seo-yoon 76 / 111
  (best under the second reading); the owner's Gisela, Nora, Elif, Hendrik 65 / 99 (Elif diluted by Seigel S2, Hendrik by
  Estrella S1, Nora by Aisling S1 and Seigel S3: about three skill levels under the main reading), with Ling Xue 62 / 93.
- S4 softener (percent more enemy Infantry killed): Mia + Hendrik, Gwen, Elif 94 / 87; Mia + Hendrik, Gwen, Wayne L5 89 / 87;
  Mia + Hendrik, Gwen, Hervor 86 / 85; the defensive Mia + Gisela, Eleonora, Ligeia 95 / 132 (rally rule excludes it).
Elif vs Ling Xue: the catalog has 25 vs 20 points at level 5 (the owner says they are equal in game: to confirm on the
screen; if equal, Ling Xue takes Elif's row).

**Section 13 addendum (2026-10-10, owner question): Sonya's pile.** The table's first cut put Sonya "as Jessie". The evidence
is split and the two readings are now both in the table (`final/sonya_readings_20261010.py`, Table 3b): reading A (M01,
level 4 alone, burst 1.153 = (1.04 + 0.16) / 1.04) = Jessie's damage-dealt pile at 20 points, diluted by Dominic: 12 / 9 /
10 / 14 percent; reading B (G06, level 5 beside Hendrik, burst 1.142 = (1.34 + 0.20) / 1.34) = the captain's extra-damage
pile, the lab engine's current encoding (3791ac4), separate from Jessie and undiluted beside captains without kill-dash
rows: 13 / 13 / 13 / 20 percent (S3 an upper bound: beside Aisling's kill-dash rows she read 1.142 on the burst). Gwen is a
third pile under either reading (product with Jasser, G03). Decider: a level-5 Sonya alone on the 13-troop instrument.

**Section 13 addendum 2 (2026-10-10, owner review): corrections from the audit of the table against the lab record.**
- Ursar vs Dominic (section 13 / `final/captain_compare_20261010.py`): the first run let each captain's own generation block
  (Ursar Gen 16, Dominic Gen 14) onto the Lancer class, against the owner's "stats aside". Re-run with both on one block
  (`SAME_GEN=15`, `results_captain_compare_20261010_gen15.json`): Ursar still ahead, by less. Main reading, 5-1-4, Dominic's
  Lancer row active: captains only +4.8 percent (was 6.4); with Gwen, Mia, Hendrik, Hank-type +0.3 (was 1.8: a tie); with
  Jessie +6.5 (was 8.0); beside Hank and Viveca +4.8 / +1.3 / +6.3. With the Lancer row off: +7.3 / +2.7 / +9.0. About
  1.5 points of the earlier lead were Ursar's Gen-16 Lancers. Ursar S2's two-turn cadence is corroborated (Lab Rat report:
  139 triggers against 138 predicted), so the always-on Lethality is supported, not merely assumed.
- Sonya: the main table now shows reading B (the engine's encoding and the better joint fit; max miss 3 percent against 4
  for A). The two battles reconcile if one recorded Sonya level is off by one (G06 at level 4 -> A fits both; M01 at level
  5 -> B fits both): the owner is asked to check both reports' Sonya levels (OCR rule) before the decider battle.
- Xura: the catalog's enemy damage-dealt reading (Walis Bokan's pile) and the wording's own damage-taken reading (Karol's
  pile) were shown as one row; now two readings (13 / 13 / 12 / 18 against 10 / 9 / 9 / 16), catalog reading main, Note 10.
- Flora: shown as "fixed" in S4 although she is not in the softener; now her own row (16 / 16 / 16 / 25, the S4 value under
  the ASSUMED separate-factor reading beside Mia; zero if the two curses share one status).
- Ahmose: "one attack in four" corrected to the measured five-turn cadence. Labels upgraded where the lab had measured the
  kind on another hero (Nora copies, Gatot S1 in the skill pile and Royal Legion as a divisor from M05, Wu Ming ladder);
  Hendrik's note now says that adding two heroes' cuts inside one divisor is the model's assumption. Jessie's S2 overlap
  adds Viveca S3. Numbers in Table 3 unchanged except Sonya's main row.
- Garrison verdict nuance: under the second reading the owner's Gisela, Nora, Elif, Hendrik (99) beats Hank, Gwen, Gisela,
  Mia (92); on the robust rule (worse of the two readings) Hank, Gwen, Gisela, Mia (79 / 92) and Hank, Gwen, Gisela,
  Seo-yoon (76 / 111) both beat it (65 / 99).

**Section 13 addendum 3 (2026-10-10, Test E fought): the second reading is retired.** The owner fought the pair on the
Gatot-free attacker with its own baseline (`wos_sim/data/experiments/TestE_Hendrik_2026-10-10/`, E02 no joiner 249 turns,
E03 Hendrik L4 207 turns; Aisling S3 236 kills in both, 83 -> 69 firings): Hendrik = x1.2029 on the clock and on the burst.
The divisor predicts 1.20, the signed subtraction 1.25 (no hero Defense row on the target). With M02 (Golden Guard +12 on the
target: 1.199 against 1.20 / 1.217) the divide rule is MEASURED on two pile states and the signed reading is REJECTED. The
joiner tables now show one reading; the "Test E question" behind Gisela on a rally is closed in favour of the owner's rule
(a Defense flag on a rally is worth what Table 3 says, 17 percent in S1 / S2, not 32). Shield vs exponent is settled the
same day: with no shield the clock ratio equals the burst ratio exactly, so the 1.5 percent clock over-delivery of the
earlier rungs was the attacker's Gatot shield (flat absorb), not an exponent. The Vulcanus True Strike reading "additive
with Golden Guard" (2026-10-01, shield-amplified) is superseded. Sonya: the two Sonyas were different heroes (A A Ron's,
heading level 5, G06 at 00:22:22 on 9 October; TaMouThee's, heading level 4, M01 at 23:09:04 the same day): the owner is
asked to read both heroes' Skill 1 level on their hero screens; if both stand, the decider battle (a level-5 Sonya alone
against its own baseline, burst 1.19 for reading A against 1.15 for reading B) remains.

**Section 13 addendum 4 (2026-10-10, afternoon): Sonya resolved as a charm-pile flag; the Sonya decider; Ahmose cell spelled out.**
The owner fought the Sonya decider on the Gatot-free attacker against its own baseline E02 (A A Ron's Sonya L5 alone 1.122 /
1.084 clock / burst; L5 + TaMouThee's Hendrik L4 1.346 / 1.309 = 1.119 / 1.088 after Hendrik; TaMouThee's Sonya L4 alone
1.102 / 1.088) and sent the specials popup ("No Special Stats Bonuses"), Jasser L5 and Gwen L4 skill screens. No reading
survives: on 9 October the same heroes delivered 1.186 (L5) and 1.149 (L4) with every hero row unchanged since; only the
captain's chief gear and charms changed. One pile size per day fits all four clocks (0.075 on the 9th from both batches;
0.57-0.68 today), its growth equals the +53.2 Marksman Lethality points of the charm upgrade, and the two sizes reproduce
the garrison's 1.518 speed-up between the days (1.49; a one-pile panel gives 1.085). Reading C (GAME_RULES 6v): the panel
sums sources, the battle composes charm Lethality as its own multiplicative sub-pile, Sonya adds into it: diluted by the
captain's charms, full 1.20 beside a captain with none. SUPPORTED; controls (Jasser alone, a Lethality flag alone, Gwen
alone, Sonya + Lethality flag) requested; engine mismatch (one-pile panel folding) noted for the builder. Table: Sonya's
main cell = reading C run as an own x1.12 (8 / 8 / 8 / 12 percent); Table 3b shows A, B, C. Overlap cells no longer use
"as X" shorthand (the owner read "Ahmose as Wu Ming" as "the same skill"); Note 11 states Ahmose's measured kit (divisor,
5-turn cadence, one status across copies, the pause) and why he is 8 percent beside Seigel S3 and Estrella S3 in S3.

**Section 13 addendum 5 (2026-10-10, later): pets, not charms; Blanchette full value; Sonya inferior to Gwen.** The owner's
upgrade was pets (charm screens identical on both days; Pet Stat Bonuses: Marksman Lethality +110.82 %). Sonya's pile
(0.075 -> 0.60) is one component of the pet Lethality bonus, not the whole of it (0.576 -> 1.108): identity OPEN. Blanchette
L5 beside Gwen L4 on the E02 setup: 166 / 55 / 238 -> Blanchette = 1.247 clock / 1.265 burst after Gwen, i.e. the full
1.25: hero Lethality rows have their own pile, undiluted by pets; the table's stat flags stand. Verdict: Sonya at best
equals a level-4 Gwen and is below Gwen L5 (1.25), Jessie (1.24 beside Aisling) and any Lethality flag (1.25); she stays
out of every four. Table: Sonya's row reads "pet component" instead of "charm"; numbers unchanged (8 / 8 / 8 / 12).
