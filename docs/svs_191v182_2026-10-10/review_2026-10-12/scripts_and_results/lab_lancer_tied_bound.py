"""DIAGNOSTIC bound (report only, nothing fitted): the Lancer-tied skills of the replacements with the side's Lancers gone.
The lab keeps a thin Lancer group alive until the Infantry front is gone (front-class absorption), so Ursar S3 ('Lancers deal
... every 2 attacks') and Dominic S2 ('his Lancers ... per attack') fire all battle there.  In the real KRS rallies the
thin Lancer group was wiped (visible participants: 0 % kept in B00014, B00023-B00026, 19 % in B00022) and the 191 side's
Ursar S3 fired 1-9 times against S2 4-34.  Bound: the tied skill removed from the captain entry (slots), all else as the
plain swap, same seeds.  Truth for a side whose Lancers die early lies between the plain swap and this bound."""
import copy, dataclasses, io, json, statistics
import lab_lancer_swap as sw
from wos_sim.formula_research.lab_engine import Options, adapters, heroes, simulate
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import Matchup

_orig = heroes.side_spec_from_profile
DROP = {}

def patched(side, frozen, seoyoon_via_channels=True, **opts):
    spec = _orig(side, frozen, seoyoon_via_channels, **opts)
    if spec is None or not DROP:
        return spec
    ents = []
    for e in spec.entries:
        if e.role == "captain" and e.hero in DROP:
            e = dataclasses.replace(e, slots=tuple(s for s in e.slots if s != DROP[e.hero]))
        ents.append(e)
    return dataclasses.replace(spec, entries=tuple(ents))

heroes.side_spec_from_profile = patched

def run(b, role, hero, n=30):
    bb_in = copy.deepcopy(b); side = bb_in[role]
    slot = [k for k, v in side["lead_heroes"].items() if v == "Karol"][0]; side["lead_heroes"][slot] = hero
    m = Matchup(serialize.profile_from_dict(bb_in["att"]), serialize.profile_from_dict(bb_in["def"]))
    bb = adapters.battle_from_real(m)
    krs = "attacker" if role == "att" else "defender"; en = "defender" if role == "att" else "attacker"
    e0 = sum(u["count"] for u in bb["def_army" if role == "att" else "att_army"]); k0 = sum(u["count"] for u in bb["att_army" if role == "att" else "def_army"])
    w, ki, lo, trig = 0, [], [], {}
    for s in range(n):
        r = simulate(bb["att_army"], bb["def_army"], bb["att_kit"], bb["def_kit"], Options(seed=s, beyond_table="t10_standin"))
        w += r.scored_winner == krs; ki.append(e0 - r.survivors[en]); lo.append(k0 - r.survivors[krs])
        for k, v in (r.hero_triggers or {}).items():
            if k[0] == krs and k[2] == hero:
                trig.setdefault(k[3], []).append(v)
    return {"win": w / n, "killed": statistics.mean(ki), "lost": statistics.mean(lo), "trig": {k: statistics.mean(v) for k, v in trig.items()}}

ids = "B00003 B00005 B00006 B00007 B00009 B00020 B00014 B00022 B00023 B00024 B00025 B00026".split()
bs = {b["id"]: b for b in sw.er.build()}
main = {}
import glob
for f in glob.glob(str(sw.OUT / "lab_lancer_swap_results_30_*.json")):
    main.update(json.load(io.open(f, encoding="utf-8")))
res = {}
for bid in ids:
    b = bs[bid]; role = sw.krs_role(b); k = main[bid]["variants"]["Karol"]
    for hero, slotno in (("Ursar", 3), ("Dominic", 2)):
        DROP.clear(); DROP[hero] = slotno
        x = run(b, role, hero)
        DROP.clear()
        p = main[bid]["variants"][hero]
        res[f"{bid} {hero}"] = x
        print(bid, f"{hero} without S{slotno}", "win", round(x["win"], 2), f"(plain {p['win_share']:.2f}, Karol {k['win_share']:.2f})",
              "killed vs Karol", f"{(x['killed']/k['enemy_killed_mean']-1)*100:+.0f}%", f"(plain {(p['enemy_killed_mean']/k['enemy_killed_mean']-1)*100:+.0f}%)",
              "lost vs Karol", f"{(x['lost']/k['krs_lost_mean']-1)*100:+.0f}%", f"(plain {(p['krs_lost_mean']/k['krs_lost_mean']-1)*100:+.0f}%)", x["trig"], flush=True)
json.dump(res, io.open(sw.OUT / "lab_lancer_tied_bound.json", "w", encoding="utf-8"), indent=1)
