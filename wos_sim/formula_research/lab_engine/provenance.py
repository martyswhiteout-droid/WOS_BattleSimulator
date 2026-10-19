"""Stage 8R / R0 -- the provenance record every lab_engine answer carries.

Two kinds of entries:
  * CELLS -- a table value the per-unit clock used (K, G_w, G_l, a PAIR cell, a Gatot budget B, the
    S-curve).  Its `status` is the frozen table's own provenance word (stage6_tables.py); `level` folds
    those words into grades:
        measured                     measured, measured_pair, measured_step (a tier above T10: the MEASURED
                                     tier_steps cell -- the T10 cell it moves is recorded as its own cell)
        measured_model_conditional   edge_implied (K(Lan->Inf): measured THROUGH the Gatot budget model),
                                     supported_step (a tier above T10 whose tier_steps cell is SUPPORTED:
                                     measured THROUGH pooling rule C, tier_steps.CONDITION)
        derived                      factorized, interpolated (stage-6 readings), and the two R6
                                     candidate readings when their disabled branch is switched on
        extrapolated                 extrapolated, fallback_infantry, bounded
        fitted                       a constant solved so that battles come out right (the Gatot
                                     hero-led S-curve: 2 parameters solved from 2 rows) -- banned as a
                                     default, available only as a flagged, off-by-default branch
  * RULES -- a mechanism the turn loop applied (cap, pooling regime, target-count regime, folds, kits,
    tie rule ...), with a status word:
        MEASURED    a Type-1 battle pins it
        DERIVED     arithmetic on measured values or game text, no new number
        ADOPTED     a reading the law files adopted without a decisive battle (e.g. the pooled divisor
                    for simultaneous cuts, GAME_RULES s.6t)
        PRESUMED    stated as presumed in the law file that owns it (the timed-cut window)
        SUPPORTED   supported by count rows, mechanism unknown, rule constructed (the C-normalised
                    pooling beyond the measured sqrt range, 2026-10-02 design review)
        ASSUMED     no battle pins it (e.g. HP-limited overflow at a class boundary)
        FITTED      a fitted piece is in the answer (off by default; flagged branch only)
        UNMODELLED  something is present that no frozen kit models (a hero, a joiner, a buff); the turn
                    loop runs WITHOUT it and the answer leaves the validated domain
        STRUCTURAL  (R2) the meaning of the row, not a reading (a -100 % row is a negation: x0)
        MISENCODED  (R2) a catalog row known to encode a different mechanic than the game text (QA 2026-10-02:
                    shields coded as +30 % Defense, damage bonuses coded as Attack); carried as coded,
                    unvalidated

HEADLINE SUPPRESSION (design 4.9; eval-R0 M3): `all_cells_measured` is False as soon as ANY cell used is
not MEASURED; `confident_headline_allowed` is True only when every cell AND every rule used is MEASURED
(a SUPPORTED pooling rule, an ASSUMED rule, the DERIVED Vulcanus folds, ... all withhold it).

The record never changes a number; it only says which numbers and rules produced the answer.
"""
from __future__ import annotations

CELL_LEVEL = {
    "measured": "measured",
    "measured_pair": "measured",
    "measured_step": "measured",                                # 2026-10-20: tier_steps, MEASURED cell
    "edge_implied": "measured_model_conditional",
    "supported_step": "measured_model_conditional",             # 2026-10-20: tier_steps, SUPPORTED cell (rule C)
    "solved_model_conditional": "measured_model_conditional",   # a Gatot budget B (one battle, one copy)
    "factorized": "derived",
    "interpolated": "derived",
    "derived_passive_corrected": "derived",
    "derived_hidden_base": "derived",
    "extrapolated": "extrapolated",
    "fallback_infantry": "extrapolated",
    "bounded": "extrapolated",
    "fitted": "fitted",
}
RULE_STATUSES = ("MEASURED", "DERIVED", "ADOPTED", "PRESUMED", "SUPPORTED", "ASSUMED", "FITTED",
                 "UNMODELLED", "STRUCTURAL", "MISENCODED")
#: the answer's one-word grade, best to worst
ROLLUP_ORDER = ("measured", "measured_model_conditional", "derived", "supported", "assumed",
                "extrapolated", "fitted", "unmodelled")
_RULE_GRADE = {"MEASURED": "measured", "DERIVED": "derived", "ADOPTED": "derived", "PRESUMED": "derived",
               "SUPPORTED": "supported", "ASSUMED": "assumed", "FITTED": "fitted",
               "UNMODELLED": "unmodelled", "STRUCTURAL": "derived", "MISENCODED": "assumed"}


class Provenance:
    """Collects cells, rules and flags; de-duplicates by key so a per-turn recompute adds nothing new."""

    def __init__(self):
        self.cells: dict = {}
        self.rules: dict = {}
        self.flags: set = set()

    # ------------------------------------------------------------------ entries
    def cell(self, kind: str, key: str, value: float, status: str, source=None) -> None:
        if status not in CELL_LEVEL:
            raise ValueError(f"unknown cell status {status!r} for {kind} {key}")
        k = f"{kind} {key}"
        if k not in self.cells:
            self.cells[k] = {"kind": kind, "key": key, "value": value, "status": status,
                             "level": CELL_LEVEL[status], "source": source}

    def rule(self, name: str, status: str, source: str = "", detail: str = "") -> None:
        if status not in RULE_STATUSES:
            raise ValueError(f"unknown rule status {status!r} for {name}")
        if name not in self.rules:
            self.rules[name] = {"status": status, "source": source, "detail": detail}

    def flag(self, text: str) -> None:
        self.flags.add(text)

    def merge(self, other: "Provenance") -> None:
        for k, v in other.cells.items():
            self.cells.setdefault(k, v)
        for k, v in other.rules.items():
            self.rules.setdefault(k, v)
        self.flags |= other.flags

    # ------------------------------------------------------------------ roll-up
    def cell_level(self) -> str:
        worst = 0
        order = ("measured", "measured_model_conditional", "derived", "extrapolated", "fitted")
        for c in self.cells.values():
            worst = max(worst, order.index(c["level"]))
        return order[worst]

    def unmodelled(self) -> list:
        return sorted(n for n, r in self.rules.items() if r["status"] == "UNMODELLED")

    def fitted(self) -> list:
        return sorted([n for n, r in self.rules.items() if r["status"] == "FITTED"]
                      + [k for k, c in self.cells.items() if c["level"] == "fitted"])

    @property
    def all_cells_measured(self) -> bool:
        return all(c["level"] == "measured" for c in self.cells.values())

    @property
    def all_rules_measured(self) -> bool:
        return all(r["status"] == "MEASURED" for r in self.rules.values())

    @property
    def confident_headline_allowed(self) -> bool:
        """Design 4.9: a confident headline only when EVERY cell and EVERY rule used is MEASURED."""
        return self.all_cells_measured and self.all_rules_measured

    def rollup(self) -> str:
        """One word for the answer: the worst grade over every cell and every rule."""
        grades = [self.cell_level()] + [_RULE_GRADE[r["status"]] for r in self.rules.values()]
        return max(grades, key=ROLLUP_ORDER.index)

    def to_dict(self) -> dict:
        return {"rollup": self.rollup(), "cell_level": self.cell_level(),
                "all_cells_measured": self.all_cells_measured,
                "confident_headline_allowed": self.confident_headline_allowed,
                "cells": dict(sorted(self.cells.items())),
                "rules": dict(sorted(self.rules.items())),
                "flags": sorted(self.flags)}
