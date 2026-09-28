"""Regenerate prototype/assets/widget_effects.js from the widget skill rows.

`wos_sim.loader.load_skill_book()` is the single source of truth for every
hero's Widget-source effect rows (their exclusive-weapon expedition skill).
This script projects those rows into the small JSON blob the front-end reads
directly (`window.HERO_WIDGET_EFFECTS`), in the exact format the file already
uses: heroes sorted alphabetically, one array per hero of
{context, side, receiver, attribute, amount} objects in their natural
(book) row order, amounts as signed fractions.

Run after any change to the workbook/`_SUPPLEMENTAL_SKILL_ROWS` widget rows:

    py scripts/build_widget_effects.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:          # allow `py scripts/build_widget_effects.py`
    sys.path.insert(0, str(ROOT))      # regardless of cwd (mirrors shell/app/main.py)

from wos_sim.loader import load_skill_book  # noqa: E402
from wos_sim.models import SkillSource  # noqa: E402

FRONTEND_JS = ROOT / "prototype" / "assets" / "widget_effects.js"

HEADER = ("// Generated from wos_sim.loader.load_skill_book() widget rows; "
          "amounts are fractions.\n")


def build_widget_effects() -> dict:
    """{hero: [{context, side, receiver, attribute, amount}, ...]}, hero keys sorted."""
    book = load_skill_book()
    widget_rows = book.query(source=SkillSource.WIDGET)
    heroes = sorted({row.hero for row in widget_rows})
    out: dict[str, list[dict]] = {}
    for hero in heroes:
        out[hero] = [
            {
                "context": row.context.value,
                "side": row.side.value,
                "receiver": row.receiver.value,
                "attribute": row.attribute.value,
                "amount": row.amount,
            }
            for row in widget_rows if row.hero == hero
        ]
    return out


def main() -> int:
    data = build_widget_effects()
    js = HEADER + "window.HERO_WIDGET_EFFECTS = " + json.dumps(data, indent=2) + ";\n"
    FRONTEND_JS.write_text(js, encoding="utf-8")
    print(f"wrote {FRONTEND_JS} ({len(data)} heroes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
