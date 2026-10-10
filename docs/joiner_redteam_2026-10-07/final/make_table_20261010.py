"""make_table_20261010: the owner's joiner table (2026-10-10) from results_update_20261010.json.  MODEL-BASED numbers
(fmodel, the red-team army model with the lab-measured piles), lab statuses from GAME_RULES 6v.  Writes
JOINER_TABLE_2026-10-10.md next to this file and prints the chat version."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "results_update_20261010.json"), encoding="utf-8"))
SETS = ["S1", "S2", "S3", "S4"]


def pct(x):
    return f"{(math.exp(x) - 1) * 100:.0f}"


# flag key in the model -> table facts
# (heroes shown, skill 1 at level 5, pile, lab status, overlap per set S1..S4, note ids)
FACTS = [
    ("Gwen target +25 (all-enemy, OPEN)", "Gwen", "every struck enemy takes 25 percent more damage (permanent)",
     "own factor on all your damage, bursts included", "MEASURED",
     ["none", "none", "none", "none"], ["1", "2"]),
    ("Mia L5 target curse (EV x1.25 all damage, lab-based)", "Mia",
     "each attack has a 50 percent chance to curse the target: it takes 50 percent more damage",
     "own factor on all your damage, bursts included; average 25 percent", "MEASURED (M06, M07)",
     ["none", "none", "none", "Mia is already in the rally; a second Mia adds nothing"], ["1", "2"]),
    ("FLORA", "Flora",
     "each attack has a 50 percent chance to raise the enemies' damage taken by 50 percent",
     "own factor on all your damage, bursts included; average 25 percent; Mia's wording", "ADOPTED by wording (copies MEASURED)",
     ["none", "none", "none", "none, if she is a separate factor from Mia"], ["1", "2", "3"]),
    ("en-Def-25 Ligeia/Hendrik/Estrella", "Hendrik, Ligeia", "all enemy troops lose 25 percent Defense",
     "enemy Defense cut (one divisor per enemy stat)", "MEASURED (M02, Hendrik level 4)",
     ["Ursar S2 cuts enemy Defense 30 percent half the time", "none", "Estrella S1 cuts enemy Defense 25 percent", "none"], ["4"]),
    ("Leth+25 Hank/Hervor/Blanchette", "Hank, Hervor, Blanchette", "all troops gain 25 percent Lethality",
     "Lethality skill pile (adds with captain Lethality rows)", "MEASURED (Lethality ladder)",
     ["Ursar S2 gives Lancers and Marksmen 30 percent Lethality; Infantry free", "none", "none", "Hank S1 already gives 25 percent"], []),
    ("Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca", "Seo-yoon, Rufus", "all troops gain 25 percent Attack",
     "Attack skill pile (adds with captain Attack rows)", "MEASURED (Rufus pair)",
     ["Viveca S1 already gives 25 percent", "Viveca S1 already gives 25 percent", "Estrella S2 gives 15 percent", "Viveca S1 already gives 25 percent"], []),
    ("DD+25 Jessie/Jasser/Jeronimo", "Jessie, Jasser", "all troops deal 25 percent more damage",
     "damage-dealt pile (adds with captain damage-dealt rows), bursts included", "MEASURED (Jasser)",
     ["Viveca S3 gives Marksmen 10 percent", "Dominic S1 20 percent all, Dominic S3 15 percent Infantry and Marksmen, Viveca S3 Marksmen 10",
      "Aisling S1 20 percent all, Estrella S3 25 percent Lancers", "Dominic S1 and S3 as in S2, Hank S2 25 percent one turn in five"], []),
    ("DD+20 Sonya/Dominic/Aisling", "Dominic as a joiner", "all troops deal 20 percent more damage",
     "damage-dealt pile, 20 points", "MEASURED (M03)",
     ["Viveca S3 gives Marksmen 10 percent", "Dominic S1 20 percent all, Dominic S3 15 percent Infantry and Marksmen, Viveca S3 Marksmen 10",
      "Aisling S1 20 percent all, Estrella S3 25 percent Lancers", "Dominic S1 and S3 as in S2, Hank S2 25 percent one turn in five"], []),
    ("SONYA", "Sonya", "all troops deal 20 percent more Damage; the wording is 'increasing Damage', not 'damage dealt'",
     "a pile fed by the captain's pet Lethality bonus, not any hero row; her extra multiplier shrinks as that pile grows; see Table 3b",
     "SUPPORTED (four clocks on two days, 2026-10-10); which pet component is OPEN",
     ["the captain's pet component, size unknown", "the captain's pet component, size unknown", "the captain's pet component, size unknown", "the captain's pet component, size unknown"], ["5"]),
    ("Reina normal +30 (pooled with DD)", "Reina", "all troops deal 30 percent more NORMAL attack damage",
     "normal hits only; never reaches skill bursts", "MEASURED (normal-only)",
     ["Viveca S3 Marksmen 10 percent; Ursar S3 bursts untouched", "Dominic S1 and S3, Viveca S3; Dominic S2 bursts untouched",
      "Aisling S1, Estrella S3; Aisling S2 and S3 bursts untouched", "Dominic S1 and S3, Hank S2; Dominic S2 bursts untouched"], ["6"]),
    ("Wayne L5 extra attack (own x1.25 normal-only, lab-based)", "Wayne", "all troops launch an extra attack every 4 turns dealing 100 percent",
     "own factor: a quarter of a normal attack per turn; never fires bursts", "MEASURED at levels 3 and 4; level 5 by the text",
     ["none", "none", "none", "none"], ["7"]),
    ("Nora (I+M DT-15, DD+15)", "Nora", "Infantry and Marksmen take 15 percent less and deal 15 percent more damage",
     "own damage-taken pile and damage-dealt pile", "MEASURED kind (Norah copies ladder 2026-09-29); size by the text",
     ["Seigel S3 and Viveca S3 cut Infantry damage taken; Viveca S3 Marksmen damage",
      "Dominic S3 has the SAME two rows; Dominic S1, Seigel S3 too", "Seigel S3, Estrella S3 (Infantry damage taken), Aisling S1 (damage dealt)",
      "Dominic S3 has the SAME two rows; Dominic S1, Hank S2 too"], []),
    ("Inf Def+30 Gisela/Gatot", "Gisela, Gatot", "Infantry gain 30 percent Defense",
     "Defense skill pile, Infantry only", "SUPPORTED (Gatot S1 sits in the skill pile, M05); garrison use only, owner rule",
     ["none", "none", "Estrella S2 gives 10 percent Defense", "none"], ["8"]),
    ("en-Atk-25 Elif/Ursar", "Elif (Ursar as a joiner)", "all enemy troops lose 25 percent Attack",
     "enemy Attack cut (one divisor per enemy stat)", "divisor kind SUPPORTED (Gatot S3 Royal Legion, M05); size by the text",
     ["Ursar S1 cuts 25 percent, Seigel S2 cuts enemy Lancers and Marksmen 35 percent", "Seigel S2 cuts enemy Lancers and Marksmen 35 percent",
      "Seigel S2 cuts enemy Lancers and Marksmen 35 percent", "none"], ["9"]),
    ("en-Atk-20 Ling Xue/Vulcanus/Freya", "Ling Xue", "all enemy troops lose 20 percent Attack (catalog value)",
     "enemy Attack cut, same pile as Elif", "divisor kind SUPPORTED (M05); size by the text",
     ["Ursar S1 cuts 25 percent, Seigel S2 cuts enemy Lancers and Marksmen 35 percent", "Seigel S2 cuts enemy Lancers and Marksmen 35 percent",
      "Seigel S2 cuts enemy Lancers and Marksmen 35 percent", "none"], ["9"]),
    ("en-Leth-20 Cara/Lloyd/Fred", "Fred, Cara, Lloyd", "all enemy troops lose 20 percent Lethality",
     "enemy Lethality cut (one divisor per enemy stat)", "ADOPTED by wording",
     ["none", "none", "none", "none"], []),
    ("en-DD-20 Lumak Bokan/Xura (catalog)", "Walis Bokan (the catalog spells him Lumak Bokan)", "all enemy troops deal 20 percent less damage",
     "enemy damage-dealt cut", "ADOPTED by wording",
     ["none", "none", "Aisling S2 cuts enemy damage 30 percent one turn in three", "Hank S3 cuts enemy Marksmen damage 30 percent half the time"], []),
    ("XURA", "Xura", "damage dealt to friendly troops is reduced by 20 percent",
     "the catalog files it as an enemy damage-dealt cut like Walis Bokan; the wording reads like an own damage-taken cut like Karol",
     "OPEN, two readings, no lab battle",
     ["catalog reading none; wording reading Seigel S3 and Viveca S3 on Infantry", "catalog reading none; wording reading Seigel S3, Viveca S3, Dominic S3",
      "catalog reading Aisling S2; wording reading Seigel S3, Estrella S3", "catalog reading Hank S3; wording reading Dominic S3, Viveca S3, Hank S2"], ["10"]),
    ("HP+25 Eleonora/Patrick/Seigel", "Eleonora, Patrick", "all troops gain 25 percent Health",
     "Health skill pile", "MEASURED (Health ladder)",
     ["Seigel S1 already gives 25 percent", "Seigel S1 already gives 25 percent", "Seigel S1 already gives 25 percent", "none"], ["8"]),
    ("Zinman Def+10 HP+10", "Zinman", "all troops gain 10 percent Defense and 10 percent Health",
     "Defense and Health skill piles", "ADOPTED by wording",
     ["Seigel S1 Health 25 percent", "Seigel S1 Health 25 percent", "Seigel S1 Health, Estrella S2 Defense", "none"], ["8"]),
    ("Atk+15 Def+10 Gregory/Philly", "Gregory, Philly", "all troops gain 15 percent Attack and 10 percent Defense",
     "Attack and Defense skill piles", "ADOPTED by wording",
     ["Viveca S1 Attack 25 percent", "Viveca S1 Attack 25 percent", "Estrella S2 Attack 15 and Defense 10", "Viveca S1 Attack 25 percent"], ["8"]),
    ("DT-20 Karol/Sergey/Bahiti (= Xura wording)", "Karol, Sergey", "all troops take 20 percent less damage",
     "own damage-taken pile (a pooled divisor)", "MEASURED kind (Ahmose ladder: cuts divide)",
     ["Seigel S3 and Viveca S3 on Infantry", "Seigel S3, Viveca S3, Dominic S3", "Seigel S3, Estrella S3 on Infantry", "Dominic S3, Viveca S3, Hank S2"], []),
    ("Wu Ming Inf DT-25", "Wu Ming", "Infantry take 25 percent less damage from normal attacks and 30 percent less from skills",
     "own damage-taken pile, Infantry", "MEASURED kind (Wu Ming ladder 2026-09-11); Infantry only by owner ruling",
     ["Seigel S3 has the SAME wording", "Seigel S3 has the SAME wording", "Seigel S3 has the SAME wording, Estrella S3 too", "Viveca S3, Dominic S3, Hank S2"], []),
    ("Ahmose S1 (DT 2-in-5, pause)", "Ahmose", "every 5 turns his Infantry skip one attack and for 2 turns the damage taken is cut 70 percent for Infantry and 30 percent for Lancers and Marksmen",
     "own damage-taken pile, on 2 turns in 5; the cut divides, so 70 percent is a factor of 1.7, not a 70 percent reduction; the pause costs one Infantry attack in five", "MEASURED (Ahmose ladder: the divide rule, the 5-turn cadence, copies share one status)",
     ["Seigel S3 and Viveca S3 already cut Infantry damage taken; Lancers and Marksmen free", "Seigel S3, Viveca S3, Dominic S3 on Infantry and Marksmen",
      "Seigel S3 and Estrella S3 already cut Infantry damage taken 25 and 25; Lancers and Marksmen free", "Dominic S3, Viveca S3, Hank S2"], ["11"]),
    ("DT-50 40%/turn Hector/Molly/Natalia", "Hector", "40 percent chance each turn that all troops take 50 percent less damage",
     "own damage-taken pile, chance", "ADOPTED by wording",
     ["Seigel S3 and Viveca S3 on Infantry", "Seigel S3, Viveca S3, Dominic S3", "Seigel S3, Estrella S3 on Infantry", "Dominic S3, Viveca S3, Hank S2"], []),
    ("Renee Lancer +200% every 2t (OPEN)", "Renee", "Lancers deal 200 percent extra damage every second turn",
     "Lancer burst (Lancers are 10 percent of a 5-1-4 rally)", "OPEN",
     ["Lancer-only", "Lancer-only", "Lancer-only", "Lancer-only"], []),
    ("Gordon Lancer +100%/2 + poison (OPEN)", "Gordon", "Lancers deal 100 percent extra damage every second attack and poison the target",
     "Lancer burst plus a small enemy damage cut", "OPEN",
     ["Lancer-only", "Lancer-only", "Lancer-only", "Lancer-only"], []),
    ("Edith (Lan DD+20, MM DT-20)", "Edith", "Lancers deal 20 percent more, Marksmen take 20 percent less",
     "damage-dealt pile (Lancers) and damage-taken pile (Marksmen)", "ADOPTED by wording",
     ["small", "small", "small", "small"], []),
]

NOTES = {
    "1": "Gwen and Mia multiply each other (MEASURED, M06: 1.419 = 1.20 x 1.18 at levels 4 and 3). The model therefore "
         "treats every hero's target-damage-taken row as its own factor, including the captains' riders (Ursar S3, Dominic S2, "
         "Hank S3); that extension is ASSUMED. The 2026-10-08 tables added these rows into one pile, which under-credited "
         "Gwen beside those captains: 13 instead of 16 in S2 and 18 instead of 25 in S4.",
    "2": "At level 5 Gwen is a flat 1.25 on all damage; Mia is 1.25 on average (50 percent chance of 1.50). Mia's level-3 "
         "battles read 1.18 against a face value of 1.15: slightly above face, not used in the numbers.",
    "3": "Flora's Skill 1 has Mia's wording (50 percent chance, enemies' damage taken up to plus 50 percent) and gets Mia's "
         "numbers by wording; her copies share one status (measured on the Flora ladders). A Flora beside a Mia is assumed to "
         "be a second separate factor, which is what her S4 number shows; if the two curses share one status instead, a Flora "
         "beside the fixed Mia is worth nothing. Not measured.",
    "4": "Hendrik level 4 alone read 1.20 on both the clock and the bursts (M02): the divisor reading. Ligeia has the same "
         "wording and value. Beside Estrella (S3) the model adds the two cuts inside one divisor, so Hendrik is worth 1.20 "
         "there, not 1.25; that two cuts from different heroes add rather than multiply is the model's assumption, taken "
         "from the measured stat copies (Rufus pair, Norah copies), not a Hendrik measurement.",
    "5": "Sonya's wording is 'increasing Damage', not 'damage dealt'. On 9 October she delivered 1.186 (level 5) and 1.149 "
         "(level 4) on the clock; on 10 October, after the captain's PET upgrade and with no hero row and no charm changed, "
         "1.122 and 1.102. Readings A and B and an own factor all predict the same numbers on both days, so the drop rejects "
         "all three. One pile size per day explains all four clocks: she adds her 20 points into a pile that held 7.5 percent "
         "on the 9th and about 60 percent on the 10th, and the growth equals the 53 Marksman Lethality points the pet upgrade "
         "added. The same two sizes reproduce the garrison's 52 percent speed-up between the days, which one additive panel "
         "pile cannot (it gives 8.5). The pile is not the whole pet Lethality bonus (0.58 then, 1.11 now); which component it "
         "is stays open. Nothing gets weaker: her 20 points are fixed and the pile around them grew, so the extra multiplier "
         "she adds on top fell while the side got stronger, exactly as a second Lethality flag beside Hank is worth 1.20 and "
         "not 1.25. Gwen (1.20 both days) and Blanchette (1.25 beside Gwen on 10 October) are not touched by the pets: own "
         "factor and hero Lethality pile respectively. Forward formula for any captain: (1 + pet component + 0.20) over "
         "(1 + pet component). The lab engine still encodes reading B.",
    "6": "Reina moves normal hits only (G04: the Aisling burst stayed at 1.000 under plus 25 percent). Whether she pools with "
         "Jessie's damage-dealt pile or stands alone is not measured; the table uses the pooled (lower) reading. Her own-pool "
         "reading would be 17, 17, 15 and 26 percent.",
    "7": "Wayne's extra attack carries the damage-dealt pile, the damage-taken factors and Aisling's kill-dash extra, and never "
         "fires a Kills-row burst (M09, M10). Level 5 (100 percent) is taken from the text; levels 3 and 4 were fought. A second "
         "Wayne adds 75 percent of the first (M08), so two Waynes are not two flags.",
    "8": "Defense and Health flags are allowed on the garrison only (owner rule 2026-10-08: not fielded on rallies). With the "
         "second reading retired, that rule costs exactly what Table 3 shows and nothing more.",
    "10": "Xura's text says 'reducing damage dealt to friendly troops by 20 percent'. The catalog files that as a cut on the "
          "enemy's damage dealt (Walis Bokan's pile, empty in your sets) and the production engine reads it that way; the "
          "words read like a cut on your own damage taken (Karol's pile, filled by Seigel S3 and the other Infantry rows). "
          "No lab battle separates the two. Table 3 shows the catalog reading; the wording reading is Karol's row: 10, 9, 9 "
          "and 16 percent.",
    "11": "Ahmose and Wu Ming are different skills in the same pile. Wu Ming cuts Infantry damage taken 25 percent from normal "
          "attacks and 30 percent from skills, permanently, with no cost. Ahmose cuts Infantry damage taken 70 percent and "
          "Lancer and Marksman damage taken 30 percent, but only for 2 turns in every 5, and his Infantry skip one attack in "
          "five. The lab measured his cut as a divisor (a factor of 1.7, so 59 percent of the damage still lands), the 5-turn "
          "cadence (first trigger turn 4) and that copies share one status. Beside Seigel S3 and Estrella S3 in S3 the Infantry "
          "pile already holds 50 points, so during his window the Infantry take 1 over 2.2 instead of 1 over 1.5, 32 percent "
          "less, on 40 percent of the turns, which is about 13 percent less damage taken on average, minus one Infantry attack "
          "in five. Hence 8 percent in S3 against 15 for Gisela, whose Defense pile is empty.",
    "9": "The catalog (wiki text) has Elif at 25 percent and Ling Xue at 20 percent at level 5. If the in-game screen shows the "
         "same value for both, Ling Xue takes Elif's row. Beside Seigel S2 (enemy Lancers and Marksmen minus 35 percent) and "
         "Ursar S1 (S1 only) the cut adds inside one divisor and is diluted; S4 has no enemy Attack cut, so Elif is undiluted there.",
}

GAIN_NOTE = ("Gain = how much stronger an enemy your side could still beat with this one joiner added and everything else "
             "unchanged, in percent (for S4: percent more enemy Infantry killed before the softener dies). Robust worst case "
             "over three enemy formations and two pooling scopes, troop procs on both sides, all flags level 5. MODEL numbers "
             "(the red-team army model carrying the lab-measured piles), not engine output and not measured at army scale. "
             "Enemy stat cuts divide the stat they hit (MEASURED: Hendrik on two Defense-pile states, M02 and the Test E pair "
             "E02 / E03 of 2026-10-10); the earlier 'second reading' is retired and no longer shown. About 2.5 points = one "
             "skill level.")

SIGNED_NOTE = ("Second reading: an enemy stat cut is subtracted inside the enemy's own skill pile, and the enemy's cuts on your "
               "stats likewise. It is kept because the one lab test that separates the two for cuts on YOUR stats (Test E) has "
               "not been fought. Hendrik's cut on the enemy's Defense already read as the main reading.")


def facts_table():
    lines = ["| Joiners sharing this Skill 1 | Skill 1 at level 5 | Where it lands | Lab status | Notes |", "|---|---|---|---|---|"]
    for key, heroes, skill, pile, status, _ov, notes in FACTS:
        lines.append(f"| {heroes} | {skill} | {pile} | {status} | {', '.join('Note ' + n for n in notes) if notes else ''} |")
    return "\n".join(lines)


def overlap_table():
    lines = ["| Joiners | S1 rally (Seigel, Ursar, Viveca) | S2 rally (Seigel, Dominic, Viveca) | S3 garrison (Seigel, Estrella, Aisling) | S4 softener (Hank, Dominic, Viveca, Mia) |",
             "|---|---|---|---|---|"]
    for key, heroes, _s, _p, _st, ov, _n in FACTS:
        lines.append(f"| {heroes} | " + " | ".join(ov) + " |")
    return "\n".join(lines)


SONYA = json.load(open(os.path.join(HERE, "results_sonya_readings_20261010.json"), encoding="utf-8"))
SONYA_A = "DD+20 Sonya/Dominic/Aisling"
SONYA_B = "Sonya reading B: own x1.20 on all damage (extra-damage pile, G06)"
SONYA_C = "Sonya reading C: measured x1.12 beside a charmed captain (charm sub-pile, 2026-10-10)"


def gains_table(reading="divisor"):
    lines = ["| Joiners | S1 rally | S2 rally | S3 garrison | S4 softener |", "|---|---|---|---|---|"]
    for key, heroes, *_ in FACTS:
        cells = []
        for s in SETS:
            if key == "SONYA":
                cells.append(pct(SONYA[s][SONYA_C][f"robust_{reading}"]))
                continue
            if key == "FLORA":
                k = "Mia L5 target curse (EV x1.25 all damage, lab-based)" if s != "S4" else "Gwen target +25 (all-enemy, OPEN)"
                cells.append(pct(R["singles"][s][k][f"robust_{reading}"]))
                continue
            if key == "XURA":
                cells.append(pct(R["singles"][s]["en-DD-20 Lumak Bokan/Xura (catalog)"][f"robust_{reading}"]))
                continue
            r = R["singles"][s].get(key)
            cells.append(pct(r[f"robust_{reading}"]) if r else "fixed")
        lines.append(f"| {heroes} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def sonya_table():
    lines = ["| Reading | Status | S1 rally | S2 rally | S3 garrison | S4 softener |", "|---|---|---|---|---|---|"]
    lines.append("| A, Jessie's damage-dealt pile, 20 points | rejected 2026-10-10: her multiplier fell when the captain's pets rose, hero rows unchanged | "
                 + " | ".join(pct(SONYA[s][SONYA_A]["robust_divisor"]) for s in SETS) + " |")
    lines.append("| B, the captain's extra-damage pile | rejected 2026-10-10, same reason | "
                 + " | ".join(pct(SONYA[s][SONYA_B]["robust_divisor"]) for s in SETS) + " |")
    lines.append("| C, a pile fed by the captain's pet Lethality bonus, measured 1.12 beside Mr Garvey's pets | SUPPORTED, shown in Table 3; smaller beside a bigger pet component | "
                 + " | ".join(pct(SONYA[s][SONYA_C]["robust_divisor"]) for s in SETS) + " |")
    return "\n".join(lines)


def second_reading_table(th=0.03):
    lines = ["| Joiners | S1 main | S1 second | S2 main | S2 second | S3 main | S3 second | S4 main | S4 second |", "|---|---|---|---|---|---|---|---|---|"]
    for key, heroes, *_ in FACTS:
        if key in ("SONYA", "FLORA", "XURA"):
            continue
        diff = False
        cells = []
        for s in SETS:
            r = R["singles"][s].get(key)
            if not r:
                cells += ["fixed", "fixed"]
                continue
            cells += [pct(r["robust_divisor"]), pct(r["robust_signed"])]
            if abs(r["robust_divisor"] - r["robust_signed"]) >= th:
                diff = True
        if diff:
            lines.append(f"| {heroes} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def fours_table(setkey, labels_keep=None):
    lines = ["| Four | Gain, percent |", "|---|---|"]
    for rec in sorted(R["fours"][setkey], key=lambda r: -r["gain_divisor"]):
        if labels_keep and rec["label"] not in labels_keep:
            continue
        lines.append(f"| {rec['label']} | {pct(rec['gain_divisor'])} |")
    return "\n".join(lines)


def main():
    doc = []
    doc.append("# Joiner table, 2026-10-10 (level-5 Skill 1 flags; the owner's four captain sets)\n")
    doc.append("Generated by `make_table_20261010.py` from `results_update_20261010.json` (`update_20261010.py`: the 2026-10-08 "
               "model with the two lab-driven re-encodings of 2026-10-09/10 and one target-damage-taken factor per hero). "
               "Enemy: S1, S2 and S4 fight the owner's S3-type garrison; S3 fights the owner's S1- and S2-type rallies.\n")
    doc.append("## Table 1. What each joiner does and where it lands\n")
    doc.append(facts_table() + "\n")
    doc.append("## Table 2. Overlap with what the captains already bring (same pile = diminishing effect)\n")
    doc.append("'none' = the pile is empty in that set, the joiner is worth its full value. Target-damage-taken riders of the "
               "captains are separate factors (Note 1), so Gwen and Mia show 'none'.\n")
    doc.append(overlap_table() + "\n")
    doc.append("## Table 3. Model gain per set (percent)\n")
    doc.append(GAIN_NOTE + "\n")
    doc.append(gains_table() + "\n")
    doc.append("## Table 3b. Sonya under her three readings, percent\n")
    doc.append("Sonya's row in Table 3 shows reading C. Readings A and B are kept here because the lab engine still encodes B "
               "(3791ac4) until the controls of Note 5 are fought.\n")
    doc.append(sonya_table() + "\n")
    doc.append("## Table 4. The retired second reading\n")
    doc.append("Until 2026-10-10 the tables carried a second reading in which a stat cut was subtracted inside the target's "
               "own hero pile. The Hendrik pair E02 / E03 (no hero Defense row on the attacker: 1.2029 observed against 1.20 "
               "for the divisor and 1.25 for the subtraction) and M02 (Golden Guard plus 12 on the attacker: 1.199 against 1.20 "
               "and 1.217) measured the divisor on two pile states, so the second reading is retired. Its numbers stay in "
               "results_update_20261010.json as robust_signed for history and are not shown.\n")
    doc.append("## Table 5. Candidate fours (gain of the whole four over the captains alone, percent)\n")
    for s, title in (("S1", "S1 rally lead Seigel, Ursar, Viveca"), ("S2", "S2 rally lead Seigel, Dominic, Viveca"),
                     ("S3", "S3 garrison Seigel, Estrella, Aisling"), ("S4", "S4 softener Hank, Dominic, Viveca plus Mia (percent more enemy Infantry killed)")):
        doc.append(f"### {title}\n")
        doc.append(fours_table(s) + "\n")
    doc.append("## Notes\n")
    doc.append("Where the lab has not decided between two readings of one skill, the main tables show the reading the lab "
               "engine currently encodes and the note gives the other.\n")
    for n in sorted(NOTES, key=int):
        doc.append(f"Note {n}. {NOTES[n]}\n")
    text = "\n".join(doc)
    open(os.path.join(HERE, "JOINER_TABLE_2026-10-10.md"), "w", encoding="utf-8", newline="\n").write(text)
    print(text)


if __name__ == "__main__":
    main()
