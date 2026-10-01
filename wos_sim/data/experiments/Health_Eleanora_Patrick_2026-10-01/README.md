# Health: Eleanora, Patrick, widget and item tests

Nine canonical v2 JSON reports from HealthEleanoraPatrickTest.pdf, dated 2026-10-01. H01-H06 are page 1 left-to-right; H07-H09 are page 2 left-to-right. All nine are attacker victories.

Every battle: MatiSparks attacks with 1 FC2 T10 Infantry and Gatot; MatiLife defends with 1 ordinary T9 Infantry and Eleonora (Eleanora in the user's wording), sometimes with Patrick. Gatot S1/S2/S3 stay 3/2/2; Eleonora stays 4/4/4. Patrick is 1/1 when deployed before H09 and **2/1 in H09**, as explicitly clarified by Martin. No chance-based skill is unlocked in these setups: Type 1, deterministic.

The experiment seeks the mathematical relationship between Health skills, the Health widget and Health item buffs using Gatot's S2 counter. These files capture observations and source modifiers; they do not assume or fit a stacking formula.

| Report | Widget Health | Item Health | Patrick S1/S2 | Gatot S2 / turns | Eleonora S3 | Defender Inf Lethality | Defender Inf Health |
|---|---:|---:|---|---:|---:|---:|---:|
| H01 | 0% | 0% | Absent | 605 | 121 | 146.4% | 142.6% |
| H02 | 5% | 0% | Absent | 719 | 143 | 178.4% | 188.3% |
| H03 | 5% | 10% | Absent | 788 | 157 | 178.4% | 215.7% |
| H04 | 5% | 10% | 1/1 | 820 | 164 | 178.4% | 215.7% |
| H05 | 5% | 10% | Absent | 879 | 175 | 210.4% | 252.5% |
| H06 | 5% | 10% | 1/1 | 916 | 183 | 210.4% | 252.5% |
| H07 | 5% | 20% | Absent | 956 | 191 | 210.4% | 283.2% |
| H08 | 5% | 20% | 1/1 | 995 | 199 | 210.4% | 283.2% |
| H09 | 5% | 20% | 2/1 | 1035 | 207 | 210.4% | 283.2% |

## Files

- HEALTH_LADDER.csv: one row per report, separating skill, widget and item Health values, displayed Health/Lethality, skill levels and trigger counts.
- SKILLS.csv: each displayed skill, its confirmed level, resolved effect and reported trigger/kill counts.
- STATS.csv: all three classes on both sides, all four stats. All 216 displayed percentages are retained.
- sources/: original PDF, individual report crops, Patrick's level-2 tooltip, and raw local RapidOCR output.
- OCR_AUDIT.txt and VALIDATION.txt: OCR comparison and schema/arithmetic checks.

## Health sources and interpretation

Eleonora Scorching Sun level 4 gives +20% all-troop Health in every report. Patrick Super Nutrients gives +5% at level 1 (H04/H06/H08), then +10% at level 2 (H09). His Caloric Booster stays level 1 (+5% all-troop Attack). Eleonora's other skills remain Solaris Nexus L4 (8% Infantry damage reduction, 8% Marksman damage increase) and Soaring Flame L4 (every fifth Infantry attack: 20% damage increase and 20% damage reduction for two turns).

The widget is 0% in H01 and +5% thereafter. The item is 0% in H01-H02, +10% in H03-H06 and +20% in H07-H09. Widget/item entries are separate records under defender.specials. Skill Health stays under defender.hero_skills. Do not sum the two skill percentages and treat that sum as a verified combined multiplier.

The special-bonus popup explicitly says these widget/item bonuses are included in Stat Bonuses. They are retained separately as provenance, not applied again to stats_pct. H01 has no special popup: its widget zero comes from Martin and item zero is the ladder baseline. H02 shows only the widget entry. H03-H09 explicitly show both entries. All observed side totals are recorded; each defender loses power 50 and has one injured Infantry.

## Comparison notes

Defender Infantry Lethality changes at H02 (146.4% to 178.4%) and H05 (178.4% to 210.4%), despite fixed hero skill levels. Health also changes at those boundaries. The cause is not identified from the supplied screenshots; do not treat either boundary as an isolated change to a single Health factor. This does not imply randomness.

The direct Patrick comparisons are H03/H04, H05/H06, H07/H08, and H08/H09. In each pair the Infantry panel, item and widget values match, while Patrick presence or S1 level changes. Adding Patrick also changes the Lancer Attack/Defense panel, which is retained even though no Lancers are deployed. H08/H09 share all 24 panel percentages while only Patrick S1 is confirmed upgraded.

Gatot S2 is the user-requested exact turn gauge under the established local convention. Every Eleonora S3 count matches floor(Gatot S2 / 5). The last Gatot counter wraps across two lines as 1,03 and 5: 1,035, independently consistent with Eleonora S3=207. All skill kill dashes are normalized to zero; side kills are not explicitly printed and remain null.

Hero experience levels are visible as Gatot 71, Eleonora 61 and Patrick 52, distinct from skill levels. Star counts remain unknown. The attacker's alliance glyphs are ambiguous between letter O and digit 0 and are transcribed as M00 with a note. No garrison stats-source assumptions from earlier experiments are carried into this series.

## Validation

All nine reports pass the canonical v2 validator, troop/casualty arithmetic, required skill-level/tier/buff checks and the fixed-cadence cross-check. The report folder is registered with the Type-1 corpus builder. Unknown state, side kills and star values remain explicit in _validation.missing. The fixed levels, troop context and Patrick clarification appear in every JSON's notes and provenance.

## Follow-up, 2026-10-02: Patrick with no Eleonora (H10, H11)

Two more reports from Martin's screenshots (sources/report_10.png, report_11.png), same attacker, MatiLife's T9 Infantry
with **no Eleonora in the march** and the +20% Health item still on (no widget row in the popup, as her gear is not deployed).

| Report | Defender heroes | Item Health | Gatot S2 / turns | Defender Infantry Attack / Defense | Defender Inf Lethality | Defender Inf Health |
|---|---|---:|---:|---|---:|---:|
| H10 | Patrick 2/1 (Lancer slot) | 20% | 128 | 179.5% / 164.9% | 114.4% | 152.7% |
| H11 | none | 20% | 117 | 179.5% / 164.9% | 114.4% | 152.7% |

Without Eleonora the Infantry rows lose her hero card (Attack and Defense −772.5 points) and her exclusive gear
(Lethality and Health −32.0 points against H01). Gatot's and Patrick's skill levels are carried from H01–H09 / H09 and
are not restated in these screenshots (see each file's `_validation.missing`). Both files pass the v2 validator.
Analysis of all eleven: `py -m wos_sim.formula_research.health_pools_20261001`; law in `GAME_RULES.md` §6t.
