# Per-captain-set joiner analysis — draft v1 for red-team round 3 (2026-10-07)

Data: `kits.md` / `kits.json` (catalog at bcbe88c). Method: core v2 (ROUND2_RESPONSE.md). Every factor below is the
marginal multiplier a Skill-1 joiner at level 5 adds, given the piles the three captains already fill, under the
measured pile algebra (3 piles, within-pile sums) with the cut form shown under BOTH readings where it matters.
These are factor rankings, not break-even sizes: the break-even numbers need the rebuilt army engine (R5) and are
PROVISIONAL until then. Timed captain skills are counted by duty cycle; Ursar S2's "+30 % Lethality every 2 turns for
2 turns" is treated as permanent (refresh), labelled.

## Widgets in these sets (all side-wide, +15 % each, role-gated; joiner widgets never activate)
| Set | Context | Active widgets | Special pile from widgets |
|---|---|---|---|
| 1 Seigel / Ursar / Viveca | rally | Ursar Rally Attack +15, Viveca Rally Lethality +15; Seigel's Defender Lethality widget is INACTIVE | A +15, L +15 |
| 2 Seigel / Dominic / Viveca | rally | Dominic Rally Lethality +15, Viveca Rally Lethality +15; Seigel inactive | L +30 |
| 3 Seigel / Estrella / Aisling | garrison | Seigel Defender Lethality +15, Estrella Defender Attack +15, Aisling Defender Defense +15 | A +15, D +15, L +15 |
Items / pets (owner's standard "+20 % troops A/D/L/H" and "+10 % pets") add to the same pile on every stat, so the
item lever is not a choice unless a single-stat item is used; then it goes on the stat with the smallest special pile.
The widget stat never enters a hero-skill choice (P1); where a recommendation below coincides with the widget's stat,
it is because the captains left that SKILL pile empty, not because of the widget.

## Captains' piles (own side; L5; dilution base for a joiner)
Set 1 (Seigel, Ursar, Viveca):
- Attack skill pile: +25 all (Viveca S1); Infantry also carries Seigel S2's self-penalty -20 (divisor).
- Lethality: Lan+MM +30 (Ursar S2, ~permanent); Infantry EMPTY.
- Defense: EMPTY all classes.  Health: +25 all (Seigel S1).
- Own damage-taken cuts: Infantry 0.25 normal / 0.30 skills (Seigel S3) + 0.10 (Viveca S3) -> 0.35 / 0.40; Lan, MM EMPTY.
- Damage dealt: MM +10 (Viveca S3); Ursar S3 Lancer burst; Viveca S2 MM 20 % chance burst.
- Enemy cuts: Attack on Lan+MM 0.35 + 0.25 = 0.60, on Infantry 0.25 (Ursar S1); Defense 0.30 at duty 0.5 (Ursar S2);
  Lethality EMPTY; enemy damage dealt EMPTY; target damage-taken +25 % rider (Ursar S3, 1 turn per 2 strikes).
Set 2 (Seigel, Dominic, Viveca): Attack +25 all (Inf self-penalty -20); Lethality EMPTY all; Defense EMPTY;
  Health +25; own DT: Inf 0.25 + 0.15 (Dominic S3) + 0.10 = 0.50, MM 0.15, Lan EMPTY; damage dealt: all +20 (Dominic S1,
  Normal-only tag OPEN), Inf+MM +15 (Dominic S3), MM +10 (Viveca S3); Dominic S2's Lancer +60 % row is INERT in the
  engine (only its target +25 % lands). Enemy cuts: Attack Lan+MM 0.35 only; Defense EMPTY; Lethality EMPTY.
Set 3 (Seigel, Estrella, Aisling; garrison): Attack +15 all (Estrella S2; Inf self-penalty -20); Lethality EMPTY all;
  Defense +10 all (Estrella S2); Health +25; own DT: Inf 0.25 + 0.25 (Estrella S3) = 0.50, Lan / MM EMPTY; damage dealt:
  all +20 (Aisling S1), Lancer +25 (Estrella S3), MM bursts (Aisling S2 +150 % and S3 +40 %, every 3 turns).
  Enemy cuts: Attack Lan+MM 0.35; Defense 0.25 (Estrella S1); Lethality EMPTY; enemy damage dealt 0.30 at duty 1/3
  (Aisling S2).

## Joiner factors (marginal multiplier; "div / signed" where the cut form matters)
Offense-side (your damage on the enemy front; weight: Lancers and Marksmen carry the output, Infantry little):
| Joiner (S1) | Effect | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| Hank / Hervor / Blanchette | Lethality +25 all | Lan+MM x1.192 (Ursar fills), Inf x1.25 | **x1.25 all (empty)** | **x1.25 all (empty)** |
| Viveca-type: Rufus, Seo-yoon, Magnus, Bradley | Attack +25 all | x1.20 (Viveca fills) | x1.20 | x1.217 (Estrella +15) |
| Jessie / Jasser | damage dealt +25 all | product reading x1.25; one-pile reading x1.25 (Inf, Lan), x1.227 (MM) | product x1.25; one-pile Inf+MM x1.185, Lan x1.208 | product x1.25; one-pile Inf+MM x1.208, Lan x1.172 |
| Dominic S1 / Aisling S1 / Sonya | damage dealt +20 all | as above with 0.20 | | |
| Edith | Lancer damage dealt +20, MM damage taken -20 | Lancers x1.20 (product) + MM protection x1.20 (MM DT pile empty) | Lancers x1.17-1.20; MM protection x1.043 (0.15 pile)... recompute: (1.35/1.15) = x1.174 | Lancers x1.16-1.20; MM protection x1.20 (empty) |
| Estrella S1 / Ligeia / Hendrik | enemy Defense -25 all | div: off-Ursar turns x1.25, on-turns (1.55/1.30) x1.19 -> ~x1.22; signed similar | **div x1.25 / signed x1.333 (empty)** | div (1.50/1.25) x1.20 / signed (0.75/0.50) x1.50 |
| Gwen | target damage taken +25 (catalog: all enemy, permanent: OPEN) | x1.25 if the catalog row is right; the text says one struck unit | x1.25 (same caveat) | x1.25 (same caveat) |
Protection-side (incoming damage; weight: Infantry wall first, Marksmen second against Lancer-heavy enemies):
| Joiner (S1) | Effect | Set 1 | Set 2 | Set 3 |
|---|---|---|---|---|
| Gisela / Gatot (S1 Golden Guard is a true Defense row) | Infantry Defense +30 | **x1.30 Inf toughness (Defense empty)** | **x1.30** | (1.40/1.10) **x1.273** |
| Eleonora / Patrick | Health +25 all | x1.20 (Seigel fills) | x1.20 | x1.20 |
| Zinman | Defense +10, Health +10 all | Def x1.10 x Health x1.08 = x1.19 all classes | x1.19 | (1.20/1.10)(1.35/1.25) x1.178 |
| Karol / Sergey / Bahiti | own damage taken -20 all | Inf normal (1.55/1.35) x1.148; Lan, MM x1.20 (empty) | Inf (1.70/1.50) x1.133; MM (1.35/1.15) x1.174; Lan x1.20 | Inf x1.133; Lan, MM x1.20 |
| Cara / Lloyd / Fred | enemy Lethality -20 all (cuts ALL their offense incl. the ambush) | **div x1.20 / signed x1.25, robust (empty)** | same | same |
| Elif / Ling Xue / Vulcanus / Freya / Logan | enemy Attack -25 / -20 all | Lan+MM: div (1.85/1.60) x1.156 / signed: 1 - 0.85 is below the 0.4 floor -> **worth nothing beyond the floor**; Inf: div (1.50/1.25) x1.20 | Lan+MM: div (1.60/1.35) x1.185 / signed (0.65/0.40) x1.625 (bet); Inf x1.25 | as set 2 |
| Nora | Inf+MM damage taken -15, Inf+MM damage dealt +15 | Inf (1.50/1.35) x1.11, MM x1.15; MM damage x1.15 | | |
| Hector / Molly / Natalia | 40 % chance / turn damage taken -50 (shared status) | mean 0.4 duty of x1.5 on an empty pile; copies raise the chance only | | |
| Lumak Bokan | enemy damage dealt -20 all | x1.20 (set 1, 2: empty) | x1.20 | (1.50/1.30) x1.154 on Aisling turns, x1.20 off -> ~x1.18 |

## Draft picks (top 4, before the red team; rally = must break the garrison before the wall falls; garrison = hold)
Set 1 (rally Seigel / Ursar / Viveca): Gisela-or-Gatot (Inf Defense +30, x1.30 wall), Jessie, Jasser (damage +25 each,
  x1.25 each, copies stack), Cara-or-Lloyd (enemy Lethality -20, x1.20 protection robust to the cut form).
  Alternatives: Edith (Lancer damage + MM protection against a Lancer-heavy enemy), Gwen (x1.25 if its row is right).
  Avoid: enemy-Attack cutters (Seigel + Ursar already cut enemy Lan/MM Attack by 0.60: little left under either form),
  Lethality buffers for Lan/MM (Ursar fills), Karol-type damage-taken cuts on Infantry (Seigel fills).
Set 2 (rally Seigel / Dominic / Viveca): Gisela-or-Gatot (x1.30), Hank / Hervor / Blanchette (Lethality +25, x1.25 all,
  the pile is empty), Estrella-S1 / Ligeia / Hendrik (enemy Defense -25, x1.25-1.33, empty), Cara-or-Lloyd (x1.20-1.25).
  Jessie is x1.25 only under the product reading of damage dealt (Dominic's rows fill the one-pile reading).
  Note for the owner: this set's widgets lean Lethality (+30) and the recommended buffer is ALSO Lethality — because the
  captains left the Lethality SKILL pile empty, not because of the widget; with Ursar in the trio (set 1) the same
  Lethality joiner drops to x1.19.
Set 3 (garrison Seigel / Estrella / Aisling): Gisela-or-Gatot (x1.273), Hank / Hervor / Blanchette (x1.25, empty),
  Cara-or-Lloyd (enemy Lethality, x1.20-1.25; also blunts the ambush on your Marksmen), Jessie-or-Jasser (x1.21-1.25) or
  Eleonora (Health, x1.20) for a longer wall. Enemy-Defense cutters are a bet (x1.20 div / x1.50 signed) because
  Estrella S1 already cuts Defense.
Formation: undetermined until the pooling-scope ladder (per-stack sqrt: 5-2-3 / 5-1-4; per-side: 6-4-0 / 4-6-0);
Infantry share set by the wall, Lancers untouched while it holds, Marksmen exposed to the enemy's Lancer share.

## Caveats carried into the final answer
- Every factor assumes the pile algebra measured on Health applies to the other stats (ADOPTED) and that damage-dealt
  increases multiply (ADOPTED, Test C); the cut form is OPEN (Test E) and is shown both ways.
- Levels: joiners at level 5; a level-3 joiner's +15 % is worth proportionally less (and dilutes less).
- Copies: passive stat / damage copies stack (measured for Nora's damage rows; stat copies Test D); a second Cara adds
  a second -20 % into the same divisor (x1.40 total, 1.17 marginal); a second Gisela: (1.60/1.30) x1.23 marginal.
- Enemy-dependent: the enemy's Lancer share sets the value of Marksman protection; the enemy's own cuts on your stats
  decide whether "buff the cut stat" (signed-sum upside) applies.
- Catalog rows that are OPEN or MISENCODED among candidates: Gwen S1 (permanent all-enemy), Wayne S1 (flattened extra
  attack), Flint S1 (fires as a K_skill burst), Logan S1 (Turn-based), Gordon S1, Ahmose S1 (pause), Dominic S1
  (Normal-only tag), Xura S1 (channel disagreement).
