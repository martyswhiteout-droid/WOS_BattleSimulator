"""Stage 8R / R0 -- which corpus rows each frozen cell / measured rule was SOLVED FROM.

A row whose answer depends on a cell solved from that same row is SOURCE (non-evidence): reproducing it
proves nothing about the law (2026-10-02 design review).  These sets are MEMBERSHIP: the scoreboard reports them
as such ("SOURCE (1 of 39)"); the lab-gate ratchet decides SOURCE / EVIDENCE among the members by leave-one-out
(wos_sim/lab_gate.SOURCE_RULE, eval-R1 condition 3).  The sets below are read from the frozen tables'
own `sources` text and, for the median cells, re-selected with the SAME filters the derive functions use
(stage5_law.derive_from_corpus, stage6_tables.derive_from_corpus) -- the registry adds no number.

Keys match the provenance cell keys ("K Inf->Inf", "G_w Infantry T7", "B mueller.aurad", ...) and, for
rules, registry keys matched by rule-name prefix: the composition rules and (eval-R0 condition 4) the COUNT
rules -- rule C (its exponent was chosen by best fit on NanoMart_100/200/250/300_NoHero: SOURCE; SetC 2v2
and 10v10 were used to construct it: CONSTRUCTION, `construction()`), the measured sqrt(N) regime and the
linear target count.  The set size lets the scoreboard say "SOURCE (1 of 1)" versus "SOURCE (1 of 39)".
"""
from __future__ import annotations

from wos_sim.formula_research import stage5_law as s5
from wos_sim.formula_research import stage6_tables as t6
from wos_sim.formula_research import stage6_gatot as gk

#: cells frozen from named rows (id prefixes), read from stage6_tables.K_CELLS / _G_W_MEASURED /
#: _G_L_MEASURED / PAIR_CELLS sources, stage6_hero_state B_by_copy_state sources, stage6_gatot ids
_NAMED = {
    "K Mar->Inf": ["ENIF1b_R02"],                              # K_CELLS: "ENIF1b_R02 ... FROZEN"
    "K Lan->Mar": ["ENIF3_R08"],                               # K_CELLS: "ENIF3_R08 ... FROZEN"
    "K Mar->Mar": ["FarSeer_1v1_T1MMvT1MM_Gordonlvl1"],        # K_CELLS: Gordon battery band [18,19]
    "K Lan->Inf": [gk.MOB_IDS["M_Lan_40"], gk.MOB_IDS["M_Lan_41"], gk.MOB_IDS["M_MM_22"]],
    "G_w Infantry T7": ["MuellerAlpaca_1v1_T7InfvFC1T1Inf_AttInfA+179.1D+179.7L+112.0H+108.7_DefInfA+176.2D+"
                        "169.0L+109.7H+109.3_NoAttackerHero_AlpacaFC1T1Vulcanus_20260718_235302"],
    "G_w Lancer T3": ["ENIF3_R09", "ENIF3_R08"],
    "G_w Lancer T6": ["ENIF3_R10", "ENIF3_R08"],
    "G_l Marksman T3": ["ENIF2_R06"],
    "G_l Marksman T6": ["ENIF2_R07"],
    "G_w_pair Inf T10FC2->Inf T9": ["H11_"],
    "B mueller.aurad": [gk.MOB_IDS["M_MM_22"]],
    "B farseer.aurad": [gk.MOB_IDS["F_MM_33"]],
    "B alpaca.aurad": ["MuellerAlpaca_204v1", "MuellerAlpaca_205v1"],
    "K_LanInf_gate T6": [gk.MOB_IDS["M_Lan_40"], gk.MOB_IDS["M_Lan_41"], gk.MOB_IDS["M_MM_22"]],
    "K_LanInf_gate T3": [gk.MOB_IDS["F_Lan_66"], gk.MOB_IDS["F_Lan_67"], gk.MOB_IDS["F_MM_33"]],
    "S_curve mueller": [gk.SINGLE_IDS["T1_102"], gk.SINGLE_IDS["T3_R11"]],
}
#: the stage-5 composition measurements (stage5_composition.derive_ratios)
_COMPOSITION_PREFIXES = ["manual_ladder_n", "ColonelMuller_1v2_T1InfvT1Inf+T1MM_Gatot_Gatot",
                         "MuellerAlpaca_2v2_2T1InfvFC1T1Inf", "manual_mixed_"]
_COMPOSITION_FOLDERS = ("Meuller_Alpaca_v5_8_Battle", "MuellerAlpaca_Gatot_2v2")

#: the COUNT RULES' rows (eval-R0 m4 / condition 4).  Keys are matched against provenance rule names.
_COUNT_RULES = {
    # rule C's exponent was chosen by grid best fit on these four rows (probe03 PART 1, "joint best p=0.50")
    "rule pooling C": ["NanoMart_100_NoHero", "NanoMart_200_NoHero", "NanoMart_250_NoHero", "NanoMart_300_NoHero"],
    # the measured sqrt(N) regime: STAGE3_REPORT s.5 (g/sqrt(N)) + ENIF1b R03 (design L12)
    "rule pooling sqrt_measured": ["NanoMart_2v1_T1InfvT1Inf", "NanoMart_SetC_3v1", "NanoMart_1v2_T1InfvT1Inf",
                                   "NanoMart_SetC_1v3", "NanoMart_SetC_1v5", "ENIF1b_R03"],
    # the linear target count: the five hero-less rows stage6_tables.json count_law names (FarSeer 1v18 x3 =
    # the three beast rows that killed all 18, A04, N01); AV01-AV03 were checks, not sources
    "rule target count linear": ["A04_", "N01_"],
}
#: rows used to CONSTRUCT rule C (rv04 set their clock to the observed 1v1 band): not a fit, not evidence
_CONSTRUCTION = {"rule pooling C": ["NanoMart_SetC_2v2", "NanoMart_10v10"]}
#: provenance rule-name prefix -> registry key
_RULE_KEYS = (("pooling: beyond_measured (C)", "rule pooling C"),
              ("pooling: sqrt_measured", "rule pooling sqrt_measured"),
              ("target count: linear, ceil", "rule target count linear"),
              ("composition: sequential tanking", "rule composition: sequential tanking"),
              # R3: the same stage-5 measurements, applied only inside their measured regime
              ("composition (R3): sequential tanking", "rule composition: sequential tanking"))


def _ids_with_prefixes(rows, prefixes):
    return {r["id"] for r in rows if any(r["id"].startswith(p) for p in prefixes)}


def build(rows) -> dict:
    """{cell or rule key: set(row ids)} for the current corpus."""
    out = {k: _ids_with_prefixes(rows, v) for k, v in _NAMED.items()}
    k_cells, anchor, gw_ladder, gl_rows = {}, set(), {}, {}
    for r in rows:
        w, l = s5._wl(r)
        if not w:
            continue
        uw, ul = s5._single(w), s5._single(l)
        if s5._is_1v1(r, ("clean",)):
            if uw["cls"] == ul["cls"] == "Infantry" and uw["tier"] == ul["tier"]:
                anchor.add(r["id"])                                   # K(Inf->Inf) median (39 rows)
            if uw["tier"] == 1 and ul["tier"] == 1 and (uw["cls"], ul["cls"]) != ("Infantry", "Infantry"):
                k_cells.setdefault((uw["cls"], ul["cls"]), set()).add(r["id"])
            if r["folder"] == "FarSeerGatot_v3" and uw["cls"] == "Infantry" and ul["tier"] == 1:
                gw_ladder.setdefault(uw["tier"], set()).add(r["id"])
                if ul["cls"] != "Infantry" and uw["tier"] == 1:
                    # the T1 rung of a Lancer / Marksman target series is the reference of every ratio
                    gw_ladder.setdefault(("ref", ul["cls"]), set()).add(r["id"])
            if (r["folder"] == "Lab Rat" and uw["cls"] == ul["cls"] == "Infantry" and uw["tier"] == 3
                    and ul["tier"] == 1):
                gw_ladder.setdefault(3, set()).add(r["id"])
            if (r["folder"] in ("MuellerAlpaca_Gatot_v5", "MuellerAlpaca") and uw["cls"] == "Infantry"
                    and uw["tier"] == 1 and ul["tier"] > 1 and ul["cls"] in ("Infantry", "Lancer")):
                gl_rows.setdefault((ul["cls"], ul["tier"]), set()).add(r["id"])
        if (r["folder"] == "Lab Rat" and "Beast" in r["id"] and uw and r["outcome"]["turns"]
                and r["outcome"]["turns"] < t6.CAP_TURNS
                and w["casualties"]["kills"] == sum(c["count"] for c in l["classes"])):
            gw_ladder.setdefault(uw["tier"], set()).add(r["id"])
    out["K Inf->Inf"] = anchor
    for (d, t), ids in k_cells.items():
        if d == "Infantry":
            out[f"K {d[:3]}->{t[:3]}"] = ids
    refs = set().union(*(v for k, v in gw_ladder.items() if isinstance(k, tuple))) if gw_ladder else set()
    for tier in range(2, 7):
        if tier in gw_ladder:
            out[f"G_w Infantry T{tier}"] = gw_ladder[tier] | refs
    for (cls, tier), ids in gl_rows.items():
        out[f"G_l {cls} T{tier}"] = ids
    # factorised cells are built from the measured cells they factor
    fac = set()
    for key in ("K Lan->Mar", "K Inf->Mar", "K Mar->Inf", "K Inf->Inf", "K Mar->Mar", "K Inf->Lan"):
        fac |= out.get(key, set())
    out["K Lan->Lan"] = out["K Mar->Lan"] = fac
    comp_ids = _ids_with_prefixes(rows, _COMPOSITION_PREFIXES) | {
        r["id"] for r in rows if r["folder"] in _COMPOSITION_FOLDERS}
    out["rule composition: sequential tanking"] = comp_ids
    for key, prefixes in _COUNT_RULES.items():
        out[key] = _ids_with_prefixes(rows, prefixes)
    for r in rows:                         # the three FarSeer 1v18 beast rows that killed all 18 (C6's filter)
        w, l = s5._wl(r)
        if (w and r["folder"] == "Lab Rat" and "Beast" in r["id"] and r["outcome"]["turns"]
                and r["outcome"]["turns"] < t6.CAP_TURNS
                and w["casualties"]["kills"] == sum(c["count"] for c in l["classes"])):
            out["rule target count linear"].add(r["id"])
    # interpolated G cells inherit their bracketing rungs' sources
    for cls in ("Lancer", "Marksman"):
        for tier, cell in t6.G_W.get(cls, {}).items():
            if cell["status"] == "interpolated":
                out[f"G_w {cls} T{tier}"] = out.get(f"G_w {cls} T1", set()) | out.get(f"G_w {cls} T3", set()) | \
                    out.get(f"G_w {cls} T6", set())
        for tier, cell in t6.G_L.get(cls, {}).items():
            if cell["status"] == "interpolated":
                out[f"G_l {cls} T{tier}"] = out.get(f"G_l {cls} T3", set()) | out.get(f"G_l {cls} T6", set())
    return out


_REGISTRY = None


def registry() -> dict:
    """{"cells": build(rows), "construction": construction(rows)} for the corpus on disk, built once per
    process (the corpus is the frozen tables' own source file, stage6_tables.CORPUS)."""
    global _REGISTRY
    if _REGISTRY is None:
        rows = t6._rows()
        _REGISTRY = {"cells": build(rows), "construction": construction(rows)}
    return _REGISTRY


def rule_keys(rule_names) -> list:
    """The registry keys of the rules an answer used (matched by rule-name prefix)."""
    return sorted({rk for name in rule_names for prefix, rk in _RULE_KEYS if name.startswith(prefix)})


def construction(rows) -> dict:
    """{rule key: set(row ids)} of the rows used to CONSTRUCT a rule (not solved from, not evidence)."""
    return {k: _ids_with_prefixes(rows, v) for k, v in _CONSTRUCTION.items()}


def sources_hit(prov, row_id: str, registry: dict, constructed: dict | None = None) -> list:
    """[(key, n_sources, kind)] of every cell / rule the answer used whose source set contains `row_id`;
    kind "SOURCE" (the cell / rule was solved or chosen by fit from that row) or "CONSTRUCTION"."""
    hits = []
    for key in prov.cells:
        ids = registry.get(key)
        if ids and row_id in ids:
            hits.append((key, len(ids), "SOURCE"))
    used = {rk for name in prov.rules for prefix, rk in _RULE_KEYS if name.startswith(prefix)}
    for rk in sorted(used):
        ids = registry.get(rk)
        if ids and row_id in ids:
            hits.append((rk, len(ids), "SOURCE"))
        cids = (constructed or {}).get(rk)
        if cids and row_id in cids:
            hits.append((rk, len(cids), "CONSTRUCTION"))
    return hits
