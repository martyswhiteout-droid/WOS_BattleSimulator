# Red team round 3 — full tables (2026-10-07)

**Every ranking number here is MODEL-BASED (`rt06_model.py`), not an engine result.**

What the model contains:
- **Cells and fighting.** The frozen T1 K cells (class ratios are T1 bookkeeping, ±12 %), equal tiers on both sides, absorption Infantry → Lancers → Marksmen, and simultaneous fire.
- **Pooling.** Rule C, scoped per stack or per side.
- **Lancer ambush.** The owner's reading: an extra packet with p 0.2, carrying the Lancers' normal-damage multiplier.
- **How skills combine.**
  - Stat skills: one pile per stat (X1, measured).
  - Damage-dealt increases and "target takes more": one pile (X1) or one pool per skill (X2). Copies of one skill always add.
  - Own damage-taken cuts and the enemy's damage-dealt cuts: one pooled divisor each.
  - Stat cuts: either a divisor, or a signed sum with a 0.4 floor (Test E).
  - Bursts and extra-damage packets: their own term, multiplied by damage dealt.
  - Per-attack hits: copies share one status, 1 − (1 − p)^k.
  - Timed and chance rows: weighted by duty, as the expectation over independent on/off states.
- **Not modelled.** No troop procs, no Gatot shield, no T12, no first-fire delay, all skills at level 5.

Assumptions and inputs:
- **Panels.** Equal on both sides apart from three things:
  - the special pile: items +20 % and pets +10 % on every stat, plus the role's widgets, plus territory +10 % Attack/Defense for the garrison;
  - each class's captain generation block, on the 2026-08-05 main-account panel (`STAT_PANELS_FORMULA.md` §3);
  - Gen 16 is PROVISIONAL.

  With exponents of 1 and symmetric panels the absolute panel level cancels. So "realistic panels" change no ranking here.
- **Enemy kit.** `GEN16_TACTICS_DESIGN.md` §3.6 line c, with its real joiners:
  - against the two rallies: garrison c = Seigel / Estrella / Aisling + Ling Xue, Gatot, Ahmose, Wu Ming;
  - against the garrison: rally c = Seigel / Ursar / Viveca + Jessie ×4.
- **Shapes.** Enemy 5-1-4, 4-3-3, 3-5-2 and 6-4-0; own shape 5-1-4.
- **Score.** The mean over the four enemy shapes of ln B (captains + joiners) − ln B (captains only).
- **How to read the numbers.** A uniform ×f on a side's whole strength moves ln B by 0.67·ln f, so ×1.25 = +0.149. Most values below therefore read as the effective strength multiplier, after dilution, class weights and the enemy's kit.
- **Dominic S2** is taken from the text (+60 % Lancer extra damage on every attack plus the +25 % rider). The army engine has the Lancer row inert; a sensitivity run with it inert is given for set 2.

## R3.1 Corrections to the draft's pile and factor tables

| # | Draft says | Corrected | Why |
|---|---|---|---|
| 1 | Set 2, one-pile Jessie: Infantry + MM ×1.185 | Infantry ×1.185, **MM ×1.172** | The MM damage-dealt pile also holds Viveca S3 +10 % (0.20 + 0.15 + 0.10 = 0.45) |
| 2 | Set 3, Edith Lancers ×1.16–1.20 | **×1.138** (one pile) – 1.20 (product) | The Lancer damage-dealt pile is Aisling S1 0.20 + Estrella S3 0.25 = 0.45, giving 1.65 / 1.45 |
| 3 | Set 2, Edith MM protection "×1.043 … recompute" | **×1.174** only | The 1.043 fragment is wrong; 1.35 / 1.15 is right |
| 4 | Set 1, enemy-Defense cutter: "signed similar" | Divisor ×1.22. Signed ×1.26 on the enemy's Infantry (Gatot +30 % and Estrella +10 % Defense absorb it), ×1.37 on their Lancers/Marksmen, **×1.44 against an enemy with no Defense skills** | Under the signed sum the target's own Defense skills are in the same sum |
| 5 | Set 1, enemy-Attack cutter: "1 − 0.85 below the floor, worth nothing" | Worth nothing only if the enemy has **no** Attack skill. Every §3.6 garrison line carries Estrella S2 (+15 %), which makes it **×1.375** (Elif −25 or Ling Xue −20; both hit the 0.4 floor). With Estrella + Bradley (line e) it is ×1.455 / ×1.333. Divisor ×1.156 / ×1.125 | The enemy's buffs sit in the signed sum (round-2 amendment C) |
| 6 | Set 2: "Dominic S2's Lancer +60 % row is INERT" | Inert in the **engine**; the **text** gives Lancers +60 % extra damage on every attack | Modelling the game, not the engine's bug. It raises set 2's Lancer share (Edith, formation) |
| 7 | Set 1: "Jessie, Jasser … ×1.25 each, copies stack (measured for Nora's damage rows)" | Jessie and Jasser are **different heroes, not copies** (reading R-l). Under X1 the second is ×1.20 (MM ×1.185); under X2 ×1.25. Nora's ladder measured her **damage-taken** rows (Nora was on the dying side), not damage dealt | `Norah_Ahmose_2026-09-29/README.md`: Norah on the defender, Gatot clock on the attacker |
| 8 | Gwen OPEN: "the text says one struck unit" | The open question is scope: ALL (+25 % on every hit's target, i.e. on all damage) vs OWN (her Marksmen's targets only) | A passive target modifier lands on every struck unit anyway |
| 9 | "Gisela-or-Gatot" | **Gisela first**. Gatot S1 reads "his Infantry's Defense"; as a joiner flag that may mean only the joiner's own march | Owner question; Gisela S1 reads "Infantry Defense" |
| 10 | Ursar S2 treated as permanent | Fine as the house convention, but R-m is open. At 1 turn in 2 the set-1 Lethality joiner is ×1.221 on Lancers/MM, not ×1.192 | `GEN16_TACTICS_DESIGN.md` R-m |

Checked and right (no change): the scopes and duties of all six captains' rows; Seigel S2's self-penalty as a divisor on Infantry Attack (the adopted reading; under signed it nets to 1.05 in sets 1–2 and 0.95 in set 3); Aisling S2's enemy damage-dealt cut at duty 1/3, needing Marksmen; the widget lists; and the factors for Hank / Hervor / Blanchette, Attack +25, Karol-type, Zinman, Cara-type, Lumak Bokan, Gisela / Gatot and Eleonora / Patrick.

## R3.2 Set 1 cutters under both cut forms (analytic, L5)

| Enemy's own Attack skills | Elif / Ursar −25, divisor | Elif / Ursar −25, signed | Ling Xue −20, divisor | Ling Xue −20, signed |
|---|---|---|---|---|
| none | ×1.156 | ×1.000 (already at the 0.4 floor) | ×1.125 | ×1.000 |
| Estrella S2 +15 (garrison lines a–e) | ×1.156 | **×1.375** | ×1.125 | **×1.375** |
| Estrella S2 + Bradley S1 +40 (line e) | ×1.156 | ×1.455 | ×1.125 | ×1.333 |
| Enemy Infantry (Seigel-led: self −20, Estrella +15, our Ursar S1 −25) | ×1.172 | ×1.556 | | |

These act on the enemy's Lancer/Marksman Attack. Our cuts there are already 0.60: Seigel S2 0.35 + Ursar S1 0.25.

## R3.3 Draft fours vs Gregory / Philly-led fours, every variant (fixed four, ln B gain: divisor / signed)

| Set and four | stack X1 (line c) | stack X2 | side X1 | stack X1 vs line a |
|---|---|---|---|---|
| Set 1 draft: Gisela, Jessie, Jasser, Cara | +0.509 / +0.572 | +0.546 / +0.607 | +0.498 / +0.562 | +0.498 / +0.524 |
| Set 1: Gregory, Philly, Jessie, Ligeia | **+0.542 / +0.693** | +0.549 / +0.699 | +0.541 / +0.691 | +0.542 / +0.627 |
| Set 1 at 6-4-0, draft | +0.555 / +0.629 | | | |
| Set 1 at 6-4-0: Gisela, Gregory, Jessie, Ligeia | **+0.573 / +0.716** | | | |
| Set 1 at 6-4-0: Renee, Gisela, Jessie, Ligeia (Renee's row OPEN) | +0.646 / +0.728 | | | |
| Set 2 draft: Gisela, Hank, Ligeia, Cara | +0.548 / +0.599 | +0.546 / +0.597 | +0.534 / +0.585 | +0.534 / +0.580 |
| Set 2: Hank, Gregory, Ligeia, Philly | **+0.562 / +0.677** | +0.562 / +0.677 | +0.562 / +0.677 | +0.562 / +0.647 |
| Set 3 draft: Gisela, Hank, Cara, Jessie | +0.502 / +0.510 | +0.531 / +0.539 | +0.487 / +0.492 | +0.510 / +0.505 |
| Set 3: Hank, Gregory, Philly, Ligeia | **+0.536 / +0.831** | +0.536 / +0.831 | +0.536 / +0.831 | +0.536 / +0.687 |

The Gregory / Philly-led fours are also flat across the four enemy shapes. Set 1, divisor: +0.542 against every shape, where the draft runs from +0.531 down to +0.479 against a 6-4-0. The draft's Infantry-only and class-tied pieces lose value against a Marksman-free enemy.

## R3.2 Selected single flags (stack, X1, own 5-1-4 unless noted; divisor / signed)

| Flag | Set 1 | Set 1 at 6-4-0 | Set 2 | Set 3 |
|---|---|---|---|---|
| Gisela / Gatot, Infantry Defense +30 | +0.128 / +0.162 | **+0.163 / +0.210** | +0.129 / +0.165 | +0.111 / +0.127 |
| Gregory / Philly, Attack +15, Defense +10 | +0.139 / +0.211 | +0.139 / +0.211 | +0.139 / +0.210 | +0.140 / +0.224 |
| Jessie, damage dealt +25 (X1; X2 = +0.149) | +0.142 / +0.142 | +0.149 / +0.149 | +0.114 / +0.114 | +0.121 / +0.121 |
| Hank / Hervor / Blanchette, Lethality +25 | +0.120 / +0.120 | +0.120 / +0.120 | **+0.149 / +0.149** | **+0.149 / +0.149** |
| Ligeia / Hendrik, enemy Defense −25 | +0.135 / +0.158 | +0.135 / +0.167 | +0.149 / +0.137 | +0.122 / **+0.270** |
| Cara / Lloyd / Fred, enemy Lethality −20 | +0.122 / +0.149 | +0.122 / +0.149 | +0.122 / +0.149 | +0.122 / +0.113 |
| Elif / Ursar, enemy Attack −25 | +0.097 / +0.218 | +0.098 / +0.222 | +0.114 / +0.247 | +0.114 / +0.215 |
| Eleonora / Patrick, Health +25 | +0.122 / +0.122 | +0.122 / +0.122 | +0.122 / +0.122 | +0.122 / +0.122 |
| Edith, Lancer damage dealt +20, Marksmen damage taken −20 | +0.077 / +0.077 | +0.112 / +0.111 | +0.060 / +0.059 | +0.049 / +0.048 |
| Nora | +0.129 / +0.129 | | +0.112 / +0.113 | +0.131 / +0.131 |
| Gwen (ALL reading; OPEN) | +0.134 / +0.134 | | +0.122 / +0.122 | +0.149 / +0.149 |
| Renee (OPEN row) | +0.115 / +0.114 | **+0.200 / +0.200** | +0.097 / +0.096 | +0.115 / +0.113 |
| Mia / Flora, per-attack hit | +0.110 | | +0.113 | +0.106 |
| Karol / Sergey / Bahiti, damage taken −20 | +0.100 | | +0.090 | +0.094 |

**Level scaling.** A flag at level 4 keeps 82 % of its level-5 gain, and level 3 keeps 63 % (for every ladder above). One level is therefore ≈ 0.025 ln B, larger than most gaps between the top flags under the divisor reading.

## R3.4 Formation summary (robust shape = the best worst case over the four enemy shapes; 10 % grid)

| Set | Per stack | Per side |
|---|---|---|
| 1 Seigel / Ursar / Viveca | **6-4-0 (or 7-3-0)**: captains only B 0.638 vs 5-1-4 0.556; with a four 1.104 vs 0.955 | **6-4-0**: 0.736 vs 0.539; with a four 1.273 vs 0.925 |
| 1, ambush as redirect / K(Lan→Inf) 111.3 | 6-4-0 (0.616) / 7-3-0 ≈ 6-4-0 (0.625) | 6-4-0 (0.736 / 0.728) |
| 2 Seigel / Dominic / Viveca | flat: 6-2-2 0.538, 7-3-0 0.537, 6-4-0 0.535 vs 5-1-4 0.513 | **6-4-0**: 0.647 vs 0.503 |
| 2, Dominic S2 inert (engine) | 6-1-3 0.500 vs 5-1-4 0.486 | 7-3-0 0.511 vs 5-1-4 0.476 |
| 3 Seigel / Estrella / Aisling | **5-1-4 is the optimum** (0.770; with a four 1.316) | **4-0-6**: 0.760 vs 5-1-4 0.632 (with a four 1.300 vs 1.081) |
| 3, worst choice | 6-4-0: 0.587 (−24 %) | 6-4-0: 0.580 |


> Run log: the 24-variant greedy (`rt06_rank.py` v2, all objectives, X2 and per-side) was stopped at its 60-minute background limit; the fours above come from the short-list greedy runs rt11 / rt12 / rt12b (fixed one-status model; rt12c adds Reina, whose normal-attack row is modelled in its own pool, optimistic) plus the fixed-four checks in the R3.3 table (per side, X2, line a). The single-flag table comes from the first full run (`rt06_results.json`, 02:26), which scored one copy of each flag, so the later one-status fix does not change it; Gwen's X1 values in sets 1-2 are the corrected ones.

# Generated sections


## set1 rally Seigel/Ursar/Viveca


### Every single flag (own 5-1-4; mean ln B gain over the four enemy shapes; sorted by the worst X1 value)

| joiner effect (hero used) | X1 stack div | X1 stack signed | X1 side div | X1 side signed | X2 stack div | X2 stack signed | X2 side div | X2 side signed | worst of the X1 four |
|---|---|---|---|---|---|---|---|---|---|
| Reina normal-attack +30 (Reina) | +0.146 | +0.147 | +0.147 | +0.147 | +0.146 | +0.147 | +0.147 | +0.147 | **+0.146** |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | +0.142 | +0.142 | +0.141 | +0.142 | +0.149 | +0.149 | +0.149 | +0.149 | **+0.141** |
| Atk+15 Def+10 Gregory/Philly (Gregory) | +0.139 | +0.211 | +0.139 | +0.211 | +0.139 | +0.211 | +0.139 | +0.211 | **+0.139** |
| en-Def-25 Estrella/Ligeia/Hendrik (Ligeia) | +0.135 | +0.158 | +0.135 | +0.158 | +0.135 | +0.158 | +0.135 | +0.157 | **+0.135** |
| Gwen target +25 (OPEN: ALL reading) (Gwen) | +0.134 | +0.134 | +0.134 | +0.134 | +0.149 | +0.149 | +0.149 | +0.149 | **+0.134** |
| Nora (I+M DT-15, DD+15) (Nora) | +0.129 | +0.129 | +0.137 | +0.137 | +0.133 | +0.133 | +0.142 | +0.142 | **+0.129** |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | +0.122 | +0.149 | +0.122 | +0.149 | +0.122 | +0.149 | +0.122 | +0.149 | **+0.122** |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | +0.122 | +0.201 | +0.122 | +0.201 | +0.122 | +0.201 | +0.122 | +0.200 | **+0.122** |
| en-DD-20 Lumak Bokan/Xura (Lumak Bokan) | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.122** |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.122** |
| Leth+25 Hank/Hervor/Blanchette (Hank) | +0.120 | +0.120 | +0.120 | +0.121 | +0.120 | +0.120 | +0.120 | +0.121 | **+0.120** |
| Inf Def+30 Gisela/Gatot (Gisela) | +0.128 | +0.162 | +0.117 | +0.153 | +0.127 | +0.161 | +0.117 | +0.153 | **+0.117** |
| Lynn DD+50 40%/turn (Lynn) | +0.116 | +0.116 | +0.116 | +0.116 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.116** |
| DD+20 Sonya/Dominic/Aisling (Sonya) | +0.116 | +0.116 | +0.116 | +0.116 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.116** |
| Zinman Def+10 HP+10 (Zinman) | +0.115 | +0.135 | +0.115 | +0.135 | +0.115 | +0.135 | +0.115 | +0.135 | **+0.115** |
| Greg DD+40 3t on 20%/turn (Greg) | +0.114 | +0.114 | +0.113 | +0.113 | +0.119 | +0.119 | +0.119 | +0.119 | **+0.113** |
| Wayne extra attack every 4t (Wayne) | +0.110 | +0.110 | +0.115 | +0.115 | +0.110 | +0.110 | +0.115 | +0.115 | **+0.110** |
| Mia/Flora per-attack +50% p0.5 (Mia) | +0.110 | +0.110 | +0.115 | +0.115 | +0.110 | +0.110 | +0.115 | +0.115 | **+0.110** |
| DT-20 Karol/Sergey/Bahiti (Karol) | +0.100 | +0.100 | +0.102 | +0.102 | +0.100 | +0.100 | +0.102 | +0.102 | **+0.100** |
| Alonso Leth+50 40%/turn (Alonso) | +0.098 | +0.098 | +0.098 | +0.098 | +0.098 | +0.098 | +0.098 | +0.098 | **+0.098** |
| en-Atk-25 Elif/Ursar (Elif) | +0.097 | +0.218 | +0.097 | +0.216 | +0.097 | +0.218 | +0.097 | +0.216 | **+0.097** |
| Renee Lancer +200% every 2t (OPEN) (Renee) | +0.115 | +0.114 | +0.095 | +0.094 | +0.116 | +0.114 | +0.096 | +0.094 | **+0.094** |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | +0.081 | +0.081 | +0.083 | +0.083 | +0.081 | +0.081 | +0.083 | +0.083 | **+0.081** |
| en-Atk-20 Ling Xue/Vulcanus/Freya/Logan (Ling Xue) | +0.079 | +0.213 | +0.079 | +0.213 | +0.079 | +0.213 | +0.079 | +0.213 | **+0.079** |
| Wu Ming Inf DT-25 (Wu Ming) | +0.083 | +0.084 | +0.075 | +0.076 | +0.083 | +0.083 | +0.075 | +0.076 | **+0.075** |
| Edith (Lan DD+20, MM DT-20) (Edith) | +0.077 | +0.077 | +0.075 | +0.074 | +0.077 | +0.077 | +0.075 | +0.074 | **+0.074** |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | +0.075 | +0.074 | +0.070 | +0.069 | +0.075 | +0.074 | +0.070 | +0.069 | **+0.069** |
| Flint Inf DD+100 (OPEN) (Flint) | +0.053 | +0.057 | +0.059 | +0.064 | +0.053 | +0.057 | +0.060 | +0.064 | **+0.053** |
| Gordon Lancer +100%/2 + poison (Gordon) | +0.064 | +0.063 | +0.052 | +0.052 | +0.064 | +0.063 | +0.053 | +0.052 | **+0.052** |

### Best fours (short-list greedy, one-status model; stack unless stated)

| own shape | scope | objective | best four | gain if divisor | gain if signed |
|---|---|---|---|---|---|
| 50-10-40 | stack | divisor | Jessie, Gregory, Ligeia, Philly | +0.542 | +0.693 |
| 50-10-40 | stack | signed | Elif, Gregory, Philly, Gregory | +0.477 | +0.769 |
| 50-10-40 | stack | robust | Jessie, Gregory, Ligeia, Philly | +0.542 | +0.693 |
| 50-10-40 (+Reina, Mia/Flora in the short-list) | stack | divisor | Reina, Jessie, Gregory, Ligeia | +0.563 | +0.659 |
| 50-10-40 (+Reina, Mia/Flora in the short-list) | stack | signed | Elif, Gregory, Philly, Gregory | +0.477 | +0.769 |
| 50-10-40 (+Reina, Mia/Flora in the short-list) | stack | robust | Reina, Jessie, Gregory, Ligeia | +0.563 | +0.659 |

Set 1 at 6-4-0 (rt11): [divisor] Renee, Gisela, Jessie, Ligeia +0.646 / +0.728; [signed] Elif, Gregory, Renee, Gisela +0.586 / +0.820; [robust] Renee, Gisela, Jessie, Ligeia +0.646 / +0.728

### Formation: captains only, extra-attack ambush (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 60-40-0 / 60-40-0 / 70-30-0 / 70-30-0 | 60-40-0 (0.638) | 0.556 | 0.638 | 0.391 |
| side | captains only | 50-50-0 / 50-50-0 / 50-50-0 / 60-40-0 | 60-40-0 (0.736) | 0.539 | 0.736 | 0.464 |

### Formation: captains only, ambush as a REDIRECT (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 60-40-0 / 70-30-0 / 70-30-0 / 70-30-0 | 60-40-0 (0.616) | 0.551 | 0.616 | 0.399 |
| side | captains only | 50-50-0 / 50-50-0 / 50-50-0 / 60-40-0 | 60-40-0 (0.736) | 0.536 | 0.736 | 0.469 |

### Formation: captains only, K(Lan->Inf) = 111.29 (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 70-30-0 / 70-30-0 / 70-30-0 / 70-30-0 | 70-30-0 (0.625) | 0.551 | 0.625 | 0.398 |
| side | captains only | 50-50-0 / 50-50-0 / 60-40-0 / 60-40-0 | 60-40-0 (0.728) | 0.536 | 0.728 | 0.469 |

### Formation: with a robust four (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | Gregory, Philly, Jessie, Ligeia | 60-40-0 / 60-40-0 / 70-30-0 / 70-30-0 | 60-40-0 (1.104) | 0.955 | 1.104 | 0.669 |
| side | Gregory, Philly, Jessie, Ligeia | 50-50-0 / 50-50-0 / 50-50-0 / 60-40-0 | 60-40-0 (1.273) | 0.925 | 1.273 | 0.794 |

### Sensitivity: enemy = s.3.6 line a (Hank-led) instead of line c (stack, X1)

| joiner effect | divisor | signed |
|---|---|---|
| Reina normal-attack +30 | +0.144 | +0.144 |
| DD+25 Jessie/Jasser/Jeronimo | +0.143 | +0.142 |
| Atk+15 Def+10 Gregory/Philly | +0.139 | +0.174 |
| en-Def-25 Estrella/Ligeia/Hendrik | +0.135 | +0.157 |
| Gwen target +25 (OPEN: ALL reading) | +0.134 | +0.134 |
| Renee Lancer +200% every 2t (OPEN) | +0.134 | +0.133 |
| Nora (I+M DT-15, DD+15) | +0.128 | +0.128 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca | +0.122 | +0.144 |
| HP+25 Eleonora/Patrick/Seigel | +0.122 | +0.122 |
| en-DD-20 Lumak Bokan/Xura | +0.122 | +0.122 |
| Leth+25 Hank/Hervor/Blanchette | +0.120 | +0.140 |
| DD+20 Sonya/Dominic/Aisling | +0.116 | +0.116 |

## set2 rally Seigel/Dominic/Viveca


### Every single flag (own 5-1-4; mean ln B gain over the four enemy shapes; sorted by the worst X1 value)

| joiner effect (hero used) | X1 stack div | X1 stack signed | X1 side div | X1 side signed | X2 stack div | X2 stack signed | X2 side div | X2 side signed | worst of the X1 four |
|---|---|---|---|---|---|---|---|---|---|
| Leth+25 Hank/Hervor/Blanchette (Hank) | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | **+0.149** |
| Reina normal-attack +30 (Reina) | +0.146 | +0.146 | +0.147 | +0.147 | +0.146 | +0.146 | +0.147 | +0.147 | **+0.146** |
| Atk+15 Def+10 Gregory/Philly (Gregory) | +0.139 | +0.210 | +0.139 | +0.210 | +0.139 | +0.210 | +0.139 | +0.210 | **+0.139** |
| en-Def-25 Estrella/Ligeia/Hendrik (Ligeia) | +0.149 | +0.137 | +0.149 | +0.137 | +0.149 | +0.137 | +0.149 | +0.137 | **+0.137** |
| Gwen target +25 (OPEN: ALL reading) (Gwen) | +0.122 | +0.122 | +0.122 | +0.122 | +0.149 | +0.149 | +0.149 | +0.149 | **+0.122** |
| Alonso Leth+50 40%/turn (Alonso) | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.122** |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.122** |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | +0.122 | +0.149 | +0.122 | +0.149 | +0.122 | +0.149 | +0.122 | +0.149 | **+0.122** |
| en-DD-20 Lumak Bokan/Xura (Lumak Bokan) | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.122** |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | +0.122 | +0.200 | +0.122 | +0.199 | +0.122 | +0.200 | +0.122 | +0.199 | **+0.122** |
| Inf Def+30 Gisela/Gatot (Gisela) | +0.129 | +0.165 | +0.115 | +0.150 | +0.127 | +0.163 | +0.113 | +0.148 | **+0.115** |
| Zinman Def+10 HP+10 (Zinman) | +0.115 | +0.135 | +0.115 | +0.135 | +0.115 | +0.135 | +0.115 | +0.135 | **+0.115** |
| en-Atk-25 Elif/Ursar (Elif) | +0.114 | +0.247 | +0.114 | +0.248 | +0.114 | +0.247 | +0.114 | +0.248 | **+0.114** |
| Wayne extra attack every 4t (Wayne) | +0.113 | +0.113 | +0.117 | +0.117 | +0.113 | +0.114 | +0.118 | +0.118 | **+0.113** |
| Mia/Flora per-attack +50% p0.5 (Mia) | +0.113 | +0.113 | +0.117 | +0.117 | +0.113 | +0.114 | +0.118 | +0.118 | **+0.113** |
| Nora (I+M DT-15, DD+15) (Nora) | +0.112 | +0.113 | +0.118 | +0.118 | +0.132 | +0.132 | +0.140 | +0.140 | **+0.112** |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | +0.114 | +0.114 | +0.112 | +0.112 | +0.149 | +0.149 | +0.149 | +0.149 | **+0.112** |
| en-Atk-20 Ling Xue/Vulcanus/Freya/Logan (Ling Xue) | +0.093 | +0.190 | +0.093 | +0.190 | +0.093 | +0.190 | +0.093 | +0.190 | **+0.093** |
| DD+20 Sonya/Dominic/Aisling (Sonya) | +0.092 | +0.092 | +0.091 | +0.091 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.091** |
| Lynn DD+50 40%/turn (Lynn) | +0.092 | +0.092 | +0.091 | +0.091 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.091** |
| DT-20 Karol/Sergey/Bahiti (Karol) | +0.090 | +0.090 | +0.092 | +0.092 | +0.090 | +0.090 | +0.092 | +0.092 | **+0.090** |
| Greg DD+40 3t on 20%/turn (Greg) | +0.090 | +0.090 | +0.089 | +0.089 | +0.119 | +0.119 | +0.119 | +0.119 | **+0.089** |
| Renee Lancer +200% every 2t (OPEN) (Renee) | +0.097 | +0.096 | +0.077 | +0.076 | +0.095 | +0.093 | +0.075 | +0.074 | **+0.076** |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | +0.074 | +0.074 | +0.076 | +0.076 | +0.075 | +0.075 | +0.076 | +0.076 | **+0.074** |
| Wu Ming Inf DT-25 (Wu Ming) | +0.076 | +0.076 | +0.067 | +0.068 | +0.075 | +0.076 | +0.066 | +0.067 | **+0.067** |
| Edith (Lan DD+20, MM DT-20) (Edith) | +0.060 | +0.059 | +0.059 | +0.058 | +0.066 | +0.065 | +0.064 | +0.063 | **+0.058** |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | +0.063 | +0.061 | +0.058 | +0.056 | +0.063 | +0.061 | +0.057 | +0.056 | **+0.056** |
| Flint Inf DD+100 (OPEN) (Flint) | +0.054 | +0.058 | +0.059 | +0.064 | +0.072 | +0.077 | +0.078 | +0.084 | **+0.054** |
| Gordon Lancer +100%/2 + poison (Gordon) | +0.053 | +0.053 | +0.042 | +0.042 | +0.052 | +0.052 | +0.041 | +0.041 | **+0.042** |

### Best fours (short-list greedy, one-status model; stack unless stated)

| own shape | scope | objective | best four | gain if divisor | gain if signed |
|---|---|---|---|---|---|
| 50-10-40 | stack | divisor | Ligeia, Hank, Gregory, Philly | +0.562 | +0.677 |
| 50-10-40 | stack | signed | Elif, Ursar, Gregory, Philly | +0.476 | +0.855 |
| 50-10-40 | stack | robust | Hank, Gregory, Ligeia, Philly | +0.562 | +0.677 |
| 50-10-40 (+Reina, Mia/Flora in the short-list) | stack | divisor | Ligeia, Hank, Reina, Gregory | +0.582 | +0.642 |
| 50-10-40 (+Reina, Mia/Flora in the short-list) | stack | signed | Elif, Ursar, Gregory, Philly | +0.476 | +0.855 |
| 50-10-40 (+Reina, Mia/Flora in the short-list) | stack | robust | Hank, Reina, Gregory, Ligeia | +0.582 | +0.642 |
| 60-40-0 | stack | divisor | Renee, Gisela, Ligeia, Hank | +0.642 | +0.684 |
| 60-40-0 | stack | signed | Elif, Ursar, Gisela, Seo-yoon | +0.500 | +0.879 |
| 60-40-0 | stack | robust | Renee, Gisela, Ligeia, Hank | +0.642 | +0.684 |
| 60-40-0 | side | divisor | Renee, Gisela, Ligeia, Hank | +0.661 | +0.702 |
| 60-40-0 | side | signed | Elif, Ursar, Gregory, Renee | +0.552 | +0.876 |
| 60-40-0 | side | robust | Renee, Gisela, Ligeia, Hank | +0.661 | +0.702 |

### Formation: captains only, extra-attack ambush (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 60-20-20 / 70-30-0 / 70-30-0 / 70-30-0 | 60-20-20 (0.538) | 0.513 | 0.535 | 0.353 |
| side | captains only | 50-50-0 / 60-40-0 / 60-40-0 / 60-40-0 | 60-40-0 (0.647) | 0.503 | 0.647 | 0.416 |

### Formation: captains only, ambush as a REDIRECT (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 60-10-30 / 70-30-0 / 70-30-0 / 40-10-50 | 60-10-30 (0.527) | 0.510 | 0.517 | 0.360 |
| side | captains only | 50-50-0 / 60-40-0 / 60-40-0 / 60-40-0 | 50-50-0 (0.634) | 0.502 | 0.632 | 0.421 |

### Formation: captains only, K(Lan->Inf) = 111.29 (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 70-30-0 / 70-30-0 / 70-30-0 / 80-20-0 | 70-30-0 (0.531) | 0.510 | 0.527 | 0.359 |
| side | captains only | 50-50-0 / 60-40-0 / 60-40-0 / 70-30-0 | 60-40-0 (0.637) | 0.501 | 0.637 | 0.420 |

### Formation: captains only, Dominic S2 inert (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 60-10-30 / 60-10-30 / 50-10-40 / 40-10-50 | 60-10-30 (0.500) | 0.486 | 0.477 | 0.353 |
| side | captains only | 60-40-0 / 60-40-0 / 60-40-0 / 30-10-60 | 70-30-0 (0.511) | 0.476 | 0.504 | 0.416 |

### Formation: with a robust four (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | Hank, Gregory, Ligeia, Philly | 60-20-20 / 70-30-0 / 70-30-0 / 70-30-0 | 60-20-20 (0.945) | 0.900 | 0.939 | 0.619 |
| side | Hank, Gregory, Ligeia, Philly | 50-50-0 / 60-40-0 / 60-40-0 / 60-40-0 | 60-40-0 (1.135) | 0.883 | 1.135 | 0.731 |

### Sensitivity: enemy = s.3.6 line a (Hank-led) instead of line c (stack, X1)

| joiner effect | divisor | signed |
|---|---|---|
| Leth+25 Hank/Hervor/Blanchette | +0.149 | +0.181 |
| Reina normal-attack +30 | +0.143 | +0.143 |
| Atk+15 Def+10 Gregory/Philly | +0.139 | +0.174 |
| en-Def-25 Estrella/Ligeia/Hendrik | +0.149 | +0.137 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca | +0.122 | +0.145 |
| Gwen target +25 (OPEN: ALL reading) | +0.122 | +0.122 |
| Alonso Leth+50 40%/turn | +0.122 | +0.149 |
| HP+25 Eleonora/Patrick/Seigel | +0.122 | +0.122 |
| en-DD-20 Lumak Bokan/Xura | +0.122 | +0.122 |
| en-Leth-20 Cara/Lloyd/Fred | +0.122 | +0.116 |
| en-Atk-25 Elif/Ursar | +0.116 | +0.242 |
| Inf Def+30 Gisela/Gatot | +0.115 | +0.146 |

## set3 garrison Seigel/Estrella/Aisling


### Every single flag (own 5-1-4; mean ln B gain over the four enemy shapes; sorted by the worst X1 value)

| joiner effect (hero used) | X1 stack div | X1 stack signed | X1 side div | X1 side signed | X2 stack div | X2 stack signed | X2 side div | X2 side signed | worst of the X1 four |
|---|---|---|---|---|---|---|---|---|---|
| Leth+25 Hank/Hervor/Blanchette (Hank) | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | **+0.149** |
| Gwen target +25 (OPEN: ALL reading) (Gwen) | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | **+0.149** |
| Atk+15 Def+10 Gregory/Philly (Gregory) | +0.140 | +0.224 | +0.140 | +0.224 | +0.140 | +0.224 | +0.140 | +0.224 | **+0.140** |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | +0.131 | +0.245 | +0.131 | +0.245 | +0.131 | +0.245 | +0.131 | +0.245 | **+0.131** |
| Nora (I+M DT-15, DD+15) (Nora) | +0.131 | +0.131 | +0.139 | +0.139 | +0.142 | +0.142 | +0.151 | +0.151 | **+0.131** |
| Reina normal-attack +30 (Reina) | +0.134 | +0.135 | +0.130 | +0.130 | +0.134 | +0.135 | +0.130 | +0.131 | **+0.130** |
| en-Def-25 Estrella/Ligeia/Hendrik (Ligeia) | +0.122 | +0.270 | +0.122 | +0.270 | +0.122 | +0.270 | +0.122 | +0.270 | **+0.122** |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.122** |
| Alonso Leth+50 40%/turn (Alonso) | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.122** |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | +0.121 | +0.121 | +0.123 | +0.123 | +0.149 | +0.149 | +0.149 | +0.149 | **+0.121** |
| en-DD-20 Lumak Bokan/Xura (Lumak Bokan) | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | **+0.114** |
| en-Atk-25 Elif/Ursar (Elif) | +0.114 | +0.215 | +0.114 | +0.216 | +0.114 | +0.215 | +0.114 | +0.216 | **+0.114** |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | +0.122 | +0.113 | +0.122 | +0.113 | +0.122 | +0.113 | +0.122 | +0.113 | **+0.113** |
| Zinman Def+10 HP+10 (Zinman) | +0.109 | +0.118 | +0.109 | +0.118 | +0.109 | +0.118 | +0.109 | +0.118 | **+0.109** |
| Wayne extra attack every 4t (Wayne) | +0.106 | +0.107 | +0.105 | +0.106 | +0.106 | +0.107 | +0.105 | +0.105 | **+0.105** |
| Mia/Flora per-attack +50% p0.5 (Mia) | +0.106 | +0.107 | +0.105 | +0.106 | +0.106 | +0.107 | +0.105 | +0.105 | **+0.105** |
| Lynn DD+50 40%/turn (Lynn) | +0.099 | +0.099 | +0.100 | +0.100 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.099** |
| DD+20 Sonya/Dominic/Aisling (Sonya) | +0.099 | +0.099 | +0.100 | +0.100 | +0.122 | +0.122 | +0.122 | +0.122 | **+0.099** |
| Greg DD+40 3t on 20%/turn (Greg) | +0.097 | +0.097 | +0.098 | +0.098 | +0.119 | +0.119 | +0.119 | +0.119 | **+0.097** |
| Inf Def+30 Gisela/Gatot (Gisela) | +0.111 | +0.127 | +0.094 | +0.108 | +0.112 | +0.128 | +0.095 | +0.110 | **+0.094** |
| DT-20 Karol/Sergey/Bahiti (Karol) | +0.094 | +0.094 | +0.099 | +0.099 | +0.094 | +0.094 | +0.099 | +0.098 | **+0.094** |
| en-Atk-20 Ling Xue/Vulcanus/Freya/Logan (Ling Xue) | +0.093 | +0.166 | +0.092 | +0.167 | +0.093 | +0.166 | +0.092 | +0.167 | **+0.092** |
| Renee Lancer +200% every 2t (OPEN) (Renee) | +0.115 | +0.113 | +0.085 | +0.084 | +0.117 | +0.115 | +0.087 | +0.085 | **+0.084** |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | +0.078 | +0.077 | +0.080 | +0.080 | +0.077 | +0.077 | +0.080 | +0.080 | **+0.077** |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | +0.067 | +0.065 | +0.063 | +0.061 | +0.067 | +0.065 | +0.064 | +0.062 | **+0.061** |
| Wu Ming Inf DT-25 (Wu Ming) | +0.071 | +0.072 | +0.061 | +0.062 | +0.072 | +0.072 | +0.062 | +0.063 | **+0.061** |
| Flint Inf DD+100 (OPEN) (Flint) | +0.050 | +0.057 | +0.052 | +0.059 | +0.059 | +0.066 | +0.061 | +0.069 | **+0.050** |
| Edith (Lan DD+20, MM DT-20) (Edith) | +0.049 | +0.048 | +0.058 | +0.056 | +0.059 | +0.058 | +0.064 | +0.063 | **+0.048** |
| Gordon Lancer +100%/2 + poison (Gordon) | +0.063 | +0.062 | +0.046 | +0.046 | +0.064 | +0.063 | +0.047 | +0.046 | **+0.046** |

### Best fours (short-list greedy, one-status model; stack unless stated)

| own shape | scope | objective | best four | gain if divisor | gain if signed |
|---|---|---|---|---|---|
| 50-10-40 | stack | divisor | Hank, Gregory, Nora, Philly | +0.546 | +0.692 |
| 50-10-40 | stack | signed | Ligeia, Seo-yoon, Elif, Ursar | +0.464 | +1.050 |
| 50-10-40 | stack | robust | Hank, Gregory, Nora, Philly | +0.546 | +0.692 |
| 50-10-40 (+Reina, Mia/Flora in the short-list) | stack | divisor | Hank, Gregory, Reina, Nora | +0.552 | +0.637 |
| 50-10-40 (+Reina, Mia/Flora in the short-list) | stack | signed | Ligeia, Seo-yoon, Elif, Ursar | +0.464 | +1.050 |
| 50-10-40 (+Reina, Mia/Flora in the short-list) | stack | robust | Hank, Gregory, Reina, Nora | +0.552 | +0.637 |
| 40-0-60 | stack | divisor | Hank, Nora, Gregory, Nora | +0.571 | +0.656 |
| 40-0-60 | stack | signed | Ligeia, Seo-yoon, Elif, Ursar | +0.464 | +1.049 |
| 40-0-60 | stack | robust | Hank, Nora, Gregory, Nora | +0.571 | +0.656 |
| 40-0-60 | side | divisor | Nora, Hank, Gregory, Nora | +0.573 | +0.659 |
| 40-0-60 | side | signed | Ligeia, Seo-yoon, Elif, Ursar | +0.464 | +1.052 |
| 40-0-60 | side | robust | Nora, Hank, Gregory, Nora | +0.573 | +0.659 |

### Formation: captains only, extra-attack ambush (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 60-10-30 / 50-10-40 / 50-10-40 / 40-10-50 | 50-10-40 (0.770) | 0.770 | 0.587 | 0.675 |
| side | captains only | 50-0-50 / 50-0-50 / 40-0-60 / 40-0-60 | 40-0-60 (0.760) | 0.632 | 0.580 | 0.760 |

### Formation: captains only, ambush as a REDIRECT (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 60-10-30 / 50-10-40 / 50-10-40 / 40-10-50 | 50-10-40 (0.800) | 0.800 | 0.587 | 0.696 |
| side | captains only | 50-0-50 / 40-0-60 / 40-0-60 / 40-0-60 | 40-0-60 (0.824) | 0.657 | 0.580 | 0.824 |

### Formation: captains only, K(Lan->Inf) = 111.29 (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | captains only | 60-10-30 / 50-10-40 / 50-10-40 / 40-10-50 | 50-10-40 (0.788) | 0.788 | 0.594 | 0.694 |
| side | captains only | 50-0-50 / 40-0-60 / 40-0-60 / 40-0-60 | 40-0-60 (0.820) | 0.650 | 0.588 | 0.820 |

### Formation: with a robust four (10 % grid, Infantry >= 20 %; divisor, X1)

| scope | joiners | best shape vs 5-1-4 / 4-3-3 / 3-5-2 / 6-4-0 | robust shape (worst B) | 5-1-4 worst B | 6-4-0 worst B | 4-0-6 worst B |
|---|---|---|---|---|---|---|
| stack | Hank, Gregory, Philly, Ligeia | 60-10-30 / 50-10-40 / 50-10-40 / 40-10-50 | 50-10-40 (1.316) | 1.316 | 1.003 | 1.154 |
| side | Hank, Gregory, Philly, Ligeia | 50-0-50 / 50-0-50 / 40-0-60 / 40-0-60 | 40-0-60 (1.300) | 1.081 | 0.992 | 1.300 |

### Sensitivity: enemy = s.3.6 line a (Hank-led) instead of line c (stack, X1)

| joiner effect | divisor | signed |
|---|---|---|
| Gwen target +25 (OPEN: ALL reading) | +0.149 | +0.149 |
| Leth+25 Hank/Hervor/Blanchette | +0.149 | +0.149 |
| Atk+15 Def+10 Gregory/Philly | +0.140 | +0.141 |
| Reina normal-attack +30 | +0.133 | +0.133 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca | +0.131 | +0.133 |
| Nora (I+M DT-15, DD+15) | +0.128 | +0.128 |
| Renee Lancer +200% every 2t (OPEN) | +0.123 | +0.123 |
| en-Def-25 Estrella/Ligeia/Hendrik | +0.122 | +0.270 |
| HP+25 Eleonora/Patrick/Seigel | +0.122 | +0.122 |
| Alonso Leth+50 40%/turn | +0.122 | +0.122 |
| DD+25 Jessie/Jasser/Jeronimo | +0.121 | +0.121 |
| Inf Def+30 Gisela/Gatot | +0.118 | +0.119 |
