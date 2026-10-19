# Independent Local QA: 2026-10-19

Scope: B00032, B00048 and B00049 only. Read FACTS_CONTRACT.md, their existing raw facts and staged manifests, test_sheet_v11.md, and owner_clarifications_2026-10-19.json. Visually inspected every listed image in the corresponding source folders: B00032 S0001-S0005, B00048 S0001-S0004, B00049 S0001-S0006 (15 images). Read-only dimensions/SHA-256 checks match all 15 manifest entries. No OCR rerun, fact edits, or E: writes.

## Actionable Findings

1. **[P2] B00048 misdescribes S0003 as a tiny strip.** In sources/facts/B00048.json, missing[2] (line 261) and flags[1] (line 267) are incorrect about this source. S0003 is a readable 503x788 Stat Bonuses screenshot, byte-identical to S0002; SHA-256 is `84bd8e58f4a00337566c6c6a03b5baefc6965c703b8c22bef3542858b7c2338f`. Original-resolution visual inspection confirms the complete troop comparison and all 24 percentages. Suggested correction: "Special-bonus popup not captured; S0003 duplicates S0002's readable troop/stat panel." Keep specials empty with the missing-popup warning; do not invent a popup or new values.
2. **[P2] B00049 has the same S0003 provenance error.** In sources/facts/B00049.json, missing[3] (line 389) and flags[2] (line 395) call S0003 an unusable strip. It is a readable 503x788 duplicate of S0002; SHA-256 is `c878e06ed5d0a6b9d5cfd281005a6908fe37d0ee467cb0f1c987c42f68439de5`. Suggested correction: "Special-bonus popup not captured; S0003 duplicates S0002's readable troop/stat panel." The manifest is correct. Keep the missing-popup gap.

The first reduced previews of these duplicate images appeared as strips; original-resolution reinspection and exact hashes resolve that preview artifact. Findings above concern the facts' wording, not damaged images or incorrect manifests. Facts were not changed.

## Visual Passes

- **Roles, identities, sources:** B00032 is left attacker Colonel Muller, DEFEAT, versus right defender Mr Garvey at 2026-10-19 17:47:51. B00048 is left defender Mr Garvey, VICTORY, versus right attacker Alpaca (Chinese display name matches facts) at 18:14:42. B00049 is left defender Mr Garvey, VICTORY, versus right attacker Colonel Muller at 18:27:35. Coordinates match each overview. Visible Bonus Source portraits match those respective owners; no different stats-source player is shown. Mr Garvey remains garrison captain, supported by v11 context and the captured first defender headers where available.
- **Overview totals:** B00032 Muller: troops 5000, power loss -5250, losses 0, injured 1750, lightly injured 3250, survivors 0; Garvey: 14, 0, 0, 0, 0, 14. B00048 Garvey: 13, 0, 0, 0, 0, 13; Alpaca: 1000, -1050, 0, 350, 650, 0. B00049 Garvey: 14, 0, 0, 0, 0, 14; Muller: 5000, -5250, 0, 1750, 3250, 0. All match. All three defending garrisons have zero injured.
- **All stat rows:** All 72 displayed percentages were checked against their own report's facts, including repeated panels. The table below records Attack / Defense / Lethality / Health in class order; Garvey repeats across three reports and Muller across B00032/B00049, with sides correctly reversed.

| Owner | Infantry A/D/L/H | Lancer A/D/L/H | Marksman A/D/L/H |
|---|---|---|---|
| Garvey, all three reports | 1243.0 / 1251.5 / 417.5 / 373.3 | 640.7 / 585.6 / 442.5 / 410.3 | 1699.0 / 1683.1 / 631.9 / 548.9 |
| Muller, B00032/B00049 | 189.1 / 189.7 / 122.0 / 110.7 | 189.1 / 179.2 / 115.3 / 104.6 | 189.1 / 184.2 / 131.2 / 124.6 |
| Alpaca, B00048 | 524.1 / 516.9 / 119.7 / 111.3 | 192.7 / 173.0 / 145.5 / 136.1 | 186.2 / 176.0 / 139.1 / 135.0 |

- **Hero identity, level and generation:** Garvey's Gatot is Lv80/S8 and Aisling Lv80/S16 throughout. Alpaca's Gatot is Lv64/S8, not level 8 or 3. B00032 TaMouThee's Mia is Lv1/S3; B00049 all three visible Wayne portraits are Lv80/S6. These generation labels are correctly separate from skill levels and stars. Garvey Gatot's five filled stars agree with facts. Other uncertain stars remain null; no S label has been used as a star count. Skill levels 5/5/5, 1/1/4, Alpaca 3/3/3, Mia first skill 3 and Wayne first skill 4 are sheet-provided context, not tooltip observations.
- **Hero versus troop counters:** Exactly three Gatot hero skills are retained; the fourth icon row is separate troop-skill evidence, not Gatot skill 4. Its exact "Crystal Shield II" name remains the facts' catalog-based identification, not text printed on these screens. Counter checks are below. All printed dash kills match recorded zero; no counter has been multiplied or rounded.

| Report | Gatot hero triggers, slots 1/2/3 | Separate troop triggers | Aisling triggers, slots 1/2/3 | Aisling slot-3 kills | Recorded clock |
|---|---|---|---|---|---|
| B00032 | right 1 / 174 / 1 | right 74 | right 1 / 58 / 58 | 234 | right 174 |
| B00048 | left 1 / 153 / 1; right 1 / 153 / 1 | left 57; no right troop row | left 1 / 51 / 51 | 51 | left 153 |
| B00049 | left 1 / 152 / 1 | left 61 | left 1 / 50 / 50 | 162 | left 152 |

- **Troops and FC badges:** Muller ordinary T1 Infantry 5000 and Alpaca FC1 T1 Infantry 1000 match. Garrison aggregate Infantry is FC6/count3 in B00032/B00048 and FC6/count4 in B00049; this does not establish every owner's badge. Individual FC8/6/5 ownership is correctly distinguished as sheet context where unopened. B00032 additionally shows one unbadged T1 Lancer and ten unbadged T5 Marksmen; minimart ownership of the Lancer is contextual, not visually proven by an expanded row. B00049 expanded TaMouThee FC5 and A A Ron FC6 rows confirm their individual badges; minimart's T5 Marksmen have no FC badge. JayKwalynn FC8 agrees with the direct owner clarification, not the cropped row or aggregate icon.
- **Participant headers and rows:** B00032 headers match Garvey troops1/kills13, TaMouThee 1/8, A A Ron 1/8, with power loss and losses zero. TaMouThee's expanded FC5 Infantry has kills8, all casualties0, survivors1; Mia is the only occupied hero slot. B00049 headers match Garvey 1/13, minimart 10/1711, JayKwalynn 1/10, TaMouThee 1/8, A A Ron 1/8, all power loss/losses0. Visible minimart, TaMouThee and A A Ron rows match all recorded class/tier/FC, kill and casualty fields. Each Wayne is first slot with the other two vacant. Participant troops sum14 and kills sum1750; the facts' side kills are supported by these headers, not inferred solely from opposing injuries.
- **Special popup:** Only B00032 S0003 shows the popup: Defender Troops' Defense left +0.00%, right +5.00%, matching facts. No named origin is printed; source_kind null is conservative. B00048/B00049 provide no popup despite the duplicate stat images.

## Remaining Gaps

- **Same-day standard/control remains absent.** Already flagged in all three facts and explicitly accepted as a missing-reference flag by the owner. Do not substitute an older standard or assert a measured same-day no-Mia/no-Wayne effect.
- **B00032:** minimart's expanded participant row and especially the added Lancer's own kills are not captured. Garvey's row is collapsed; A A Ron's detailed row is below the crop. Their unseen values must not be reconstructed from totals. Attacker participant detail and the Lancer hero section are not captured.
- **B00048:** no participant list, no special-bonus popup, and no screenshot skill tooltips. Individual standard-garrison ownership/FC and no-joiner intent therefore retain sheet provenance. Null stars remain unresolved, including Alpaca's Gatot and Garvey's Aisling.
- **B00049:** JayKwalynn's header and Wayne are visible, but the required individual Infantry row is below the crop. FC8 is owner-confirmed; per-row kills/casualties are still not directly seen and rows should remain empty. Garvey's row is collapsed, attacker participant detail is offscreen, and both special popups are missing. Aisling stars remain unresolved.

Verdict: **Numeric and visible identity/role/FC checks pass; provenance wording needs the two corrections above.** Evidence gaps remain explicit. No new images, older reports, inference-derived missing row values, or OCR output were used to fill them.
