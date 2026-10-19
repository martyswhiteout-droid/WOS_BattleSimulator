"""Compact fact table for the round-3 gap-test battle reports (extract only, no analysis).

Reads the schema-v2 report JSONs in
``wos_sim/data/experiments/Lab tests for the eight open gaps/`` (found by the Bxxxxx id at the end of the file
name) and ``TROOP_SKILL_COUNTERS.csv`` from the same folder, and prints, for the reference reports and the new
(19 Oct) reports:

  * id, test id (file name prefix), battle date, turns (+ trigger_count if different), winner;
  * per side: name, troops / losses / injured / lightly injured / survivors / kills, tier_display, composition or
    deployed class, the 12 stat rows (one line per class present), hero skills (S1/S2/S3 level, triggers/kills),
    specials (label=value), t12_skill_levels, joiner flags;
  * the troop chance-skill counters from the CSV (side/class name triggers/kills);
  * participants (player troops kills, rows: type FC kills).

Then a DIFF section (new report vs the reference with the same two accounts; only differing stat rows) and one
line per new report on whether the side that should take no damage has injured = 0, then a list of fields that
were missing or oddly shaped.  All output is ASCII.

Run (from the repo root):
    set PYTHONIOENCODING=utf-8   (PowerShell: $env:PYTHONIOENCODING='utf-8')
    py -m wos_sim.formula_research.gap_tests_round3_facts
"""
from __future__ import annotations

import csv
import glob
import io
import json
import os
import re
import sys
import unicodedata

DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "experiments",
                                    "Lab tests for the eight open gaps"))

REFERENCES = [
    ("B00003", "S0 17 Oct"), ("B00024", "8A"), ("B00025", "8B"), ("B00026", "8C"), ("B00002", "1A-1"),
    ("B00027", "1A-2"), ("B00009", "1C-3"), ("B00021", "1C-1 no Gatot"), ("B00028", "1D-R1"), ("B00029", "1D-R2"),
    ("B00030", "6-1"), ("B00031", "6-2"), ("B00020", "test 5"), ("B00015", "3A"),
]
NEW = ["B00032", "B00033", "B00035", "B00036", "B00037", "B00038", "B00039", "B00040", "B00041", "B00042",
       "B00043", "B00044", "B00045", "B00046", "B00047", "B00048", "B00049"]

# new report -> {side: (reference id, reference side)}
_MV = {"attacker": ("B00003", "attacker"), "defender": ("B00003", "defender")}       # Mueller v Mr Garvey
_MA = {"attacker": ("B00029", "attacker"), "defender": ("B00029", "defender")}       # Marty v Mueller (1E / 1I)
_MB = {"attacker": ("B00030", "attacker"), "defender": ("B00030", "defender")}       # Marty v Mueller (1F / 1H)
_MG = {"attacker": ("B00009", "attacker"), "defender": ("B00003", "defender")}       # Marty v Mr Garvey
_AG = {"attacker": ("B00020", "attacker"), "defender": ("B00020", "defender")}       # Alpaca v Mr Garvey
DIFF_REF = {
    "B00032": _MV, "B00049": _MV,
    "B00033": _MA, "B00035": _MA, "B00045": _MA, "B00046": _MA, "B00047": _MA,
    "B00036": _MB, "B00037": _MB, "B00038": _MB, "B00042": _MB, "B00043": _MB, "B00044": _MB,
    "B00039": _MG, "B00040": _MG, "B00041": _MG,
    "B00048": _AG,
}
# new report -> side that is supposed to take no damage (None = none designated)
NO_DAMAGE_SIDE = {
    "B00036": ("attacker", "whale"), "B00037": ("attacker", "whale"), "B00038": ("attacker", "whale"),
    "B00042": ("attacker", "whale"), "B00043": ("attacker", "whale"), "B00044": ("attacker", "whale"),
    "B00039": ("defender", "Mr Garvey"), "B00040": ("defender", "Mr Garvey"), "B00041": ("defender", "Mr Garvey"),
    "B00048": ("defender", "Mr Garvey"), "B00032": ("defender", "Mr Garvey"), "B00049": ("defender", "Mr Garvey"),
}

CLASS_ORDER = ["Infantry", "Lancer", "Marksman"]
CLASS_SHORT = {"Infantry": "Inf", "Lancer": "Lan", "Marksman": "MM"}
STAT_ORDER = [("Attack", "A"), ("Defense", "D"), ("Lethality", "L"), ("Health", "H")]
ALIASES = {"沃草泥的馬": "Alpaca"}          # a name that has no ASCII part at all

ODDITIES = []                              # (report id, kind, text)


# ----------------------------------------------------------------------------------------------------- helpers
def asc(text):
    """ASCII-only version of a name/label (Chinese parts dropped, u-umlaut -> ue)."""
    if text is None:
        return "None"
    s = str(text)
    for k, v in ALIASES.items():
        s = s.replace(k, v)
    s = s.replace("ü", "ue").replace("Ü", "Ue")
    s = unicodedata.normalize("NFKD", s)
    s = s.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"\s+", " ", s).strip()


def fstat(v):
    """Stat percent: one decimal when that is exact, else as stored."""
    if isinstance(v, (int, float)) and abs(v * 10 - round(v * 10)) < 1e-6:
        return "%.1f" % v
    return fmt(v)


def fmt(v):
    if v is None:
        return "None"
    if isinstance(v, float):
        if v == 0:
            return "0"
        return ("%.4f" % v).rstrip("0").rstrip(".")
    return str(v)


def odd(rid, text, kind="other"):
    ODDITIES.append((rid, kind, text))


def load_reports():
    files = {}
    for f in glob.glob(os.path.join(DIR, "*.json")):
        m = re.search(r"_(B\d{5})\.json$", f)
        if m:
            files[m.group(1)] = f
    return files


def load_counters():
    out = {}
    path = os.path.join(DIR, "TROOP_SKILL_COUNTERS.csv")
    with io.open(path, encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            out.setdefault(row["report_id"], []).append(row)
    return out


# ----------------------------------------------------------------------------------------------------- printing
def comp_text(side):
    comp = side.get("composition")
    parts = []
    if comp:
        if isinstance(comp, dict):
            for cls in CLASS_ORDER + [c for c in comp if c not in CLASS_ORDER]:
                if cls not in comp:
                    continue
                c = comp[cls]
                if isinstance(c, dict):
                    sh = c.get("share")
                    parts.append("%s x%s (share %s, FC %s, T%s)" % (
                        CLASS_SHORT.get(cls, cls), fmt(c.get("count")),
                        ("%.3f" % sh) if isinstance(sh, (int, float)) else fmt(sh),
                        fmt(c.get("fc_badge")), fmt(c.get("tier_level"))))
                else:
                    parts.append("%s %s" % (CLASS_SHORT.get(cls, cls), fmt(c)))
        else:
            parts.append(asc(json.dumps(comp)))
    dc = side.get("deployed_class")
    txt = ("composition: " + "; ".join(parts)) if parts else ""
    if dc is not None:
        txt += ("  | " if txt else "") + "deployed_class: %s" % dc
    return txt if txt else "composition: None"


def stat_lines(side):
    sp = side.get("stats_pct") or {}
    out = []
    for cls in CLASS_ORDER + [c for c in sp if c not in CLASS_ORDER]:
        if cls not in sp:
            continue
        st = sp[cls] or {}
        out.append("%-3s %s" % (CLASS_SHORT.get(cls, cls),
                                " ".join("%s %s" % (short, fstat(st.get(full))) for full, short in STAT_ORDER)))
    return out


def hero_text(side):
    hs = side.get("hero_skills") or []
    if not hs:
        return "none"
    order, by = [], {}
    for h in hs:
        name = asc(h.get("hero"))
        if name not in by:
            by[name] = []
            order.append(name)
        slot = str(h.get("slot") or "?").replace("Skill ", "S")
        by[name].append("%s L%s %s/%s" % (slot, "?" if h.get("level") is None else h.get("level"),
                                          fmt(h.get("triggers")), fmt(h.get("kills"))))
    return " | ".join("%s %s" % (n, "; ".join(by[n])) for n in order)


def specials_text(side):
    sp = side.get("specials") or []
    if not sp:
        return "none"
    return "; ".join("%s=%s%s" % (asc(s.get("label")).replace("Appointment-based Troop's ", "Appt "), fmt(s.get("value")),
                                  "" if s.get("applies_to") in (None, "own") else " (%s)" % s.get("applies_to"))
                     for s in sp)


def participants_lines(side):
    out = []
    for p in side.get("participants") or []:
        rows = p.get("rows") or []
        rtxt = ", ".join("%s FC%s k=%s" % (CLASS_SHORT.get(r.get("troop_type"), r.get("troop_type")),
                                           fmt(r.get("fc_badge")), fmt(r.get("kills"))) for r in rows)
        flag = p.get("flag_hero")
        out.append("%s%s troops %s kills %s [rows: %s]%s" % (
            asc(p.get("player")), " (captain)" if p.get("is_captain") else "", fmt(p.get("troops")),
            fmt(p.get("kills")), rtxt if rtxt else "none", (" flag=%s" % asc(flag)) if flag else ""))
    return out


def print_side(label, side, rid):
    print("  %s %s: troops %s | losses %s | injured %s | lightly %s | survivors %s | kills %s | tier %s" % (
        label, asc(side.get("name")), fmt(side.get("troops")), fmt(side.get("losses")), fmt(side.get("injured")),
        fmt(side.get("lightly_injured")), fmt(side.get("survivors")), fmt(side.get("kills")),
        asc(side.get("tier_display"))))
    print("    %s" % comp_text(side))
    for ln in stat_lines(side):
        print("    stats " + ln)
    print("    skills: %s" % hero_text(side))
    print("    specials: %s" % specials_text(side))
    if side.get("t12_skill_levels") is not None:
        print("    t12_skill_levels: %s" % json.dumps(side["t12_skill_levels"], sort_keys=True))
    if side.get("joiner_flags"):
        print("    joiner_flags: %s" % ", ".join(asc(x) for x in side["joiner_flags"]))
    # oddities
    for key in ("name", "troops", "losses", "injured", "lightly_injured", "survivors", "tier_display", "stats_pct",
                "hero_skills", "specials", "participants"):
        if key not in side:
            odd(rid, "%s: key '%s' missing" % (label.strip(), key))
        elif side[key] is None:
            odd(rid, "%s: '%s' is null" % (label.strip(), key))
    if "composition" not in side and side.get("deployed_class") is None:
        odd(rid, "%s: neither composition nor deployed_class" % label.strip())
    for cls, st in (side.get("stats_pct") or {}).items():
        for full, _short in STAT_ORDER:
            if st is None or st.get(full) is None:
                odd(rid, "%s: stats_pct %s %s missing/null" % (label.strip(), cls, full))
    if len(side.get("stats_pct") or {}) != 3:
        odd(rid, "%s: stats_pct has %d classes (%s)" % (label.strip(), len(side.get("stats_pct") or {}),
                                                        ",".join((side.get("stats_pct") or {}).keys())))
    for h in side.get("hero_skills") or []:
        for key in ("level", "triggers", "kills"):
            if h.get(key) is None:
                odd(rid, "%s: hero %s %s %s is null" % (label.strip(), asc(h.get("hero")), h.get("slot"), key))
    if side.get("kills") is None:
        odd(rid, label.strip(), kind="kills_null")
    for p in side.get("participants") or []:
        if not (p.get("rows")):
            odd(rid, "%s %s (troops %s, kills %s)" % (
                label.strip(), asc(p.get("player")), fmt(p.get("troops")), fmt(p.get("kills"))), kind="no_rows")
        elif p.get("kills") is None:
            odd(rid, "%s: participant %s kills null" % (label.strip(), asc(p.get("player"))))


def print_report(rid, tag, d, counters, fname):
    ti = d.get("turn_inference") or {}
    turns, trig = ti.get("turns"), ti.get("trigger_count")
    ttxt = "turns %s" % fmt(turns)
    if trig != turns:
        ttxt += " (trigger_count %s)" % fmt(trig)
    win = (d.get("outcome") or {}).get("winner")
    test_id = os.path.basename(fname).split("_")[0]
    print("%s | test %s%s | %s | %s | winner %s" % (rid, test_id, (" [%s]" % tag) if tag else "",
                                                    d.get("battle_date"), ttxt, win))
    if d.get("turn_inference") is None:
        odd(rid, "turn_inference is null (whole object); turns/trigger_count not available")
    elif turns is None:
        odd(rid, "turn_inference.turns missing")
    if win is None:
        odd(rid, "outcome.winner missing")
    print_side("ATT", d["attacker"], rid)
    print_side("DEF", d["defender"], rid)
    rows = counters.get(rid, [])
    if rows:
        print("  troop counters: " + "; ".join("%s/%s %s %s/%s" % (
            (r["role"] or r["side"])[:3], CLASS_SHORT.get(r["class"], r["class"]), asc(r["name"]),
            r["triggers"], r["kills"]) for r in rows))
    else:
        print("  troop counters: none in CSV")
        odd(rid, "no rows in TROOP_SKILL_COUNTERS.csv")
    for lab, key in (("ATT", "attacker"), ("DEF", "defender")):
        lines = participants_lines(d[key])
        if lines:
            print("  participants %s:" % lab)
            for ln in lines:
                print("    " + ln)
        else:
            print("  participants %s: none" % lab)
    print()


def stat_value(side, cls, stat):
    return ((side.get("stats_pct") or {}).get(cls) or {}).get(stat)


def print_diffs(reports):
    print("=" * 100)
    print("DIFF: new report vs reference (same two accounts); only differing stat rows")
    print("      format: report side class stat: reference -> new")
    print("=" * 100)
    for rid in NEW:
        for side_name, (ref_id, ref_side) in DIFF_REF[rid].items():
            new, ref = reports[rid][side_name], reports[ref_id][ref_side]
            diffs = []
            extra = (set((new.get("stats_pct") or {}).keys()) | set((ref.get("stats_pct") or {}).keys())) - set(CLASS_ORDER)
            classes = CLASS_ORDER + sorted(extra)
            for cls in classes:
                for stat, _short in STAT_ORDER:
                    a, b = stat_value(ref, cls, stat), stat_value(new, cls, stat)
                    if a is None and b is None:
                        continue
                    if a is None or b is None or abs(float(a) - float(b)) > 1e-9:
                        diffs.append("%s %s %s %s: %s -> %s" % (rid, side_name[:3], cls, stat, fstat(a), fstat(b)))
            head = "%s %s (%s) vs %s %s (%s)" % (rid, side_name[:3], asc(new.get("name")), ref_id, ref_side[:3],
                                                 asc(ref.get("name")))
            if diffs:
                print(head)
                for ln in diffs:
                    print("  " + ln)
            else:
                print(head + ": no differing rows")
    print()
    print("=" * 100)
    print("NO-DAMAGE SIDE CHECK (injured = 0 ?)")
    print("=" * 100)
    for rid in NEW:
        spec = NO_DAMAGE_SIDE.get(rid)
        if not spec:
            print("%s: no no-damage side designated" % rid)
            continue
        side_name, who = spec
        s = reports[rid][side_name]
        inj = s.get("injured")
        print("%s: %s side (%s, %s) injured = %s -> injured==0: %s | losses %s | lightly_injured %s | survivors %s" % (
            rid, side_name[:3], who, asc(s.get("name")), fmt(inj), "YES" if inj == 0 else "NO",
            fmt(s.get("losses")), fmt(s.get("lightly_injured")), fmt(s.get("survivors"))))
    print()


def main():
    files = load_reports()
    counters = load_counters()
    ids = [r for r, _ in REFERENCES] + NEW
    reports = {}
    for rid in ids:
        f = files.get(rid)
        if not f:
            print("MISSING FILE for %s" % rid)
            odd(rid, "report file not found")
            continue
        with io.open(f, encoding="utf-8") as fh:
            reports[rid] = json.load(fh)
    print("FACT TABLE - gap tests round 3 (source: %s)" % asc(DIR))
    print("Counter rows are role/class name triggers/kills; skills are 'Hero S1 L<level> triggers/kills'; "
          "stats are percent rows A D L H.")
    print()
    print("#" * 100)
    print("GROUP: references")
    print("#" * 100)
    for rid, tag in REFERENCES:
        if rid in reports:
            print_report(rid, tag, reports[rid], counters, files[rid])
    print("#" * 100)
    print("GROUP: new (19 Oct)")
    print("#" * 100)
    for rid in NEW:
        if rid in reports:
            print_report(rid, "", reports[rid], counters, files[rid])
    print_diffs(reports)
    print("=" * 100)
    print("FIELDS MISSING OR ODDLY SHAPED")
    print("=" * 100)
    if not ODDITIES:
        print("none")
    kn = {}
    for rid, kind, txt in ODDITIES:
        if kind == "kills_null":
            kn.setdefault(rid, []).append(txt)
    if kn:
        print("side-level 'kills' is null: " + "; ".join("%s (%s)" % (r, ",".join(v)) for r, v in kn.items()))
    nr = {}
    for rid, kind, txt in ODDITIES:
        if kind == "no_rows":
            nr.setdefault(rid, []).append(txt)
    if nr:
        print("participants with empty 'rows' list (side player troops, kills):")
        for r, v in nr.items():
            print("  %s: %s" % (r, "; ".join(v)))
    for rid, kind, txt in ODDITIES:
        if kind not in ("kills_null", "no_rows"):
            print("%s: %s" % (rid, txt))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
