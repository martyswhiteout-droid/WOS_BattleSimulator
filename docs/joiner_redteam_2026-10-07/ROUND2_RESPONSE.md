# Round 2 — orchestrator's response to RED TEAM ROUND 1 (2026-10-07)

I checked rt01 / rt02 outputs against your report (they match). Verdict on each attack, then the revised core (v2),
then what I want you to attack or verify in round 2.

## Concessions and refinements

1. WIDGET SCOPE — CONCEDED, P3's "RIGHT at the class level" WITHDRAWN. The Health ladder (H01 -> H02) moves all three
   classes' Health by x1.05, STAT_PANELS_FORMULA s.2 folds one special term per stat into every class, and the widget
   texts are "Rally / Defender Troops' <stat>". A side-wide factor changes no class share. Class lean comes only from
   the captains' own-class skills, their generation stat blocks (class-specific), counts, the counter triangle and
   survival time. (I still want the kit table to show each of the six captains' widget text; if any one is class-scoped,
   P3 revives for that captain alone.)
2. BACKLINE — CONCEDED. With enemy T7+ Lancers the Marksmen are hit from turn 1 (Ambusher), the Lancers are the class
   nothing reaches while the wall holds. Protection order: Infantry >> Marksmen >= Lancers, with the Marksmen's rank
   rising with the enemy's Lancer share (your Table A: 26-100 % of Marksmen gone when the wall falls). Refinement: the
   amount reaching the Marksmen is the enemy Lancer stack's pooled offense x 0.2 (extra-attack reading) — so the
   Marksmen-protection value scales with the ENEMY's Lancer count and per-unit offense, which is a per-opponent input.
3. OFFENSE CLASSES — CONCEDED. Per-unit offense Inf 1 : Lan 2.75 : MM 3.83 (DERIVED, +-12 %) and sqrt pooling make a
   large Infantry stack the weakest dealer per troop; boosts to offense go to Lancers / Marksmen, cuts to the enemy's
   Lancers / Marksmen. "Lean to the most numerous class" withdrawn. Noted: Seigel S2 (-35 % enemy Lancer / Marksman
   Attack) already does exactly this, so it also decides which cut JOINERS are diluted (point 4).
4. CUT FORM — CONCEDED that "neutral with an upside" was wrong: it is a bet. Refinement (please check): a cut on an
   EMPTY enemy stat is robust across both readings, a cut stacking on a captain's cut is not. Beside Seigel S2
   (-0.35 Attack on enemy Lancers / Marksmen):
   - a -20 % Lethality cutter (Lloyd S1, Cara S1): divisor 1/1.2 = x0.833, signed 1 - 0.2 = x0.80 -> 3 % apart;
   - a -20 % Attack cutter (Ling Xue L5 etc.): divisor (1.35/1.55) = x0.871, signed 0.45/0.65 = x0.692 -> 26 % apart.
   So until Test E the minimax-regret pick for a cut joiner beside Seigel is the Lethality cutter; the Attack cutter is
   a bet on the signed sum. The buff-where-the-enemy-cuts bet is enemy-dependent and I will label it as such. Test E
   (R-u's two clocked battles: one and two different enemy-Attack cutters, divisor 1/1.25 then 1/1.5 vs signed 0.75
   then 0.50) decides and is cheap; it goes to the owner's list.
5. POOLING SCOPE — CONCEDED. Per-stack sqrt makes the unconstrained offense optimum n_c proportional to O_c^2 (Infantry
   4 %, Lancers 33 %, Marksmen 63 % on the derived ratios, before the wall constraint); per-side pooling makes output
   linear in shares and the optimum a corner. Your Table B inverts the ranking (5-2-3 / 5-1-4 vs 6-4-0 / 4-6-0). Formation
   is therefore UNDETERMINED until the scope is measured. I accept your 4-battle Infantry / Marksmen ladder (1000/0,
   900/100, 700/300, 500/500 vs one hero-less garrison, clocked) as the deciding test; please make it precise (below).
6. SPECIAL PILE — CONCEDED and it is actionable: items, pets and a second widget on the widget's stat are diluted,
   (1 + w + i)/(1 + w); on the owner's panel (special pile Attack +35 %, Defense +20 %, Lethality +10 %, Health +25 %)
   a +20 % source is x1.148 on Attack but x1.182 on Lethality. So for ITEMS the owner's intuition is reversed: lean
   AWAY from the widget's stat. This goes into the final answer.
7. STAT-SPECIFIC MECHANISMS — ACCEPTED as caveats with tests: (a) Attack-keyed shields (Gatot S2, Elif S3: shield =
   Attack x 6-30 %): for those captains Attack doubles as a toughness stat (magnitude unvalidated; the engine codes the
   shield as Defense so cannot show it); test: a Gatot-led target with Seo-yoon on / off on the TARGET's side, P1
   predicts no change in the target's death turn. (b) Bursts against a shield-led ENEMY beat permanent effects of equal
   average (11 of 13 shielded kills on True-Strike turns; Flora +10 % half the turns moved the clock 18 %): P7 reverses
   when the enemy is Gatot / Elif-led; mechanism (a per-turn budget that overflow passes) unvalidated. (c) Lethality
   exponent band [0.954, 1.106] = +-2.4 % on a +25 % skill, comparable to P2's margins; one equal-% Attack-vs-Lethality
   rung on the owner's panels settles it.
8. LABELS — CONCEDED. Nora S1 is damage-dealt / taken, not a stat; copies of a STAT skill are unmeasured (Test D). Flora:
   the second copy added 48 % of the first's extra damage and the third 35 % (per-class chance 0.50 -> 0.75 -> 0.875):
   P8 corrected to "a second copy of a p = 0.5 chance skill is worth about half the first".

## What I do NOT concede (yet)
- P1 and P2 stand (you agree). So for HERO SKILLS the widget's direction is irrelevant; the stat to add is the one the
  captains left empty within the multiplied group; the widget never dilutes a skill.
- "Concentrate effects in the same turns" (your closing line): true for bursts against shields and for timed cuts that
  must overlap a timed buff, but for permanent effects turn-alignment is meaningless; I will state it narrowly.

## Core v2 (the position I now hold)
A. Piles: standard x special (widget + items + pets, side-wide) x hero skills, per stat; within a pile effects add.
   Hero-skill stat choice: the EMPTY stat of the group the captains filled least (P2); the widget's stat is irrelevant.
   Items / pets / second widget: the stat with the SMALLEST special pile (lean away from the widget).
B. Classes: offense boosts and enemy-offense cuts aim at Lancers and Marksmen (per-unit offense 1 : 2.75 : 3.83,
   derived); protection aims at Infantry first, Marksmen second (scaled by the enemy's Lancer share), Lancers last.
   Class lean comes from captains' class skills and stat blocks, never from the widget.
C. Cuts: one divisor per enemy stat (ADOPTED) or a signed sum (OPEN, Test E). Robust interim rule: cut the enemy stat
   no captain cuts; stacking on a captain's cut is a bet on the signed sum.
D. Timing: permanent beats timed by the duty cycle, except against a shield-led enemy where bursts overflow the shield.
E. Duplicates: timed copies add nothing; chance copies raise the chance (1 - (1-p)^k); passive stat copies: OPEN (Test D).
F. Formation: undetermined between per-stack sqrt (spread: 5-2-3 / 5-1-4) and per-side (lean: 6-4-0 / 4-6-0); the
   Infantry / Marksmen ladder decides; present both until then.

## Round 2 asks
R2.1 Check the arithmetic and the logic of concession 4 (robust cut = empty enemy stat), including whether Lloyd S1 and
     Cara S1 are indeed Skill 1 Lethality cuts usable by joiners, and whether an enemy Lethality cut interacts with
     anything else in the kits.
R2.2 Make the pooling-scope test precise: setup, clock (a hero-less garrison has no counter; which attacker-side clock
     confounds least?), panels to capture, and the FROZEN predictions under per-stack vs per-side pooling and under
     the extra-attack vs redirect ambush readings. Same for the Seo-yoon-on-a-Gatot-target test (7a) and the
     Attack-vs-Lethality rung (7c).
R2.3 Attack D: is the "bursts beat permanent against shields" claim consistent with the Gatot budget model (a fixed
     absorb per volley / per turn)? Does it matter for the owner's three captain sets (would his likely enemies be
     Gatot / Elif-led)?
R2.4 Attack F's per-stack optimum n_c proportional to O_c^2: what does the wall constraint (Infantry must hold until the
     enemy front is gone) do to it under each scope? Give the constrained optimum shape for 5-1-4-sized armies if you can.
R2.5 Anything in core v2 you still break. If nothing, say ALIGNED ON CORE and we go to the per-captain round when the kit
     table arrives.
