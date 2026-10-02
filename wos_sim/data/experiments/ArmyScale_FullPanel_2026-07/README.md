# Army-scale lab battles with full panels (Stage 8R R4b, ingested 2026-10-02)

Ten deterministic (Type 1) army-scale lab battles, 2,000 to 20,000 troops per side, all with the full
Stat Bonuses panel of both sides. They were fought 2026-07-08/09 (exp1-exp7) and 2026-07-28 (X1, X2).

Each file is a v2 transcription of the pre-v2 summary file named in its `PROVENANCE:` note
(`wos_sim/data/experiments/exp*.json`). The summary files are unchanged. No value was added that the summary does
not record: unknown = `null` + `_validation.missing`, and derived values are named as such. No screenshot of these
battles is stored in the repo.

| file prefix | source summary | supersedes corpus row |
|---|---|---|
| exp1_ | exp1_mirror_20k.json | exp1_mirror_20k |
| exp2_ | exp2_mirror_2k.json | exp2_mirror_2k |
| exp3a_ | exp3a_lancer.json | exp3a_lancer |
| exp4_ | exp4_inf_vs_lancer.json | exp4_inf_vs_lancer |
| exp4b_ | exp4b_inf_vs_lancer_mueller_updated.json | exp4b_inf_vs_lancer_mueller_updated |
| exp4c_ | exp4c_inf_vs_lancer_gordon.json | exp4c_inf_vs_lancer_gordon |
| exp5_ | exp5_inf_vs_marksman.json | exp5_inf_vs_marksman |
| exp7_ | exp7_alliance_garrison_mirror_20k.json | (new) |
| expX1_ | expX1_lan_vs_mm_10k.json | (new) |
| expX2_ | expX2_inf_vs_mm_10k.json | (new) |

Open flags (`_validation.suspicions`; corpus flags via `_corpus/corrections.json`):
- exp7: the deployed class is inferred (formation glyph not legible), corpus flag `class_inferred`.
- exp3a: the source writes "~4205 survivors", corpus flag `survivors_marked_approximate`.
- exp2: the source's 2026-07-25 verification note quotes exp1's power-loss numbers.

Not here, by classification: exp3b, exp6a and exp6b are Type 2 (procs). They are listed in the corpus JSON under
`non_type1_records`, not as rows.

Validate: `py .claude/skills/wos-battlereport-ingestion/scripts/validate_report.py <file>`.
