# Joiners and formations around a captain's skills and widget — hypothesis v1 (2026-10-07, for red-team)

Owner's challenge (Martin, 2026-10-07): "the more you lean in to wherever the widget leans, the more you heighten the
multiplier effect of that stat"; the plain multiplier argument "is too simplistic as it overlooks other aspects".

Status labels: MEASURED (a lab ladder), DERIVED (follows from measured laws by algebra), ASSUMED (not measured),
OPEN (a named lab test decides).

## The measured premises
- M1 Three piles per stat (Health ladder H01-H11, GAME_RULES 6t): effective stat = Base x (1 + standard) x
  (1 + widget + items) x (1 + SUM hero skills on that stat). Piles MULTIPLY; skills on one stat ADD inside the skill pile;
  the widget sits in the special pile with items. Measured on Health with two captains' passives; the same algebra on
  Attack / Defense / Lethality is ADOPTED.
- M2 Per-unit damage law (Stages 4-6): turns to kill a unit = K x D_t H_t / (A_d L_d) x G_w x G_l: offense = Attack x
  Lethality, toughness = Defense x Health, every exponent +1 (Lethality 0.95-1.11). A hero's damage multiplier enters as
  a factor on A x L; a damage-taken cut as a divisor on the incoming damage.
- M3 Cuts divide (GAME_RULES 6u): a damage-taken cut of x passes 1/(1+x); cuts active together add inside ONE divisor
  (Ahmose ladder to 0.40; Wu Ming; Eleonora's pair). Stat cuts by hero skills: divisor ADOPTED, signed sum OPEN (Test E).
- M4 Copies of one timed or chance skill share one status (Ahmose A-series, Flora G-series); passive stat copies stack
  (Norah). Cadence skills first fire at turn N; windows refresh.
- M5 Absorption order Infantry -> Lancers -> Marksmen (GAME_RULES 4): the enemy's damage lands on your front class;
  your classes' damage all lands on their front class. Counter passive +10 % Inf->Lan, Lan->MM, MM->Inf. Lancer Ambusher
  (T7+): 20 % chance to strike Marksmen behind Infantry (owner rule: an extra attack).
- M6 Real army battles last 12-47 turns; a skill's worth is its effect integrated over the turns its receivers fight.

## The principles (hypothesis)
P1 STAT NEUTRALITY INSIDE A MULTIPLIED GROUP (DERIVED from M1 + M2). Attack and Lethality multiply into offense; Defense
   and Health multiply into toughness. A +x skill on EITHER stat of a group multiplies the group by the same (1 + x)
   when both skill piles are empty. The widget's stat is irrelevant to this choice: with widget w on Lethality and a
   skill s, offense = (1+w)(1+s) whether s sits on Lethality or on Attack. The cross-term w·s that the owner's intuition
   points at is real, but it appears for BOTH placements because the two stats multiply. "Leaning in" on the widget's
   stat gains nothing over the other stat of the same group.
P2 DILUTION INSIDE A STAT'S SKILL PILE (M1, measured on Health). The marginal value of +x on a stat that already carries
   S from the captains is (1 + S + x) / (1 + S): x = 0.25 is worth x1.25 on an empty stat, x1.20 beside one +25 %
   captain skill, x1.167 beside two. So between the two stats of a group, pick the one the captains have NOT filled:
   "add what is missing". The widget never dilutes a skill (different pile).
P3 CLASS-LEVEL LEAN-IN (DERIVED from M5: outputs ADD across classes). Your damage on the enemy front is the SUM over your
   classes of (pooled count) x (per-unit offense). A class-scoped skill of +x adds x times THAT class's share of your
   output. The captain's widget, being class-scoped, raises its class's per-unit offense and therefore its share; so
   a joiner skill that targets the widget's CLASS yields the largest absolute gain, other things equal. Here the owner's
   intuition is right: across classes, lean toward the class that already carries the most output (the widget's class,
   the most numerous class, the class holding the counter against the enemy's front). The size of this effect is the
   difference in output share between classes; it is zero for "all troops" skills.
P4 TOUGHNESS IS FRONT-CLASS-FIRST (M5). Only the class at the front takes damage. Protective skills (Defense, Health,
   damage-taken cuts) on Infantry act from turn 1; on Lancers only after the Infantry are gone; on Marksmen last. A
   protective joiner for the captains' Infantry is worth its full factor over the whole battle; for Marksmen almost
   nothing unless the wall falls early. Timed protection is worth its duty cycle times the fraction of the battle the
   receiving class is front.
P5 CUTS (M3). Enemy-stat cuts and damage-taken cuts each pool inside their own divisor, so a cut joiner is diluted by the
   CAPTAINS' cuts on the same stat / channel (a captain's enemy-Attack cut makes an enemy-Attack joiner worth
   (1+C+x)/(1+C) instead of 1+x), never by the captains' buffs. Under the divisor reading a buff on stat X and an enemy
   cut on X do not interact; under the signed-sum reading (OPEN, Test E) a buff is worth MORE on a stat the enemy is
   cutting ((1 + s - c)/(1 - c) > 1 + s). Until Test E: treat "buff where the enemy cuts" as neutral with an upside.
P6 COVERAGE AND FIELDING. A skill counts only for the troops it covers and only while they fight; Foe skills scoped to
   an enemy class count only if that class is fielded and (for cuts to their offense) while that class deals damage.
   The enemy's front class and its Lancers (Ambusher) matter most for cuts to enemy offense.
P7 TIMING. Permanent beats timed of equal average unless the burst coincides with the decisive window; a 1-turn-in-3
   effect is worth one third of its text on average (Vulcanus True Strike). Battles of 12-47 turns make a first fire
   at turn N cost N/T of the effect.
P8 DUPLICATES. Passive stat joiners stack (copies add inside the pile, each diluting the next); timed / chance joiners
   of one skill share ONE status (a second copy adds only the chance that at least one procs). Mia / Flora per-attack
   hits: a second copy barely adds.
P9 FORMATION (partly ASSUMED). More troops in the class with the highest per-unit offense (including its widget) raises
   output (P3), but (a) the front class must hold (P4), (b) the counter triangle against the enemy's front class is
   worth +10 % to the right class, (c) Lancer Ambusher reaches their Marksmen, (d) if pooling is sqrt-like in the class
   count (rule C: exponent SUPPORTED, normalisation ASSUMED, lab test T1 pending), splitting dealers across classes
   raises total output (sqrt is concave), which pulls against piling into one class. Formation is a balance, not a
   pure lean-in; the widget's class gets a thumb on the scale, not the whole hand.

## What follows for joiner choice (to be filled per captain set from the kit table)
1. List the captains' skill piles per (class, stat) and their cut channels; mark the EMPTY offense stat of each class
   group and the EMPTY toughness stat.
2. Rank Skill-1 joiners by (gain factor on the class group they cover) x (that class's output share or front-time) x
   (duty cycle), with dilution from P2 / P5, coverage from P6, timing from P7; duplicates by P8.
3. Expect: a stat joiner on the class the widget boosts (P3) but on the stat the captains left empty (P2); cut joiners
   only where no captain cuts the same thing (P5); protective joiners for the front class (P4); "all troops" skills
   indifferent to leaning.

## Where the owner's intuition is RIGHT, WRONG, and OPEN (v1 position)
- RIGHT at the class level (P3): lean toward the widget's class for class-scoped skills, and for formation share within
  the limits of P9.
- WRONG at the stat level inside a group (P1): leaning into the widget's own stat is never better than its partner stat;
  dilution (P2) then makes the partner stat better whenever the captains already fill the widget's stat.
- OPEN: the cut form (P5, Test E) could make "buff where the enemy cuts" better; the pooling normalisation (P9d, T1)
  decides how hard formation may lean.
