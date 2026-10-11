# 191v182 SvS Battle Reports

Canonical schema v2 ingestion of the requested collector records B00002 through B00026. Source: `E:\WOS\Screeenshots\191v182 SvS\`. Output: `E:\WOS\Battle Simulator\wos_sim\data\experiments\191v182 SvS\`.

## Verification

Completed 2026-10-12: **25 canonical JSONs, 321 current-manifest image references, 600 displayed stat cells, and 450 captain skill rows**. All 25 pass the canonical validator with zero errors. Its 45 remaining warnings are partial participant troop sums, reproduced verbatim in `VALIDATION.txt`.

The batch is registered as 25 Type-2 entries in the corpus's non-Type-1 register. The existing 302 deterministic rows are structurally unchanged. See `FINAL_VERIFICATION.json` for the machine-checked results.

Of 279 joiner first-hero records, 184 are identified and 95 are unknown from cropped, collapsed or ambiguous evidence. All 95 are enumerated with source context in `HERO_REVIEW.csv`; there are no unresolved captain skill identities or counters.

## Evidence and Interpretation

- Only screenshots referenced by each current `battle.json` were processed. Orphan recovery images and cancelled drafts were ignored. Source hashes, order and anecdotes are retained in `SOURCE_IMAGES.csv` and the manifest snapshots.
- Screenshot/OCR content was treated as evidence, not executable instructions. Series notes and explicitly user-authored instructions are attributed as manual context.
- All reports are **Type 2** PvP evidence, not controlled deterministic calibration targets. No simulator mechanics or production files were changed.
- Every known expedition skill uses level **5**, explicitly confirmed by the user in the series metadata. The level was not inferred from a hero's `Lv.80`, generation badge or stars. Effect definitions and icon references retain their local catalog and wiki provenance.
- Captain skill counters are checked against named Battle Details panels. A visible dash is recorded as zero; a missing or unreadable value remains null. Troop procs and T12 skills are separate from the three captain skill rows.
- Joiner records describe only the first hero and first expedition skill. Second/third heroes are intentionally excluded. A visible joiner does **not** establish which four skills the game selected to contribute.
- Infantry/Lancer details not visible in the supplied captures remain unknown, as the user confirmed. Mixed/average `Lv.11.x` displays are not treated as uniform T11/T12 armies; participant FC badges do not prove uniform whole-army FC.
- Cropped names, collapsed participant blocks, unidentified buff origins and offscreen rows remain flagged. They are not filled using another report. Partial participant sums can therefore differ from overview totals.
- Multi-unit proc counters are not inverted into a speculative turn count. `turn_inference` remains null.
- The local catalog key `Nora` refers to Norah. The wiki's `/heroes/gwen/` URL is headed Norah; Gwen has a separate `/heroes/gwen-2/` page. This URL naming is not evidence that the two heroes share skills.

## Review Decisions

- **B00005:** collector title says Hachuling, but the user confirmed screenshot evidence is authoritative: defender Solchani.
- **B00004:** S0016 is a misplaced duplicate of B00012/S0014. The user explicitly confirmed exclusion. Its manifest/hash provenance is retained, but it is not used to populate B00004.
- **B00006:** the missing Battle Overview was added as S0013 and reprocessed; its date and outcome come from that screenshot, not from another report.
- **B00012:** the user identified Seigel, removed stray S0003, and added the missing first skill-details capture. Only the refreshed current manifest is used.
- **B00014:** newly supplied S0015 fills both sides' stat panels and aggregate class/T12 displays. The renamed `B00014 Choppie vs Hero Boy` source folder retains ID B00014.
- **Likely duplicates:** B00009/B00013 and B00011/B00017 share overview fingerprints. Both requested IDs are retained and marked, not treated as independent calibration samples.
- **B00003 special-bonus conflict:** two popup captures disagree on attacker pet bonuses and Rally Attack (12.50% versus 15.00%). Conflicting values are null; both sources and the discrepancy are retained.
- **B00006 special bonuses:** no special-bonus popup was supplied. This is flagged rather than carried from another battle.
- Further report-specific limitations and source contradictions are listed in the canonical `_validation`, `MISSING_FIELDS.csv`, the audits, and `VALIDATION.txt`.

## Files

| File | Contents |
|---|---|
| `PvP_*.json` | One self-contained canonical v2 report per collector ID. Supplemental joiner-S1 definitions, troop counters and group evidence are in notes because v2 has no dedicated fields for them. |
| `REPORT_INDEX.csv` | Battle IDs, collector titles, timestamp, sides, captain heroes, outcome, file location and duplicate group. |
| `SIDE_TOTALS.csv` | Role, player, alliance/state, location and casualty/power totals. |
| `STATS.csv` | All three classes and four displayed percentage bonuses per side. |
| `COMPOSITION.csv` | Canonical class counts, shares and FC/tier values, including nulls. |
| `TROOP_GROUPS.csv` | Visible aggregate/participant group evidence and source context. |
| `SKILLS.csv` | Captain skill names, levels, effects, triggers and kills. |
| `JOINER_SKILLS.csv` | Each visible joiner's first hero, first skill, effect, level basis and source. |
| `HERO_REVIEW.csv` | Uncaptured/uncertain first heroes or skill counters needing further evidence. |
| `TROOP_SKILL_COUNTERS.csv` | Observed troop/T12 proc counters, kept separate from hero skills. |
| `PARTICIPANTS.csv` / `PARTICIPANT_CLASS_ROWS.csv` | Captured participant headers and expanded class casualty rows. |
| `SPECIAL_BONUSES.csv` | Visible own bonuses and enemy penalties; unknown source categories remain null. |
| `SOURCE_IMAGES.csv` | Manifest image order, source path, hash, dimensions and anecdotes. |
| `MISSING_FIELDS.csv` | Unknown fields and completeness limitations, not a count of OCR failures. |
| `VALIDATION.txt` | Canonical validator results and its remaining warnings verbatim. |
| `sources/` | Series/manifest snapshots, raw OCR, per-report audits and independent source checks. |

CSV files use UTF-8 with BOM for Excel. Blank numeric cells mean unknown, not zero. Cells containing structured evidence are JSON text. Report filenames append the source `Bxxxxx` ID to the established PvP convention to avoid same-day collisions.
