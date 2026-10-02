# v9 / v9b / v9c PvP ladders as RELATIVE-ONLY rows (Stage 8R R4b, ingested 2026-10-02)

Ten deterministic battles from the 2026-07-04 farm ladders. The attacker fields T10 Infantry and T6 Marksmen with
Bradley as the only hero; the defender ([RTS]Colonel Muller) fields T7 Infantry and T6 Marksmen. The rungs are
50/50 at 3k-20k per side, plus one 40/20/40 point with T6 Lancers. Every battle is an attacker victory with the
defender wiped and the attacker's Marksmen untouched.

Transcribed from `wos_sim/data/pvp_ladder_v9.json`, `pvp_ladder_v9b.json` and `pvp_ladder_v9c.json`; those files
are unchanged. Battles that two ladders share are recorded once: v9's 6K v 6K is also v9c's 6K rung, v9's
10K v 10K is also v9b's 10K rung, and v9b's 6K rung is also v9c's 10K rung. The 6K v 6K battle was run 3x with
identical results.

**No Stat Bonuses panel was ever captured**, so these rows can never be scored absolutely. The corpus marks them
`row_kind: "relative_only"`, and the lab gate lists them as RELATIVE ONLY (scored by the R5 acceptance script, not by
the absolute definition). The scoring rule is stored as metadata only (STAGE8R_DESIGN.md v2.1, R5(a)):
- ONE strength constant covers all three ladders, solved from the 10k v 10k rung. That rung is tagged SOURCE
  (non-evidence).
- Every other 50/50 rung is evidence: its casualties per class and its Bradley S3 window [4p, 4p+3].
- The 40/20/40 point is outside the rule; whether R5 scores it is the owner's decision.

No fitted constant is stored anywhere in the corpus.

Open flag: the attacker is written '沃军' in v9 / v9b and '沃草泥的马' in v9c for the same battles.
