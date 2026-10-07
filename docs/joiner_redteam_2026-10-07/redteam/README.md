# Re-running the red-team evidence

Scripts by the red-team agent (2026-10-07). Model-based (`rt06_model.py`): the measured T1 cells, rule C pooling, the
owner's ambush rule, the measured / adopted pile algebra; no troop procs, no Gatot shield, equal panels, level 5.
Not an engine result.

- Run each script FROM THIS FOLDER with `PYTHONPATH` set to the repo root, e.g. (bash)
  `cd docs/joiner_redteam_2026-10-07/redteam && PYTHONPATH="E:/WOS/Battle Simulator" py rt09b_tables.py`.
- `rt09b_tables.py` generates `ROUND3_TABLES.md` from the `*_results.json` files. `rt08_draft_eval.py` and `rt09_tables.py`
  expect the unfinished `rt06_rank` output and are kept for the record only.
- Empty outputs: `rt06_rank.out.txt`, `rt06_rank_dominic_inert.out.txt` (stopped at the 60-minute background limit) and
  `rt06_rank_set1_640.out.txt` (stopped by the agent). The fours in the tables come from the short-list greedy runs
  `rt11`, `rt12`, `rt12b`, `rt12c`.
- `rt06_results.json` predates the amplifier-pool and one-status fixes; its single-flag values stand, and Gwen's X1 values
  are the corrected ones in `rt09b`.
- `rt04b` / `rt05b`: the pooling-scope ladder and the wall-constrained formation optimum (round 2); `rt01` / `rt02`:
  the round-1 backline and cut checks.
