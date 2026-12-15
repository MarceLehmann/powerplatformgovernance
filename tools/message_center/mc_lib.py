#!/usr/bin/env python3
"""Gemeinsamer Baustein fuer Message Center: Eintrag pruefen, Bedeutung berechnen, Collection-Dateien schreiben.

Wird vom Importskript (import_mc.py) und von der GitHub Action (publish_payload.py) genutzt, damit beide
exakt dieselben Dateien erzeugen. Schnittstelle: CONTRACT.md in diesem Ordner (verbindlich).

Bedeutungsregel (CONTRACT.md Fassung 2, Abschnitt Bedeutung), wird im Code berechnet, nie vom Modell:
  hoch    action_required_by heute oder in der Zukunft; ohne Frist: Tag Retirement oder Breaking change oder preventOrFixIssue,
          ausser die Quelle sagt ausdruecklich, dass nichts zu tun ist (no_action_needed, dann mittel; Fassung 2.3)
  mittel  category planForChange oder Tag Admin impact (ohne abgelaufene Frist)
  niedrig sonst (stayInformed) und jede abgelaufene Frist (Anzeige «Frist abgelaufen»)
  Bei jedem Lauf neu berechnet (refresh_derived in import_mc.py), ohne Modellaufruf.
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

def is_expired(action_required_by, today=None):
    today = today or dt.date.today().isoformat()
    return bool(action_required_by) and action_required_by < today


NO_ACTION_RE = re.compile(
    r"\bno (?:further )?action (?:is |will be |would be )?(?:required|needed|necessary)\b(?!\s+(?:for|to|on|from|by)\b)"
    r"|\bnothing (?:that )?you (?:need|have|must) to do\b|\bthere is nothing (?:for you )?to do\b|\bno action (?:is )?(?:from|by) you\b", re.I)


def detect_no_action(text):
    """True, wenn die Quelle ausdruecklich sagt, dass nichts zu tun ist (CONTRACT.md Fassung 2.3)."""
    return bool(NO_ACTION_RE.search(text or ""))


def compute_importance(category, tags, action_required_by, today=None, no_action=False):
    """Bedeutung nach CONTRACT.md Fassung 2. Stichtag ist der Tag des Laufs. action_required_by: YYYY-MM-DD oder None."""
    today = today or dt.date.today().isoformat()
    tagset = {t.strip().lower() for t in (tags or [])}
    if action_required_by:
        if action_required_by >= today:
            return "hoch", "Frist in der Zukunft"
        return "niedrig", "Frist abgelaufen"
    if tagset & {"retirement", "breaking change"}:
        return ("mittel", "Retirement ohne Frist, Quelle: nichts zu tun") if no_action else ("hoch", "Tag Retirement oder Breaking change ohne Frist")
    if category == "preventOrFixIssue":
        return ("mittel", "preventOrFixIssue ohne Frist, Quelle: nichts zu tun") if no_action else ("hoch", "Kategorie preventOrFixIssue ohne Frist")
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
    for bf in ("start_date_approx", "no_action_needed"):
        if bf in it and not isinstance(it[bf], bool):
            err.append("%s muss bool sein" % bf)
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


_DESC_MAX = 200
_MONTHS = (
    "januar|februar|märz|maerz|april|mai|juni|juli|august|september|oktober|november|dezember|"
    "january|february|march|may|june|july|october|december"
)
# Wörter, Zahlen und Datumsteile, nach denen eine Kürzung nicht enden darf
_DANGLING = re.compile(
    r"^(?:\d[\d.,:'/-]*|" + _MONTHS + r"|der|die|das|dem|den|des|ein|eine|einen|am|im|um|vom|zum|zur|ab|bis|seit|nach|vor|"
    r"und|oder|von|mit|für|auf|in|an|bei|the|a|an|of|on|by|in|at|to|from|until|since|and|or|for|with|than|"
    r"bis zu|up|utc|uhr)$",
    re.IGNORECASE,
)


def make_description(text, limit=_DESC_MAX):
    """Kurzfassung für <meta description>: bevorzugt am Satzende, sonst an einer Wortgrenze,
    nie nach einer Ziffer, mitten in einem Datum oder nach einem hängenden Füllwort."""
    text = text.strip()
    if len(text) <= limit:
        return text
    head = text[: limit - 3]
    # 1. letztes echtes Satzende (kein Punkt hinter einer Ziffer, z. B. «1. Februar»)
    ends = [m.end() for m in re.finditer(r"(?<![\d])[.!?](?=\s)", head + " ")]
    if ends and ends[-1] >= 60:
        return head[: ends[-1]].strip()
    # 2. Wortgrenze, danach hängende Zahlen, Monate und Füllwörter entfernen
    words = head.rsplit(" ", 1)[0].split(" ")
    while len(words) > 1 and _DANGLING.match(words[-1].rstrip(".,;:–-")):
        words.pop()
    return " ".join(words).rstrip(" ,;:–-") + "..."


def render_file(it, lang):
    other = "en" if lang == "de" else "de"
    slug = slug_of(it["id"])
    base = "/de/message-center/" if lang == "de" else "/message-center/"
    other_base = "/message-center/" if lang == "de" else "/de/message-center/"
    what = it[f"what_{lang}"].strip()
    desc = make_description(what)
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
        ("start_date_approx", True if it.get("start_date_approx") else None),
        ("no_action_needed", True if it.get("no_action_needed") else None),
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


def set_fm(text, key, value):
    """Setzt oder entfernt (value None) ein Front-Matter-Feld im Dateitext."""
    pat = re.compile(r"^%s: .*\n" % re.escape(key), re.M)
    line = "" if value is None else "%s: %s\n" % (key, _q(value))
    if pat.search(text):
        return pat.sub(lambda m: line, text, count=1)
    if not line:
        return text
    idx = text.index("\n---", 4)
    return text[:idx + 1] + line + text[idx + 1:]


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
