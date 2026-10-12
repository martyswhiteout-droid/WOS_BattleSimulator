# State 191 vs state 182, SvS of 10-11 October 2026: what the 25 reports say

> **Superseded 2026-10-13.** Section 1 is replaced by `ANALYSIS_1_IMPOSSIBLE_BATTLES.md` and section 2 by
> `ANALYSIS_2_KAROL.md`. Corrections include: B00002 is 0 of 200 in production (1 of 200 without joiners), not 2; the
> class counts of B00008 to B00013 now come from the reports' own troop tiles (B00008's garrison is 46-0-54, B00010's had
> 80,900 Lancers); Aisling S3 stopping early on the losing sides is not an OCR error and dates the death of those sides'
> Marksmen (the Crystal Gunpowder counts stop at the same point); the pet column of the features table now reads the
> values. The numbers below are left as first written.

Data: `wos_sim/data/experiments/191v182 SvS/` (25 reports B00002-B00026, Codex OCR, all Type 2, registered as records).
Scripts here: `engine_replay.py` (both engines, report only), `features.py` (descriptive table), `make_report.py`;
joiner model `docs/joiner_redteam_2026-10-07/final/karol_joiners_20261012.py`. Nothing is fitted; real battles are
chance battles, one sample each, and never calibrate anything (rule of 9 July). Two pairs are the same battle captured
twice: B00009 = B00013 and B00011 = B00017.

## 1. Impossible battles

A battle is impossible for an engine when the real winner wins none of the runs (200 runs production, 50 lab).

| Engine | Impossible | Near-impossible | What they have in common |
|---|---|---|---|
| Production (`pvp_turn_engine`, the app) | B00004, B00006, B00008, B00011, B00017, B00020, B00021 | B00002 (2 of 200 without joiners) | all are GARRISON wins; the engine's fitted defender factor 0.45 halves every garrison's output |
| Lab engine (no fudge, not on the app) | B00013, B00014, B00023, B00024, B00025 | B00009, B00016, B00022, B00026 (1 of 50) | all are RALLY wins; every one with a known clock lasted 42-69 turns |

The lab engine calls every garrison win (16 of 16, 34-100 percent) and reproduces their durations within four turns
(real 9-21 from Aisling's counter). It misses every rally win. Two things the reports show and the lab engine cannot
produce: in seven winning rallies the thin Lancer group was wiped while the Infantry kept 8-60 percent (strict
Infantry-first absorption forbids that), and on the losing garrison of B00022-B00026 Aisling's Skill 3 stopped after
6-9 firings while her Skill 2 ran to 14-23 (section 4, items 5 and 6). The lab engine starts every burst, including
"extra damage against all enemy troops" (Aisling S3, Viveca S2), on the front class and lets it flow back in
absorption order, so a thin back class cannot die first there. That is a new, testable engine gap (register section D).

## 2. Why Karol

- **The Lancer slot was a skills-only slot for them.** A captain's stat block lands on his own class only. Their
  garrisons fielded 0 to 9 percent Lancers (six of them none at all), their rallies 2 to 12 percent. Their Lancer panel
  is about 1,000 points below their Infantry panel (Attack 3,062-3,362 against 4,115-4,222): Karol's Gen-12 block is
  weak, and it did not matter.
- **All three Karol skills are side-wide.** Damage taken minus 20 percent for all troops; damage dealt plus 25 percent
  against Infantry and plus 30 against Lancers; Attack plus 15, Defense plus 10. None needs Lancers. Ursar's third skill
  and half his second, and Dominic's second, are Lancer-tied and fire for nothing with that few Lancers.
- **His damage bonus lands on almost every hit.** Your rallies led with 50 percent Infantry and your garrisons with
  45-77 percent, and hits land on the front class first.
- **Widgets in both roles.** Their garrison specials show Defender Defense plus 15 (Aisling's widget) and Defender
  Lethality plus 15 (Seigel's) in the KRS garrison reports, and their rallies show Rally Attack plus 15 (Karol's). The
  trio has two widgets on defense and one on offense. Seigel / Estrella / Aisling has three on defense and none on
  offense.
- **Karol is not why they won.** On equal panels, tiers and joiner levels the model puts their trio 11-13 percent below
  your S1 / S2 rallies and 20 percent below your S3 garrison (`enemy_karol_20261011.py`). Section 4 lists what did.

## 3. Their joiners

Visible first heroes (95 of 279 joiners unidentified; the game applies four of up to eight and does not show which):
182 garrisons Ligeia 11, Jessie 11, Wu Ming 8, Elif 6, Nora 5, Bradley 4, Blanchette 3, Seo-yoon 3, Lynn 2; 182
rallies Jessie 18, Elif 6, Wu Ming 4, Ligeia 2, Nora 2. Model gain of each flag beside THEIR captains, percent
(the same for their rally against your S3 garrison and their garrison against your S1 / S2 rallies, within half a point):

| Joiner | Gain beside Seigel, Karol, Aisling |
|---|---|
| Hank, Hervor, Blanchette | 16 |
| Gwen | 16 |
| Mia | 16 |
| Ligeia, Hendrik | 16 |
| Gisela, Gatot | 15 |
| Seo-yoon, Bradley | 14 |
| Nora | 13 |
| Fred | 13 |
| Elif | 12 |
| Jessie | 11 |
| Wu Ming | 9 |
| Karol, Sergey | 9 |
| Lynn | 9 |

Ligeia is a top pick (no enemy-Defense cut in their kit). Elif and Nora are reasonable. Wu Ming is weak beside them:
Seigel S3 and Karol S1 already fill the damage-taken pile. Jessie is diluted by Aisling S1 and Karol S2. Their joiners
are average to good, not a hidden edge.

## 4. Patterns worth keeping (descriptive, no regression)

1. **T12 depth.** Every KRS garrison ran Indomitable Wall 24 and Starfire 21-24 (the cap: eight members at level 3).
   The 191 rallies against them ran Starfire 3-16 and Indomitable Wall 3-12, except B00009, which ran 23 / 21 / 20 and is
   the one 191 win against a KRS garrison. Starfire 24 adds 12 percent Marksman damage every 5 turns, stacking.
2. **Tier and panel.** KRS garrisons averaged T12.0; the 191 rallies T11.2-11.7. KRS garrison Infantry Defense
   4,373-4,746 against the rallies' 3,200-3,721. The per-unit edge of the rally (measured product law, Marksmen against
   the enemy front) was 0.32-0.71 in every one of those battles.
3. **Pets.** Six 191 rallies attacked with no pet skills (B00005, B00007, B00010, B00018, B00019, B00021): no plus 10
   on their own four stats and no minus 10 / 5 / 5 on the enemy. Every KRS garrison had them.
4. **Marksmen do the killing.** Over every visible participant row: Marksmen 37 percent of troops, 86 percent of
   kills; Infantry 56 percent of troops, 8 percent of kills. Per troop a Marksman killed about 16 times an Infantry.
5. **Thin classes die first when the enemy has all-enemy bursts.** In seven winning rallies facing an Aisling
   (B00009, B00014, B00022-B00026) the Lancer group, 2-12 percent of the army, kept 0 percent in six of them and 19 percent
   in B00022, while the Infantry kept 8-60 percent and the Marksmen 12-77 percent. The two winning sides whose opponent's
   all-enemy burst never fired (B00015's garrison, B00016's rally: the opposing Viveca's Skill 2 shows 0, no Aisling)
   kept 100 percent of their Lancers. Against it: in B00005 the garrison's 9 percent Lancers kept 55 percent facing a
   Viveca whose Skill 2 fired 3 times. HYPOTHESIS: Aisling S3 and Viveca S2 ("extra damage against all enemy troops")
   spread over the classes, so the smallest class goes first. Lab test: an Aisling killer side against a target with a
   thick Infantry front and a thin Lancer group, reading the per-class casualty rows.
6. **Aisling's Skill 3 stopping early, OPEN.** On Marty's losing garrison (B00022-B00026) Aisling S3 fired 6-9 times
   while her Skill 2 fired 14-23 times; on the KRS rallies, and in every lab battle, the two counts are equal. Both
   skills are worded as her Marksmen's attacks, so this is not simply "her Marksmen died". Please check one of those
   reports' Skill Details screens for the two Aisling rows before anything is built on it. His garrison was 64-77
   percent Infantry; one reinforcer in B00025 sent 575,000 Infantry and 2,000 Marksmen.
7. **Durations.** Garrison wins against under-levelled rallies ended in 9-21 turns; the rally wins over Marty's garrison
   lasted 42-69 turns, and B00009 66.
8. **Widgets by trio and role.** Seigel / Estrella / Aisling: three garrison widgets, no rally widget. Seigel / Ursar /
   Viveca: two rally widgets, one garrison. Seigel / Karol / Aisling: two garrison, one rally.

## 5. Input limits

Class counts of B00002-B00007 come from the three troop bars in screen order (they sum exactly to each side's total;
the class icons were cropped); B00008-B00013 from the visible participants' class rows scaled to the total. Tiers are
displayed averages (T11 / T12 mixes). Joiners used in the engines are the first four identified, in screen order.
