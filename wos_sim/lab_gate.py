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

SOURCE / EVIDENCE (Stage 8R R1, design v2.1 ratchet rule 1; `SOURCE_RULE` below).  Every baseline row carries a
tag in `lab_baseline.json` (`row_tags`), decided LEAVE-ONE-OUT (eval-R1 condition 3): SOURCE when its deterministic
answer uses a cell that cannot be solved without the row, that no repo function re-solves, or that -- re-solved
without the row -- no longer reproduces it; EVIDENCE otherwise, whatever the size of the source set.  Each entry
stores the cell's value.  A dropped EVIDENCE row fails the verdict; a dropped SOURCE row fails too unless
`source_drops_accepted` retires it with a dated reason AND one of its SOURCE cells has a new value.
`--tag-sources` refreshes the tags of the listed rows (adds no id); `--accept-improved` tags the rows it adds.

RELATIVE ONLY (Stage 8R R4b, 2026-10-02).  A corpus row with ``row_kind == "relative_only"`` (the v9 / v9b / v9c
ladders: no Stat Bonuses panel was ever captured) can never be scored absolutely.  It is listed in its own status,
RELATIVE ONLY (scored by the R5 acceptance script, not by the absolute definition), before any conversion: it is never
NOT EXPRESSIBLE, never NOT REPRODUCED, never in the ratchet, and the facade is not called for it.  The REPRODUCED
definition above is unchanged.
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
RELATIVE_ONLY = "RELATIVE ONLY"
RELATIVE_ONLY_LABEL = "RELATIVE ONLY (scored by the R5 acceptance script, not by the absolute definition)"
STATUSES = (REPRODUCED, NOT_REPRODUCED, NOT_EXPRESSIBLE, RELATIVE_ONLY)
#: the corpus row kind that is never scored absolutely (build_corpus.RELATIVE_ONLY_FOLDERS)
RELATIVE_ROW_KIND = "relative_only"


def is_relative_only(row: dict) -> bool:
    return row.get("row_kind") == RELATIVE_ROW_KIND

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
    provenance: dict | None = None      # the lab engine's provenance summary (Stage 8R R1), when the router ran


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
                  p_win_own=p, path=fc.engine_path, confidence=fc.confidence, note=fc.engine_note or "",
                  provenance=getattr(fc, "provenance", None))


# ================================================================================================ source rows
#: Stage 8R R1, design v2.1 ratchet rule 1 ("solve sources are not evidence"), LEAVE-ONE-OUT (eval-R1 condition 3).
SOURCE_RULE = (
    "SOURCE = LEAVE-ONE-OUT. A row is a candidate when its answer (the facade's DETERMINISTIC answer: the lab engine "
    "behind the Type-1 router) uses a cell or a rule whose source set contains the row (wos_sim/formula_research/"
    "lab_engine/sources.py: the frozen tables' own sources, the derive functions' filters, the count rules' fit and "
    "construction rows). The candidate is SOURCE when (a) the cell cannot be solved without it (it is the cell's "
    "only row, or the derive function returns no value without it), (b) no function in the repo re-solves that "
    "cell or rule (the count rules, the named ENIF / Gatot cells: kept SOURCE, stated in the tag), or (c) the "
    "cell RE-SOLVED WITHOUT THE ROW -- stage5_law.derive_from_corpus on the corpus minus that row, scaled onto the "
    "frozen value (frozen x derived-without / derived-with-all, so only the row's own pull on the cell is "
    "removed) -- makes the row stop reproducing through the production facade. Otherwise it is EVIDENCE, whatever "
    "the size of the set: a row that is 1 of the 39 rows of the K(Inf->Inf) median is EVIDENCE when K solved "
    "without it still reproduces it. Every entry of `source_of` stores the cell's value as used, the set size and "
    "the leave-one-out result. A row the ARMY engine answered uses no lab cell and is EVIDENCE. An EVIDENCE row "
    "that drops FAILS the gate. A SOURCE row that drops FAILS too unless `source_drops_accepted` lists it with a "
    "dated reason ({\"date\": \"YYYY-MM-DD\", \"reason\": \"...\"}) AND a SOURCE cell of its tag now has a value "
    "different from the stored one (a cell replaced by a new measurement); with the value unchanged, or not "
    "readable, the acceptance is not honoured and the drop FAILS like an evidence drop.")

#: the cells a repo function re-solves: stage5_law.derive_from_corpus (the frozen stage-5 medians the stage-6
#: tables carry over: "Infantry G_w/G_l and the Inf-dealer K row re-derive via stage5_law's own
#: derive_from_corpus" -- stage6_tables.derive_from_corpus docstring)
_SHORT = {"Inf": "Infantry", "Lan": "Lancer", "Mar": "Marksman"}
_LOO_PATTERNS = (
    (re.compile(r"K Inf->(Inf|Lan|Mar)"), lambda m, d: d["K"].get(("Infantry", _SHORT[m.group(1)]))),
    (re.compile(r"G_w Infantry T([2-6])"), lambda m, d: d["G_W"].get(int(m.group(1)))),
    (re.compile(r"G_l Infantry T(\d+)"), lambda m, d: d["G_L"].get(int(m.group(1)))),
    (re.compile(r"G_l Lancer T(\d+)"), lambda m, d: d["G_L_LANCER"].get(int(m.group(1)))),
)
_NO_RESOLVER = object()


def _derived(rows):
    from wos_sim.formula_research import stage5_law as s5
    return s5.derive_from_corpus(list(rows))


def resolve_cell(key: str, derived: dict):
    """The derive function's value of `key` (None: not solvable from these rows; _NO_RESOLVER: no function)."""
    for pat, get in _LOO_PATTERNS:
        m = pat.fullmatch(key)
        if m:
            return get(m, derived)
    return _NO_RESOLVER


def _entry_value(prov: dict, key: str):
    """The value the answer used: a cell's value, or a rule key's {rule name: status}."""
    cell = (prov.get("cells") or {}).get(key)
    if cell is not None:
        return cell["value"]
    from wos_sim.formula_research.lab_engine import sources
    return {name: st for name, st in sorted((prov.get("rules") or {}).items()) if sources.rule_keys([name]) == [key]}


def source_tag(row_id: str, ans) -> dict:
    """The MEMBERSHIP tag of one replayed row (leave-one-out not yet evaluated: `loo` False, `source` None):
    {"source", "loo", "answered_by", "source_of": [{"key", "n_rows", "kind", "value"}, ...]}."""
    if ans is None:
        return {"source": False, "loo": True, "source_of": [], "answered_by": None}
    hits = []
    if ans.path == "deterministic_law" and ans.provenance:
        from wos_sim.formula_research.lab_engine import bridge
        hits = [{"key": k, "n_rows": n, "kind": kind, "value": _entry_value(ans.provenance, k)}
                for k, n, kind in bridge.source_hits(ans.provenance, row_id)]
    if not hits:
        return {"source": False, "loo": True, "source_of": [], "answered_by": ans.path}
    return {"source": None, "loo": False, "source_of": hits, "answered_by": ans.path}


class _CellsOverridden:
    """Context: stage6_tables.K / g_w / g_l answer `values` {provenance key: value} for those keys (the lab engine
    reads them through the module at call time); everything else unchanged.  Restored on exit."""

    def __init__(self, values: dict):
        self.values = values

    def __enter__(self):
        from wos_sim.formula_research import stage6_tables as t6
        self.t6 = t6
        self.orig = (t6.K, t6.g_w, t6.g_l)
        oK, oW, oL = self.orig
        v = self.values

        def K(d, t):
            got = oK(d, t)
            key = f"K {d[:3]}->{t[:3]}"
            return (v[key], got[1]) if key in v else got

        def g_w(cls, tier):
            got = oW(cls, tier)
            key = f"G_w {cls} T{tier}"
            return (v[key], got[1]) if key in v else got

        def g_l(cls, tier):
            got = oL(cls, tier)
            key = f"G_l {cls} T{tier}"
            return (v[key], got[1]) if key in v else got

        t6.K, t6.g_w, t6.g_l = K, g_w, g_l
        return self

    def __exit__(self, *exc):
        self.t6.K, self.t6.g_w, self.t6.g_l = self.orig
        return False


def loo_tag(row: dict, tag: dict, rows=None, n: int = N_RUNS, seed: int = SEED, derived_all=None) -> dict:
    """Evaluate the leave-one-out rule (SOURCE_RULE) on a membership tag (`source_tag`).  Re-solves every cell of
    the tag that a repo function re-solves, from the corpus WITHOUT the row, jointly, and replays the row through
    the facade with those values.  Returns a new tag with `source` decided and each entry's `loo` result."""
    if tag.get("loo") is not False:
        return tag
    rows = rows if rows is not None else load_corpus()["rows"]
    full = derived_all if derived_all is not None else _derived(rows)
    without = _derived([r for r in rows if r["id"] != row["id"]])
    entries, overrides, pending = [], {}, []
    for e in tag["source_of"]:
        e = dict(e)
        f = resolve_cell(e["key"], full)
        w = resolve_cell(e["key"], without) if f is not _NO_RESOLVER else _NO_RESOLVER
        if e["n_rows"] <= 1:
            e.update(source=True, loo="cannot be solved without the row (1 of 1)")
        elif e["kind"] != "SOURCE" or f is _NO_RESOLVER:
            e.update(source=True, loo="no function in the repo re-solves it without the row: kept SOURCE")
        elif w is None or not f:
            e.update(source=True, loo="the derive function returns no value without the row")
        else:
            value = e["value"] * w / f
            overrides[e["key"]] = value
            e["loo_value"] = value
            pending.append(e)
        entries.append(e)
    if pending:
        try:
            matchup, _notes = row_matchup(row)
            with _CellsOverridden(overrides):
                ok, _fails = score_row(row, facade_answer(matchup, n=n, seed=seed))
        except Exception as exc:                                     # noqa: BLE001
            ok, _fails = False, [f"replay failed: {type(exc).__name__}"]
        for e in pending:
            e["source"] = not ok
            e["loo"] = (f"re-solved without the row: {e['loo_value']:.6g} ({e['loo_value'] / e['value'] - 1:+.4%}); "
                        f"the row {'still reproduces' if ok else 'no longer reproduces'}")
    return {"source": any(e["source"] for e in entries), "loo": True, "source_of": entries,
            "answered_by": tag.get("answered_by")}


# ---- the value check of `source_drops_accepted`
_UNKNOWN = object()
_REMOVED = "removed"


def current_cell_value(key: str):
    """The cell's value in the tables NOW (stage6_tables), "removed" when a parseable cell no longer exists,
    _UNKNOWN when the key is not a table cell the gate can read (rules, Gatot budget / S-curve cells)."""
    from wos_sim.formula_research import stage6_tables as t6
    m = re.fullmatch(r"K (Inf|Lan|Mar)->(Inf|Lan|Mar)", key)
    if m:
        return t6.K(_SHORT[m.group(1)], _SHORT[m.group(2)])[0]
    m = re.fullmatch(r"G_(w|l) (Infantry|Lancer|Marksman) T(\d+)", key)
    if m:
        try:
            return (t6.g_w if m.group(1) == "w" else t6.g_l)(m.group(2), int(m.group(3)))[0]
        except ValueError:
            return _REMOVED
    m = re.fullmatch(r"G_w_pair (Inf|Lan|Mar) T(\d+)FC(\d+)->(Inf|Lan|Mar) T(\d+)", key)
    if m:
        cell = t6.PAIR_CELLS.get((_SHORT[m.group(1)], int(m.group(2)), int(m.group(3)), _SHORT[m.group(4)],
                                  int(m.group(5))))
        return cell["value"] if cell else _REMOVED
    return _UNKNOWN


def changed_source_cells(tag: dict, current=current_cell_value) -> list:
    """The SOURCE entries of a stored tag whose cell value differs now: ["key: stored -> current", ...]."""
    out = []
    for e in (tag or {}).get("source_of") or []:
        if not isinstance(e, dict) or not e.get("source"):
            continue
        now = current(e["key"])
        if now is _UNKNOWN:
            continue
        if now == _REMOVED or now != e.get("value"):
            out.append(f"{e['key']}: {e.get('value')} -> {now}")
    return out


def accepted_source_drops(baseline: dict | None) -> dict:
    """The well-formed entries of `source_drops_accepted`: {id: {"date": ISO date, "reason": non-empty}}."""
    import datetime
    out = {}
    for rid, entry in ((baseline or {}).get("source_drops_accepted") or {}).items():
        if not isinstance(entry, dict) or not str(entry.get("reason") or "").strip():
            continue
        try:
            datetime.date.fromisoformat(str(entry.get("date")))
        except ValueError:
            continue
        out[rid] = entry
    return out


def honoured_source_drops(baseline: dict | None, current=current_cell_value) -> tuple:
    """(honoured {id: entry + "changed"}, refused {id: why}): a well-formed acceptance is honoured only when the
    row is tagged SOURCE and a SOURCE cell of its stored tag has a different value now (SOURCE_RULE)."""
    tags = (baseline or {}).get("row_tags") or {}
    honoured, refused = {}, {}
    for rid, entry in accepted_source_drops(baseline).items():
        tag = tags.get(rid) or {}
        if not tag.get("source"):
            refused[rid] = "the row is tagged EVIDENCE"
            continue
        changed = changed_source_cells(tag, current)
        if changed:
            honoured[rid] = {**entry, "changed": changed}
        else:
            refused[rid] = "no SOURCE cell of the row has a new value (stored value = current value, or unreadable)"
    return honoured, refused


def baseline_source_ids(baseline: dict | None) -> set:
    """Ids the baseline tags SOURCE (an untagged id counts as EVIDENCE: the stricter reading)."""
    return {rid for rid, t in ((baseline or {}).get("row_tags") or {}).items() if t.get("source")}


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
    tag: dict = field(default_factory=dict)        # source_tag(): SOURCE / EVIDENCE (Stage 8R R1)


def replay_row(row: dict, n: int = N_RUNS, seed: int = SEED) -> RowResult:
    base = dict(id=row["id"], folder=row.get("folder", "?"))
    if is_relative_only(row):
        # never converted, never sent to the facade, never a miss: its own status (module docstring)
        role = (row.get("relative_only") or {}).get("evidence_role", "")
        return RowResult(status=RELATIVE_ONLY, detail=RELATIVE_ONLY_LABEL + (f"; {role}" if role else ""), **base)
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
                     detail=", ".join(fails), tag=source_tag(row["id"], ans), **base)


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


def ratchet_verdict(baseline_ids, reproduced_ids, corpus_ids, source_ids=(), accepted=None) -> dict:
    """The verdict from the id collections.  FAIL iff a baseline row is not reproduced now (a listed row that has
    left the corpus, or that the app now rejects, is also a drop: remove it from the baseline deliberately, never to
    make a change pass).  Rows that now reproduce and are not listed are IMPROVED: reported, never silently added.

    Stage 8R R1 (design v2.1 ratchet rule 1): `source_ids` are the baseline rows tagged SOURCE; `accepted` the
    VALID `source_drops_accepted` entries (accepted_source_drops).  An EVIDENCE row that drops FAILS; a SOURCE row
    that drops FAILS unless it is accepted (dated reason).  An acceptance never excuses an EVIDENCE row."""
    baseline, repro, corpus = set(baseline_ids), set(reproduced_ids), set(corpus_ids)
    source = set(source_ids) & baseline
    accepted = dict(accepted or {})
    dropped = sorted(baseline - repro)
    dropped_source = [i for i in dropped if i in source]
    dropped_evidence = [i for i in dropped if i not in source]
    excused = [i for i in dropped_source if i in accepted]
    blocking = dropped_evidence + [i for i in dropped_source if i not in accepted]
    return {"ok": not blocking,
            "dropped": dropped,
            "dropped_evidence": dropped_evidence,
            "dropped_source": dropped_source,
            "dropped_source_accepted": excused,
            "blocking": sorted(blocking),
            "missing_from_corpus": sorted(i for i in dropped if i not in corpus),
            "improved": sorted(repro - baseline),
            "n_source": len(source), "n_evidence": len(baseline - source)}


def counts_by_folder(results) -> "OrderedDict":
    by: dict = {}
    for r in results:
        by.setdefault(r.folder, Counter())[r.status] += 1
    return OrderedDict(sorted(by.items(), key=lambda kv: (-sum(kv[1].values()), kv[0])))


def baseline_document(results, corpus: dict, n: int, seed: int, reproduced_ids, established: str = "2026-10-02",
                      definition: str | None = None, row_tags: dict | None = None,
                      source_drops_accepted: dict | None = None) -> dict:
    """The lab_baseline.json document (written by --accept-improved and --tag-sources).  `_definition` is the
    FIRST key.  Stage 8R R1: `row_tags` {id: source_tag()} for every listed id and `source_drops_accepted`
    {id: {"date", "reason"}} (ratchet rule 1, SOURCE_RULE)."""
    status = Counter(r.status for r in results)
    ids = sorted(reproduced_ids)
    tags = OrderedDict((i, (row_tags or {}).get(i, {"source": False, "source_of": [], "answered_by": None}))
                       for i in ids)
    n_src = sum(1 for t in tags.values() if t.get("source"))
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
        ("reproduced", ids),
        ("_source_rule", SOURCE_RULE),
        ("source_counts", OrderedDict([("source", n_src), ("evidence", len(ids) - n_src)])),
        ("row_tags", tags),
        ("source_drops_accepted", OrderedDict(sorted((source_drops_accepted or {}).items()))),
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
        f"{status[NOT_REPRODUCED]}   {NOT_EXPRESSIBLE}: {status[NOT_EXPRESSIBLE]}   {RELATIVE_ONLY}: "
        f"{status[RELATIVE_ONLY]}")
    scored = status[REPRODUCED] + status[NOT_REPRODUCED]
    if scored:
        out(f"    scored rows reproduced: {status[REPRODUCED]}/{scored} ({100.0 * status[REPRODUCED] / scored:.1f} %)")
    out(f"\n    {'corpus family (folder)':32} {'rows':>5} {'REPRO':>6} {'NOT REPRO':>10} {'NOT EXPR':>9} {'REL ONLY':>9}")
    for folder, c in counts_by_folder(results).items():
        out(f"    {folder[:32]:32} {sum(c.values()):5d} {c[REPRODUCED]:6d} {c[NOT_REPRODUCED]:10d} {c[NOT_EXPRESSIBLE]:9d}"
            f" {c[RELATIVE_ONLY]:9d}")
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
    rel = [r for r in results if r.status == RELATIVE_ONLY]
    if rel:
        out(f"\n    {RELATIVE_ONLY_LABEL}: {len(rel)} rows (never a miss, never NOT EXPRESSIBLE, never in the ratchet)")
        for r in sorted(rel, key=lambda x: x.id):
            role = r.detail[len(RELATIVE_ONLY_LABEL):].lstrip("; ") or "-"
            out(f"      {r.id[:64]:64} {role[:60]}")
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
    source = baseline_source_ids(baseline) & listed
    n_src_now = sum(1 for r in results if r.status == REPRODUCED and r.id in source)
    out(f"    ratchet: {n_now}/{n_base} baseline rows still reproduce; {len(verdict['improved'])} IMPROVED; "
        f"{len(verdict['dropped'])} DROPPED")
    out(f"      SOURCE rows (answer uses a cell / rule solved from the row): {n_src_now}/{len(source)} reproduce; "
        f"EVIDENCE rows: {n_now - n_src_now}/{n_base - len(source)} reproduce")
    by_id = {r.id: r for r in results}
    rows = {r["id"]: r for r in corpus.get("rows", [])}
    accepted = verdict.get("dropped_source_accepted", [])
    for i, why in sorted((verdict.get("acceptances_refused") or {}).items()):
        out(f"      source_drops_accepted entry NOT honoured for {i}: {why}")
    for i in verdict["dropped"]:
        r, row = by_id.get(i), rows.get(i)
        kind = "SOURCE" if i in source else "EVIDENCE"
        excuse = " -- ACCEPTED source drop (source_drops_accepted)" if i in accepted else ""
        if row is None:
            out(f"      DROPPED  [{kind}] {i}: no longer in the corpus (remove it from the baseline deliberately)")
            continue
        o = row["outcome"]
        rec = f"recorded {o['winner']} turns {o.get('turns_range') or o.get('turns')}"
        if r is not None and r.answer is not None:
            a = r.answer
            got = f"facade {a.winner or 'no call'} turns {a.turns if a.turns is None else round(a.turns, 1)}"
        else:
            got = r.detail if r is not None else "not replayed"
        why = f" [{', '.join(r.fails)}]" if r is not None and r.fails else ""
        out(f"      DROPPED  [{kind}] {i}: {rec}; {got}{why}{excuse}")
    if verdict["improved"]:
        imp_src = [i for i in verdict["improved"] if (by_id.get(i) and by_id[i].tag.get("source"))]
        imp_ev = [i for i in verdict["improved"] if i not in imp_src]
        out(f"    IMPROVED (reproduce now, not yet in the baseline; add deliberately with "
            f"`py -m wos_sim.backtest --accept-improved`): {len(imp_src)} SOURCE, {len(imp_ev)} EVIDENCE")
        for i in imp_src:
            hits = "; ".join(f"{e['key']} 1 of {e['n_rows']}: {e.get('loo', '')}"
                             for e in by_id[i].tag.get("source_of", []) if e.get("source"))
            out(f"      IMPROVED [SOURCE]   {i}  ({hits})")
        for i in imp_ev:
            out(f"      IMPROVED [EVIDENCE] {i}")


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


def _verdict(baseline, repro, corpus_ids):
    if baseline is None:
        return None
    honoured, refused = honoured_source_drops(baseline)
    v = ratchet_verdict(baseline.get("reproduced", []), repro, corpus_ids,
                        source_ids=baseline_source_ids(baseline), accepted=honoured)
    v["acceptances_refused"] = refused
    return v


def _apply_loo(results, corpus: dict, ids, n: int, seed: int) -> None:
    """Decide SOURCE / EVIDENCE (leave-one-out) for the reproduced rows in `ids` whose tag is still a membership
    tag.  Only the rows the gate will WRITE or PRINT as IMPROVED are evaluated (each is one extra facade replay)."""
    rows = {r["id"]: r for r in corpus.get("rows", [])}
    todo = [r for r in results if r.id in ids and r.status == REPRODUCED and r.tag.get("loo") is False
            and r.id in rows]
    if not todo:
        return
    all_rows = corpus["rows"]
    derived_all = _derived(all_rows)
    for r in todo:
        r.tag = loo_tag(rows[r.id], r.tag, rows=all_rows, n=n, seed=seed, derived_all=derived_all)


def _write_baseline(results, corpus, n, seed, ids, baseline, keep_counts=False) -> None:
    """Write lab_baseline.json for `ids`: each tag refreshed from this run where the row reproduces now, the
    stored tag kept otherwise; `source_drops_accepted` carried over unchanged (it is edited only by hand)."""
    old_tags = dict((baseline or {}).get("row_tags") or {})
    tags = {}
    for r in results:
        if r.id in ids and r.status == REPRODUCED and r.tag.get("loo") is not False:
            tags[r.id] = r.tag
    for i in ids:
        tags.setdefault(i, old_tags.get(i, {"source": False, "source_of": [], "answered_by": None}))
    doc = baseline_document(results, corpus, n, seed, ids,
                            established=(baseline or {}).get("established", "2026-10-02"),
                            definition=(baseline or {}).get("_definition"), row_tags=tags,
                            source_drops_accepted=(baseline or {}).get("source_drops_accepted") or {})
    if keep_counts and baseline:
        for key in ("counts_when_written", "corpus", "run"):
            if key in baseline:
                doc[key] = baseline[key]
    BASELINE_PATH.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def run(update: bool = False, n: int = N_RUNS, seed: int = SEED, progress=None, tag_sources: bool = False) -> dict:
    """Replay the corpus and compute the verdict.  Returns {ok, results, verdict, baseline, corpus}.  With
    ``update`` (--accept-improved) the IMPROVED rows are ADDED to the baseline file (created if absent); this call
    never removes an id.  With ``tag_sources`` (--tag-sources) the SOURCE / EVIDENCE tags of the LISTED rows are
    refreshed from this run and nothing else changes (no id is added or removed)."""
    corpus = load_corpus()
    results = replay_corpus(corpus["rows"], n=n, seed=seed, progress=progress)
    baseline = load_baseline()
    repro = {r.id for r in results if r.status == REPRODUCED}
    corpus_ids = {r["id"] for r in corpus["rows"]}
    verdict = _verdict(baseline, repro, corpus_ids)
    # leave-one-out tags (SOURCE_RULE) for the rows this run writes or prints as IMPROVED
    need = set(verdict["improved"]) if verdict is not None else set()
    if update or tag_sources:
        need |= set((baseline or {}).get("reproduced", [])) | (set(repro) if verdict is None else set())
    _apply_loo(results, corpus, need, n, seed)
    if update:
        keep = set(baseline.get("reproduced", [])) if baseline else set()
        add = repro if verdict is None else set(verdict["improved"])
        _write_baseline(results, corpus, n, seed, keep | add, baseline)
    elif tag_sources and baseline is not None:
        _write_baseline(results, corpus, n, seed, set(baseline.get("reproduced", [])), baseline, keep_counts=True)
    if update or (tag_sources and baseline is not None):
        baseline = load_baseline()
        verdict = _verdict(baseline, repro, corpus_ids)
    return {"ok": verdict is not None and verdict["ok"], "results": results, "verdict": verdict,
            "baseline": baseline, "corpus": corpus}


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    res = run(update="--accept-improved" in argv, tag_sources="--tag-sources" in argv)
    print_lab_report(res["results"], res["corpus"], res["baseline"])
    print_ratchet(res["verdict"], res["results"], res["corpus"], res["baseline"])
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
