# Norah and Ahmose tests, 2026-09-29

Ten canonical v2 battle JSONs from Norah_AhmoseTests.pdf. N01-N04 are the four Norah-series tests; A01-A06 are the six Ahmose-series tests. Each series includes its zero-hero defender control. All ten battles were attacker victories.

REPORT_INDEX.csv is the flat comparison table; SKILLS.csv lists all captured skills, descriptions, levels, trigger counts and scope. The sources folder holds report crops and raw local RapidOCR output for audit.

| Report | Source | Defender configuration | Gatot S2 triggers / inferred turns | Defender S1 reported triggers |
|---|---|---|---:|---:|
| N01 | Page 1, report 1 | No heroes (control) | 281 | - |
| N02 | Page 1, report 2 | 1x Norah; captain S1 L1; 0 joiners S1 L1 | 289 | 1 |
| N03 | Page 1, report 3 | 2x Norah; captain S1 L1; 1 joiners S1 L1 | 297 | 1 |
| N04 | Page 1, report 4 | 3x Norah; captain S1 L1; 2 joiners S1 L1 | 306 | 1 |
| A01 | Page 2, report 1 | 1x Ahmose; captain S1 L1; 0 joiners S1 L1 | 673 | 134 |
| A02 | Page 2, report 2 | 2x Ahmose; captain S1 L1; 1 joiners S1 L1 | 673 | 268 |
| A03 | Page 2, report 3 | 3x Ahmose; captain S1 L1; 2 joiners S1 L1 | 673 | 402 |
| A04 | Page 3, report 1 | No heroes (control) | 458 | - |
| A05 | Page 3, report 2 | 3x Ahmose; captain S1 L2; 2 joiners S1 L1 | 705 | 423 |
| A06 | Page 3, report 3 | 1x Ahmose; captain S1 L2; 0 joiners S1 L1 | 705 | 141 |

## Troops and roles

Page 1: LEFT attacker [Lab]MartysOtherFarm fields 1 ordinary T1 Infantry; RIGHT defender [RTS]Martys Assistant fields 3 ordinary T1 Infantry.

Pages 2-3: RIGHT attacker [Lab]minimart fields 1 ordinary T6 Infantry; LEFT defender fields 3 ordinary T1 Infantry. The left-side DEFEAT banner is the defender's result. All troop icons were checked; none displays an FC badge. The defended account changes between Colonel Mueller and nanomart and is retained per report.

## Skill-level distinction

Norah: only Combined Arms is displayed/unlocked, at skill level 1 (3% less damage taken and 3% more damage dealt for Infantry and Marksman). The hero portrait also reads Lv.1. The reported trigger row stays 1 for each of N02-N04.

Ahmose A01-A03: all copies' skills are 1/1/1. A05: captain 2/1/1 plus TWO joiners at 1/1/1. A06: captain 2/1/1, NO Ahmose joiners. Captain S2 Prayer of Flame and S3 Blade of Light stay at level 1. Only Skill 1 is represented as each joiner's flag contribution. Hero experience Lv.51 in Skill Details is separate from these skill levels.

Viper Formation level 1: pause the Infantry attack once every four times; reduce damage taken by Lancers/Marksmen by 10% and Infantry by 10% for two turns. Level 2: 15% and 25%, respectively. Prayer of Flame level 1: Infantry damage +20%. Blade of Light level 1: Infantry damage per attack +12% and target damage taken +5% for one turn. These descriptions come from the PDF tooltips, not an assumed max-level kit.

The multi-copy S1 counters are recorded as report aggregates. Individual captain/joiner counters are unknown and left null. A05 explicitly stores a mixed-level aggregate plus separate captain L2 and joiner L1 entries; do not sum that aggregate again with individual records. All skill kill dashes are normalized to zero; absent individual counters remain null.

## Review notes

- A05's defender panel was first ingested as 189.1%/181.7% (the A04 control's values). CORRECTED 2026-09-30 after Martin re-checked the source screenshot: the A05 panel is identical to A06's (306.7%/299.4%), as expected for the same captain with only joiners changed. In-file fix + `_corpus/corrections.json` entry.
- A06's overview identifies nanomart, but the expanded nanomart and MartysOtherFarm cards show empty hero slots. Your captain-only Ahmose instruction is preserved; the captain's player name remains unknown because the third participant card is not captured. City owner and combat captain must not be conflated.
- Gatot's skill levels are not shown. Golden Guard and King's Bestowal descriptions include the local reference level ladder; the actual levels remain null. No Royal Legion row is shown in these reports. Hero stars are not reliably legible and remain null.
- 673 repeats independently in A01-A03, and 705 repeats independently in A05-A06. The A05 panel image in the PDF shows the A04 control's values; the owner's 2026-09-30 re-check screenshots (sources/A05_stat_panel_owner_recheck_2026-09-30_a/b.png) show the true A05 panel (= A06) and supersede it.
- Participant details outside the crop remain unknown; residual troop/power values are identified as derived in the JSON notes. Special-bonus popups are absent. All 240 displayed stat percentages are captured.

## Validation

All ten files pass the project v2 validator and casualty arithmetic checks. The validator emits warnings for genuine displayed percentages below 10 (e.g. +2.0%, +2.2%, +3.2%, +4.0%). These are not fractions and were retained as printed. Full validator warnings are in VALIDATION.txt; unresolved source gaps and discrepancies are listed in each JSON.
