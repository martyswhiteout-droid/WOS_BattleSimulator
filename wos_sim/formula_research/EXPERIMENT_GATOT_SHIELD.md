# Experiment — the Gatot shield against Infantry dealers: budget or multiplier, and how dealers pool (pre-registered)

**Date:** 2026-10-01 · **Owner:** Martin (fights the battles) · **Analysis:** the frozen decision rule in §5 (a `gatot_shield_ladder.py` will be written against it when the reports arrive; nothing is fitted before then)
**Status:** DESIGNED, NOT FOUGHT. Item 3 of the 2026-09-30 recommendations ("design the Gatot shield ladder; no engine change without data").
**Trigger:** the 2026-09-30 killer-side Flora ladder (G01–G04, `wos_sim/data/experiments/Flora_2026-09-30`) fitted, from ONE rung, that the victim's Gatot shield absorbs ≈72 % of each turn's gross damage — that is what made a 10 % proc on half the turns move the clock 18 %. The engine has no shield mechanic: Gatot S2 "King's Bestowal" is encoded as a passive +30 % Infantry Defense (workbook row; `winprob._joiner_mults` folds it the same way). The deterministic lab law (`api.predict_deterministic_battle`, stage-6 kit) ABSTAINS for Infantry dealers against a Gatot-led target (`gatot_kit_unmeasured_inf_dealer`), and the stage-6 budget gate is measured only for non-Infantry dealers (Mueller B = 201.95, FarSeer 30.15, Alpaca 1419–1543 HP units per turn; `docs/HERO_KITS.md` kit-state law). So the one Gatot configuration every lab battle uses — Infantry killing a shielded Infantry — has no measured law.

---

## 1. The question, stated so a battle can answer it

Let **T(N)** be the number of turns it takes **N identical T6 Infantry** (hero-less as dealers, see §3) to kill **one T1 Infantry led by Gatot**. Two things are unknown and the same ladder separates both:

- **How the shield acts.** A *multiplier* (the engine's +30 % Defense proxy, or any "absorbs a fixed fraction" reading) scales the clock by a constant: T ∝ 1/gross. A *subtractive budget* (the form measured for Lancer/Marksman dealers: `net = max(0, N·r1 − B)`) removes a fixed amount per turn: below a threshold N\* the victim is **never killed** and the battle ends at the round cap with the victim alive.
- **How N dealers pool.** *Linear* (gross ∝ N, the stage-5 composition and the stage-6 kit's finding for non-Infantry mobs) or *square-root* (gross ∝ √N, the per-unit law's `dealer_count` option).

Four candidate laws, every one anchored on the measured G01 rung (N = 30 → 52 turns) and, for the budget forms, on the 72 % share fitted from the Flora rung. No other free parameter:

| model | pooling | shield | T(N) | threshold |
|---|---|---|---|---|
| **L0** | linear | multiplier | 52 · 30 / N | none |
| **S0** | √N | multiplier | 52 · √(30 / N) | none |
| **LB** | linear | budget B = 0.72 · gross(30) | 52 · 8.4 / (N − 21.6) | N\* = 21.6: N ≤ 21 never dies |
| **SB** | √N | budget B = 0.72 · gross(30) | 79.8 / (√N − 3.944) | N\* = 15.6: N ≤ 15 never dies |

Pre-registered predictions (turns; "cap" = the victim survives to the round cap):

| N | L0 | S0 | LB | SB |
|---:|---:|---:|---:|---:|
| 5 | 312 | 127 | cap | cap |
| 10 | 156 | 90 | cap | cap |
| 15 | 104 | 74 | cap | cap |
| 16 | 98 | 71 | cap | ~1400 |
| 20 | 78 | 64 | cap | 151 |
| 22 | 71 | 61 | ~1090 | 107 |
| 23 | 68 | 59 | 312 | 96 |
| 25 | 62 | 57 | 129 | 76 |
| **30** | **52** | **52** | **52** | **52** |
| 40 | 39 | 45 | 24 | 34 |
| 60 | 26 | 37 | 11 | 21 |

The rung that does the most work is **N = 20**: 78 / 64 / cap / 151 — every model at least 20 % from every other, and two of them predict outcomes that are not numbers at all (a cap versus a kill).

**Cross-check that costs nothing (recorded, not used in the decision rule).** The stage-6 per-unit law with no shield says ONE T6 Infantry (panel 198.3/188.3/0/0) kills this victim (panel 172.8/170.8/10/2) in 77.9 turns (K 12.524, G_w 10.889, G_l 1.0). Thirty of them √N-pooled: 14.2 turns; with a budget taking 72 % of the gross the clock stretches to 14.2 / 0.28 = **50.7 turns — the observed 52 to within one turn**, with no constant fitted to G01. Linear-pooled: 2.6 turns, stretched to 9.3 — five times short. So **SB** is the only candidate consistent with both the per-unit law and G01; **LB** would need the per-unit gross to be ~5× smaller than the law says. This is the expectation. It does not enter §5.

## 2. The observable — the victim must die, or visibly fail to

The clock is the victim's own Gatot S2 count (`triggers == turns`, the project's exact turn clock; it is on the victim's side, so the killers need no hero for it). Two kinds of outcome are both measurements:

- **Killed:** T(N) is the S2 count; Type-1 clocks are exact to ±1 turn, far finer than any gap in the §1 table.
- **Capped:** the report ends with the victim alive (0 losses, 0 injured) at the round cap (the corpus has seen 1500 on the Alpaca knife-edge). Record the S2 count and "capped". A cap at any N ≥ 5 is impossible under L0/S0 (they predict a kill within 312 turns everywhere), so one capped rung decides the shield's form on its own.

Everything on the killers' side cancels between rungs — tier, panel, captain — because only N varies. The N = 30 replicate makes that explicit: it must reproduce 52.

## 3. Setup

| | **Victim (constant)** | **Killers (only N varies)** |
|---|---|---|
| role | **Attacker** — [Lab]minimart, exactly as G01 | **Garrison** — the G01 garrison: [RTS]nanomart, [RTS]Martys Assistant, [RTS]MartysOtherFarm |
| troops | 1 × ordinary T1 Infantry | N × ordinary T6 Infantry, nothing else |
| captain | **Gatot** — the same hero, same level (20 in G04), same skill levels every rung. Capture the hero screen ONCE (S1/S2/S3 levels and stars): the S2 level is the one number the kit cannot scale without. | Same Gatot captain on the same account as G01 (it is inert for the clock — the garrison takes no damage — but it is part of the garrison's stat panel, so it stays). **No Flora, no other hero.** |
| stat panel (validity check, every rung) | Infantry **172.8 / 170.8 / 10.0 / 2.0** | Infantry **198.3 / 188.3 / 0.0 / 0.0** |
| chance skills | none | none — this ladder is **Type-1** (unlike G01–G04, typed 2 on the owner's instruction because of Flora) |

**Garrison Stats Source.** The game shows the strongest-stats account's panel for the garrison. Keep **all three accounts present with at least one troop each** and vary only the counts, so the stats source (and the 198.3 / 188.3 panel) cannot change. A rung whose garrison panel differs from G01's is void — re-fight it, do not correct it.

**Rungs and order.** 30 (replicate; expect 52) → **20** → 25 → 10 → 15. Then the knife edge, decided by the N = 20 outcome: if 20 is capped (LB), fight 22 and 23; if 20 is killed (SB, L0 or S0), fight 16 and 17. Optional, only if the accounts can field more than 10 T6 each: 40 and 60 (they sharpen the pooling exponent; the rungs at or below 30 need nothing new).

Six to eight battles. Every rung at or below 30 uses a subset of the troops G01 already used.

## 4. Capture and ingestion (unchanged project rules)

Per the `wos-battlereport-ingestion` skill: overview (both sides, timestamps), BOTH stat panels including the "Notes on Special Bonuses" popup, the skills panel with the S2 counts, every participant card, and the victim's hero screen once. Name the reports with the rung (`GS_N20_...`). A capped battle is recorded as capped with its S2 count, not as a kill. Validate with `scripts/validate_report.py`; register the folder in `_corpus/build_corpus.py` as Type-1 (the first Infantry-dealer-versus-Gatot-target ladder in the corpus); rebuild the corpus.

## 5. Decision rule — frozen now, applied later

1. **Validity first.** N = 30 must read 52 ± 1 and both panels must match §3 on every rung. Otherwise stop and flag to Martin (OCR-anomaly rule: a report that does not make sense is checked before any theory is touched).
2. **Shield form.** Any rung at N ≥ 5 with the victim alive at the cap → **budget** (L0 and S0 rejected outright). No cap on any rung down to N = 10 → **multiplier** (LB and SB rejected: both cap by N = 15).
3. **Pooling.**
   - Budget accepted: the largest capped N and the smallest killed N bracket N\*. LB requires 21 < N\* < 22, SB requires 15 < N\* < 16. N = 20 killed rejects LB; N = 20 capped rejects SB. If neither bracket fits, report N\* and stop: no engine change, a third pooling form is not invented on the spot.
   - Multiplier accepted: regress ln T on ln N over the killed rungs; the slope is −1.0 (L0) or −0.5 (S0), resolved to about ±0.05 by five exact clocks.
4. **Magnitude (budget only).** Fit B from the killed rungs, where 1/T is linear in N (LB) or in √N (SB): the intercept over the slope is N\* (or √N\*), and B = N\*·r1 (or √N\*·r1) in units of one T6 Infantry's per-turn gross. Report B (i) as a share of gross(30) — expected 0.72 — and (ii) in HP units through the per-unit law, comparable with the Mueller / FarSeer / Alpaca budgets.
5. **Tolerance.** The accepted model must predict every killed rung within ±1 turn plus 3 % (the Type-1 law's own tolerance on Gatot ladders is ≤ 0.4 turns; the 3 % covers the 72 % share having been fitted from a single rung). A model that needs a per-rung correction is not accepted.

## 6. What happens with the answer

- **Budget (LB or SB).** Engine change, through `ENGINE_REBUILD/ENGINE_CHANGE_CHECKLIST.md`: Gatot S2 becomes a per-turn subtractive shield on the holder's Infantry with the measured B (per Gatot copy state; the +30 % Defense proxy retired for S2, S1 and S3 untouched). The stage-6 kit gets its first Infantry-dealer budget and `gatot_kit_unmeasured_inf_dealer` is retired for this configuration. The display fold (`winprob._joiner_mults`) needs a matching treatment — a subtractive shield is not a per-row multiplier — designed then, not now. `GAME_RULES.md`, `docs/HERO_KITS.md` (Gatot) and `docs/PROC_CATALOG.md` updated; the Flora G-series re-derived with the measured B so its 72 % becomes measured rather than fitted. Gates: G12 winner lock, byte-identical composition anchors wherever the kit is not in play, the 22-battle calibration.
- **Multiplier (L0 or S0).** The proxy's FORM stands but its magnitude is re-derived from the ladder (one measured multiplier, replacing the assumed +30 %). The pooling exponent is written into the composition law; if it is √N it contradicts the stage-6 kit's linear finding for non-Infantry mobs, and the two are recorded as class-dependent, both measured.
- **Either way, still OPEN:** cross-copy scaling — S2 level, stars, and the tooltip's "protection equal to Attack × 6/12/18/24/30 % each time they attack" (the Alpaca test refuted the literal Attack × Expedition reading by 5–6×). A second ladder (same N, a different S2 level or a T3 victim with a different Attack) is designed only after this one lands.

## 7. Not in scope

Hero-led killers (Vulcanus: the S-curve regime), Lancer or Marksman killers (budgets already measured), any chance skill on either side, alliance or joiner buffs, and the Gatot-as-dealer slowdown (inert-state, quarantined 2026-07-19).
