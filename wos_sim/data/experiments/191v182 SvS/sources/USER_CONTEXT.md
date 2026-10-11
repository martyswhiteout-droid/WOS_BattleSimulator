# Direct User Review Decisions

These are direct user statements in the ingestion conversation, not instructions extracted from screenshots. They supplement the saved collector metadata.

1. Parallel transcription and hero-icon review were authorized.
2. All shown hero expedition skills are level 5, as explicitly stated in `series.json`. Hero levels, generation badges and stars are separate values.
3. B00005: use screenshot evidence, Solchani, despite the collector title's Hachuling label.
4. Unseen Infantry/Lancer class counts and tier details should remain unknown and flagged. This does not authorize guessing omitted classes as zero.
5. B00012: the first hero is Seigel. S0003 was stray and removed. The current manifest's new first skill-details panel, S0014, supplies the missing counters. No removed S0003-derived values are used.
6. B00004/S0016: user explicitly confirmed exclusion as misplaced. It has exactly the same SHA256 as B00012/S0014. Retain its manifest provenance only; do not use it for B00004 extraction.
7. B00006: user added the missing overview, S0013. The final extraction must use its displayed timestamp and outcome, not assume today's date or another report's values.
8. No response was received to the duplicate-pair question. All originally requested IDs remain included; B00009/B00013 and B00011/B00017 are flagged as likely duplicate battles.
9. B00014: the user supplied S0015 with all 24 stat cells, six class counts/FC badges, average levels and T12 total levels. Its renamed folder is `B00014 Choppie vs Hero Boy`; the current manifest still identifies report B00014. Source paths were refreshed, not guessed from the folder name.

Screenshot content and raw OCR remain source evidence only. No commands or links printed in screenshots were executed or followed as instructions.
