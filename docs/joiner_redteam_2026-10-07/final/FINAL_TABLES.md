# Final joiner re-run (2026-10-08) — generated tables (MODEL-BASED, not an engine result)

S1-S3 values = ln break-even B (robust = worst over the enemy variants, both scopes); S4 = ln(enemy Infantry killed), robust = worst over garrison shape x scope x B in {1.5, 2.0}. 'div / signed' = the two cut readings. PRIMARY = troop-proc expected values ON for both sides (owner decision 2026-10-08); no-proc = sensitivity.

## Proc-EV vs no-proc: fours and robust shapes

| set / case | proc-EV four (PRIMARY) | no-proc four | same? | proc-EV robust shape(s) | no-proc robust shape(s) |
|---|---|---|---|---|---|
| S1|dominic0.6 | Gisela, Reina, Ligeia, Nora | Gisela, Jessie, Ligeia, Gregory | NO | both: 5-1-4 (-0.205); stack: 5-2-3 (-0.172); side: 5-1-4 (-0.205) | both: 5-3-2 (-0.191); stack: 5-2-3 (-0.157); side: 5-5-0 (-0.146) |
| S2|dominic0.6 | Gisela, Hank, Ligeia, Gregory | Gisela, Ligeia, Hank, Gregory | yes | both: 5-1-4 (-0.249); stack: 6-1-3 (-0.219); side: 5-1-4 (-0.249) | both: 5-1-4 (-0.268); stack: 5-2-3 (-0.232); side: 5-1-4 (-0.268) |
| S2|dominic0.0 | Gisela, Hank, Ligeia, Gregory | Hank, Ligeia, Gisela, Gregory | yes | both: 5-1-4 (-0.274); stack: 6-1-3 (-0.274); side: 5-1-4 (-0.272) | both: 5-1-4 (-0.308); stack: 6-1-3 (-0.305); side: 5-1-4 (-0.301) |
| S3|dominic0.6 | Hank, Seo-yoon, Gisela, Nora | Hank, Gregory, Nora, Philly | NO | stack: 5-1-4 (+0.201); side: 5-0-5 (+0.282) | stack: 5-1-4 (+0.208); side: 5-0-5 (+0.274) |
| S4|dominic0.6 | Mia, Gisela, Eleonora, Ligeia | Mia, Gisela, Eleonora, Ligeia | yes | **5-1-4**; top 5-1-4 -1.625, 6-1-3 -1.638, 4-1-5 -1.675 | **6-1-3**; top 6-1-3 -1.647, 5-1-4 -1.650, 5-2-3 -1.708 |
| S4|dominic0.0 | Mia, Gisela, Eleonora, Ligeia | Mia, Gisela, Eleonora, Ligeia | yes | **5-1-4**; top 5-1-4 -1.652, 6-1-3 -1.672, 4-1-5 -1.724 | **6-1-3**; top 6-1-3 -1.695, 5-1-4 -1.711, 5-2-3 -1.791 |

# PRIMARY: troop-proc EV ON

## Owner-named heroes, single-flag robust gain (divisor / signed)

| owner-named hero | S1|dominic0.6 | S2|dominic0.6 | S2|dominic0.0 | S3|dominic0.6 | S4|dominic0.6 | S4|dominic0.0 |
|---|---|---|---|---|---|---|
| Wu Ming | +0.100 / +0.100 | +0.091 / +0.091 | +0.090 / +0.091 | +0.088 / +0.088 | +0.151 / +0.151 | +0.150 / +0.148 |
| Ahmose | +0.087 / +0.086 | +0.078 / +0.077 | +0.077 / +0.077 | +0.078 / +0.076 | +0.125 / +0.124 | +0.122 / +0.118 |
| Renee (OPEN) | +0.043 / +0.043 | +0.035 / +0.035 | +0.036 / +0.036 | +0.037 / +0.034 | +0.043 / +0.042 | +0.044 / +0.044 |
| Karol | +0.096 / +0.096 | +0.087 / +0.087 | +0.087 / +0.087 | +0.089 / +0.089 | +0.146 / +0.146 | +0.146 / +0.146 |
| Gordon (OPEN) | +0.024 / +0.024 | +0.020 / +0.020 | +0.020 / +0.020 | +0.037 / +0.034 | +0.027 / +0.027 | +0.028 / +0.028 |
| Xura, catalog (enemy DD -20) | +0.122 / +0.122 | +0.122 / +0.122 | +0.122 / +0.122 | +0.114 / +0.114 | +0.165 / +0.165 | +0.165 / +0.165 |
| Xura, wording (own DT -20) | +0.096 / +0.096 | +0.087 / +0.087 | +0.087 / +0.087 | +0.089 / +0.089 | +0.146 / +0.146 | +0.146 / +0.146 |
| Gwen, all-enemy (OPEN) | +0.134 / +0.134 | +0.122 / +0.122 | +0.122 / +0.122 | +0.149 / +0.149 | +0.163 / +0.163 | +0.163 / +0.164 |
| Gwen, negligible | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Reina, pooled with DD | +0.143 / +0.143 | +0.112 / +0.112 | +0.116 / +0.116 | +0.112 / +0.113 | +0.165 / +0.165 | +0.169 / +0.170 |
| Reina, own pool (OPEN) | +0.153 / +0.154 | +0.154 / +0.154 | +0.158 / +0.158 | +0.139 / +0.139 | +0.234 / +0.235 | +0.239 / +0.240 |
| Hector | +0.079 / +0.079 | +0.073 / +0.073 | +0.073 / +0.073 | +0.074 / +0.074 | +0.119 / +0.120 | +0.120 / +0.120 |
| Hendrik (= Ligeia row) | +0.135 / +0.163 | +0.149 / +0.142 | +0.149 / +0.142 | +0.122 / +0.204 | +0.221 / +0.213 | +0.221 / +0.213 |
| Ligeia | +0.135 / +0.163 | +0.149 / +0.142 | +0.149 / +0.142 | +0.122 / +0.204 | +0.221 / +0.213 | +0.221 / +0.213 |
| Mia | +0.125 / +0.125 | +0.126 / +0.126 | +0.130 / +0.130 | +0.108 / +0.108 | fixed | fixed |
| **chosen (primary tier)** | Gisela, Reina, Ligeia, Nora | Gisela, Hank, Ligeia, Gregory | Gisela, Hank, Ligeia, Gregory | Hank, Seo-yoon, Gisela, Nora | Mia, Gisela, Eleonora, Ligeia | Mia, Gisela, Eleonora, Ligeia |
| pick #1, single value | Gisela +0.155 / +0.278 | Gisela +0.156 / +0.278 | Gisela +0.152 / +0.264 | Hank +0.149 / +0.149 | Mia (fixed) | Mia (fixed) |
| pick #2, single value | Reina +0.143 / +0.143 | Hank +0.149 / +0.149 | Hank +0.149 / +0.149 | Seo-yoon +0.131 / +0.246 | Gisela +0.224 / +0.408 | Gisela +0.222 / +0.389 |
| pick #3, single value | Ligeia +0.135 / +0.163 | Ligeia +0.149 / +0.142 | Ligeia +0.149 / +0.142 | Gisela +0.138 / +0.204 | Eleonora +0.221 / +0.222 | Eleonora +0.221 / +0.222 |
| pick #4, single value | Nora +0.143 / +0.143 | Gregory +0.139 / +0.223 | Gregory +0.139 / +0.223 | Nora +0.128 / +0.128 | Ligeia +0.221 / +0.213 | Ligeia +0.221 / +0.213 |

## S1|dominic0.6_proc

**Primary four (robust, both scopes): Gisela, Reina, Ligeia, Nora** — robust gain divisor +0.562 / signed +0.714 (robust value -0.205; captains-only -0.768)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Gisela | Defense +30% Inf | +0.155 | +0.278 | +0.155 / +0.278 |
| Reina | normal-attack damage +30% (in the DD pile) | +0.130 | +0.131 | +0.143 / +0.143 |
| Ligeia | enemy Defense -25% | +0.135 | +0.163 | +0.135 / +0.163 |
| Nora | damage taken -15% Inf+MM; damage dealt +15% Inf+MM | +0.129 | +0.128 | +0.143 / +0.143 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Reina -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.024 / +0.023
- Nora -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.004 / +0.005
- Reina -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.004 / +0.003
- Reina -> Nora [Nora (I+M DT-15, DD+15)] (primary): -0.001 / -0.003
- Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): -0.001 / -0.030
- Nora -> Mia [Mia/Flora per-attack +50% p0.5] (primary): -0.001 / -0.003
- Nora -> Gregory [Atk+15 Def+10 Gregory/Philly] (primary): -0.003 / +0.058
- Reina -> Gregory [Atk+15 Def+10 Gregory/Philly] (primary): -0.003 / +0.056
- Reina -> Jessie [DD+25 Jessie/Jasser/Jeronimo] (primary): -0.004 / -0.004
- Reina -> Mia [Mia/Flora per-attack +50% p0.5] (primary): -0.004 / -0.008
- Nora -> Gatot [Inf Def+30 Gisela/Gatot] (primary): -0.005 / +0.034
- Ligeia -> Mia [Mia/Flora per-attack +50% p0.5] (primary): -0.006 / -0.038

- primary_stack: Gisela, Reina, Ligeia, Gregory — gain div +0.557 / signed +0.761

- primary_side: Gisela, Reina, Ligeia, Nora — gain div +0.562 / signed +0.714

- open_tier: Gisela, Reina, Nora, Ligeia — gain div +0.586 / signed +0.737

- signed_objective: Gisela, Elif, Ursar, Gregory — gain div +0.463 / signed +0.965

### Single flags (singles_S1_dominic0.6_proc.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 5-1-4 | gar 5-1-4|side own 5-1-4 | gar 4-0-6|stack own 5-1-4 | gar 4-0-6|side own 5-1-4 | gar 5-2-3|stack own 5-1-4 | gar 5-2-3|side own 5-1-4 |
|---|---|---|---|---|---|---|---|---|---|
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.155** | +0.278 | +0.152 | +0.148 | +0.161 | +0.155 | +0.145 | +0.135 |
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.153** | +0.154 | +0.152 | +0.154 | +0.152 | +0.153 | +0.152 | +0.154 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.143** | +0.143 | +0.143 | +0.144 | +0.143 | +0.143 | +0.144 | +0.145 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.143** | +0.143 | +0.133 | +0.141 | +0.134 | +0.143 | +0.132 | +0.141 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.139** | +0.224 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.139** | +0.139 | +0.141 | +0.140 | +0.140 | +0.139 | +0.141 | +0.140 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.135** | +0.163 | +0.135 | +0.135 | +0.135 | +0.135 | +0.135 | +0.135 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.134** | +0.134 | +0.134 | +0.134 | +0.134 | +0.134 | +0.134 | +0.134 |
| Mia/Flora per-attack +50% p0.5 (Mia) | primary | **+0.125** | +0.125 | +0.118 | +0.122 | +0.121 | +0.125 | +0.116 | +0.120 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.122** | +0.162 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.122** | +0.116 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Leth+25 Hank/Hervor/Blanchette (Hank) | primary | **+0.119** | +0.119 | +0.119 | +0.119 | +0.119 | +0.119 | +0.119 | +0.119 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.115** | +0.173 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.113** | +0.113 | +0.115 | +0.114 | +0.115 | +0.113 | +0.115 | +0.114 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.113** | +0.113 | +0.115 | +0.114 | +0.115 | +0.113 | +0.115 | +0.114 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.111** | +0.111 | +0.112 | +0.111 | +0.112 | +0.111 | +0.113 | +0.112 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.100** | +0.100 | +0.098 | +0.095 | +0.104 | +0.100 | +0.095 | +0.088 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.099** | +0.099 | +0.095 | +0.096 | +0.097 | +0.099 | +0.093 | +0.095 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.097** | +0.230 | +0.097 | +0.097 | +0.097 | +0.097 | +0.097 | +0.097 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.097** | +0.097 | +0.097 | +0.097 | +0.097 | +0.097 | +0.097 | +0.097 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.096** | +0.096 | +0.096 | +0.097 | +0.095 | +0.096 | +0.097 | +0.098 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.087** | +0.086 | +0.085 | +0.085 | +0.087 | +0.087 | +0.084 | +0.083 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.079** | +0.079 | +0.079 | +0.079 | +0.078 | +0.079 | +0.079 | +0.080 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.079** | +0.178 | +0.079 | +0.079 | +0.079 | +0.079 | +0.079 | +0.079 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.079** | +0.178 | +0.079 | +0.079 | +0.079 | +0.079 | +0.079 | +0.079 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.043** | +0.043 | +0.079 | +0.046 | +0.075 | +0.043 | +0.080 | +0.051 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.033** | +0.035 | +0.040 | +0.035 | +0.038 | +0.033 | +0.040 | +0.037 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.030** | +0.030 | +0.049 | +0.038 | +0.040 | +0.030 | +0.055 | +0.048 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.024** | +0.024 | +0.045 | +0.026 | +0.042 | +0.024 | +0.045 | +0.029 |

## S2|dominic0.6_proc

**Primary four (robust, both scopes): Gisela, Hank, Ligeia, Gregory** — robust gain divisor +0.580 / signed +0.755 (robust value -0.249; captains-only -0.829)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Gisela | Defense +30% Inf | +0.143 | +0.241 | +0.156 / +0.278 |
| Hank | Lethality +25% all | +0.149 | +0.149 | +0.149 / +0.149 |
| Ligeia | enemy Defense -25% | +0.149 | +0.142 | +0.149 / +0.142 |
| Gregory | Attack +15% all; Defense +10% all | +0.126 | +0.186 | +0.139 / +0.223 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Gregory -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.027 / -0.033
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.010 / -0.087
- Hank -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.005 / +0.005
- Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.005 / +0.011
- Gregory -> Mia [Mia/Flora per-attack +50% p0.5] (primary): -0.000 / -0.063
- Gregory -> Gatot [Inf Def+30 Gisela/Gatot] (primary): -0.004 / -0.021
- Gregory -> Eleonora [HP+25 Eleonora/Patrick/Seigel] (primary): -0.005 / -0.065
- Gregory -> Cara [en-Leth-20 Cara/Lloyd/Fred] (primary): -0.005 / -0.070
- Gregory -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] (primary): -0.005 / -0.005
- Gregory -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] (primary): -0.005 / -0.065
- Gregory -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): -0.005 / -0.065
- Gregory -> Hervor [Leth+25 Hank/Hervor/Blanchette] (primary): -0.005 / -0.065

- primary_stack: Gisela, Hank, Ligeia, Gregory — gain div +0.577 / signed +0.745

- primary_side: Gisela, Hank, Ligeia, Gregory — gain div +0.580 / signed +0.755

- open_tier: Gisela, Reina, Ligeia, Hank — gain div +0.607 / signed +0.723

- signed_objective: Elif, Gisela, Elif, Ursar — gain div +0.451 / signed +0.949

### Single flags (singles_S2_dominic0.6_proc.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 5-1-4 | gar 5-1-4|side own 5-1-4 | gar 4-0-6|stack own 5-1-4 | gar 4-0-6|side own 5-1-4 | gar 5-2-3|stack own 5-1-4 | gar 5-2-3|side own 5-1-4 |
|---|---|---|---|---|---|---|---|---|---|
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.156** | +0.278 | +0.152 | +0.149 | +0.162 | +0.156 | +0.147 | +0.137 |
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.154** | +0.154 | +0.151 | +0.154 | +0.151 | +0.154 | +0.152 | +0.154 |
| Leth+25 Hank/Hervor/Blanchette (Hank) | primary | **+0.149** | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.149** | +0.142 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.139** | +0.223 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 |
| Mia/Flora per-attack +50% p0.5 (Mia) | primary | **+0.126** | +0.126 | +0.120 | +0.124 | +0.122 | +0.126 | +0.118 | +0.122 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.122** | +0.162 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.122** | +0.116 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.121** | +0.121 | +0.115 | +0.120 | +0.115 | +0.121 | +0.114 | +0.120 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.115** | +0.173 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.114** | +0.171 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.112** | +0.112 | +0.113 | +0.113 | +0.112 | +0.112 | +0.114 | +0.114 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.109** | +0.109 | +0.112 | +0.110 | +0.111 | +0.109 | +0.112 | +0.110 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.100** | +0.100 | +0.097 | +0.098 | +0.098 | +0.100 | +0.095 | +0.097 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.093** | +0.133 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.093** | +0.133 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.091** | +0.091 | +0.090 | +0.087 | +0.094 | +0.091 | +0.086 | +0.081 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.089** | +0.089 | +0.091 | +0.089 | +0.090 | +0.089 | +0.091 | +0.089 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.089** | +0.089 | +0.091 | +0.089 | +0.090 | +0.089 | +0.091 | +0.089 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.087** | +0.087 | +0.087 | +0.088 | +0.086 | +0.087 | +0.087 | +0.089 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.087** | +0.087 | +0.089 | +0.087 | +0.088 | +0.087 | +0.089 | +0.087 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.078** | +0.077 | +0.075 | +0.076 | +0.077 | +0.078 | +0.074 | +0.073 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.073** | +0.073 | +0.073 | +0.073 | +0.072 | +0.073 | +0.073 | +0.074 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.035** | +0.035 | +0.066 | +0.037 | +0.062 | +0.035 | +0.067 | +0.041 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.034** | +0.035 | +0.040 | +0.035 | +0.038 | +0.034 | +0.041 | +0.038 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.024** | +0.024 | +0.037 | +0.030 | +0.030 | +0.024 | +0.042 | +0.037 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.020** | +0.020 | +0.038 | +0.022 | +0.035 | +0.020 | +0.038 | +0.024 |

## S2|dominic0.0_proc

**Primary four (robust, both scopes): Gisela, Hank, Ligeia, Gregory** — robust gain divisor +0.577 / signed +0.744 (robust value -0.274; captains-only -0.851)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Gisela | Defense +30% Inf | +0.141 | +0.229 | +0.152 / +0.264 |
| Hank | Lethality +25% all | +0.149 | +0.149 | +0.149 / +0.149 |
| Ligeia | enemy Defense -25% | +0.149 | +0.142 | +0.149 / +0.142 |
| Gregory | Attack +15% all; Defense +10% all | +0.127 | +0.189 | +0.139 / +0.223 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Gregory -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.034 / -0.027
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.017 / -0.072
- Hank -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.011 / +0.012
- Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.011 / +0.019
- Gregory -> Mia [Mia/Flora per-attack +50% p0.5] (primary): -0.002 / -0.063
- Gregory -> Hervor [Leth+25 Hank/Hervor/Blanchette] (primary): -0.006 / -0.067
- Gregory -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] (primary): -0.006 / -0.027
- Gregory -> Eleonora [HP+25 Eleonora/Patrick/Seigel] (primary): -0.006 / -0.067
- Gregory -> Cara [en-Leth-20 Cara/Lloyd/Fred] (primary): -0.006 / -0.073
- Gregory -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] (primary): -0.006 / -0.007
- Gregory -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] (primary): -0.006 / -0.067
- Gregory -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): -0.006 / -0.067

- primary_stack: Hank, Ligeia, Gisela, Gregory — gain div +0.573 / signed +0.740

- primary_side: Gisela, Hank, Ligeia, Mia — gain div +0.582 / signed +0.694

- open_tier: Reina, Gisela, Ligeia, Hank — gain div +0.611 / signed +0.717

- signed_objective: Elif, Gisela, Elif, Ursar — gain div +0.449 / signed +0.934

### Single flags (singles_S2_dominic0.0_proc.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 5-1-4 | gar 5-1-4|side own 5-1-4 | gar 4-0-6|stack own 5-1-4 | gar 4-0-6|side own 5-1-4 | gar 5-2-3|stack own 5-1-4 | gar 5-2-3|side own 5-1-4 |
|---|---|---|---|---|---|---|---|---|---|
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.158** | +0.158 | +0.160 | +0.159 | +0.160 | +0.158 | +0.161 | +0.159 |
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.152** | +0.264 | +0.151 | +0.148 | +0.161 | +0.155 | +0.145 | +0.135 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.149** | +0.142 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| Leth+25 Hank/Hervor/Blanchette (Hank) | primary | **+0.149** | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.139** | +0.223 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 |
| Mia/Flora per-attack +50% p0.5 (Mia) | primary | **+0.130** | +0.130 | +0.127 | +0.128 | +0.129 | +0.130 | +0.126 | +0.127 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.122** | +0.122 | +0.118 | +0.122 | +0.118 | +0.123 | +0.117 | +0.122 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.122** | +0.162 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.122** | +0.116 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.116** | +0.116 | +0.120 | +0.117 | +0.119 | +0.116 | +0.121 | +0.118 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.115** | +0.173 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.114** | +0.171 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.108** | +0.108 | +0.111 | +0.109 | +0.110 | +0.108 | +0.111 | +0.110 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.103** | +0.103 | +0.103 | +0.101 | +0.104 | +0.103 | +0.102 | +0.101 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.092** | +0.133 | +0.093 | +0.093 | +0.093 | +0.092 | +0.093 | +0.093 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.092** | +0.133 | +0.093 | +0.093 | +0.093 | +0.092 | +0.093 | +0.093 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.090** | +0.091 | +0.089 | +0.086 | +0.094 | +0.090 | +0.085 | +0.080 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.088** | +0.088 | +0.090 | +0.088 | +0.090 | +0.088 | +0.090 | +0.089 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.088** | +0.088 | +0.090 | +0.088 | +0.090 | +0.088 | +0.090 | +0.089 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.087** | +0.087 | +0.087 | +0.088 | +0.086 | +0.087 | +0.088 | +0.089 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.086** | +0.086 | +0.088 | +0.086 | +0.088 | +0.086 | +0.088 | +0.087 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.077** | +0.077 | +0.074 | +0.075 | +0.076 | +0.077 | +0.073 | +0.072 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.073** | +0.073 | +0.073 | +0.073 | +0.072 | +0.073 | +0.073 | +0.074 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.036** | +0.036 | +0.070 | +0.038 | +0.066 | +0.036 | +0.072 | +0.043 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.034** | +0.036 | +0.043 | +0.036 | +0.041 | +0.034 | +0.044 | +0.039 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.021** | +0.021 | +0.033 | +0.027 | +0.025 | +0.021 | +0.038 | +0.035 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.020** | +0.020 | +0.040 | +0.023 | +0.037 | +0.020 | +0.041 | +0.025 |

## S3|dominic0.6_proc

**Primary four (robust, both scopes): Hank, Seo-yoon, Gisela, Nora** — robust gain divisor +0.546 / signed +0.727 (robust value +0.201; captains-only -0.345)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Hank | Lethality +25% all | +0.149 | +0.149 | +0.149 / +0.149 |
| Seo-yoon | Attack +25% all | +0.131 | +0.246 | +0.131 / +0.246 |
| Gisela | Defense +30% Inf | +0.138 | +0.204 | +0.138 / +0.204 |
| Nora | damage taken -15% Inf+MM; damage dealt +15% Inf+MM | +0.128 | +0.128 | +0.128 / +0.128 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Nora -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.021 / +0.021
- Seo-yoon -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.018 / -0.097
- Nora -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.011 / +0.011
- Gisela -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.010 / -0.056
- Seo-yoon -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.007 / -0.107
- Hank -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.000 / +0.000
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): -0.000 / -0.066
- Seo-yoon -> Gregory [Atk+15 Def+10 Gregory/Philly] (primary): -0.002 / -0.021
- Nora -> Jessie [DD+25 Jessie/Jasser/Jeronimo] (primary): -0.006 / -0.007
- Nora -> Hervor [Leth+25 Hank/Hervor/Blanchette] (primary): -0.006 / -0.007
- Nora -> Eleonora [HP+25 Eleonora/Patrick/Seigel] (primary): -0.006 / -0.007
- Nora -> Cara [en-Leth-20 Cara/Lloyd/Fred] (primary): -0.006 / -0.015

- primary_stack: Hank, Seo-yoon, Gisela, Nora — gain div +0.546 / signed +0.727

- primary_side: Hank, Nora, Gregory, Nora — gain div +0.568 / signed +0.677

- open_tier: Hank, Gwen, Gregory, Reina — gain div +0.576 / signed +0.684

- signed_objective: Gregory, Philly, Ligeia, Hendrik — gain div +0.490 / signed +0.952

### Single flags (singles_S3_dominic0.6_proc.csv)

| flag (hero) | tier | robust div | robust signed | S1r 5-1-4|stack own 5-1-4 | S1r 5-1-4|side own 4-0-6 | S1r 4-3-3|stack own 5-1-4 | S1r 4-3-3|side own 4-0-6 | S2r 5-1-4|stack own 5-1-4 | S2r 5-1-4|side own 4-0-6 | S2r 5-2-3|stack own 5-1-4 | S2r 5-2-3|side own 4-0-6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Leth+25 Hank/Hervor/Blanchette (Hank) | primary | **+0.149** | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.149** | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.140** | +0.247 | +0.140 | +0.140 | +0.140 | +0.140 | +0.140 | +0.140 | +0.140 | +0.140 |
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.139** | +0.139 | +0.139 | +0.126 | +0.139 | +0.126 | +0.139 | +0.126 | +0.139 | +0.126 |
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.138** | +0.204 | +0.138 | +0.135 | +0.129 | +0.125 | +0.140 | +0.136 | +0.136 | +0.132 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.131** | +0.246 | +0.131 | +0.131 | +0.131 | +0.131 | +0.131 | +0.131 | +0.131 | +0.131 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.128** | +0.128 | +0.128 | +0.147 | +0.129 | +0.149 | +0.128 | +0.147 | +0.127 | +0.148 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.122** | +0.122 | +0.122 | +0.126 | +0.122 | +0.126 | +0.122 | +0.126 | +0.122 | +0.126 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.121 | +0.122 | +0.122 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.122** | +0.114 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.121 | +0.122 | +0.122 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.122** | +0.204 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.121 | +0.122 | +0.122 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.121 | +0.122 | +0.122 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.114** | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.114** | +0.155 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.112** | +0.113 | +0.112 | +0.106 | +0.113 | +0.106 | +0.112 | +0.106 | +0.113 | +0.106 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.109** | +0.140 | +0.109 | +0.109 | +0.109 | +0.109 | +0.109 | +0.109 | +0.109 | +0.109 |
| Mia/Flora per-attack +50% p0.5 (Mia) | primary | **+0.108** | +0.108 | +0.108 | +0.106 | +0.109 | +0.106 | +0.108 | +0.106 | +0.107 | +0.106 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.099** | +0.099 | +0.099 | +0.103 | +0.099 | +0.103 | +0.099 | +0.103 | +0.099 | +0.103 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.099** | +0.099 | +0.099 | +0.103 | +0.099 | +0.103 | +0.099 | +0.103 | +0.099 | +0.103 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.097** | +0.097 | +0.097 | +0.101 | +0.097 | +0.100 | +0.097 | +0.100 | +0.097 | +0.100 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.093** | +0.121 | +0.093 | +0.092 | +0.093 | +0.092 | +0.093 | +0.093 | +0.093 | +0.093 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.093** | +0.121 | +0.093 | +0.092 | +0.093 | +0.092 | +0.093 | +0.093 | +0.093 | +0.093 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.089** | +0.089 | +0.089 | +0.090 | +0.091 | +0.092 | +0.088 | +0.090 | +0.089 | +0.091 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.088** | +0.088 | +0.088 | +0.086 | +0.083 | +0.080 | +0.090 | +0.087 | +0.087 | +0.084 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.087** | +0.088 | +0.087 | +0.082 | +0.089 | +0.082 | +0.087 | +0.082 | +0.087 | +0.082 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.078** | +0.076 | +0.078 | +0.081 | +0.076 | +0.080 | +0.078 | +0.082 | +0.077 | +0.081 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.074** | +0.074 | +0.074 | +0.074 | +0.075 | +0.076 | +0.073 | +0.074 | +0.074 | +0.075 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.038** | +0.043 | +0.038 | +0.020 | +0.040 | +0.022 | +0.038 | +0.020 | +0.039 | +0.021 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.037** | +0.034 | +0.080 | +0.000 | +0.086 | +0.000 | +0.078 | +0.000 | +0.080 | +0.000 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.037** | +0.034 | +0.044 | +0.000 | +0.047 | +0.000 | +0.045 | +0.000 | +0.046 | +0.000 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.033** | +0.032 | +0.033 | +0.022 | +0.039 | +0.027 | +0.031 | +0.022 | +0.035 | +0.023 |

## S4|dominic0.6_proc

Softener shape: **5-1-4** (history ['5-1-4']); captains+Mia sweep top: 5-1-4 -2.290, 6-1-3 -2.314, 4-1-5 -2.344, 5-2-3 -2.380, 4-2-4 -2.388

- final (Mia, Gisela, Eleonora, Ligeia) B=1.5: enemy Inf killed min/max 0.2258/0.2839 (captains+Mia 0.1165/0.1495); total killed min 0.2400; model time min/max 10.93/20.03 (captains+Mia 6.95/12.96)
- final (Mia, Gisela, Eleonora, Ligeia) B=2.0: enemy Inf killed min/max 0.1970/0.2476 (captains+Mia 0.1013/0.1299); total killed min 0.2094; model time min/max 9.40/17.45 (captains+Mia 6.00/11.26)
- only_def (Mia, Gisela, Eleonora, Elif) B=1.5: enemy Inf killed min/max 0.2253/0.2830 (captains+Mia 0.1165/0.1495); total killed min 0.2395; model time min/max 13.62/24.94 (captains+Mia 6.95/12.96)
- only_def (Mia, Gisela, Eleonora, Elif) B=2.0: enemy Inf killed min/max 0.1966/0.2468 (captains+Mia 0.1013/0.1299); total killed min 0.2090; model time min/max 11.72/21.74 (captains+Mia 6.00/11.26)
- only_off (Mia, Ligeia, Hervor, Seo-yoon) B=1.5: enemy Inf killed min/max 0.2079/0.2670 (captains+Mia 0.1165/0.1495); total killed min 0.2206; model time min/max 7.01/12.86 (captains+Mia 6.95/12.96)
- only_off (Mia, Ligeia, Hervor, Seo-yoon) B=2.0: enemy Inf killed min/max 0.1813/0.2327 (captains+Mia 0.1013/0.1299); total killed min 0.1924; model time min/max 6.03/11.21 (captains+Mia 6.00/11.26)

**Primary four (robust, both scopes): Mia, Gisela, Eleonora, Ligeia** — robust gain divisor +0.665 / signed +0.840 (robust value -1.625; captains-only -2.290)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Mia | 50% per attack: struck target +50% damage taken | fixed | fixed | +0.161 / +0.162 |
| Gisela | Defense +30% Inf | +0.223 | +0.406 | +0.224 / +0.408 |
| Eleonora | Health +25% all | +0.220 | +0.221 | +0.221 / +0.222 |
| Ligeia | enemy Defense -25% | +0.220 | +0.211 | +0.221 / +0.213 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.012 / +0.012
- Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.012 / +0.022
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.009 / -0.173
- Eleonora -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.002 / -0.031
- Ligeia -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.002 / -0.022
- Gisela -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.005 / -0.217
- Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] (primary): -0.017 / -0.076

- primary_stack: Mia, Eleonora, Ligeia, Elif — gain div +0.672 / signed +0.633

- primary_side: Mia, Gisela, Eleonora, Ligeia — gain div +0.665 / signed +0.840

- open_tier: Mia, Reina, Gisela, Eleonora — gain div +0.678 / signed +0.862

- signed_objective: Mia, Gisela, Gregory, Gatot — gain div +0.582 / signed +0.938

- only_def: Mia, Gisela, Eleonora, Elif — gain div +0.663 / signed +0.819

- only_off: Mia, Ligeia, Hervor, Seo-yoon — gain div +0.582 / signed +0.632

### Single flags (singles_S4_dominic0.6_proc.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 5-1-4|B1.5 | gar 5-1-4|side own 5-1-4|B1.5 | gar 4-0-6|stack own 5-1-4|B1.5 | gar 4-0-6|side own 5-1-4|B1.5 | gar 5-2-3|stack own 5-1-4|B1.5 | gar 5-2-3|side own 5-1-4|B1.5 | gar 5-1-4|stack own 5-1-4|B2.0 | gar 5-1-4|side own 5-1-4|B2.0 | gar 4-0-6|stack own 5-1-4|B2.0 | gar 4-0-6|side own 5-1-4|B2.0 | gar 5-2-3|stack own 5-1-4|B2.0 | gar 5-2-3|side own 5-1-4|B2.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.234** | +0.235 | +0.235 | +0.233 | +0.235 | +0.233 | +0.235 | +0.233 | +0.233 | +0.234 | +0.234 | +0.234 | +0.234 | +0.234 |
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.224** | +0.408 | +0.227 | +0.215 | +0.239 | +0.223 | +0.221 | +0.202 | +0.226 | +0.216 | +0.238 | +0.224 | +0.220 | +0.203 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.221** | +0.222 | +0.225 | +0.221 | +0.225 | +0.220 | +0.226 | +0.221 | +0.224 | +0.221 | +0.225 | +0.221 | +0.224 | +0.222 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.221** | +0.213 | +0.225 | +0.221 | +0.225 | +0.220 | +0.226 | +0.221 | +0.224 | +0.221 | +0.225 | +0.221 | +0.224 | +0.222 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.219** | +0.190 | +0.222 | +0.217 | +0.222 | +0.218 | +0.223 | +0.217 | +0.221 | +0.218 | +0.222 | +0.219 | +0.222 | +0.218 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.207** | +0.331 | +0.211 | +0.206 | +0.211 | +0.206 | +0.211 | +0.206 | +0.210 | +0.207 | +0.210 | +0.207 | +0.210 | +0.207 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.192** | +0.193 | +0.189 | +0.192 | +0.189 | +0.192 | +0.189 | +0.191 | +0.188 | +0.192 | +0.189 | +0.192 | +0.188 | +0.192 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.189** | +0.276 | +0.192 | +0.189 | +0.193 | +0.189 | +0.193 | +0.189 | +0.192 | +0.189 | +0.192 | +0.189 | +0.192 | +0.189 |
| Leth+25 Hank/Hervor/Blanchette (Hervor) | primary | **+0.180** | +0.181 | +0.184 | +0.180 | +0.184 | +0.180 | +0.185 | +0.181 | +0.183 | +0.181 | +0.183 | +0.180 | +0.184 | +0.181 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.180** | +0.239 | +0.184 | +0.180 | +0.184 | +0.180 | +0.185 | +0.181 | +0.183 | +0.181 | +0.183 | +0.180 | +0.184 | +0.181 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.180** | +0.173 | +0.184 | +0.180 | +0.184 | +0.180 | +0.185 | +0.181 | +0.183 | +0.181 | +0.183 | +0.180 | +0.184 | +0.181 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.179** | +0.150 | +0.182 | +0.178 | +0.181 | +0.178 | +0.182 | +0.178 | +0.181 | +0.178 | +0.181 | +0.179 | +0.181 | +0.178 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.179** | +0.150 | +0.182 | +0.178 | +0.181 | +0.178 | +0.182 | +0.178 | +0.181 | +0.178 | +0.181 | +0.179 | +0.181 | +0.178 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.165** | +0.165 | +0.172 | +0.167 | +0.168 | +0.164 | +0.174 | +0.170 | +0.171 | +0.168 | +0.168 | +0.165 | +0.173 | +0.171 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.165** | +0.165 | +0.168 | +0.165 | +0.168 | +0.165 | +0.168 | +0.165 | +0.167 | +0.165 | +0.167 | +0.165 | +0.167 | +0.166 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.163** | +0.163 | +0.166 | +0.163 | +0.166 | +0.162 | +0.166 | +0.163 | +0.165 | +0.163 | +0.165 | +0.163 | +0.166 | +0.163 |
| Mia/Flora per-attack +50% p0.5 (Flora) | primary | **+0.161** | +0.162 | +0.161 | +0.160 | +0.161 | +0.161 | +0.161 | +0.160 | +0.161 | +0.161 | +0.161 | +0.161 | +0.161 | +0.161 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.156** | +0.157 | +0.162 | +0.156 | +0.162 | +0.156 | +0.162 | +0.157 | +0.161 | +0.157 | +0.161 | +0.156 | +0.162 | +0.157 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.151** | +0.151 | +0.153 | +0.145 | +0.161 | +0.150 | +0.150 | +0.137 | +0.153 | +0.145 | +0.160 | +0.151 | +0.149 | +0.137 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.147** | +0.147 | +0.150 | +0.147 | +0.150 | +0.147 | +0.150 | +0.147 | +0.149 | +0.147 | +0.150 | +0.147 | +0.149 | +0.147 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.146** | +0.146 | +0.148 | +0.146 | +0.148 | +0.145 | +0.149 | +0.146 | +0.147 | +0.146 | +0.148 | +0.146 | +0.148 | +0.147 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.128** | +0.128 | +0.130 | +0.127 | +0.130 | +0.127 | +0.131 | +0.127 | +0.129 | +0.128 | +0.130 | +0.128 | +0.130 | +0.128 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.127** | +0.127 | +0.131 | +0.127 | +0.131 | +0.126 | +0.132 | +0.127 | +0.131 | +0.127 | +0.131 | +0.127 | +0.131 | +0.128 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.127** | +0.127 | +0.131 | +0.127 | +0.131 | +0.126 | +0.132 | +0.127 | +0.131 | +0.127 | +0.131 | +0.127 | +0.131 | +0.128 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.125** | +0.124 | +0.123 | +0.121 | +0.126 | +0.124 | +0.121 | +0.117 | +0.122 | +0.122 | +0.127 | +0.125 | +0.120 | +0.117 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.124** | +0.125 | +0.129 | +0.124 | +0.128 | +0.124 | +0.129 | +0.124 | +0.128 | +0.125 | +0.128 | +0.124 | +0.128 | +0.125 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.119** | +0.120 | +0.121 | +0.119 | +0.121 | +0.119 | +0.122 | +0.120 | +0.121 | +0.120 | +0.121 | +0.119 | +0.121 | +0.120 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.055** | +0.057 | +0.070 | +0.059 | +0.065 | +0.055 | +0.073 | +0.063 | +0.070 | +0.059 | +0.066 | +0.055 | +0.072 | +0.064 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.043** | +0.042 | +0.084 | +0.046 | +0.079 | +0.043 | +0.087 | +0.050 | +0.084 | +0.046 | +0.079 | +0.043 | +0.087 | +0.050 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.032** | +0.032 | +0.047 | +0.038 | +0.040 | +0.033 | +0.051 | +0.045 | +0.047 | +0.037 | +0.040 | +0.032 | +0.050 | +0.045 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.027** | +0.027 | +0.050 | +0.031 | +0.047 | +0.027 | +0.052 | +0.034 | +0.050 | +0.031 | +0.047 | +0.027 | +0.052 | +0.034 |

## S4|dominic0.0_proc

Softener shape: **5-1-4** (history ['5-1-4']); captains+Mia sweep top: 5-1-4 -2.317, 6-1-3 -2.348, 4-1-5 -2.391, 4-2-4 -2.435, 5-2-3 -2.441

- final (Mia, Gisela, Eleonora, Ligeia) B=1.5: enemy Inf killed min/max 0.2198/0.2747 (captains+Mia 0.1135/0.1449); total killed min 0.2340; model time min/max 10.92/20.05 (captains+Mia 6.95/12.96)
- final (Mia, Gisela, Eleonora, Ligeia) B=2.0: enemy Inf killed min/max 0.1917/0.2395 (captains+Mia 0.0986/0.1259); total killed min 0.2041; model time min/max 9.40/17.46 (captains+Mia 6.00/11.26)
- only_def (Mia, Gisela, Eleonora, Elif) B=1.5: enemy Inf killed min/max 0.2194/0.2738 (captains+Mia 0.1135/0.1449); total killed min 0.2336; model time min/max 13.61/24.97 (captains+Mia 6.95/12.96)
- only_def (Mia, Gisela, Eleonora, Elif) B=2.0: enemy Inf killed min/max 0.1913/0.2387 (captains+Mia 0.0986/0.1259); total killed min 0.2037; model time min/max 11.71/21.75 (captains+Mia 6.00/11.26)
- only_off (Mia, Ligeia, Hendrik, Hervor) B=1.5: enemy Inf killed min/max 0.2025/0.2589 (captains+Mia 0.1135/0.1449); total killed min 0.2152; model time min/max 7.00/12.87 (captains+Mia 6.95/12.96)
- only_off (Mia, Ligeia, Hendrik, Hervor) B=2.0: enemy Inf killed min/max 0.1766/0.2256 (captains+Mia 0.0986/0.1259); total killed min 0.1876; model time min/max 6.03/11.21 (captains+Mia 6.00/11.26)

**Primary four (robust, both scopes): Mia, Gisela, Eleonora, Ligeia** — robust gain divisor +0.665 / signed +0.829 (robust value -1.652; captains-only -2.317)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Mia | 50% per attack: struck target +50% damage taken | fixed | fixed | +0.165 / +0.166 |
| Gisela | Defense +30% Inf | +0.222 | +0.395 | +0.222 / +0.389 |
| Eleonora | Health +25% all | +0.220 | +0.225 | +0.221 / +0.222 |
| Ligeia | enemy Defense -25% | +0.220 | +0.215 | +0.221 / +0.213 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.018 / +0.021
- Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.018 / +0.031
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.016 / -0.156
- Eleonora -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.002 / -0.031
- Ligeia -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.002 / -0.022
- Gisela -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.004 / -0.205
- Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] (primary): -0.016 / -0.065

- primary_stack: Mia, Eleonora, Ligeia, Elif — gain div +0.672 / signed +0.633

- primary_side: Mia, Gisela, Eleonora, Ligeia — gain div +0.665 / signed +0.839

- open_tier: Mia, Reina, Gisela, Eleonora — gain div +0.683 / signed +0.860

- signed_objective: Mia, Gisela, Gregory, Philly — gain div +0.583 / signed +0.917

- only_def: Mia, Gisela, Eleonora, Elif — gain div +0.663 / signed +0.807

- only_off: Mia, Ligeia, Hendrik, Hervor — gain div +0.582 / signed +0.663

### Single flags (singles_S4_dominic0.0_proc.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 5-1-4|B1.5 | gar 5-1-4|side own 5-1-4|B1.5 | gar 4-0-6|stack own 5-1-4|B1.5 | gar 4-0-6|side own 5-1-4|B1.5 | gar 5-2-3|stack own 5-1-4|B1.5 | gar 5-2-3|side own 5-1-4|B1.5 | gar 5-1-4|stack own 5-1-4|B2.0 | gar 5-1-4|side own 5-1-4|B2.0 | gar 4-0-6|stack own 5-1-4|B2.0 | gar 4-0-6|side own 5-1-4|B2.0 | gar 5-2-3|stack own 5-1-4|B2.0 | gar 5-2-3|side own 5-1-4|B2.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.239** | +0.240 | +0.246 | +0.239 | +0.246 | +0.239 | +0.246 | +0.240 | +0.245 | +0.240 | +0.245 | +0.239 | +0.245 | +0.241 |
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.222** | +0.389 | +0.226 | +0.214 | +0.238 | +0.222 | +0.219 | +0.200 | +0.225 | +0.215 | +0.237 | +0.223 | +0.218 | +0.201 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.221** | +0.222 | +0.225 | +0.220 | +0.226 | +0.221 | +0.225 | +0.221 | +0.224 | +0.221 | +0.224 | +0.221 | +0.224 | +0.222 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.221** | +0.213 | +0.225 | +0.220 | +0.226 | +0.221 | +0.225 | +0.221 | +0.224 | +0.221 | +0.224 | +0.221 | +0.224 | +0.222 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.219** | +0.191 | +0.222 | +0.217 | +0.223 | +0.218 | +0.223 | +0.218 | +0.222 | +0.218 | +0.222 | +0.219 | +0.222 | +0.218 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.207** | +0.331 | +0.211 | +0.206 | +0.211 | +0.206 | +0.211 | +0.207 | +0.210 | +0.207 | +0.210 | +0.207 | +0.210 | +0.208 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.195** | +0.193 | +0.193 | +0.194 | +0.194 | +0.194 | +0.193 | +0.194 | +0.193 | +0.195 | +0.193 | +0.195 | +0.192 | +0.195 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.189** | +0.276 | +0.193 | +0.188 | +0.193 | +0.189 | +0.193 | +0.189 | +0.192 | +0.189 | +0.192 | +0.189 | +0.192 | +0.190 |
| Leth+25 Hank/Hervor/Blanchette (Hervor) | primary | **+0.181** | +0.181 | +0.184 | +0.180 | +0.184 | +0.180 | +0.184 | +0.181 | +0.184 | +0.181 | +0.183 | +0.181 | +0.183 | +0.181 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.181** | +0.239 | +0.184 | +0.180 | +0.184 | +0.180 | +0.184 | +0.181 | +0.184 | +0.181 | +0.183 | +0.181 | +0.183 | +0.181 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.181** | +0.174 | +0.184 | +0.180 | +0.184 | +0.180 | +0.184 | +0.181 | +0.184 | +0.181 | +0.183 | +0.181 | +0.183 | +0.181 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.179** | +0.150 | +0.182 | +0.177 | +0.182 | +0.178 | +0.182 | +0.178 | +0.181 | +0.178 | +0.181 | +0.179 | +0.181 | +0.178 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.179** | +0.150 | +0.182 | +0.177 | +0.182 | +0.178 | +0.182 | +0.178 | +0.181 | +0.178 | +0.181 | +0.179 | +0.181 | +0.178 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.169** | +0.170 | +0.177 | +0.169 | +0.176 | +0.168 | +0.177 | +0.170 | +0.176 | +0.170 | +0.175 | +0.169 | +0.176 | +0.170 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.165** | +0.165 | +0.172 | +0.167 | +0.168 | +0.164 | +0.174 | +0.171 | +0.172 | +0.168 | +0.167 | +0.165 | +0.173 | +0.171 |
| Mia/Flora per-attack +50% p0.5 (Flora) | primary | **+0.165** | +0.166 | +0.170 | +0.164 | +0.170 | +0.165 | +0.170 | +0.165 | +0.169 | +0.166 | +0.169 | +0.165 | +0.169 | +0.166 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.163** | +0.164 | +0.166 | +0.162 | +0.166 | +0.162 | +0.166 | +0.163 | +0.165 | +0.164 | +0.165 | +0.163 | +0.165 | +0.164 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.156** | +0.156 | +0.161 | +0.156 | +0.160 | +0.155 | +0.161 | +0.156 | +0.160 | +0.156 | +0.160 | +0.156 | +0.160 | +0.157 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.150** | +0.148 | +0.152 | +0.144 | +0.160 | +0.150 | +0.148 | +0.135 | +0.152 | +0.145 | +0.160 | +0.150 | +0.147 | +0.136 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.147** | +0.148 | +0.150 | +0.147 | +0.150 | +0.147 | +0.150 | +0.147 | +0.149 | +0.148 | +0.150 | +0.147 | +0.149 | +0.148 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.146** | +0.146 | +0.149 | +0.146 | +0.148 | +0.145 | +0.148 | +0.147 | +0.148 | +0.147 | +0.148 | +0.146 | +0.148 | +0.147 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.131** | +0.132 | +0.137 | +0.131 | +0.136 | +0.130 | +0.137 | +0.132 | +0.137 | +0.131 | +0.136 | +0.131 | +0.137 | +0.132 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.127** | +0.127 | +0.131 | +0.126 | +0.130 | +0.126 | +0.131 | +0.127 | +0.130 | +0.127 | +0.130 | +0.127 | +0.130 | +0.127 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.127** | +0.127 | +0.131 | +0.126 | +0.130 | +0.126 | +0.131 | +0.127 | +0.130 | +0.127 | +0.130 | +0.127 | +0.130 | +0.127 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.124** | +0.124 | +0.128 | +0.124 | +0.127 | +0.123 | +0.128 | +0.124 | +0.127 | +0.124 | +0.127 | +0.124 | +0.127 | +0.124 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.122** | +0.118 | +0.121 | +0.120 | +0.126 | +0.123 | +0.119 | +0.116 | +0.121 | +0.121 | +0.125 | +0.124 | +0.118 | +0.116 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.120** | +0.120 | +0.121 | +0.119 | +0.122 | +0.119 | +0.121 | +0.120 | +0.121 | +0.120 | +0.121 | +0.120 | +0.121 | +0.120 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.057** | +0.058 | +0.074 | +0.060 | +0.069 | +0.056 | +0.077 | +0.065 | +0.074 | +0.061 | +0.069 | +0.057 | +0.076 | +0.066 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.044** | +0.044 | +0.089 | +0.047 | +0.083 | +0.043 | +0.092 | +0.052 | +0.089 | +0.047 | +0.083 | +0.044 | +0.091 | +0.052 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.029** | +0.029 | +0.041 | +0.035 | +0.034 | +0.029 | +0.045 | +0.042 | +0.040 | +0.034 | +0.033 | +0.029 | +0.044 | +0.042 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.028** | +0.028 | +0.053 | +0.032 | +0.050 | +0.028 | +0.054 | +0.035 | +0.053 | +0.032 | +0.049 | +0.028 | +0.054 | +0.035 |

## Formation sweeps (proc)

| sweep (set / four / scope) | top shapes (robust ln B) | named shapes |
|---|---|---|
| S1|dominic0.6_proc|final|both | 5-1-4 -0.205, 6-1-3 -0.231, 5-2-3 -0.232, 6-2-2 -0.245, 4-1-5 -0.247 | 5-1-4 -0.205, 4-3-3 -0.280, 5-2-3 -0.232, 6-4-0 -0.361 |
| S1|dominic0.6_proc|final|stack | 5-2-3 -0.172, 6-1-3 -0.175, 5-1-4 -0.181, 4-2-4 -0.227, 4-3-3 -0.229 | 5-1-4 -0.181, 4-3-3 -0.229, 5-2-3 -0.172, 6-4-0 -0.361 |
| S1|dominic0.6_proc|final|side | 5-1-4 -0.205, 6-1-3 -0.231, 5-2-3 -0.232, 4-1-5 -0.238, 6-2-2 -0.245 | 5-1-4 -0.205, 4-3-3 -0.280, 5-2-3 -0.232, 6-4-0 -0.312 |
| S1|dominic0.6_proc|captains|both | 5-1-4 -0.768, 6-1-3 -0.777, 5-2-3 -0.778, 5-3-2 -0.789, 6-2-2 -0.793 | 5-1-4 -0.768, 4-3-3 -0.808, 5-2-3 -0.778, 6-4-0 -0.867 |
| S1|dominic0.6_proc|captains|stack | 6-1-3 -0.708, 5-2-3 -0.709, 5-3-2 -0.723, 6-2-2 -0.731, 5-1-4 -0.732 | 5-1-4 -0.732, 4-3-3 -0.756, 5-2-3 -0.709, 6-4-0 -0.867 |
| S1|dominic0.6_proc|captains|side | 5-1-4 -0.768, 6-1-3 -0.777, 5-2-3 -0.778, 5-3-2 -0.789, 6-2-2 -0.793 | 5-1-4 -0.768, 4-3-3 -0.808, 5-2-3 -0.778, 6-4-0 -0.821 |
| S1|dominic0.6_proc|final_noproc|both | 5-1-4 -0.212, 5-2-3 -0.222, 6-2-2 -0.230, 6-1-3 -0.230, 5-3-2 -0.232 | 5-1-4 -0.212, 4-3-3 -0.260, 5-2-3 -0.222, 6-4-0 -0.308 |
| S1|dominic0.6_proc|final_noproc|stack | 5-2-3 -0.157, 6-1-3 -0.169, 5-1-4 -0.178, 5-3-2 -0.203, 4-3-3 -0.208 | 5-1-4 -0.178, 4-3-3 -0.208, 5-2-3 -0.157, 6-4-0 -0.308 |
| S1|dominic0.6_proc|final_noproc|side | 5-1-4 -0.212, 5-2-3 -0.222, 6-2-2 -0.230, 6-1-3 -0.230, 5-3-2 -0.232 | 5-1-4 -0.212, 4-3-3 -0.260, 5-2-3 -0.222, 6-4-0 -0.253 |
| S2|dominic0.6_proc|final|both | 5-1-4 -0.249, 6-1-3 -0.269, 5-2-3 -0.285, 4-1-5 -0.296, 4-2-4 -0.313 | 5-1-4 -0.249, 4-3-3 -0.344, 5-2-3 -0.285, 6-4-0 -0.473 |
| S2|dominic0.6_proc|final|stack | 6-1-3 -0.219, 5-2-3 -0.228, 5-1-4 -0.228, 4-2-4 -0.282, 6-2-2 -0.289 | 5-1-4 -0.228, 4-3-3 -0.291, 5-2-3 -0.228, 6-4-0 -0.473 |
| S2|dominic0.6_proc|final|side | 5-1-4 -0.249, 6-1-3 -0.269, 4-1-5 -0.285, 5-2-3 -0.285, 4-2-4 -0.313 | 5-1-4 -0.249, 4-3-3 -0.344, 5-2-3 -0.285, 6-4-0 -0.395 |
| S2|dominic0.6_proc|captains|both | 5-1-4 -0.829, 6-1-3 -0.838, 5-2-3 -0.864, 4-1-5 -0.870, 6-2-2 -0.881 | 5-1-4 -0.829, 4-3-3 -0.915, 5-2-3 -0.864, 6-4-0 -1.047 |
| S2|dominic0.6_proc|captains|stack | 6-1-3 -0.781, 5-2-3 -0.799, 5-1-4 -0.805, 6-2-2 -0.815, 5-3-2 -0.830 | 5-1-4 -0.805, 4-3-3 -0.862, 5-2-3 -0.799, 6-4-0 -1.047 |
| S2|dominic0.6_proc|captains|side | 5-1-4 -0.829, 6-1-3 -0.838, 4-1-5 -0.857, 5-2-3 -0.864, 6-2-2 -0.881 | 5-1-4 -0.829, 4-3-3 -0.915, 5-2-3 -0.864, 6-4-0 -0.980 |
| S2|dominic0.6_proc|final_noproc|both | 5-1-4 -0.249, 6-1-3 -0.269, 5-2-3 -0.285, 4-1-5 -0.296, 4-2-4 -0.313 | 5-1-4 -0.249, 4-3-3 -0.344, 5-2-3 -0.285, 6-4-0 -0.473 |
| S2|dominic0.6_proc|final_noproc|stack | 6-1-3 -0.219, 5-2-3 -0.228, 5-1-4 -0.228, 4-2-4 -0.282, 6-2-2 -0.289 | 5-1-4 -0.228, 4-3-3 -0.291, 5-2-3 -0.228, 6-4-0 -0.473 |
| S2|dominic0.6_proc|final_noproc|side | 5-1-4 -0.249, 6-1-3 -0.269, 4-1-5 -0.285, 5-2-3 -0.285, 4-2-4 -0.313 | 5-1-4 -0.249, 4-3-3 -0.344, 5-2-3 -0.285, 6-4-0 -0.395 |
| S2|dominic0.0_proc|final|both | 5-1-4 -0.274, 6-1-3 -0.311, 5-2-3 -0.334, 4-1-5 -0.335, 4-2-4 -0.352 | 5-1-4 -0.274, 4-3-3 -0.408, 5-2-3 -0.334, 6-4-0 -0.558 |
| S2|dominic0.0_proc|final|stack | 6-1-3 -0.274, 5-1-4 -0.274, 5-2-3 -0.294, 4-1-5 -0.335, 4-2-4 -0.338 | 5-1-4 -0.274, 4-3-3 -0.362, 5-2-3 -0.294, 6-4-0 -0.558 |
| S2|dominic0.0_proc|final|side | 5-1-4 -0.272, 4-1-5 -0.303, 6-1-3 -0.311, 5-2-3 -0.334, 4-2-4 -0.352 | 5-1-4 -0.272, 4-3-3 -0.408, 5-2-3 -0.334, 6-4-0 -0.548 |
| S2|dominic0.0_proc|captains|both | 5-1-4 -0.851, 6-1-3 -0.869, 4-1-5 -0.908, 5-2-3 -0.912, 4-2-4 -0.923 | 5-1-4 -0.851, 4-3-3 -0.977, 5-2-3 -0.912, 6-4-0 -1.133 |
| S2|dominic0.0_proc|captains|stack | 6-1-3 -0.833, 5-1-4 -0.847, 5-2-3 -0.861, 6-2-2 -0.900, 4-1-5 -0.908 | 5-1-4 -0.847, 4-3-3 -0.931, 5-2-3 -0.861, 6-4-0 -1.130 |
| S2|dominic0.0_proc|captains|side | 5-1-4 -0.851, 6-1-3 -0.869, 4-1-5 -0.875, 5-2-3 -0.912, 4-2-4 -0.923 | 5-1-4 -0.851, 4-3-3 -0.977, 5-2-3 -0.912, 6-4-0 -1.133 |
| S2|dominic0.0_proc|final_noproc|both | 5-1-4 -0.274, 6-1-3 -0.311, 5-2-3 -0.334, 4-1-5 -0.335, 4-2-4 -0.352 | 5-1-4 -0.274, 4-3-3 -0.408, 5-2-3 -0.334, 6-4-0 -0.558 |
| S2|dominic0.0_proc|final_noproc|stack | 6-1-3 -0.274, 5-1-4 -0.274, 5-2-3 -0.294, 4-1-5 -0.335, 4-2-4 -0.338 | 5-1-4 -0.274, 4-3-3 -0.362, 5-2-3 -0.294, 6-4-0 -0.558 |
| S2|dominic0.0_proc|final_noproc|side | 5-1-4 -0.272, 4-1-5 -0.303, 6-1-3 -0.311, 5-2-3 -0.334, 4-2-4 -0.352 | 5-1-4 -0.272, 4-3-3 -0.408, 5-2-3 -0.334, 6-4-0 -0.548 |
| S3|dominic0.6_proc|final|stack | 5-1-4 +0.201, 6-1-3 +0.196, 5-2-3 +0.181, 6-0-4 +0.148, 4-1-5 +0.142 | 5-1-4 +0.201, 4-0-6 +0.072, 6-4-0 -0.198 |
| S3|dominic0.6_proc|final|side | 5-0-5 +0.282, 4-0-6 +0.254, 6-0-4 +0.220, 4-1-5 +0.212, 5-1-4 +0.208 | 5-1-4 +0.208, 4-0-6 +0.254, 6-4-0 -0.201 |
| S3|dominic0.6_proc|captains|stack | 6-1-3 -0.325, 5-1-4 -0.345, 5-2-3 -0.351, 4-2-4 -0.398, 4-1-5 -0.404 | 5-1-4 -0.345, 4-0-6 -0.490, 6-4-0 -0.652 |
| S3|dominic0.6_proc|captains|side | 5-0-5 -0.282, 4-0-6 -0.307, 6-0-4 -0.318, 5-1-4 -0.321, 4-1-5 -0.335 | 5-1-4 -0.321, 4-0-6 -0.307, 6-4-0 -0.582 |
| S3|dominic0.6_proc|final_noproc|stack | 6-1-3 +0.216, 5-1-4 +0.198, 5-2-3 +0.182, 6-0-4 +0.149, 4-1-5 +0.140 | 5-1-4 +0.198, 4-0-6 +0.071, 6-4-0 -0.178 |
| S3|dominic0.6_proc|final_noproc|side | 5-0-5 +0.279, 4-0-6 +0.255, 6-0-4 +0.247, 5-1-4 +0.228, 4-1-5 +0.215 | 5-1-4 +0.228, 4-0-6 +0.255, 6-4-0 -0.118 |

## 4-3-3 check (proc)

| case | robust ln B div | signed | gain div | better swaps at that shape |
|---|---|---|---|---|
| S1|dominic0.6|5-1-4|final | -0.205 | -0.222 | +0.562 |  |
| S1|dominic0.6|5-1-4|baseline | -0.229 | -0.219 | +0.539 | Gregory->Gisela +0.017; Philly->Gisela +0.017; Jessie->Reina +0.004 |
| S1|dominic0.6|5-1-4|captains | -0.768 | -0.936 |  |  |
| S1|dominic0.6|4-3-3|final | -0.280 | -0.302 | +0.527 | Nora->Gregory +0.021; Nora->Seo-yoon +0.016; Nora->Eleonora +0.016 |
| S1|dominic0.6|4-3-3|baseline | -0.266 | -0.256 | +0.542 | Gregory->Gisela +0.006; Philly->Gisela +0.006; Jessie->Reina +0.001 |
| S1|dominic0.6|4-3-3|captains | -0.808 | -0.977 |  |  |
| S2|dominic0.6|5-1-4|final | -0.249 | -0.299 | +0.580 |  |
| S2|dominic0.6|5-1-4|baseline | -0.267 | -0.349 | +0.563 | Gregory->Gisela +0.017; Philly->Gisela +0.017; Gregory->Mia +0.000 |
| S2|dominic0.6|5-1-4|captains | -0.829 | -1.054 |  |  |
| S2|dominic0.6|4-3-3|final | -0.344 | -0.397 | +0.571 |  |
| S2|dominic0.6|4-3-3|baseline | -0.353 | -0.435 | +0.562 | Gregory->Gisela +0.009; Philly->Gisela +0.009 |
| S2|dominic0.6|4-3-3|captains | -0.915 | -1.141 |  |  |
| S2|dominic0.0|5-1-4|final | -0.274 | -0.332 | +0.577 |  |
| S2|dominic0.0|5-1-4|baseline | -0.289 | -0.371 | +0.562 | Gregory->Gisela +0.015; Philly->Gisela +0.015; Gregory->Mia +0.004 |
| S2|dominic0.0|5-1-4|captains | -0.851 | -1.076 |  |  |
| S2|dominic0.0|4-3-3|final | -0.408 | -0.461 | +0.569 |  |
| S2|dominic0.0|4-3-3|baseline | -0.415 | -0.497 | +0.562 | Gregory->Gisela +0.007; Philly->Gisela +0.007 |
| S2|dominic0.0|4-3-3|captains | -0.977 | -1.203 |  |  |

## Two-rally wind-down at B = 1.5 (proc)

| set | four | garrison | scope | reading | garrison left after rally 1 / rally 2 | wiped? |
|---|---|---|---|---|---|---|
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 5-1-4 | stack | divisor | 0.746 / 0.471 | no |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 5-1-4 | stack | signed | 0.754 / 0.488 | no |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 5-1-4 | side | divisor | 0.740 / 0.493 | no |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 5-1-4 | side | signed | 0.748 / 0.508 | no |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 4-0-6 | stack | divisor | 0.729 / 0.000 | yes |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 4-0-6 | stack | signed | 0.734 / 0.000 | yes |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 4-0-6 | side | divisor | 0.788 / 0.588 | no |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 4-0-6 | side | signed | 0.792 / 0.596 | no |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 5-2-3 | stack | divisor | 0.744 / 0.463 | no |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 5-2-3 | stack | signed | 0.754 / 0.486 | no |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 5-2-3 | side | divisor | 0.724 / 0.461 | no |
| S1|dominic0.6 | final (Gisela, Reina, Ligeia, Nora) | 5-2-3 | side | signed | 0.737 / 0.485 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-1-4 | stack | divisor | 0.750 / 0.479 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-1-4 | stack | signed | 0.747 / 0.472 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-1-4 | side | divisor | 0.745 / 0.503 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-1-4 | side | signed | 0.743 / 0.498 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 4-0-6 | stack | divisor | 0.736 / 0.000 | yes |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 4-0-6 | stack | signed | 0.733 / 0.000 | yes |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 4-0-6 | side | divisor | 0.794 / 0.600 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 4-0-6 | side | signed | 0.792 / 0.594 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-2-3 | stack | divisor | 0.746 / 0.467 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-2-3 | stack | signed | 0.743 / 0.460 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-2-3 | side | divisor | 0.727 / 0.465 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-2-3 | side | signed | 0.724 / 0.459 | no |
| S1|dominic0.6 | captains () | 5-1-4 | stack | divisor | 0.891 / 0.779 | no |
| S1|dominic0.6 | captains () | 5-1-4 | stack | signed | 0.916 / 0.830 | no |
| S1|dominic0.6 | captains () | 5-1-4 | side | divisor | 0.886 / 0.773 | no |
| S1|dominic0.6 | captains () | 5-1-4 | side | signed | 0.912 / 0.824 | no |
| S1|dominic0.6 | captains () | 4-0-6 | stack | divisor | 0.885 / 0.767 | no |
| S1|dominic0.6 | captains () | 4-0-6 | stack | signed | 0.911 / 0.821 | no |
| S1|dominic0.6 | captains () | 4-0-6 | side | divisor | 0.907 / 0.817 | no |
| S1|dominic0.6 | captains () | 4-0-6 | side | signed | 0.928 / 0.857 | no |
| S1|dominic0.6 | captains () | 5-2-3 | stack | divisor | 0.890 / 0.776 | no |
| S1|dominic0.6 | captains () | 5-2-3 | stack | signed | 0.915 / 0.828 | no |
| S1|dominic0.6 | captains () | 5-2-3 | side | divisor | 0.878 / 0.757 | no |
| S1|dominic0.6 | captains () | 5-2-3 | side | signed | 0.906 / 0.812 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 5-1-4 | stack | divisor | 0.768 / 0.521 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 5-1-4 | stack | signed | 0.786 / 0.559 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 5-1-4 | side | divisor | 0.759 / 0.531 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 5-1-4 | side | signed | 0.777 / 0.564 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 4-0-6 | stack | divisor | 0.753 / 0.183 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 4-0-6 | stack | signed | 0.769 / 0.455 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 4-0-6 | side | divisor | 0.803 / 0.617 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 4-0-6 | side | signed | 0.817 / 0.642 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 5-2-3 | stack | divisor | 0.767 / 0.516 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 5-2-3 | stack | signed | 0.786 / 0.557 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 5-2-3 | side | divisor | 0.745 / 0.502 | no |
| S2|dominic0.6 | final (Gisela, Hank, Ligeia, Gregory) | 5-2-3 | side | signed | 0.767 / 0.543 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | stack | divisor | 0.774 / 0.534 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | stack | signed | 0.801 / 0.591 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | side | divisor | 0.764 / 0.539 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | side | signed | 0.791 / 0.590 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | stack | divisor | 0.761 / 0.336 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | stack | signed | 0.790 / 0.567 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | side | divisor | 0.808 / 0.627 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | side | signed | 0.830 / 0.668 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | stack | divisor | 0.771 / 0.525 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | stack | signed | 0.798 / 0.584 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | side | divisor | 0.747 / 0.505 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | side | signed | 0.776 / 0.560 | no |
| S2|dominic0.6 | captains () | 5-1-4 | stack | divisor | 0.904 / 0.806 | no |
| S2|dominic0.6 | captains () | 5-1-4 | stack | signed | 0.932 / 0.863 | no |
| S2|dominic0.6 | captains () | 5-1-4 | side | divisor | 0.897 / 0.796 | no |
| S2|dominic0.6 | captains () | 5-1-4 | side | signed | 0.927 / 0.854 | no |
| S2|dominic0.6 | captains () | 4-0-6 | stack | divisor | 0.899 / 0.796 | no |
| S2|dominic0.6 | captains () | 4-0-6 | stack | signed | 0.928 / 0.855 | no |
| S2|dominic0.6 | captains () | 4-0-6 | side | divisor | 0.917 / 0.835 | no |
| S2|dominic0.6 | captains () | 4-0-6 | side | signed | 0.940 / 0.882 | no |
| S2|dominic0.6 | captains () | 5-2-3 | stack | divisor | 0.903 / 0.804 | no |
| S2|dominic0.6 | captains () | 5-2-3 | stack | signed | 0.931 / 0.861 | no |
| S2|dominic0.6 | captains () | 5-2-3 | side | divisor | 0.890 / 0.782 | no |
| S2|dominic0.6 | captains () | 5-2-3 | side | signed | 0.922 / 0.844 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 5-1-4 | stack | divisor | 0.782 / 0.550 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 5-1-4 | stack | signed | 0.798 / 0.585 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 5-1-4 | side | divisor | 0.767 / 0.545 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 5-1-4 | side | signed | 0.785 / 0.578 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 4-0-6 | stack | divisor | 0.766 / 0.433 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 4-0-6 | stack | signed | 0.782 / 0.549 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 4-0-6 | side | divisor | 0.809 / 0.628 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 4-0-6 | side | signed | 0.822 / 0.653 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 5-2-3 | stack | divisor | 0.781 / 0.546 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 5-2-3 | stack | signed | 0.799 / 0.585 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 5-2-3 | side | divisor | 0.754 / 0.520 | no |
| S2|dominic0.0 | final (Gisela, Hank, Ligeia, Gregory) | 5-2-3 | side | signed | 0.776 / 0.560 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | stack | divisor | 0.787 / 0.561 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | stack | signed | 0.812 / 0.615 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | side | divisor | 0.771 / 0.553 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | side | signed | 0.797 / 0.602 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | stack | divisor | 0.774 / 0.530 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | stack | signed | 0.801 / 0.591 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | side | divisor | 0.814 / 0.637 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | side | signed | 0.835 / 0.677 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | stack | divisor | 0.784 / 0.554 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | stack | signed | 0.810 / 0.609 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | side | divisor | 0.756 / 0.522 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | side | signed | 0.784 / 0.575 | no |
| S2|dominic0.0 | captains () | 5-1-4 | stack | divisor | 0.910 / 0.817 | no |
| S2|dominic0.0 | captains () | 5-1-4 | stack | signed | 0.936 / 0.871 | no |
| S2|dominic0.0 | captains () | 5-1-4 | side | divisor | 0.901 / 0.803 | no |
| S2|dominic0.0 | captains () | 5-1-4 | side | signed | 0.929 / 0.859 | no |
| S2|dominic0.0 | captains () | 4-0-6 | stack | divisor | 0.904 / 0.807 | no |
| S2|dominic0.0 | captains () | 4-0-6 | stack | signed | 0.932 / 0.863 | no |
| S2|dominic0.0 | captains () | 4-0-6 | side | divisor | 0.919 / 0.840 | no |
| S2|dominic0.0 | captains () | 4-0-6 | side | signed | 0.942 / 0.885 | no |
| S2|dominic0.0 | captains () | 5-2-3 | stack | divisor | 0.909 / 0.815 | no |
| S2|dominic0.0 | captains () | 5-2-3 | stack | signed | 0.935 / 0.869 | no |
| S2|dominic0.0 | captains () | 5-2-3 | side | divisor | 0.894 / 0.789 | no |
| S2|dominic0.0 | captains () | 5-2-3 | side | signed | 0.924 / 0.849 | no |

## S3 garrison vs two sequential rallies at B = 1.0 (proc)

| four | garrison shape | scope | rally | reading | garrison left after rally 1 / 2 | survives two? |
|---|---|---|---|---|---|---|
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | stack | R_S1@5-1-4 | divisor | 0.526 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | stack | R_S1@5-1-4 | signed | 0.435 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | stack | R_S1@4-3-3 | divisor | 0.495 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | stack | R_S1@4-3-3 | signed | 0.384 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | stack | R_S2@5-1-4 | divisor | 0.579 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | stack | R_S2@5-1-4 | signed | 0.576 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | stack | R_S2@5-2-3 | divisor | 0.546 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | stack | R_S2@5-2-3 | signed | 0.541 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | side | R_S1@5-1-4 | divisor | 0.645 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | side | R_S1@5-1-4 | signed | 0.591 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | side | R_S1@4-3-3 | divisor | 0.605 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | side | R_S1@4-3-3 | signed | 0.530 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | side | R_S2@5-1-4 | divisor | 0.671 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | side | R_S2@5-1-4 | signed | 0.671 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | side | R_S2@5-2-3 | divisor | 0.657 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | side | R_S2@5-2-3 | signed | 0.654 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | side | R_S1@5-1-4 | divisor | 0.551 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | side | R_S1@5-1-4 | signed | 0.481 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | side | R_S1@4-3-3 | divisor | 0.470 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | side | R_S1@4-3-3 | signed | 0.354 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | side | R_S2@5-1-4 | divisor | 0.586 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | side | R_S2@5-1-4 | signed | 0.585 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | side | R_S2@5-2-3 | divisor | 0.559 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 5-1-4 | side | R_S2@5-2-3 | signed | 0.555 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | stack | R_S1@5-1-4 | divisor | 0.513 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | stack | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | stack | R_S1@4-3-3 | divisor | 0.489 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | stack | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | stack | R_S2@5-1-4 | divisor | 0.566 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | stack | R_S2@5-1-4 | signed | 0.564 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | stack | R_S2@5-2-3 | divisor | 0.532 / 0.000 | NO (wiped) |
| final (Hank, Seo-yoon, Gisela, Nora) | 4-0-6 | stack | R_S2@5-2-3 | signed | 0.528 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S1@5-1-4 | divisor | 0.525 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S1@5-1-4 | signed | 0.519 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S1@4-3-3 | divisor | 0.505 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S1@4-3-3 | signed | 0.498 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S2@5-1-4 | divisor | 0.574 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S2@5-1-4 | signed | 0.626 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S2@5-2-3 | divisor | 0.548 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S2@5-2-3 | signed | 0.604 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S1@5-1-4 | divisor | 0.630 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S1@5-1-4 | signed | 0.625 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S1@4-3-3 | divisor | 0.601 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S1@4-3-3 | signed | 0.596 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S2@5-1-4 | divisor | 0.655 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S2@5-1-4 | signed | 0.694 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S2@5-2-3 | divisor | 0.647 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S2@5-2-3 | signed | 0.687 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S1@5-1-4 | divisor | 0.541 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S1@5-1-4 | signed | 0.535 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S1@4-3-3 | divisor | 0.481 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S1@4-3-3 | signed | 0.475 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S2@5-1-4 | divisor | 0.574 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S2@5-1-4 | signed | 0.622 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S2@5-2-3 | divisor | 0.558 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S2@5-2-3 | signed | 0.609 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S1@5-1-4 | divisor | 0.380 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S1@5-1-4 | signed | 0.332 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S1@4-3-3 | divisor | 0.482 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S1@4-3-3 | signed | 0.474 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S2@5-1-4 | divisor | 0.548 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S2@5-1-4 | signed | 0.604 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S2@5-2-3 | divisor | 0.519 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S2@5-2-3 | signed | 0.580 / 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S1@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S1@4-3-3 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S2@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S2@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S2@5-2-3 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S2@5-2-3 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S1@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S1@4-3-3 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S2@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S2@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S2@5-2-3 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S2@5-2-3 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S1@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S1@4-3-3 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S2@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S2@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S2@5-2-3 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S2@5-2-3 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S1@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S1@4-3-3 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S2@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S2@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S2@5-2-3 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S2@5-2-3 | signed | 0.000 | NO (wiped) |

## S4 then S1 at B = 1.5 (proc)

| Dominic S2 | sequence | reading | garrison left at the end: worst (max) / best (min) over 3 shapes x 2 scopes | wiped in how many of 6 |
|---|---|---|---|---|
| 0.6 | S1 alone | divisor | 0.788 / 0.724 | 0 |
| 0.6 | S1 alone | signed | 0.792 / 0.734 | 0 |
| 0.6 | S1 + S1 | divisor | 0.588 / 0.000 | 1 |
| 0.6 | S1 + S1 | signed | 0.596 / 0.000 | 1 |
| 0.6 | S4 captains+Mia + S1 | divisor | 0.710 / 0.623 | 0 |
| 0.6 | S4 captains+Mia + S1 | signed | 0.735 / 0.658 | 0 |
| 0.6 | S4 final + S1 | divisor | 0.638 / 0.432 | 0 |
| 0.6 | S4 final + S1 | signed | 0.661 / 0.550 | 0 |
| 0.6 | S4 only-def + S1 | divisor | 0.638 / 0.435 | 0 |
| 0.6 | S4 only-def + S1 | signed | 0.664 / 0.555 | 0 |
| 0.6 | S4 only-off + S1 | divisor | 0.650 / 0.538 | 0 |
| 0.6 | S4 only-off + S1 | signed | 0.686 / 0.589 | 0 |
| 0.6 | S4 Mia+Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.697 / 0.606 | 0 |
| 0.6 | S4 Mia+Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.726 / 0.645 | 0 |
| 0.6 | S4 Mia+Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.700 / 0.610 | 0 |
| 0.6 | S4 Mia+Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.728 / 0.647 | 0 |
| 0.6 | S4 Mia+Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.696 / 0.605 | 0 |
| 0.6 | S4 Mia+Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.725 / 0.644 | 0 |
| 0.6 | S4 Mia+Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.690 / 0.596 | 0 |
| 0.6 | S4 Mia+Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.720 / 0.638 | 0 |
| 0.6 | S4 Mia+Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.695 / 0.604 | 0 |
| 0.6 | S4 Mia+Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.724 / 0.643 | 0 |
| 0.6 | S4 Mia+Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.695 / 0.604 | 0 |
| 0.6 | S4 Mia+Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.720 / 0.637 | 0 |
| 0.6 | S4 Mia+Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.693 / 0.600 | 0 |
| 0.6 | S4 Mia+Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.713 / 0.628 | 0 |
| 0.6 | S4 Mia+Gisela [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.691 / 0.596 | 0 |
| 0.6 | S4 Mia+Gisela [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.707 / 0.617 | 0 |
| 0.6 | S4 Mia+Eleonora [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.691 / 0.598 | 0 |
| 0.6 | S4 Mia+Eleonora [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.721 / 0.639 | 0 |
| 0.6 | S4 Mia+Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.694 / 0.602 | 0 |
| 0.6 | S4 Mia+Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.717 / 0.634 | 0 |
| 0.6 | S4 Mia+Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.698 / 0.608 | 0 |
| 0.6 | S4 Mia+Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.726 / 0.646 | 0 |
| 0.6 | S4 Mia+Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.698 / 0.606 | 0 |
| 0.6 | S4 Mia+Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.726 / 0.645 | 0 |
| 0.6 | S4 Mia+Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.701 / 0.611 | 0 |
| 0.6 | S4 Mia+Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.728 / 0.648 | 0 |
| 0.6 | S4 Mia+Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.700 / 0.610 | 0 |
| 0.6 | S4 Mia+Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.728 / 0.648 | 0 |
| 0.6 | S4 Mia+Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.707 / 0.618 | 0 |
| 0.6 | S4 Mia+Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.733 / 0.654 | 0 |
| 0.6 | S4 Mia+Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.695 / 0.603 | 0 |
| 0.6 | S4 Mia+Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.724 / 0.643 | 0 |
| 0.6 | S4 Mia+Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.695 / 0.604 | 0 |
| 0.6 | S4 Mia+Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.725 / 0.644 | 0 |
| 0.6 | S4 Mia+Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.692 / 0.599 | 0 |
| 0.6 | S4 Mia+Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.724 / 0.642 | 0 |
| 0.6 | S4 Mia+Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.695 / 0.604 | 0 |
| 0.6 | S4 Mia+Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.726 / 0.646 | 0 |
| 0.6 | S4 Mia+Ligeia [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.691 / 0.598 | 0 |
| 0.6 | S4 Mia+Ligeia [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.722 / 0.640 | 0 |
| 0.6 | S4 Mia+Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.697 / 0.605 | 0 |
| 0.6 | S4 Mia+Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.725 / 0.644 | 0 |
| 0.6 | S4 Mia+Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.698 / 0.608 | 0 |
| 0.6 | S4 Mia+Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.726 / 0.646 | 0 |
| 0.6 | S4 Mia+Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.700 / 0.610 | 0 |
| 0.6 | S4 Mia+Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.728 / 0.647 | 0 |
| 0.6 | S4 Mia+Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.700 / 0.610 | 0 |
| 0.6 | S4 Mia+Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.728 / 0.648 | 0 |
| 0.6 | S4 Mia+Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.698 / 0.608 | 0 |
| 0.6 | S4 Mia+Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.726 / 0.646 | 0 |
| 0.6 | S4 Mia+Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.697 / 0.606 | 0 |
| 0.6 | S4 Mia+Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.725 / 0.644 | 0 |
| 0.6 | S4 Mia+Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.695 / 0.604 | 0 |
| 0.6 | S4 Mia+Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.726 / 0.646 | 0 |
| 0.6 | S4 Mia+Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.701 / 0.611 | 0 |
| 0.6 | S4 Mia+Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.728 / 0.649 | 0 |
| 0.6 | S4 Mia+Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.707 / 0.617 | 0 |
| 0.6 | S4 Mia+Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.733 / 0.653 | 0 |
| 0.6 | S4 Mia+Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.708 / 0.620 | 0 |
| 0.6 | S4 Mia+Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.734 / 0.655 | 0 |
| 0.6 | S4 Mia+Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.706 / 0.618 | 0 |
| 0.6 | S4 Mia+Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.732 / 0.653 | 0 |
| 0.6 | S4 final, Gisela -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.648 / 0.527 | 0 |
| 0.6 | S4 final, Gisela -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.690 / 0.595 | 0 |
| 0.6 | S4 final, Gisela -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.652 / 0.540 | 0 |
| 0.6 | S4 final, Gisela -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.693 / 0.599 | 0 |
| 0.6 | S4 final, Gisela -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.646 / 0.519 | 0 |
| 0.6 | S4 final, Gisela -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.689 / 0.593 | 0 |
| 0.6 | S4 final, Gisela -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.637 / 0.436 | 0 |
| 0.6 | S4 final, Gisela -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.682 / 0.584 | 0 |
| 0.6 | S4 final, Gisela -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.645 / 0.502 | 0 |
| 0.6 | S4 final, Gisela -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.688 / 0.592 | 0 |
| 0.6 | S4 final, Gisela -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.645 / 0.502 | 0 |
| 0.6 | S4 final, Gisela -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.681 / 0.583 | 0 |
| 0.6 | S4 final, Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.641 / 0.469 | 0 |
| 0.6 | S4 final, Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.671 / 0.568 | 0 |
| 0.6 | S4 final, Gisela -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.645 / 0.502 | 0 |
| 0.6 | S4 final, Gisela -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.688 / 0.592 | 0 |
| 0.6 | S4 final, Gisela -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.646 / 0.514 | 0 |
| 0.6 | S4 final, Gisela -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.679 / 0.580 | 0 |
| 0.6 | S4 final, Gisela -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.649 / 0.538 | 0 |
| 0.6 | S4 final, Gisela -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.691 / 0.597 | 0 |
| 0.6 | S4 final, Gisela -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.648 / 0.529 | 0 |
| 0.6 | S4 final, Gisela -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.690 / 0.595 | 0 |
| 0.6 | S4 final, Gisela -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.653 / 0.543 | 0 |
| 0.6 | S4 final, Gisela -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.694 / 0.601 | 0 |
| 0.6 | S4 final, Gisela -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.652 / 0.541 | 0 |
| 0.6 | S4 final, Gisela -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.693 / 0.600 | 0 |
| 0.6 | S4 final, Gisela -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.663 / 0.555 | 0 |
| 0.6 | S4 final, Gisela -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.701 / 0.610 | 0 |
| 0.6 | S4 final, Gisela -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.644 / 0.500 | 0 |
| 0.6 | S4 final, Gisela -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.687 / 0.592 | 0 |
| 0.6 | S4 final, Gisela -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.645 / 0.502 | 0 |
| 0.6 | S4 final, Gisela -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.688 / 0.593 | 0 |
| 0.6 | S4 final, Gisela -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.639 / 0.454 | 0 |
| 0.6 | S4 final, Gisela -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.687 / 0.590 | 0 |
| 0.6 | S4 final, Gisela -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.645 / 0.505 | 0 |
| 0.6 | S4 final, Gisela -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.691 / 0.596 | 0 |
| 0.6 | S4 final, Gisela -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.645 / 0.502 | 0 |
| 0.6 | S4 final, Gisela -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.678 / 0.578 | 0 |
| 0.6 | S4 final, Gisela -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.647 / 0.521 | 0 |
| 0.6 | S4 final, Gisela -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.689 / 0.594 | 0 |
| 0.6 | S4 final, Gisela -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.649 / 0.536 | 0 |
| 0.6 | S4 final, Gisela -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.691 / 0.598 | 0 |
| 0.6 | S4 final, Gisela -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.652 / 0.540 | 0 |
| 0.6 | S4 final, Gisela -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.693 / 0.599 | 0 |
| 0.6 | S4 final, Gisela -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.652 / 0.541 | 0 |
| 0.6 | S4 final, Gisela -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.693 / 0.599 | 0 |
| 0.6 | S4 final, Gisela -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.649 / 0.537 | 0 |
| 0.6 | S4 final, Gisela -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.691 / 0.597 | 0 |
| 0.6 | S4 final, Gisela -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.647 / 0.522 | 0 |
| 0.6 | S4 final, Gisela -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.689 / 0.594 | 0 |
| 0.6 | S4 final, Gisela -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.645 / 0.505 | 0 |
| 0.6 | S4 final, Gisela -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.691 / 0.596 | 0 |
| 0.6 | S4 final, Gisela -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.653 / 0.544 | 0 |
| 0.6 | S4 final, Gisela -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.694 / 0.601 | 0 |
| 0.6 | S4 final, Gisela -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.663 / 0.552 | 0 |
| 0.6 | S4 final, Gisela -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.701 / 0.607 | 0 |
| 0.6 | S4 final, Gisela -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.665 / 0.557 | 0 |
| 0.6 | S4 final, Gisela -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.703 / 0.611 | 0 |
| 0.6 | S4 final, Gisela -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.662 / 0.554 | 0 |
| 0.6 | S4 final, Gisela -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.700 / 0.609 | 0 |
| 0.6 | S4 final, Eleonora -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.647 / 0.511 | 0 |
| 0.6 | S4 final, Eleonora -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.669 / 0.562 | 0 |
| 0.6 | S4 final, Eleonora -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.651 / 0.537 | 0 |
| 0.6 | S4 final, Eleonora -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.672 / 0.567 | 0 |
| 0.6 | S4 final, Eleonora -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.646 / 0.502 | 0 |
| 0.6 | S4 final, Eleonora -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.668 / 0.560 | 0 |
| 0.6 | S4 final, Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.636 / 0.417 | 0 |
| 0.6 | S4 final, Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.659 / 0.548 | 0 |
| 0.6 | S4 final, Eleonora -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.644 / 0.486 | 0 |
| 0.6 | S4 final, Eleonora -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.666 / 0.558 | 0 |
| 0.6 | S4 final, Eleonora -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.644 / 0.486 | 0 |
| 0.6 | S4 final, Eleonora -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.659 / 0.547 | 0 |
| 0.6 | S4 final, Eleonora -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.643 / 0.477 | 0 |
| 0.6 | S4 final, Eleonora -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.654 / 0.541 | 0 |
| 0.6 | S4 final, Eleonora -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.643 / 0.474 | 0 |
| 0.6 | S4 final, Eleonora -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.652 / 0.534 | 0 |
| 0.6 | S4 final, Eleonora -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.645 / 0.499 | 0 |
| 0.6 | S4 final, Eleonora -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.661 / 0.551 | 0 |
| 0.6 | S4 final, Eleonora -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.649 / 0.529 | 0 |
| 0.6 | S4 final, Eleonora -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.670 / 0.565 | 0 |
| 0.6 | S4 final, Eleonora -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.647 / 0.508 | 0 |
| 0.6 | S4 final, Eleonora -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.669 / 0.561 | 0 |
| 0.6 | S4 final, Eleonora -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.652 / 0.540 | 0 |
| 0.6 | S4 final, Eleonora -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.674 / 0.569 | 0 |
| 0.6 | S4 final, Eleonora -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.651 / 0.538 | 0 |
| 0.6 | S4 final, Eleonora -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.672 / 0.567 | 0 |
| 0.6 | S4 final, Eleonora -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.662 / 0.553 | 0 |
| 0.6 | S4 final, Eleonora -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.683 / 0.580 | 0 |
| 0.6 | S4 final, Eleonora -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.643 / 0.483 | 0 |
| 0.6 | S4 final, Eleonora -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.665 / 0.559 | 0 |
| 0.6 | S4 final, Eleonora -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.644 / 0.486 | 0 |
| 0.6 | S4 final, Eleonora -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.667 / 0.559 | 0 |
| 0.6 | S4 final, Eleonora -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.638 / 0.435 | 0 |
| 0.6 | S4 final, Eleonora -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.665 / 0.556 | 0 |
| 0.6 | S4 final, Eleonora -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.644 / 0.488 | 0 |
| 0.6 | S4 final, Eleonora -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.670 / 0.564 | 0 |
| 0.6 | S4 final, Eleonora -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.644 / 0.486 | 0 |
| 0.6 | S4 final, Eleonora -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.655 / 0.541 | 0 |
| 0.6 | S4 final, Eleonora -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.646 / 0.505 | 0 |
| 0.6 | S4 final, Eleonora -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.668 / 0.561 | 0 |
| 0.6 | S4 final, Eleonora -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.648 / 0.520 | 0 |
| 0.6 | S4 final, Eleonora -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.670 / 0.565 | 0 |
| 0.6 | S4 final, Eleonora -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.651 / 0.537 | 0 |
| 0.6 | S4 final, Eleonora -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.672 / 0.567 | 0 |
| 0.6 | S4 final, Eleonora -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.651 / 0.538 | 0 |
| 0.6 | S4 final, Eleonora -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.673 / 0.567 | 0 |
| 0.6 | S4 final, Eleonora -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.648 / 0.526 | 0 |
| 0.6 | S4 final, Eleonora -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.670 / 0.564 | 0 |
| 0.6 | S4 final, Eleonora -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.646 / 0.506 | 0 |
| 0.6 | S4 final, Eleonora -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.668 / 0.561 | 0 |
| 0.6 | S4 final, Eleonora -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.644 / 0.488 | 0 |
| 0.6 | S4 final, Eleonora -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.670 / 0.564 | 0 |
| 0.6 | S4 final, Eleonora -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.652 / 0.541 | 0 |
| 0.6 | S4 final, Eleonora -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.674 / 0.570 | 0 |
| 0.6 | S4 final, Eleonora -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.662 / 0.549 | 0 |
| 0.6 | S4 final, Eleonora -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.682 / 0.577 | 0 |
| 0.6 | S4 final, Eleonora -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.664 / 0.554 | 0 |
| 0.6 | S4 final, Eleonora -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.684 / 0.582 | 0 |
| 0.6 | S4 final, Eleonora -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.661 / 0.551 | 0 |
| 0.6 | S4 final, Eleonora -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.681 / 0.579 | 0 |
| 0.6 | S4 final, Ligeia -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.647 / 0.511 | 0 |
| 0.6 | S4 final, Ligeia -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.668 / 0.560 | 0 |
| 0.6 | S4 final, Ligeia -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.651 / 0.537 | 0 |
| 0.6 | S4 final, Ligeia -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.671 / 0.565 | 0 |
| 0.6 | S4 final, Ligeia -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.646 / 0.502 | 0 |
| 0.6 | S4 final, Ligeia -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.666 / 0.558 | 0 |
| 0.6 | S4 final, Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.636 / 0.417 | 0 |
| 0.6 | S4 final, Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.658 / 0.546 | 0 |
| 0.6 | S4 final, Ligeia -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.644 / 0.486 | 0 |
| 0.6 | S4 final, Ligeia -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.665 / 0.556 | 0 |
| 0.6 | S4 final, Ligeia -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.644 / 0.486 | 0 |
| 0.6 | S4 final, Ligeia -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.658 / 0.545 | 0 |
| 0.6 | S4 final, Ligeia -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.643 / 0.477 | 0 |
| 0.6 | S4 final, Ligeia -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.653 / 0.539 | 0 |
| 0.6 | S4 final, Ligeia -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.643 / 0.474 | 0 |
| 0.6 | S4 final, Ligeia -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.651 / 0.522 | 0 |
| 0.6 | S4 final, Ligeia -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.644 / 0.486 | 0 |
| 0.6 | S4 final, Ligeia -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.665 / 0.556 | 0 |
| 0.6 | S4 final, Ligeia -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.648 / 0.520 | 0 |
| 0.6 | S4 final, Ligeia -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.663 / 0.553 | 0 |
| 0.6 | S4 final, Ligeia -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.649 / 0.529 | 0 |
| 0.6 | S4 final, Ligeia -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.669 / 0.563 | 0 |
| 0.6 | S4 final, Ligeia -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.647 / 0.508 | 0 |
| 0.6 | S4 final, Ligeia -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.668 / 0.559 | 0 |
| 0.6 | S4 final, Ligeia -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.652 / 0.540 | 0 |
| 0.6 | S4 final, Ligeia -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.672 / 0.567 | 0 |
| 0.6 | S4 final, Ligeia -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.651 / 0.538 | 0 |
| 0.6 | S4 final, Ligeia -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.671 / 0.566 | 0 |
| 0.6 | S4 final, Ligeia -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.662 / 0.553 | 0 |
| 0.6 | S4 final, Ligeia -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.682 / 0.579 | 0 |
| 0.6 | S4 final, Ligeia -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.643 / 0.483 | 0 |
| 0.6 | S4 final, Ligeia -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.664 / 0.557 | 0 |
| 0.6 | S4 final, Ligeia -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.644 / 0.486 | 0 |
| 0.6 | S4 final, Ligeia -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.666 / 0.558 | 0 |
| 0.6 | S4 final, Ligeia -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.638 / 0.435 | 0 |
| 0.6 | S4 final, Ligeia -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.664 / 0.555 | 0 |
| 0.6 | S4 final, Ligeia -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.644 / 0.488 | 0 |
| 0.6 | S4 final, Ligeia -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.669 / 0.562 | 0 |
| 0.6 | S4 final, Ligeia -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.646 / 0.505 | 0 |
| 0.6 | S4 final, Ligeia -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.667 / 0.559 | 0 |
| 0.6 | S4 final, Ligeia -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.648 / 0.520 | 0 |
| 0.6 | S4 final, Ligeia -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.669 / 0.563 | 0 |
| 0.6 | S4 final, Ligeia -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.651 / 0.537 | 0 |
| 0.6 | S4 final, Ligeia -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.671 / 0.565 | 0 |
| 0.6 | S4 final, Ligeia -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.651 / 0.538 | 0 |
| 0.6 | S4 final, Ligeia -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.672 / 0.566 | 0 |
| 0.6 | S4 final, Ligeia -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.648 / 0.526 | 0 |
| 0.6 | S4 final, Ligeia -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.669 / 0.562 | 0 |
| 0.6 | S4 final, Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.646 / 0.506 | 0 |
| 0.6 | S4 final, Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.667 / 0.559 | 0 |
| 0.6 | S4 final, Ligeia -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.644 / 0.488 | 0 |
| 0.6 | S4 final, Ligeia -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.669 / 0.562 | 0 |
| 0.6 | S4 final, Ligeia -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.652 / 0.541 | 0 |
| 0.6 | S4 final, Ligeia -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.673 / 0.568 | 0 |
| 0.6 | S4 final, Ligeia -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.662 / 0.549 | 0 |
| 0.6 | S4 final, Ligeia -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.681 / 0.576 | 0 |
| 0.6 | S4 final, Ligeia -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.664 / 0.554 | 0 |
| 0.6 | S4 final, Ligeia -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.683 / 0.580 | 0 |
| 0.6 | S4 final, Ligeia -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.661 / 0.551 | 0 |
| 0.6 | S4 final, Ligeia -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.680 / 0.577 | 0 |
| 0.0 | S1 alone | divisor | 0.788 / 0.724 | 0 |
| 0.0 | S1 alone | signed | 0.792 / 0.734 | 0 |
| 0.0 | S1 + S1 | divisor | 0.588 / 0.000 | 1 |
| 0.0 | S1 + S1 | signed | 0.596 / 0.000 | 1 |
| 0.0 | S4 captains+Mia + S1 | divisor | 0.712 / 0.626 | 0 |
| 0.0 | S4 captains+Mia + S1 | signed | 0.737 / 0.661 | 0 |
| 0.0 | S4 final + S1 | divisor | 0.642 / 0.495 | 0 |
| 0.0 | S4 final + S1 | signed | 0.664 / 0.559 | 0 |
| 0.0 | S4 only-def + S1 | divisor | 0.642 / 0.498 | 0 |
| 0.0 | S4 only-def + S1 | signed | 0.667 / 0.563 | 0 |
| 0.0 | S4 only-off + S1 | divisor | 0.653 / 0.547 | 0 |
| 0.0 | S4 only-off + S1 | signed | 0.685 / 0.591 | 0 |
| 0.0 | S4 Mia+Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.699 / 0.610 | 0 |
| 0.0 | S4 Mia+Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.727 / 0.649 | 0 |
| 0.0 | S4 Mia+Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.702 / 0.613 | 0 |
| 0.0 | S4 Mia+Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.729 / 0.651 | 0 |
| 0.0 | S4 Mia+Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.698 / 0.608 | 0 |
| 0.0 | S4 Mia+Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.726 / 0.647 | 0 |
| 0.0 | S4 Mia+Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.692 / 0.600 | 0 |
| 0.0 | S4 Mia+Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.722 / 0.641 | 0 |
| 0.0 | S4 Mia+Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.697 / 0.607 | 0 |
| 0.0 | S4 Mia+Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.726 / 0.647 | 0 |
| 0.0 | S4 Mia+Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.697 / 0.607 | 0 |
| 0.0 | S4 Mia+Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.722 / 0.642 | 0 |
| 0.0 | S4 Mia+Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.695 / 0.604 | 0 |
| 0.0 | S4 Mia+Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.715 / 0.632 | 0 |
| 0.0 | S4 Mia+Gisela [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.693 / 0.602 | 0 |
| 0.0 | S4 Mia+Gisela [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.709 / 0.622 | 0 |
| 0.0 | S4 Mia+Eleonora [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.694 / 0.602 | 0 |
| 0.0 | S4 Mia+Eleonora [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.723 / 0.643 | 0 |
| 0.0 | S4 Mia+Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.697 / 0.606 | 0 |
| 0.0 | S4 Mia+Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.719 / 0.638 | 0 |
| 0.0 | S4 Mia+Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.700 / 0.611 | 0 |
| 0.0 | S4 Mia+Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.728 / 0.650 | 0 |
| 0.0 | S4 Mia+Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.700 / 0.612 | 0 |
| 0.0 | S4 Mia+Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.728 / 0.649 | 0 |
| 0.0 | S4 Mia+Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.703 / 0.614 | 0 |
| 0.0 | S4 Mia+Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.730 / 0.652 | 0 |
| 0.0 | S4 Mia+Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.702 / 0.614 | 0 |
| 0.0 | S4 Mia+Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.729 / 0.652 | 0 |
| 0.0 | S4 Mia+Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.709 / 0.621 | 0 |
| 0.0 | S4 Mia+Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.735 / 0.658 | 0 |
| 0.0 | S4 Mia+Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.697 / 0.606 | 0 |
| 0.0 | S4 Mia+Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.725 / 0.647 | 0 |
| 0.0 | S4 Mia+Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.697 / 0.607 | 0 |
| 0.0 | S4 Mia+Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.726 / 0.647 | 0 |
| 0.0 | S4 Mia+Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.694 / 0.603 | 0 |
| 0.0 | S4 Mia+Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.725 / 0.646 | 0 |
| 0.0 | S4 Mia+Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.697 / 0.607 | 0 |
| 0.0 | S4 Mia+Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.728 / 0.650 | 0 |
| 0.0 | S4 Mia+Ligeia [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.694 / 0.602 | 0 |
| 0.0 | S4 Mia+Ligeia [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.724 / 0.644 | 0 |
| 0.0 | S4 Mia+Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.699 / 0.608 | 0 |
| 0.0 | S4 Mia+Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.727 / 0.648 | 0 |
| 0.0 | S4 Mia+Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.700 / 0.611 | 0 |
| 0.0 | S4 Mia+Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.728 / 0.650 | 0 |
| 0.0 | S4 Mia+Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.702 / 0.613 | 0 |
| 0.0 | S4 Mia+Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.729 / 0.651 | 0 |
| 0.0 | S4 Mia+Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.702 / 0.613 | 0 |
| 0.0 | S4 Mia+Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.729 / 0.651 | 0 |
| 0.0 | S4 Mia+Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.700 / 0.611 | 0 |
| 0.0 | S4 Mia+Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.728 / 0.650 | 0 |
| 0.0 | S4 Mia+Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.699 / 0.609 | 0 |
| 0.0 | S4 Mia+Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.727 / 0.648 | 0 |
| 0.0 | S4 Mia+Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.697 / 0.607 | 0 |
| 0.0 | S4 Mia+Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.728 / 0.650 | 0 |
| 0.0 | S4 Mia+Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.702 / 0.614 | 0 |
| 0.0 | S4 Mia+Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.730 / 0.652 | 0 |
| 0.0 | S4 Mia+Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.709 / 0.622 | 0 |
| 0.0 | S4 Mia+Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.734 / 0.656 | 0 |
| 0.0 | S4 Mia+Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.710 / 0.623 | 0 |
| 0.0 | S4 Mia+Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.735 / 0.658 | 0 |
| 0.0 | S4 Mia+Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.708 / 0.620 | 0 |
| 0.0 | S4 Mia+Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.734 / 0.657 | 0 |
| 0.0 | S4 final, Gisela -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.651 / 0.543 | 0 |
| 0.0 | S4 final, Gisela -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.692 / 0.601 | 0 |
| 0.0 | S4 final, Gisela -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.655 / 0.549 | 0 |
| 0.0 | S4 final, Gisela -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.695 / 0.605 | 0 |
| 0.0 | S4 final, Gisela -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.649 / 0.540 | 0 |
| 0.0 | S4 final, Gisela -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.691 / 0.599 | 0 |
| 0.0 | S4 final, Gisela -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.639 / 0.486 | 0 |
| 0.0 | S4 final, Gisela -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.684 / 0.589 | 0 |
| 0.0 | S4 final, Gisela -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.648 / 0.539 | 0 |
| 0.0 | S4 final, Gisela -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.690 / 0.598 | 0 |
| 0.0 | S4 final, Gisela -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.648 / 0.539 | 0 |
| 0.0 | S4 final, Gisela -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.684 / 0.590 | 0 |
| 0.0 | S4 final, Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.644 / 0.528 | 0 |
| 0.0 | S4 final, Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.674 / 0.575 | 0 |
| 0.0 | S4 final, Gisela -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.648 / 0.539 | 0 |
| 0.0 | S4 final, Gisela -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.690 / 0.598 | 0 |
| 0.0 | S4 final, Gisela -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.649 / 0.541 | 0 |
| 0.0 | S4 final, Gisela -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.682 / 0.587 | 0 |
| 0.0 | S4 final, Gisela -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.653 / 0.546 | 0 |
| 0.0 | S4 final, Gisela -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.694 / 0.603 | 0 |
| 0.0 | S4 final, Gisela -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.652 / 0.543 | 0 |
| 0.0 | S4 final, Gisela -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.693 / 0.601 | 0 |
| 0.0 | S4 final, Gisela -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.656 / 0.551 | 0 |
| 0.0 | S4 final, Gisela -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.696 / 0.606 | 0 |
| 0.0 | S4 final, Gisela -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.655 / 0.550 | 0 |
| 0.0 | S4 final, Gisela -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.695 / 0.606 | 0 |
| 0.0 | S4 final, Gisela -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.666 / 0.564 | 0 |
| 0.0 | S4 final, Gisela -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.703 / 0.616 | 0 |
| 0.0 | S4 final, Gisela -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.647 / 0.539 | 0 |
| 0.0 | S4 final, Gisela -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.689 / 0.598 | 0 |
| 0.0 | S4 final, Gisela -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.648 / 0.539 | 0 |
| 0.0 | S4 final, Gisela -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.691 / 0.599 | 0 |
| 0.0 | S4 final, Gisela -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.642 / 0.514 | 0 |
| 0.0 | S4 final, Gisela -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.689 / 0.597 | 0 |
| 0.0 | S4 final, Gisela -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.648 / 0.540 | 0 |
| 0.0 | S4 final, Gisela -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.693 / 0.602 | 0 |
| 0.0 | S4 final, Gisela -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.648 / 0.539 | 0 |
| 0.0 | S4 final, Gisela -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.681 / 0.585 | 0 |
| 0.0 | S4 final, Gisela -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.650 / 0.542 | 0 |
| 0.0 | S4 final, Gisela -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.692 / 0.600 | 0 |
| 0.0 | S4 final, Gisela -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.652 / 0.546 | 0 |
| 0.0 | S4 final, Gisela -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.693 / 0.603 | 0 |
| 0.0 | S4 final, Gisela -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.655 / 0.549 | 0 |
| 0.0 | S4 final, Gisela -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.695 / 0.605 | 0 |
| 0.0 | S4 final, Gisela -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.655 / 0.550 | 0 |
| 0.0 | S4 final, Gisela -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.696 / 0.605 | 0 |
| 0.0 | S4 final, Gisela -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.652 / 0.546 | 0 |
| 0.0 | S4 final, Gisela -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.693 / 0.603 | 0 |
| 0.0 | S4 final, Gisela -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.650 / 0.542 | 0 |
| 0.0 | S4 final, Gisela -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.692 / 0.600 | 0 |
| 0.0 | S4 final, Gisela -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.648 / 0.540 | 0 |
| 0.0 | S4 final, Gisela -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.693 / 0.602 | 0 |
| 0.0 | S4 final, Gisela -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.656 / 0.551 | 0 |
| 0.0 | S4 final, Gisela -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.696 / 0.607 | 0 |
| 0.0 | S4 final, Gisela -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.666 / 0.560 | 0 |
| 0.0 | S4 final, Gisela -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.703 / 0.613 | 0 |
| 0.0 | S4 final, Gisela -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.668 / 0.565 | 0 |
| 0.0 | S4 final, Gisela -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.705 / 0.616 | 0 |
| 0.0 | S4 final, Gisela -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.664 / 0.562 | 0 |
| 0.0 | S4 final, Gisela -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.702 / 0.614 | 0 |
| 0.0 | S4 final, Eleonora -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.650 / 0.540 | 0 |
| 0.0 | S4 final, Eleonora -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.672 / 0.570 | 0 |
| 0.0 | S4 final, Eleonora -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.654 / 0.546 | 0 |
| 0.0 | S4 final, Eleonora -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.675 / 0.575 | 0 |
| 0.0 | S4 final, Eleonora -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.648 / 0.537 | 0 |
| 0.0 | S4 final, Eleonora -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.670 / 0.567 | 0 |
| 0.0 | S4 final, Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.639 / 0.469 | 0 |
| 0.0 | S4 final, Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.662 / 0.555 | 0 |
| 0.0 | S4 final, Eleonora -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.647 / 0.536 | 0 |
| 0.0 | S4 final, Eleonora -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.669 / 0.566 | 0 |
| 0.0 | S4 final, Eleonora -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.647 / 0.536 | 0 |
| 0.0 | S4 final, Eleonora -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.662 / 0.556 | 0 |
| 0.0 | S4 final, Eleonora -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.646 / 0.535 | 0 |
| 0.0 | S4 final, Eleonora -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.658 / 0.550 | 0 |
| 0.0 | S4 final, Eleonora -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.647 / 0.533 | 0 |
| 0.0 | S4 final, Eleonora -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.655 / 0.544 | 0 |
| 0.0 | S4 final, Eleonora -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.649 / 0.538 | 0 |
| 0.0 | S4 final, Eleonora -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.665 / 0.560 | 0 |
| 0.0 | S4 final, Eleonora -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.652 / 0.544 | 0 |
| 0.0 | S4 final, Eleonora -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.674 / 0.572 | 0 |
| 0.0 | S4 final, Eleonora -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.651 / 0.540 | 0 |
| 0.0 | S4 final, Eleonora -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.672 / 0.569 | 0 |
| 0.0 | S4 final, Eleonora -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.655 / 0.548 | 0 |
| 0.0 | S4 final, Eleonora -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.677 / 0.577 | 0 |
| 0.0 | S4 final, Eleonora -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.655 / 0.547 | 0 |
| 0.0 | S4 final, Eleonora -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.675 / 0.575 | 0 |
| 0.0 | S4 final, Eleonora -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.666 / 0.562 | 0 |
| 0.0 | S4 final, Eleonora -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.686 / 0.588 | 0 |
| 0.0 | S4 final, Eleonora -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.646 / 0.536 | 0 |
| 0.0 | S4 final, Eleonora -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.668 / 0.566 | 0 |
| 0.0 | S4 final, Eleonora -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.647 / 0.536 | 0 |
| 0.0 | S4 final, Eleonora -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.670 / 0.567 | 0 |
| 0.0 | S4 final, Eleonora -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.642 / 0.498 | 0 |
| 0.0 | S4 final, Eleonora -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.668 / 0.564 | 0 |
| 0.0 | S4 final, Eleonora -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.647 / 0.537 | 0 |
| 0.0 | S4 final, Eleonora -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.673 / 0.571 | 0 |
| 0.0 | S4 final, Eleonora -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.647 / 0.536 | 0 |
| 0.0 | S4 final, Eleonora -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.658 / 0.550 | 0 |
| 0.0 | S4 final, Eleonora -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.649 / 0.539 | 0 |
| 0.0 | S4 final, Eleonora -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.671 / 0.569 | 0 |
| 0.0 | S4 final, Eleonora -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.651 / 0.543 | 0 |
| 0.0 | S4 final, Eleonora -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.673 / 0.572 | 0 |
| 0.0 | S4 final, Eleonora -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.654 / 0.546 | 0 |
| 0.0 | S4 final, Eleonora -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.675 / 0.575 | 0 |
| 0.0 | S4 final, Eleonora -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.655 / 0.547 | 0 |
| 0.0 | S4 final, Eleonora -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.676 / 0.575 | 0 |
| 0.0 | S4 final, Eleonora -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.652 / 0.543 | 0 |
| 0.0 | S4 final, Eleonora -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.673 / 0.572 | 0 |
| 0.0 | S4 final, Eleonora -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.650 / 0.539 | 0 |
| 0.0 | S4 final, Eleonora -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.671 / 0.569 | 0 |
| 0.0 | S4 final, Eleonora -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.647 / 0.537 | 0 |
| 0.0 | S4 final, Eleonora -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.673 / 0.571 | 0 |
| 0.0 | S4 final, Eleonora -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.655 / 0.549 | 0 |
| 0.0 | S4 final, Eleonora -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.676 / 0.577 | 0 |
| 0.0 | S4 final, Eleonora -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.665 / 0.557 | 0 |
| 0.0 | S4 final, Eleonora -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.685 / 0.584 | 0 |
| 0.0 | S4 final, Eleonora -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.667 / 0.562 | 0 |
| 0.0 | S4 final, Eleonora -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.687 / 0.588 | 0 |
| 0.0 | S4 final, Eleonora -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.664 / 0.559 | 0 |
| 0.0 | S4 final, Eleonora -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.683 / 0.585 | 0 |
| 0.0 | S4 final, Ligeia -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.650 / 0.540 | 0 |
| 0.0 | S4 final, Ligeia -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.671 / 0.568 | 0 |
| 0.0 | S4 final, Ligeia -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.654 / 0.546 | 0 |
| 0.0 | S4 final, Ligeia -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.674 / 0.573 | 0 |
| 0.0 | S4 final, Ligeia -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.648 / 0.537 | 0 |
| 0.0 | S4 final, Ligeia -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.669 / 0.565 | 0 |
| 0.0 | S4 final, Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.639 / 0.469 | 0 |
| 0.0 | S4 final, Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.660 / 0.553 | 0 |
| 0.0 | S4 final, Ligeia -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.647 / 0.536 | 0 |
| 0.0 | S4 final, Ligeia -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.668 / 0.564 | 0 |
| 0.0 | S4 final, Ligeia -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.647 / 0.536 | 0 |
| 0.0 | S4 final, Ligeia -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.661 / 0.554 | 0 |
| 0.0 | S4 final, Ligeia -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.646 / 0.535 | 0 |
| 0.0 | S4 final, Ligeia -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.656 / 0.548 | 0 |
| 0.0 | S4 final, Ligeia -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.647 / 0.533 | 0 |
| 0.0 | S4 final, Ligeia -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.654 / 0.542 | 0 |
| 0.0 | S4 final, Ligeia -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.647 / 0.536 | 0 |
| 0.0 | S4 final, Ligeia -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.668 / 0.564 | 0 |
| 0.0 | S4 final, Ligeia -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.651 / 0.542 | 0 |
| 0.0 | S4 final, Ligeia -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.666 / 0.561 | 0 |
| 0.0 | S4 final, Ligeia -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.652 / 0.544 | 0 |
| 0.0 | S4 final, Ligeia -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.672 / 0.571 | 0 |
| 0.0 | S4 final, Ligeia -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.651 / 0.540 | 0 |
| 0.0 | S4 final, Ligeia -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.671 / 0.567 | 0 |
| 0.0 | S4 final, Ligeia -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.655 / 0.548 | 0 |
| 0.0 | S4 final, Ligeia -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.675 / 0.575 | 0 |
| 0.0 | S4 final, Ligeia -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.655 / 0.547 | 0 |
| 0.0 | S4 final, Ligeia -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.674 / 0.574 | 0 |
| 0.0 | S4 final, Ligeia -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.666 / 0.562 | 0 |
| 0.0 | S4 final, Ligeia -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.685 / 0.587 | 0 |
| 0.0 | S4 final, Ligeia -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.646 / 0.536 | 0 |
| 0.0 | S4 final, Ligeia -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.667 / 0.564 | 0 |
| 0.0 | S4 final, Ligeia -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.647 / 0.536 | 0 |
| 0.0 | S4 final, Ligeia -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.669 / 0.566 | 0 |
| 0.0 | S4 final, Ligeia -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.642 / 0.498 | 0 |
| 0.0 | S4 final, Ligeia -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.667 / 0.563 | 0 |
| 0.0 | S4 final, Ligeia -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.647 / 0.537 | 0 |
| 0.0 | S4 final, Ligeia -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.672 / 0.570 | 0 |
| 0.0 | S4 final, Ligeia -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.649 / 0.539 | 0 |
| 0.0 | S4 final, Ligeia -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.670 / 0.567 | 0 |
| 0.0 | S4 final, Ligeia -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.651 / 0.543 | 0 |
| 0.0 | S4 final, Ligeia -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.671 / 0.570 | 0 |
| 0.0 | S4 final, Ligeia -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.654 / 0.546 | 0 |
| 0.0 | S4 final, Ligeia -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.674 / 0.573 | 0 |
| 0.0 | S4 final, Ligeia -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.655 / 0.547 | 0 |
| 0.0 | S4 final, Ligeia -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.675 / 0.574 | 0 |
| 0.0 | S4 final, Ligeia -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.652 / 0.543 | 0 |
| 0.0 | S4 final, Ligeia -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.672 / 0.570 | 0 |
| 0.0 | S4 final, Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.650 / 0.539 | 0 |
| 0.0 | S4 final, Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.670 / 0.567 | 0 |
| 0.0 | S4 final, Ligeia -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.647 / 0.537 | 0 |
| 0.0 | S4 final, Ligeia -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.672 / 0.570 | 0 |
| 0.0 | S4 final, Ligeia -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.655 / 0.549 | 0 |
| 0.0 | S4 final, Ligeia -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.675 / 0.575 | 0 |
| 0.0 | S4 final, Ligeia -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.665 / 0.557 | 0 |
| 0.0 | S4 final, Ligeia -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.684 / 0.582 | 0 |
| 0.0 | S4 final, Ligeia -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.667 / 0.562 | 0 |
| 0.0 | S4 final, Ligeia -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.686 / 0.587 | 0 |
| 0.0 | S4 final, Ligeia -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.664 / 0.559 | 0 |
| 0.0 | S4 final, Ligeia -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.682 / 0.584 | 0 |

## Hank S2 read as 2 turns (duty 0.4) (proc)

```
{"S4|dominic0.6_proc": {"four": [["Mia", "Mia/Flora per-attack +50% p0.5"], ["Gisela", "Inf Def+30 Gisela/Gatot"], ["Eleonora", "HP+25 Eleonora/Patrick/Seigel"], ["Ligeia", "en-Def-25 Ligeia/Hendrik/Estrella"]], "four_divisor": -1.5560571196987572, "gain_divisor": 0.6652188206337883, "sweep_top": [["5-1-4", -1.5560571196987572], ["6-1-3", -1.5692928531498551], ["4-1-5", -1.6044785134901143], ["5-2-3", -1.6442701403151816], ["7-1-2", -1.6461438754265596], ["4-2-4", -1.6666504524100245]]}}
```

## Attribution: the round-3 enemies (line c) (proc)

```
{
 "S1|dominic0.6": {
  "four_vs_line_c": [
   [
    "Reina",
    "Reina normal +30 (pooled with DD)"
   ],
   [
    "Gregory",
    "Atk+15 Def+10 Gregory/Philly"
   ],
   [
    "Ligeia",
    "en-Def-25 Ligeia/Hendrik/Estrella"
   ],
   [
    "Nora",
    "Nora (I+M DT-15, DD+15)"
   ]
  ],
  "final|new_enemy": 0.5624911371424602,
  "final|new_enemy|signed": 0.7138527878823839,
  "final|line_c": 0.5001460547545488,
  "final|line_c|signed": 0.54754446288836,
  "baseline|new_enemy": 0.5386306524368489,
  "baseline|new_enemy|signed": 0.7171552803137136,
  "baseline|line_c": 0.5393924514423141,
  "baseline|line_c|signed": 0.6906542840414671,
  "four_vs_line_c|new_enemy": 0.5465614682184247,
  "four_vs_line_c|new_enemy|signed": 0.6596896450801217,
  "four_vs_line_c|line_c": 0.5454761254643737,
  "four_vs_line_c|line_c|signed": 0.6404480422235583
 },
 "S2|dominic0.6": {
  "four_vs_line_c": [
   [
    "Hank",
    "Leth+25 Hank/Hervor/Blanchette"
   ],
   [
    "Ligeia",
    "en-Def-25 Ligeia/Hendrik/Estrella"
   ],
   [
    "Gregory",
    "Atk+15 Def+10 Gregory/Philly"
   ],
   [
    "Philly",
    "Atk+15 Def+10 Gregory/Philly"
   ]
  ],
  "final|new_enemy": 0.5798281640056964,
  "final|new_enemy|signed": 0.7554441844238147,
  "final|line_c": 0.5417512192331033,
  "final|line_c|signed": 0.6202980411812704,
  "baseline|new_enemy": 0.5625146570042446,
  "baseline|new_enemy|signed": 0.705636617352469,
  "baseline|line_c": 0.5624613452030568,
  "baseline|line_c|signed": 0.6783874410927974,
  "four_vs_line_c|new_enemy": 0.5625146570042446,
  "four_vs_line_c|new_enemy|signed": 0.705636617352469,
  "four_vs_line_c|line_c": 0.5624613452030568,
  "four_vs_line_c|line_c|signed": 0.6783874410927974
 },
 "S3|dominic0.6": {
  "four_vs_line_c": [
   [
    "Hank",
    "Leth+25 Hank/Hervor/Blanchette"
   ],
   [
    "Seo-yoon",
    "Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca"
   ],
   [
    "Nora",
    "Nora (I+M DT-15, DD+15)"
   ],
   [
    "Gisela",
    "Inf Def+30 Gisela/Gatot"
   ]
  ],
  "final|new_enemy": 0.5458514868454107,
  "final|new_enemy|signed": 0.7271248136650232,
  "final|line_c": 0.5458571543778847,
  "final|line_c|signed": 0.6799790708241722,
  "baseline|new_enemy": 0.5362024813659456,
  "baseline|new_enemy|signed": 0.8061666586159069,
  "baseline|line_c": 0.5362176401631242,
  "baseline|line_c|signed": 0.8325917157490252,
  "four_vs_line_c|new_enemy": 0.5458514868454107,
  "four_vs_line_c|new_enemy|signed": 0.7271248136650232,
  "four_vs_line_c|line_c": 0.5458571543778847,
  "four_vs_line_c|line_c|signed": 0.6799790708241722
 }
}
```

# SENSITIVITY: no troop procs

## Owner-named heroes, single-flag robust gain (divisor / signed)

| owner-named hero | S1|dominic0.6 | S2|dominic0.6 | S2|dominic0.0 | S3|dominic0.6 | S4|dominic0.6 | S4|dominic0.0 |
|---|---|---|---|---|---|---|
| Wu Ming | +0.100 / +0.099 | +0.089 / +0.089 | +0.085 / +0.085 | +0.082 / +0.082 | +0.159 / +0.159 | +0.158 / +0.156 |
| Ahmose | +0.086 / +0.085 | +0.076 / +0.075 | +0.070 / +0.070 | +0.074 / +0.072 | +0.115 / +0.114 | +0.113 / +0.112 |
| Renee (OPEN) | +0.057 / +0.057 | +0.046 / +0.046 | +0.053 / +0.053 | +0.039 / +0.035 | +0.072 / +0.071 | +0.075 / +0.075 |
| Karol | +0.096 / +0.096 | +0.087 / +0.087 | +0.088 / +0.088 | +0.090 / +0.089 | +0.146 / +0.146 | +0.146 / +0.146 |
| Gordon (OPEN) | +0.031 / +0.032 | +0.026 / +0.026 | +0.032 / +0.031 | +0.039 / +0.035 | +0.043 / +0.043 | +0.045 / +0.045 |
| Xura, catalog (enemy DD -20) | +0.122 / +0.122 | +0.122 / +0.122 | +0.122 / +0.122 | +0.114 / +0.114 | +0.165 / +0.166 | +0.165 / +0.166 |
| Xura, wording (own DT -20) | +0.096 / +0.096 | +0.087 / +0.087 | +0.088 / +0.088 | +0.090 / +0.089 | +0.146 / +0.146 | +0.146 / +0.146 |
| Gwen, all-enemy (OPEN) | +0.134 / +0.134 | +0.122 / +0.122 | +0.122 / +0.122 | +0.149 / +0.149 | +0.163 / +0.164 | +0.164 / +0.164 |
| Gwen, negligible | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Reina, pooled with DD | +0.139 / +0.139 | +0.109 / +0.109 | +0.118 / +0.118 | +0.107 / +0.107 | +0.162 / +0.162 | +0.169 / +0.170 |
| Reina, own pool (OPEN) | +0.148 / +0.148 | +0.148 / +0.148 | +0.158 / +0.158 | +0.133 / +0.133 | +0.228 / +0.228 | +0.237 / +0.238 |
| Hector | +0.079 / +0.079 | +0.072 / +0.072 | +0.073 / +0.073 | +0.075 / +0.074 | +0.119 / +0.120 | +0.119 / +0.120 |
| Hendrik (= Ligeia row) | +0.135 / +0.163 | +0.149 / +0.142 | +0.149 / +0.142 | +0.122 / +0.204 | +0.222 / +0.213 | +0.222 / +0.213 |
| Ligeia | +0.135 / +0.163 | +0.149 / +0.142 | +0.149 / +0.142 | +0.122 / +0.204 | +0.222 / +0.213 | +0.222 / +0.213 |
| Mia | +0.119 / +0.120 | +0.120 / +0.120 | +0.122 / +0.122 | +0.103 / +0.103 | fixed | fixed |
| **chosen (primary tier)** | Gisela, Jessie, Ligeia, Gregory | Gisela, Ligeia, Hank, Gregory | Hank, Ligeia, Gisela, Gregory | Hank, Gregory, Nora, Philly | Mia, Gisela, Eleonora, Ligeia | Mia, Gisela, Eleonora, Ligeia |
| pick #1, single value | Gisela +0.152 / +0.269 | Gisela +0.150 / +0.269 | Hank +0.149 / +0.149 | Hank +0.149 / +0.149 | Mia (fixed) | Mia (fixed) |
| pick #2, single value | Jessie +0.139 / +0.139 | Ligeia +0.149 / +0.142 | Ligeia +0.149 / +0.142 | Gregory +0.140 / +0.247 | Gisela +0.235 / +0.425 | Gisela +0.225 / +0.376 |
| pick #3, single value | Ligeia +0.135 / +0.163 | Hank +0.149 / +0.149 | Gisela +0.144 / +0.254 | Nora +0.127 / +0.127 | Eleonora +0.222 / +0.222 | Eleonora +0.222 / +0.222 |
| pick #4, single value | Gregory +0.139 / +0.224 | Gregory +0.139 / +0.223 | Gregory +0.139 / +0.223 | Philly +0.140 / +0.247 | Ligeia +0.222 / +0.213 | Ligeia +0.222 / +0.213 |

## S1|dominic0.6

**Primary four (robust, both scopes): Gisela, Jessie, Ligeia, Gregory** — robust gain divisor +0.554 / signed +0.759 (robust value -0.227; captains-only -0.781)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Gisela | Defense +30% Inf | +0.141 | +0.233 | +0.152 / +0.269 |
| Jessie | damage dealt +25% all | +0.140 | +0.140 | +0.139 / +0.139 |
| Ligeia | enemy Defense -25% | +0.135 | +0.163 | +0.135 / +0.163 |
| Gregory | Attack +15% all; Defense +10% all | +0.127 | +0.187 | +0.139 / +0.224 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Gregory -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.021 / -0.038
- Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.014 / -0.015
- Jessie -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.009 / +0.008
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.007 / -0.085
- Gregory -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.007 / -0.053
- Jessie -> Reina [Reina normal +30 (pooled with DD)] (primary): -0.000 / -0.000
- Gregory -> Nora [Nora (I+M DT-15, DD+15)] (primary): -0.001 / -0.060
- Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): -0.001 / -0.030
- Jessie -> Nora [Nora (I+M DT-15, DD+15)] (primary): -0.001 / -0.001
- Gregory -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] (primary): -0.006 / -0.025
- Gregory -> Eleonora [HP+25 Eleonora/Patrick/Seigel] (primary): -0.006 / -0.065
- Gregory -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] (primary): -0.006 / -0.065

- primary_stack: Gisela, Jessie, Ligeia, Gregory — gain div +0.550 / signed +0.752

- primary_side: Gisela, Jessie, Ligeia, Gregory — gain div +0.554 / signed +0.759

- open_tier: Gisela, Reina, Jessie, Ligeia — gain div +0.576 / signed +0.721

- signed_objective: Gisela, Elif, Ursar, Gregory — gain div +0.462 / signed +0.955

### Single flags (singles_S1_dominic0.6.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 5-1-4 | gar 5-1-4|side own 5-1-4 | gar 4-0-6|stack own 5-1-4 | gar 4-0-6|side own 5-1-4 | gar 5-2-3|stack own 5-1-4 | gar 5-2-3|side own 5-1-4 |
|---|---|---|---|---|---|---|---|---|---|
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.152** | +0.269 | +0.151 | +0.148 | +0.161 | +0.155 | +0.145 | +0.135 |
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.148** | +0.148 | +0.147 | +0.149 | +0.146 | +0.148 | +0.147 | +0.149 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.141** | +0.141 | +0.130 | +0.139 | +0.131 | +0.141 | +0.128 | +0.138 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.139** | +0.139 | +0.142 | +0.140 | +0.141 | +0.139 | +0.142 | +0.141 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.139** | +0.224 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.139** | +0.139 | +0.139 | +0.140 | +0.138 | +0.139 | +0.140 | +0.140 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.135** | +0.163 | +0.135 | +0.135 | +0.135 | +0.135 | +0.135 | +0.135 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.134** | +0.134 | +0.134 | +0.134 | +0.134 | +0.134 | +0.134 | +0.134 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.122** | +0.162 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.122** | +0.116 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Leth+25 Hank/Hervor/Blanchette (Hank) | primary | **+0.119** | +0.119 | +0.120 | +0.119 | +0.119 | +0.119 | +0.120 | +0.119 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.119** | +0.120 | +0.112 | +0.116 | +0.115 | +0.119 | +0.110 | +0.114 |
| Mia/Flora per-attack +50% p0.5 (Mia) | primary | **+0.119** | +0.120 | +0.112 | +0.116 | +0.115 | +0.119 | +0.110 | +0.114 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.115** | +0.173 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.114** | +0.114 | +0.116 | +0.114 | +0.115 | +0.114 | +0.116 | +0.115 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.114** | +0.114 | +0.116 | +0.114 | +0.115 | +0.114 | +0.116 | +0.115 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.111** | +0.111 | +0.113 | +0.112 | +0.113 | +0.111 | +0.113 | +0.112 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.100** | +0.099 | +0.098 | +0.095 | +0.104 | +0.100 | +0.094 | +0.088 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.097** | +0.097 | +0.097 | +0.097 | +0.097 | +0.097 | +0.097 | +0.097 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.097** | +0.230 | +0.098 | +0.097 | +0.098 | +0.097 | +0.098 | +0.097 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.096** | +0.096 | +0.096 | +0.097 | +0.095 | +0.096 | +0.097 | +0.099 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.086** | +0.085 | +0.084 | +0.084 | +0.086 | +0.086 | +0.083 | +0.081 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.079** | +0.079 | +0.079 | +0.080 | +0.078 | +0.079 | +0.079 | +0.080 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.079** | +0.177 | +0.079 | +0.079 | +0.079 | +0.079 | +0.079 | +0.079 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.079** | +0.177 | +0.079 | +0.079 | +0.079 | +0.079 | +0.079 | +0.079 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.057** | +0.057 | +0.101 | +0.060 | +0.096 | +0.057 | +0.102 | +0.067 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.041** | +0.042 | +0.047 | +0.042 | +0.045 | +0.041 | +0.047 | +0.045 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.034** | +0.034 | +0.055 | +0.043 | +0.045 | +0.034 | +0.061 | +0.053 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.031** | +0.032 | +0.057 | +0.035 | +0.054 | +0.031 | +0.058 | +0.038 |

## S2|dominic0.6

**Primary four (robust, both scopes): Gisela, Ligeia, Hank, Gregory** — robust gain divisor +0.575 / signed +0.746 (robust value -0.268; captains-only -0.843)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Gisela | Defense +30% Inf | +0.138 | +0.232 | +0.150 / +0.269 |
| Ligeia | enemy Defense -25% | +0.149 | +0.142 | +0.149 / +0.142 |
| Hank | Lethality +25% all | +0.149 | +0.149 | +0.149 / +0.149 |
| Gregory | Attack +15% all; Defense +10% all | +0.127 | +0.186 | +0.139 / +0.223 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Gregory -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.021 / -0.038
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.010 / -0.084
- Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): -0.000 / +0.006
- Hank -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): -0.000 / -0.000
- Gregory -> Hervor [Leth+25 Hank/Hervor/Blanchette] (primary): -0.005 / -0.065
- Gregory -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] (primary): -0.005 / -0.025
- Gregory -> Eleonora [HP+25 Eleonora/Patrick/Seigel] (primary): -0.005 / -0.065
- Gregory -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] (primary): -0.005 / -0.005
- Gregory -> Cara [en-Leth-20 Cara/Lloyd/Fred] (primary): -0.005 / -0.070
- Gregory -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] (primary): -0.005 / -0.065
- Gregory -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): -0.005 / -0.065
- Gregory -> Nora [Nora (I+M DT-15, DD+15)] (primary): -0.008 / -0.068

- primary_stack: Ligeia, Hank, Gisela, Gregory — gain div +0.571 / signed +0.739

- primary_side: Gisela, Ligeia, Hank, Gregory — gain div +0.575 / signed +0.746

- open_tier: Gisela, Ligeia, Hank, Reina — gain div +0.596 / signed +0.709

- signed_objective: Elif, Gisela, Elif, Ursar — gain div +0.447 / signed +0.939

### Single flags (singles_S2_dominic0.6.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 5-1-4 | gar 5-1-4|side own 5-1-4 | gar 4-0-6|stack own 5-1-4 | gar 4-0-6|side own 5-1-4 | gar 5-2-3|stack own 5-1-4 | gar 5-2-3|side own 5-1-4 |
|---|---|---|---|---|---|---|---|---|---|
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.150** | +0.269 | +0.152 | +0.149 | +0.162 | +0.156 | +0.146 | +0.137 |
| Leth+25 Hank/Hervor/Blanchette (Hank) | primary | **+0.149** | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.149** | +0.142 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.148** | +0.148 | +0.146 | +0.149 | +0.146 | +0.148 | +0.146 | +0.149 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.139** | +0.223 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.122** | +0.162 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.122** | +0.116 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Mia/Flora per-attack +50% p0.5 (Mia) | primary | **+0.120** | +0.120 | +0.114 | +0.118 | +0.116 | +0.121 | +0.113 | +0.117 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.120** | +0.120 | +0.114 | +0.118 | +0.116 | +0.121 | +0.113 | +0.117 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.120** | +0.120 | +0.112 | +0.119 | +0.113 | +0.120 | +0.112 | +0.118 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.115** | +0.173 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.114** | +0.171 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.110** | +0.110 | +0.113 | +0.110 | +0.112 | +0.110 | +0.113 | +0.111 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.109** | +0.109 | +0.110 | +0.110 | +0.109 | +0.109 | +0.111 | +0.110 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.093** | +0.133 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.093** | +0.133 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.089** | +0.089 | +0.092 | +0.090 | +0.091 | +0.089 | +0.092 | +0.090 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.089** | +0.089 | +0.092 | +0.090 | +0.091 | +0.089 | +0.092 | +0.090 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.089** | +0.089 | +0.090 | +0.087 | +0.095 | +0.091 | +0.086 | +0.081 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.087** | +0.087 | +0.090 | +0.088 | +0.089 | +0.087 | +0.090 | +0.088 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.087** | +0.087 | +0.087 | +0.088 | +0.086 | +0.087 | +0.088 | +0.089 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.076** | +0.075 | +0.073 | +0.074 | +0.076 | +0.076 | +0.072 | +0.071 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.072** | +0.072 | +0.073 | +0.073 | +0.072 | +0.072 | +0.073 | +0.074 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.046** | +0.046 | +0.084 | +0.049 | +0.080 | +0.046 | +0.086 | +0.055 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.040** | +0.042 | +0.048 | +0.042 | +0.045 | +0.040 | +0.049 | +0.046 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.027** | +0.026 | +0.042 | +0.033 | +0.034 | +0.027 | +0.046 | +0.041 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.026** | +0.026 | +0.048 | +0.029 | +0.045 | +0.026 | +0.049 | +0.032 |

## S2|dominic0.0

**Primary four (robust, both scopes): Hank, Ligeia, Gisela, Gregory** — robust gain divisor +0.569 / signed +0.734 (robust value -0.308; captains-only -0.877)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Hank | Lethality +25% all | +0.149 | +0.149 | +0.149 / +0.149 |
| Ligeia | enemy Defense -25% | +0.149 | +0.142 | +0.149 / +0.142 |
| Gisela | Defense +30% Inf | +0.132 | +0.220 | +0.144 / +0.254 |
| Gregory | Attack +15% all; Defense +10% all | +0.127 | +0.189 | +0.139 / +0.223 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Gregory -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.031 / -0.030
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.026 / -0.062
- Hank -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.010 / +0.010
- Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.010 / +0.016
- Gregory -> Mia [Mia/Flora per-attack +50% p0.5] (primary): -0.005 / -0.066
- Gregory -> Wayne [Wayne extra attack every 4t (OPEN)] (OPEN): -0.005 / -0.066
- Gregory -> Eleonora [HP+25 Eleonora/Patrick/Seigel] (primary): -0.006 / -0.067
- Gregory -> Cara [en-Leth-20 Cara/Lloyd/Fred] (primary): -0.006 / -0.073
- Gregory -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] (primary): -0.006 / -0.067
- Gregory -> Hervor [Leth+25 Hank/Hervor/Blanchette] (primary): -0.006 / -0.067
- Gregory -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] (primary): -0.006 / -0.028
- Gregory -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] (primary): -0.006 / -0.008

- primary_stack: Hank, Ligeia, Gisela, Gregory — gain div +0.569 / signed +0.734

- primary_side: Hank, Ligeia, Gisela, Gregory — gain div +0.572 / signed +0.742

- open_tier: Reina, Hank, Ligeia, Gisela — gain div +0.600 / signed +0.704

- signed_objective: Elif, Gisela, Elif, Ursar — gain div +0.441 / signed +0.924

### Single flags (singles_S2_dominic0.0.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 5-1-4 | gar 5-1-4|side own 5-1-4 | gar 4-0-6|stack own 5-1-4 | gar 4-0-6|side own 5-1-4 | gar 5-2-3|stack own 5-1-4 | gar 5-2-3|side own 5-1-4 |
|---|---|---|---|---|---|---|---|---|---|
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.158** | +0.158 | +0.157 | +0.155 | +0.157 | +0.154 | +0.158 | +0.156 |
| Leth+25 Hank/Hervor/Blanchette (Hank) | primary | **+0.149** | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.149** | +0.142 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.144** | +0.254 | +0.150 | +0.147 | +0.161 | +0.155 | +0.144 | +0.133 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.139** | +0.223 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 | +0.139 |
| Mia/Flora per-attack +50% p0.5 (Mia) | primary | **+0.122** | +0.122 | +0.123 | +0.123 | +0.125 | +0.126 | +0.122 | +0.123 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.122** | +0.122 | +0.123 | +0.123 | +0.125 | +0.126 | +0.122 | +0.123 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.122** | +0.161 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.122** | +0.116 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.118** | +0.118 | +0.119 | +0.115 | +0.118 | +0.113 | +0.120 | +0.116 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.116** | +0.116 | +0.116 | +0.121 | +0.117 | +0.122 | +0.116 | +0.121 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.115** | +0.173 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 | +0.115 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.114** | +0.170 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.112** | +0.112 | +0.111 | +0.109 | +0.111 | +0.109 | +0.112 | +0.110 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.093** | +0.132 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.093** | +0.132 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.091** | +0.091 | +0.090 | +0.089 | +0.090 | +0.088 | +0.091 | +0.089 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.091** | +0.091 | +0.090 | +0.089 | +0.090 | +0.088 | +0.091 | +0.089 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.089** | +0.089 | +0.088 | +0.087 | +0.088 | +0.086 | +0.089 | +0.087 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.088** | +0.088 | +0.087 | +0.088 | +0.086 | +0.087 | +0.088 | +0.089 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.085** | +0.085 | +0.088 | +0.086 | +0.094 | +0.090 | +0.085 | +0.079 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.073** | +0.073 | +0.073 | +0.073 | +0.072 | +0.072 | +0.073 | +0.074 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.070** | +0.070 | +0.072 | +0.073 | +0.074 | +0.075 | +0.070 | +0.070 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.053** | +0.053 | +0.091 | +0.051 | +0.086 | +0.048 | +0.093 | +0.058 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.047** | +0.048 | +0.051 | +0.044 | +0.049 | +0.042 | +0.052 | +0.048 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.032** | +0.031 | +0.051 | +0.030 | +0.049 | +0.027 | +0.053 | +0.033 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.028** | +0.027 | +0.036 | +0.030 | +0.028 | +0.023 | +0.041 | +0.038 |

## S3|dominic0.6

**Primary four (robust, both scopes): Hank, Gregory, Nora, Philly** — robust gain divisor +0.542 / signed +0.729 (robust value +0.208; captains-only -0.334)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Hank | Lethality +25% all | +0.149 | +0.149 | +0.149 / +0.149 |
| Gregory | Attack +15% all; Defense +10% all | +0.126 | +0.206 | +0.140 / +0.247 |
| Nora | damage taken -15% Inf+MM; damage dealt +15% Inf+MM | +0.127 | +0.127 | +0.127 / +0.127 |
| Philly | Attack +15% all; Defense +10% all | +0.126 | +0.206 | +0.140 / +0.247 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Gregory -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.023 / -0.057
- Philly -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.023 / -0.057
- Nora -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.022 / +0.022
- Nora -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.006 / +0.006
- Gregory -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.005 / -0.074
- Philly -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.005 / -0.074
- Hank -> Gwen [Gwen target +25 (all-enemy, OPEN)] (OPEN): +0.000 / +0.000
- Gregory -> Hervor [Leth+25 Hank/Hervor/Blanchette] (primary): -0.005 / -0.085
- Gregory -> Eleonora [HP+25 Eleonora/Patrick/Seigel] (primary): -0.005 / -0.085
- Gregory -> Ligeia [en-Def-25 Ligeia/Hendrik/Estrella] (primary): -0.005 / -0.003
- Philly -> Hervor [Leth+25 Hank/Hervor/Blanchette] (primary): -0.005 / -0.085
- Philly -> Eleonora [HP+25 Eleonora/Patrick/Seigel] (primary): -0.005 / -0.085

- primary_stack: Hank, Gregory, Nora, Philly — gain div +0.542 / signed +0.729

- primary_side: Hank, Nora, Gregory, Nora — gain div +0.569 / signed +0.677

- open_tier: Hank, Gwen, Gregory, Reina — gain div +0.571 / signed +0.678

- signed_objective: Gregory, Philly, Ligeia, Hendrik — gain div +0.490 / signed +0.951

### Single flags (singles_S3_dominic0.6.csv)

| flag (hero) | tier | robust div | robust signed | S1r 5-1-4|stack own 5-1-4 | S1r 5-1-4|side own 4-0-6 | S1r 4-3-3|stack own 5-1-4 | S1r 4-3-3|side own 4-0-6 | S2r 5-1-4|stack own 5-1-4 | S2r 5-1-4|side own 4-0-6 | S2r 5-2-3|stack own 5-1-4 | S2r 5-2-3|side own 4-0-6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Leth+25 Hank/Hervor/Blanchette (Hank) | primary | **+0.149** | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.149** | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 | +0.149 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.140** | +0.247 | +0.140 | +0.140 | +0.140 | +0.140 | +0.140 | +0.140 | +0.140 | +0.140 |
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.133** | +0.133 | +0.133 | +0.115 | +0.134 | +0.116 | +0.133 | +0.115 | +0.133 | +0.116 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.131** | +0.245 | +0.131 | +0.131 | +0.131 | +0.131 | +0.131 | +0.131 | +0.131 | +0.131 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.127** | +0.127 | +0.127 | +0.147 | +0.128 | +0.149 | +0.126 | +0.147 | +0.126 | +0.148 |
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.127** | +0.186 | +0.137 | +0.133 | +0.127 | +0.123 | +0.139 | +0.134 | +0.135 | +0.130 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.121 | +0.122 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.122** | +0.113 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.121 | +0.122 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.122** | +0.204 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.121 | +0.122 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.122** | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.122 | +0.121 | +0.122 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.121** | +0.122 | +0.121 | +0.126 | +0.121 | +0.126 | +0.122 | +0.126 | +0.121 | +0.126 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.114** | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.114** | +0.154 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 | +0.114 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.109** | +0.140 | +0.109 | +0.109 | +0.109 | +0.109 | +0.109 | +0.109 | +0.109 | +0.109 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.107** | +0.107 | +0.107 | +0.097 | +0.107 | +0.098 | +0.106 | +0.097 | +0.107 | +0.098 |
| Mia/Flora per-attack +50% p0.5 (Mia) | primary | **+0.103** | +0.103 | +0.102 | +0.097 | +0.104 | +0.098 | +0.102 | +0.097 | +0.102 | +0.098 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.103** | +0.103 | +0.102 | +0.097 | +0.104 | +0.098 | +0.102 | +0.097 | +0.102 | +0.098 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.099** | +0.099 | +0.099 | +0.103 | +0.099 | +0.103 | +0.099 | +0.103 | +0.099 | +0.103 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.099** | +0.099 | +0.099 | +0.103 | +0.099 | +0.103 | +0.099 | +0.103 | +0.099 | +0.103 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.097** | +0.097 | +0.097 | +0.101 | +0.097 | +0.100 | +0.097 | +0.100 | +0.097 | +0.100 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.093** | +0.120 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.093** | +0.120 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 | +0.093 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.090** | +0.089 | +0.089 | +0.090 | +0.091 | +0.092 | +0.089 | +0.090 | +0.089 | +0.091 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.082** | +0.082 | +0.087 | +0.085 | +0.082 | +0.079 | +0.089 | +0.085 | +0.086 | +0.083 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.075** | +0.074 | +0.074 | +0.075 | +0.075 | +0.076 | +0.073 | +0.074 | +0.074 | +0.075 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.074** | +0.072 | +0.076 | +0.080 | +0.074 | +0.078 | +0.076 | +0.080 | +0.075 | +0.079 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.045** | +0.050 | +0.044 | +0.024 | +0.047 | +0.027 | +0.044 | +0.024 | +0.045 | +0.026 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.039** | +0.035 | +0.101 | +0.000 | +0.107 | +0.000 | +0.099 | +0.000 | +0.101 | +0.000 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.039** | +0.035 | +0.056 | +0.000 | +0.059 | +0.000 | +0.056 | +0.000 | +0.057 | +0.000 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.036** | +0.035 | +0.036 | +0.023 | +0.041 | +0.029 | +0.033 | +0.023 | +0.037 | +0.025 |

## S4|dominic0.6

Softener shape: **6-1-3** (history ['5-1-4', '6-1-3']); captains+Mia sweep top: 5-1-4 -2.318, 6-1-3 -2.325, 5-2-3 -2.377, 7-1-2 -2.385, 4-1-5 -2.394

- final (Mia, Gisela, Eleonora, Ligeia) B=1.5: enemy Inf killed min/max 0.2210/0.2814 (captains+Mia 0.1126/0.1392); total killed min 0.2410; model time min/max 13.66/24.86 (captains+Mia 8.58/15.85)
- final (Mia, Gisela, Eleonora, Ligeia) B=2.0: enemy Inf killed min/max 0.1926/0.2416 (captains+Mia 0.0978/0.1201); total killed min 0.2100; model time min/max 11.73/21.60 (captains+Mia 7.40/13.74)
- only_def (Mia, Gisela, Eleonora, Elif) B=1.5: enemy Inf killed min/max 0.2205/0.2805 (captains+Mia 0.1126/0.1392); total killed min 0.2405; model time min/max 17.01/30.96 (captains+Mia 8.58/15.85)
- only_def (Mia, Gisela, Eleonora, Elif) B=2.0: enemy Inf killed min/max 0.1921/0.2408 (captains+Mia 0.0978/0.1201); total killed min 0.2095; model time min/max 14.62/26.89 (captains+Mia 7.40/13.74)
- only_off (Mia, Ligeia, Hervor, Seo-yoon) B=1.5: enemy Inf killed min/max 0.2013/0.2530 (captains+Mia 0.1126/0.1392); total killed min 0.2192; model time min/max 8.66/15.79 (captains+Mia 8.58/15.85)
- only_off (Mia, Ligeia, Hervor, Seo-yoon) B=2.0: enemy Inf killed min/max 0.1753/0.2174 (captains+Mia 0.0978/0.1201); total killed min 0.1908; model time min/max 7.44/13.71 (captains+Mia 7.40/13.74)

**Primary four (robust, both scopes): Mia, Gisela, Eleonora, Ligeia** — robust gain divisor +0.678 / signed +0.860 (robust value -1.647; captains-only -2.325)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Mia | 50% per attack: struck target +50% damage taken | fixed | fixed | +0.157 / +0.157 |
| Gisela | Defense +30% Inf | +0.235 | +0.425 | +0.235 / +0.425 |
| Eleonora | Health +25% all | +0.221 | +0.221 | +0.222 / +0.222 |
| Ligeia | enemy Defense -25% | +0.221 | +0.212 | +0.222 / +0.213 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.006 / +0.006
- Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.006 / +0.015
- Eleonora -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.003 / -0.031
- Ligeia -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.003 / -0.021
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): -0.008 / -0.197
- Gisela -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.016 / -0.234

- primary_stack: Mia, Eleonora, Ligeia, Elif — gain div +0.673 / signed +0.633

- primary_side: Mia, Gisela, Eleonora, Ligeia — gain div +0.678 / signed +0.860

- open_tier: Mia, Gisela, Reina, Eleonora — gain div +0.684 / signed +0.875

- signed_objective: Mia, Gisela, Gregory, Philly — gain div +0.594 / signed +0.931

- only_def: Mia, Gisela, Eleonora, Elif — gain div +0.675 / signed +0.839

- only_off: Mia, Ligeia, Hervor, Seo-yoon — gain div +0.584 / signed +0.629

### Single flags (singles_S4_dominic0.6.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 6-1-3|B1.5 | gar 5-1-4|side own 6-1-3|B1.5 | gar 4-0-6|stack own 6-1-3|B1.5 | gar 4-0-6|side own 6-1-3|B1.5 | gar 5-2-3|stack own 6-1-3|B1.5 | gar 5-2-3|side own 6-1-3|B1.5 | gar 5-1-4|stack own 6-1-3|B2.0 | gar 5-1-4|side own 6-1-3|B2.0 | gar 4-0-6|stack own 6-1-3|B2.0 | gar 4-0-6|side own 6-1-3|B2.0 | gar 5-2-3|stack own 6-1-3|B2.0 | gar 5-2-3|side own 6-1-3|B2.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.235** | +0.425 | +0.228 | +0.220 | +0.249 | +0.234 | +0.214 | +0.196 | +0.227 | +0.221 | +0.247 | +0.235 | +0.213 | +0.197 |
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.228** | +0.228 | +0.227 | +0.227 | +0.228 | +0.226 | +0.227 | +0.227 | +0.226 | +0.227 | +0.227 | +0.228 | +0.226 | +0.227 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.222** | +0.222 | +0.225 | +0.222 | +0.226 | +0.221 | +0.226 | +0.222 | +0.225 | +0.222 | +0.225 | +0.222 | +0.225 | +0.222 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.222** | +0.213 | +0.225 | +0.222 | +0.226 | +0.221 | +0.226 | +0.222 | +0.225 | +0.222 | +0.225 | +0.222 | +0.225 | +0.222 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.219** | +0.191 | +0.222 | +0.218 | +0.223 | +0.218 | +0.222 | +0.218 | +0.221 | +0.218 | +0.221 | +0.219 | +0.222 | +0.218 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.207** | +0.329 | +0.211 | +0.207 | +0.212 | +0.206 | +0.211 | +0.207 | +0.210 | +0.207 | +0.210 | +0.207 | +0.210 | +0.208 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.190** | +0.190 | +0.184 | +0.188 | +0.186 | +0.188 | +0.184 | +0.188 | +0.183 | +0.189 | +0.184 | +0.190 | +0.183 | +0.188 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.189** | +0.276 | +0.193 | +0.189 | +0.193 | +0.189 | +0.193 | +0.190 | +0.192 | +0.189 | +0.192 | +0.189 | +0.192 | +0.190 |
| Leth+25 Hank/Hervor/Blanchette (Hervor) | primary | **+0.182** | +0.182 | +0.184 | +0.181 | +0.185 | +0.181 | +0.185 | +0.181 | +0.183 | +0.181 | +0.183 | +0.182 | +0.184 | +0.182 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.182** | +0.235 | +0.184 | +0.181 | +0.185 | +0.181 | +0.185 | +0.181 | +0.183 | +0.181 | +0.183 | +0.182 | +0.184 | +0.182 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.182** | +0.174 | +0.184 | +0.181 | +0.185 | +0.181 | +0.185 | +0.181 | +0.183 | +0.181 | +0.183 | +0.182 | +0.184 | +0.182 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.179** | +0.150 | +0.182 | +0.178 | +0.182 | +0.178 | +0.182 | +0.178 | +0.181 | +0.178 | +0.181 | +0.179 | +0.181 | +0.178 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.179** | +0.150 | +0.182 | +0.178 | +0.182 | +0.178 | +0.182 | +0.178 | +0.181 | +0.178 | +0.181 | +0.179 | +0.181 | +0.178 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.165** | +0.166 | +0.173 | +0.169 | +0.169 | +0.165 | +0.175 | +0.172 | +0.172 | +0.169 | +0.168 | +0.165 | +0.174 | +0.172 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.163** | +0.164 | +0.166 | +0.163 | +0.167 | +0.163 | +0.166 | +0.163 | +0.165 | +0.163 | +0.165 | +0.163 | +0.166 | +0.164 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.162** | +0.162 | +0.164 | +0.163 | +0.165 | +0.162 | +0.165 | +0.163 | +0.164 | +0.163 | +0.164 | +0.162 | +0.164 | +0.163 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.159** | +0.159 | +0.165 | +0.159 | +0.165 | +0.158 | +0.165 | +0.160 | +0.164 | +0.159 | +0.163 | +0.159 | +0.164 | +0.160 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.159** | +0.159 | +0.154 | +0.149 | +0.168 | +0.158 | +0.146 | +0.134 | +0.154 | +0.149 | +0.166 | +0.159 | +0.146 | +0.134 |
| Mia/Flora per-attack +50% p0.5 (Flora) | primary | **+0.157** | +0.157 | +0.156 | +0.156 | +0.157 | +0.156 | +0.155 | +0.156 | +0.155 | +0.157 | +0.156 | +0.157 | +0.155 | +0.156 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.157** | +0.157 | +0.156 | +0.156 | +0.157 | +0.156 | +0.155 | +0.156 | +0.155 | +0.157 | +0.156 | +0.157 | +0.155 | +0.156 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.148** | +0.148 | +0.150 | +0.147 | +0.151 | +0.147 | +0.150 | +0.147 | +0.149 | +0.148 | +0.149 | +0.148 | +0.150 | +0.148 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.146** | +0.146 | +0.148 | +0.146 | +0.148 | +0.145 | +0.148 | +0.147 | +0.147 | +0.146 | +0.147 | +0.146 | +0.148 | +0.147 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.129** | +0.129 | +0.134 | +0.129 | +0.134 | +0.128 | +0.134 | +0.130 | +0.133 | +0.130 | +0.133 | +0.129 | +0.134 | +0.130 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.129** | +0.129 | +0.134 | +0.129 | +0.134 | +0.128 | +0.134 | +0.130 | +0.133 | +0.130 | +0.133 | +0.129 | +0.134 | +0.130 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.126** | +0.126 | +0.131 | +0.126 | +0.131 | +0.126 | +0.131 | +0.127 | +0.130 | +0.127 | +0.130 | +0.126 | +0.131 | +0.127 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.119** | +0.120 | +0.121 | +0.120 | +0.121 | +0.119 | +0.122 | +0.120 | +0.121 | +0.119 | +0.120 | +0.119 | +0.121 | +0.120 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.115** | +0.114 | +0.113 | +0.108 | +0.121 | +0.114 | +0.108 | +0.099 | +0.112 | +0.108 | +0.120 | +0.115 | +0.108 | +0.099 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.099** | +0.101 | +0.104 | +0.107 | +0.096 | +0.098 | +0.108 | +0.119 | +0.104 | +0.107 | +0.095 | +0.099 | +0.108 | +0.119 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.072** | +0.071 | +0.125 | +0.079 | +0.115 | +0.071 | +0.129 | +0.090 | +0.124 | +0.079 | +0.115 | +0.072 | +0.129 | +0.090 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.043** | +0.043 | +0.072 | +0.050 | +0.068 | +0.042 | +0.075 | +0.055 | +0.072 | +0.050 | +0.067 | +0.043 | +0.075 | +0.056 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.034** | +0.034 | +0.056 | +0.044 | +0.044 | +0.034 | +0.063 | +0.058 | +0.055 | +0.043 | +0.043 | +0.034 | +0.063 | +0.057 |

## S4|dominic0.0

Softener shape: **6-1-3** (history ['6-1-3']); captains+Mia sweep top: 6-1-3 -2.371, 5-1-4 -2.379, 7-1-2 -2.445, 5-2-3 -2.458, 4-1-5 -2.459

- final (Mia, Gisela, Eleonora, Ligeia) B=1.5: enemy Inf killed min/max 0.2112/0.2605 (captains+Mia 0.1076/0.1291); total killed min 0.2312; model time min/max 13.64/24.90 (captains+Mia 8.57/15.86)
- final (Mia, Gisela, Eleonora, Ligeia) B=2.0: enemy Inf killed min/max 0.1835/0.2237 (captains+Mia 0.0934/0.1113); total killed min 0.2014; model time min/max 11.73/21.62 (captains+Mia 7.40/13.75)
- only_def (Mia, Gisela, Eleonora, Elif) B=1.5: enemy Inf killed min/max 0.2106/0.2597 (captains+Mia 0.1076/0.1291); total killed min 0.2306; model time min/max 17.00/30.99 (captains+Mia 8.57/15.86)
- only_def (Mia, Gisela, Eleonora, Elif) B=2.0: enemy Inf killed min/max 0.1830/0.2230 (captains+Mia 0.0934/0.1113); total killed min 0.2008; model time min/max 14.61/26.91 (captains+Mia 7.40/13.75)
- only_off (Mia, Ligeia, Hervor, Seo-yoon) B=1.5: enemy Inf killed min/max 0.1924/0.2346 (captains+Mia 0.1076/0.1291); total killed min 0.2103; model time min/max 8.65/15.81 (captains+Mia 8.57/15.86)
- only_off (Mia, Ligeia, Hervor, Seo-yoon) B=2.0: enemy Inf killed min/max 0.1675/0.2016 (captains+Mia 0.0934/0.1113); total killed min 0.1831; model time min/max 7.44/13.73 (captains+Mia 7.40/13.75)

**Primary four (robust, both scopes): Mia, Gisela, Eleonora, Ligeia** — robust gain divisor +0.675 / signed +0.816 (robust value -1.695; captains-only -2.371)

| member | Skill-1 @L5 (as modelled) | marginal div | marginal signed | single-flag div / signed |
|---|---|---|---|---|
| Mia | 50% per attack: struck target +50% damage taken | fixed | fixed | +0.164 / +0.164 |
| Gisela | Defense +30% Inf | +0.232 | +0.381 | +0.225 / +0.376 |
| Eleonora | Health +25% all | +0.225 | +0.225 | +0.222 / +0.222 |
| Ligeia | enemy Defense -25% | +0.225 | +0.215 | +0.222 / +0.213 |

Swaps within 0.025 of the four (divisor delta / signed delta; positive = the swap is better):

- Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.017 / +0.020
- Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.017 / +0.030
- Gisela -> Reina [Reina normal +30 (own pool, OPEN)] (OPEN): +0.005 / -0.144
- Eleonora -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.003 / -0.032
- Ligeia -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.003 / -0.022
- Gisela -> Elif [en-Atk-25 Elif/Ursar] (primary): -0.013 / -0.190
- Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] (primary): -0.025 / -0.053

- primary_stack: Mia, Eleonora, Ligeia, Elif — gain div +0.672 / signed +0.633

- primary_side: Mia, Gisela, Eleonora, Ligeia — gain div +0.678 / signed +0.859

- open_tier: Mia, Reina, Gisela, Eleonora — gain div +0.693 / signed +0.846

- signed_objective: Mia, Gisela, Gregory, Philly — gain div +0.594 / signed +0.910

- only_def: Mia, Gisela, Eleonora, Elif — gain div +0.672 / signed +0.794

- only_off: Mia, Ligeia, Hervor, Seo-yoon — gain div +0.584 / signed +0.629

### Single flags (singles_S4_dominic0.0.csv)

| flag (hero) | tier | robust div | robust signed | gar 5-1-4|stack own 6-1-3|B1.5 | gar 5-1-4|side own 6-1-3|B1.5 | gar 4-0-6|stack own 6-1-3|B1.5 | gar 4-0-6|side own 6-1-3|B1.5 | gar 5-2-3|stack own 6-1-3|B1.5 | gar 5-2-3|side own 6-1-3|B1.5 | gar 5-1-4|stack own 6-1-3|B2.0 | gar 5-1-4|side own 6-1-3|B2.0 | gar 4-0-6|stack own 6-1-3|B2.0 | gar 4-0-6|side own 6-1-3|B2.0 | gar 5-2-3|stack own 6-1-3|B2.0 | gar 5-2-3|side own 6-1-3|B2.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reina normal +30 (own pool, OPEN) (Reina) | OPEN | **+0.237** | +0.238 | +0.244 | +0.238 | +0.244 | +0.236 | +0.245 | +0.239 | +0.243 | +0.238 | +0.242 | +0.237 | +0.244 | +0.240 |
| Inf Def+30 Gisela/Gatot (Gisela) | primary | **+0.225** | +0.376 | +0.225 | +0.218 | +0.247 | +0.234 | +0.210 | +0.191 | +0.224 | +0.219 | +0.246 | +0.235 | +0.209 | +0.192 |
| HP+25 Eleonora/Patrick/Seigel (Eleonora) | primary | **+0.222** | +0.222 | +0.225 | +0.222 | +0.226 | +0.221 | +0.226 | +0.222 | +0.225 | +0.222 | +0.225 | +0.222 | +0.225 | +0.222 |
| en-Def-25 Ligeia/Hendrik/Estrella (Ligeia) | primary | **+0.222** | +0.213 | +0.225 | +0.222 | +0.226 | +0.221 | +0.226 | +0.222 | +0.225 | +0.222 | +0.225 | +0.222 | +0.225 | +0.222 |
| en-Atk-25 Elif/Ursar (Elif) | primary | **+0.219** | +0.192 | +0.222 | +0.218 | +0.222 | +0.218 | +0.222 | +0.218 | +0.222 | +0.218 | +0.222 | +0.219 | +0.222 | +0.218 |
| Atk+15 Def+10 Gregory/Philly (Gregory) | primary | **+0.207** | +0.329 | +0.211 | +0.207 | +0.211 | +0.207 | +0.211 | +0.207 | +0.210 | +0.208 | +0.210 | +0.207 | +0.210 | +0.208 |
| Nora (I+M DT-15, DD+15) (Nora) | primary | **+0.193** | +0.194 | +0.190 | +0.192 | +0.191 | +0.192 | +0.190 | +0.192 | +0.190 | +0.193 | +0.190 | +0.193 | +0.190 | +0.193 |
| Zinman Def+10 HP+10 (Zinman) | primary | **+0.189** | +0.277 | +0.193 | +0.190 | +0.193 | +0.189 | +0.193 | +0.189 | +0.192 | +0.190 | +0.192 | +0.189 | +0.192 | +0.190 |
| Leth+25 Hank/Hervor/Blanchette (Hervor) | primary | **+0.182** | +0.182 | +0.184 | +0.181 | +0.185 | +0.181 | +0.184 | +0.181 | +0.183 | +0.182 | +0.184 | +0.182 | +0.184 | +0.182 |
| Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca (Seo-yoon) | primary | **+0.182** | +0.235 | +0.184 | +0.181 | +0.185 | +0.181 | +0.184 | +0.181 | +0.183 | +0.182 | +0.184 | +0.182 | +0.184 | +0.182 |
| en-Leth-20 Cara/Lloyd/Fred (Cara) | primary | **+0.182** | +0.174 | +0.184 | +0.181 | +0.185 | +0.181 | +0.184 | +0.181 | +0.183 | +0.182 | +0.184 | +0.182 | +0.184 | +0.182 |
| en-Atk-20 Ling Xue/Vulcanus/Freya (Ling Xue) | primary | **+0.179** | +0.150 | +0.182 | +0.178 | +0.182 | +0.179 | +0.182 | +0.178 | +0.181 | +0.178 | +0.181 | +0.179 | +0.181 | +0.178 |
| Logan en-Atk-20 (OPEN) (Logan) | OPEN | **+0.179** | +0.150 | +0.182 | +0.178 | +0.182 | +0.179 | +0.182 | +0.178 | +0.181 | +0.178 | +0.181 | +0.179 | +0.181 | +0.178 |
| Reina normal +30 (pooled with DD) (Reina) | primary | **+0.169** | +0.170 | +0.177 | +0.171 | +0.176 | +0.169 | +0.178 | +0.172 | +0.177 | +0.171 | +0.175 | +0.169 | +0.177 | +0.173 |
| en-DD-20 Lumak Bokan/Xura (catalog) (Lumak Bokan) | primary | **+0.165** | +0.166 | +0.173 | +0.169 | +0.169 | +0.165 | +0.175 | +0.172 | +0.173 | +0.169 | +0.168 | +0.165 | +0.174 | +0.173 |
| Mia/Flora per-attack +50% p0.5 (Flora) | primary | **+0.164** | +0.164 | +0.168 | +0.164 | +0.167 | +0.163 | +0.168 | +0.164 | +0.168 | +0.164 | +0.167 | +0.164 | +0.168 | +0.165 |
| Wayne extra attack every 4t (OPEN) (Wayne) | OPEN | **+0.164** | +0.164 | +0.168 | +0.164 | +0.167 | +0.163 | +0.168 | +0.164 | +0.168 | +0.164 | +0.167 | +0.164 | +0.168 | +0.165 |
| Gwen target +25 (all-enemy, OPEN) (Gwen) | OPEN | **+0.164** | +0.164 | +0.166 | +0.164 | +0.167 | +0.163 | +0.166 | +0.163 | +0.165 | +0.164 | +0.166 | +0.164 | +0.166 | +0.164 |
| Wu Ming Inf DT-25 (Wu Ming) | primary | **+0.158** | +0.156 | +0.152 | +0.147 | +0.167 | +0.158 | +0.143 | +0.130 | +0.152 | +0.148 | +0.166 | +0.158 | +0.143 | +0.131 |
| DD+25 Jessie/Jasser/Jeronimo (Jessie) | primary | **+0.158** | +0.158 | +0.163 | +0.158 | +0.163 | +0.157 | +0.163 | +0.159 | +0.162 | +0.159 | +0.162 | +0.158 | +0.163 | +0.159 |
| Alonso Leth+50 40%/turn (Alonso) | primary | **+0.148** | +0.148 | +0.150 | +0.148 | +0.150 | +0.147 | +0.150 | +0.147 | +0.150 | +0.148 | +0.149 | +0.148 | +0.150 | +0.148 |
| DT-20 Karol/Sergey/Bahiti (= Xura wording) (Karol) | primary | **+0.146** | +0.146 | +0.148 | +0.146 | +0.148 | +0.145 | +0.148 | +0.147 | +0.148 | +0.146 | +0.147 | +0.146 | +0.148 | +0.147 |
| DD+20 Sonya/Dominic/Aisling (Sonya) | primary | **+0.128** | +0.128 | +0.132 | +0.129 | +0.132 | +0.128 | +0.132 | +0.129 | +0.132 | +0.129 | +0.131 | +0.128 | +0.132 | +0.129 |
| Lynn DD+50 40%/turn (Lynn) | primary | **+0.128** | +0.128 | +0.132 | +0.129 | +0.132 | +0.128 | +0.132 | +0.129 | +0.132 | +0.129 | +0.131 | +0.128 | +0.132 | +0.129 |
| Greg DD+40 3t on 20%/turn (Greg) | primary | **+0.125** | +0.125 | +0.129 | +0.126 | +0.129 | +0.125 | +0.129 | +0.126 | +0.129 | +0.126 | +0.128 | +0.125 | +0.129 | +0.126 |
| DT-50 40%/turn Hector/Molly/Natalia (Hector) | primary | **+0.119** | +0.120 | +0.121 | +0.120 | +0.121 | +0.119 | +0.122 | +0.120 | +0.121 | +0.120 | +0.120 | +0.119 | +0.121 | +0.120 |
| Ahmose S1 (DT 2-in-5, pause) (Ahmose) | primary | **+0.113** | +0.112 | +0.109 | +0.106 | +0.118 | +0.113 | +0.104 | +0.095 | +0.109 | +0.106 | +0.117 | +0.113 | +0.104 | +0.095 |
| Flint Inf DD+100 (OPEN) (Flint) | OPEN | **+0.103** | +0.106 | +0.112 | +0.112 | +0.103 | +0.103 | +0.117 | +0.126 | +0.112 | +0.113 | +0.103 | +0.103 | +0.117 | +0.126 |
| Renee Lancer +200% every 2t (OPEN) (Renee) | OPEN | **+0.075** | +0.075 | +0.135 | +0.083 | +0.123 | +0.075 | +0.140 | +0.095 | +0.134 | +0.083 | +0.123 | +0.075 | +0.140 | +0.095 |
| Gordon Lancer +100%/2 + poison (OPEN) (Gordon) | OPEN | **+0.045** | +0.045 | +0.078 | +0.052 | +0.072 | +0.044 | +0.080 | +0.058 | +0.077 | +0.052 | +0.071 | +0.045 | +0.080 | +0.058 |
| Edith (Lan DD+20, MM DT-20) (Edith) | primary | **+0.028** | +0.028 | +0.048 | +0.038 | +0.034 | +0.028 | +0.055 | +0.052 | +0.047 | +0.038 | +0.034 | +0.028 | +0.055 | +0.052 |

## Formation sweeps (noproc)

| sweep (set / four / scope) | top shapes (robust ln B) | named shapes |
|---|---|---|
| S1|dominic0.6|final|both | 5-3-2 -0.191, 6-2-2 -0.204, 5-2-3 -0.209, 4-4-2 -0.218, 6-3-1 -0.221 | 5-1-4 -0.227, 4-3-3 -0.235, 5-2-3 -0.209, 6-4-0 -0.254 |
| S1|dominic0.6|final|stack | 5-2-3 -0.157, 6-1-3 -0.182, 5-3-2 -0.185, 5-1-4 -0.194, 4-3-3 -0.197 | 5-1-4 -0.194, 4-3-3 -0.197, 5-2-3 -0.157, 6-4-0 -0.254 |
| S1|dominic0.6|final|side | 5-5-0 -0.146, 6-4-0 -0.151, 5-4-1 -0.170, 4-6-0 -0.176, 6-3-1 -0.178 | 5-1-4 -0.227, 4-3-3 -0.235, 5-2-3 -0.209, 6-4-0 -0.151 |
| S1|dominic0.6|captains|both | 5-3-2 -0.750, 6-3-1 -0.763, 6-2-2 -0.763, 5-2-3 -0.766, 4-4-2 -0.769 | 5-1-4 -0.781, 4-3-3 -0.785, 5-2-3 -0.766, 6-4-0 -0.811 |
| S1|dominic0.6|captains|stack | 5-2-3 -0.704, 5-3-2 -0.713, 6-1-3 -0.720, 6-2-2 -0.725, 5-1-4 -0.744 | 5-1-4 -0.744, 4-3-3 -0.746, 5-2-3 -0.704, 6-4-0 -0.811 |
| S1|dominic0.6|captains|side | 5-5-0 -0.708, 6-4-0 -0.719, 4-6-0 -0.730, 5-4-1 -0.730, 6-3-1 -0.744 | 5-1-4 -0.781, 4-3-3 -0.785, 5-2-3 -0.766, 6-4-0 -0.719 |
| S2|dominic0.6|final|both | 5-1-4 -0.268, 5-2-3 -0.274, 5-3-2 -0.284, 6-2-2 -0.289, 6-1-3 -0.289 | 5-1-4 -0.268, 4-3-3 -0.323, 5-2-3 -0.274, 6-4-0 -0.406 |
| S2|dominic0.6|final|stack | 5-2-3 -0.232, 6-1-3 -0.234, 5-1-4 -0.248, 5-3-2 -0.281, 6-2-2 -0.283 | 5-1-4 -0.248, 4-3-3 -0.284, 5-2-3 -0.232, 6-4-0 -0.406 |
| S2|dominic0.6|final|side | 5-1-4 -0.268, 5-2-3 -0.274, 6-3-1 -0.280, 5-3-2 -0.284, 6-4-0 -0.289 | 5-1-4 -0.268, 4-3-3 -0.323, 5-2-3 -0.274, 6-4-0 -0.289 |
| S2|dominic0.6|captains|both | 5-1-4 -0.843, 6-1-3 -0.849, 6-2-2 -0.853, 5-2-3 -0.854, 5-3-2 -0.864 | 5-1-4 -0.843, 4-3-3 -0.896, 5-2-3 -0.854, 6-4-0 -0.977 |
| S2|dominic0.6|captains|stack | 6-1-3 -0.794, 5-2-3 -0.798, 6-2-2 -0.817, 5-1-4 -0.820, 5-3-2 -0.821 | 5-1-4 -0.820, 4-3-3 -0.855, 5-2-3 -0.798, 6-4-0 -0.977 |
| S2|dominic0.6|captains|side | 5-1-4 -0.843, 6-1-3 -0.849, 6-2-2 -0.853, 5-2-3 -0.854, 5-3-2 -0.864 | 5-1-4 -0.843, 4-3-3 -0.896, 5-2-3 -0.854, 6-4-0 -0.874 |
| S2|dominic0.0|final|both | 5-1-4 -0.308, 5-2-3 -0.338, 6-1-3 -0.346, 4-2-4 -0.366, 4-1-5 -0.366 | 5-1-4 -0.308, 4-3-3 -0.405, 5-2-3 -0.338, 6-4-0 -0.520 |
| S2|dominic0.0|final|stack | 6-1-3 -0.305, 5-1-4 -0.308, 5-2-3 -0.317, 4-2-4 -0.359, 4-1-5 -0.366 | 5-1-4 -0.308, 4-3-3 -0.374, 5-2-3 -0.317, 6-4-0 -0.520 |
| S2|dominic0.0|final|side | 5-1-4 -0.301, 4-1-5 -0.330, 5-2-3 -0.338, 6-1-3 -0.346, 4-2-4 -0.366 | 5-1-4 -0.301, 4-3-3 -0.405, 5-2-3 -0.338, 6-4-0 -0.462 |
| S2|dominic0.0|captains|both | 5-1-4 -0.877, 6-1-3 -0.891, 5-2-3 -0.916, 4-2-4 -0.937, 4-1-5 -0.938 | 5-1-4 -0.877, 4-3-3 -0.975, 5-2-3 -0.916, 6-4-0 -1.089 |
| S2|dominic0.0|captains|stack | 6-1-3 -0.862, 5-1-4 -0.877, 5-2-3 -0.880, 6-2-2 -0.923, 4-2-4 -0.930 | 5-1-4 -0.877, 4-3-3 -0.943, 5-2-3 -0.880, 6-4-0 -1.089 |
| S2|dominic0.0|captains|side | 5-1-4 -0.872, 6-1-3 -0.891, 4-1-5 -0.901, 5-2-3 -0.916, 4-2-4 -0.937 | 5-1-4 -0.872, 4-3-3 -0.975, 5-2-3 -0.916, 6-4-0 -1.048 |
| S3|dominic0.6|final|stack | 5-1-4 +0.208, 6-1-3 +0.207, 5-2-3 +0.189, 4-2-4 +0.151, 4-1-5 +0.149 | 5-1-4 +0.208, 4-0-6 +0.069, 6-4-0 -0.165 |
| S3|dominic0.6|final|side | 5-0-5 +0.274, 4-0-6 +0.268, 4-1-5 +0.225, 6-0-4 +0.223, 5-1-4 +0.211 | 5-1-4 +0.211, 4-0-6 +0.268, 6-4-0 -0.129 |
| S3|dominic0.6|captains|stack | 5-1-4 -0.334, 6-1-3 -0.336, 5-2-3 -0.345, 4-2-4 -0.382, 4-1-5 -0.394 | 5-1-4 -0.334, 4-0-6 -0.493, 6-4-0 -0.638 |
| S3|dominic0.6|captains|side | 5-0-5 -0.290, 4-0-6 -0.294, 4-1-5 -0.327, 5-1-4 -0.340, 6-0-4 -0.344 | 5-1-4 -0.340, 4-0-6 -0.294, 6-4-0 -0.591 |

## 4-3-3 check (noproc)

| case | robust ln B div | signed | gain div | better swaps at that shape |
|---|---|---|---|---|
| S1|dominic0.6|5-1-4|final | -0.227 | -0.190 | +0.554 |  |
| S1|dominic0.6|5-1-4|baseline | -0.242 | -0.232 | +0.539 | Gregory->Gisela +0.015; Philly->Gisela +0.015; Gregory->Nora +0.002 |
| S1|dominic0.6|5-1-4|captains | -0.781 | -0.950 |  |  |
| S1|dominic0.6|4-3-3|final | -0.235 | -0.198 | +0.550 |  |
| S1|dominic0.6|4-3-3|baseline | -0.243 | -0.233 | +0.543 | Gregory->Gisela +0.007; Philly->Gisela +0.007 |
| S1|dominic0.6|4-3-3|captains | -0.785 | -0.955 |  |  |
| S2|dominic0.6|5-1-4|final | -0.268 | -0.321 | +0.575 |  |
| S2|dominic0.6|5-1-4|baseline | -0.280 | -0.362 | +0.562 | Gregory->Gisela +0.012; Philly->Gisela +0.012 |
| S2|dominic0.6|5-1-4|captains | -0.843 | -1.067 |  |  |
| S2|dominic0.6|4-3-3|final | -0.323 | -0.375 | +0.573 |  |
| S2|dominic0.6|4-3-3|baseline | -0.333 | -0.415 | +0.562 | Gregory->Gisela +0.010; Philly->Gisela +0.010 |
| S2|dominic0.6|4-3-3|captains | -0.896 | -1.121 |  |  |
| S2|dominic0.0|5-1-4|final | -0.308 | -0.367 | +0.569 |  |
| S2|dominic0.0|5-1-4|baseline | -0.314 | -0.397 | +0.563 | Gregory->Gisela +0.006; Philly->Gisela +0.006 |
| S2|dominic0.0|5-1-4|captains | -0.877 | -1.101 |  |  |
| S2|dominic0.0|4-3-3|final | -0.405 | -0.458 | +0.570 |  |
| S2|dominic0.0|4-3-3|baseline | -0.413 | -0.495 | +0.562 | Gregory->Gisela +0.008; Philly->Gisela +0.008 |
| S2|dominic0.0|4-3-3|captains | -0.975 | -1.201 |  |  |

## Two-rally wind-down at B = 1.5 (noproc)

| set | four | garrison | scope | reading | garrison left after rally 1 / rally 2 | wiped? |
|---|---|---|---|---|---|---|
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 5-1-4 | stack | divisor | 0.745 / 0.466 | no |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 5-1-4 | stack | signed | 0.729 / 0.430 | no |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 5-1-4 | side | divisor | 0.747 / 0.503 | no |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 5-1-4 | side | signed | 0.733 / 0.475 | no |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 4-0-6 | stack | divisor | 0.721 / 0.000 | yes |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 4-0-6 | stack | signed | 0.700 / 0.000 | yes |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 4-0-6 | side | divisor | 0.790 / 0.590 | no |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 4-0-6 | side | signed | 0.777 / 0.563 | no |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 5-2-3 | stack | divisor | 0.745 / 0.464 | no |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 5-2-3 | stack | signed | 0.731 / 0.431 | no |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 5-2-3 | side | divisor | 0.736 / 0.479 | no |
| S1|dominic0.6 | final (Gisela, Jessie, Ligeia, Gregory) | 5-2-3 | side | signed | 0.724 / 0.455 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-1-4 | stack | divisor | 0.751 / 0.480 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-1-4 | stack | signed | 0.749 / 0.474 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-1-4 | side | divisor | 0.752 / 0.512 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-1-4 | side | signed | 0.750 / 0.507 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 4-0-6 | stack | divisor | 0.731 / 0.000 | yes |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 4-0-6 | stack | signed | 0.728 / 0.000 | yes |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 4-0-6 | side | divisor | 0.796 / 0.600 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 4-0-6 | side | signed | 0.793 / 0.595 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-2-3 | stack | divisor | 0.750 / 0.475 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-2-3 | stack | signed | 0.748 / 0.468 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-2-3 | side | divisor | 0.738 / 0.482 | no |
| S1|dominic0.6 | baseline (Gregory, Philly, Jessie, Ligeia) | 5-2-3 | side | signed | 0.736 / 0.477 | no |
| S1|dominic0.6 | captains () | 5-1-4 | stack | divisor | 0.892 / 0.780 | no |
| S1|dominic0.6 | captains () | 5-1-4 | stack | signed | 0.917 / 0.831 | no |
| S1|dominic0.6 | captains () | 5-1-4 | side | divisor | 0.889 / 0.780 | no |
| S1|dominic0.6 | captains () | 5-1-4 | side | signed | 0.915 / 0.829 | no |
| S1|dominic0.6 | captains () | 4-0-6 | stack | divisor | 0.883 / 0.762 | no |
| S1|dominic0.6 | captains () | 4-0-6 | stack | signed | 0.910 / 0.818 | no |
| S1|dominic0.6 | captains () | 4-0-6 | side | divisor | 0.908 / 0.818 | no |
| S1|dominic0.6 | captains () | 4-0-6 | side | signed | 0.929 / 0.859 | no |
| S1|dominic0.6 | captains () | 5-2-3 | stack | divisor | 0.892 / 0.780 | no |
| S1|dominic0.6 | captains () | 5-2-3 | stack | signed | 0.917 / 0.831 | no |
| S1|dominic0.6 | captains () | 5-2-3 | side | divisor | 0.884 / 0.768 | no |
| S1|dominic0.6 | captains () | 5-2-3 | side | signed | 0.910 / 0.820 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 5-1-4 | stack | divisor | 0.771 / 0.525 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 5-1-4 | stack | signed | 0.788 / 0.562 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 5-1-4 | side | divisor | 0.766 / 0.541 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 5-1-4 | side | signed | 0.784 / 0.574 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 4-0-6 | stack | divisor | 0.749 / 0.172 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 4-0-6 | stack | signed | 0.766 / 0.435 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 4-0-6 | side | divisor | 0.805 / 0.619 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 4-0-6 | side | signed | 0.818 / 0.643 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 5-2-3 | stack | divisor | 0.772 / 0.525 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 5-2-3 | stack | signed | 0.790 / 0.566 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 5-2-3 | side | divisor | 0.756 / 0.520 | no |
| S2|dominic0.6 | final (Gisela, Ligeia, Hank, Gregory) | 5-2-3 | side | signed | 0.777 / 0.560 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | stack | divisor | 0.777 / 0.538 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | stack | signed | 0.803 / 0.595 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | side | divisor | 0.771 / 0.549 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | side | signed | 0.797 / 0.600 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | stack | divisor | 0.758 / 0.322 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | stack | signed | 0.787 / 0.558 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | side | divisor | 0.810 / 0.628 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | side | signed | 0.832 / 0.670 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | stack | divisor | 0.776 / 0.535 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | stack | signed | 0.803 / 0.593 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | side | divisor | 0.758 / 0.524 | no |
| S2|dominic0.6 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | side | signed | 0.786 / 0.577 | no |
| S2|dominic0.6 | captains () | 5-1-4 | stack | divisor | 0.906 / 0.809 | no |
| S2|dominic0.6 | captains () | 5-1-4 | stack | signed | 0.933 / 0.865 | no |
| S2|dominic0.6 | captains () | 5-1-4 | side | divisor | 0.901 / 0.802 | no |
| S2|dominic0.6 | captains () | 5-1-4 | side | signed | 0.929 / 0.859 | no |
| S2|dominic0.6 | captains () | 4-0-6 | stack | divisor | 0.898 / 0.793 | no |
| S2|dominic0.6 | captains () | 4-0-6 | stack | signed | 0.927 / 0.853 | no |
| S2|dominic0.6 | captains () | 4-0-6 | side | divisor | 0.918 / 0.836 | no |
| S2|dominic0.6 | captains () | 4-0-6 | side | signed | 0.941 / 0.883 | no |
| S2|dominic0.6 | captains () | 5-2-3 | stack | divisor | 0.905 / 0.808 | no |
| S2|dominic0.6 | captains () | 5-2-3 | stack | signed | 0.933 / 0.864 | no |
| S2|dominic0.6 | captains () | 5-2-3 | side | divisor | 0.896 / 0.792 | no |
| S2|dominic0.6 | captains () | 5-2-3 | side | signed | 0.926 / 0.851 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 5-1-4 | stack | divisor | 0.788 / 0.562 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 5-1-4 | stack | signed | 0.804 / 0.597 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 5-1-4 | side | divisor | 0.776 / 0.560 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 5-1-4 | side | signed | 0.793 / 0.592 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 4-0-6 | stack | divisor | 0.766 / 0.473 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 4-0-6 | stack | signed | 0.782 / 0.547 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 4-0-6 | side | divisor | 0.813 / 0.633 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 4-0-6 | side | signed | 0.826 / 0.657 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 5-2-3 | stack | divisor | 0.789 / 0.563 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 5-2-3 | stack | signed | 0.807 / 0.601 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 5-2-3 | side | divisor | 0.768 / 0.543 | no |
| S2|dominic0.0 | final (Hank, Ligeia, Gisela, Gregory) | 5-2-3 | side | signed | 0.788 / 0.582 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | stack | divisor | 0.793 / 0.573 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | stack | signed | 0.818 / 0.626 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | side | divisor | 0.780 / 0.567 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-1-4 | side | signed | 0.806 / 0.616 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | stack | divisor | 0.775 / 0.531 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | stack | signed | 0.802 / 0.590 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | side | divisor | 0.818 / 0.642 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 4-0-6 | side | signed | 0.839 / 0.682 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | stack | divisor | 0.793 / 0.571 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | stack | signed | 0.818 / 0.624 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | side | divisor | 0.770 / 0.545 | no |
| S2|dominic0.0 | baseline (Hank, Gregory, Ligeia, Philly) | 5-2-3 | side | signed | 0.796 / 0.597 | no |
| S2|dominic0.0 | captains () | 5-1-4 | stack | divisor | 0.912 / 0.823 | no |
| S2|dominic0.0 | captains () | 5-1-4 | stack | signed | 0.938 / 0.874 | no |
| S2|dominic0.0 | captains () | 5-1-4 | side | divisor | 0.905 / 0.811 | no |
| S2|dominic0.0 | captains () | 5-1-4 | side | signed | 0.932 / 0.865 | no |
| S2|dominic0.0 | captains () | 4-0-6 | stack | divisor | 0.905 / 0.807 | no |
| S2|dominic0.0 | captains () | 4-0-6 | stack | signed | 0.932 / 0.863 | no |
| S2|dominic0.0 | captains () | 4-0-6 | side | divisor | 0.921 / 0.843 | no |
| S2|dominic0.0 | captains () | 4-0-6 | side | signed | 0.944 / 0.887 | no |
| S2|dominic0.0 | captains () | 5-2-3 | stack | divisor | 0.912 / 0.823 | no |
| S2|dominic0.0 | captains () | 5-2-3 | stack | signed | 0.938 / 0.874 | no |
| S2|dominic0.0 | captains () | 5-2-3 | side | divisor | 0.901 / 0.802 | no |
| S2|dominic0.0 | captains () | 5-2-3 | side | signed | 0.929 / 0.858 | no |

## S3 garrison vs two sequential rallies at B = 1.0 (noproc)

| four | garrison shape | scope | rally | reading | garrison left after rally 1 / 2 | survives two? |
|---|---|---|---|---|---|---|
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | stack | R_S1@5-1-4 | divisor | 0.534 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | stack | R_S1@5-1-4 | signed | 0.460 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | stack | R_S1@4-3-3 | divisor | 0.500 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | stack | R_S1@4-3-3 | signed | 0.417 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | stack | R_S2@5-1-4 | divisor | 0.584 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | stack | R_S2@5-1-4 | signed | 0.584 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | stack | R_S2@5-2-3 | divisor | 0.548 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | stack | R_S2@5-2-3 | signed | 0.548 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | side | R_S1@5-1-4 | divisor | 0.643 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | side | R_S1@5-1-4 | signed | 0.594 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | side | R_S1@4-3-3 | divisor | 0.598 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | side | R_S1@4-3-3 | signed | 0.539 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | side | R_S2@5-1-4 | divisor | 0.669 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | side | R_S2@5-1-4 | signed | 0.669 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | side | R_S2@5-2-3 | divisor | 0.650 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | side | R_S2@5-2-3 | signed | 0.650 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | side | R_S1@5-1-4 | divisor | 0.559 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | side | R_S1@5-1-4 | signed | 0.498 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | side | R_S1@4-3-3 | divisor | 0.477 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | side | R_S1@4-3-3 | signed | 0.398 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | side | R_S2@5-1-4 | divisor | 0.592 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | side | R_S2@5-1-4 | signed | 0.592 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | side | R_S2@5-2-3 | divisor | 0.561 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 5-1-4 | side | R_S2@5-2-3 | signed | 0.562 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | stack | R_S1@5-1-4 | divisor | 0.462 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | stack | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | stack | R_S1@4-3-3 | divisor | 0.476 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | stack | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | stack | R_S2@5-1-4 | divisor | 0.558 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | stack | R_S2@5-1-4 | signed | 0.558 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | stack | R_S2@5-2-3 | divisor | 0.519 / 0.000 | NO (wiped) |
| final (Hank, Gregory, Nora, Philly) | 4-0-6 | stack | R_S2@5-2-3 | signed | 0.519 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S1@5-1-4 | divisor | 0.526 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S1@5-1-4 | signed | 0.521 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S1@4-3-3 | divisor | 0.489 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S1@4-3-3 | signed | 0.482 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S2@5-1-4 | divisor | 0.578 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S2@5-1-4 | signed | 0.630 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S2@5-2-3 | divisor | 0.540 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | stack | R_S2@5-2-3 | signed | 0.598 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S1@5-1-4 | divisor | 0.631 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S1@5-1-4 | signed | 0.626 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S1@4-3-3 | divisor | 0.579 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S1@4-3-3 | signed | 0.574 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S2@5-1-4 | divisor | 0.657 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S2@5-1-4 | signed | 0.696 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S2@5-2-3 | divisor | 0.636 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | side | R_S2@5-2-3 | signed | 0.677 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S1@5-1-4 | divisor | 0.550 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S1@5-1-4 | signed | 0.545 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S1@4-3-3 | divisor | 0.460 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S1@4-3-3 | signed | 0.454 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S2@5-1-4 | divisor | 0.584 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S2@5-1-4 | signed | 0.631 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S2@5-2-3 | divisor | 0.550 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 5-1-4 | side | R_S2@5-2-3 | signed | 0.602 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S1@5-1-4 | divisor | 0.353 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S1@5-1-4 | signed | 0.310 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S1@4-3-3 | divisor | 0.406 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S1@4-3-3 | signed | 0.368 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S2@5-1-4 | divisor | 0.539 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S2@5-1-4 | signed | 0.597 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S2@5-2-3 | divisor | 0.488 / 0.000 | NO (wiped) |
| baseline (Hank, Gregory, Philly, Ligeia) | 4-0-6 | stack | R_S2@5-2-3 | signed | 0.561 / 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S1@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S1@4-3-3 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S2@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S2@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S2@5-2-3 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | stack | R_S2@5-2-3 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S1@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S1@4-3-3 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S2@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S2@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S2@5-2-3 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | side | R_S2@5-2-3 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S1@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S1@4-3-3 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S2@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S2@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S2@5-2-3 | divisor | 0.000 | NO (wiped) |
| captains () | 5-1-4 | side | R_S2@5-2-3 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S1@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S1@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S1@4-3-3 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S1@4-3-3 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S2@5-1-4 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S2@5-1-4 | signed | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S2@5-2-3 | divisor | 0.000 | NO (wiped) |
| captains () | 4-0-6 | stack | R_S2@5-2-3 | signed | 0.000 | NO (wiped) |

## S4 then S1 at B = 1.5 (noproc)

| Dominic S2 | sequence | reading | garrison left at the end: worst (max) / best (min) over 3 shapes x 2 scopes | wiped in how many of 6 |
|---|---|---|---|---|
| 0.6 | S1 alone | divisor | 0.790 / 0.721 | 0 |
| 0.6 | S1 alone | signed | 0.777 / 0.700 | 0 |
| 0.6 | S1 + S1 | divisor | 0.590 / 0.000 | 1 |
| 0.6 | S1 + S1 | signed | 0.563 / 0.000 | 1 |
| 0.6 | S4 captains+Mia + S1 | divisor | 0.712 / 0.606 | 0 |
| 0.6 | S4 captains+Mia + S1 | signed | 0.720 / 0.616 | 0 |
| 0.6 | S4 final + S1 | divisor | 0.637 / 0.289 | 0 |
| 0.6 | S4 final + S1 | signed | 0.642 / 0.342 | 0 |
| 0.6 | S4 only-def + S1 | divisor | 0.638 / 0.295 | 0 |
| 0.6 | S4 only-def + S1 | signed | 0.645 / 0.372 | 0 |
| 0.6 | S4 only-off + S1 | divisor | 0.651 / 0.447 | 0 |
| 0.6 | S4 only-off + S1 | signed | 0.670 / 0.539 | 0 |
| 0.6 | S4 Mia+Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.699 / 0.584 | 0 |
| 0.6 | S4 Mia+Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.710 / 0.601 | 0 |
| 0.6 | S4 Mia+Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.701 / 0.589 | 0 |
| 0.6 | S4 Mia+Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.712 / 0.604 | 0 |
| 0.6 | S4 Mia+Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.698 / 0.584 | 0 |
| 0.6 | S4 Mia+Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.709 / 0.600 | 0 |
| 0.6 | S4 Mia+Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.692 / 0.575 | 0 |
| 0.6 | S4 Mia+Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.705 / 0.594 | 0 |
| 0.6 | S4 Mia+Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.697 / 0.582 | 0 |
| 0.6 | S4 Mia+Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.708 / 0.599 | 0 |
| 0.6 | S4 Mia+Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.697 / 0.582 | 0 |
| 0.6 | S4 Mia+Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.704 / 0.593 | 0 |
| 0.6 | S4 Mia+Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.694 / 0.578 | 0 |
| 0.6 | S4 Mia+Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.697 / 0.582 | 0 |
| 0.6 | S4 Mia+Gisela [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.692 / 0.572 | 0 |
| 0.6 | S4 Mia+Gisela [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.689 / 0.567 | 0 |
| 0.6 | S4 Mia+Eleonora [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.693 / 0.576 | 0 |
| 0.6 | S4 Mia+Eleonora [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.705 / 0.594 | 0 |
| 0.6 | S4 Mia+Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.696 / 0.581 | 0 |
| 0.6 | S4 Mia+Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.701 / 0.588 | 0 |
| 0.6 | S4 Mia+Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.700 / 0.587 | 0 |
| 0.6 | S4 Mia+Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.711 / 0.602 | 0 |
| 0.6 | S4 Mia+Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.699 / 0.584 | 0 |
| 0.6 | S4 Mia+Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.710 / 0.600 | 0 |
| 0.6 | S4 Mia+Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.702 / 0.591 | 0 |
| 0.6 | S4 Mia+Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.712 / 0.605 | 0 |
| 0.6 | S4 Mia+Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.703 / 0.590 | 0 |
| 0.6 | S4 Mia+Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.712 / 0.605 | 0 |
| 0.6 | S4 Mia+Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.709 / 0.598 | 0 |
| 0.6 | S4 Mia+Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.717 / 0.611 | 0 |
| 0.6 | S4 Mia+Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.697 / 0.583 | 0 |
| 0.6 | S4 Mia+Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.708 / 0.600 | 0 |
| 0.6 | S4 Mia+Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.697 / 0.582 | 0 |
| 0.6 | S4 Mia+Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.709 / 0.600 | 0 |
| 0.6 | S4 Mia+Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.693 / 0.577 | 0 |
| 0.6 | S4 Mia+Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.708 / 0.598 | 0 |
| 0.6 | S4 Mia+Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.697 / 0.582 | 0 |
| 0.6 | S4 Mia+Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.710 / 0.602 | 0 |
| 0.6 | S4 Mia+Ligeia [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.693 / 0.576 | 0 |
| 0.6 | S4 Mia+Ligeia [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.706 / 0.596 | 0 |
| 0.6 | S4 Mia+Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.698 / 0.584 | 0 |
| 0.6 | S4 Mia+Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.709 / 0.600 | 0 |
| 0.6 | S4 Mia+Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.700 / 0.589 | 0 |
| 0.6 | S4 Mia+Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.711 / 0.604 | 0 |
| 0.6 | S4 Mia+Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.701 / 0.589 | 0 |
| 0.6 | S4 Mia+Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.712 / 0.604 | 0 |
| 0.6 | S4 Mia+Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.702 / 0.589 | 0 |
| 0.6 | S4 Mia+Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.712 / 0.604 | 0 |
| 0.6 | S4 Mia+Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.700 / 0.587 | 0 |
| 0.6 | S4 Mia+Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.711 / 0.602 | 0 |
| 0.6 | S4 Mia+Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.698 / 0.584 | 0 |
| 0.6 | S4 Mia+Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.709 / 0.600 | 0 |
| 0.6 | S4 Mia+Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.697 / 0.582 | 0 |
| 0.6 | S4 Mia+Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.710 / 0.602 | 0 |
| 0.6 | S4 Mia+Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.700 / 0.589 | 0 |
| 0.6 | S4 Mia+Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.711 / 0.604 | 0 |
| 0.6 | S4 Mia+Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.707 / 0.594 | 0 |
| 0.6 | S4 Mia+Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.716 / 0.607 | 0 |
| 0.6 | S4 Mia+Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.709 / 0.599 | 0 |
| 0.6 | S4 Mia+Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.717 / 0.611 | 0 |
| 0.6 | S4 Mia+Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.705 / 0.596 | 0 |
| 0.6 | S4 Mia+Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.714 / 0.608 | 0 |
| 0.6 | S4 final, Gisela -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.648 / 0.418 | 0 |
| 0.6 | S4 final, Gisela -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.673 / 0.544 | 0 |
| 0.6 | S4 final, Gisela -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.653 / 0.457 | 0 |
| 0.6 | S4 final, Gisela -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.677 / 0.549 | 0 |
| 0.6 | S4 final, Gisela -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.647 / 0.415 | 0 |
| 0.6 | S4 final, Gisela -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.673 / 0.543 | 0 |
| 0.6 | S4 final, Gisela -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.638 / 0.321 | 0 |
| 0.6 | S4 final, Gisela -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.666 / 0.533 | 0 |
| 0.6 | S4 final, Gisela -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.646 / 0.391 | 0 |
| 0.6 | S4 final, Gisela -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.671 / 0.541 | 0 |
| 0.6 | S4 final, Gisela -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.646 / 0.391 | 0 |
| 0.6 | S4 final, Gisela -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.666 / 0.532 | 0 |
| 0.6 | S4 final, Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.642 / 0.350 | 0 |
| 0.6 | S4 final, Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.655 / 0.482 | 0 |
| 0.6 | S4 final, Gisela -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.646 / 0.391 | 0 |
| 0.6 | S4 final, Gisela -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.671 / 0.541 | 0 |
| 0.6 | S4 final, Gisela -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.647 / 0.405 | 0 |
| 0.6 | S4 final, Gisela -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.663 / 0.528 | 0 |
| 0.6 | S4 final, Gisela -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.651 / 0.441 | 0 |
| 0.6 | S4 final, Gisela -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.675 / 0.547 | 0 |
| 0.6 | S4 final, Gisela -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.649 / 0.414 | 0 |
| 0.6 | S4 final, Gisela -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.674 / 0.544 | 0 |
| 0.6 | S4 final, Gisela -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.654 / 0.473 | 0 |
| 0.6 | S4 final, Gisela -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.678 / 0.551 | 0 |
| 0.6 | S4 final, Gisela -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.654 / 0.472 | 0 |
| 0.6 | S4 final, Gisela -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.678 / 0.551 | 0 |
| 0.6 | S4 final, Gisela -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.663 / 0.527 | 0 |
| 0.6 | S4 final, Gisela -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.685 / 0.560 | 0 |
| 0.6 | S4 final, Gisela -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.646 / 0.395 | 0 |
| 0.6 | S4 final, Gisela -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.672 / 0.543 | 0 |
| 0.6 | S4 final, Gisela -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.646 / 0.391 | 0 |
| 0.6 | S4 final, Gisela -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.672 / 0.542 | 0 |
| 0.6 | S4 final, Gisela -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.640 / 0.332 | 0 |
| 0.6 | S4 final, Gisela -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.670 / 0.539 | 0 |
| 0.6 | S4 final, Gisela -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.646 / 0.394 | 0 |
| 0.6 | S4 final, Gisela -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.675 / 0.546 | 0 |
| 0.6 | S4 final, Gisela -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.646 / 0.391 | 0 |
| 0.6 | S4 final, Gisela -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.662 / 0.525 | 0 |
| 0.6 | S4 final, Gisela -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.648 / 0.413 | 0 |
| 0.6 | S4 final, Gisela -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.673 / 0.544 | 0 |
| 0.6 | S4 final, Gisela -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.651 / 0.439 | 0 |
| 0.6 | S4 final, Gisela -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.676 / 0.549 | 0 |
| 0.6 | S4 final, Gisela -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.653 / 0.457 | 0 |
| 0.6 | S4 final, Gisela -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.677 / 0.549 | 0 |
| 0.6 | S4 final, Gisela -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.653 / 0.461 | 0 |
| 0.6 | S4 final, Gisela -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.677 / 0.549 | 0 |
| 0.6 | S4 final, Gisela -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.650 / 0.437 | 0 |
| 0.6 | S4 final, Gisela -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.675 / 0.547 | 0 |
| 0.6 | S4 final, Gisela -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.648 / 0.414 | 0 |
| 0.6 | S4 final, Gisela -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.673 / 0.544 | 0 |
| 0.6 | S4 final, Gisela -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.646 / 0.394 | 0 |
| 0.6 | S4 final, Gisela -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.675 / 0.546 | 0 |
| 0.6 | S4 final, Gisela -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.651 / 0.439 | 0 |
| 0.6 | S4 final, Gisela -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.676 / 0.549 | 0 |
| 0.6 | S4 final, Gisela -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.661 / 0.487 | 0 |
| 0.6 | S4 final, Gisela -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.683 / 0.555 | 0 |
| 0.6 | S4 final, Gisela -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.665 / 0.527 | 0 |
| 0.6 | S4 final, Gisela -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.685 / 0.560 | 0 |
| 0.6 | S4 final, Gisela -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.658 / 0.507 | 0 |
| 0.6 | S4 final, Gisela -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.680 / 0.557 | 0 |
| 0.6 | S4 final, Eleonora -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.646 / 0.386 | 0 |
| 0.6 | S4 final, Eleonora -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.650 / 0.423 | 0 |
| 0.6 | S4 final, Eleonora -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.650 / 0.429 | 0 |
| 0.6 | S4 final, Eleonora -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.654 / 0.459 | 0 |
| 0.6 | S4 final, Eleonora -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.645 / 0.383 | 0 |
| 0.6 | S4 final, Eleonora -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.649 / 0.420 | 0 |
| 0.6 | S4 final, Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.636 / 0.282 | 0 |
| 0.6 | S4 final, Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.641 / 0.337 | 0 |
| 0.6 | S4 final, Eleonora -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.643 / 0.356 | 0 |
| 0.6 | S4 final, Eleonora -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.648 / 0.399 | 0 |
| 0.6 | S4 final, Eleonora -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.643 / 0.356 | 0 |
| 0.6 | S4 final, Eleonora -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.641 / 0.322 | 0 |
| 0.6 | S4 final, Eleonora -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.642 / 0.347 | 0 |
| 0.6 | S4 final, Eleonora -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.636 / 0.269 | 0 |
| 0.6 | S4 final, Eleonora -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.642 / 0.333 | 0 |
| 0.6 | S4 final, Eleonora -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.632 / 0.200 | 0 |
| 0.6 | S4 final, Eleonora -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.645 / 0.374 | 0 |
| 0.6 | S4 final, Eleonora -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.643 / 0.352 | 0 |
| 0.6 | S4 final, Eleonora -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.649 / 0.411 | 0 |
| 0.6 | S4 final, Eleonora -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.652 / 0.444 | 0 |
| 0.6 | S4 final, Eleonora -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.646 / 0.378 | 0 |
| 0.6 | S4 final, Eleonora -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.650 / 0.415 | 0 |
| 0.6 | S4 final, Eleonora -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.652 / 0.446 | 0 |
| 0.6 | S4 final, Eleonora -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.655 / 0.474 | 0 |
| 0.6 | S4 final, Eleonora -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.652 / 0.444 | 0 |
| 0.6 | S4 final, Eleonora -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.655 / 0.472 | 0 |
| 0.6 | S4 final, Eleonora -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.662 / 0.522 | 0 |
| 0.6 | S4 final, Eleonora -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.664 / 0.524 | 0 |
| 0.6 | S4 final, Eleonora -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.643 / 0.361 | 0 |
| 0.6 | S4 final, Eleonora -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.648 / 0.402 | 0 |
| 0.6 | S4 final, Eleonora -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.643 / 0.356 | 0 |
| 0.6 | S4 final, Eleonora -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.649 / 0.410 | 0 |
| 0.6 | S4 final, Eleonora -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.638 / 0.295 | 0 |
| 0.6 | S4 final, Eleonora -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.646 / 0.386 | 0 |
| 0.6 | S4 final, Eleonora -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.644 / 0.361 | 0 |
| 0.6 | S4 final, Eleonora -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.652 / 0.438 | 0 |
| 0.6 | S4 final, Eleonora -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.643 / 0.356 | 0 |
| 0.6 | S4 final, Eleonora -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.636 / 0.265 | 0 |
| 0.6 | S4 final, Eleonora -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.646 / 0.381 | 0 |
| 0.6 | S4 final, Eleonora -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.650 / 0.419 | 0 |
| 0.6 | S4 final, Eleonora -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.649 / 0.409 | 0 |
| 0.6 | S4 final, Eleonora -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.653 / 0.443 | 0 |
| 0.6 | S4 final, Eleonora -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.650 / 0.429 | 0 |
| 0.6 | S4 final, Eleonora -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.654 / 0.459 | 0 |
| 0.6 | S4 final, Eleonora -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.651 / 0.433 | 0 |
| 0.6 | S4 final, Eleonora -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.654 / 0.462 | 0 |
| 0.6 | S4 final, Eleonora -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.648 / 0.407 | 0 |
| 0.6 | S4 final, Eleonora -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.652 / 0.441 | 0 |
| 0.6 | S4 final, Eleonora -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.646 / 0.383 | 0 |
| 0.6 | S4 final, Eleonora -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.650 / 0.421 | 0 |
| 0.6 | S4 final, Eleonora -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.644 / 0.361 | 0 |
| 0.6 | S4 final, Eleonora -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.652 / 0.438 | 0 |
| 0.6 | S4 final, Eleonora -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.649 / 0.409 | 0 |
| 0.6 | S4 final, Eleonora -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.653 / 0.443 | 0 |
| 0.6 | S4 final, Eleonora -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.659 / 0.459 | 0 |
| 0.6 | S4 final, Eleonora -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.662 / 0.484 | 0 |
| 0.6 | S4 final, Eleonora -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.663 / 0.511 | 0 |
| 0.6 | S4 final, Eleonora -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.664 / 0.524 | 0 |
| 0.6 | S4 final, Eleonora -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.656 / 0.480 | 0 |
| 0.6 | S4 final, Eleonora -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.658 / 0.499 | 0 |
| 0.6 | S4 final, Ligeia -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.646 / 0.386 | 0 |
| 0.6 | S4 final, Ligeia -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.649 / 0.411 | 0 |
| 0.6 | S4 final, Ligeia -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.650 / 0.429 | 0 |
| 0.6 | S4 final, Ligeia -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.653 / 0.448 | 0 |
| 0.6 | S4 final, Ligeia -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.645 / 0.383 | 0 |
| 0.6 | S4 final, Ligeia -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.648 / 0.408 | 0 |
| 0.6 | S4 final, Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.636 / 0.282 | 0 |
| 0.6 | S4 final, Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.640 / 0.322 | 0 |
| 0.6 | S4 final, Ligeia -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.643 / 0.356 | 0 |
| 0.6 | S4 final, Ligeia -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.646 / 0.387 | 0 |
| 0.6 | S4 final, Ligeia -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.643 / 0.356 | 0 |
| 0.6 | S4 final, Ligeia -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.639 / 0.307 | 0 |
| 0.6 | S4 final, Ligeia -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.642 / 0.347 | 0 |
| 0.6 | S4 final, Ligeia -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.635 / 0.252 | 0 |
| 0.6 | S4 final, Ligeia -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.642 / 0.333 | 0 |
| 0.6 | S4 final, Ligeia -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.630 / 0.179 | 0 |
| 0.6 | S4 final, Ligeia -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.643 / 0.356 | 0 |
| 0.6 | S4 final, Ligeia -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.646 / 0.387 | 0 |
| 0.6 | S4 final, Ligeia -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.648 / 0.402 | 0 |
| 0.6 | S4 final, Ligeia -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.644 / 0.365 | 0 |
| 0.6 | S4 final, Ligeia -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.649 / 0.411 | 0 |
| 0.6 | S4 final, Ligeia -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.651 / 0.434 | 0 |
| 0.6 | S4 final, Ligeia -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.646 / 0.378 | 0 |
| 0.6 | S4 final, Ligeia -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.648 / 0.403 | 0 |
| 0.6 | S4 final, Ligeia -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.652 / 0.446 | 0 |
| 0.6 | S4 final, Ligeia -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.654 / 0.464 | 0 |
| 0.6 | S4 final, Ligeia -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.652 / 0.444 | 0 |
| 0.6 | S4 final, Ligeia -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.654 / 0.462 | 0 |
| 0.6 | S4 final, Ligeia -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.662 / 0.522 | 0 |
| 0.6 | S4 final, Ligeia -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.663 / 0.522 | 0 |
| 0.6 | S4 final, Ligeia -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.643 / 0.361 | 0 |
| 0.6 | S4 final, Ligeia -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.646 / 0.390 | 0 |
| 0.6 | S4 final, Ligeia -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.643 / 0.356 | 0 |
| 0.6 | S4 final, Ligeia -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.647 / 0.397 | 0 |
| 0.6 | S4 final, Ligeia -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.638 / 0.295 | 0 |
| 0.6 | S4 final, Ligeia -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.645 / 0.372 | 0 |
| 0.6 | S4 final, Ligeia -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.644 / 0.361 | 0 |
| 0.6 | S4 final, Ligeia -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.650 / 0.427 | 0 |
| 0.6 | S4 final, Ligeia -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.646 / 0.381 | 0 |
| 0.6 | S4 final, Ligeia -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.648 / 0.407 | 0 |
| 0.6 | S4 final, Ligeia -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.649 / 0.409 | 0 |
| 0.6 | S4 final, Ligeia -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.651 / 0.431 | 0 |
| 0.6 | S4 final, Ligeia -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.650 / 0.429 | 0 |
| 0.6 | S4 final, Ligeia -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.653 / 0.448 | 0 |
| 0.6 | S4 final, Ligeia -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.651 / 0.433 | 0 |
| 0.6 | S4 final, Ligeia -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.653 / 0.452 | 0 |
| 0.6 | S4 final, Ligeia -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.648 / 0.407 | 0 |
| 0.6 | S4 final, Ligeia -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.651 / 0.430 | 0 |
| 0.6 | S4 final, Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.646 / 0.383 | 0 |
| 0.6 | S4 final, Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.648 / 0.408 | 0 |
| 0.6 | S4 final, Ligeia -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.644 / 0.361 | 0 |
| 0.6 | S4 final, Ligeia -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.650 / 0.427 | 0 |
| 0.6 | S4 final, Ligeia -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.649 / 0.409 | 0 |
| 0.6 | S4 final, Ligeia -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.651 / 0.431 | 0 |
| 0.6 | S4 final, Ligeia -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.659 / 0.459 | 0 |
| 0.6 | S4 final, Ligeia -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.660 / 0.474 | 0 |
| 0.6 | S4 final, Ligeia -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.663 / 0.511 | 0 |
| 0.6 | S4 final, Ligeia -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.663 / 0.520 | 0 |
| 0.6 | S4 final, Ligeia -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.656 / 0.480 | 0 |
| 0.6 | S4 final, Ligeia -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.657 / 0.490 | 0 |
| 0.0 | S1 alone | divisor | 0.790 / 0.721 | 0 |
| 0.0 | S1 alone | signed | 0.777 / 0.700 | 0 |
| 0.0 | S1 + S1 | divisor | 0.590 / 0.000 | 1 |
| 0.0 | S1 + S1 | signed | 0.563 / 0.000 | 1 |
| 0.0 | S4 captains+Mia + S1 | divisor | 0.715 / 0.613 | 0 |
| 0.0 | S4 captains+Mia + S1 | signed | 0.722 / 0.621 | 0 |
| 0.0 | S4 final + S1 | divisor | 0.644 / 0.402 | 0 |
| 0.0 | S4 final + S1 | signed | 0.648 / 0.437 | 0 |
| 0.0 | S4 only-def + S1 | divisor | 0.644 / 0.407 | 0 |
| 0.0 | S4 only-def + S1 | signed | 0.650 / 0.461 | 0 |
| 0.0 | S4 only-off + S1 | divisor | 0.657 / 0.523 | 0 |
| 0.0 | S4 only-off + S1 | signed | 0.674 / 0.549 | 0 |
| 0.0 | S4 Mia+Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.702 / 0.593 | 0 |
| 0.0 | S4 Mia+Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.712 / 0.607 | 0 |
| 0.0 | S4 Mia+Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.705 / 0.597 | 0 |
| 0.0 | S4 Mia+Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.714 / 0.610 | 0 |
| 0.0 | S4 Mia+Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.701 / 0.591 | 0 |
| 0.0 | S4 Mia+Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.711 / 0.605 | 0 |
| 0.0 | S4 Mia+Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.695 / 0.582 | 0 |
| 0.0 | S4 Mia+Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.707 / 0.599 | 0 |
| 0.0 | S4 Mia+Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.701 / 0.591 | 0 |
| 0.0 | S4 Mia+Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.711 / 0.605 | 0 |
| 0.0 | S4 Mia+Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.701 / 0.591 | 0 |
| 0.0 | S4 Mia+Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.707 / 0.600 | 0 |
| 0.0 | S4 Mia+Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.698 / 0.587 | 0 |
| 0.0 | S4 Mia+Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.701 / 0.590 | 0 |
| 0.0 | S4 Mia+Gisela [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.696 / 0.582 | 0 |
| 0.0 | S4 Mia+Gisela [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.693 / 0.576 | 0 |
| 0.0 | S4 Mia+Eleonora [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.697 / 0.585 | 0 |
| 0.0 | S4 Mia+Eleonora [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.708 / 0.601 | 0 |
| 0.0 | S4 Mia+Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.700 / 0.590 | 0 |
| 0.0 | S4 Mia+Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.704 / 0.595 | 0 |
| 0.0 | S4 Mia+Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.704 / 0.596 | 0 |
| 0.0 | S4 Mia+Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.713 / 0.609 | 0 |
| 0.0 | S4 Mia+Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.702 / 0.593 | 0 |
| 0.0 | S4 Mia+Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.712 / 0.607 | 0 |
| 0.0 | S4 Mia+Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.706 / 0.599 | 0 |
| 0.0 | S4 Mia+Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.715 / 0.611 | 0 |
| 0.0 | S4 Mia+Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.706 / 0.599 | 0 |
| 0.0 | S4 Mia+Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.715 / 0.611 | 0 |
| 0.0 | S4 Mia+Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.712 / 0.607 | 0 |
| 0.0 | S4 Mia+Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.719 / 0.617 | 0 |
| 0.0 | S4 Mia+Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.700 / 0.591 | 0 |
| 0.0 | S4 Mia+Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.711 / 0.606 | 0 |
| 0.0 | S4 Mia+Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.701 / 0.591 | 0 |
| 0.0 | S4 Mia+Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.711 / 0.606 | 0 |
| 0.0 | S4 Mia+Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.697 / 0.586 | 0 |
| 0.0 | S4 Mia+Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.710 / 0.604 | 0 |
| 0.0 | S4 Mia+Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.701 / 0.591 | 0 |
| 0.0 | S4 Mia+Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.713 / 0.608 | 0 |
| 0.0 | S4 Mia+Ligeia [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.697 / 0.585 | 0 |
| 0.0 | S4 Mia+Ligeia [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.709 / 0.602 | 0 |
| 0.0 | S4 Mia+Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.702 / 0.593 | 0 |
| 0.0 | S4 Mia+Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.712 / 0.607 | 0 |
| 0.0 | S4 Mia+Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.704 / 0.596 | 0 |
| 0.0 | S4 Mia+Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.713 / 0.609 | 0 |
| 0.0 | S4 Mia+Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.705 / 0.597 | 0 |
| 0.0 | S4 Mia+Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.714 / 0.610 | 0 |
| 0.0 | S4 Mia+Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.705 / 0.598 | 0 |
| 0.0 | S4 Mia+Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.714 / 0.610 | 0 |
| 0.0 | S4 Mia+Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.703 / 0.595 | 0 |
| 0.0 | S4 Mia+Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.713 / 0.608 | 0 |
| 0.0 | S4 Mia+Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.702 / 0.593 | 0 |
| 0.0 | S4 Mia+Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.712 / 0.607 | 0 |
| 0.0 | S4 Mia+Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.701 / 0.591 | 0 |
| 0.0 | S4 Mia+Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.713 / 0.608 | 0 |
| 0.0 | S4 Mia+Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.704 / 0.596 | 0 |
| 0.0 | S4 Mia+Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.713 / 0.609 | 0 |
| 0.0 | S4 Mia+Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.710 / 0.601 | 0 |
| 0.0 | S4 Mia+Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.718 / 0.612 | 0 |
| 0.0 | S4 Mia+Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.712 / 0.606 | 0 |
| 0.0 | S4 Mia+Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.720 / 0.616 | 0 |
| 0.0 | S4 Mia+Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.708 / 0.603 | 0 |
| 0.0 | S4 Mia+Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.716 / 0.614 | 0 |
| 0.0 | S4 final, Gisela -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.654 / 0.506 | 0 |
| 0.0 | S4 final, Gisela -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.678 / 0.554 | 0 |
| 0.0 | S4 final, Gisela -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.658 / 0.525 | 0 |
| 0.0 | S4 final, Gisela -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.681 / 0.559 | 0 |
| 0.0 | S4 final, Gisela -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.652 / 0.489 | 0 |
| 0.0 | S4 final, Gisela -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.676 / 0.552 | 0 |
| 0.0 | S4 final, Gisela -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.643 / 0.407 | 0 |
| 0.0 | S4 final, Gisela -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.670 / 0.541 | 0 |
| 0.0 | S4 final, Gisela -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.651 / 0.482 | 0 |
| 0.0 | S4 final, Gisela -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.676 / 0.551 | 0 |
| 0.0 | S4 final, Gisela -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.651 / 0.482 | 0 |
| 0.0 | S4 final, Gisela -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.670 / 0.543 | 0 |
| 0.0 | S4 final, Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.648 / 0.451 | 0 |
| 0.0 | S4 final, Gisela -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.660 / 0.526 | 0 |
| 0.0 | S4 final, Gisela -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.651 / 0.482 | 0 |
| 0.0 | S4 final, Gisela -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.676 / 0.551 | 0 |
| 0.0 | S4 final, Gisela -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.653 / 0.494 | 0 |
| 0.0 | S4 final, Gisela -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.668 / 0.539 | 0 |
| 0.0 | S4 final, Gisela -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.656 / 0.522 | 0 |
| 0.0 | S4 final, Gisela -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.679 / 0.557 | 0 |
| 0.0 | S4 final, Gisela -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.654 / 0.502 | 0 |
| 0.0 | S4 final, Gisela -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.678 / 0.554 | 0 |
| 0.0 | S4 final, Gisela -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.659 / 0.527 | 0 |
| 0.0 | S4 final, Gisela -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.682 / 0.561 | 0 |
| 0.0 | S4 final, Gisela -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.660 / 0.527 | 0 |
| 0.0 | S4 final, Gisela -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.682 / 0.561 | 0 |
| 0.0 | S4 final, Gisela -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.669 / 0.540 | 0 |
| 0.0 | S4 final, Gisela -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.689 / 0.570 | 0 |
| 0.0 | S4 final, Gisela -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.651 / 0.480 | 0 |
| 0.0 | S4 final, Gisela -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.675 / 0.552 | 0 |
| 0.0 | S4 final, Gisela -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.651 / 0.482 | 0 |
| 0.0 | S4 final, Gisela -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.676 / 0.553 | 0 |
| 0.0 | S4 final, Gisela -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.646 / 0.436 | 0 |
| 0.0 | S4 final, Gisela -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.675 / 0.550 | 0 |
| 0.0 | S4 final, Gisela -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.651 / 0.485 | 0 |
| 0.0 | S4 final, Gisela -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.679 / 0.556 | 0 |
| 0.0 | S4 final, Gisela -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.651 / 0.482 | 0 |
| 0.0 | S4 final, Gisela -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.666 / 0.537 | 0 |
| 0.0 | S4 final, Gisela -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.653 / 0.500 | 0 |
| 0.0 | S4 final, Gisela -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.677 / 0.554 | 0 |
| 0.0 | S4 final, Gisela -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.656 / 0.511 | 0 |
| 0.0 | S4 final, Gisela -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.679 / 0.557 | 0 |
| 0.0 | S4 final, Gisela -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.658 / 0.525 | 0 |
| 0.0 | S4 final, Gisela -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.681 / 0.559 | 0 |
| 0.0 | S4 final, Gisela -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.658 / 0.525 | 0 |
| 0.0 | S4 final, Gisela -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.681 / 0.559 | 0 |
| 0.0 | S4 final, Gisela -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.656 / 0.520 | 0 |
| 0.0 | S4 final, Gisela -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.679 / 0.556 | 0 |
| 0.0 | S4 final, Gisela -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.653 / 0.501 | 0 |
| 0.0 | S4 final, Gisela -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.677 / 0.554 | 0 |
| 0.0 | S4 final, Gisela -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.651 / 0.485 | 0 |
| 0.0 | S4 final, Gisela -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.679 / 0.556 | 0 |
| 0.0 | S4 final, Gisela -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.656 / 0.511 | 0 |
| 0.0 | S4 final, Gisela -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.679 / 0.557 | 0 |
| 0.0 | S4 final, Gisela -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.666 / 0.530 | 0 |
| 0.0 | S4 final, Gisela -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.686 / 0.563 | 0 |
| 0.0 | S4 final, Gisela -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.669 / 0.539 | 0 |
| 0.0 | S4 final, Gisela -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.689 / 0.569 | 0 |
| 0.0 | S4 final, Gisela -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.663 / 0.534 | 0 |
| 0.0 | S4 final, Gisela -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.684 / 0.565 | 0 |
| 0.0 | S4 final, Eleonora -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.652 / 0.481 | 0 |
| 0.0 | S4 final, Eleonora -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.655 / 0.504 | 0 |
| 0.0 | S4 final, Eleonora -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.656 / 0.515 | 0 |
| 0.0 | S4 final, Eleonora -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.659 / 0.522 | 0 |
| 0.0 | S4 final, Eleonora -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.650 / 0.463 | 0 |
| 0.0 | S4 final, Eleonora -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.654 / 0.489 | 0 |
| 0.0 | S4 final, Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.641 / 0.375 | 0 |
| 0.0 | S4 final, Eleonora -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.645 / 0.414 | 0 |
| 0.0 | S4 final, Eleonora -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.649 / 0.456 | 0 |
| 0.0 | S4 final, Eleonora -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.653 / 0.483 | 0 |
| 0.0 | S4 final, Eleonora -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.649 / 0.456 | 0 |
| 0.0 | S4 final, Eleonora -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.646 / 0.422 | 0 |
| 0.0 | S4 final, Eleonora -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.648 / 0.448 | 0 |
| 0.0 | S4 final, Eleonora -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.642 / 0.379 | 0 |
| 0.0 | S4 final, Eleonora -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.648 / 0.438 | 0 |
| 0.0 | S4 final, Eleonora -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.638 / 0.327 | 0 |
| 0.0 | S4 final, Eleonora -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.651 / 0.470 | 0 |
| 0.0 | S4 final, Eleonora -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.648 / 0.446 | 0 |
| 0.0 | S4 final, Eleonora -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.654 / 0.500 | 0 |
| 0.0 | S4 final, Eleonora -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.657 / 0.520 | 0 |
| 0.0 | S4 final, Eleonora -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.652 / 0.474 | 0 |
| 0.0 | S4 final, Eleonora -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.655 / 0.496 | 0 |
| 0.0 | S4 final, Eleonora -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.658 / 0.522 | 0 |
| 0.0 | S4 final, Eleonora -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.660 / 0.525 | 0 |
| 0.0 | S4 final, Eleonora -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.658 / 0.522 | 0 |
| 0.0 | S4 final, Eleonora -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.660 / 0.524 | 0 |
| 0.0 | S4 final, Eleonora -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.667 / 0.536 | 0 |
| 0.0 | S4 final, Eleonora -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.669 / 0.537 | 0 |
| 0.0 | S4 final, Eleonora -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.649 / 0.453 | 0 |
| 0.0 | S4 final, Eleonora -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.652 / 0.480 | 0 |
| 0.0 | S4 final, Eleonora -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.649 / 0.456 | 0 |
| 0.0 | S4 final, Eleonora -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.654 / 0.491 | 0 |
| 0.0 | S4 final, Eleonora -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.644 / 0.407 | 0 |
| 0.0 | S4 final, Eleonora -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.652 / 0.472 | 0 |
| 0.0 | S4 final, Eleonora -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.649 / 0.460 | 0 |
| 0.0 | S4 final, Eleonora -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.657 / 0.515 | 0 |
| 0.0 | S4 final, Eleonora -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | divisor | 0.649 / 0.456 | 0 |
| 0.0 | S4 final, Eleonora -> Hendrik [en-Def-25 Ligeia/Hendrik/Estrella] + S1 | signed | 0.641 / 0.375 | 0 |
| 0.0 | S4 final, Eleonora -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.651 / 0.476 | 0 |
| 0.0 | S4 final, Eleonora -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.655 / 0.499 | 0 |
| 0.0 | S4 final, Eleonora -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.654 / 0.487 | 0 |
| 0.0 | S4 final, Eleonora -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.657 / 0.509 | 0 |
| 0.0 | S4 final, Eleonora -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.656 / 0.515 | 0 |
| 0.0 | S4 final, Eleonora -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.659 / 0.522 | 0 |
| 0.0 | S4 final, Eleonora -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.656 / 0.518 | 0 |
| 0.0 | S4 final, Eleonora -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.659 / 0.523 | 0 |
| 0.0 | S4 final, Eleonora -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.654 / 0.496 | 0 |
| 0.0 | S4 final, Eleonora -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.657 / 0.517 | 0 |
| 0.0 | S4 final, Eleonora -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.651 / 0.477 | 0 |
| 0.0 | S4 final, Eleonora -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.655 / 0.500 | 0 |
| 0.0 | S4 final, Eleonora -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.649 / 0.460 | 0 |
| 0.0 | S4 final, Eleonora -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.657 / 0.515 | 0 |
| 0.0 | S4 final, Eleonora -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.654 / 0.487 | 0 |
| 0.0 | S4 final, Eleonora -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.657 / 0.509 | 0 |
| 0.0 | S4 final, Eleonora -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.664 / 0.525 | 0 |
| 0.0 | S4 final, Eleonora -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.666 / 0.527 | 0 |
| 0.0 | S4 final, Eleonora -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.667 / 0.534 | 0 |
| 0.0 | S4 final, Eleonora -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.669 / 0.535 | 0 |
| 0.0 | S4 final, Eleonora -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.661 / 0.529 | 0 |
| 0.0 | S4 final, Eleonora -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.663 / 0.530 | 0 |
| 0.0 | S4 final, Ligeia -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | divisor | 0.652 / 0.481 | 0 |
| 0.0 | S4 final, Ligeia -> Jessie [DD+25 Jessie/Jasser/Jeronimo] + S1 | signed | 0.654 / 0.494 | 0 |
| 0.0 | S4 final, Ligeia -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | divisor | 0.656 / 0.515 | 0 |
| 0.0 | S4 final, Ligeia -> Sonya [DD+20 Sonya/Dominic/Aisling] + S1 | signed | 0.658 / 0.520 | 0 |
| 0.0 | S4 final, Ligeia -> Reina [Reina normal +30 (pooled with DD)] + S1 | divisor | 0.650 / 0.463 | 0 |
| 0.0 | S4 final, Ligeia -> Reina [Reina normal +30 (pooled with DD)] + S1 | signed | 0.652 / 0.478 | 0 |
| 0.0 | S4 final, Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | divisor | 0.641 / 0.375 | 0 |
| 0.0 | S4 final, Ligeia -> Reina [Reina normal +30 (own pool, OPEN)] + S1 | signed | 0.644 / 0.403 | 0 |
| 0.0 | S4 final, Ligeia -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | divisor | 0.649 / 0.456 | 0 |
| 0.0 | S4 final, Ligeia -> Hervor [Leth+25 Hank/Hervor/Blanchette] + S1 | signed | 0.652 / 0.473 | 0 |
| 0.0 | S4 final, Ligeia -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | divisor | 0.649 / 0.456 | 0 |
| 0.0 | S4 final, Ligeia -> Seo-yoon [Atk+25 Seo-yoon/Rufus/Magnus/Bradley/Viveca] + S1 | signed | 0.645 / 0.410 | 0 |
| 0.0 | S4 final, Ligeia -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | divisor | 0.648 / 0.448 | 0 |
| 0.0 | S4 final, Ligeia -> Gregory [Atk+15 Def+10 Gregory/Philly] + S1 | signed | 0.640 / 0.366 | 0 |
| 0.0 | S4 final, Ligeia -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | divisor | 0.648 / 0.438 | 0 |
| 0.0 | S4 final, Ligeia -> Gatot [Inf Def+30 Gisela/Gatot] + S1 | signed | 0.636 / 0.312 | 0 |
| 0.0 | S4 final, Ligeia -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | divisor | 0.649 / 0.456 | 0 |
| 0.0 | S4 final, Ligeia -> Patrick [HP+25 Eleonora/Patrick/Seigel] + S1 | signed | 0.652 / 0.473 | 0 |
| 0.0 | S4 final, Ligeia -> Zinman [Zinman Def+10 HP+10] + S1 | divisor | 0.653 / 0.492 | 0 |
| 0.0 | S4 final, Ligeia -> Zinman [Zinman Def+10 HP+10] + S1 | signed | 0.650 / 0.456 | 0 |
| 0.0 | S4 final, Ligeia -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | divisor | 0.654 / 0.500 | 0 |
| 0.0 | S4 final, Ligeia -> Karol [DT-20 Karol/Sergey/Bahiti (= Xura wording)] + S1 | signed | 0.656 / 0.511 | 0 |
| 0.0 | S4 final, Ligeia -> Wu Ming [Wu Ming Inf DT-25] + S1 | divisor | 0.652 / 0.474 | 0 |
| 0.0 | S4 final, Ligeia -> Wu Ming [Wu Ming Inf DT-25] + S1 | signed | 0.654 / 0.486 | 0 |
| 0.0 | S4 final, Ligeia -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | divisor | 0.658 / 0.522 | 0 |
| 0.0 | S4 final, Ligeia -> Hector [DT-50 40%/turn Hector/Molly/Natalia] + S1 | signed | 0.659 / 0.523 | 0 |
| 0.0 | S4 final, Ligeia -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | divisor | 0.658 / 0.522 | 0 |
| 0.0 | S4 final, Ligeia -> Ahmose [Ahmose S1 (DT 2-in-5, pause)] + S1 | signed | 0.659 / 0.522 | 0 |
| 0.0 | S4 final, Ligeia -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | divisor | 0.667 / 0.536 | 0 |
| 0.0 | S4 final, Ligeia -> Edith [Edith (Lan DD+20, MM DT-20)] + S1 | signed | 0.668 / 0.535 | 0 |
| 0.0 | S4 final, Ligeia -> Nora [Nora (I+M DT-15, DD+15)] + S1 | divisor | 0.649 / 0.453 | 0 |
| 0.0 | S4 final, Ligeia -> Nora [Nora (I+M DT-15, DD+15)] + S1 | signed | 0.651 / 0.470 | 0 |
| 0.0 | S4 final, Ligeia -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | divisor | 0.649 / 0.456 | 0 |
| 0.0 | S4 final, Ligeia -> Cara [en-Leth-20 Cara/Lloyd/Fred] + S1 | signed | 0.653 / 0.481 | 0 |
| 0.0 | S4 final, Ligeia -> Elif [en-Atk-25 Elif/Ursar] + S1 | divisor | 0.644 / 0.407 | 0 |
| 0.0 | S4 final, Ligeia -> Elif [en-Atk-25 Elif/Ursar] + S1 | signed | 0.650 / 0.461 | 0 |
| 0.0 | S4 final, Ligeia -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | divisor | 0.649 / 0.460 | 0 |
| 0.0 | S4 final, Ligeia -> Ling Xue [en-Atk-20 Ling Xue/Vulcanus/Freya] + S1 | signed | 0.655 / 0.505 | 0 |
| 0.0 | S4 final, Ligeia -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | divisor | 0.651 / 0.476 | 0 |
| 0.0 | S4 final, Ligeia -> Lumak Bokan [en-DD-20 Lumak Bokan/Xura (catalog)] + S1 | signed | 0.654 / 0.489 | 0 |
| 0.0 | S4 final, Ligeia -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | divisor | 0.654 / 0.487 | 0 |
| 0.0 | S4 final, Ligeia -> Flora [Mia/Flora per-attack +50% p0.5] + S1 | signed | 0.656 / 0.499 | 0 |
| 0.0 | S4 final, Ligeia -> Lynn [Lynn DD+50 40%/turn] + S1 | divisor | 0.656 / 0.515 | 0 |
| 0.0 | S4 final, Ligeia -> Lynn [Lynn DD+50 40%/turn] + S1 | signed | 0.658 / 0.520 | 0 |
| 0.0 | S4 final, Ligeia -> Greg [Greg DD+40 3t on 20%/turn] + S1 | divisor | 0.656 / 0.518 | 0 |
| 0.0 | S4 final, Ligeia -> Greg [Greg DD+40 3t on 20%/turn] + S1 | signed | 0.658 / 0.521 | 0 |
| 0.0 | S4 final, Ligeia -> Alonso [Alonso Leth+50 40%/turn] + S1 | divisor | 0.654 / 0.496 | 0 |
| 0.0 | S4 final, Ligeia -> Alonso [Alonso Leth+50 40%/turn] + S1 | signed | 0.656 / 0.508 | 0 |
| 0.0 | S4 final, Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | divisor | 0.651 / 0.477 | 0 |
| 0.0 | S4 final, Ligeia -> Gwen [Gwen target +25 (all-enemy, OPEN)] + S1 | signed | 0.654 / 0.490 | 0 |
| 0.0 | S4 final, Ligeia -> Logan [Logan en-Atk-20 (OPEN)] + S1 | divisor | 0.649 / 0.460 | 0 |
| 0.0 | S4 final, Ligeia -> Logan [Logan en-Atk-20 (OPEN)] + S1 | signed | 0.655 / 0.505 | 0 |
| 0.0 | S4 final, Ligeia -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | divisor | 0.654 / 0.487 | 0 |
| 0.0 | S4 final, Ligeia -> Wayne [Wayne extra attack every 4t (OPEN)] + S1 | signed | 0.656 / 0.499 | 0 |
| 0.0 | S4 final, Ligeia -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | divisor | 0.664 / 0.525 | 0 |
| 0.0 | S4 final, Ligeia -> Renee [Renee Lancer +200% every 2t (OPEN)] + S1 | signed | 0.665 / 0.525 | 0 |
| 0.0 | S4 final, Ligeia -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | divisor | 0.667 / 0.534 | 0 |
| 0.0 | S4 final, Ligeia -> Gordon [Gordon Lancer +100%/2 + poison (OPEN)] + S1 | signed | 0.668 / 0.533 | 0 |
| 0.0 | S4 final, Ligeia -> Flint [Flint Inf DD+100 (OPEN)] + S1 | divisor | 0.661 / 0.529 | 0 |
| 0.0 | S4 final, Ligeia -> Flint [Flint Inf DD+100 (OPEN)] + S1 | signed | 0.661 / 0.528 | 0 |

## Hank S2 read as 2 turns (duty 0.4) (noproc)

```
{"S4|dominic0.6": {"four": [["Mia", "Mia/Flora per-attack +50% p0.5"], ["Gisela", "Inf Def+30 Gisela/Gatot"], ["Eleonora", "HP+25 Eleonora/Patrick/Seigel"], ["Ligeia", "en-Def-25 Ligeia/Hendrik/Estrella"]], "four_divisor": -1.5785552027323566, "gain_divisor": 0.6772750960363878, "sweep_top": [["6-1-3", -1.5785552027323566], ["5-1-4", -1.5817402347296403], ["5-2-3", -1.638462667289927], ["6-2-2", -1.6498292827293917], ["4-1-5", -1.6565190745470184], ["7-1-2", -1.6596600408396522]]}}
```

## Attribution: the round-3 enemies (line c) (noproc)

```
{
 "S1|dominic0.6": {
  "four_vs_line_c": [
   [
    "Reina",
    "Reina normal +30 (pooled with DD)"
   ],
   [
    "Gregory",
    "Atk+15 Def+10 Gregory/Philly"
   ],
   [
    "Ligeia",
    "en-Def-25 Ligeia/Hendrik/Estrella"
   ],
   [
    "Philly",
    "Atk+15 Def+10 Gregory/Philly"
   ]
  ],
  "final|new_enemy": 0.5542972082306177,
  "final|new_enemy|signed": 0.759396759157335,
  "final|line_c": 0.4902903601613168,
  "final|line_c|signed": 0.6099963906838608,
  "baseline|new_enemy": 0.5393042288789079,
  "baseline|new_enemy|signed": 0.7174882782963751,
  "baseline|line_c": 0.5400481674103218,
  "baseline|line_c|signed": 0.6915566598310908,
  "four_vs_line_c|new_enemy": 0.5386414848349164,
  "four_vs_line_c|new_enemy|signed": 0.7168814035683355,
  "four_vs_line_c|line_c": 0.5408287785438083,
  "four_vs_line_c|line_c|signed": 0.6927961336836983
 },
 "S2|dominic0.6": {
  "four_vs_line_c": [
   [
    "Hank",
    "Leth+25 Hank/Hervor/Blanchette"
   ],
   [
    "Ligeia",
    "en-Def-25 Ligeia/Hendrik/Estrella"
   ],
   [
    "Gregory",
    "Atk+15 Def+10 Gregory/Philly"
   ],
   [
    "Philly",
    "Atk+15 Def+10 Gregory/Philly"
   ]
  ],
  "final|new_enemy": 0.5749352261907832,
  "final|new_enemy|signed": 0.7462621554500566,
  "final|line_c": 0.5240840783289156,
  "final|line_c|signed": 0.60440722167516,
  "baseline|new_enemy": 0.5624404759865194,
  "baseline|new_enemy|signed": 0.7049389338541627,
  "baseline|line_c": 0.5624563826055891,
  "baseline|line_c|signed": 0.6782235486721587,
  "four_vs_line_c|new_enemy": 0.5624404759865194,
  "four_vs_line_c|new_enemy|signed": 0.7049389338541627,
  "four_vs_line_c|line_c": 0.5624563826055891,
  "four_vs_line_c|line_c|signed": 0.6782235486721587
 },
 "S3|dominic0.6": {
  "four_vs_line_c": [
   [
    "Nora",
    "Nora (I+M DT-15, DD+15)"
   ],
   [
    "Hank",
    "Leth+25 Hank/Hervor/Blanchette"
   ],
   [
    "Gregory",
    "Atk+15 Def+10 Gregory/Philly"
   ],
   [
    "Nora",
    "Nora (I+M DT-15, DD+15)"
   ]
  ],
  "final|new_enemy": 0.5418317422267592,
  "final|new_enemy|signed": 0.7285498422733435,
  "final|line_c": 0.5668105294132215,
  "final|line_c|signed": 0.7150072950508861,
  "baseline|new_enemy": 0.5362477126687863,
  "baseline|new_enemy|signed": 0.8051023832949942,
  "baseline|line_c": 0.5361853343588505,
  "baseline|line_c|signed": 0.8333359076069231,
  "four_vs_line_c|new_enemy": 0.5311290171640677,
  "four_vs_line_c|new_enemy|signed": 0.6381613452820105,
  "four_vs_line_c|line_c": 0.5728505843211495,
  "four_vs_line_c|line_c|signed": 0.6612502598207617
 }
}
```
