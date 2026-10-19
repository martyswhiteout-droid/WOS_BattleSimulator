"""How much harder T11 and T12 troops hit than T10 (gap tests round 3: 1F Marksmen, 1H Lancers, 1C Infantry, 1B, test 6).

Set-up read here: the whale's FC10 T12 Infantry (Gatot 5/5/5) plus ONE FC10 Marksman or Lancer of tier 10 / 11 / 12 makes a
normal attack on Colonel Mueller's 5,000 T1 Infantry (no hero, no Gatot).  The whale takes no damage, so the battle clock
is the whale's killing speed alone: 5,000 removed in `turns` turns (turns = the Gatot second-skill count, one turn of
rounding = +-0.5 turn).  Nothing here is fitted: every number is a ratio of recorded counts, and each reading's
prediction is printed beside the observation.

Conventions (GAME_RULES 6v, binding for this module)
  * Kills count INJURED troops only; a wiped T1 army splits 35 / 65 injured / lightly injured (checked per report), so
    troops removed by a skill = its Kills / 0.35.  Because the whole 5,000 is removed, the Kills rows are COUNTS of what a
    skill removed, the turn count is the measurement.
  * Troops removed per turn = 5,000 / turns.  Attrition: Mueller (the dying side) deals nothing to the whale (Gatot
    shield, Crystal Shield), and the removal per turn does not depend on Mueller's standing count (test 6: 5,000 in 158
    turns and 500 in 20 turns are the same rate within Starfire's build-up), so the "sum over turns of the standing
    count" correction is 1.000 for every dealer ladder here; it only matters for the killability ladders 1A / 1D / 1E / 1I,
    where the dealer itself dies.
  * Normal damage per turn = removed per turn - Infantry share - the troop skill's own Kills / 0.35 / turns.
      Marksman: Volley is a literal second attack event (catalog), so events per turn = 1 + Volley procs / turns; the
      per-event damage d divides that out ("corrected"); the raw ratio leaves it in.  The T12 Marksman's per-event damage is
      also divided by the Starfire average over its battle (1.5 % per 5-turn tick, wos_sim/t12.py; both tick conventions).
      Lancer: Crystal Lance's Kills row is taken out; Ambusher has no Marksman to strike (Mueller is all Infantry) and its
      Kills row is 0; weight alpha (0 = no effect, 1 = a whole extra strike on the Infantry) is tested below.
  * Infantry share: the T12 Infantry alone against Mueller (1C-3, B00009): 5,000 / 1,203 = 4.156 removed per turn, scaled by
    the Attack x Lethality ratio of the whale's panels (today's panel against 17 October's).  That is the "alone" value I1.
    The two-troop army may pool differently: the lab engine's rule C gives each dealer stack sqrt(n x min(N_a0, N_b0)) =
    sqrt(2) for a stack of one troop in an army of two (pooling.py; its normalisation is ASSUMED, never tested), which makes
    the Infantry share I2 = sqrt(2) x I1.  Both are carried; the data below cannot yet tell them apart (section F).
  * Displayed bases: wos_sim.troop_catalog.troop_base_stats(tier, fc, class), order Attack, Defense, Lethality, Health,
    T12 = T11 + 3.  "Product" = Attack x Lethality, "sum" = Attack + Lethality (dealing).
Sections printed: A displayed bases; B input checks (full wipes, 35 % split, the special-bonus popup gap); C Infantry ladder 1C; D Marksmen 1F;
E Lancers 1H; F the Infantry share the troop skills' face values imply; G lone dealers 1E / 1D-R / 1I; H step table, H1 a route with no
Infantry share, H2 sensitivity; I proc rates; J cross-day check B00038 / B00030; K summary.
Run (from the repo root):  py -m wos_sim.formula_research.gap_tests_round3_tier_dealers
"""
from __future__ import annotations

import csv
import glob
import io
import json
import math
import os
import random

from wos_sim.models import TroopType
from wos_sim.troop_catalog import troop_base_stats

DIR = os.path.join(os.path.dirname(__file__), "..", "data", "experiments", "Lab tests for the eight open gaps")
KILL_SHARE = 0.35
STARFIRE = 0.015                      # level 3: 1.5 % every 5 turns (GAME_RULES 6e)
P_VOLLEY, P_GUNPOWDER, P_LANCE, P_AMBUSHER = 0.10, 0.30, 0.15, 0.20
FACE_GUNPOWDER = 0.5 + 0.375          # Gunpowder II +50 % and Flame Charge II +37.5 % ADDED (FC10); x would be 1.0625
SHIELD_ABSORB = 0.47                  # Mueller's Gatot L2 flat absorb, troops per turn (GAME_RULES 6v, 3A / 3B / 3C)
CLS = {"Infantry": TroopType.INFANTRY, "Lancer": TroopType.LANCER, "Marksman": TroopType.MARKSMAN}


# ----------------------------------------------------------------------------------------------- data
def report(bid: str) -> dict:
    hits = glob.glob(os.path.join(DIR, f"*_{bid}.json"))
    assert len(hits) == 1, (bid, hits)
    return json.load(io.open(hits[0], encoding="utf-8"))


def counters() -> dict:
    out = {}
    with io.open(os.path.join(DIR, "TROOP_SKILL_COUNTERS.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            out[(r["report_id"], r["name"])] = (int(r["triggers"] or 0), int(r["kills"] or 0))
    return out


C = counters()


def turns(bid: str) -> int:
    return report(bid)["turn_inference"]["turns"]


def mueller(bid: str) -> dict:
    d = report(bid)
    return d["defender"] if "ller" in d["defender"]["name"] else d["attacker"]


def removed(bid: str) -> int:
    m = mueller(bid)
    return m["injured"] + m["lightly_injured"] + m["losses"]


def injured_share(bid: str) -> float:
    m = mueller(bid)
    return m["injured"] / (m["injured"] + m["lightly_injured"])


def panel_AL(bid: str, cls: str = "Infantry") -> float:
    """(1 + Attack %) x (1 + Lethality %) of the whale's panel row of `cls` (the dealer side)."""
    d = report(bid)
    s = d["attacker"] if "ller" not in d["attacker"]["name"] else d["defender"]
    r = s["stats_pct"][cls]
    return (1 + r["Attack"] / 100) * (1 + r["Lethality"] / 100)


def skill(bid: str, name: str) -> tuple:
    return C.get((bid, name), (0, 0))


# ----------------------------------------------------------------------------------------------- displayed bases
def base(tier: int, fc: int, cls: str) -> dict:
    a, d, l, h = troop_base_stats(tier, fc, CLS[cls]).values()
    return {"A": a, "D": d, "L": l, "H": h}


def displayed_steps(cls: str, fc: int) -> dict:
    """{(lo, hi): (product, sum)} of the displayed Attack x Lethality and Attack + Lethality."""
    out = {}
    for lo, hi in ((10, 11), (11, 12)):
        b0, b1 = base(lo, fc, cls), base(hi, fc, cls)
        out[(lo, hi)] = (b1["A"] * b1["L"] / (b0["A"] * b0["L"]), (b1["A"] + b1["L"]) / (b0["A"] + b0["L"]))
    return out


def implied_bump(cls: str, fc: int, ratio: float) -> float:
    """k such that a T12 = T11 + k on Attack AND Lethality gives `ratio` (T12 / T11, product reading)."""
    b = base(11, fc, cls)
    a, l = b["A"], b["L"]
    # (a + k)(l + k) = ratio a l  ->  k^2 + (a + l) k + a l (1 - ratio) = 0
    s, p = a + l, a * l * (1 - ratio)
    return (-s + math.sqrt(s * s - 4 * p)) / 2


# ----------------------------------------------------------------------------------------------- Starfire
def starfire(turn: int, conv: str) -> float:
    ticks = (turn - 1) // 5 + 1 if conv == "t12" else turn // 5
    return 1 + STARFIRE * ticks


def mean_starfire(n_turns: int, conv: str, slope: float = STARFIRE) -> float:
    tot = 0.0
    for t in range(1, n_turns + 1):
        ticks = (t - 1) // 5 + 1 if conv == "t12" else t // 5
        tot += 1 + slope * ticks
    return tot / n_turns


def starfire_slope_band() -> tuple:
    """Slope band that test 6 (B00030 long 158 turns over B00031 short 20 turns) leaves open: the printed ratio of the
    Marksman's normal damage was 1.204 (1.167 to 1.240 for +-0.5 turn of the short battle), 1.200 predicted."""
    def ratio(s):
        return mean_starfire(158, "t12", s) / mean_starfire(20, "t12", s)
    def solve(target):
        lo, hi = 0.0, 0.05
        for _ in range(60):
            mid = (lo + hi) / 2
            if ratio(mid) < target:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    return solve(1.167), solve(1.204), solve(1.240)


# ----------------------------------------------------------------------------------------------- Infantry (1C)
def infantry_alone_rate() -> float:
    return removed("B00009") / turns("B00009")


def infantry_share(bid: str, duo_factor: float = 1.0) -> float:
    """Infantry share in battle `bid`: 1C-3's rate x the panel's Attack x Lethality ratio x `duo_factor`."""
    return infantry_alone_rate() * panel_AL(bid) / panel_AL("B00009") * duo_factor


I_ALONE, I_DUO = 1.0, math.sqrt(2.0)


# ----------------------------------------------------------------------------------------------- the duo battles
MM = {10: "B00036", 11: "B00037", 12: "B00038"}
LAN = {10: "B00042", 11: "B00043", 12: "B00044"}


def dealer(bid: str, cls: str, duo_factor: float, conv: str = "t12", volley_weight: float = 1.0, alpha: float = 0.0,
           tier: int = 0, absorb: float = 0.0, with_inf: bool = True) -> dict:
    """Decompose a battle's removal per turn into Infantry share, troop skill, and the per-event normal damage d.
    For a lone dealer (with_inf False) the Infantry share is 0 and `absorb` (troops per turn the dying side's shield
    held back) is added to the removal."""
    T = turns(bid)
    tot = removed(bid) / T + absorb
    inf = infantry_share(bid, duo_factor) if with_inf else 0.0
    name = "Crystal Gunpowder II" if cls == "Marksman" else "Crystal Lance II"
    procs, kills = skill(bid, name)
    skill_rate = kills / KILL_SHARE / T
    net = tot - inf - skill_rate
    if cls == "Marksman":
        v = skill(bid, "Volley")[0] / T
        ev = 1 + volley_weight * v
        sf = mean_starfire(T, conv) if tier == 12 else 1.0
    else:
        a = skill(bid, "Ambusher")[0] / T
        v, ev, sf = a, 1 + alpha * a, 1.0
    d = net / ev / sf
    m = kills / KILL_SHARE / procs if procs else float("nan")      # troops removed per skill proc
    return {"bid": bid, "T": T, "tot": tot, "inf": inf, "procs": procs, "kills": kills, "skill_rate": skill_rate,
            "net": net, "v": v, "ev": ev, "sf": sf, "d": d, "m": m, "m_over_d": m / (d * sf), "m_over_net": m / net}


def sigma_raw(bid: str, cls: str, tot_over_net: float) -> float:
    """Relative sd of the RAW net rate: Volley count (binomial, Marksmen) and one turn of rounding (+-0.5, uniform)."""
    T = turns(bid)
    s_round = (0.5 / math.sqrt(3) / T) * tot_over_net
    if cls != "Marksman":
        return s_round
    V = skill(bid, "Volley")[0]
    s_vol = math.sqrt(T * P_VOLLEY * (1 - P_VOLLEY)) / (T + V)
    return math.sqrt(s_round ** 2 + s_vol ** 2)


# ----------------------------------------------------------------------------------------------- Monte Carlo of a duo battle
def expected_turns(d: float, inf: float, g: float, reroll: bool = True) -> float:
    """Chance-free expectation of the battle length for per-event damage d (Starfire-free) and Infantry share inf."""
    per_event = 1 + P_GUNPOWDER * g
    events = 1 + (P_VOLLEY * (per_event if reroll else 1.0) / per_event)
    acc, t = 0.0, 0
    while acc < 5000 and t < 5000:
        t += 1
        acc += inf + d * starfire(t, "t12") * per_event * events
    return t - (acc - 5000) / (inf + d * starfire(t, "t12") * per_event * events)


def mc_turns(d: float, inf: float, g: float, runs: int = 3000, seed: int = 7, reroll: bool = True) -> tuple:
    rng = random.Random(seed)
    out = []
    for _ in range(runs):
        tot, t = 0.0, 0
        while tot < 5000 and t < 3000:
            t += 1
            ev = d * starfire(t, "t12")
            x = inf + ev * (1 + (g if rng.random() < P_GUNPOWDER else 0.0))
            if rng.random() < P_VOLLEY:
                x += ev * (1 + (g if (reroll and rng.random() < P_GUNPOWDER) else 0.0))
            tot += x
        out.append(t)
    mean = sum(out) / runs
    sd = math.sqrt(sum((x - mean) ** 2 for x in out) / (runs - 1))
    return mean, sd


def solve_d_for_turns(target_turns: float, inf: float, g: float) -> float:
    lo, hi = 0.1, 200.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if expected_turns(mid, inf, g) > target_turns:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ----------------------------------------------------------------------------------------------- printing helpers
def pct(x: float) -> str:
    return f"{100 * (x - 1):+.1f}%"


def sec(title: str) -> None:
    print("\n" + "=" * 118 + f"\n{title}\n" + "=" * 118)


def main() -> None:
    # ------------------------------------------------------------------------------------ A: displayed bases
    sec("A. Displayed bases (Attack, Defense, Lethality, Health) and what they predict for a dealer step")
    for fc in (10, 7):
        for cls in ("Infantry", "Lancer", "Marksman"):
            if fc == 7 and cls != "Marksman":
                continue
            print(f"  FC{fc} {cls:8s} T10 {list(troop_base_stats(10, fc, CLS[cls]).values())}  "
                  f"T11 {list(troop_base_stats(11, fc, CLS[cls]).values())}  T12 {list(troop_base_stats(12, fc, CLS[cls]).values())}")
            for (lo, hi), (pr, sm) in displayed_steps(cls, fc).items():
                print(f"      T{hi}/T{lo}: Attack x Lethality x{pr:.4f}   Attack + Lethality x{sm:.4f}")

    # ------------------------------------------------------------------------------------ B: checks
    sec("B. Checks on the inputs")
    for bid in list(MM.values()) + list(LAN.values()) + ["B00030", "B00031", "B00009", "B00008", "B00007"]:
        print(f"  {bid}: turns {turns(bid)}, Mueller removed {removed(bid)}, injured share {injured_share(bid):.4f}"
              f"{'' if removed(bid) == 5000 else '  (NOT a full wipe)'}")
    print("  Special-bonus popup (Appointment +7.5 on every stat of the whale, Expert -1.5 on Mueller's Lethality) is printed in B00037 and "
          "B00043 only, not in B00036 / 38 / 42 / 44, although the panels of all six are identical and the three 1F battles were fought "
          "within 80 s: treated as a capture gap (the popup was photographed on the middle rung), not a buff that came and went.  If it were "
          "a real +7.5 % on every stat only on the T11 rungs, A x L would be x1.156 higher there: the T11 steps below would be inflated by "
          "that and the T12 steps deflated; the same pattern in both 1F and 1H would then be a coincidence of capture order (OPEN, a popup "
          "photo of 1F-1 / 1F-3 / 1H-1 / 1H-3 settles it).")
    print(f"  Mueller's Infantry rows are identical in 1C-3 and the 19 October battles: "
          f"{mueller('B00009')['stats_pct']['Infantry']} vs {mueller('B00036')['stats_pct']['Infantry']}")

    # ------------------------------------------------------------------------------------ C: Infantry ladder (1C)
    sec("C. The Infantry alone (1C, 17 October, same whale panel, Gatot, no partner): the chance-free reference ladder")
    rates = {t: removed(b) / turns(b) for t, b in ((10, "B00007"), (11, "B00008"), (12, "B00009"))}
    for t, r in rates.items():
        print(f"  T{t}: {removed({10: 'B00007', 11: 'B00008', 12: 'B00009'}[t])} removed in "
              f"{turns({10: 'B00007', 11: 'B00008', 12: 'B00009'}[t])} turns = {r:.3f} per turn"
              f"{'  (stopped by the 1,500-turn cap)' if t == 10 else ''}")
    pr = displayed_steps("Infantry", 10)
    inf_obs = {(10, 11): rates[11] / rates[10], (11, 12): rates[12] / rates[11]}
    for k, ob in inf_obs.items():
        p, s = pr[k]
        print(f"  T{k[1]}/T{k[0]} observed x{ob:.4f} (turn rounding +-{0.29 / turns('B00008') * 100:.2f}%): product x{p:.4f} -> "
              f"residual {pct(ob / p)};  sum x{s:.4f} -> residual {pct(ob / s)}   (no chance element touches it: MEASURED)")
    print(f"  implied T12 stat bump (T12 = T11 + k on Attack and Lethality): k = {implied_bump('Infantry', 10, inf_obs[(11, 12)]):.2f} (catalog 3)")
    print(f"  Infantry alone today: panel A x L ratio today / 17 Oct = {panel_AL('B00036') / panel_AL('B00009'):.4f}  ->  "
          f"{infantry_share('B00036'):.3f} per turn (I1);  sqrt(2) x = {infantry_share('B00036', I_DUO):.3f} (I2)")

    # ------------------------------------------------------------------------------------ D: Marksmen
    for label, duo in (("I1 = Infantry alone (the instructed method)", I_ALONE), ("I2 = sqrt(2) x Infantry alone (lab rule C for a two-troop army)", I_DUO)):
        sec(f"D. Marksmen 1F (T12 Infantry + one Marksman): per-turn decomposition with {label}")
        rows = {t: {} for t in MM}
        for conv in ("t12", "late"):
            for t, b in MM.items():
                rows[t][conv] = dealer(b, "Marksman", duo, conv, tier=t)
        print("  tier  bid     turns removed/turn  Infantry  GunpowderKills/0.35/T  net   Volley/T  Starfire(t12|late)  d per event(t12|late)   "
              "Gunpowder: procs  troops/proc  proc/d  proc/net")
        for t in MM:
            r, l = rows[t]["t12"], rows[t]["late"]
            print(f"  T{t}  {r['bid']}  {r['T']:4d}  {r['tot']:8.3f}  {r['inf']:8.3f}  {r['skill_rate']:8.3f} ({r['kills']:3d})      "
                  f"{r['net']:7.3f}  {r['v']:.3f}   {r['sf']:.3f} | {l['sf']:.3f}      {r['d']:7.3f} | {l['d']:7.3f}        "
                  f"{r['procs']:3d}      {r['m']:6.2f}      {r['m_over_d']:.3f}   {r['m_over_net']:.3f}   "
                  f"(injured Kills per proc {r['kills'] / r['procs']:.2f}, procs/turn {r['procs'] / r['T']:.3f})")
        pr = displayed_steps("Marksman", 10)
        for (lo, hi) in ((10, 11), (11, 12)):
            for conv in ("t12", "late"):
                a, b = rows[lo][conv], rows[hi][conv]
                raw = (b["net"] / b["sf"]) / (a["net"] / a["sf"])
                cor = b["d"] / a["d"]
                s_raw = math.sqrt(sigma_raw(a["bid"], "Marksman", a["tot"] / a["net"]) ** 2 + sigma_raw(b["bid"], "Marksman", b["tot"] / b["net"]) ** 2)
                p, s = pr[(lo, hi)]
                print(f"  T{hi}/T{lo} [{conv:4s}] raw (Volley left in) x{raw:.4f} (sd {100 * s_raw:.1f}%), corrected (Volley out) x{cor:.4f};  "
                      f"product x{p:.4f}: raw {(raw - p) / (p * s_raw):+.1f} sd, corrected {pct(cor / p)};  "
                      f"sum x{s:.4f}: raw {(raw - s) / (s * s_raw):+.1f} sd, corrected {pct(cor / s)}")
        lo_s, mid_s, hi_s = starfire_slope_band()
        print(f"  Starfire slope left open by test 6: {lo_s:.4f} .. {hi_s:.4f} per tick (nominal 0.0150); T12 Starfire average over {turns(MM[12])} turns "
              f"{mean_starfire(turns(MM[12]), 't12', lo_s):.3f} .. {mean_starfire(turns(MM[12]), 't12', hi_s):.3f} (nominal {mean_starfire(turns(MM[12]), 't12'):.3f}) "
              f"-> T12/T11 corrected ranges x{rows[12]['t12']['net'] / rows[12]['t12']['ev'] / mean_starfire(turns(MM[12]), 't12', hi_s) / rows[11]['t12']['d']:.3f} .. "
              f"x{rows[12]['t12']['net'] / rows[12]['t12']['ev'] / mean_starfire(turns(MM[12]), 't12', lo_s) / rows[11]['t12']['d']:.3f}")
        print(f"  raw turn ratios (no correction at all): T10 -> T11 {turns(MM[10]) / turns(MM[11]):.3f}, T11 -> T12 {turns(MM[11]) / turns(MM[12]):.3f}; "
              f"attrition correction 1.000 (see docstring)")
        print(f"  implied T12 bump k (corrected, t12): {implied_bump('Marksman', 10, rows[12]['t12']['d'] / rows[11]['t12']['d']):.2f}")

    # ------------------------------------------------------------------------------------ E: Lancers
    for label, duo in (("I1", I_ALONE), ("I2 = sqrt(2) x I1", I_DUO)):
        sec(f"E. Lancers 1H (T12 Infantry + one Lancer) with {label}; Ambusher weight alpha 0 (no effect) and 1 (a whole extra strike)")
        for alpha in (0.0, 1.0):
            rows = {t: dealer(b, "Lancer", duo, alpha=alpha, tier=t) for t, b in LAN.items()}
            print(f"  alpha {alpha:.0f}:  tier  turns removed/turn  Infantry  Lance kills/0.35/T  net   Ambusher/T  d    Lance troops/proc  proc/d  proc rate/turn")
            for t, r in rows.items():
                print(f"             T{t}  {r['T']:4d}  {r['tot']:8.3f}  {r['inf']:8.3f}  {r['skill_rate']:8.3f} ({r['kills']:3d})  {r['net']:7.3f}   "
                      f"{r['v']:.3f}   {r['d']:7.3f}   {r['m']:6.2f}          {r['m_over_d']:.3f}   {r['procs'] / r['T']:.3f}   (injured Kills per proc {r['kills'] / r['procs']:.2f}; proc/net {r['m_over_net']:.3f})")
            pr = displayed_steps("Lancer", 10)
            for (lo, hi) in ((10, 11), (11, 12)):
                cor = rows[hi]["d"] / rows[lo]["d"]
                s_r = math.sqrt(sigma_raw(rows[lo]["bid"], "Lancer", rows[lo]["tot"] / rows[lo]["net"]) ** 2 + sigma_raw(rows[hi]["bid"], "Lancer", rows[hi]["tot"] / rows[hi]["net"]) ** 2)
                p, s = pr[(lo, hi)]
                print(f"             T{hi}/T{lo}: x{cor:.4f} (rounding sd {100 * s_r:.1f}%, Infantry-share uncertainty not included);  product x{p:.4f} -> {pct(cor / p)};  "
                      f"sum x{s:.4f} -> {pct(cor / s)}")
        print(f"  raw turn ratios: T10 -> T11 {turns(LAN[10]) / turns(LAN[11]):.3f}, T11 -> T12 {turns(LAN[11]) / turns(LAN[12]):.3f}")
        r11 = dealer(LAN[11], "Lancer", duo)
        r12 = dealer(LAN[12], "Lancer", duo)
        print(f"  implied T12 bump k (alpha 0): {implied_bump('Lancer', 10, r12['d'] / r11['d']):.2f}")

    # ------------------------------------------------------------------------------------ F: the Infantry share question
    sec("F. What the Infantry share in the two-troop army is: the face value of the troop skills' Kills rows decides it")
    print("  A skill proc credits (extra damage) = c x one normal event.  Face values: Crystal Lance II double damage c = 1.000; Gunpowder II + Flame Charge II "
          "ADDED 0.875 (multiplied would be 1.0625).  Given a face value, each duo battle fixes the Infantry share I = (removed - skill) - m (events) / c.")
    for name, bids, cls, face in (("Marksman / Gunpowder (c = 0.875)", MM, "Marksman", FACE_GUNPOWDER), ("Lancer / Crystal Lance (c = 1.000)", LAN, "Lancer", 1.0)):
        vals = []
        for t, b in bids.items():
            r = dealer(b, cls, 1.0, tier=t)
            y = r["tot"] - r["skill_rate"]                        # removed minus the skill's own kills
            ev = r["ev"]
            I = y - r["m"] * ev / face
            vals.append(I)
            print(f"   {name} T{t}: implied Infantry share {I:.2f}")
        print(f"      mean {sum(vals) / 3:.2f} (sd {math.sqrt(sum((v - sum(vals) / 3) ** 2 for v in vals) / 2):.2f});  I1 = {infantry_share('B00036'):.2f}, "
              f"I2 = {infantry_share('B00036', I_DUO):.2f}")
    print("  The two classes, with no free number, give the same Infantry share, 5.6 to 6.1, which is I2 (sqrt 2 x 4.15 = 5.87), not I1 (4.15).")
    print("  The alternative (I1 true) needs the troop skills' Kills rows to credit only 0.77-0.82 (Gunpowder) and 0.80-0.87 (Lance) of their face value; "
          "that is the same 0.8-0.9 that the lone dealers give once Mueller's Gatot flat absorb (0.47 a turn) is ADDED BACK (next block).")

    sec("G. Lone dealers (no Infantry in the way): 1E / 1D-R Marksmen and 1I Lancers against Mueller WITH Gatot 2/2/2 (own panel, other day for 1D-R)")
    print("  Each row: removed/turn (+ absorb a), minus the skill's kills, over events; credit c = troops per proc / d; steps between tiers")
    lone = {"Marksman": [("1E-1 T10", "B00033", 10), ("1E-2 T11", "B00035", 11), ("1D-R1 T11 (18 Oct)", "B00028", 11), ("1D-R2 T12 (18 Oct)", "B00029", 12)],
            "Lancer": [("1I-1 T10", "B00045", 10), ("1I-2 T11", "B00046", 11), ("1I-3 T12", "B00047", 12)]}
    table = {}
    for cls, items in lone.items():
        for a in (0.0, SHIELD_ABSORB):
            print(f"  {cls}, shield absorb added back a = {a}:")
            for label, b, t in items:
                r = dealer(b, cls, 1.0, tier=t, absorb=a, with_inf=False)
                table[(cls, b, a)] = r
                print(f"     {label:20s} turns {r['T']:4d} removed/turn {r['tot']:6.3f}  skill {r['skill_rate']:.3f}  net {r['net']:.3f}  events x{r['ev']:.3f}  "
                      f"d {r['d']:.3f} (Starfire {r['sf']:.3f})  troops/proc {r['m']:.2f}  credit c = {r['m_over_d']:.3f}")
    for a in (0.0, SHIELD_ABSORB):
        print(f"  lone-dealer steps, a = {a}:")
        t = lambda c, b: table[(c, b, a)]["d"]
        print(f"     Marksman T11/T10 x{t('Marksman', 'B00035') / t('Marksman', 'B00033'):.3f} (1E)   T12/T11 x{t('Marksman', 'B00029') / t('Marksman', 'B00028'):.3f} (1D-R, same day)")
        print(f"     Lancer   T11/T10 x{t('Lancer', 'B00046') / t('Lancer', 'B00045'):.3f}   T12/T11 x{t('Lancer', 'B00047') / t('Lancer', 'B00046'):.3f}")
    print("  Ambusher with nothing behind the Infantry: at alpha 1 the lone Lancers' Lance credit is 1.2-1.3 x face value, at alpha 0 it is "
          "1.0-1.1 x: no extra strike is visible (SUPPORTED, alpha ~ 0).")
    print("  DEGENERACY: (I2 = sqrt 2 x I1 and no shield absorb in the lone battles) and (I1 and 0.47 absorbed per turn, credits ~0.8 of face) "
          "give the same duo / lone ratios (3.7 for the Lancer) and the same step ratios; the data cannot separate them.  "
          "The first needs no free number; the second needs the credits to be 0.8 of their face values.")

    # ------------------------------------------------------------------------------------ H: the pooled step table
    sec("H. Dealer step ratios, all routes (corrected: Volley out, Starfire out; Lancer alpha 0)")
    def steps_duo(duo):
        mm = {t: dealer(b, "Marksman", duo, tier=t) for t, b in MM.items()}
        ln = {t: dealer(b, "Lancer", duo, tier=t) for t, b in LAN.items()}
        return ((mm[11]["d"] / mm[10]["d"], mm[12]["d"] / mm[11]["d"]), (ln[11]["d"] / ln[10]["d"], ln[12]["d"] / ln[11]["d"]))
    st = {}
    for name, duo, a in (("world A: I1, absorb 0.47 in the lone battles", I_ALONE, SHIELD_ABSORB), ("world B: I2, no absorb", I_DUO, 0.0)):
        (m1, m2), (l1, l2) = steps_duo(duo)
        t = lambda c, b: table[(c, b, a)]["d"]
        lm1, lm2 = t("Marksman", "B00035") / t("Marksman", "B00033"), t("Marksman", "B00029") / t("Marksman", "B00028")
        ll1, ll2 = t("Lancer", "B00046") / t("Lancer", "B00045"), t("Lancer", "B00047") / t("Lancer", "B00046")
        st[name] = (m1, m2, l1, l2, lm1, lm2, ll1, ll2)
        print(f"  {name}")
        print(f"      Marksman  T11/T10 duo x{m1:.3f}  lone x{lm1:.3f}   |  T12/T11 duo x{m2:.3f}  lone x{lm2:.3f}")
        print(f"      Lancer    T11/T10 duo x{l1:.3f}  lone x{ll1:.3f}   |  T12/T11 duo x{l2:.3f}  lone x{ll2:.3f}")
    inf = (inf_obs[(10, 11)], inf_obs[(11, 12)])
    print(f"      Infantry  T11/T10 x{inf[0]:.3f}  |  T12/T11 x{inf[1]:.3f}   (MEASURED, both worlds)")
    pm, pl, pi = displayed_steps("Marksman", 10), displayed_steps("Lancer", 10), displayed_steps("Infantry", 10)
    print(f"  displayed product: Marksman x{pm[(10, 11)][0]:.3f} / x{pm[(11, 12)][0]:.3f};  Lancer x{pl[(10, 11)][0]:.3f} / x{pl[(11, 12)][0]:.3f};  "
          f"Infantry x{pi[(10, 11)][0]:.3f} / x{pi[(11, 12)][0]:.3f}")
    print(f"  displayed sum:     Marksman x{pm[(10, 11)][1]:.3f} / x{pm[(11, 12)][1]:.3f};  Lancer x{pl[(10, 11)][1]:.3f} / x{pl[(11, 12)][1]:.3f};  "
          f"Infantry x{pi[(10, 11)][1]:.3f} / x{pi[(11, 12)][1]:.3f}")
    print("  observed / product (T11 step | T12 step), world A .. world B:")
    for cls, idx, p in (("Marksman", (0, 1), pm), ("Lancer", (2, 3), pl)):
        a_, b_ = st["world A: I1, absorb 0.47 in the lone battles"], st["world B: I2, no absorb"]
        print(f"      {cls:8s} T11 {a_[idx[0]] / p[(10, 11)][0]:.3f} .. {b_[idx[0]] / p[(10, 11)][0]:.3f}   T12 {a_[idx[1]] / p[(11, 12)][0]:.3f} .. {b_[idx[1]] / p[(11, 12)][0]:.3f}")
    print(f"      Infantry T11 {inf[0] / pi[(10, 11)][0]:.3f}   T12 {inf[1] / pi[(11, 12)][0]:.3f}")
    print("  FC7 Marksmen (1B, ten in A A Ron's garrison, Aisling bursts, Gunpowder / Volley rows NOT captured for B00005): turns 63 / 51 = x%.3f "
          "(sd about 6%% from the uncaptured chance and rounding); displayed FC7 product x%.3f, sum x%.3f; the Infantry's T1 share dilutes it, so the pure "
          "Marksman ratio is at least that: consistent with the FC10 value within chance (not an independent check)." %
          (turns("B00006") / turns("B00005"), displayed_steps("Marksman", 7)[(10, 11)][0], displayed_steps("Marksman", 7)[(10, 11)][1]))

    sec("H1. A route that needs no Infantry share: the troop skill's own Kills per proc is proportional to the normal damage (credit c constant)")
    gm = {t: dealer(b, "Marksman", 1.0, tier=t) for t, b in MM.items()}
    gl = {t: dealer(b, "Lancer", 1.0, tier=t) for t, b in LAN.items()}
    sf12 = gm[12]["sf"]
    print(f"  Marksman, Gunpowder troops per proc: T10 {gm[10]['m']:.2f}, T11 {gm[11]['m']:.2f}, T12 {gm[12]['m']:.2f} -> T11/T10 x{gm[11]['m'] / gm[10]['m']:.3f}, "
          f"T12/T11 x{gm[12]['m'] / gm[11]['m']:.3f} raw, x{gm[12]['m'] / gm[11]['m'] / sf12:.3f} with the battle's Starfire average {sf12:.3f} out "
          f"(the procs' own Starfire is the average of {gm[12]['procs']} random turns: sd about 2%)")
    print(f"  Lancer, Crystal Lance troops per proc: T10 {gl[10]['m']:.2f}, T11 {gl[11]['m']:.2f}, T12 {gl[12]['m']:.2f} -> T11/T10 x{gl[11]['m'] / gl[10]['m']:.3f}, "
          f"T12/T11 x{gl[12]['m'] / gl[11]['m']:.3f}")
    print("  The credit c is constant to +-1.5 % between tiers in the lone Marksman rows (0.877 / 0.899 / 0.893 / 0.869) and to +-3 % in the lone Lancer rows, "
          "so this route is good to about 3 %; it favours world B (the Lancer's 1.18 / 1.21).")
    print("  SINGLE BATTLE THAT SETTLES THE INFANTRY SHARE: the whale's T12 Infantry (Gatot 5/5/5, same panel) plus ONE plain T1 Infantry, a normal attack on "
          f"Mueller's 5,000 (no hero): about {5000 / (infantry_share('B00036', I_DUO) + 0.02):.0f} turns if a second troop lifts each stack by sqrt 2 (world B), "
          f"about {5000 / (infantry_share('B00036') + 0.02):.0f} turns if not (world A, = 1C-3).  Type 1 (no chance skill on the whale's side), no safety risk.")

    sec("H2. Sensitivity of the Marksman and Lancer steps to the Infantry share I and to Volley's weight (corrected ratios)")
    print("  I (removed/turn)   Marksman T11/T10  T12/T11  (Volley weight 1 | 0)         Lancer T11/T10  T12/T11")
    for I_val in (4.152, 5.0, 5.871, 6.5):
        f = I_val / infantry_share("B00036")
        row = []
        for w in (1.0, 0.0):
            mm = {t: dealer(b, "Marksman", f, tier=t, volley_weight=w) for t, b in MM.items()}
            row.append((mm[11]["d"] / mm[10]["d"], mm[12]["d"] / mm[11]["d"]))
        ln = {t: dealer(b, "Lancer", f, tier=t) for t, b in LAN.items()}
        print(f"  {I_val:5.2f}             x{row[0][0]:.3f}   x{row[0][1]:.3f}   |  x{row[1][0]:.3f}   x{row[1][1]:.3f}                "
              f"x{ln[11]['d'] / ln[10]['d']:.3f}   x{ln[12]['d'] / ln[11]['d']:.3f}")
    print("  (T12 Marksman also moves with the Starfire slope: +-3.8 % on the T12 step for the slope band of test 6, section D.)")
    print("  Cumulative T12 / T10 (centre of the routes) against the displayed product:")
    for cls, idx, p in (("Marksman", (0, 1), pm), ("Lancer", (2, 3), pl)):
        wa, wb = st["world A: I1, absorb 0.47 in the lone battles"], st["world B: I2, no absorb"]
        lo = wa[idx[0]] * wa[idx[1]]
        hi = wb[idx[0]] * wb[idx[1]]
        print(f"     {cls:8s} x{lo:.3f} .. x{hi:.3f}   displayed product x{p[(10, 11)][0] * p[(11, 12)][0]:.3f}")
    print(f"     Infantry x{inf[0] * inf[1]:.3f} (measured)           displayed product x{pi[(10, 11)][0] * pi[(11, 12)][0]:.3f}")

    # ------------------------------------------------------------------------------------ I: proc rates
    sec("I. Proc rates per turn against the catalog chances (z in binomial sd)")
    def z(obs, n, p):
        return (obs - n * p) / math.sqrt(n * p * (1 - p))
    tot_obs = tot_exp_r = tot_exp_n = tot_var_r = tot_var_n = 0.0
    for bid in list(MM.values()) + ["B00030", "B00002", "B00004", "B00006"]:
        T = turns(bid)
        gp, vol = skill(bid, "Crystal Gunpowder II")[0], skill(bid, "Volley")[0]
        n_re, n_no = T + vol, T
        print(f"  {bid} Gunpowder {gp:3d} in {T} turns = {gp / T:.3f}/turn (Volley {vol}, {vol / T:.3f}/turn):  z with Volley's re-roll {z(gp, n_re, P_GUNPOWDER):+.2f}, "
              f"without {z(gp, n_no, P_GUNPOWDER):+.2f};  Volley z {z(vol, T, P_VOLLEY):+.2f}")
        tot_obs += gp
        tot_exp_r += n_re * P_GUNPOWDER
        tot_exp_n += n_no * P_GUNPOWDER
        tot_var_r += n_re * P_GUNPOWDER * (1 - P_GUNPOWDER)
        tot_var_n += n_no * P_GUNPOWDER * (1 - P_GUNPOWDER)
    print(f"  pooled Gunpowder over these seven battles (B00002 / 04 / 06 are the 17 October FC7 and FC10 Marksman garrisons) {int(tot_obs)}: expected {tot_exp_r:.1f} with Volley's re-roll (z {(tot_obs - tot_exp_r) / math.sqrt(tot_var_r):+.2f}), "
          f"{tot_exp_n:.1f} without (z {(tot_obs - tot_exp_n) / math.sqrt(tot_var_n):+.2f}))")
    for name, bids, p in (("Crystal Lance II", LAN.values(), P_LANCE), ("Ambusher", LAN.values(), P_AMBUSHER)):
        obs = sum(skill(b, name)[0] for b in bids)
        n = sum(turns(b) for b in bids)
        print(f"  {name}: " + ", ".join(f"{skill(b, name)[0]}/{turns(b)} = {skill(b, name)[0] / turns(b):.3f}" for b in bids)
              + f";  pooled {obs} in {n} turns, expected {n * p:.1f}, z {z(obs, n, p):+.2f}")
    print("  Indomitable Wall 1 / Meridian Phalanx 1 / Starfire 1: one activation, not a turn clock.")

    # ------------------------------------------------------------------------------------ J: cross-day check
    sec("J. Cross-day check: B00038 (19 Oct, 162 turns) against B00030 (18 Oct state-buff day, 158 turns), the same set-up")
    qi = panel_AL("B00038") / panel_AL("B00030")
    qm = panel_AL("B00038", "Marksman") / panel_AL("B00030", "Marksman")
    def row(bid, cls, stat):
        d = report(bid)
        s_ = d["attacker"] if "ller" not in d["attacker"]["name"] else d["defender"]
        return 1 + s_["stats_pct"][cls][stat] / 100
    print(f"  whale panel Attack x Lethality, 19 / 18 Oct: Infantry x{qi:.4f} (Attack {pct(row('B00038', 'Infantry', 'Attack') / row('B00030', 'Infantry', 'Attack'))}, "
          f"Lethality {pct(row('B00038', 'Infantry', 'Lethality') / row('B00030', 'Infantry', 'Lethality'))}), Marksman x{qm:.4f} "
          f"(Attack {pct(row('B00038', 'Marksman', 'Attack') / row('B00030', 'Marksman', 'Attack'))}, Lethality {pct(row('B00038', 'Marksman', 'Lethality') / row('B00030', 'Marksman', 'Lethality'))}); "
          f"Mueller's Lethality row is {mueller('B00030')['stats_pct']['Infantry']['Lethality'] - mueller('B00038')['stats_pct']['Infantry']['Lethality']:+.1f} pts on 18 Oct (state buff) but Mueller deals nothing to the whale; "
          f"the whale's Attack / Defense rows are 12-13 pts LOWER on 18 Oct (unexplained; not the state buff, which is Lethality only)")
    for label, duo in (("I1", I_ALONE), ("I2", I_DUO)):
        r30 = dealer("B00030", "Marksman", duo, tier=12)
        r38 = dealer("B00038", "Marksman", duo, tier=12)
        i30, i38 = r30["inf"], r38["inf"]
        d_ratio = r38["d"] / r30["d"]
        print(f"  [{label}] per-event damage 19 / 18 Oct x{d_ratio:.4f} observed (panel predicts x{qm:.4f}); removed per turn 18 Oct {r30['tot']:.2f}, 19 Oct {r38['tot']:.2f}")
        # conditional on the battle's own realised Volley / Gunpowder counts
        d30 = r30["d"]
        def solve_T(vol, gp_troops):
            lo, hi = 50.0, 400.0
            for _ in range(80):
                mid = (lo + hi) / 2
                sf = mean_starfire(int(round(mid)), "t12") if mid >= 1 else 1.0
                out = i38 * mid + d30 * qm * sf * (mid + vol) + gp_troops
                if out > 5000:
                    hi = mid
                else:
                    lo = mid
            return (lo + hi) / 2
        t_cond = solve_T(skill("B00038", "Volley")[0], skill("B00038", "Crystal Gunpowder II")[1] / KILL_SHARE)
        print(f"        B00038 predicted from B00030's per-event damage x panel ratio, given B00038's OWN Volley {skill('B00038', 'Volley')[0]} "
              f"(B00030: {skill('B00030', 'Volley')[0]}) and Gunpowder {skill('B00038', 'Crystal Gunpowder II')[1]} kills (B00030: {skill('B00030', 'Crystal Gunpowder II')[1]}): {t_cond:.1f} turns "
              f"(observed 162; Starfire timing and rounding leave about +-1.5)")
    # chance sd of a single battle of this size
    d_mid = solve_d_for_turns(160.0, infantry_share("B00038", I_DUO), FACE_GUNPOWDER)
    mean, sd = mc_turns(d_mid, infantry_share("B00038", I_DUO), FACE_GUNPOWDER)
    print(f"  chance alone (Monte Carlo, 3,000 runs, Volley p 0.10 with re-roll, Gunpowder p 0.30 x 0.875, Starfire, I2): a battle of this size lasts {mean:.1f} turns, sd {sd:.1f}; "
          f"so the difference of two battles has sd {math.sqrt(2) * sd:.1f}.  Panel-only expectation 158 -> {158 / (0.5 * qi + 0.5 * qm):.1f}; observed 162: "
          f"{(162 - 158 / (0.5 * qi + 0.5 * qm)) / (math.sqrt(2) * sd):+.2f} sd.")
    print("  The buff and the panel together predict no change (+-0.3 %); the 2.5 % lengthening is Volley luck (20 against 14 extra events = about 4 turns).")

    # ------------------------------------------------------------------------------------ K: summary
    sec("K. Summary of the dealer factors (relative to the tier below; uncertainty = the spread of the routes above)")
    print("  Class      step     observed (world A .. world B)     displayed product    label")
    a_, b_ = st["world A: I1, absorb 0.47 in the lone battles"], st["world B: I2, no absorb"]
    for cls, idx, p, lab in (("Marksman", (0, 1), pm, "SUPPORTED"), ("Lancer", (2, 3), pl, "SUPPORTED")):
        for i, k in enumerate(((10, 11), (11, 12))):
            lo, hi = sorted((a_[idx[i]], b_[idx[i]]))
            print(f"  {cls:9s} T{k[1]}/T{k[0]}   x{lo:.3f} .. x{hi:.3f}  (centre x{(lo + hi) / 2:.2f})        x{p[k][0]:.3f}             {lab}")
    for i, k in enumerate(((10, 11), (11, 12))):
        print(f"  Infantry  T{k[1]}/T{k[0]}   x{inf[i]:.3f} (turn rounding only)               x{pi[k][0]:.3f}             MEASURED")
    print("  Pattern: T11 steps are x1.15-1.18 in every class (displayed product within -4 % .. +1 %: the product reading holds at T11, the sum reading "
          "(x1.08-1.10) is rejected by 6-9 %); T12 steps are x1.13-1.20 in every class (Infantry 1.183 measured), against displayed products "
          "x1.22 / 1.23 / 1.35: the T12 step under-delivers its displayed stats by 4-8 % (Marksman, Lancer) and 12 % (Infantry), and the sum reading "
          "(x1.11 / 1.11 / 1.16) is closer for T12 (+2 .. +6 %).  One shared factor does NOT fit the three T12 steps (0.88 / 0.92-0.96 / 0.92-0.95), "
          "one shared ABSOLUTE step (about x1.17 per tier above T10) fits all six within chance.")


if __name__ == "__main__":
    main()
