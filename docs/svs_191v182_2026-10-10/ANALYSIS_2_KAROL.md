# Why 182 put Karol in the Lancer slot, and whether Dominic, Ursar, Estrella or Flora would have done better

Written 2026-10-13. Report only.

## The answer in plain words

**Why 182 used Karol.** The reports cannot tell us the players' reasons: which heroes they own and how far they built
them is not in the data. They do show what made Karol usable in their lineup:

1. All three of Karol's skills work for the whole army, and none needs Lancers. KRS fielded almost no Lancers: none in
   five garrisons, 0.5 to 12 percent elsewhere. Nothing in his kit was wasted.
2. His old Generation-12 stat block boosts only the Lancers, and the Lancers made 0 to 9 percent of the kills on Karol
   sides. The old block cost them little; the joiner model puts it at about 2.5 percent.
3. With Seigel and Aisling as the other two captains, the Lancer captain is the only one who can bring a rally widget,
   because Seigel's and Aisling's widgets work only in a garrison. Karol's Rally Attack 15 shows in all six KRS rallies.
4. His Skill 1 cuts the damage every class takes, including the Marksmen, who did 85 to 96 percent of the killing on
   Karol sides. None of the other four protects the Marksmen as much.
5. One city used the same three captains for its garrison and for its rallies.

**Why they looked so strong.** Karol sides won 17 of 18 battles, but that is the record of two KRS accounts, Solchani
and Hero Boy, not of Karol. Their garrisons had full T12 (Indomitable Wall 24, Starfire 21 to 24), tier 11.8 to 12.0 and
much stronger stat panels than the 191 rallies they beat (tier 11.2 to 11.7, Starfire 3 to 16, six of them with no pets).
The one Karol loss, B00009, came against the only 191 rally with deep T12 (Starfire 20). Their six rally wins over the
Estrella garrisons of Marty and choppie's city are a different story. Those garrisons had equal or deeper T12, and
against Marty the garrison was stronger per unit. The lab engine cannot produce those wins, and the app's engine
produces them only through its fitted defender factor (Analysis 1). The Lancer slot does not explain them either: in the
model the best swap moves the result by 12 to 16 percent, and the gap is about 50 percent. What the batch does show is
composition: Marty's garrisons ran 19 to 36 percent Marksmen against the rally's 35 to 43 percent.

**Karol against each alternative.** These verdicts come from the skill texts, the joiner model and the lab engine. No
pair of battles in the batch tests them directly, and Flora never appears.

- Dominic: I think Karol was the better pick. Dominic's strongest skill needs Lancers attacking. Five KRS garrisons had
  none, and the thin KRS Lancer groups died early. With no Lancers the lab gives Dominic's garrisons about a quarter
  more losses in four of the five.
- Ursar: I don't think Karol was better than Ursar. In garrisons with no Lancers they are level. Everywhere else Ursar
  comes out ahead in the lab: 4 to 23 percent fewer garrison losses where there were Lancers, and 26 to 40 percent more
  rally kills, or 6 to 15 percent if his Skill 3 stops when the Lancers die. The model puts him level or ahead.
- Estrella: I don't think Karol is a better garrison captain than Estrella. In the lab her skills alone match or beat
  his in all twelve KRS garrisons, and her garrison widget, Defender Attack 15, if they own it, adds 11 to 20 percent
  fewer losses. As a rally captain the two cannot be separated; Karol's only edge there is his rally widget.
- Flora: with her garrison widget, Defender Health 15, she would have been the better garrison captain too; on skills
  alone she and Karol are level. As a rally captain Karol was at least as good.

**One thing could still favour Karol.** If the enemy's damage reaches the Marksmen during a battle, which the reports
suggest, his Skill 1 protection of the Marksmen is worth more than either engine shows, and under that reading his kit
ranks first. Test K2 settles it.

**What to test** (section 6): K1, how Karol's Skill 2 stacks with other damage bonuses; K2, Karol's protection against
Estrella's on an Infantry-only and a Marksman-only victim; K3 and K4, whether Ursar's and Dominic's Lancer skills lift the
whole army's hits or only the Lancers'; K5 and K6, matched captain swaps in real garrisons and rallies; K7, a stat panel
read with each captain; K8, the KRS players' real skill and widget levels.

The rest of this document is the evidence: section 2 what the batch shows, sections 3 and 4 what the kits and the models
say, section 5 the verdicts, section 6 the tests.

## 0. What this is and how to read it

The question: state 182's KRS players led their garrisons and rallies with Seigel for Infantry, Karol for Lancers and
Aisling for Marksmen. Why Karol, and did anything make him a better pick than Dominic, Ursar, Estrella or Flora for that
formation? Their garrisons fielded 0 to 8.8 percent Lancers, their rallies 2.3 to 12.0 percent.

Data, labels and rules are those of `ANALYSIS_1_IMPOSSIBLE_BATTLES.md`: 25 reports, 23 distinct battles, all Type 2,
nothing fitted, no project file changed. This document supersedes section 2 of `SVS_191v182_ANALYSIS.md`.

Two kinds of evidence are kept apart:

- Section 2, what the batch shows: read from the reports.
- Sections 3 and 4, what the kits and the models say: rule arithmetic on the skill texts and the lab's pile rules; the
  joiner red-team model (`docs/joiner_redteam_2026-10-07/final/fmodel.py`); and the lab engine with the Lancer captain
  swapped. None of these is measured at army scale. All three send normal hits to the front class first, which the
  reports contradict for thin back classes (ANALYSIS_1, section 4.2).

In the tables a minus change means fewer KRS losses or fewer enemy troops killed. A change of a few percent in a lab swap
is noise (Note 8). About 2.5 model points equal one skill level.

## 1. Short answer

1. Why Karol. The reports cannot say why the players chose him: which heroes they own, how far they had built them and
   what was convenient are not in the data. They do show why he was usable in that formation:
   - all three of his skills work for the whole side, and none needs Lancers;
   - KRS fielded few Lancers, so his Gen-12 stat block, which lands on the Lancers only, cost little: Lancers made 0 to
     9 percent of the visible kills on Karol sides;
   - in a Seigel and Aisling rally the Lancer captain is the only possible source of a rally widget, and Karol's Rally
     Troops' Attack 15 shows in all six KRS rallies;
   - his S1 cuts the damage every class takes, so it also covers the Marksmen;
   - one city fielded the same trio in both roles.
2. The record. Karol sides won 17 of 18 distinct battles. That is the record of two KRS accounts, Solchani and Hero Boy,
   not of Karol. Their garrisons out-ranked the 191 rallies in T12 depth, tier and panel. Their six rally wins are not
   explained by T12, because the beaten garrisons had equal or deeper T12 in B00014, B00022 and B00023, and in the model
   not by the Lancer slot either. No pair of battles differs only in the Lancer captain, and Flora never appears.
3. Karol against each alternative. These judgements rest on the kits and the models, not on the batch:
   - Dominic: I think Karol was the better pick. Dominic's main skill needs Lancers; five KRS garrisons had none, and the
     KRS Lancers that did exist died early.
   - Ursar: I do not think Karol was better than Ursar. In the garrisons without Lancers they come out level. In the
     garrisons with Lancers and in the rallies every lab reading puts Ursar ahead, and the model puts him level or ahead.
   - Estrella: I do not think Karol is better than Estrella as a garrison captain. In the lab her skills alone match or
     beat his in all twelve KRS garrisons, and with her garrison widget she is clearly better in the lab and in the
     model. As a rally captain the two are not separated: the model gives Karol 0 to 3 percent, all of it his rally
     widget; the lab gives Estrella the edge in five of six rallies in one reading and calls them level in the other.
   - Flora: as a garrison captain with her garrison widget Flora would have been better than Karol in both models; on
     skills alone they are level. As a rally captain Karol was at least as good as Flora. Flora never appears in the
     batch.
4. Still open. The rule arithmetic says Karol's S1 protects the Marksmen better than any of the other four. If normal hits
   reach the Marksmen at army scale, that could count for him; no model prices it fully (test K2). How Karol S2 stacks is
   open too (test K1), and so is how far the Lancer riders of Ursar and Dominic reach (tests K3 and K4).

## 2. What the batch shows

### 2.1 Who fielded which Lancer captain

Table 1. Lancer captains in the batch, distinct battles

| Lancer captain | Role | Accounts | Battles | Won | Lost |
|---|---|---|---|---|---|
| Karol | garrison | Solchani, Hero Boy | 12 | 11 | 1 |
| Karol | rally | Hero Boy | 6 | 6 | 0 |
| Estrella | garrison | UNI Hachuling, choppie's city, DeDe, Marty | 9 | 3 | 6 |
| Estrella | rally | UNI Hachuling, Cafe, Mari | 4 | 0 | 4 |
| Ursar | rally | NSR, choppie, Marty, JAMac8, Zeus666, UNI Ajeossi | 12 | 1 | 11 |
| Ursar | garrison | choppie's city | 2 | 1 | 1 |
| Dominic | rally | UNI Kuhmuk Jin | 1 | 1 | 0 |
| Flora | none | none | 0 | 0 | 0 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B1 | No pair of battles differs only in the Lancer captain; Karol never meets another Lancer captain under like inputs, and Flora does not appear | all | report | OBSERVED | |
| B2 | Within state 182 only the two KRS accounts used Karol; the UNI players used Ursar, Estrella and Dominic | B00004, B00011, B00012, B00015, B00016 | report | OBSERVED | |
| B3 | Garrison reports may name the city owner's captains rather than the actual leader, so B00019 and possibly B00018 may not be Karol-led | B00014, B00018, B00019 | report | OPEN | |
| B4 | 1,855,468 is the capacity of Hero Boy's city, not one army | B00009, B00010, B00014, B00022 to B00026 | report | OBSERVED | |

Evidence:

- B1: Karol sides are Solchani's panel (B00002, B00003, B00005, B00006, B00007, B00008, B00020, B00021) and Hero Boy
  (garrison B00009 and B00013, B00010, B00018, B00019; rally B00014, B00022 to B00026). The only same-account Lancer
  switches are choppie's garrison (Ursar in B00015 and B00016, Estrella in B00011 and B00014) and Marty (Ursar in the
  B00005 rally, Estrella in the B00022 to B00026 garrison), each with other changes or across roles.
- B2: REPORT_INDEX.csv: Ursar for UNI Ajeossi (B00011 and B00015 rallies), Estrella for UNI Hachuling (B00004 garrison,
  B00012 rally), Dominic for UNI Kuhmuk Jin (B00016 rally).
- B3: REPORT_INDEX.csv: Hero Boy's rally left his city with Seigel, Karol and Aisling and fought at 22:22:02 (B00014);
  his city's garrison fought with the same trio and his panel 16 seconds later, at 22:22:18 (B00019).
- B4: the class counts differ in every report that carries 1,855,468: rally Lancers 42,399 in B00024 to 223,260 in
  B00022; garrison Lancers 80,900 in B00010 and 145,522 in B00009. Marty's garrison likewise shows 1,849,516 in B00023,
  B00025 and B00026 after being wiped each time.

### 2.2 The Karol record belongs to two accounts

Table 2. Every battle with a Karol side

| Battle | Karol role | Account | Opponent Lancer captain | Karol side result | Karol side Lancers percent | Karol side tier | Opponent tier | Karol side Starfire | Opponent Starfire | Karol side panel edge |
|---|---|---|---|---|---|---|---|---|---|---|
| B00002 | garrison | Solchani | Ursar | won | 0 | 11.90 | 11.56 | 24 | 12 | 1.59 |
| B00003 | garrison | Solchani | Ursar | won | 6.0 | 11.91 | 11.40 | 23 | 3 | 2.17 |
| B00005 | garrison | Solchani | Ursar | won | 8.8 | 12.00 | 11.67 | 24 | 6 | 1.56 |
| B00006 | garrison | Solchani | Ursar | won | 6.3 | 12.00 | 11.57 | 24 | 4 | 1.51 |
| B00007 | garrison | Solchani | Ursar | won | 0.5 | 12.00 | 11.73 | 23 | 4 | 2.04 |
| B00008 | garrison | Solchani's panel | Ursar | won | 0 | 12.00 | 11.23 | 21 | 3 | 1.59 |
| B00009 | garrison | Hero Boy | Ursar | lost | 7.8 | 12.00 | 11.91 | 21 | 20 | 1.41 |
| B00010 | garrison | Hero Boy | Ursar | won | 4.4 | 12.00 | 11.47 | 24 | 16 | 2.88 |
| B00018 | garrison | Hero Boy | Estrella | won | 0 | 12.00 | 11.50 | 24 | 9 | 2.79 |
| B00019 | garrison | Hero Boy | Estrella | won | 0 | 12.00 | 11.73 | 24 | 9 | 2.79 |
| B00020 | garrison | Solchani | Ursar | won | 5.1 | 11.78 | 11.43 | 24 | 7 | 1.43 |
| B00021 | garrison | Solchani | Estrella | won | 0 | 11.90 | 11.36 | 24 | 9 | 3.09 |
| B00014 | rally | Hero Boy | Estrella | won | 6.8 | 11.97 | 12.00 | 18 | 24 | 1.06 |
| B00022 | rally | Hero Boy | Estrella | won | 12.0 | 11.93 | 12.00 | 13 | 24 | 0.77 |
| B00023 | rally | Hero Boy | Estrella | won | 6.7 | 11.94 | 12.00 | 21 | 24 | 0.77 |
| B00024 | rally | Hero Boy | Estrella | won | 2.3 | 12.00 | 12.00 | 21 | 19 | 0.77 |
| B00025 | rally | Hero Boy | Estrella | won | 7.0 | 11.99 | 11.98 | 18 | 20 | 0.77 |
| B00026 | rally | Hero Boy | Estrella | won | 4.7 | 12.00 | 11.98 | 24 | 19 | 0.77 |

The panel edge is defined in Note 2, the Lancer shares' sources in Note 3. Every KRS garrison ran Indomitable Wall at
level 24.

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B5 | The 11 KRS garrison wins came with far deeper T12, higher tier and a much stronger panel than the 191 rallies they beat | B00002, B00003, B00005 to B00008, B00010, B00018 to B00021 | report | OBSERVED | Note 2 |
| B6 | T12 does not explain the six KRS rally wins: in three of them the beaten garrison had equal or deeper T12, and per unit the garrisons were stronger | B00014, B00022 to B00026 | report | OBSERVED | Note 2 |
| B7 | Pets were off on six 191 rallies and on for every KRS side where read | B00005, B00007, B00010, B00018, B00019, B00021 | report | OBSERVED | |

Evidence:

- B5: features.json and Table 2: the KRS garrisons ran Indomitable Wall 24 and Starfire 21 to 24 at tier 11.78 to 12.00
  with a panel edge of 1.41 to 3.09. The 191 rallies they beat ran Starfire 3 to 16 at tier 11.23 to 11.73. The one Karol
  loss, B00009, came against the only 191 rally with Starfire 20, at tier 11.91.
- B6: build T12 levels, rally against garrison: B00014 Indomitable Wall 19, Meridian Phalanx 18 and Starfire 18 against
  24, 24 and 24; B00022 14, 10 and 13 against 24, 21 and 24; B00023 22, 21 and 21 against 24, 24 and 24. The rally's
  panel edge against Marty was 0.77. The visible differences are composition and size: Marty's garrisons ran 19 to 36
  percent Marksmen (348,075 to 642,022) against the rally's 35 to 43 percent (648,730 to 805,811), and B00022's garrison
  was 1.50 million against 1.86 million.
- B7: SPECIAL_BONUSES.csv, attacker "Attack Bonus (Pet Skill)" 0 in those six. The features.json pet column used to
  check only that the label was present and read yes for all six; it now reads the values (fixed 2026-10-13, flag 6).

### 2.3 What the Lancer captains' own rows show

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B8 | Every Karol, Estrella and Dominic skill row shows Triggered 1 and Kills 0, so the batch carries no counter that sizes these skills; only Ursar's counters move | all Karol, Estrella and Dominic sides | report | OBSERVED | |
| B9 | Ursar S3 stops when his side's Lancers stop while his S2 runs on the turn clock; on the 191 Ursar rallies the Lancers attacked for about 18 to 80 percent of the battle | Ursar sides | report | SUPPORTED | Note 4 |
| B10 | Ursar S3's own Kills were 1.0 to 15.7 percent of its side's Kills, and 1.0 to 8.4 percent against the KRS garrisons | Ursar sides | report | OBSERVED | |
| B11 | Karol S2's extra 30 percent against Lancers left no visible mark: the 191 rallies' Lancers stopped no earlier against Karol garrisons than against Estrella garrisons | B00002 to B00011, B00020 | report | OBSERVED | |

Evidence:

- B8: SKILLS.csv: 19 Karol sides, 14 Estrella sides and B00016's attacker Dominic S1, S2 and S3, each Triggered 1 and
  Kills 0 at level 5, with 112,078 Lancers on the Dominic side.
- B9: SKILLS.csv, Ursar S3 against S2: B00002 3 and 7, B00003 4 and 8, B00004 3 and 5, B00005 3 and 8, B00006 4 and 10,
  B00007 3 and 7, B00008 3 and 8, B00009 6 and 34, B00010 1 and 4, B00020 4 and 5; the 182 rally of B00011 9 and 11. The
  191 garrison of B00015 shows 6 and 6 with its Lancers alive. The army model assumes the Lancers live all battle.
- B10: S3 Kills over the enemy's losses plus injured: B00002 1.4, B00006 4.3, B00008 1.0, B00009 2.0, B00010 1.2, B00020
  8.4, B00011 10.5, B00015 rally 12.7, B00015 garrison 3.5, B00016 garrison 15.7 percent.
- B11: last Lancer attack dated by Ursar S3, at most turn: against Karol garrisons 7 in B00002, B00005, B00007 and B00008,
  9 in B00003, B00006 and B00020, 3 in B00010, 13 in B00009; against Estrella garrisons 7 in B00004 and 19 in B00011, a
  182 rally with 14 percent Lancers. Only two Estrella cases.

### 2.4 Widgets

Table 3. Widgets by role

| Captain | Widget | Works in a rally | Works in a garrison | Seen in the batch |
|---|---|---|---|---|
| Karol | Rally Troops' Attack 15 | yes | no | all six KRS rallies |
| Ursar | Rally Troops' Attack 15 | yes | no | every Ursar rally |
| Dominic | Rally Troops' Lethality 15 | yes | no | B00016 |
| Estrella | Defender Troops' Attack 15 | no | yes | the Estrella garrisons |
| Flora | Defender Troops' Health 15 | no | yes | not in the batch |

Seigel's widget, Defender Lethality, and Aisling's, Defender Defense, are both garrison-only. So in a Seigel and Aisling
rally the Lancer captain is the only possible rally widget, and in their garrison Estrella or Flora would add a third
garrison widget where Karol adds none.

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B12 | The widgets are role-gated in the reports | listed below | report | OBSERVED | Note 5 |
| B13 | A widget pools with the item and pet bonuses: plus 15 beside items 20 and pets 10 is worth times 1.115, not times 1.15 | B00009, B00014, B00015 | report | OBSERVED | |
| B14 | UNI Hachuling's Estrella garrison shows Defender Troops' Attack 15 with Defender Defense 0 and Defender Lethality 0 | B00004 | report | OBSERVED | Note 13 |

Evidence:

- B12: SPECIAL_BONUSES.csv. Attacker Rally Troops' Attack 15.0, the only rally line, in B00014 and B00022 to B00026. The
  KRS garrisons show only Defender Troops' Defense 15 and Defender Troops' Lethality 15, Aisling's and Seigel's widgets,
  and no Defender Attack row (for example the B00002 and B00008 defenders). Defender Troops' Attack 15 on the Estrella
  garrisons B00004, B00011, B00012, B00014, B00017, B00022, B00023, B00025 and B00026; the line is not captured in
  B00024. No rally line on the Estrella rallies B00012, B00018, B00019 and B00021. The Ursar rallies show 12.5 (NSR,
  B00002, B00004, B00008, B00010), 7.5 (Marty, B00005) and 15 elsewhere. B00016 shows Rally Troops' Lethality 30,
  Viveca's 15 plus Dominic's 15.
- B13: STATS.csv, Hero Boy's city at X 600 Y 592, the B00014 rally against the B00009 garrison. The panel shows bonus
  percentages, so a ratio is taken on one plus the percentage. Attack, where only the rally has a widget (Karol's Rally
  Attack): rally 4,602.1 against garrison 4,115.7, and the same for Lancer Attack, 3,761.7 against 3,362.2. Defense and
  Lethality, where only the garrison has widgets (Aisling's Defender Defense, Seigel's Defender Lethality): garrison
  4,294.1 against rally 3,839.5, and 3,730.5 against 3,334.2. Every one of these ratios is 1.1154 in favour of the side
  whose widget is active, which is 1.45 over 1.30: one plus items 0.20, pets 0.10 and the widget 0.15, over one plus
  items and pets. Health, which no widget touches, is 3,393.7 in both. Choppie's city, the B00014 garrison with Estrella against the
  B00015 garrison with Ursar: Infantry Attack 4,490.9 and 4,015.9, again 1.1154. This settles the widget pooling for
  Attack, Defense and Lethality; for Health it was already MEASURED (GAME_RULES 6t). The garrison Attack pool is 1.30, so
  the model's assumed garrison territory bonus of 10 points does not hold on these accounts.

### 2.5 The Lancer row and the hero block

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B15 | Infantry Attack minus Lancer Attack on one side follows the Lancer captain's generation: Karol sides 754 to 1,161 points, Dominic 591, Estrella 240 to 481, Seigel-led Ursar sides 23 to 136 | listed below | report | OBSERVED | Note 14 |
| B16 | Under GAME_RULES 6q the Gen 12 to Gen 16 block gap is 884.7 Attack points in a garrison and 986.8 in a widget rally; Hero Boy's gaps are below that and Solchani's above it | B00002, B00009, B00014 | report and rules | SUPPORTED | |
| B17 | Inside choppie's account the Ursar to Estrella switch shows the block difference once the widget factor is divided out: plus 184 points in B00014, close to the ladder's plus 170, but plus 401 in B00011, whose Lancer row is the outlier | B00011, B00014, B00015 | report | OBSERVED | |

Evidence:

- B15: STATS.csv: B00002 defender 4,222.7 and 3,062.0; B00009 defender 4,115.7 and 3,362.2; B00014 attacker 4,602.1 and
  3,761.7; B00016 attacker 3,908.9 and 3,317.7; Ursar B00005 attacker 4,188.3 and 4,052.8; B00011 and B00015 attackers
  22.9 apart. On the Hank-led B00020 rally the Lancer row is 183.8 above the Infantry row.
- B16: GAME_RULES 6q and `hero_stats.relayer_panel`: a lead hero's block enters the panel times the buff pool. Gen 12 to
  Gen 16 is 680.5 Attack points, times 1.30 in a garrison and times 1.45 in a widget rally. Hero Boy's gaps, 753.5 in the
  garrison and 840.4 in the rally, are below the block alone, so his Lancer gear sits about 101 base points above his
  Infantry's. Solchani's gaps, 944 to 1,161, exceed it. The Gen 12 block is workbook-verified; the Gen 16 block is
  PROVISIONAL; exclusive gear adds to the block (register row 21), so the KRS players' real Karol block is unknown.
- B17: Seigel's unchanged Infantry row fixes the Estrella and Aisling widget factor at 1.1154 (Attack 4,015.9 to 4,490.9,
  Defense 3,748.8 to 4,192.9). Ursar-led garrison Lancer Attack 3,985.6 (B00015, B00016); Estrella-led 4,251.4 (B00014)
  and 4,009.8 (B00011, B00017).

### 2.6 How many Lancers KRS fielded, and how they fared

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B18 | KRS fielded few Lancers, and visible Lancer rows made 0 to 9 percent of the kills on Karol sides, Marksmen 85 to 96 percent | Karol sides | report | OBSERVED | Note 1, Note 3 |
| B19 | The KRS rallies' thin Lancer groups were wiped while their Infantry and Marksmen survived, as on every winning side that faced enemy bursts; any Lancer-tied skill in that slot works only while such a group lives | B00014, B00022 to B00026 | report | OBSERVED | Note 1 |

Evidence:

- B18: Lancers 0 in the garrisons of B00002, B00008, B00018, B00019 and B00021, whose two class tiles sum exactly to the
  side totals (for example B00018 948,505 and 595,765 make 1,544,270; B00021 587,491 and 246,816 make 834,307; B00019
  706,079 and 529,261 make 1,235,340); 0.5 percent in B00007; 4.4 in B00010; 5.1 to 8.8 in B00003, B00005, B00006,
  B00009 and B00020; 2.3 to 12.0 in the rallies. PARTICIPANT_CLASS_ROWS.csv kill shares, for example B00022 attacker
  Lancers 9 percent, B00024 attacker 0, B00002 defender 0.
- B19: PARTICIPANT_CLASS_ROWS.csv: Lancers kept 0 percent in B00014, B00023, B00024, B00025 and B00026 and 19 percent in
  B00022; Infantry kept 28 to 60 and Marksmen 32 to 77. ANALYSIS_1 F7.

### 2.7 Marksmen

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B20 | The losing Estrella garrisons' Marksmen stopped attacking 31 to 87 percent of the way through, while the Karol rallies' Aisling S3 equalled S2 to the end; the KRS garrisons' visible Marksmen lost 5 to 72 percent while their Infantry still stood | B00014, B00022 to B00026; KRS garrisons | report | OBSERVED | |
| B21 | How much Karol S1's cover of the Marksmen was worth in these battles | same | report | OPEN | |

Evidence: SKILLS.csv defender Aisling S3 and S2: 13 and 15 (B00014); 6 and 14, 7 and 20, 9 and 16, 6 and 20, 9 and 23
(B00022 to B00026). PARTICIPANT_CLASS_ROWS.csv, for example B00002 defender Marksmen 47.0 percent kept against Infantry
61.7. Where the enemy's damage lands decides how much Karol S1's cover of the Marksmen is worth, and the batch cannot
separate that from composition: Marty's garrisons were thin in Marksmen.

### 2.8 Comparisons the batch allows

Table 4. The same NSR rally against two Karol garrisons and one Estrella garrison

| Battle | Garrison Lancer captain | Garrison account | Garrison kills per garrison Marksman per turn | NSR casualties inflicted per turn | Garrison Indomitable Wall | Garrison Starfire | Garrison Lancers percent |
|---|---|---|---|---|---|---|---|
| B00002 | Karol | Solchani | 0.219 | 45,900 | 24 | 24 | 0 |
| B00008 | Karol | Solchani's panel | 0.213 | 48,300 | 24 | 21 | 0 |
| B00004 | Estrella | UNI Hachuling | 0.252 | 56,500 | 9 | 14 | 13 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B22 | Against the same NSR rally the Estrella garrison killed more per Marksman per turn than the two Karol garrisons, although its Marksman Attack times Lethality was 13 percent lower, and it also lost troops faster | B00002, B00004, B00008 | report | OBSERVED | Note 25 |
| B23 | The closest Lancer-only pair has no power: every rally was wiped and the garrison kept 85.3, 85.7 and 80.6 percent | B00010, B00018, B00019 | report | OBSERVED | |
| B24 | The same two accounts swapped roles and the rally won both times | B00009, B00014 | report | OBSERVED | |

Evidence:

- B22: NSR's rally had the same Infantry Defense and Health, 3,526.4 and 2,774.4, in all three. Marksman Attack times
  Lethality of the garrison 1,279 in B00004 against 1,469 for the Karol garrisons. The comparison is confounded: joiners
  (B00004 Blanchette three times and Jessie; B00002 Elif, Ligeia and Wu Ming; B00008 Ligeia and Jessie three times), T12
  depth and Lancers all differ. What it means is OPEN.
- B23: B00010 (NSR, Hank, Ursar, Viveca) against B00018 and B00019 (Cafe, Hank, Estrella, Viveca), all against Hero Boy's
  Karol garrison, pets off on all three rallies. At a panel edge of 0.35 to 0.36 no captain could change the outcome;
  a lab swap of Ursar and Estrella moves the garrison's survivors by 2 points or less (B00010 89.3 to 88.6, B00018 84.2 to
  85.9). Other differences remain: Starfire 16 against 9, Infantry Attack 3,860.5 against 3,470.7, Rally Attack line 12.5
  against none, garrison 1.86 million against 1.54 and 1.24 million, B00010's garrison had 80,900 Lancers where B00018's
  and B00019's had none, and the joiners. Side observation from single samples: normalised by own Marksmen and the law
  index, Viveca S2 Kills per firing were about 1.8 times higher on the Ursar side (55.4 against 30.5 and 28.3), which fits
  Ursar S2 reaching bursts (ADOPTED), with 1 to 3 firings per side; suggestive only.
- B24: B00009, 22:15:16: choppie's Ursar rally beat Hero Boy's Karol garrison. B00014, 22:22:02: Hero Boy's Karol rally
  beat choppie's Estrella garrison. Trios, joiners and compositions changed between the two (ANALYSIS_1 F15).

Other pairs are not like-for-like. Choppie's garrison with Ursar (B00015) and with Estrella (B00011, B00017) both beat the
same UNI rally, but the Marksman captain, the troops (1.78 against 1.48 million), the Lancer share (20 against 6 percent),
the widgets and the reinforcers changed too. In B00015 and B00016 an Ursar rally lost and a Dominic rally won against
choppie's Ursar garrison two minutes apart, but the rally accounts differ and the garrison changed from 45-20-35 with
624,215 Marksmen to 69-18-14 with 209,374. B00002 and B00021 (Ursar against Estrella in Hank and Viveca rallies against
Solchani) differ in pets, panels and garrison size, since B00021 hit B00002's survivors.

### 2.9 Dominic's only battle

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B25 | Dominic's rally kept all its visible Lancers because the garrison's Viveca S2 never fired; per Lancer per turn they killed less than the Ursar garrison's Lancers in the same battle | B00016 | report | OBSERVED | Note 1 |
| B26 | The three engines encode Dominic S2 three different ways, and none has been checked against its Triggered 1 and Kills 0 row | B00016 | report and engine code | OPEN | |

Evidence:

- B25: PARTICIPANT_CLASS_ROWS.csv: Dominic-side Lancers 2,664 and 20,185, kept 100 percent over 40 to 41 turns, Kills
  1,163 and 7,330, about 0.0092 per Lancer per turn. The Ursar-led garrison's Lancers: 164,475, Kills 60,829 over an 18
  to 19 turn Lancer life, about 0.020 per starting Lancer per turn, with a Lancer Attack times Lethality 1.55 times
  higher. The garrison's casualty columns are discussed in ANALYSIS_1 Note 20.
- B26: the lab adds 60 percent into the Lancers' damage-dealt pile on their attacks plus a 25 percent target factor; the
  joiner model treats it as a per-attack burst with expected value 0.6; production leaves the 60 percent row inert and
  applies the target factor. The SKILLS.csv text says Lancers deal 60 percent extra damage per attack, a catalog
  paraphrase; hero_skills.json says their damage dealt per attack rises by 60 percent.

### 2.10 The KRS garrisons' joiners

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| B27 | The KRS Karol garrisons' first identified joiners differ battle by battle and from the rally four the model used | KRS garrisons | report | OBSERVED | |

Evidence for B27: JOINER_SKILLS.csv: Ligeia in 8 of 12 garrisons (twice in B00010 and B00021), Wu Ming in B00002, B00003,
B00007, B00009 (twice) and B00010, Bradley with Seo-yoon in B00005, B00006 and B00020, Jessie three times in B00008.
Ligeia sits in Estrella S1's pile and Wu Ming in Karol S1's. The lab swaps in section 4.2 use each battle's own first four
joiners, so they carry this battle-by-battle dilution. The model's garrison verdict uses the KRS rally four (Ligeia, Nora,
Elif, Jessie) instead.

## 3. What the kits say

### 3.1 The five kits at level 5

Table 5. What each skill does and where it lands

| Captain | Skill | What it does at level 5 | Where it lands | Needs Lancers | Label | Notes |
|---|---|---|---|---|---|---|
| Karol | S1 | all troops take 20 percent less damage | own damage-taken divisor, every class | no | MEASURED | Note 15 |
| Karol | S2 | all troops deal 25 percent more damage to Infantry and 30 percent more to Lancers | two readings, Table 6 | no | OPEN | |
| Karol | S3 | all troops gain 15 percent Attack and 10 percent Defense | hero Attack and Defense piles | no | ADOPTED | Note 16 |
| Karol | widget | Rally Troops' Attack plus 15 | special pool, rally only | no | MEASURED | Note 5 |
| Dominic | S1 | all troops deal 20 percent more damage | damage-dealt pile | no | MEASURED | |
| Dominic | S2 | Lancers deal 60 percent more per attack and a poisoned target takes 25 percent more for 1 turn | Lancer damage dealt and a target factor | yes | ADOPTED | Note 4 |
| Dominic | S3 | Infantry and Marksmen take 15 percent less and deal 15 percent more damage | damage-taken divisor and damage-dealt pile | no | ADOPTED | |
| Dominic | widget | Rally Troops' Lethality plus 15 | special pool, rally only | no | MEASURED | Note 5 |
| Ursar | S1 | all enemy troops lose 25 percent Attack | enemy Attack divisor | no | ADOPTED | |
| Ursar | S2 | every 2 turns Lancer and Marksman Lethality plus 30 percent for 2 turns and enemy Defense minus 30 percent for 1 turn | hero Lethality pile and enemy Defense divisor | no | ADOPTED | Note 17 |
| Ursar | S3 | every 2 Lancer attacks 100 percent extra Lancer damage and the target takes 25 percent more for 1 turn | Lancer burst and a target factor | yes | ADOPTED | Note 4 |
| Ursar | widget | Rally Troops' Attack plus 15 | special pool, rally only | no | MEASURED | Note 5 |
| Estrella | S1 | all enemy troops lose 25 percent Defense | enemy Defense divisor | no | MEASURED | Note 15 |
| Estrella | S2 | all troops gain 15 percent Attack and 10 percent Defense | hero Attack and Defense piles | no | ADOPTED | Note 16 |
| Estrella | S3 | Infantry take 25 percent less damage and Lancers deal 25 percent more | Infantry damage-taken divisor and Lancer damage-dealt pile | Lancer half only | ADOPTED | |
| Estrella | widget | Defender Troops' Attack plus 15 | special pool, garrison only | no | MEASURED | Note 5 |
| Flora | S1 | each attack has a 50 percent chance to make enemies take 50 percent more damage | target curse, its own factor, about 25 percent on average | no | ADOPTED | Note 18 |
| Flora | S2 | Infantry take 25 percent less damage and Lancer joint attacks deal 25 percent extra | Infantry damage-taken divisor and a Lancer row | Lancer half only | ADOPTED | |
| Flora | S3 | every 4 turns for 2 turns enemy Infantry take 30 percent more and enemy Marksmen deal 30 percent less | target factor and enemy damage-dealt divisor | no | ADOPTED | |
| Flora | widget | Defender Troops' Health plus 15 | special pool, garrison only | no | MEASURED | Note 5 |

Table 6. Karol S2, the two readings

| Reading | What it does | Worth against enemy Infantry beside Seigel and Aisling | Worth beside them and the 182 four | Label |
|---|---|---|---|---|
| lab reading | adds 25 points against Infantry targets and 30 against Lancer targets into the damage-dealt pile that Aisling S1 already fills, nothing against Marksmen | 1.208 | 1.156 | ADOPTED |
| catalog reading | the enemy's Infantry takes 25 percent more and its Lancers 30 percent more, as a factor of its own | 1.25 | 1.25 | ADOPTED |

No battle separates the two readings. Read the catalog's way, Karol gains 3.3 to 4.9 percent in the model, and in the lab
engine the KRS garrisons lose 8 percent fewer troops (lower in 12 of 12) and the KRS rallies kill 11 percent more (test
K1).

### 3.2 Overlap with Seigel, Aisling and the 182 joiners

The 182 four here are Ligeia, Nora, Elif and Jessie, the joiners of the B00024 KRS rally.

Table 7. What each row is worth after the piles the others already fill

| Row | Shares a pile with | Worth beside Seigel and Aisling | Worth beside them and the 182 four | Label |
|---|---|---|---|---|
| Karol S1 on Infantry | Seigel S3 | 1.160 | 1.143 | SUPPORTED |
| Karol S1 on Marksmen | Nora among the four | 1.20 | 1.174 | MEASURED |
| Karol S2 lab reading against Infantry | Aisling S1, Jessie, Nora | 1.208 | 1.156 | ADOPTED |
| Karol S3 Attack | none | 1.15 | 1.15 | ADOPTED |
| Estrella S1 | Ligeia among the four | 1.25 | 1.200 | MEASURED |
| Estrella S3 on Infantry | Seigel S3, Nora | 1.200 | 1.179 | SUPPORTED |
| Ursar S1 against enemy Lancer and Marksman hits | Seigel S2, Elif | 1.185 | 1.156 | ADOPTED |
| Ursar S1 against enemy Infantry hits | Elif among the four | 1.25 | 1.20 | ADOPTED |
| Ursar S2 Lethality | none | 1.30 | 1.30 | MEASURED |
| Dominic S1 and S3 on Infantry and Marksmen | Aisling S1, Jessie, Nora | 1.292 | 1.219 | MEASURED |
| Flora S1 | none, its own factor | 1.25 | 1.25 | ADOPTED |
| Flora S3 enemy Marksman cut | Aisling S2 | 1.120 | 1.120 | ADOPTED |

Labels: the pooling of damage-taken cuts is SUPPORTED, chosen after H01 to H10; enemy stat cuts divide, MEASURED for
Defense on Hendrik and by analogy for Attack; the hero Lethality pile is undiluted by pets and widgets, MEASURED (C05,
C06); damage-dealt rows add in one pile, MEASURED for Jasser and Aisling S1 (register row 4). Flora S2 on Infantry is worth
the same as Estrella S3.

### 3.3 Rule arithmetic at 0 percent Lancers

O is the factor on our Marksmen's hits into the enemy Infantry front. TI is our Infantry's toughness against enemy
Marksman hits. TM is our Marksmen's toughness against enemy Marksman hits. Lancer-tied rows are dropped. O times TI is the
reading where the enemy's damage lands on our Infantry front; O times TM is the reading where it lands on our Marksmen.
Both products are shown because the class-spread question is open (ANALYSIS_1 M2). Note 19.

Table 8. Captains only

| Kit | Role | O | TI | TM | O times TI | O times TM |
|---|---|---|---|---|---|---|
| Karol, lab reading of S2 | rally | 1.550 | 1.276 | 1.320 | 1.978 | 2.046 |
| Karol, catalog reading of S2 | rally | 1.603 | 1.276 | 1.320 | 2.046 | 2.116 |
| Estrella | rally | 1.438 | 1.320 | 1.100 | 1.898 | 1.581 |
| Ursar | rally | 1.667 | 1.185 | 1.185 | 1.976 | 1.976 |
| Dominic | rally | 1.441 | 1.120 | 1.150 | 1.614 | 1.657 |
| Flora | rally | 1.438 | 1.344 | 1.120 | 1.932 | 1.610 |
| Karol, lab reading of S2 | garrison | 1.390 | 1.276 | 1.320 | 1.773 | 1.834 |
| Karol, catalog reading of S2 | garrison | 1.438 | 1.276 | 1.320 | 1.834 | 1.898 |
| Estrella | garrison | 1.592 | 1.320 | 1.100 | 2.101 | 1.751 |
| Ursar | garrison | 1.495 | 1.185 | 1.185 | 1.772 | 1.772 |
| Dominic | garrison | 1.292 | 1.120 | 1.150 | 1.447 | 1.485 |
| Flora | garrison | 1.438 | 1.499 | 1.249 | 2.155 | 1.796 |

Table 9. With the 182 four

| Kit | Role | O | TI | TM | O times TI | O times TM |
|---|---|---|---|---|---|---|
| Karol, lab reading of S2 | rally | 1.483 | 1.257 | 1.291 | 1.864 | 1.915 |
| Karol, catalog reading of S2 | rally | 1.603 | 1.257 | 1.291 | 2.016 | 2.070 |
| Estrella | rally | 1.380 | 1.296 | 1.100 | 1.789 | 1.518 |
| Ursar | rally | 1.624 | 1.156 | 1.156 | 1.878 | 1.878 |
| Dominic | rally | 1.359 | 1.107 | 1.130 | 1.505 | 1.537 |
| Flora | rally | 1.438 | 1.320 | 1.120 | 1.898 | 1.610 |
| Karol, lab reading of S2 | garrison | 1.330 | 1.257 | 1.291 | 1.672 | 1.717 |
| Karol, catalog reading of S2 | garrison | 1.438 | 1.257 | 1.291 | 1.807 | 1.856 |
| Estrella | garrison | 1.528 | 1.296 | 1.100 | 1.981 | 1.681 |
| Ursar | garrison | 1.456 | 1.156 | 1.156 | 1.684 | 1.684 |
| Dominic | garrison | 1.219 | 1.107 | 1.130 | 1.349 | 1.378 |
| Flora | garrison | 1.438 | 1.473 | 1.249 | 2.117 | 1.796 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| A1 | If the enemy's damage lands on our Infantry front, Estrella and Flora lead as garrison captains by 15 to 22 percent over Karol; as rally captains Karol, Ursar and Flora are within 3 percent of each other, with Dominic last | no battle | rule arithmetic | ASSUMED | Note 19 |
| A2 | If it lands on our Marksmen, Karol leads in both roles, because his S1 covers the Marksmen | no battle | rule arithmetic | ASSUMED | Note 19 |

## 4. What the models say

### 4.1 The joiner model

Each percent is how much larger an enemy, with the same composition and panels, the side with that Lancer captain can
still beat than the Karol side can. It is the worst case over the standard enemy shapes and both pooling scopes, with
procs on, level 5, widgets at 15. MODEL output, not the battle engine and not measured at army scale (Note 6).

Table 10. Garrison, with the 182 four and each captain's own generation block, riders on

| Formation | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|
| 64-0-36 | -13 | -2 | 10 | 9 |
| 55-6-39 | 4 | 12 | 14 | 13 |
| 5-1-4 | 5 | 13 | 15 | 13 |
| 4-2-4 | 6 | 16 | 16 | 13 |

Table 11. Rally against the owner's S3 garrison, with the 182 four and own generation blocks, riders on

| Formation | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|
| 55-5-40 | 4 | 12 | -1 | -3 |
| 5-1-4 | 5 | 13 | 0 | -2 |
| 4-2-4 | 5 | 16 | 0 | -2 |

Table 12. Riders off, the bound for Lancers that die at once; against Karol with S2 read the lab's way

| Role | Lancer share percent | Dominic | Ursar | Estrella | Flora |
|---|---|---|---|---|---|
| rally | 5 | -12.9 | 1.3 | -2.1 | -2.8 |
| rally | 10 | -12.8 | 2.0 | -1.9 | -3.0 |
| rally | 20 | -12.7 | 3.9 | -1.0 | -3.2 |
| garrison | 5 | -13.0 | 0.4 | 11.9 | 11.6 |
| garrison | 10 | -12.9 | 1.4 | 12.6 | 11.6 |
| garrison | 20 | -12.8 | 3.1 | 13.4 | 11.5 |

Table 13. What each part is worth: percent lost when that part is removed, 182 four, generation-15 blocks

| Role | Formation | Captain | Over an empty slot | Skill 1 | Skill 2 | Skill 3 | Widget |
|---|---|---|---|---|---|---|---|
| garrison | 64-0-36 | Karol | 41 | 10 | 10 | 17 | 0 |
| garrison | 64-0-36 | Dominic | 22 | 7 | 0 | 13 | 0 |
| garrison | 64-0-36 | Ursar | 38 | 10 | 25 | 0 | 0 |
| garrison | 64-0-36 | Estrella | 55 | 13 | 17 | 10 | 7 |
| garrison | 64-0-36 | Flora | 54 | 16 | 9 | 13 | 8 |
| rally | 55-5-40 | Karol | 52 | 10 | 10 | 17 | 8 |
| rally | 55-5-40 | Dominic | 56 | 8 | 19 | 12 | 8 |
| rally | 55-5-40 | Ursar | 65 | 10 | 26 | 11 | 8 |
| rally | 55-5-40 | Estrella | 47 | 13 | 17 | 12 | 0 |
| rally | 55-5-40 | Flora | 47 | 16 | 11 | 14 | 0 |

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| M1 | As garrison captains Estrella and Flora are 9 to 16 percent ahead of Karol at every formation; about 7 to 8 points of that is their garrison widget, and on skills alone Flora is about level with Karol and Estrella is level with him if Karol S2 is read the catalog way | model | model | ASSUMED | Note 5, Note 7 |
| M2 | As rally captains Ursar is 12 to 16 and Dominic 4 to 5 percent ahead with riders on; with riders off Ursar is 1 to 4 ahead and Dominic about 13 behind | model | model | ADOPTED | Note 7 |
| M3 | As rally captains Karol is 0 to 3 percent ahead of Estrella and Flora, all of it his rally widget, worth 8 percent; on skills alone Estrella is 4.3 and Flora 3.6 percent ahead of Karol | model | model | ADOPTED | |
| M4 | The model ranks Karol first only in a rally with no Lancers, and with riders off he stays level with Ursar and ahead of the other three at 5 to 10 percent Lancers | model | model | ADOPTED | Note 7 |
| M5 | The Lancer slot cannot explain the KRS rally wins: the Karol rally breaks even only against a garrison 0.67 of its size, yet won at equal size, and the best swap moves the break-even by 12 to 16 percent | B00023, B00025, B00026 | model and report | OBSERVED | |

Evidence:

- M1: results_lancer_slot_20261012.json. At 64-0-36 with no joiners Flora is 6 percent ahead. The model's limits matter
  here: normal hits go to the front only, so Karol S1's cover of the Marksmen is never priced; its garrison special pool
  assumes a territory bonus the batch contradicts (B13); and its garrison verdict uses the rally four, not the KRS
  garrisons' own joiners (B27).
- M3: the widget-free comparison run of the model analyst.
- M4: at 60-0-40 the rally numbers are Ursar -2, Estrella -5, Flora -5 and Dominic -13 against Karol.
- M5: REPORT_INDEX.csv: B00023, B00025 and B00026 were rally wins at 1,855,468 against 1,849,516. The model's opponent
  carries the owner's joiners and equal panels, while the KRS rally's real panel edge was 0.77 and the garrisons had a
  Gatot shield; a 12 to 16 percent swing still cannot close a gap of about 50 percent.

### 4.2 The lab engine with the Lancer captain swapped

Setup: the replay inputs, with Karol replaced in the KRS Lancer slot and everything else kept, including the panel that
carries Karol's Gen-12 block and, on the rallies, his widget line; 30 runs on seeds common to every variant (Note 8).
Two readings:

- Default: front-first. It reproduces the real KRS garrison casualties at 0.84 to 1.49 times (Note 12), but loses the
  KRS rallies that really won (Note 11).
- W13: bursts reach every standing class at full size and the Marksman toughness above T6 is held at the T6 value. It is
  the only lab reading that reproduces the KRS rally wins; it is an ASSUMED what-if (Note 20).

The B00008, B00009 and B00010 rows were re-run on 2026-10-13 with the corrected replay inputs: the report's own troop
tiles, with their tier and FC badges (ANALYSIS_1, Table 2). "With widget" means the candidate's own
widget added, for Estrella and Flora in a garrison, or Karol's rally line removed and the candidate's put in its place,
in a rally; ownership is ASSUMED (Note 5).

Table 14. Garrison slot, default reading: change in KRS losses against Karol, percent

| Battle | KRS Lancers percent | Dominic | Ursar | Estrella skills only | Estrella with widget | Flora skills only | Flora with widget |
|---|---|---|---|---|---|---|---|
| B00002 | 0 | 26.6 | 3.2 | -1.4 | -16.6 | 3.7 | -10.9 |
| B00003 | 6.0 | -1.5 | -8.9 | -1.9 | -13.9 | 3.9 | -10.7 |
| B00005 | 8.8 | -4.3 | -20.8 | -9.6 | -23.5 | -2.2 | -15.5 |
| B00006 | 6.3 | -1.7 | -19.5 | -10.6 | -20.4 | -7.4 | -20.0 |
| B00007 | 0.5 | -4.2 | -15.4 | -1.6 | -17.3 | -0.7 | -14.4 |
| B00008 | 0 | 6.3 | -7.2 | -9.8 | -23.1 | -3.1 | -21.7 |
| B00009 | 7.8 | -0.8 | -15.7 | -1.8 | -14.5 | 7.1 | -9.3 |
| B00010 | 4.4 | -0.8 | -4.0 | 0.3 | -8.9 | 12.2 | -2.8 |
| B00018 | 0 | 24.2 | 8.6 | -1.7 | -16.3 | 2.9 | -10.8 |
| B00019 | 0 | 27.5 | -1.9 | -10.8 | -22.1 | 0.6 | -13.6 |
| B00020 | 5.1 | -9.6 | -23.4 | -12.7 | -24.5 | -5.2 | -19.3 |
| B00021 | 0 | 24.8 | 5.4 | 0.4 | -10.9 | 2.7 | -11.4 |

Table 15. Garrison slot, W13 reading: change in KRS losses against Karol, percent

| Battle | Dominic | Ursar | Estrella skills only | Estrella with widget | Flora skills only | Flora with widget |
|---|---|---|---|---|---|---|
| B00002 | 24.2 | -3.3 | 1.0 | -15.9 | 2.9 | -11.7 |
| B00003 | 6.1 | -9.5 | -2.3 | -15.9 | 3.3 | -10.8 |
| B00005 | 2.7 | -18.6 | -8.2 | -21.7 | 6.9 | -8.5 |
| B00006 | 1.1 | -20.0 | -10.3 | -22.3 | -3.5 | -16.7 |
| B00007 | 8.9 | -8.6 | -2.6 | -15.6 | -2.9 | -15.7 |
| B00008 | 26.8 | -16.4 | -12.3 | -28.2 | -3.5 | -22.3 |
| B00009 | 11.0 | -15.3 | -0.9 | -14.0 | 15.1 | 0.0 |
| B00010 | 5.5 | -5.4 | 2.1 | -4.7 | 11.3 | -3.5 |
| B00018 | 18.5 | 3.5 | -4.8 | -20.3 | 0.9 | -12.4 |
| B00019 | 22.8 | -4.6 | -10.6 | -20.5 | -2.0 | -15.1 |
| B00020 | 2.6 | -26.0 | -11.3 | -23.2 | -1.5 | -17.0 |
| B00021 | 19.2 | -1.2 | -2.1 | -16.8 | 3.1 | -10.7 |

Table 16. Garrison slot, default reading, widget at the batch's value of 1.1154: change in KRS losses against Karol,
percent

| Battle | Estrella with widget | Flora with widget |
|---|---|---|
| B00002 | -12.8 | -7.9 |
| B00006 | -18.4 | -17.5 |
| B00009 | -11.1 | -5.5 |
| B00019 | -20.3 | -10.8 |

Table 17. Rally slot, default reading, where the KRS rally loses: change in enemy troops killed against Karol, percent

| Battle | Ursar | Dominic with his widget | Estrella, widget at the batch's value | Flora, widget at the batch's value |
|---|---|---|---|---|
| B00014 | 27.4 | 4.6 | 5.1 | -2.0 |
| B00022 | 28.7 | 6.2 | 10.6 | -0.4 |
| B00023 | 25.9 | 3.4 | 9.7 | 0.4 |
| B00024 | 40.0 | 0.5 | -4.1 | -5.7 |
| B00025 | 28.8 | 6.2 | 14.4 | 1.7 |
| B00026 | 31.7 | 10.8 | 8.5 | 2.6 |

Table 18. Rally slot, default reading: KRS win share, percent

| Battle | Karol | Ursar | Dominic with his widget | Estrella, widget at the batch's value | Flora, widget at the batch's value |
|---|---|---|---|---|---|
| B00014 | 0 | 7 | 0 | 0 | 0 |
| B00022 | 3 | 33 | 7 | 17 | 3 |
| B00023 | 0 | 0 | 0 | 0 | 0 |
| B00024 | 0 | 40 | 0 | 0 | 0 |
| B00025 | 0 | 13 | 7 | 13 | 3 |
| B00026 | 3 | 70 | 20 | 17 | 7 |

Table 19. Rally slot, W13 reading, where the KRS rally wins: change in KRS losses against Karol, percent

| Battle | Ursar | Estrella with widget | Dominic with his widget | Flora with widget |
|---|---|---|---|---|
| B00022 | -17.7 | 0.6 | 13.0 | 14.6 |
| B00023 | -14.6 | -2.8 | 14.9 | 22.6 |
| B00024 | -14.6 | 7.5 | 15.0 | 13.6 |
| B00025 | -16.0 | -1.0 | 13.1 | 23.8 |
| B00026 | -12.9 | -1.0 | 5.9 | 19.7 |

Table 20. Rally slot, W13 reading: KRS win share, percent

| Battle | Karol | Ursar | Estrella with widget | Dominic with his widget | Flora with widget |
|---|---|---|---|---|---|
| B00022 | 90 | 100 | 93 | 13 | 0 |
| B00023 | 100 | 100 | 100 | 100 | 97 |
| B00024 | 73 | 100 | 50 | 10 | 10 |
| B00025 | 100 | 100 | 100 | 100 | 100 |
| B00026 | 100 | 100 | 100 | 100 | 100 |

In B00014 under W13 the KRS rally loses with every captain except Ursar, at 17 percent; enemy troops killed change by
19.3 percent for Ursar, -2.1 for Estrella, -10.6 for Dominic and -15.0 for Flora.

| Id | Claim | Battles | Source | Label | Notes |
|---|---|---|---|---|---|
| L1 | The slot's side-wide skills matter far more than which of the five fills it: removing Karol's three skills raises KRS garrison losses by a median 72 percent and cuts rally kills by 39 percent | all KRS sides | engine run | OBSERVED | |
| L2 | Garrison, skills only: Estrella's skills match or beat Karol's in all twelve KRS garrisons, never more than 0.4 percent worse in the default reading or 2.1 in W13, and 10 to 13 percent better in B00005, B00006, B00008, B00019 and B00020 | KRS garrisons | engine run | OBSERVED | Note 8 |
| L3 | Garrison, skills only: Flora's are level with Karol's, Ursar's are better wherever the garrison had Lancers and mixed where it had none, and Dominic's are 24 to 28 percent worse in four of the five garrisons without Lancers | KRS garrisons | engine run | OBSERVED | Note 8 |
| L4 | Garrison with their own widget: Estrella and Flora are better than Karol in every KRS garrison | KRS garrisons | engine run | OBSERVED | Note 5, Note 9 |
| L5 | Rally under W13: Ursar is better than Karol in all five KRS rally wins, Estrella level, Dominic and Flora worse | B00022 to B00026 | engine run | OBSERVED | Note 20 |
| L6 | Rally under the default reading: Ursar kills 26 to 40 percent more than Karol, or 6 to 15 percent more if his S3 stops at once; Estrella about 9 percent more at the median, higher in five of six; Flora about the same; Dominic 0.5 to 10.8 percent more with his S2 running all battle and 19 to 23 percent fewer without it | B00014, B00022 to B00026 | engine run | OBSERVED | Note 11 |
| L7 | B00010 is not a zero-Lancer garrison; with its 80,900 Lancers Dominic comes out level with Karol (0.8 percent fewer losses) and Ursar 4.0 percent better, where the first replay's counts had them 23 and 2 percent worse | B00010 | engine run | OBSERVED | |
| L8 | No Lancer-slot swap fixes either lab miss: B00009 stays a KRS garrison win under every hero, and the best rally swap still loses far more troops than the real winner did | B00009, B00026 | engine run | OBSERVED | |

Evidence:

- L1: default reading, Karol's skills removed: KRS garrison win share 93 to 65 percent on average (B00002 50, B00006 13,
  B00008 0, B00009 0, B00020 13); rally kills 35 to 41 percent lower.
- L2 and L3: Tables 14 and 15. Ursar with Lancers, default: 4.0 to 23.4 percent fewer losses in B00003, B00005, B00006,
  B00007, B00009, B00010 and B00020; removing his S3 changes this little, so his garrison edge sits in S1 and S2. Ursar
  without Lancers, default: from 7.2 percent better (B00008) to 8.6 percent worse (B00018).
- L4: at the batch's widget value Estrella is 11.1 to 20.3 and Flora 5.5 to 17.5 percent better in four garrisons (Table
  16); with a stand-alone widget under W13 Estrella is 10.3 to 27.8 and Flora 0 to 20.7 percent better (Table 15).
- L5: Table 19 and Table 20. Ursar wins B00022 and B00024 in every run against Karol's 90 and 73 percent.
- L6: Tables 17 and 18; Ursar without S3 6.0 to 14.5 percent, median about 10; Dominic without S2 19 to 23 percent fewer
  kills, from `lab_lancer_tied_bound.json`.
- L7: the earlier swap on the first replay's counts had Dominic 23 and Ursar 2 percent worse in B00010.
- L8: B00009 KRS garrison win share 87 to 100 percent under every hero. B00026 with Ursar: the lab rally wins 70 percent
  of runs but loses 1,428,285 of 1,855,468 troops, 77 percent, against 837,113, 45 percent, in the real battle.

## 5. Verdict, candidate by candidate

Table 21. Karol against each alternative

| Candidate | Role | Verdict | Rests on | Label |
|---|---|---|---|---|
| Dominic | garrison | Karol better | Dominic S2 cannot fire without Lancers, and five KRS garrisons had none | ADOPTED |
| Dominic | rally | Karol better | thin Lancers died early; every reading that lets them die puts Dominic behind | ADOPTED |
| Ursar | garrison | Ursar at least level, better where the garrison had Lancers | lab readings and the model | ADOPTED |
| Ursar | rally | Ursar better in every lab reading, level to better in the model | lab readings and the model | ADOPTED |
| Estrella | garrison, skills only | Estrella level or better | lab readings | ADOPTED |
| Estrella | garrison, with her widget | Estrella better | widget ownership | ASSUMED |
| Estrella | rally | not separated | the model and the lab disagree on the sign | OPEN |
| Flora | garrison, skills only | level | lab readings and the model | ADOPTED |
| Flora | garrison, with her widget | Flora better | widget ownership | ASSUMED |
| Flora | rally | Karol at least as good | lab W13 and the model | ADOPTED |

In plain words:

- I think Karol was a better pick than Dominic for these formations. Dominic's edge in any reading comes from his S2
  running on all damage for the whole battle, and the batch shows thin Lancer groups dying early (B19, B9).
- I do not think Karol was a better pick than Ursar. In the KRS garrisons without Lancers they were level; everywhere
  else Ursar comes out ahead in the lab, and the model puts him level or ahead.
- I do not think Karol is better than Estrella as a garrison captain. Her skills alone are level with his or better in
  every KRS garrison in both lab readings, and her garrison widget, if owned, adds a clear margin. As a rally captain I
  cannot separate them: the model gives Karol 0 to 3 percent, all of it his rally widget, and the lab gives Estrella about
  9 percent more kills in one reading and calls them level in the other.
- As a garrison captain Flora with her widget would have been better than Karol; on skills alone they are level. As a
  rally captain Karol was at least as good as Flora.
- What made Karol a sound pick is factual: a side-wide kit at 0 to 12 percent Lancers, the only possible rally widget in
  a Seigel and Aisling rally, and the broadest Marksman cover of the five. Nothing in the batch shows he was better than
  Estrella or Ursar.
- The one open point that could move the Estrella and Flora verdicts toward Karol is his S1 cover of the Marksmen
  (A2, B21). In W13, where the bursts do reach the Marksmen, Estrella's skills still matched or beat his in every
  garrison; normal hits there are still front-first, so test K2 is needed.

## 6. Tests that would settle it

K1. Karol S2: one pile or its own factor (Type 1).
- Setup: the E02 state of TestE_Hendrik_2026-10-10. Mr Garvey defends with Gatot at skill levels 5, 5 and 5 and Aisling
  at 1, 1 and 4, 10 T5 Marksmen and 3 FC T1 Infantry; the attacker is Colonel Mueller with 5,000 T1 Infantry and no
  Gatot. Rung A: a Jasser level-5 joiner only. Rung B: the same plus Karol, level stated, as Mr Garvey's Lancer captain,
  with no Lancers deployed. The defender takes no damage, so Karol S1 is silent; Karol S3's Attack 15 is known; his rally
  widget is inactive in a garrison. Read the clock (Gatot S2 count) and Aisling S3 Kills per firing.
- If B over A is 1.373 on clock and burst, about 146 turns against Jasser's about 201: the lab's pile reading.
- If B over A is 1.4375, about 140 turns, 4.7 percent faster: the catalog's own-factor reading.

K2. Karol S1 against Estrella S3 on the side that takes damage (Type 1).
- Setup: the same killer each time. The victim has Seigel as Infantry captain, 0 Lancers, and Karol or Estrella as Lancer
  captain; their shared Attack 15 and Defense 10 cancel. Victim (a): Infantry only. Victim (b): Marksmen only. Read the
  wipe clocks.
- If damage-taken cuts pool in one divisor with Seigel S3: Infantry clock Estrella over Karol 1.034, Marksman clock Karol
  over Estrella 1.20. Karol's cover of the Marksmen is real, and its worth in an army depends on the class-spread tests
  of ANALYSIS_1 (T1, T2, T13).
- If the cuts multiply: the Infantry ratio is 1.042. If Karol S1 does not reach Marksmen: the Marksman ratio is 1.00, and
  Karol has no edge over Estrella on this axis.

K3. Ursar S3 rider coverage (Type 1).
- Setup: the E02 state. Rung A: Ursar as Mr Garvey's Lancer captain with 0 Lancers. Rung B: the same plus 3 T1 Lancers,
  whose own damage is negligible. Read the clock, Aisling S3 Kills per firing and Ursar S3 Triggered.
- If B over A is about 1.10 to 1.125 on clock and burst, and S3 Triggered is about half the turns: the rider multiplies
  every hit on the struck target.
- If B over A is about 1.00: the rider covers only the Lancers' own hits, and Ursar's model edge shrinks to its riders-off
  bound.

K4. Dominic S2 coverage and its display (Type 1).
- Setup: the E02 state. Rung A: Dominic as Lancer captain with 0 Lancers. Rung B: the same plus 3 T1 Lancers. Read the
  clock, Aisling S3 Kills per firing and Dominic S2 Triggered.
- If B over A is about 1.25: the poison covers the whole side's hits on the target.
- If B over A is about 1.00 and Triggered stays 1: the poison covers the Lancers' own hits only, or the row is a
  display-only passive.

K5. Garrison captain swap at army scale (Type 2, distributions only, never a fit).
- Setup: one 182-like garrison with the same players, troops of about 64-0-36 and the same joiners; captain trio Seigel,
  X and Aisling with X Karol, then Estrella or Flora. Hit each version with the same rally composition 3 to 5 times.
  Record garrison survivors and attacker losses and compare the distributions only.
- If the Estrella or Flora garrison keeps clearly more survivors or inflicts more losses: the models' edge of about 10
  percent holds.
- If there is no difference beyond the proc spread, or Karol does better: the models over-credit Estrella's Defense cut
  or widget or Flora's curse, or under-credit Karol's damage-taken cut.

K6. Matched Lancer captains in real rallies (Type 2, distributions only).
- Setup: one rally leader, the same four joiner flags, troop mix and pets, against the same garrison; at least 3 repeats
  each with Ursar, Estrella and, if owned, Karol as Lancer captain. Record garrison casualties and the Aisling or Viveca
  clock.
- If Ursar rallies inflict clearly more garrison casualties per turn than Karol rallies, with Karol and Estrella
  overlapping: the lab's ranking holds.
- If Karol rallies inflict clearly more than Ursar rallies under matched inputs: Karol carried more than the models say.

K7. The hero block on the Lancer rows (a panel read, no battle).
- Setup: the same account, Stat Bonuses read with Karol, then Ursar, Estrella and Dominic as Lancer captain, nothing else
  changed.
- If only the Lancer rows move, by the block difference times the buff pool (GAME_RULES 6q): this gives the block size the
  lab swaps left out (Note 21).
- If other rows move too, or the Lancer rows do not: the panel-kept swaps are wrong in another way.

K8. Levels (a screen read). The KRS players' real Karol, Estrella, Ursar, Dominic and Flora skill and widget levels. Every
comparison here assumes level 5 and widget 15.

Already answered by the batch: the widget pooling for Attack, Defense and Lethality (B13); the zero Lancers of B00002,
B00008, B00018, B00019 and B00021, whose tiles sum to the totals; B00010's 4.4 percent Lancers.

## 7. Data flags for the Karol question

| Flag | What was seen | Check |
|---|---|---|
| Flag 1 | choppie's city garrison with Estrella shows the same Infantry row in B00014 and B00011 but different Lancer and Marksman rows | re-read the B00011 Stat Bonuses screenshot |
| Flag 2 | Solchani's Lancer row rose between 20:21 and 20:31 with Karol recorded throughout | gear change, another hero instance, or OCR |
| Flag 3 | B00011 and B00017 record the 182 rally's Starfire level as 9 and as 5 | the Starfire popup |
| Flag 4 | B00016 garrison Lancer rows made 89.5 percent of the visible kills with 21 percent of the side visible | capture check |
| Flag 5 | B00004 garrison special bonuses Defender Defense 0 and Lethality 0 | screen check |
| Flag 6 | features.json's pet column checked the label, not the value | fixed 2026-10-13: it now reads yes, no or unread from the values |
| Flag 7 | SKILLS.csv effect texts come from the local catalog, not the screens | Note 16 |
| Flag 8 | skill level 5 is the ingestion convention | test K8 |
| Flag 9 | garrison hero lists may name the city owner's lineup | B3 |

Evidence:

- Flag 1: Lancer row Attack, Defense, Lethality and Health 4,251.4, 3,966.3, 3,216.3 and 2,928.7 in B00014 against
  4,009.8, 3,743.2, 2,666.5 and 2,396.3 in B00011 and B00017, with Infantry Attack 4,490.9 in both; Marksman Health
  2,989.1 against 2,844.6. B00014's Infantry Attack equals B00015's times 1.1154, consistent with Estrella's widget, so
  B00011 and B00017 are the odd record.
- Flag 2: Lancer Attack 3,062.0 in B00002, B00003 and B00021 against 3,278.7 in B00005 to B00008 and B00020; Lethality
  2,488.6 to 3,353.0 or 3,198.3; Health 2,235.7 to 3,008.8 or 2,860.8; the Infantry and Marksman Attack rows stayed at
  4,222.7 and 4,038.6.
- Flag 6: SPECIAL_BONUSES.csv attacker "Attack Bonus (Pet Skill)" 0 for B00005, B00007, B00010, B00018, B00019 and
  B00021, yet the column reads yes; B00003 is blank and B00006 has no rows.

## Notes

Note 1. The visible participants are a sample of each side; per-class shares assume they represent it. B00014 attacker
shows 1.0 percent visible Lancers against 6.8 percent in its composition panel.

Note 2. Panel edge, from features.json: the measured product law applied to the side's own Marksmen against the enemy's
Infantry. Above 1 the side out-hits the enemy per unit.

Note 3. Lancer shares: B00008 to B00010 from the report's own tiles (ANALYSIS_1, I1 to I4); B00002 to B00007 from the
troop bars, whose order is SUPPORTED; the rest from the composition panels. B00007's 0.5 percent is 8,565 Lancers.

Note 4. Class tie: register row 22 measured that a class-tied skill fires nothing when its class has no troops deployed
(Sonya S2 and S3, Gordon S1). Applying it to Ursar S3 and Dominic S2 is ADOPTED by analogy, and a class wiped mid-battle
is unmeasured. The lab's tied_classes returns Lancer for Ursar S3 and Dominic S2 only. The production engine does not
apply the rule.

Note 5. A widget is a factor on the whole stat and is role-gated (register row 15, MEASURED), and it pools with items and
pets (B13). Plus 15 is the catalog maximum; Karol's and Estrella's are OBSERVED at 15 in these reports. Whether the KRS
players own Estrella's, Flora's, Ursar's or Dominic's widget, and at what level, is ASSUMED in every widget comparison.

Note 6. The joiner model is `fmodel.py`, not the battle engine. Its setup reproduces the 2026-10-11 enemy-garrison numbers
exactly. Procs enter as expected values; proc variance is about one skill level. It has no Gatot shield, no sequential
rallies and no healing, and it gives both sides equal base panels with only the captain's generation block differing.

Note 7. Riders on: Ursar S3 at duty 0.5 and Dominic S2 at duty 1.0 act on all damage for the whole battle whenever any
Lancer is deployed at the start, an upper bound. Riders off drops them and the Lancer-only halves: the bound for Lancers
that die at once or riders that cover only the Lancers' own hits. The riders-off baseline is Karol with S2 read the lab's
way, which the model puts 0.5 to 0.8 points below its primary Karol encoding.

Note 8. Lab swaps: inputs from build(), 30 runs on seeds 0 to 29 common to all variants. Paired standard error is about 1
to 2 percent on garrison losses and 2 to 5 percent on rally kills; with seed drift of 2 to 6 percent, changes below about
3 percent on garrison losses or 5 percent on rally kills are noise. A win share near 50 percent carries about 9 points at
30 runs. Every captain is at level 5: an ingestion convention for Karol, ASSUMED for the replacements.

Note 9. The widget columns of Tables 14, 15, 19 and 20 apply a stand-alone 1.15, and in the rallies remove Karol's line
by dividing by 1.15. The batch shows 1.1154 (B13), so those columns overstate a widget by about a quarter of its effect.
Tables 16 to 18 use the batch's value.

Note 10. B00009: the KRS garrison really lost, while the lab has it winning nearly every run, so its changes are moves
inside a battle the lab gets wrong. B00008, default reading: the KRS garrison wins only 20 percent of runs with Karol,
against 57 with Estrella and her widget, 53 with Flora and hers, 33 with Ursar and 3 with Dominic.

Note 11. In the default reading the KRS rally loses nearly every run with every captain: lab KRS casualties are 1.38
times the real ones in B00014 and 2.0 to 2.4 times in B00022 to B00026, and lab kills 0.46 to 0.71 times the real kills.
The rally numbers there are relative moves inside battles the lab gets wrong.

Note 12. In the default reading the Karol run reproduces the real KRS garrison casualties at 0.84 to 1.49 times (B00002
1.00, B00019 1.49, B00021 0.84). That gives the garrison comparisons standing but not precision.

Note 13. B00004's special bonuses may be an OCR miss, or a player who owns Estrella's widget but not the Gen-16 widgets.
It is the only 182-side evidence that an Estrella widget was in use.

Note 14. The Lancer row carries class gear, charms and research as well as the hero block, so B15 is not a measurement of
the block.

Note 15. The kind is MEASURED: a damage-taken cut divides (Ahmose ladder, GAME_RULES 6u), and an enemy stat cut divides
(Hendrik, register row 9; Estrella's 5-point cut exact in GAME_RULES 6o). The level-5 size is the text's.

Note 16. Karol S3 and Estrella S2 have the same text in hero_skills.json: all troops gain 15 percent Attack and 10 percent
Defense. The SKILLS.csv effect texts come from the local catalog, not from the screens, so the match is ADOPTED.

Note 17. Ursar S2's text states no cadence. Every 2 turns from turn 2 is the catalog convention, corroborated by the
clocks in all 11 battles that carry both Ursar S2 and Aisling S2 (ANALYSIS_1 F1). The Lancer half of its Lethality needs
Lancers.

Note 18. Flora S1 has Mia's form, MEASURED on Mia (M06, M07; Mia read 1.18 against 1.15 at level 3). Flora copies share
one status, MEASURED in the G-series of 2026-09-30. Flora's own size is not measured.

Note 19. Rule arithmetic: cadenced rows are time-averaged (ASSUMED), and the products are an ASSUMED aggregation. The
garrison special pool there is 1.40, with an assumed territory bonus, where the batch shows 1.30 (B13), a difference of
about 1 percent in a garrison widget's worth.

Note 20. W13 is an ASSUMED what-if (ANALYSIS_1 Note 14). Ursar's W13 edge was not decomposed: under W13 the thin Lancers
die early, so his S3 should stop with them.

Note 21. The lab swaps keep Karol's Gen-12 block on the KRS Lancer rows. Raising those rows to the Infantry rows moves
garrison losses by -1 to -6 percent and rally kills by 5 to 19 percent. That bounds an Estrella or Dominic block but not
Ursar's: under GAME_RULES 6q his Gen-16 block adds 986.8 Attack points in the rally pool against the bound's 840.4.

Note 22. The kits analyst's own verdict ranked Flora with Karol and Ursar in the rally and Estrella behind, but its own
model tables put Estrella above Flora at every rally Lancer share. This document follows the tables.

Note 23. The earlier joiner model run, `results_enemy_karol_20261011.json`: Ursar in Karol's slot about 12 percent better,
Dominic about 3.5, Karol with a Gen-16 block about 2.5, Karol without his widget about 7 percent worse. Estrella and Flora
were never put in that slot there.

Note 24. A four-seed lab swap made earlier in this review ranked Karol at or near the bottom and found no winner changed.
At 30 seeds that does not hold: Karol was 3rd of 5 in its own B00002 and B00024 tables, and the KRS rally wins 33, 40 and
70 percent of runs with Ursar in B00022, B00024 and B00026. It is superseded by Tables 14 to 20.

Note 25. NSR comparison: clock windows of 14, 16 to 17 and 10 to 11 turns (ANALYSIS_1 Table 4); class counts from bars
and tiles in the SUPPORTED order; the Marksman Attack times Lethality figures are the review's panel products.

## Sources

Data: `wos_sim/data/experiments/191v182 SvS/` (SKILLS.csv, STATS.csv, SPECIAL_BONUSES.csv, PARTICIPANT_CLASS_ROWS.csv,
COMPOSITION.csv, TROOP_GROUPS.csv, JOINER_SKILLS.csv, REPORT_INDEX.csv, SIDE_TOTALS.csv). Hero texts:
`wos_sim/data/skill_display/hero_skills.json`. Kits: `docs/joiner_redteam_2026-10-07/kits.md`. Model:
`docs/joiner_redteam_2026-10-07/final/fmodel.py`.

Diagnostic scripts and raw outputs of this review are kept in `review_2026-10-12/scripts_and_results/` next to this
document, and the analysts' and reviewers' reports in `review_2026-10-12/analyst_reports/`; the folder's README maps
them. Paths below are relative to `scripts_and_results/`.
Rule arithmetic: `kit_encodings.py`, `row_arith.py`, `kit_products.py`, `slot_model.py`, `slot_model_results.json`. Model:
`lancer_slot_model.py`, `lancer_slot_tables.py`, `results_lancer_slot_20261012.json`. Lab swaps:
`lab_lancer_swap*.py` and their JSON results, `lab_lancer_tied_bound.json`, `lab_lancer_rows_bound.json`. Review re-runs:
`critic/swap_w13_all.txt` (default and W13, report class counts) and `critic/swap_w13_fixed20261013.json` (B00008 to
B00010 on the corrected inputs), `adv_karol/garr_pooled.log` and
`adv_karol/rally_pooled.log` (widget at 1.1154), `critic2/nsr_set.py` (Table 4).