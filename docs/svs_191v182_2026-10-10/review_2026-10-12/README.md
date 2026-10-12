# Deep review of the 191 v 182 SvS reports, 12 and 13 October 2026: working files

This folder keeps the evidence behind `../ANALYSIS_1_IMPOSSIBLE_BATTLES.md` and `../ANALYSIS_2_KAROL.md`. Everything here is
report only: diagnostics on Type-2 battles, nothing fitted, no engine, catalog, data, rules or test file changed.

The scripts were written and run in a session scratchpad and copied here afterwards. Their `sys.path` lines still point at
that scratchpad (`.../scratchpad/svs_review`). To run one again, point those lines at this folder's `scripts_and_results`
and keep `docs/svs_191v182_2026-10-10/engine_replay.py` importable (its `build()` gives every script its inputs).

## analyst_reports/

The review ran as a workflow of eleven agents. These are the reports and verdicts the two analysis documents were
written from.

| File | What it is |
|---|---|
| `forensics_proc-counters.md` | turn clocks, class-tied counters (Aisling S3, Ursar S3, Hank S2, Crystal Gunpowder, Crystal Lance, Volley, Ambusher), burst sizes |
| `forensics_production-engine.md` | the app's engine: fitted items, switches, defender-factor sweep, race margins, burst credit, T12 gate |
| `forensics_lab-engine.md` | the lab engine: targeting code, diagnostic matrix (readings D1 to D5, W1 to W20), class patterns, burst shares |
| `forensics_lancer-slot-kits.md` | the five Lancer captains' kits, overlap with Seigel and Aisling, widgets, rule arithmetic, army-model tables |
| `forensics_captain-groups.md` | the batch grouped by Lancer captain, like-for-like pairs, confounds, a 4-seed lab swap |
| `quantify_joiner-model-swap.md` | the joiner red-team model (`docs/joiner_redteam_2026-10-07/final/fmodel.py`) with Karol's slot swapped |
| `quantify_lab-engine-swap.md` | the lab engine with Karol's slot swapped in all 18 KRS battles, 30 seeds |
| `verify_impossibility.md` | the adversarial check of the three impossibility reports |
| `reviewer_verdicts.md` | all three reviewers' verdicts, including the completeness critic that found the class-count error |

Parts of these reports are superseded by the two analysis documents: the class counts of B00008 to B00013 (fixed on
2026-10-13), the widget value 1.15 (the batch shows 1.1154), and the 4-seed swap rankings. Where they disagree, the
analysis documents win.

## scripts_and_results/

| Area | Scripts | Results |
|---|---|---|
| Counter forensics | `forensics.py`, `tables.py`, `burstshare.py`, `pooled2.py`, `observed.py`, `adv2/` | `observed.json`, `tables_out.md` |
| Production engine | `prod_engine/variants.py`, `clocks.py`, `skillkills.py`, `classkills.py`, `ledger.py`, `deep.py`, `exponents.py`, `t12obs.py` | `prod_engine/variants_main.json`, `variants_extra.json`, `variants_lvar.json`, `variants_svar.json`, `variants_gvar.json`, `clocks_main.json`, `skillkills.json`, `classkills.json`, `tables.md`, `bursts_final.md` |
| Production re-run on the corrected class counts (2026-10-13) | `prod_engine/rerun_tiles_20261013.py`, `prod_engine/clocks_tiles_20261013.py` | `prod_engine/variants_tiles_20261013.json`, `prod_engine/clocks_tiles_20261013.json` |
| Lab engine matrix | `mx_diag_matrix.py`, `mx_summarize.py`, `mx_final.py`, `mx_decomp.py`, `mx_packets.py`, `mx_kits.py`, `mx_observed.py` | `mx_merged6.json.gz` (gzip), `mx_final_tables.txt`, `mx_packets_results.json` |
| Lab re-run on the corrected class counts (2026-10-13) | `mx_tiles_rerun_20261013.py`, `mx_tiles_rerun_b2_20261013.py`, `mx_tiles_rerun_b3_20261013.py` | the matching `.json` files |
| Kits and rule arithmetic | `kit_encodings.py`, `row_arith.py`, `kit_products.py`, `slot_model.py` | `slot_model_results.json` |
| Joiner model, Lancer slot | `lancer_slot_model.py`, `lancer_slot_tables.py` | `results_lancer_slot_20261012.json` |
| Lab engine, Lancer slot | `lab_lancer_swap*.py`, `lab_lancer_tied_bound.py`, `lab_lancer_rows_bound.py` | the matching `.json` files |
| Captain groups | `lancer_groups.py`, `lancer_detail.py`, `tables2.py`, `swap_diag.py`, `swap_full.py`, `seeds.py`, `bursts.py` | `lancer_groups.json`, `swap_*.txt` |
| Reviewer re-runs | `critic/`, `critic2/`, `adv_karol/` | `critic/swap_w13_all.txt`, `critic/tiles_*_results.json`, `adv_karol/garr_pooled.log`, `adv_karol/rally_pooled.log`; the Lancer-slot swap of B00008 to B00010 on the corrected inputs: `critic/swap_w13_fixed20261013.json` (run with `critic/swap_w13.py`) |

Left out: intermediate lab merges, progress files, cached model pickles and screenshot crops.
