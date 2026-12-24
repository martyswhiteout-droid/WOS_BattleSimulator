"""Load the data models from "WoS battle simulator.xlsx".

Sources:
  * "Hero Stats" tab   -> HeroRoster (long format: Name, Troop Type, Attribute, Value)
  * "Hero Profile" tab -> HeroProfile per hero, with the avatar image extracted from
    the workbook (pictures are anchored one per hero row in the Photo column)
  * "Troop Stats" tab  -> TroopStats per tier block (pivot blocks labelled e.g.
    "FC9 T11" / "FC10 T11", troop types across columns, attributes down rows)
"""

from __future__ import annotations

import hashlib
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import replace
from pathlib import Path

import openpyxl

from .models import (
    AffectingSide,
    CombatContext,
    DamageCategory,
    EffectReceiver,
    HeroProfile,
    HeroRoster,
    HeroStats,
    PlayerStats,
    SkillAttribute,
    SkillBook,
    SkillCategory,
    SkillEffect,
    SkillMechanic,
    SkillSource,
    StatType,
    TriggerUnit,
    TroopSkillEntry,
    TroopStats,
    TroopType,
)

WORKBOOK_PATH = Path(__file__).resolve().parent.parent / "WoS battle simulator.xlsx"
AVATAR_DIR = Path(__file__).resolve().parent / "data" / "avatars"
HERO_GENERATIONS_PATH = Path(__file__).resolve().parent / "data" / "hero_generations.json"
SKILL_DISPLAY_PATH = Path(__file__).resolve().parent / "data" / "skill_display" / "hero_skills.json"
PROTOTYPE_AVATAR_DIR = Path(__file__).resolve().parent.parent / "prototype" / "avatars"
DEFAULT_TIER = "FC10 T11"
SCRAPED_HERO_STAT = 19.6156

_XML_NS = {
    "main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
    "xdr": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
}


def load_hero_roster(path: Path = WORKBOOK_PATH) -> HeroRoster:
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    ws = wb["Hero Stats"]
    grouped: dict[str, dict] = {}
    for name, troop, attr, value in ws.iter_rows(min_row=2, max_col=4, values_only=True):
        if name is None:
            continue
        entry = grouped.setdefault(name, {"troop_type": TroopType(troop), "values": {}})
        if entry["troop_type"] != TroopType(troop):
            raise ValueError(f"{name}: inconsistent troop type in Hero Stats tab")
        entry["values"][StatType(attr)] = float(value)
    wb.close()

    roster = HeroRoster()
    for name, entry in grouped.items():
        missing = [s for s in StatType if s not in entry["values"]]
        if missing:
            raise ValueError(f"{name}: missing attributes {missing} in Hero Stats tab")
        roster.add(HeroStats(name=name, troop_type=entry["troop_type"],
                             values=entry["values"]))
    for name, (troop_type, _generation, values) in _SUPPLEMENTAL_HEROES.items():
        if name not in roster:
            roster.add(HeroStats(name=name, troop_type=troop_type,
                                 values=dict(values)))
    for name, meta in _catalog_heroes().items():
        if name not in roster:
            roster.add(HeroStats(
                name=name,
                troop_type=TroopType(meta["troop"]),
                values={stat: SCRAPED_HERO_STAT for stat in StatType},
            ))
    return roster


def load_troop_stats_tiers(path: Path = WORKBOOK_PATH) -> dict[str, TroopStats]:
    """Find every tier block on the "Troop Stats" tab and return them keyed by tier.

    A block starts at a row whose B/C/D cells are the three troop type headers;
    the A cell of that row is the tier label and the next four rows are attributes.
    """
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    ws = wb["Troop Stats"]
    grid = list(ws.iter_rows(min_row=1, max_row=50, max_col=4, values_only=True))
    wb.close()

    troop_headers = tuple(t.value for t in TroopType)
    tiers: dict[str, TroopStats] = {}
    for i, row in enumerate(grid):
        if tuple(row[1:4]) != troop_headers or row[0] is None:
            continue
        tier = str(row[0])
        table = TroopStats(tier)
        for attr_row in grid[i + 1:i + 1 + len(StatType)]:
            stat = StatType(attr_row[0])
            for col, troop in enumerate(TroopType, start=1):
                table.set(troop, stat, float(attr_row[col]))
        tiers[tier] = table
    return tiers


def load_troop_stats(path: Path = WORKBOOK_PATH, tier: str = DEFAULT_TIER) -> TroopStats:
    tiers = load_troop_stats_tiers(path)
    if tier not in tiers:
        raise KeyError(f"Tier {tier!r} not found; available: {list(tiers)}")
    return tiers[tier]


def load_troop_skill_table(path: Path = WORKBOOK_PATH) -> list[TroopSkillEntry]:
    """Load the skills table on the "Troop Stats" tab (below the tier blocks).

    The table starts at the header row "Troop Type | Skill Name | Attribute |
    Against | Value" and holds Martin's expected-value capture of the innate
    troop skills.
    """
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    ws = wb["Troop Stats"]
    rows = list(ws.iter_rows(min_row=1, max_row=200, max_col=5, values_only=True))
    wb.close()
    entries: list[TroopSkillEntry] = []
    in_table = False
    for row in rows:
        if row[0] == "Troop Type":
            in_table = True
            continue
        if not in_table:
            continue
        if row[0] is None and row[1] is None:
            if entries:
                break
            continue
        entries.append(TroopSkillEntry(
            troop_type=TroopType(row[0]),
            skill_name=str(row[1]).strip(),
            attribute=None if row[2] is None else str(row[2]).strip(),
            against=None if row[3] is None else str(row[3]).strip(),
            value=float(row[4]),
        ))
    return entries


def _sheet_picture_anchors(z: zipfile.ZipFile, sheet_name: str) -> dict[int, str]:
    """Map 1-based sheet row -> zip path of the picture anchored on that row.

    openpyxl does not expose these pictures, so walk the OOXML relationships:
    workbook -> worksheet -> drawing -> media. Pictures on the "Hero Profile"
    tab are oneCellAnchor'd in the Photo column, one per hero row.
    """
    wbx = ET.fromstring(z.read("xl/workbook.xml"))
    wbrels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rid2target = {r.get("Id"): r.get("Target")
                  for r in wbrels.findall("rel:Relationship", _XML_NS)}
    sheet_path = None
    for sh in wbx.findall("main:sheets/main:sheet", _XML_NS):
        if sh.get("name") == sheet_name:
            target = rid2target[sh.get(f"{{{_XML_NS['r']}}}id")].lstrip("/")
            sheet_path = target if target.startswith("xl/") else "xl/" + target
    if sheet_path is None:
        raise KeyError(f"Sheet {sheet_name!r} not found in workbook")

    sheet_rels = ET.fromstring(
        z.read(sheet_path.replace("worksheets/", "worksheets/_rels/") + ".rels"))
    drawing_path = None
    for r in sheet_rels.findall("rel:Relationship", _XML_NS):
        if r.get("Type").endswith("/drawing"):
            target = r.get("Target")
            if target.startswith("/"):
                drawing_path = target.lstrip("/")
            else:
                drawing_path = "xl/" + target.replace("../", "")
            drawing_path = drawing_path.replace("//", "/")
    if drawing_path is None:
        return {}

    drawing_num = re.search(r"drawing(\d+)", drawing_path).group(1)
    drawing_rels = ET.fromstring(z.read(f"xl/drawings/_rels/drawing{drawing_num}.xml.rels"))
    embed2media = {}
    for r in drawing_rels.findall("rel:Relationship", _XML_NS):
        target = r.get("Target")
        if target.startswith("/"):
            media = target.lstrip("/")
        else:
            media = target.replace("../", "xl/")
        embed2media[r.get("Id")] = media.replace("//", "/")

    anchors: dict[int, str] = {}
    drawing = ET.fromstring(z.read(drawing_path))
    for kind in ("oneCellAnchor", "twoCellAnchor"):
        for anchor in drawing.findall(f"xdr:{kind}", _XML_NS):
            blip = anchor.find(".//a:blip", _XML_NS)
            if blip is None:
                continue
            media = embed2media.get(blip.get(f"{{{_XML_NS['r']}}}embed"))
            row0 = int(anchor.find("xdr:from/xdr:row", _XML_NS).text)
            if media:
                anchors[row0 + 1] = media
    return anchors


def _normalize_generation(value) -> str:
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def _catalog_heroes() -> dict:
    if not HERO_GENERATIONS_PATH.exists():
        return {}
    return json.loads(HERO_GENERATIONS_PATH.read_text(encoding="utf-8"))


def load_hero_profiles(path: Path = WORKBOOK_PATH,
                       avatar_dir: Path = AVATAR_DIR) -> dict[str, HeroProfile]:
    """Load the "Hero Profile" tab and extract each hero's avatar image.

    Avatars are written to avatar_dir as <hero name>.<ext> with a manifest.json
    recording the source media file and content hash per hero.
    """
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    ws = wb["Hero Profile"]
    rows: dict[int, tuple] = {}
    for idx, (_, name, troop, notes, gen) in enumerate(
            ws.iter_rows(min_row=2, max_col=5, values_only=True), start=2):
        if name is None:
            continue
        rows[idx] = (str(name), TroopType(troop), notes, _normalize_generation(gen))
    wb.close()

    avatar_dir.mkdir(parents=True, exist_ok=True)
    profiles: dict[str, HeroProfile] = {}
    manifest: list[dict] = []
    with zipfile.ZipFile(path) as z:
        anchors = _sheet_picture_anchors(z, "Hero Profile")
        for row, (name, troop, notes, gen) in rows.items():
            media = anchors.get(row)
            avatar_path = None
            if media:
                data = z.read(media)
                avatar_path = avatar_dir / f"{name}{Path(media).suffix.lower()}"
                avatar_path.write_bytes(data)
                manifest.append({
                    "hero": name,
                    "troop_type": str(troop),
                    "generation": gen,
                    "file": avatar_path.name,
                    "source_media": media,
                    "sha1": hashlib.sha1(data).hexdigest(),
                    "bytes": len(data),
                })
            profiles[name] = HeroProfile(name=name, troop_type=troop,
                                         generation=gen, notes=notes,
                                         avatar_path=avatar_path)
    for name, meta in _catalog_heroes().items():
        if name in profiles:
            continue
        avatar_path = None
        if SKILL_DISPLAY_PATH.exists():
            display = json.loads(SKILL_DISPLAY_PATH.read_text(encoding="utf-8"))
            avatar = ((display.get("heroes") or {}).get(name) or {}).get("avatar")
            if avatar:
                candidate = Path(__file__).resolve().parent.parent / "prototype" / avatar
                if candidate.exists():
                    avatar_path = candidate
                    data = candidate.read_bytes()
                    manifest.append({
                        "hero": name,
                        "troop_type": meta["troop"],
                        "generation": str(meta["generation"]),
                        "file": candidate.name,
                        "source_media": str(candidate),
                        "sha1": hashlib.sha1(data).hexdigest(),
                        "bytes": len(data),
                    })
        profiles[name] = HeroProfile(name=name, troop_type=TroopType(meta["troop"]),
                                     generation=str(meta["generation"]),
                                     notes="Scraped from whiteoutsurvival.wiki",
                                     avatar_path=avatar_path)
    for name, (troop, gen, _values) in _SUPPLEMENTAL_HEROES.items():
        profiles.setdefault(
            name,
            HeroProfile(name=name, troop_type=troop, generation=gen,
                        notes=f"Supplemental Gen-{gen} profile from official wiki.",
                        avatar_path=None),
        )
    (avatar_dir / "manifest.json").write_text(json.dumps(manifest, indent=2))
    return profiles


# Source-data typo fixes applied on load, keyed by (column header, raw value)
_SKILL_SOURCE_FIXES = {"SKill 3": "Skill 3"}
_HERO_NAME_FIXES = {"Jesse": "Jessie"}  # "Hero Profile" tab spells her Jessie
_SUPPLEMENTAL_HEROES = {
    "Hank": (
        TroopType.INFANTRY,
        "15",
        {StatType.ATTACK: 19.6156, StatType.DEFENSE: 19.6156,
         StatType.LETHALITY: 4.9, StatType.HEALTH: 4.9},
    ),
    "Estrella": (
        TroopType.LANCER,
        "15",
        {StatType.ATTACK: 19.6156, StatType.DEFENSE: 19.6156,
         StatType.LETHALITY: 4.9, StatType.HEALTH: 4.9},
    ),
    "Viveca": (
        TroopType.MARKSMAN,
        "15",
        {StatType.ATTACK: 19.6156, StatType.DEFENSE: 19.6156,
         StatType.LETHALITY: 4.9, StatType.HEALTH: 4.9},
    ),
    "Seigel": (
        TroopType.INFANTRY,
        "16",
        {StatType.ATTACK: 21.317, StatType.DEFENSE: 21.317,
         StatType.LETHALITY: 5.325, StatType.HEALTH: 5.325},
    ),
    "Ursar": (
        TroopType.LANCER,
        "16",
        {StatType.ATTACK: 21.317, StatType.DEFENSE: 21.317,
         StatType.LETHALITY: 5.325, StatType.HEALTH: 5.325},
    ),
    "Aisling": (
        TroopType.MARKSMAN,
        "16",
        {StatType.ATTACK: 21.317, StatType.DEFENSE: 21.317,
         StatType.LETHALITY: 5.325, StatType.HEALTH: 5.325},
    ),
    "Aiden": (
        TroopType.INFANTRY,
        "17",
        {StatType.ATTACK: 23.0184, StatType.DEFENSE: 23.0184,
         StatType.LETHALITY: 5.75, StatType.HEALTH: 5.75},
    ),
    "Bertha": (
        TroopType.LANCER,
        "17",
        {StatType.ATTACK: 23.0184, StatType.DEFENSE: 23.0184,
         StatType.LETHALITY: 5.75, StatType.HEALTH: 5.75},
    ),
    "Eleanor": (
        TroopType.MARKSMAN,
        "17",
        {StatType.ATTACK: 23.0184, StatType.DEFENSE: 23.0184,
         StatType.LETHALITY: 5.75, StatType.HEALTH: 5.75},
    ),
}
_SUPPLEMENTAL_SKILL_ROWS = [
    *[
        ("Hank", "Skill 1", "All", "Friend", troop, "Lethality", None, 0.25,
         "Stats-based", None, None, None, None, None, None, "Both", None, "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    *[
        ("Hank", "Skill 2", "All", "Friend", troop, "Damage Dealt", None, 0.25,
         "Turn-based", 1.0, 0.25, 5.0, "Strikes", None, None, "Both", None,
         "Damage Dealt")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    *[
        ("Hank", "Skill 2", "All", "Friend", troop, "Damage Taken", None, -0.25,
         "Turn-based", 1.0, -0.25, 5.0, "Strikes", None, None, "Both", None,
         "Damage Taken")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    ("Hank", "Skill 3", "All", "Foe", "Infantry", "Damage Taken", None, 0.30,
     "Turn-based", 1.0, 0.30, 4.0, "Turns", 2.0, "Turns", "Both", None,
     "Damage Taken"),
    ("Hank", "Skill 3", "All", "Foe", "Marksman", "Damage Dealt", None, -0.30,
     "Turn-based", 1.0, -0.30, 4.0, "Turns", 2.0, "Turns", "Both", None,
     "Damage Dealt"),
    *[
        ("Hank", "Widget", "Garrison", "Friend", troop, "Health", None, 0.15,
         "Stats-based", None, None, None, None, None, None, "Both", None, "Defensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    *[
        ("Estrella", "Skill 1", "All", "Foe", troop, "Defense", None, -0.25,
         "Stats-based", None, None, None, None, None, None, "Both", None, "Defensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    *[
        ("Estrella", "Skill 2", "All", "Friend", troop, "Attack", None, 0.15,
         "Stats-based", None, None, None, None, None, None, "Both", None, "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    *[
        ("Estrella", "Skill 2", "All", "Friend", troop, "Defense", None, 0.10,
         "Stats-based", None, None, None, None, None, None, "Both", None, "Defensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    ("Estrella", "Skill 3", "All", "Friend", "Infantry", "Damage Taken", None, -0.25,
     "Stats-based", None, None, None, None, None, None, "Both", None, "Damage Taken"),
    ("Estrella", "Skill 3", "All", "Friend", "Lancer", "Damage Dealt", None, 0.25,
     "Stats-based", None, None, None, None, None, None, "Both", None, "Damage Dealt"),
    *[
        ("Estrella", "Widget", "Garrison", "Friend", troop, "Attack", None, 0.15,
         "Stats-based", None, None, None, None, None, None, "Both", None, "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    *[
        ("Viveca", "Skill 1", "All", "Friend", troop, "Attack", None, 0.25,
         "Stats-based", None, None, None, None, None, None, "Both", None, "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    ("Viveca", "Skill 2", "All", "Friend", "Marksman", "Damage Dealt", None, 0.20,
     "Chance-based", 0.20, 1.0, None, None, None, None, "Skills", None, "Damage Dealt"),
    ("Viveca", "Skill 3", "All", "Friend", "Infantry", "Damage Taken", None, -0.10,
     "Stats-based", None, None, None, None, None, None, "Both", None, "Damage Taken"),
    ("Viveca", "Skill 3", "All", "Friend", "Marksman", "Damage Dealt", None, 0.10,
     "Stats-based", None, None, None, None, None, None, "Both", None, "Damage Dealt"),
    *[
        ("Viveca", "Widget", "Rally", "Friend", troop, "Lethality", None, 0.15,
         "Stats-based", None, None, None, None, None, None, "Both", None, "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # Seigel (Gen-16 Infantry) - wiki whiteoutsurvival.wiki/heroes/seigel-6/
    # S1 "Armor of Night": "increasing Health by 25% for all troops."
    *[
        ("Seigel", "Skill 1", "All", "Friend", troop, "Health", None, 0.25,
         "Stats-based", None, None, None, None, None, None, "Both", None,
         "Defensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # S2 "Night's Defense": "His Infantry suffer 20% reduced Attack, but
    # reduces enemy Marksman and Lancer Attack by 35%."
    ("Seigel", "Skill 2", "All", "Friend", "Infantry", "Attack", None, -0.20,
     "Stats-based", None, None, None, None, None, None, "Both", None,
     "Offensive"),
    *[
        ("Seigel", "Skill 2", "All", "Foe", troop, "Attack", None, -0.35,
         "Stats-based", None, None, None, None, None, None, "Both", None,
         "Offensive")
        for troop in ("Lancer", "Marksman")
    ],
    # S3 "Vanguard of Eternity": "Infantry under his command take 25% less
    # damage from normal attacks, 30% less from enemy skills."
    ("Seigel", "Skill 3", "All", "Friend", "Infantry", "Damage Taken", None,
     -0.25, "Stats-based", None, None, None, None, None, None, "Normal",
     None, "Damage Taken"),
    ("Seigel", "Skill 3", "All", "Friend", "Infantry", "Damage Taken", None,
     -0.30, "Stats-based", None, None, None, None, None, None, "Skills",
     None, "Damage Taken"),
    # Widget "Blacklight Halberd" / "Hell's Vow": "increase Defender Troops'
    # Lethality by 15%."
    *[
        ("Seigel", "Widget", "Garrison", "Friend", troop, "Lethality", None,
         0.15, "Stats-based", None, None, None, None, None, None, "Both",
         None, "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # Ursar (Gen-16 Lancer) - wiki whiteoutsurvival.wiki/heroes/ursar/
    # S1 "Forest Spores": "reducing enemy troops' Attack by 25%."
    *[
        ("Ursar", "Skill 1", "All", "Foe", troop, "Attack", None, -0.25,
         "Stats-based", None, None, None, None, None, None, "Both", None,
         "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # S2 "Horn of the Ancients": "increasing Lancer and Marksman Lethality by
    # 30% for 2 turns and reducing enemy troops' Defense by 30% for 1 turn."
    # No cadence stated -> house convention (Vulcanus S3): cadence = longest
    # stated duration = every 2 turns. CORROBORATED by the Lab Rat report
    # FarSeer_1v1_T1InfvT1Inf_Ursarlvl2_..._013710.json: 139 observed S2
    # triggers vs 138 predicted by every-2-turns (docs/GEN16_QA_GATE.md B16).
    *[
        ("Ursar", "Skill 2", "All", "Friend", troop, "Lethality", None, 0.30,
         "Turn-based", 1.0, 0.30, 2.0, "Turns", 2.0, "Turns", "Both", None,
         "Offensive")
        for troop in ("Lancer", "Marksman")
    ],
    *[
        ("Ursar", "Skill 2", "All", "Foe", troop, "Defense", None, -0.15,
         "Turn-based", 1.0, -0.30, 2.0, "Turns", 1.0, "Turns", "Both", None,
         "Defensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # S3 "Poison Tips": "Lancers deal 100% extra damage every 2 attacks and
    # increase damage received by targets by 25% for 1 turn."
    ("Ursar", "Skill 3", "All", "Friend", "Lancer", "Damage Dealt", None,
     0.50, "Turn-based", 1.0, 1.0, 2.0, "Strikes", 1.0, "Turns", "Skills",
     None, "Damage Dealt"),
    ("Ursar", "Skill 3", "All", "Foe", "Target", "Damage Taken", "Target",
     0.125, "Turn-based", 1.0, 0.25, 2.0, "Strikes", 1.0, "Turns", "Both",
     None, "Damage Taken"),
    # Widget "Progenitor Spear" / "Typhoon Drums": "increasing Rally Troops'
    # Attack by 15%."
    *[
        ("Ursar", "Widget", "Rally", "Friend", troop, "Attack", None, 0.15,
         "Stats-based", None, None, None, None, None, None, "Both", None,
         "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # Aisling (Gen-16 Marksman) - wiki whiteoutsurvival.wiki/heroes/aisling/
    # S1 "Songs of the Ancestors": "increasing her troops' damage dealt by 20%."
    *[
        ("Aisling", "Skill 1", "All", "Friend", troop, "Damage Dealt", None,
         0.20, "Stats-based", None, None, None, None, None, None, "Both",
         None, "Damage Dealt")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # S2 "Rock Storm" (wiki spells it "Rock Strom"): "Marksmen deal 150%
    # extra damage every 3 turns while exhausted enemies reduce their damage
    # by 30% for 1 turn."
    # Damage channel "Normal" (re-encoded from "Skills" 2026-10-08): the
    # Lethality / Attack joiner ladder L01-L12 (GAME_RULES s.6v) shows a KILL
    # DASH for S2 in all twelve reports while S3 has a Kills row, so S2's
    # extra damage is not its own skill-damage packet: it is an increase on
    # the Marksmen's normal attack on its turns, credited to that attack
    # (ASSUMED reading of the dash; the lab engine reads the NORMAL channel
    # this way, lab_engine.heroes.is_packet_row). The army engine's duration
    # rule (pvp_turn_engine._row_is_direct_damage: a +damage row lasting one
    # turn is a packet) still makes it a packet there, as it already did for
    # Ligeia S3 (also coded Normal): unchanged, its numbers are identical.
    ("Aisling", "Skill 2", "All", "Friend", "Marksman", "Damage Dealt", None,
     0.50, "Turn-based", 1.0, 1.5, 3.0, "Turns", 1.0, "Turns", "Normal",
     None, "Damage Dealt"),
    *[
        ("Aisling", "Skill 2", "All", "Foe", troop, "Damage Dealt", None,
         -0.10, "Turn-based", 1.0, -0.30, 3.0, "Turns", 1.0, "Turns", "Both",
         None, "Damage Dealt")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # S3 "Forest Fury": "Marksman attacks deal 40% extra damage against all
    # enemy troops every 3 turns."
    ("Aisling", "Skill 3", "All", "Friend", "Marksman", "Damage Dealt", None,
     0.1333, "Turn-based", 1.0, 0.40, 3.0, "Turns", 1.0, "Turns", "Skills",
     None, "Damage Dealt"),
    # Widget "Cord of Destiny" / "Forest Guardian": "increasing Defender
    # Troops' Defense by 15%."
    *[
        ("Aisling", "Widget", "Garrison", "Friend", troop, "Defense", None,
         0.15, "Stats-based", None, None, None, None, None, None, "Both",
         None, "Defensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # ------------------------------------------------------------------
    # Generation 17 (2026-12-09) - wiki whiteoutsurvival.wiki/hero/<name>.
    # The Gen-17 effect texts quoted below are the wiki's words and figures
    # (level ladder kept, the engine takes the level-5 value; apostrophes
    # straight); quotes of older skills may shorten their ladders.
    # Every row follows an existing, engine-exercised encoding, named in
    # its comment. The older skill's words are not always the new text's;
    # four readings are OPEN and their comments say so (PATCH_NOTES
    # 2026-12-09).
    # Sizes are the text's. The army engine multiplies every hero damage
    # PACKET by TURN_PARAMS["K_skill"] (0.15 today: engine-wide, fitted, not
    # measured - pvp_turn_engine.TURN_PARAMS), so Bertha S2's 125% packet
    # lands there as 0.1875 of a Lancer strike, Eleanor S2's as 0.15 and 0.06
    # of a Marksman strike, Eleanor S3's as 0.09; stat rows and the damage-
    # dealt / damage-taken statuses (Bertha S3) are applied in full.
    # ------------------------------------------------------------------
    # Aiden (Gen-17 Infantry) - wiki whiteoutsurvival.wiki/hero/aiden
    # S1 "Starfire Wall": "Infantry under Aiden's command have a 40% chance to
    # activate a protective energy field, increasing troops' Defense by
    # 10% / 20% / 30% / 40% / 50% for 1 turn."
    # The text says "troops'" where Gisela's says "all Troops'"; the catalog
    # stores "troops'" without "all" on all three classes (Elif S2, Wu Ming
    # S3), and Aiden S2's rows do the same.
    # Field-for-field Gisela S2 ("Infantry under Gisela's command have a 40%
    # chance of increasing all Troops' Defense by 10..50% for 1 turn"): one
    # 40% roll per turn, +50% Defense on all three classes for that turn;
    # average 0.40 x 0.50 = 0.20. The army engine keeps rolling while any of
    # the side's troops stand, the Infantry or not, as it does for Gisela S2
    # (pvp_turn_engine._skill_is_alive). The lab register's row 22 has a buff
    # with no packet of its own not tied to its class: MEASURED on a turn-
    # cadenced buff (Gordon S2 fires with no Lancers deployed), and the lab
    # engine reads a chance buff the same way (heroes.tied_classes).
    *[
        ("Aiden", "Skill 1", "All", "Friend", troop, "Defense", None, 0.20,
         "Chance-based", 0.40, 0.50, None, None, None, None, "Both", None,
         "Defensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # S2 "Scarlet Brigade": "Adapted versions of Aiden's arm technology increase
    # troops' Attack by 3% / 6% / 9% / 12% / 15% and Defense by
    # 2% / 4% / 6% / 8% / 10%." Passive stat rows (Estrella S2 pattern).
    *[
        ("Aiden", "Skill 2", "All", "Friend", troop, "Attack", None, 0.15,
         "Stats-based", None, None, None, None, None, None, "Both", None,
         "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    *[
        ("Aiden", "Skill 2", "All", "Friend", troop, "Defense", None, 0.10,
         "Stats-based", None, None, None, None, None, None, "Both", None,
         "Defensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # S3 "Rush": "The fires of battle call out to Aiden through the fog of war.
    # Every 2 turns, Aiden increases all troops' Attack by 10% / 20% / 30% /
    # 40% / 50% for 1 turn."
    # Cadence stated: every 2 turns, first fire on turn 2 (the house rule Ursar
    # S2 follows), +50% Attack for 1 turn on all three classes; average
    # 0.50 x 1 / 2 = 0.25. Hendrik S2's form ("every 4 turns, increasing
    # their Defense by 6..30% for 2 turns": a stat buff for all troops on a
    # TURN cadence), with this text's stat, cadence and duration.
    *[
        ("Aiden", "Skill 3", "All", "Friend", troop, "Attack", None, 0.25,
         "Turn-based", 1.0, 0.50, 2.0, "Turns", 1.0, "Turns", "Both", None,
         "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # Widget "Burning Fist" / "Guardians of Iron": "Guardians of Iron :
    # Aiden's resolve boosts Defender troops' Attack by 15%." Garrison-only
    # (Estrella widget pattern).
    *[
        ("Aiden", "Widget", "Garrison", "Friend", troop, "Attack", None, 0.15,
         "Stats-based", None, None, None, None, None, None, "Both", None,
         "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # Bertha (Gen-17 Lancer) - wiki whiteoutsurvival.wiki/hero/bertha
    # S1 "Dissection": "A surgeon in medicine and enemy vulnerability, Bertha's
    # sense for weakness increases friendly Squad Lethality by 5% / 10% / 15% /
    # 20% / 25%." The squad = all three classes (Hank S1 pattern).
    *[
        ("Bertha", "Skill 1", "All", "Friend", troop, "Lethality", None, 0.25,
         "Stats-based", None, None, None, None, None, None, "Both", None,
         "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # S2 "Vengeance": "Bertha's hatred for humanity's enemies empowers every 2nd
    # Lancer attack, increasing its damage by 25% / 50% / 75% / 100% / 125% and
    # granting Marksmen 6% / 12% / 18% / 24% / 30% Attack for 1 turn."
    # Every 2nd Lancer strike (Ursar S3 pattern): the increase is a skill
    # packet worth 125% of that attack; the same strike grants the Marksmen
    # +30% Attack for 1 turn (Sonya S2's Attack rows: a stat buff on a STRIKE
    # cadence lasting one turn; a guaranteed skill, so the status is side-wide
    # and reaches the Marksmen). Neither fires without Lancers (the strike
    # counter is theirs). Averages 1.25 / 2 = 0.625 and 0.30 x 1 / 2.
    # UNMEASURED and OPEN (PATCH_NOTES 2026-12-09, four readings): read word
    # for word, the text lifts that attack itself at full weight (2.25
    # strikes, not 1.1875), as lab_engine.heroes.NORMAL_CHANNEL_ROWS reads
    # Ligeia S3's and Sonya S2's damage raised every 2 attacks.
    ("Bertha", "Skill 2", "All", "Friend", "Lancer", "Damage Dealt", None,
     0.625, "Turn-based", 1.0, 1.25, 2.0, "Strikes", 1.0, "Turns", "Skills",
     None, "Damage Dealt"),
    ("Bertha", "Skill 2", "All", "Friend", "Marksman", "Attack", None, 0.15,
     "Turn-based", 1.0, 0.30, 2.0, "Strikes", 1.0, "Turns", "Both", None,
     "Offensive"),
    # S3 "Lethal Precision": "Bertha's knowledge of the human body lets her
    # Lancers deal 12% / 24% / 36% / 48% / 60% bonus damage per attack and
    # inflict Weakness for 1 turn. Weakened targets take 5% / 10% / 15% / 20% /
    # 25% increased damage."
    # The game's template of +12..60% per attack with the target taking
    # +5..25% for 1 turn (Ahmose S3, Dominic S2, Rufus S2), coded as the one
    # of its three army-engine rows that works as a damage-dealt increase,
    # Ahmose S3 ("increasing his infantries' damage per attack by 12..60%
    # and the target's damage taken by 5..25% for 1 turn"; Dominic S2's row
    # is never applied, Rufus S2's is an Attack row):
    # * the bonus is a damage-dealt increase on the Lancers on every Lancer
    #   strike's turn, lasting 1 TURN, channel "Both" - not a packet (paired
    #   with the curse and under 100%: _row_is_direct_damage_for_skill). Both
    #   channels because a damage-dealt increase reaches the bursts (MEASURED,
    #   GAME_RULES s.6v verdict of 2026-10-07/08; Dominic S1 M03), so it lifts
    #   S2's every-2nd-attack packet as it lifts the normal attack (x1.60 each,
    #   x2.00 against the weakened front), the way Aisling S2 lifts her S3
    #   burst (MEASURED x1.30 on two instruments: lab_engine.heroes
    #   NORMAL_CHANNEL_ROWS). Dominic S2's own row ("Normal", lasting "1
    #   Attacks") is NOT the model: the army engine never applies a modifier
    #   row whose duration unit is Attacks or Strikes
    #   (pvp_turn_engine._row_active_for_effect), so his +60% is inert there
    #   (pre-existing; lab_engine.heroes.DAMAGE_DEALT_REREAD re-reads it on
    #   both channels; PATCH_NOTES 2026-12-09).
    # * the Weakness is a damage-taken increase on the struck target for 1
    #   turn, applied to the enemy front on the strike's turn as Ursar S3's
    #   is, channel "Both": a target's damage-taken increase multiplies bursts
    #   too (MEASURED on Gwen S1's, G02 / G03, GAME_RULES s.6v).
    # UNMEASURED and OPEN (no Gen-17 report; PATCH_NOTES 2026-12-09, four
    # readings): the sizes are the text's, the form the template's.
    ("Bertha", "Skill 3", "All", "Friend", "Lancer", "Damage Dealt", None,
     0.60, "Turn-based", 1.0, 0.60, 1.0, "Strikes", 1.0, "Turns", "Both",
     None, "Damage Dealt"),
    ("Bertha", "Skill 3", "All", "Foe", "Target", "Damage Taken", "Target",
     0.25, "Turn-based", 1.0, 0.25, 1.0, "Strikes", 1.0, "Turns", "Both",
     None, "Damage Taken"),
    # Widget "Adjudicator" / "Antibodies": "Bertha plans her City defense like
    # an immune system to great effect, increasing Defender Troops' Lethality
    # by 15%." Garrison-only (Seigel widget pattern).
    *[
        ("Bertha", "Widget", "Garrison", "Friend", troop, "Lethality", None,
         0.15, "Stats-based", None, None, None, None, None, None, "Both",
         None, "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # Eleanor (Gen-17 Marksman) - wiki whiteoutsurvival.wiki/hero/eleanor
    # S1 "Theoretical Advantage": "Eleanor's talent for deducing enemy
    # objectives reduces enemy Defense by 5% / 10% / 15% / 20% / 25%."
    # Enemy stat cut on all three classes (Estrella S1 pattern; a stat cut
    # divides, Test E 2026-10-10).
    *[
        ("Eleanor", "Skill 1", "All", "Foe", troop, "Defense", None, -0.25,
         "Stats-based", None, None, None, None, None, None, "Both", None,
         "Defensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
    # S2 "Pierce Caliber": "Eleanor's detective skills are second only to her
    # aim, giving Marksmen a 50% chance of dealing 20% / 40% / 60% / 80% / 100%
    # extra damage to targets with each attack and increasing Marksman damage
    # inflicted by 8% / 16% / 24% / 32% / 40% for 1 turn."
    # Chance proc on the Marksmen's attack (Viveca S2's "Attacks have a 20%
    # chance to deal 20..100% extra damage"): one 50% roll per Marksman
    # attack; on a hit a skill packet worth 100% of the attack, and the +40%
    # Marksman damage of that turn as a second packet worth 40% of the attack
    # on the same roll, because the owner rule of 2026-10-01 (GAME_RULES
    # s.3) makes a per-attack chance of more damage a direct-damage proc
    # (Molly S2's "a 50% chance of increasing damage dealt by + 10..50%"). The
    # same rule has a per-attack skill whose text GIVES a duration last as
    # written (its examples say "for 2 turns"), and this clause gives one
    # turn; this skill's rows cannot hold that. The army engine runs a
    # friendly damage-dealt increase lasting one turn as a packet
    # (pvp_turn_engine._row_is_direct_damage: Hendrik S3's row, with this
    # row's side, class, channel, 0.40 and one-turn duration, runs so on that
    # count alone) unless a damage-taken row stands in the skill, the row's
    # per-trigger value (its stored value when it has none) is under 100%
    # and it is not on the Skills channel (Bertha S3), or the hero is named
    # in _row_is_direct_damage_for_skill (Renee S2 / S3, Lynn S1).
    # At face value a proc turn deals 1 + 1.00 + 0.40 of the attack; the
    # second packet does not lift the first (a status would: 2.00 x 1.40).
    # Which of the two the game does is UNMEASURED (OPEN, PATCH_NOTES
    # 2026-12-09). Averages 0.50 and 0.20.
    ("Eleanor", "Skill 2", "All", "Friend", "Marksman", "Damage Dealt", None,
     0.50, "Chance-based", 0.50, 1.0, None, None, None, None, "Skills", None,
     "Damage Dealt"),
    ("Eleanor", "Skill 2", "All", "Friend", "Marksman", "Damage Dealt", None,
     0.20, "Chance-based", 0.50, 0.40, None, None, 1.0, "Turns", "Both", None,
     "Damage Dealt"),
    # S3 "Trajectoids": "Eleanor's instinct for ballistics allows her to quickly
    # pinpoint enemy Marksmen, allowing her Marksmen to deal 12% / 24% / 36% /
    # 48% / 60% increased damage to enemy Marksmen per 2 attacks."
    # The army engine's standing form for damage "to enemy <class>" on an
    # attack cadence (Wayne S2: "On every other attack, his Marksmen deal ...
    # extra damage to enemy Lancer and ... extra damage to enemy Marksmen";
    # Cara S3 the same "every two attacks"): on every 2nd Marksman strike an
    # extra skill packet goes past the front to the enemy Marksmen
    # (specific_target), worth 60% of the attack; average 0.30. The normal
    # attack still lands on the front. While no enemy Marksmen stand the skill
    # still triggers on its turns and the packet is empty. "Per 2 attacks" is
    # read as the game's "every 2 attacks" (Ursar S3).
    # The label fields are written as the newer rows write them (Ursar S3's
    # packet row: "Turn-based", the average, lasting "1 Turns") where Wayne's
    # and Cara's rows say "Stats-based", the per-trigger value and "1
    # Attacks"; written their way, none of Eleanor's 156 comparison battles
    # changes (PATCH_NOTES 2026-12-09, mutation check).
    # UNMEASURED and OPEN (PATCH_NOTES 2026-12-09, four readings): the
    # repository already holds this form to be probably too small for Cara S3
    # (ENGINE_HANDOFF_winprob_surface_what_varies.md, addendum of 2026-09-10:
    # a redirect of the whole attack at the stated bonus; STAGE8R_DESIGN.md
    # row A10 "unmeasured; keep, flagged"). Eleanor S3 inherits that.
    ("Eleanor", "Skill 3", "All", "Friend", "Marksman", "Damage Dealt",
     "Marksman", 0.30, "Turn-based", 1.0, 0.60, 2.0, "Strikes", 1.0, "Turns",
     "Skills", None, "Damage Dealt"),
    # Widget "The Warden" / "Doom Patrol": "[E]leanor's deft combination of
    # ambush, arms, and analysis increases Rally Squad Lethality by 15%." (the
    # wiki text starts "leanor's"). Rally-only (Viveca widget pattern).
    *[
        ("Eleanor", "Widget", "Rally", "Friend", troop, "Lethality", None,
         0.15, "Stats-based", None, None, None, None, None, None, "Both",
         None, "Offensive")
        for troop in ("Infantry", "Lancer", "Marksman")
    ],
]


def _infer_skill_category(attribute: str) -> str:
    if attribute in ("Attack", "Crit Rate", "Lethality"):
        return "Offensive"
    if attribute in ("Defense", "Health"):
        return "Defensive"
    return attribute


def _signed_per_proc(amount, per_proc):
    if per_proc is None:
        return None
    amount = float(amount)
    per_proc = float(per_proc)
    if amount < 0 < per_proc:
        return -per_proc
    if amount > 0 > per_proc:
        return abs(per_proc)
    return per_proc


def _normalize_skill_effect(effect: SkillEffect) -> SkillEffect:
    """Runtime source fixes for workbook rows whose raw sign/side is stale.

    These are intentionally narrow and source-text driven. The workbook remains
    the primary catalog; this layer prevents known stale rows from inverting a
    debuff/buff while the spreadsheet catches up.
    """
    e = replace(effect, amount_per_proc=_signed_per_proc(
        effect.amount, effect.amount_per_proc))
    key = (e.hero, e.source, e.receiver, e.attribute)

    if e.hero == "Cara" and e.source == SkillSource.SKILL_1:
        e = replace(e, amount=-abs(e.amount), amount_per_proc=None)

    if (e.hero == "Vulcanus" and e.source == SkillSource.SKILL_3
            and e.side == AffectingSide.FOE
            and e.attribute == SkillAttribute.DEFENSE):
        e = replace(e, amount=-abs(e.amount),
                    amount_per_proc=-abs(e.amount_per_proc or e.amount))

    if (e.hero == "Flora" and e.source == SkillSource.SKILL_3
            and e.receiver == EffectReceiver.MARKSMAN
            and e.attribute == SkillAttribute.DAMAGE_DEALT):
        e = replace(e, amount=-abs(e.amount),
                    amount_per_proc=-abs(e.amount_per_proc or e.amount))

    if e.hero == "Jeronimo" and e.source == SkillSource.SKILL_3:
        e = replace(e, side=AffectingSide.FRIEND, amount=0.30,
                    amount_per_proc=0.30)

    if e.hero == "Hector" and e.source == SkillSource.SKILL_1:
        e = replace(e, amount=-abs(e.amount),
                    amount_per_proc=-abs(e.amount_per_proc or e.amount))

    if e.hero == "Hector" and e.source == SkillSource.SKILL_3:
        e = replace(
            e,
            mechanic=SkillMechanic.CHANCE_BASED,
            probability=0.25,
            amount=0.50,
            amount_per_proc=2.0,
            category=SkillCategory.DAMAGE_DEALT,
        )

    if (e.hero == "Nora" and e.source == SkillSource.SKILL_3
            and e.attribute == SkillAttribute.DAMAGE_TAKEN):
        e = replace(e, amount=-abs(e.amount),
                    amount_per_proc=-abs(e.amount_per_proc or e.amount),
                    trigger_unit=TriggerUnit.STRIKES)
    if (e.hero == "Nora" and e.source == SkillSource.SKILL_3
            and e.frequency is not None and e.trigger_unit is None):
        e = replace(e, trigger_unit=TriggerUnit.STRIKES)

    if e.hero == "Philly" and e.source == SkillSource.SKILL_3:
        e = replace(
            e,
            side=AffectingSide.FRIEND,
            attribute=SkillAttribute.DAMAGE_TAKEN,
            amount=-0.20,
            mechanic=SkillMechanic.CHANCE_BASED,
            probability=0.40,
            amount_per_proc=-0.50,
            frequency=None,
            trigger_unit=None,
            duration=None,
            duration_unit=None,
            category=SkillCategory.DAMAGE_TAKEN,
        )

    if e.hero == "Alonso" and e.source == SkillSource.SKILL_1:
        e = replace(
            e,
            side=AffectingSide.FRIEND,
            attribute=SkillAttribute.LETHALITY,
            amount=0.20,
            probability=0.40,
            amount_per_proc=0.50,
            category=SkillCategory.OFFENSIVE,
        )

    if e.hero == "Alonso" and e.source == SkillSource.SKILL_2:
        e = replace(e, amount=-abs(e.amount),
                    amount_per_proc=-abs(e.amount_per_proc or e.amount),
                    duration_unit=TriggerUnit.TURNS,
                    category=SkillCategory.DAMAGE_DEALT)

    if e.hero == "Lynn" and e.source == SkillSource.SKILL_1:
        e = replace(
            e,
            mechanic=SkillMechanic.TURN_BASED,
            frequency=1.0,
            trigger_unit=None,
            duration=1.0,
            duration_unit=TriggerUnit.TURNS,
            category=SkillCategory.DAMAGE_DEALT,
        )

    if e.hero == "Lynn" and e.source == SkillSource.SKILL_3:
        e = replace(e, trigger_unit=TriggerUnit.STRIKES,
                    duration=None, duration_unit=None)

    if (e.hero == "Rufus" and e.source == SkillSource.SKILL_2
            and e.attribute == SkillAttribute.DAMAGE_TAKEN
            and e.side == AffectingSide.FOE):
        e = replace(e, receiver=EffectReceiver.TARGET, specific_target="Target")

    if (e.hero == "Dominic" and e.source == SkillSource.SKILL_2
            and e.attribute == SkillAttribute.DAMAGE_TAKEN
            and e.side == AffectingSide.FOE):
        e = replace(e, receiver=EffectReceiver.TARGET, specific_target="Target")

    if (e.hero == "Mia" and e.source == SkillSource.SKILL_1
            and e.attribute == SkillAttribute.DAMAGE_TAKEN
            and e.side == AffectingSide.FOE):
        if e.receiver == EffectReceiver.INFANTRY:
            e = replace(e, receiver=EffectReceiver.TARGET, specific_target="Target")

    if (e.hero == "Mia" and e.source == SkillSource.SKILL_2
            and e.attribute == SkillAttribute.ATTACK):
        # 2026-10-01 (owner decision, Martin; PATCH_NOTES.md): Mia S2 "Lucky Charm" reads
        # "granting all troops' attack a 50% chance of dealing 10%/20%/30%/40%/50% more
        # damage" - the SAME wording as Molly S2 and Alonso S3, which the workbook stores
        # as Friend Damage Dealt rows (a direct-damage proc). The workbook stores Mia's
        # three rows as Friend Attack STAT rows (category Offensive) instead, which the
        # engine ran as a side-wide Attack buff on ~83% of turns. Real-report evidence:
        # wos_sim/data/pvp_t12_report_005.json `skill_kill_oracle` lists Mia's second skill
        # with 23 triggers and 32,814 direct kills, i.e. a direct-damage proc. Rewritten
        # to Damage Dealt (category Damage Dealt) so the rows are field-for-field
        # identical to Molly S2 (only hero and skill name differ).
        e = replace(e, attribute=SkillAttribute.DAMAGE_DEALT,
                    category=SkillCategory.DAMAGE_DEALT)

    if e.hero == "Reina" and e.source == SkillSource.SKILL_2:
        # 2026-10-01 (owner decision, Martin; PATCH_NOTES.md): Reina S2 "Swift Jive" =
        # "grants all troops a 4%/8%/12%/16%/20% chance of dodging NORMAL attacks". The
        # workbook stores Friend Damage Taken -100% per proc on all three classes with
        # damage category Both, so a dodge also nullified skill-channel damage. The text
        # says normal attacks only -> category Normal.
        e = replace(e, damage_category=DamageCategory.NORMAL)

    if e.hero == "Wayne" and e.source == SkillSource.SKILL_2:
        e = replace(e, trigger_unit=TriggerUnit.STRIKES)

    if e.hero == "Ahmose" and e.source == SkillSource.SKILL_1 and e.frequency == 4.0:
        # MEASURED 2026-09-29 (Norah_Ahmose ladder, Type-1 Gatot-clock battles):
        # "pauses the attack once every four times" = 4 attacks then a pause,
        # the skill fires on the pause -> a 5-turn cycle. 673 turns / 134
        # triggers and 705 / 141 (first fire on turn 5, then every 5). The
        # workbook row says 4. See PATCH_NOTES.md 2026-09-30.
        e = replace(e, frequency=5.0)

    return e


def _should_skip_skill_effect(effect: SkillEffect) -> bool:
    return (
        effect.hero == "Mia"
        and effect.source == SkillSource.SKILL_1
        and effect.attribute == SkillAttribute.DAMAGE_TAKEN
        and effect.side == AffectingSide.FOE
        and effect.receiver != EffectReceiver.TARGET
    )


def _skill_effect_from_values(row) -> SkillEffect:
    (name, source, context, side, receiver, attribute, target, amount,
     mechanic, probability, per_proc, frequency, trigger_unit, duration,
     duration_unit, dmg_category, multiplier, category) = row
    name = _HERO_NAME_FIXES.get(str(name).strip(), str(name).strip())
    source = _SKILL_SOURCE_FIXES.get(str(source).strip(), str(source).strip())
    attribute = str(attribute).strip()
    category = category or _infer_skill_category(attribute)
    return _normalize_skill_effect(SkillEffect(
        hero=name,
        source=SkillSource(source),
        context=CombatContext(context),
        side=AffectingSide(side),
        receiver=EffectReceiver(receiver),
        attribute=SkillAttribute(attribute),
        amount=float(amount),
        mechanic=SkillMechanic(mechanic),
        damage_category=DamageCategory(dmg_category),
        category=SkillCategory(category),
        specific_target=target,
        probability=None if probability is None else float(probability),
        amount_per_proc=None if per_proc is None else float(per_proc),
        frequency=None if frequency is None else float(frequency),
        trigger_unit=None if trigger_unit is None
                     else TriggerUnit(str(trigger_unit).strip()),
        duration=None if duration is None else float(duration),
        duration_unit=None if duration_unit is None
                      else TriggerUnit(str(duration_unit).strip()),
        multiplier=multiplier,
    ))


def _add_display_only_skills(book: SkillBook) -> None:
    if not SKILL_DISPLAY_PATH.exists():
        return
    display = json.loads(SKILL_DISPLAY_PATH.read_text(encoding="utf-8"))
    for hero, record in (display.get("heroes") or {}).items():
        if book.for_hero(hero):
            continue
        troop = TroopType((_catalog_heroes().get(hero) or {}).get("troop", "Infantry"))
        receiver = EffectReceiver(troop.value)
        slots = [SkillSource.SKILL_1, SkillSource.SKILL_2, SkillSource.SKILL_3, SkillSource.WIDGET]
        for source in slots:
            book.add(SkillEffect(
                hero=hero,
                source=source,
                context=CombatContext.ALL,
                side=AffectingSide.FRIEND,
                receiver=receiver,
                attribute=SkillAttribute.ATTACK,
                amount=0.0,
                mechanic=SkillMechanic.STATS_BASED,
                damage_category=DamageCategory.BOTH,
                category=SkillCategory.OFFENSIVE,
                specific_target=None,
            ))


_SKILL_BOOK_CACHE: dict = {}


def _skill_book_rows(path: Path) -> list:
    """Raw "Hero Skills" rows (one atomic effect per row)."""
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    try:
        return list(wb["Hero Skills"].iter_rows(min_row=2, max_col=18, values_only=True))
    finally:
        wb.close()


def load_skill_book(path: Path | str = WORKBOOK_PATH) -> SkillBook:
    """Load the "Hero Skills" tab: one SkillEffect per row.

    Each row is one atomic effect line; a whole skill (e.g. Dominic's "Mystic
    Mechanism") is the group of rows sharing (hero, skill source).

    The fully-built SkillBook is cached per (path, mtime): the workbook is parsed
    AND the catalog rebuilt once, then the SAME instance is reused across every
    sim in a batch (the turn engine calls this once per run — its hot path).
    Reloaded automatically when the workbook changes on disk, so edits are never
    stale. The SkillBook is a read-only catalog; per-run mutable state (skill
    trigger/kill counters) lives in the SkillDefs built downstream, not here, so
    one shared instance is safe.
    """
    path = Path(path)
    key = (str(path), path.stat().st_mtime_ns)
    cached = _SKILL_BOOK_CACHE.get(key)
    if cached is not None:
        return cached
    book = SkillBook()
    for row in _skill_book_rows(path):
        (name, source, context, side, receiver, attribute, target, amount,
         mechanic, probability, per_proc, frequency, trigger_unit, duration,
         duration_unit, dmg_category, multiplier, category) = row
        if name is None:
            continue
        name = _HERO_NAME_FIXES.get(str(name).strip(), str(name).strip())
        source = _SKILL_SOURCE_FIXES.get(str(source).strip(), str(source).strip())
        category = category or _infer_skill_category(str(attribute).strip())
        effect = _normalize_skill_effect(SkillEffect(
            hero=name,
            source=SkillSource(source),
            context=CombatContext(context),
            side=AffectingSide(side),
            receiver=EffectReceiver(receiver),
            attribute=SkillAttribute(attribute),
            amount=float(amount),
            mechanic=SkillMechanic(mechanic),
            damage_category=DamageCategory(dmg_category),
            category=SkillCategory(category),
            specific_target=target,
            probability=None if probability is None else float(probability),
            amount_per_proc=None if per_proc is None else float(per_proc),
            frequency=None if frequency is None else float(frequency),
            trigger_unit=None if trigger_unit is None
                         else TriggerUnit(str(trigger_unit).strip()),
            duration=None if duration is None else float(duration),
            duration_unit=None if duration_unit is None
                          else TriggerUnit(str(duration_unit).strip()),
            multiplier=multiplier,
        ))
        if not _should_skip_skill_effect(effect):
            book.add(effect)
    loaded = set(book.heroes())
    for row in _SUPPLEMENTAL_SKILL_ROWS:
        if row[0] not in loaded:
            effect = _skill_effect_from_values(row)
            if not _should_skip_skill_effect(effect):
                book.add(effect)
    _add_display_only_skills(book)
    _SKILL_BOOK_CACHE.clear()              # keep only the latest workbook version
    _SKILL_BOOK_CACHE[key] = book
    return book


def new_player_stats(player: str) -> PlayerStats:
    """Empty 12-parameter stat table linked to a player ("Me" / "Enemy")."""
    return PlayerStats(player)


class GameData:
    """Everything the simulator needs, loaded in one call."""

    def __init__(self, path: Path = WORKBOOK_PATH, tier: str = DEFAULT_TIER):
        self.heroes = load_hero_roster(path)
        self.hero_profiles = load_hero_profiles(path)
        self.skills = load_skill_book(path)
        self.troop_skill_table = load_troop_skill_table(path)
        self.troop_stats_tiers = load_troop_stats_tiers(path)
        self.troop_stats = self.troop_stats_tiers[tier]
        self.my_stats = new_player_stats("Me")
        self.enemy_stats = new_player_stats("Enemy")
