R4: ACCEPT WITH CONDITIONS

# STAGE 8R / R4, evaluation (eval-R4, 2026-10-07)

I evaluated R4, uncommitted on HEAD `184427d`, against a clean `git archive 184427d`. My scripts and outputs are in the scratchpad under `stage8r/eval_r4/`.

## Gates (worktree vs 184427d)

| gate | result |
|---|---|
| backtest | byte-identical, PASS 39/39 |
| regression | byte-identical, ALL GREEN |
| stage6_validate | byte-identical (exit 1, the standing D6 / W6 FAILs) |
| scoreboard [1]–[10] (1,358 lines) | byte-identical |
| full pytest | 1434 passed / 7 skipped / 21 xfailed (base 1406) |

The avatars manifest was restored after pytest.

The [11] numbers reproduce:
- 76/76 identical;
- 5/13 winners called;
- 1/13 median end turns inside the clock band;
- Ambusher 5.9×, Volley 2.5×, Gunpowder 1.8×.

## 1. Ratchet rule 2 (`q1_cells.py`)

For 12 cells I read the source rows myself and listed which passives were active (counter pairs, Bands of Steel = a Lancer striking T7+ Infantry, Body of Light FC8+, Flame Charge FC8+). All 12 match `cell_passives()`:
- K Inf→Lan carries Master Brawler.
- K Lan→Mar carries Charge.
- K Mar→Inf carries Ranged Strike.
- G_l Lancer T2 and G_w Lancer T6 carry their counters.
- K Inf→Inf, K Lan→Inf, G_w Inf T3 / T7, G_l Inf T7, G_l MM T6 and the T10 FC2 pair cell carry nothing.

A sweep over every class pair, T1–T10 and FC 0–10 finds:
- no counter applied (no ×1.21);
- Bands of Steel ×1.10 on Lan→Inf from T7;
- Body of Light ×1.04 / 1.06 on Infantry targets only;
- Flame Charge ÷1.04 / 1.06 on Marksman dealers (on MM→Inf it cancels exactly against Body of Light).

No passive is applied twice, and none is suppressed wrongly: no source row ever had Bands, Body of Light or Flame Charge active.

## 2. Labels

- **Crystal Shield conversion: ASSUMED, but the report presents it as derived.**
  - The law fixes only the ratio t_unit = K D H G_w G_l / (A L). Putting K·G_w on the dealer's side instead changes the 36-damage offset by K·G_w (12.5–567×).
  - Negligible at army scale under either split. It would matter for a lab test of the shield.
- **Over-labels:**
  - The T12 cut "in the one pooled divisor" is labelled MEASURED. GAME_RULES §6u says pooling is SUPPORTED (chosen after seeing H01–H10), and the form is measured for hero cuts only.
  - The report's "MEASURED form" for Body of Light's extra has the same problem.

## 3. Ambusher with no enemy Marksmen (MAJOR)

**What the engine does.**
- Both readings deal zero: "extra" finds no target; "redirect" leaves the normal attack where it was.
- Only a per-proc flag records this; no labelled rule.

**What the reports show.** RAW_07's attacker fired 7 times and killed 12,584 against a side that deploys no Marksmen. That is 1,798 per trigger, inside the 693–7,677 range of the 13 rows where Marksmen stand. So the strike lands somewhere. The default makes those kills impossible (0 in every run), not merely "open".

## 4. The proc-size gap

**The units are consistent:** sim casualties × the struck side's (L+I)/total, from the same report; per class.

**The Ambusher gap is confounded by an extrapolated cell (MAJOR).**
- The struck Marksmen use G_l(MM), extrapolated geometrically below its last measured rung: T6 0.0846, falling to T10 0.0201, which stands in for T11 / T12.
- Holding G_l(MM, T≥7) at the T6 value cuts the sim's Ambusher troops per trigger by 2.8–4.4× (`q4_glmm.py`: T12_01 4.22 / 2.77, RAW_03 3.95 / 4.21, RAW_08 4.36).
- So [11e] cannot speak to the whole-stack magnitude (A12) until G_l(MM) above T6 is measured (T8).

**Volley and Gunpowder.**
- They strike the front, and G_l(Infantry) is measured up to T10.
- Without troop skills (R3), the sim's end turn is shorter than the real clock in 6 of 8 RAW battles. Real over sim runs median about 1.3×, up to 1.9×.
- Their 2.5× and 1.8× gaps sit largely inside that error. Volley rests on 3 report sides only.

**A lab test that would measure one proc's damage:**
- Gatot-clocked, no FC: T7 Lancers attack one Gatot-led T1 Infantry plus 10 T1 Marksmen.
- Every Marksman casualty is an Ambusher kill.
- Compare kills per trigger with 1/t_unit(Lan→MM), which uses measured cells (K 488.7, G_l MM T1 = 1).
- N = 1 against N > 1 shows how the strike pools.

## 5. The bulk landing (`q5_bulk.py`)

I compared each real battle against the per-troop reference, with procs, T12, hero channels, two-stack mixed tiers and overflow, both Ambusher readings:

| scale | battles identical | runtime |
|---|---|---|
| counts ÷ 200 | 26/26 | — |
| counts ÷ 20 (about 130k deaths a battle) | 52/52 | bulk 6 s, reference 191 s |

## 6. Router path

`api.predict` fingerprints are identical, worktree against base, on 243 inputs: 216 router inputs, 14 multi-class rows and the 13 real battles.
- `lab_gate`, `backtest`, `lab_baseline.json` and the corpus have no diff.
- The real battles are report-only.

## 7. Mutations on a copy (`mutations.py`): 8 of 9 caught

- **Caught:**
  - the counter applied twice;
  - Bands of Steel against every attacker;
  - Bands of Steel as a buff of the side's own Lancers (the army engine's M2);
  - Body of Light on every class;
  - the shield offsetting 36 troops;
  - procs rolled per stack;
  - the bulk loop one cycle too far;
  - the Ambusher default switched to redirect.
- **Missed (MINOR):** switching the Incandescent default to the divisor reading.

## Conditions for committing

1. **No-Marksmen Ambusher.** Make it an explicit ASSUMED rule. Record that RAW_07 contradicts it, add a branch that lands the strike on the next class (or the front), and flag RAW_07 IMPOSSIBLE under the default.
2. **[11e].** State that the Ambusher gap is confounded by the extrapolated G_l(MM, T7+) (2.8–4.4×) and by the army-scale damage scale. Print the held-cell counterfactual, and name the lab test above.
3. **Labels and tests.**
   - Relabel the pooled T12 cut and Body of Light's extra as SUPPORTED / ADOPTED.
   - State that the Crystal Shield split is not identified by the law.
   - Pin the Incandescent default in a test.
