"""The blocking LAB GATE (Martin's decision, 2026-10-02) and the report-only real-battle table.

    py -m wos_sim.backtest            # runs everything in this module and gives the verdict

WHAT BLOCKS.  Every row of the Type-1 corpus (``data/experiments/_corpus/TYPE1_CORPUS.json``) is turned into the two
SideProfiles the app would receive, answered by the PRODUCTION facade ``wos_sim.predictor.api.predict`` (engine="turn",
deterministic router ON: the router answers where it can, the army turn engine answers where it abstains) and scored
against what the report recorded.  ``data/lab_baseline.json`` lists the rows reproduced today (the ratchet): the verdict
FAILS if any of them stops reproducing; a row that starts reproducing prints as IMPROVED and is added deliberately
(``--accept-improved``).  Nothing else decides the verdict.

WHAT DOES NOT.  The 13 real army battles (Jul 2025 - May 2026, procs, one sample each) are Type 2: they are printed
(simulated win fraction of the real winner, median turns, displayed win %, coin-flip flag) with an IMPOSSIBLE flag when
the real winner wins 0 of the runs (the 2026-07-09 rule: "outside the entire distribution") and a CONFIDENT WRONG list
(displayed win % on the wrong side of 0.5, not flagged), and never change the verdict.

REPRODUCED -- the definition (also written at the top of ``lab_baseline.json`` and in ENGINE_CHANGE_CHECKLIST.md).  A row
is REPRODUCED when EVERY quantity it records AND the facade can return matches within its recording precision:
  * winner     -- the facade names the recorded winner (displayed p_win > 0.5 = the attacker, < 0.5 = the defender;
                  exactly 0.5 names nobody: NO CALL, not reproduced).
  * turns      -- the facade's median turn count (of the runs that agree with the winner it names) lies in the row's
                  recorded interval ``turns_range`` (``[turns, turns]`` when only ``turns`` is recorded) WIDENED BY ONE
                  WHOLE TURN on each side (deaths land on whole turns).  A row with no recorded turns is not scored on turns.
  * survivors  -- each side's recorded survivor count, where recorded: EXACTLY for whole-unit counts (the facade's
                  count, rounded to a whole unit, equals the recorded integer); within HALF the displayed rounding step
                  otherwise (``casualties.survivors_resolution`` > 1, none in the current corpus).
Not scored because the facade has no field for them: kills, the injured / lightly-injured split, per-skill trigger counts.
A row that cannot be written as app inputs is NOT EXPRESSIBLE (reason printed) and is neither scored nor counted
as a miss; a missing field is never invented.
"""
from __future__ import annotations

import json
import math
import re
import sys
from collections import Counter, OrderedDict
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS_PATH = HERE / "data" / "experiments" / "_corpus" / "TYPE1_CORPUS.json"
BASELINE_PATH = HERE / "data" / "lab_baseline.json"
HERO_GEN_PATH = HERE / "data" / "hero_generations.json"

#: the run the gate scores: the facade exactly as server.py calls it (engine="turn"), CRN-seeded
N_RUNS = 25
SEED = 4471
FACADE_PARAMS = {"engine": "turn"}

#: report-only real battles: at least this many simulated runs per battle
REAL_N = 200

REPRODUCED = "REPRODUCED"
NOT_REPRODUCED = "NOT REPRODUCED"
NOT_EXPRESSIBLE = "NOT EXPRESSIBLE"
STATUSES = (REPRODUCED, NOT_REPRODUCED, NOT_EXPRESSIBLE)

#: corpus spelling -> the catalog's spelling (the same hero)
HERO_ALIASES = {"norah": "Nora"}


class NotExpressible(Exception):
    """The corpus row cannot be written as app inputs; ``str(exc)`` is the reason."""


# ================================================================================================ corpus -> profiles
def _key(name) -> str:
    return "".join(ch for ch in str(name).lower() if ch.isalnum())


_CATALOG_CACHE: dict | None = None
_TROOP_CACHE: dict | None = None


def _catalog() -> dict:
    """{normalized key: catalog hero name} for every hero the app's own validator accepts."""
    global _CATALOG_CACHE
    if _CATALOG_CACHE is None:
        from wos_sim.predictor import validate
        _CATALOG_CACHE = {_key(h): h for h in validate._known_heroes()}
    return _CATALOG_CACHE


def _hero_troop(name: str):
    global _TROOP_CACHE
    if _TROOP_CACHE is None:
        _TROOP_CACHE = {h: v.get("troop") for h, v in
                        json.loads(HERO_GEN_PATH.read_text(encoding="utf-8")).items()}
    return _TROOP_CACHE.get(name)


def catalog_hero(name: str) -> str:
    """The catalog's spelling of a corpus hero name (case / space / hyphen-insensitive, plus HERO_ALIASES)."""
    k = _key(name)
    k = _key(HERO_ALIASES.get(k, name))
    try:
        return _catalog()[k]
    except KeyError:
        raise NotExpressible(f"hero {name!r} is not in the app's hero catalog") from None


def _hero_slots(side_row: dict, deployed: list) -> tuple:
    """(lead_heroes {class: hero}, hero_levels {hero: [l1, l2, l3]}) from the heroes a corpus side records.

    A hero sits in the slot of its own troop class when that class is deployed; otherwise, on a one-class side, in the
    deployed class's slot (the convention of router_head_snapshot.json: the hero captains the troops that are there);
    otherwise in its own class's slot with no troops under it, as the lab did.  Two heroes can never share a slot."""
    names: list = []
    levels: dict = {}
    for h in side_row.get("heroes") or []:
        slot = str(h.get("slot") or "")
        if "joiner" in slot.lower():
            raise NotExpressible("a joiner's recorded skill level cannot be carried (SideProfile.joiners "
                                 "has no level field; the army engine would use the catalog's level-5 row)")
        name = catalog_hero(h["hero"])
        if name not in names:
            names.append(name)
        m = re.match(r"\s*Skill\s*([123])\b", slot)
        lvl = h.get("level")
        # a skill level is 1-5; a bigger number in that field is a hero level that was recorded in the wrong
        # column (Gordon "level 64 / 51"): it is not a skill level, so the level stays unrecorded (None)
        if m and isinstance(lvl, int) and not isinstance(lvl, bool) and 1 <= lvl <= 5:
            lv = levels.setdefault(name, [None, None, None])
            lv[int(m.group(1)) - 1] = lvl
    leads: dict = {}
    for name in names:
        natural = _hero_troop(name)
        if natural in deployed and natural not in leads:
            leads[natural] = name
    for name in names:
        if name in leads.values():
            continue
        natural = _hero_troop(name)
        if len(deployed) == 1 and deployed[0] not in leads:
            leads[deployed[0]] = name
        elif natural and natural not in leads:
            leads[natural] = name
        else:
            raise NotExpressible(f"hero {name!r} has no free captain slot (one captain per class)")
    return leads, {h: lv for h, lv in levels.items() if any(x is not None for x in lv)}


#: the NanoMart ledger (NANOMART_EXPERIMENT_LEDGER.md) records the DEPLOYED effective stats of its 70 rows.  Its header states the
#: rule behind the Lethality / Health columns the reports did not show ("NC"): "Martin confirmed chief-panel Lethality and Health
#: bonuses are 0% in this corpus".  That owner-confirmed fact is the only reason a stat the report did not display is not
#: "not captured" for these rows; every other source needs the panel itself.
LEDGER_SOURCE = "nanomart_ledger"


def _panel_from_row(cls_row: dict, tier: int, fc: int, cls: str, who: str, source_kind: str) -> tuple:
    """(panel {(class, stat): fraction}, how).

    * The panel is the RECORDED Stat Bonuses panel.  A stat the report did not capture is NOT taken as base: the row is
      NOT EXPRESSIBLE ("panel stat not captured: <side> <stats>").  (Under the game rules every one of Attack, Defense,
      Lethality and Health enters both sides' damage or hit points, so no stat is shown to be irrelevant to the outcome.)
    * The one exception is the NanoMart ledger (LEDGER_SOURCE): it records effective stats, the panel is their EXACT inversion
      on the catalog base (forward round trip base x (1 + panel) must reproduce every recorded stat to its 3 printed
      decimals, with the panel on the 0.1 % grid), and its Lethality / Health rest on Martin's confirmation above.  A row
      that fails the round trip is NOT EXPRESSIBLE."""
    from wos_sim.predictor.construct import tier_base
    from wos_sim.predictor.profiles import STATS
    from wos_sim.models import StatType, TroopType
    troop = {"Infantry": TroopType.INFANTRY, "Lancer": TroopType.LANCER, "Marksman": TroopType.MARKSMAN}[cls]
    pct = cls_row.get("panel_pct")
    missing = [s for s in STATS if pct is None or pct.get(s) is None]
    if not missing:
        return {(cls, s): float(pct[s]) / 100.0 for s in STATS}, "panel"
    eff = cls_row.get("eff")
    if source_kind != LEDGER_SOURCE or not eff:
        raise NotExpressible(f"panel stat not captured: {who} {', '.join(missing)}")
    base = tier_base(tier, fc, troop)
    letter = {"Attack": "A", "Defense": "D", "Lethality": "L", "Health": "H"}
    out = {}
    for s in STATS:
        b = base[StatType(s)]
        panel = round((float(eff[letter[s]]) / b - 1.0) * 1000.0) / 1000.0           # the 0.1 % grid
        if abs(b * (1.0 + panel) - float(eff[letter[s]])) > 0.0005 + 1e-9:          # eff is printed to 3 decimals
            raise NotExpressible(f"{who} ledger {s} effective stat {eff[letter[s]]} is not the catalog base {b:g} x "
                                 f"(1 + a 0.1 % panel): the inversion is not exact")
        out[(cls, s)] = panel
    return out, "effective stats"


def side_profile(side_row: dict, role: str, source_kind: str = ""):
    """(SideProfile, how the panel was read: "panel" | "effective stats") for one corpus side, or NotExpressible."""
    from wos_sim.predictor.profiles import CLASSES, ClassQuality, SideProfile
    who = "attacker" if role == "rally" else "defender"
    classes = side_row.get("classes") or []
    if not classes:
        raise NotExpressible("deployed class not recorded")
    counts: dict = {}
    quality: dict = {}
    panel: dict = {}
    how = "panel"
    for c in classes:
        cls = c["cls"]
        if cls not in CLASSES:
            raise NotExpressible(f"class {cls!r} is not a troop class")
        if c.get("tier") is None:
            raise NotExpressible("troop tier not recorded")
        tier, fc = int(c["tier"]), int(c["fc"]) if c.get("fc") else 1
        n = c.get("count")
        if not isinstance(n, int) or n <= 0:
            raise NotExpressible("troop count not recorded")
        counts[cls] = counts.get(cls, 0) + n
        quality[cls] = ClassQuality(tier=tier, fc=fc)
        p, how_c = _panel_from_row(c, tier, fc, cls, who, source_kind)
        panel.update(p)
        if how_c != "panel":
            how = how_c
    first = quality[next(iter(quality))]
    for cls in CLASSES:
        quality.setdefault(cls, ClassQuality(tier=first.tier, fc=first.fc))
    total = sum(counts.values())
    deployed = [c for c in CLASSES if counts.get(c, 0) > 0]
    leads, levels = _hero_slots(side_row, deployed)
    prof = SideProfile(
        role=role, troops_total=total, stats_mode="scouted",
        formation={c: counts.get(c, 0) / total for c in CLASSES},
        formation_counts={c: float(counts.get(c, 0)) for c in CLASSES},
        quality=quality, panel=panel, panel_is_final=True, lead_heroes=leads, hero_levels=levels)
    return prof, how


def row_matchup(row: dict):
    """(Matchup, notes) for a corpus row: the attacker is the rally (own), the defender the garrison (enemy).
    Raises NotExpressible with the reason."""
    from wos_sim.predictor.profiles import Matchup
    flags = row.get("flags") or []
    if "beast_mapping_assumed" in flags:
        raise NotExpressible("beast battle: the beast was mapped onto troop rows by assumption and the app "
                             "has no beast input")
    if "manual_no_panel_captured" in flags:
        raise NotExpressible("manual note: troop tier assumed and no Stat Bonuses panel captured")
    kind = row.get("source_kind", "")
    own, own_how = side_profile(row["attacker"], "rally", kind)
    enemy, enemy_how = side_profile(row["defender"], "garrison", kind)
    notes = []
    if "effective stats" in (own_how, enemy_how):
        notes.append("NanoMart ledger: panel inverted from the recorded effective stats (Lethality/Health: Martin-confirmed 0 %)")
    return Matchup(own, enemy), notes


# ================================================================================================ the facade
@dataclass
class Answer:
    """What the facade returned, reduced to the quantities a lab report records."""
    winner: str | None                  # "attacker" | "defender" | None (p exactly 0.5: nobody named)
    turns: float | None                 # median turn count of the runs agreeing with the named winner
    survivors: dict                     # {"attacker": float, "defender": float} troops standing
    p_win_own: float
    path: str = ""
    confidence: str = ""
    note: str = ""


def answer_from_forecast(fc, own_total: float, enemy_total: float) -> Answer:
    p = fc.p_win.p
    winner = "attacker" if p > 0.5 else "defender" if p < 0.5 else None
    dist = None
    if winner == "attacker":
        dist = fc.rounds.get("win")
    elif winner == "defender":
        dist = fc.rounds.get("loss")
    turns = dist.median if dist is not None else None
    own_lost = fc.army_losses["own"].median / 100.0
    enemy_lost = fc.army_losses["enemy"].median / 100.0
    return Answer(winner=winner, turns=turns,
                  survivors={"attacker": own_total * (1.0 - own_lost), "defender": enemy_total * (1.0 - enemy_lost)},
                  p_win_own=p, path=fc.engine_path, confidence=fc.confidence, note=fc.engine_note or "")


def facade_answer(matchup, n: int = N_RUNS, seed: int = SEED) -> Answer:
    from wos_sim.predictor import api
    fc = api.predict(matchup.own, matchup.enemy, n=n, seed=seed, params=dict(FACADE_PARAMS))
    return answer_from_forecast(fc, float(matchup.own.troops_total), float(matchup.enemy.troops_total))


# ================================================================================================ scoring
def turn_interval(row: dict):
    """(lo, hi) of the recorded turn count, or None when the row records none."""
    o = row.get("outcome") or {}
    tr = o.get("turns_range")
    if tr:
        return float(tr[0]), float(tr[1])
    if o.get("turns") is not None:
        return float(o["turns"]), float(o["turns"])
    return None


def survivors_match(engine_value: float, recorded: int, resolution: float = 1.0) -> bool:
    """Exactly (after rounding to a whole unit) for whole-unit counts; within half the displayed rounding step otherwise."""
    if resolution is None or resolution <= 1:
        return math.floor(engine_value + 0.5) == recorded
    return abs(engine_value - recorded) <= resolution / 2.0


def score_row(row: dict, ans: Answer) -> tuple:
    """(reproduced: bool, failures: [str]).  See the module docstring for the definition."""
    fails = []
    if ans.winner != (row.get("outcome") or {}).get("winner"):
        fails.append("no winner named (p = 0.50)" if ans.winner is None else "winner")
    iv = turn_interval(row)
    if iv is not None:
        lo, hi = iv
        if ans.turns is None or not (lo - 1.0 <= ans.turns <= hi + 1.0):
            fails.append("turns")
    for side in ("attacker", "defender"):
        cas = (row.get(side) or {}).get("casualties") or {}
        rec = cas.get("survivors")
        if rec is not None and not survivors_match(ans.survivors[side], int(rec), cas.get("survivors_resolution", 1)):
            fails.append(f"survivors ({side})")
    return not fails, fails


# ================================================================================================ replay
@dataclass
class RowResult:
    id: str
    folder: str
    status: str
    detail: str = ""
    fails: list = field(default_factory=list)
    answer: Answer | None = None
    notes: list = field(default_factory=list)


def replay_row(row: dict, n: int = N_RUNS, seed: int = SEED) -> RowResult:
    base = dict(id=row["id"], folder=row.get("folder", "?"))
    try:
        matchup, notes = row_matchup(row)
    except NotExpressible as e:
        return RowResult(status=NOT_EXPRESSIBLE, detail=str(e), **base)
    except Exception as e:                                           # noqa: BLE001
        return RowResult(status=NOT_EXPRESSIBLE, detail=f"conversion failed: {type(e).__name__}: {e}", **base)
    try:
        ans = facade_answer(matchup, n=n, seed=seed)
    except Exception as e:                                           # noqa: BLE001
        from wos_sim.predictor.validate import InvalidInput
        if isinstance(e, InvalidInput):
            return RowResult(status=NOT_EXPRESSIBLE, detail=f"the app rejects the profile: {e}", notes=notes, **base)
        return RowResult(status=NOT_REPRODUCED, detail=f"facade error: {type(e).__name__}: {e}",
                         fails=["facade error"], notes=notes, **base)
    ok, fails = score_row(row, ans)
    return RowResult(status=REPRODUCED if ok else NOT_REPRODUCED, fails=fails, answer=ans, notes=notes,
                     detail=", ".join(fails), **base)


def load_corpus(path=None) -> dict:
    return json.loads(Path(path or CORPUS_PATH).read_text(encoding="utf-8"))


def replay_corpus(rows=None, n: int = N_RUNS, seed: int = SEED, progress=None) -> list:
    rows = rows if rows is not None else load_corpus()["rows"]
    out = []
    for i, r in enumerate(rows):
        out.append(replay_row(r, n=n, seed=seed))
        if progress:
            progress(i + 1, len(rows), out[-1])
    return out


DEFINITION = (
    "REPRODUCED = every quantity the corpus row records AND the production facade can return matches within its "
    "recording precision. (1) WINNER: the facade names the recorded winner (displayed p_win > 0.5 = attacker, < 0.5 = "
    "defender; exactly 0.5 names nobody and is NOT reproduced). (2) TURNS: the facade's median turn count (of the runs "
    "that agree with the winner it names) lies in the row's recorded turns_range ([turns, turns] when only `turns` is "
    "recorded) widened by ONE whole turn on each side, since deaths land on whole turns; a row with no recorded turns is "
    "not scored on turns. (3) SURVIVORS, each side, where recorded: EXACTLY for whole-unit counts (the facade's count "
    "rounded to a whole unit equals the recorded integer); within half the displayed rounding step otherwise "
    "(casualties.survivors_resolution > 1; none in the current corpus). Not scored, because the facade has no field for "
    "them: kills, the injured / lightly-injured split, skill trigger counts. NOT EXPRESSIBLE = the row cannot be written "
    "as app inputs (reason printed); it is neither scored nor a miss, and a missing field is never invented: a Stat "
    "Bonuses stat the report did not capture is NOT taken as base (the row is NOT EXPRESSIBLE, 'panel stat not captured'). "
    "The one exception is the NanoMart ledger, which records effective stats: its panel is their exact inversion on the "
    "catalog base (round trip to the 3 printed decimals, panel on the 0.1 % grid), and its Lethality / Health rest on "
    "Martin's confirmation, recorded in NANOMART_EXPERIMENT_LEDGER.md, that chief-panel Lethality and Health are 0 % in "
    "that corpus. A skill level outside 1-5 is not a skill level and stays unrecorded; the corpus spelling Norah is "
    "the catalog's Nora. HERO SLOTS: a captain sits in the slot of its own troop class when that class is deployed; a "
    "captain whose own class is NOT deployed is moved into the deployed class's slot (one-class side; "
    "lab_gate._hero_slots), because the reports show its skills fired (Vulcanus in MuellerAlpaca, Seo-yoon in NanoMart, "
    "Patrick in H10); two captains never share a slot.")


# ================================================================================================ the ratchet
def load_baseline(path=None) -> dict | None:
    p = Path(path or BASELINE_PATH)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def ratchet_verdict(baseline_ids, reproduced_ids, corpus_ids) -> dict:
    """The verdict from three id collections.  FAIL iff any baseline row is not reproduced now (a listed row that has
    left the corpus, or that the app now rejects, is also a drop: remove it from the baseline deliberately, never to
    make a change pass).  Rows that now reproduce and are not listed are IMPROVED: reported, never silently added."""
    baseline, repro, corpus = set(baseline_ids), set(reproduced_ids), set(corpus_ids)
    dropped = sorted(baseline - repro)
    return {"ok": not dropped,
            "dropped": dropped,
            "missing_from_corpus": sorted(i for i in dropped if i not in corpus),
            "improved": sorted(repro - baseline)}


def counts_by_folder(results) -> "OrderedDict":
    by: dict = {}
    for r in results:
        by.setdefault(r.folder, Counter())[r.status] += 1
    return OrderedDict(sorted(by.items(), key=lambda kv: (-sum(kv[1].values()), kv[0])))


def baseline_document(results, corpus: dict, n: int, seed: int, reproduced_ids, established: str = "2026-10-02",
                      definition: str | None = None) -> dict:
    """The lab_baseline.json document (written only by --accept-improved).  `_definition` is the FIRST key."""
    status = Counter(r.status for r in results)
    return OrderedDict([
        ("_definition", definition or DEFINITION),
        ("_purpose", "THE LAB GATE RATCHET (Martin, 2026-10-02: no fudge factors, and that includes anything that "
                     "predates the 2026-07-09 declaration). `py -m wos_sim.backtest` replays every Type-1 corpus row "
                     "through the production facade (wos_sim/lab_gate.py); the verdict FAILS if any id in `reproduced` "
                     "stops reproducing. Rows that start reproducing print as IMPROVED and are added here deliberately "
                     "(`py -m wos_sim.backtest --accept-improved`); an id is never removed to make a change pass."),
        ("established", established),
        ("corpus", OrderedDict([("path", "wos_sim/data/experiments/_corpus/TYPE1_CORPUS.json"),
                                ("generated_at", corpus.get("generated_at")),
                                ("row_count", len(corpus.get("rows", [])))])),
        ("run", OrderedDict([("facade", "wos_sim.predictor.api.predict"), ("params", FACADE_PARAMS), ("n", n),
                             ("seed", seed), ("deterministic_router", "on (the default, as the app runs)")])),
        ("counts_when_written", OrderedDict((s, status.get(s, 0)) for s in STATUSES)),
        ("rule", "A change may ADD ids to `reproduced`. A change may NOT drop one: the verdict FAILS. Fix the mechanic, "
                 "not the baseline. The 13 real army battles are report-only and are not listed here."),
        ("reproduced", sorted(reproduced_ids)),
    ])


# ================================================================================================ real battles (report only)
def real_battle_rows(n: int = REAL_N, seed: int = SEED) -> list:
    """The 13 real army battles through the production facade, REPORT ONLY.  `real_frac` is the simulated fraction of
    runs the REAL winner wins (raw simulation, mutual wipes credited to the attacker as the app does); IMPOSSIBLE when
    it is exactly 0 over >= 200 runs (outside the entire distribution)."""
    from wos_sim.normalize_reports import golden_anchors
    from wos_sim.predictor import api, serialize
    n = max(int(n), REAL_N)
    rows = []
    for aid, scen, exp in golden_anchors():
        own = serialize.profile_from_dict(scen["own"])
        enemy = serialize.profile_from_dict(scen["enemy"])
        fc = api.predict(own, enemy, n=n, seed=seed, params=dict(FACADE_PARAMS))
        rows.append(real_battle_row(aid, exp["real_winner"], fc, n))
    return rows


def real_battle_row(aid: str, real_winner: str, fc, n: int) -> dict:
    hold = fc.sim_hold_rate.p if getattr(fc, "sim_hold_rate", None) is not None else fc.p_win.p
    real_frac = hold if real_winner == "own" else 1.0 - hold
    dist = fc.rounds.get("win") if real_winner == "own" else fc.rounds.get("loss")
    # honest near-even flag: the Forecast's own flag fields, never the note text (the directional note says
    # "not near-even"; see eval_reports.evaluate, 2026-09-28)
    flagged = bool(getattr(fc, "near_even", False)) or str(getattr(fc, "confidence", "")) == "coin_flip"
    return {"id": aid, "real": real_winner, "n": n, "real_frac": real_frac,
            "median_turns": dist.median if dist is not None else None,
            "p_win": fc.p_win.p, "impossible": is_impossible(real_frac, n), "flagged": flagged,
            "confident_wrong": is_confident_wrong(real_winner, fc.p_win.p, flagged)}


def is_impossible(real_frac: float, n: int) -> bool:
    """The July rule: the real winner wins NONE of >= 200 runs (outside the entire distribution)."""
    return n >= REAL_N and real_frac <= 0.0


def is_confident_wrong(real_winner: str, p_win: float, flagged: bool) -> bool:
    """A CONFIDENT WRONG headline (the old "silent miss"): the displayed win % is on the wrong side of 0.5 for the
    real winner and is NOT flagged as a coin flip.  Display honesty stays visible in the report even though the real
    battles no longer gate anything."""
    wrong_side = p_win < 0.5 if real_winner == "own" else p_win > 0.5
    return wrong_side and not flagged


# ================================================================================================ the report and the verdict
def print_lab_report(results, corpus: dict, baseline: dict | None, out=print) -> None:
    status = Counter(r.status for r in results)
    out(f"    corpus rows: {len(results)}   {REPRODUCED}: {status[REPRODUCED]}   {NOT_REPRODUCED}: "
        f"{status[NOT_REPRODUCED]}   {NOT_EXPRESSIBLE}: {status[NOT_EXPRESSIBLE]}")
    scored = status[REPRODUCED] + status[NOT_REPRODUCED]
    if scored:
        out(f"    scored rows reproduced: {status[REPRODUCED]}/{scored} ({100.0 * status[REPRODUCED] / scored:.1f} %)")
    out(f"\n    {'corpus family (folder)':32} {'rows':>5} {'REPRO':>6} {'NOT REPRO':>10} {'NOT EXPR':>9}")
    for folder, c in counts_by_folder(results).items():
        out(f"    {folder[:32]:32} {sum(c.values()):5d} {c[REPRODUCED]:6d} {c[NOT_REPRODUCED]:10d} {c[NOT_EXPRESSIBLE]:9d}")
    by_path: dict = {}
    for r in results:
        if r.answer is not None:
            by_path.setdefault(r.answer.path or "?", Counter())[r.status] += 1
    if by_path:
        out("\n    answered by (scored rows):")
        for path, c in sorted(by_path.items()):
            out(f"      {path:20} {sum(c.values()):4d} rows   {c[REPRODUCED]:4d} reproduced   "
                f"{c[NOT_REPRODUCED]:4d} not")
    miss = Counter()
    for r in results:
        if r.status == NOT_REPRODUCED:
            for f in (r.fails or ["?"]):
                miss[f] += 1
    if miss:
        out("\n    quantities the scored misses miss on (a row can miss on several):")
        for f, k in miss.most_common():
            out(f"      {k:4d}  {f}")
    why = Counter(r.detail for r in results if r.status == NOT_EXPRESSIBLE)
    if why:
        out("\n    NOT EXPRESSIBLE (not scored):")
        for f, k in why.most_common():
            out(f"      {k:4d}  {f}")
    assumed = Counter(n for r in results if r.status != NOT_EXPRESSIBLE for n in r.notes)
    if assumed:
        out("\n    scored rows that carry a corpus-level reading (kept, counted above):")
        for f, k in assumed.most_common():
            out(f"      {k:4d}  {f}")
    if baseline is not None:
        bc = baseline.get("corpus") or {}
        if bc.get("generated_at") != corpus.get("generated_at") or bc.get("row_count") != len(corpus.get("rows", [])):
            out(f"\n    note: the corpus changed since the baseline was written (generated_at "
                f"{bc.get('generated_at')} -> {corpus.get('generated_at')}, rows {bc.get('row_count')} -> "
                f"{len(corpus.get('rows', []))}); new rows can only show as IMPROVED, listed rows must still reproduce")


def print_ratchet(verdict: dict | None, results, corpus: dict, baseline: dict | None, out=print) -> None:
    if verdict is None:
        out(f"    no baseline file ({BASELINE_PATH.name}): create it once with `py -m wos_sim.backtest --accept-improved`")
        return
    listed = set((baseline or {}).get("reproduced", []))
    n_base = len(listed)
    n_now = sum(1 for r in results if r.status == REPRODUCED and r.id in listed)
    out(f"    ratchet: {n_now}/{n_base} baseline rows still reproduce; {len(verdict['improved'])} IMPROVED; "
        f"{len(verdict['dropped'])} DROPPED")
    by_id = {r.id: r for r in results}
    rows = {r["id"]: r for r in corpus.get("rows", [])}
    for i in verdict["dropped"]:
        r, row = by_id.get(i), rows.get(i)
        if row is None:
            out(f"      DROPPED  {i}: no longer in the corpus (remove it from the baseline deliberately)")
            continue
        o = row["outcome"]
        rec = f"recorded {o['winner']} turns {o.get('turns_range') or o.get('turns')}"
        if r is not None and r.answer is not None:
            a = r.answer
            got = f"facade {a.winner or 'no call'} turns {a.turns if a.turns is None else round(a.turns, 1)}"
        else:
            got = r.detail if r is not None else "not replayed"
        why = f" [{', '.join(r.fails)}]" if r is not None and r.fails else ""
        out(f"      DROPPED  {i}: {rec}; {got}{why}")
    if verdict["improved"]:
        out("    IMPROVED (reproduce now, not yet in the baseline; add deliberately with "
            "`py -m wos_sim.backtest --accept-improved`):")
        for i in verdict["improved"]:
            out(f"      IMPROVED {i}")


def print_real_report(rows, out=print) -> None:
    out(f"    {'id':9} {'real':6} {'n':>4} {'sim wins (real winner)':>23} {'median turns':>13} {'displayed win%':>15} "
        f"{'coin-flip flag':>15}  flags")
    for r in rows:
        mt = f"{r['median_turns']:.0f}" if r["median_turns"] is not None else "-"
        flags = " ".join(f for f, on in (("IMPOSSIBLE", r["impossible"]), ("CONFIDENT-WRONG", r["confident_wrong"])) if on)
        out(f"    {r['id']:9} {r['real']:6} {r['n']:4d} {100.0 * r['real_frac']:22.1f}% {mt:>13} "
            f"{100.0 * r['p_win']:14.1f}% {'FLAGGED' if r['flagged'] else '-':>15}  {flags}")
    imp = [r["id"] for r in rows if r["impossible"]]
    out(f"    IMPOSSIBLE (the real winner wins 0 of {REAL_N}+ runs): {imp if imp else 'none'}")
    cw = [f"{r['id']} at {r['p_win']:.3f}" for r in rows if r["confident_wrong"]]
    out(f"    CONFIDENT WRONG headline (displayed win % on the wrong side of 0.5, not flagged as a coin flip): "
        f"{', '.join(cw) if cw else 'none'}")
    out("    (report only: real battles carry procs, one sample each; they never change the verdict)")


def run(update: bool = False, n: int = N_RUNS, seed: int = SEED, progress=None) -> dict:
    """Replay the corpus and compute the verdict.  Returns {ok, results, verdict, baseline, corpus}.  With
    ``update`` (--accept-improved) the IMPROVED rows are ADDED to the baseline file (created if absent); this call
    never removes an id."""
    corpus = load_corpus()
    results = replay_corpus(corpus["rows"], n=n, seed=seed, progress=progress)
    baseline = load_baseline()
    repro = {r.id for r in results if r.status == REPRODUCED}
    corpus_ids = {r["id"] for r in corpus["rows"]}
    verdict = None if baseline is None else ratchet_verdict(baseline.get("reproduced", []), repro, corpus_ids)
    if update:
        keep = set(baseline.get("reproduced", [])) if baseline else set()
        add = repro if verdict is None else set(verdict["improved"])
        doc = baseline_document(results, corpus, n, seed, keep | add,
                                established=(baseline or {}).get("established", "2026-10-02"),
                                definition=(baseline or {}).get("_definition"))
        BASELINE_PATH.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        baseline = load_baseline()
        verdict = ratchet_verdict(baseline.get("reproduced", []), repro, corpus_ids)
    return {"ok": verdict is not None and verdict["ok"], "results": results, "verdict": verdict,
            "baseline": baseline, "corpus": corpus}


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    res = run(update="--accept-improved" in argv)
    print_lab_report(res["results"], res["corpus"], res["baseline"])
    print_ratchet(res["verdict"], res["results"], res["corpus"], res["baseline"])
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
