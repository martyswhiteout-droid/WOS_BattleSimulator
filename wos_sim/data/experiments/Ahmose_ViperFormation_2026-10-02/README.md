# Ahmose Viper Formation ladder, 2026-10-02

Three canonical v2 JSON reports from Martin's screenshots (sources/). Attacker [Lab]minimart, 1 ordinary T6 Infantry with
Gatot; defender [RTS]MartysOtherFarm, 4 ordinary T1 Infantry with Ahmose. Only Ahmose's Skill 1 level changes; both stat
panels are identical in all three. All three are attacker victories. Type 1.

| Report | Viper Formation | Infantry cut (tooltip) | Gatot S2 / turns | Ahmose S1 counter | Defender injured / lightly injured |
|---|---|---:|---:|---:|---|
| AV01 | level 1 | 10% | 264 | 53 | 3 / 1 |
| AV02 | level 2 | 25% | 277 | 55 | 2 / 2 |
| AV03 | level 3 | 40% | 287 | 57 | 2 / 2 |

Panels: defender Infantry Attack 155.2%, Defense 145.2%, Lethality 0.0%, Health 0.0%; attacker Infantry 172.8% / 170.8% /
10.0% / 2.0%.

Not captured: Gatot's skill levels, the levels of Ahmose's Skill 2 and Skill 3, hero levels and stars, the special-bonus
popup and the participant cards. There is no battle without Ahmose in this series.

The Ahmose counter equals floor((turns + 1) / 5) here and in the 2026-09-29 ladder (134 at 673 turns, 141 at 705):
the skill triggers on turns 4, 9, 14, ...

Analysis: `py -m wos_sim.formula_research.ahmose_viper_20261002`.
