"""Catalog-wide audit of every TIMED MODIFIER row (Gen-16 QA gate probe, 2026-09-28; see ENGINE_HANDOFF_refresh_window.md).

For every hero in the SkillBook, lead its own class in a long rally (rate=3), record
the turns each captain skill activates and the turns each timed modifier row is
actually applied inside _build_mods, and compare with the engine's OWN declared
window: start = _effect_start_turn(skill, fired_turn) (= fired+1 for Ahmose S1's
attack pause), or fired+1 for Renee's mark companions (S2/S3, activated by S1),
lasting _row_duration_turns(skill, row) turns.  (Round 1's probe assumed start =
fired turn for every skill, which is why Ahmose S1 printed an end-of-battle
off-by-one; this version uses the engine's declared start.)
DARK = applied on fewer turns than declared; OVER = applied on turns outside every
declared window.
PER-ATTACK chance effects (Mia S1, Flora S1, Reina S2 - owner rule 2026-10-01, PATCH_NOTES.md,
pvp_turn_engine._is_per_attack_effect) have no window: each class's proc affects THAT ATTACK ONLY,
so "applied on the union of the declared windows" is not their contract. They are printed as SKIP
lines and pinned by predictor/tests/test_per_attack_effects.py instead.
Run:  py scripts/refresh_window_sweep.py <repo_root> [Hero ...]   (e.g. "E:/WOS/Battle Simulator" Ursar Vulcanus)
"""
import random
import sys
from collections import defaultdict

root = sys.argv[1]
only = set(sys.argv[2:])
sys.path.insert(0, root)
from wos_sim import pvp_turn_engine as te  # noqa: E402
from wos_sim.loader import load_skill_book, _catalog_heroes  # noqa: E402
from wos_sim.predictor import construct  # noqa: E402
from wos_sim.predictor.profiles import ClassQuality, Matchup, SideProfile  # noqa: E402

CL = ("Infantry", "Lancer", "Marksman")
ST = ("Attack", "Defense", "Lethality", "Health")
skipped = []   # (hero, slot) of per-attack chance effects, printed as SKIP lines


def side(role, leads, pv):
    return SideProfile(role=role, troops_total=1_000_000, panel={(c, s): pv for c in CL for s in ST},
                       formation={"Infantry": 0.4, "Lancer": 0.3, "Marksman": 0.3},
                       quality={c: ClassQuality(tier=6, fc=1, t12_stack=0) for c in CL},
                       lead_heroes=leads, joiners=[], widgets_in_panel=True)


def audit(hero, cls):
    con = construct.build(Matchup(side("rally", {cls: hero}, 5.0), side("garrison", {}, 5.01)),
                          apply_legacy_skills=False)
    params = dict(con.engine_params)
    params["rate"] = 3.0
    defs = te.skill_defs_from_matchup(con, params)
    applied = defaultdict(set)
    fired = defaultdict(list)
    state = {"turn": None}
    ob, oa, otc = te._build_mods, te._apply_row_to_mods, te._trigger_count_for_skill

    def build_wrap(base, active, turn, a, d, dependents=None):
        state["turn"] = turn
        try:
            return ob(base, active, turn, a, d, dependents)
        finally:
            state["turn"] = None

    def apply_wrap(mods, row, skill, a, d, scale=1.0):
        if state["turn"] is not None and skill.owner == hero and skill.role == "captain":
            applied[(skill.slot, next(i for i, r in enumerate(skill.rows) if r is row))].add(state["turn"])
        return oa(mods, row, skill, a, d, scale)

    def trig_wrap(skill, turn, *rest, **kw):
        out = otc(skill, turn, *rest, **kw)
        if out and skill.owner == hero and skill.role == "captain":
            fired[skill.slot].append(turn)
        return out
    te._build_mods, te._apply_row_to_mods, te._trigger_count_for_skill = build_wrap, apply_wrap, trig_wrap
    try:
        res = te.simulate_turns(con.attacker_units, con.defender_units, defs, params=params,
                                rng=random.Random(3))
    finally:
        te._build_mods, te._apply_row_to_mods, te._trigger_count_for_skill = ob, oa, otc
    T = res.turns
    out = []
    for sk in defs:
        if sk.owner != hero or sk.role != "captain" or sk.is_passive:
            continue
        if te._is_per_attack_effect(sk):
            # no window to audit: the effect is scoped to the classes that rolled it
            skipped.append((hero, sk.slot))
            continue
        if te._is_mark_companion_skill(sk):
            starts = [f + 1 for f in fired.get("skill_1", [])]
        else:
            starts = [te._effect_start_turn(sk, f) for f in fired.get(sk.slot, [])]
        if not starts:
            continue
        rows = tuple(sk.rows)
        for i, row in enumerate(rows):
            if te._row_is_direct_damage_for_skill(row, rows):
                continue
            if row.duration_unit in (te.TriggerUnit.ATTACKS, te.TriggerUnit.STRIKES):
                continue
            if row.duration_unit == te.TriggerUnit.RECEIVED and not te._is_mark_companion_skill(sk):
                continue
            dur = te._row_duration_turns(sk, row)
            want = set()
            for s in starts:
                want.update(t for t in range(s, s + dur) if 1 <= t <= T)
            got = applied.get((sk.slot, i), set())
            out.append((sk.slot, f"{row.side.value}/{row.receiver.value}/{row.attribute.value}",
                        len(starts), dur, len(want), len(got), len(want - got), len(got - want), T))
    return out


book = load_skill_book()
cat = _catalog_heroes()
heroes = sorted({e.hero for e in book})
dark = over = 0
for hero in heroes:
    if only and hero not in only:
        continue
    troop = (cat.get(hero) or {}).get("troop")
    if troop is None:
        rows = book.for_hero(hero)
        troop = rows[0].receiver.value if rows and rows[0].receiver.value in CL else "Infantry"
    for slot, desc, nf, dur, want, got, missing, extra, T in audit(hero, troop):
        tag = "OK  "
        if missing:
            tag = "DARK"
            dark += 1
        if extra:
            tag = "OVER" if not missing else "D+O "
            over += 1
        print(f"{tag} {hero:12} {slot:8} {desc:34} activations={nf:4d} dur={dur} "
              f"declared={want:4d} applied={got:4d} missing={missing} extra={extra} T={T}")
    while skipped:
        s_hero, s_slot = skipped.pop(0)
        print(f"SKIP {s_hero:12} {s_slot:8} per-attack chance effect: scoped to the classes that rolled it "
              f"(predictor/tests/test_per_attack_effects.py)")
print(f"\nSUMMARY: rows with missing turns (DARK) = {dark}; rows applied outside a declared window (OVER) = {over}")
