# Joiners for the S1 rally Seigel / Ursar / Viveca at 50-10-40, single and second copy (2026-10-20)

MODEL output (the red-team army model, `fmodel.py`), not the battle engine and not measured at army scale. Script
`stack_S1_20261020.py`, results `results_stack_S1_20261020.json`.

**Score alone:** how much stronger an enemy garrison the rally can still beat with that one joiner added to the three
captains, in percent. **Score of a second copy:** the further gain from a second copy of the same hero on top of the
first; the lower it is, the less a duplicate is worth. Robust = worst case over the enemy garrison shapes (5-1-4, 4-0-6,
5-2-3, Seigel / Estrella / Aisling) and both pooling scopes; troop procs on; every flag level 5. About 2.5 points equal
one skill level, so scores within about 2 points are level.

| Rank | Joiner heroes | Skill 1 at level 5 | Pile | Shares the pile with | Score alone, percent | Score of a second copy, percent | Lab status | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | Gisela, Gatot | Infantry Defense +30 percent | Defense | none | 17 | 13 | ADOPTED | Note 3 |
| 2 | Gwen | target takes 25 percent more damage | own factor | none | 16 | 13 | MEASURED | Note 4 |
| 3 | Mia, Flora | 50 percent chance the target takes 50 percent more | own factor | none | 16 | 7 | MEASURED | Note 5 |
| 4 | Reina | normal attacks +30 percent | damage dealt, normal hits only | Viveca Skill 3 | 15 | 13 | ADOPTED | Note 6 |
| 5 | Norah | Infantry and Marksmen take 15 percent less and deal 15 percent more | damage taken and damage dealt | Seigel Skill 3, Viveca Skill 3 | 15 | 14 | MEASURED | Note 7 |
| 6 | Gregory, Philly | Attack +15 percent, Defense +10 percent | Attack and Defense | Viveca Skill 1 | 15 | 13 | ADOPTED |  |
| 7 | Jessie, Jasser, Jeronimo | damage dealt +25 percent | damage dealt | Viveca Skill 3 | 15 | 12 | MEASURED |  |
| 8 | Ligeia, Hendrik | enemy Defense -25 percent | enemy Defense divisor | Ursar Skill 2 | 14 | 12 | MEASURED |  |
| 9 | Wayne | extra attack every 4 turns at 100 percent | own factor, normal hits | none | 14 | 8 | MEASURED | Note 8 |
| 10 | Seo-yoon, Rufus, Magnus, Bradley | Attack +25 percent | Attack | Viveca Skill 1 | 13 | 11 | MEASURED |  |
| 11 | Eleonora, Patrick | Health +25 percent | Health | Seigel Skill 1 | 13 | 11 | MEASURED | Note 3 |
| 12 | Fred, Cara, Lloyd | enemy Lethality -20 percent | enemy Lethality divisor | none | 13 | 11 | ADOPTED |  |
| 13 | Lumak Bokan, Xura | enemy damage dealt -20 percent | enemy damage divisor | none | 13 | 11 | ADOPTED | Note 9 |
| 14 | Hank, Hervor, Blanchette | Lethality +25 percent | Lethality | Ursar Skill 2 | 13 | 11 | MEASURED |  |
| 15 | Zinman | Defense +10 percent, Health +10 percent | Defense and Health | Seigel Skill 1 | 12 | 11 | ADOPTED | Note 3 |
| 16 | Lynn | 40 percent chance per turn, damage dealt +50 percent | damage dealt, chance | Viveca Skill 3 | 12 | 6 | ADOPTED | Note 10 |
| 17 | Dominic, Aisling, Sonya | damage dealt +20 percent | damage dealt | Viveca Skill 3 | 12 | 10 | MEASURED | Note 11 |
| 18 | Greg | 20 percent chance per turn, damage dealt +40 percent for 3 turns | damage dealt, chance | Viveca Skill 3 | 12 | 5 | ADOPTED | Note 10 |
| 19 | Wu Ming | Infantry takes 25 percent less | damage taken | Seigel Skill 3, Viveca Skill 3 | 10 | 9 | ADOPTED |  |
| 20 | Elif | enemy Attack -25 percent | enemy Attack divisor | Ursar Skill 1, Seigel Skill 2 | 10 | 9 | ADOPTED |  |
| 21 | Alonso | 40 percent chance per turn, Lethality +50 percent | Lethality, chance | Ursar Skill 2 | 10 | 5 | ADOPTED | Note 10 |
| 22 | Karol, Sergey, Bahiti | all troops take 20 percent less | damage taken | Seigel Skill 3, Viveca Skill 3 | 10 | 9 | ADOPTED |  |
| 23 | Ahmose | timed damage-taken cut, 2 turns in 5 | damage taken, timed | Seigel Skill 3, Viveca Skill 3 | 9 | 0 | MEASURED | Note 12 |
| 24 | Hector, Molly, Natalia | 40 percent chance per turn, damage taken -50 percent | damage taken, chance | Seigel Skill 3, Viveca Skill 3 | 8 | 8 | ADOPTED | Note 10 |
| 25 | Ling Xue, Vulcanus, Freya | enemy Attack -20 percent | enemy Attack divisor | Ursar Skill 1, Seigel Skill 2 | 8 | 7 | ADOPTED |  |
| 26 | Edith | Lancers deal 20 percent more, Marksmen take 20 percent less | damage dealt and taken | Viveca Skill 3 | 3 | 3 | ADOPTED |  |

## Reading the table

- Alone, the top nine sit within 3 points, about one skill level: Gisela or Gatot, Gwen, Mia, Reina, Norah, Gregory,
  Jessie, Ligeia or Hendrik, Wayne. Flags that land in a pile the captains leave empty score highest (Gwen's and Mia's
  own factors, Infantry Defense, enemy Defense); flags that share a captain's pile lose a little (Seo-yoon beside
  Viveca's Attack 25, Hank beside Ursar's Lethality 30, Elif beside Ursar's and Seigel's Attack cuts).
- Do not double Ahmose (0), Greg (5), Alonso (5), Lynn (6), Mia (7) or Wayne (8): their copies share one status or are
  measured to fall short. Plain stat, damage-dealt and cut flags keep 85 to 90 percent of their first-copy value.
- A second Norah (14), Gregory (13), Gisela (13) or Jessie (12) still beats a first Elif (10) or Karol (10), but only
  while that pile holds nothing else; the best four is not the four highest rows (Note 2).

## Notes

Note 1. A second copy is counted the way the lab measured it: stat, damage-dealt and cut copies add inside their pile;
chance-based copies share one status; Wayne's second copy adds 0.725 of the first; Ahmose's timed copies do not stack.

Note 2. Flags in the same pile dilute each other (Jessie, Norah and Dominic share damage dealt; Seo-yoon and Gregory
share Attack), so run the fours before choosing.

Note 3. Defense and Health flags (Gisela, Gatot, Eleonora, Patrick, Zinman) are garrison flags by convention; on a rally
they keep the Infantry front alive longer. A joiner Defense row multiplying a large panel at face value is ADOPTED, not
measured (test T9 of ANALYSIS_1).

Note 4. Gwen's own factor is MEASURED (G-series, 2026-10-08/09). A second Gwen is NOT measured: the 13 shown assumes the
copies add; if her mark is one status like Ahmose's buff, a second Gwen is worth 0. OPEN.

Note 5. Mia at face value (0.5 x 50 = 25 percent). The lab read her level 3 above face (1.225 against 1.15, cross-class
coverage), which would raise her single score and lower her second-copy score further.

Note 6. Reina reaches normal hits only, never the Kills-row bursts.

Note 7. Norah copies stack: MEASURED at level 1 (about 2.75 percent per copy against 3 nominal).

Note 8. Wayne's extra attack never fires a burst again and leaves burst size unchanged (MEASURED); the second copy adds
0.725 to 0.75 of the first (MEASURED twice).

Note 9. Lumak Bokan and Xura by the catalog wording.

Note 10. Chance flags: copies share one status, 1 - (1 - p) squared (MEASURED on Flora), so a second copy adds little.

Note 11. Dominic's joiner Skill 1 is MEASURED as damage dealt (M03); Sonya's pile is OPEN.

Note 12. Ahmose's timed buff: copies do not stack (MEASURED 673 / 673 / 673).

Limits: the model fights front-first, has no Gatot shield and no healing between rallies, and proc variance is about one
skill level. The rally-win mechanism neither engine reproduces (ANALYSIS_1) is not in it.
