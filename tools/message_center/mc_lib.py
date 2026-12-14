#!/usr/bin/env python3
"""Gemeinsamer Baustein fuer Message Center: Eintrag pruefen, Bedeutung berechnen, Collection-Dateien schreiben.

Wird vom Importskript (import_mc.py) und von der GitHub Action (publish_payload.py) genutzt, damit beide
exakt dieselben Dateien erzeugen. Schnittstelle: CONTRACT.md in diesem Ordner (verbindlich).

Bedeutungsregel (CONTRACT.md, Abschnitt Bedeutung), wird im Code berechnet, nie vom Modell:
  hoch    action_required_by gesetzt und heute oder in der Zukunft, oder Tag Retirement oder Breaking change,
          oder category preventOrFixIssue
  mittel  category planForChange (ohne Frist) oder Tag Admin impact
  niedrig sonst (stayInformed)
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
COLLECTION = REPO / "_message_center"

SOURCES = ("message-center", "learn")
IMPORTANCE = ("hoch", "mittel", "niedrig")
SCHEMA_VERSION = 1
MAX_ITEMS_PER_DISPATCH = 10
MAX_LONG = 600  # Zeichen fuer what/how

LANG_FIELDS = ("title", "who", "what", "how", "importance_reason")
REQUIRED = ["id", "source", "source_url", "title_original", "products", "start_date", "last_modified",
            "action_required_by", "importance", "review"]
REQUIRED += [f"{f}_{l}" for f in LANG_FIELDS for l in ("de", "en")]

ID_RE = re.compile(r"^(MC\d{4,9}|LEARN-[a-z0-9][a-z0-9-]{0,90})$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ISO_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$")
BAD_DASH = re.compile("[–—]")  # Gedankenstriche
BAD_SZ = "ß"


# ------------------------------------------------------------------ Regeln

def compute_importance(category, tags, action_required_by, today=None):
    """Bedeutung nach CONTRACT.md. action_required_by: YYYY-MM-DD oder None."""
    today = today or dt.date.today().isoformat()
    tagset = {t.strip().lower() for t in (tags or [])}
    if action_required_by and action_required_by >= today:
        return "hoch", "Frist in der Zukunft"
    if tagset & {"retirement", "breaking change"}:
        return "hoch", "Tag Retirement oder Breaking change"
    if category == "preventOrFixIssue":
        return "hoch", "Kategorie preventOrFixIssue"
    if category == "planForChange":
        return "mittel", "Kategorie planForChange"
    if "admin impact" in tagset:
        return "mittel", "Tag Admin impact"
    return "niedrig", "Kategorie stayInformed oder ohne Handlungsbezug"


GROUP_RULES = [  # (Gruppe, Suchbegriffe in Diensten und Originaltitel, kleingeschrieben)
    ("power-apps", ("power apps",)),
    ("power-automate", ("power automate",)),
    ("copilot-studio", ("copilot studio", "copilot (power platform)")),
    ("power-pages", ("power pages",)),
    ("dataverse", ("dataverse",)),
    ("power-bi", ("power bi",)),
    ("dynamics-365", ("dynamics 365",)),
    ("power-platform", ("power platform",)),
]


def product_groups(products, title_original=""):
    """Abgeleitete Filtergruppen (nur fuer die Seite, nicht Teil des Contracts)."""
    hay = " | ".join(list(products or []) + [title_original or ""]).lower()
    groups = [g for g, keys in GROUP_RULES if any(k in hay for k in keys)]
    return groups or ["other"]


# ------------------------------------------------------------------ Pruefung

def validate_item(it):
    """Liste von Fehlern (leer = gueltig). Prueft Contract-Felder, Formate, Zeichenregeln."""
    err = []
    if not isinstance(it, dict):
        return ["Eintrag ist kein Objekt"]
    for k in REQUIRED:
        if k not in it:
            err.append(f"Feld fehlt: {k}")
    if err:
        return err
    if not ID_RE.match(str(it["id"])):
        err.append("id ungueltig")
    if it["source"] not in SOURCES:
        err.append("source ungueltig")
    if not str(it["source_url"]).startswith("https://"):
        err.append("source_url muss https sein")
    if not isinstance(it["products"], list) or not it["products"]:
        err.append("products leer")
    if not DATE_RE.match(str(it["start_date"])):
        err.append("start_date Format")
    if not ISO_RE.match(str(it["last_modified"])):
        err.append("last_modified Format")
    a = it["action_required_by"]
    if a is not None and not DATE_RE.match(str(a)):
        err.append("action_required_by Format")
    if it["importance"] not in IMPORTANCE:
        err.append("importance ungueltig")
    rv = it["review"]
    if not (isinstance(rv, dict) and rv.get("passed") is True and rv.get("model")):
        err.append("review.passed ist nicht true")
    for f in LANG_FIELDS:
        for l in ("de", "en"):
            v = it.get(f"{f}_{l}")
            if not isinstance(v, str) or not v.strip():
                err.append(f"{f}_{l} leer")
                continue
            if BAD_DASH.search(v):
                err.append(f"{f}_{l} enthaelt Gedankenstrich")
            if BAD_SZ in v:
                err.append(f"{f}_{l} enthaelt Eszett")
            if f in ("what", "how") and len(v) > MAX_LONG:
                err.append(f"{f}_{l} laenger als {MAX_LONG}")
    return err


# ------------------------------------------------------------------ Rendering

def slug_of(msg_id):
    return str(msg_id).lower()


def _q(v):
    return json.dumps(v, ensure_ascii=False)


def render_file(it, lang):
    other = "en" if lang == "de" else "de"
    slug = slug_of(it["id"])
    base = "/de/message-center/" if lang == "de" else "/message-center/"
    other_base = "/message-center/" if lang == "de" else "/de/message-center/"
    what = it[f"what_{lang}"].strip()
    desc = what if len(what) <= 200 else what[:197].rsplit(" ", 1)[0] + "..."
    fm = [
        ("layout", "message-center-entry"),
        ("lang", lang),
        ("title", it[f"title_{lang}"].strip()),
        ("description", desc),
        ("permalink", f"{base}{slug}/"),
        ("translation_url", f"{other_base}{slug}/"),
        ("msg_id", it["id"]),
        ("source", it["source"]),
        ("source_url", it["source_url"]),
        ("title_original", it["title_original"]),
        ("products", it["products"]),
        ("product_groups", product_groups(it["products"], it["title_original"])),
        ("category", it.get("category")),
        ("tags", it.get("tags") or []),
        ("start_date", it["start_date"]),
        ("last_modified", it["last_modified"]),
        ("action_required_by", it["action_required_by"]),
        ("importance", it["importance"]),
        ("importance_reason", it[f"importance_reason_{lang}"].strip()),
        ("who", it[f"who_{lang}"].strip()),
        ("what", what),
        ("how", it[f"how_{lang}"].strip()),
        ("review_model", it["review"]["model"]),
        ("sitemap", True),
    ]
    out = ["---"]
    for k, v in fm:
        if v is None:
            continue
        out.append(f"{k}: {_q(v)}")
    out.append("---")
    out.append("")
    return "\n".join(out)


def _existing_last_modified(path):
    if not path.is_file():
        return None
    m = re.search(r'^last_modified: "([^"]+)"', path.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else None


def write_item(it, root=None):
    """Upsert eines Eintrags (DE und EN). Rueckgabe: 'created', 'updated' oder 'unchanged'."""
    root = Path(root) if root else COLLECTION
    root.mkdir(parents=True, exist_ok=True)
    slug = slug_of(it["id"])
    status = "unchanged"
    for lang in ("de", "en"):
        path = root / f"{slug}-{lang}.md"
        old = _existing_last_modified(path)
        if old is not None and old >= it["last_modified"]:
            continue
        text = render_file(it, lang)
        status = "updated" if old is not None else ("created" if status == "unchanged" else status)
        path.write_text(text, encoding="utf-8", newline="\n")
    return status


def log(*a):
    print(*a, file=sys.stderr)
