#!/usr/bin/env python3
"""Message Center Import fuer powerplatformgovernance.com.

Holt (1) die Power-Platform-Meldungen aus dem Microsoft-365-Nachrichtencenter (Graph, beide Tenants) und
(2) die Eintraege der Learn-Seite «Important changes coming» (Rohdatei im Repo MicrosoftDocs/power-platform, CC-BY-4.0),
filtert, schreibt je Eintrag eine eigene Kurzfassung (Foundry, gpt-62-sol), laesst sie von einem zweiten Modell
(gpt-62-astra) gegen die Quelle pruefen und schreibt nur bestandene Eintraege in die Collection _message_center.
Durchgefallene landen in tools/message_center/review_failed.json und werden nicht veroeffentlicht.

Regeln im Code (siehe CONTRACT.md):
- Datumsfelder und Frist kommen woertlich aus Graph (startDateTime, lastModifiedDateTime, actionRequiredByDateTime), nie aus dem Modell.
  Learn: Frist nur, wenn im Abschnitt genau ein Volldatum steht.
- Bedeutung (hoch, mittel, niedrig) rechnet mc_lib.compute_importance, das Modell begruendet sie nur.
- Der Quelltext wird nirgends gespeichert, nur an Foundry gesendet. Secrets nur aus Umgebungsvariablen (Benutzer),
  nie in Dateien, Logs oder Ausgabe.
- Zustandsdatei state.json: je id last_modified und body_hash. Spaetere Laeufe fassen nur Geaendertes neu zusammen.

Aufruf (Python 3.12):
  python -X utf8 tools/message_center/import_mc.py --limit 3          # Probelauf
  python -X utf8 tools/message_center/import_mc.py                    # voller Lauf
  python -X utf8 tools/message_center/import_mc.py --payload-dir <Ordner>   # zusaetzlich Dispatch-Payloads schreiben
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mc_lib  # noqa: E402
from foundry import Deckel, Foundry  # noqa: E402

HERE = Path(__file__).resolve().parent
STATE_FILE = HERE / "state.json"
FAILED_FILE = HERE / "review_failed.json"
RUNS_DIR = HERE / "runs"

SERVICES = {"Power Platform", "Microsoft Copilot (Power Platform)", "Microsoft Dataverse", "Power Apps",
            "Power Apps in Microsoft 365", "Microsoft Power Automate", "Microsoft Power Automate in Microsoft 365",
            "Power BI", "Dynamics 365 Apps"}
TITLE_RE = re.compile(r"Power Apps|Power Automate|Power Platform|Power Pages|Dataverse|Copilot Studio", re.I)
MC_LINK = "https://admin.microsoft.com/AdminPortal/home#/MessageCenter/:/messages/"
LEARN_RAW = "https://raw.githubusercontent.com/MicrosoftDocs/power-platform/main/power-platform/important-changes-coming.md"
LEARN_URL = "https://learn.microsoft.com/en-us/power-platform/important-changes-coming"
LEARN_PATH = "power-platform/important-changes-coming.md"
SUMMARY_MODEL = "gpt-62-sol"
REVIEW_MODEL = "gpt-62-astra"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


def log(*a):
    print(*a, file=sys.stderr, flush=True)


# ------------------------------------------------------------------ Zugangsdaten (nie ausgeben)

def env(name):
    v = os.environ.get(name)
    if v:
        return v
    if os.name == "nt":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                return winreg.QueryValueEx(k, name)[0]
        except OSError:
            return None
    return None


def http_json(url, headers=None, data=None, timeout=120):
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def graph_token(prefix):
    t, c, s = env(prefix + "_TENANT_ID"), env(prefix + "_CLIENT_ID"), env(prefix + "_CLIENT_SECRET")
    if not (t and c and s):
        return None
    d = urllib.parse.urlencode({"client_id": c, "client_secret": s, "grant_type": "client_credentials",
                                "scope": "https://graph.microsoft.com/.default"}).encode()
    return http_json("https://login.microsoftonline.com/%s/oauth2/v2.0/token" % t, data=d)["access_token"]


# ------------------------------------------------------------------ Quelle 1: Message Center

def fetch_mc():
    """Alle Meldungen beider Tenants, Dedup ueber id (neueres lastModifiedDateTime gewinnt)."""
    out, per = {}, {}
    for prefix in ("MC_KMU", "MC_LWS"):
        try:
            tok = graph_token(prefix)
        except Exception as e:  # kein Secret in der Meldung
            log("Token %s fehlgeschlagen: %s" % (prefix, type(e).__name__))
            continue
        if not tok:
            log("Keine Zugangsdaten fuer", prefix)
            continue
        url = "https://graph.microsoft.com/v1.0/admin/serviceAnnouncement/messages"
        h = {"Authorization": "Bearer " + tok, "Prefer": "odata.maxpagesize=100"}
        n = 0
        while url:
            r = http_json(url, h)
            for m in r["value"]:
                n += 1
                old = out.get(m["id"])
                if not old or m["lastModifiedDateTime"] > old["lastModifiedDateTime"]:
                    out[m["id"]] = m
            url = r.get("@odata.nextLink")
        per[prefix] = n
    return out, per


def mc_relevant(m):
    return bool({s.strip() for s in m.get("services", [])} & SERVICES) or bool(TITLE_RE.search(m.get("title", "")))


class _Strip(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, d):
        self.parts.append(d)

    def handle_starttag(self, tag, attrs):
        if tag in ("p", "li", "br", "tr", "h1", "h2", "h3", "h4", "div", "ul", "ol", "table"):
            self.parts.append("\n")


def html_text(s):
    p = _Strip()
    p.feed(s or "")
    t = html.unescape("".join(p.parts)).replace("\xa0", " ")
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", t)).strip()


def mc_item_base(m, today):
    tags = [t for t in (m.get("tags") or [])]
    arb = (m.get("actionRequiredByDateTime") or "")[:10] or None
    imp, rule = mc_lib.compute_importance(m.get("category"), tags, arb, today)
    text = html_text((m.get("body") or {}).get("content", ""))
    return {
        "id": m["id"], "source": "message-center", "source_url": MC_LINK + m["id"],
        "title_original": m["title"].strip(), "products": [s.strip() for s in m["services"]],
        "category": m.get("category"), "tags": tags, "start_date": m["startDateTime"][:10],
        "last_modified": m["lastModifiedDateTime"],
        "action_required_by": arb, "importance": imp, "_rule": rule,
        "_source_text": text, "_severity": m.get("severity"), "_major": m.get("isMajorChange"),
    }


# ------------------------------------------------------------------ Quelle 2: Learn

def learn_anchor(h):
    a = re.sub(r"[^\w\s-]", "", h.lower()).strip()
    return re.sub(r"[\s_]+", "-", a)


def learn_clean(md):
    md = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)
    md = re.sub(r"^>\s*\[!\w+\]\s*$", "", md, flags=re.M)
    md = re.sub(r"[*`]", "", md)
    return re.sub(r"\n{3,}", "\n\n", md).strip()


def learn_dates(text):
    """Volldaten (Month d, yyyy) als ISO-Menge; zusaetzlich Monatsende fuer «Month yyyy»."""
    full = set()
    for m in re.finditer(r"(%s) (\d{1,2}), (\d{4})" % "|".join(MONTHS), text):
        full.add("%04d-%02d-%02d" % (int(m.group(3)), MONTHS.index(m.group(1)) + 1, int(m.group(2))))
    month_only = set()
    for m in re.finditer(r"(%s),? (\d{4})" % "|".join(MONTHS), text):
        y, mo = int(m.group(2)), MONTHS.index(m.group(1)) + 1
        last = (dt.date(y + (mo == 12), mo % 12 + 1, 1) - dt.timedelta(days=1)).isoformat()
        month_only.add(last)
    return full, month_only


def fetch_blame():
    q = ('query { repository(owner:"MicrosoftDocs", name:"power-platform") { object(expression:"main") { ... on Commit '
         '{ blame(path:"%s") { ranges { startingLine endingLine commit { committedDate } } } } } } }' % LEARN_PATH)
    try:
        r = subprocess.run(["gh", "api", "graphql", "-f", "query=" + q], capture_output=True, text=True, timeout=120)
        if r.returncode:
            return None
        rg = json.loads(r.stdout)["data"]["repository"]["object"]["blame"]["ranges"]
        return [(x["startingLine"], x["endingLine"], x["commit"]["committedDate"]) for x in rg]
    except Exception:
        return None


def fetch_learn(today):
    raw = urllib.request.urlopen(LEARN_RAW, timeout=120).read().decode("utf-8")
    lines = raw.split("\n")
    ms_date = None
    mm = re.search(r"^ms\.date:\s*(\d+)/(\d+)/(\d+)", raw, re.M)
    if mm:
        ms_date = "%s-%02d-%02dT00:00:00Z" % (mm.group(3), int(mm.group(1)), int(mm.group(2)))
    blame = fetch_blame()
    secs, cur, fence = [], None, False
    for i, ln in enumerate(lines, 1):
        if ln.startswith("```"):
            fence = not fence
        if not fence and ln.startswith("## ") and not ln.startswith("###"):
            if cur:
                cur["end"] = i - 1
            cur = {"heading": ln[3:].strip(), "start": i, "end": len(lines)}
            secs.append(cur)
    out, seen = [], {}
    for s in secs:
        if s["heading"].lower().startswith("other deprecation"):
            continue
        body_md = "\n".join(lines[s["start"]:s["end"]])
        text = learn_clean(body_md)
        if blame:
            ds = [d for (a, b, d) in blame if not (b < s["start"] or a > s["end"])]
            first, last = (min(ds), max(ds)) if ds else (ms_date, ms_date)
        else:
            first = last = ms_date
        anchor = learn_anchor(s["heading"])
        slug = re.sub(r"-+", "-", re.sub(r"[^a-z0-9-]", "", anchor))[:80].strip("-") or "eintrag"
        if slug in seen:
            seen[slug] += 1
            slug += "-%d" % seen[slug]
        else:
            seen[slug] = 1
        full, month_only = learn_dates(s["heading"] + "\n" + text)
        arb = next(iter(full)) if len(full) == 1 else None
        h = s["heading"]
        tags = ["Retirement"] if re.search(r"retire|retirement|deprecat|end of (support|availability)|removal|sunset", h, re.I) else []
        imp, rule = mc_lib.compute_importance(None, tags, arb, today)
        out.append({
            "id": "LEARN-" + slug, "source": "learn", "source_url": LEARN_URL + "#" + anchor,
            "title_original": h, "products": learn_products(h, text), "category": None, "tags": tags,
            "start_date": (first or today)[:10], "last_modified": (last or ms_date or today + "T00:00:00Z"),
            "action_required_by": arb, "importance": imp, "_rule": rule,
            "_source_text": h + "\n" + text, "_future_signal": any(d >= today for d in (full | month_only)),
            "_start_approx": True,
        })
    return out, bool(blame)


def learn_products(h, text):
    names = [("Power Apps", "Power Apps"), ("Power Automate", "Power Automate"), ("Copilot Studio", "Copilot Studio"),
             ("Power Pages", "Power Pages"), ("Dataverse", "Microsoft Dataverse"), ("Power BI", "Power BI")]
    found = [out for key, out in names if key.lower() in h.lower() or text.lower().count(key.lower()) >= 2]
    return found or ["Power Platform"]


# ------------------------------------------------------------------ Texte (Foundry)

SUMMARY_SYS = """Du schreibst für powerplatformgovernance.com (Marcel Lehmann, Microsoft MVP) Kurzfassungen von Microsoft-Meldungen für Power-Platform-Admins in KMU. Du bekommst eine Meldung (Nachrichtencenter oder Microsoft Learn) und gibst eine eigene Kurzfassung auf Deutsch und Englisch als JSON zurück.

Regeln, alle verbindlich:
- Eigene Worte. Keine Sätze aus der Quelle übernehmen, nie acht oder mehr Wörter in Folge gleich. Keine Satz-für-Satz-Übersetzung.
- Fakten nur aus der Quelle. Nichts ergänzen, nichts vermuten, keine Preise, Versionen oder Termine erfinden. Nenne ein Datum nur, wenn es in der Quelle steht, und dann genau so. Nenne die Frist aus dem Feld action_required_by, wenn sie gesetzt ist.
- Deutsch: Du-Form, Schweizer Rechtschreibung (ss, nie ß). Datumsangaben im Deutschen ausgeschrieben deutsch («1. Januar 2027»), im Englischen englisch («January 1, 2027»). Beträge wie in der Quelle, in Schweizer Schreibweise (2'000). Power-Platform-Fachbegriffe bleiben englisch (Environment, Maker, Connector, Tenant, Copilot Studio). Englisch: einfaches, klares Englisch.
- Keine Gedankenstriche (weder – noch —), keine Emojis, keine Floskeln (zum Beispiel «zusammenfassend», «wichtig zu wissen», «spannend»), kein Fazit, keine Reflex-Dreierreihen, kein Chatbot-Ton. Kurze Sätze, direkt, ohne Verkaufssprache.
- Zielgruppe (who) nur so eng oder weit, wie die Quelle sie nennt. Nenne keine Rolle (zum Beispiel «Admins»), wenn die Quelle nur Organisationen, Nutzer oder Umgebungen nennt. Übernimmt die Quelle eine Einschränkung (Region wie CHE, Produkt, Funktion, Gruppe ausgenommen), nenne sie.
- Aus «kann» oder «darf» wird keine Zusage und aus «bleibt wie bisher» keine neue Aussage. Bleib bei der Reichweite der Quelle.
- Schritte (how) nur, die die Quelle selbst nennt oder die sich direkt daraus ergeben. Steht in der Quelle «no action required» oder «for awareness», schreibe «Keine Aktion nötig.» (englisch «No action required.») und höchstens einen Hinweis aus der Quelle, keine zusätzlichen Prüfschritte.
- Termine aus der Quelle (Beginn, Abschaltung, Durchsetzung) nennst du als das, was sie sind. Als Frist zum Handeln gilt nur das Feld action_required_by.
- Englisch ausdrücklich eigenständig formulieren, mit anderen Wörtern und anderem Satzbau als die Quelle, damit keine Wortfolge von sechs oder mehr Wörtern übereinstimmt. Keine Domains nennen.
- Titel: sachlich, höchstens 90 Zeichen, ohne MC-ID, nicht mit dem Originaltitel identisch.
- who: ein Satz, wer betroffen ist (zum Beispiel Tenant-Admins, Maker, Endnutzer, Entwickler, Lizenzverantwortliche).
- what: 2 bis 3 Sätze, was sich ändert. Höchstens 450 Zeichen.
- how: konkrete Schritte, was die Leserin oder der Leser tun soll. Höchstens 450 Zeichen. Verlangt die Quelle keine Aktion, schreibe das und nenne, was man sinnvoll prüfen kann.
- importance_reason: ein Satz, der die vorgegebene Bedeutung (hoch = handeln vor Frist, mittel = einplanen, niedrig = zur Info) begründet. Widersprich der Stufe nicht.
- Enthält die Quelle tenantspezifische Angaben (Tenant-Name, Domain, Tenant-ID, «Ihr Tenant»), lass sie weg und setze tenant_specific auf true.

Antwort: nur ein JSON-Objekt mit den Schlüsseln title_de, who_de, what_de, how_de, importance_reason_de, title_en, who_en, what_en, how_en, importance_reason_en, tenant_specific (true oder false)."""

REVIEW_SYS = """Du bist unabhängiger Prüfer. Du bekommst eine Quellmeldung (Microsoft Nachrichtencenter oder Microsoft Learn), die bekannten Felder und eine Kurzfassung auf Deutsch und Englisch. Prüfe die Kurzfassung gegen die Quelle.

Prüfpunkte:
1. Fakten: Jede Aussage der Kurzfassung steht in der Quelle. Nichts erfunden, nichts verdreht, keine Zusage, die die Quelle nicht macht.
2. Fristen und Daten: Jedes genannte Datum steht in der Quelle oder in den Feldern. Die Frist (action_required_by) stimmt, falls genannt. Fehlt eine Frist im Feld, darf die Kurzfassung keine als verbindlich darstellen, die nicht in der Quelle steht.
3. Produkte: Die genannten Produkte und Funktionen stimmen mit der Quelle überein.
4. Wer und Was tun: «who» und «how» passen zur Quelle und sind keine erfundenen Schritte.
5. Bedeutung: importance_reason widerspricht der vorgegebenen Stufe nicht.
6. Deutsch und Englisch sagen dasselbe.
7. Keine Gedankenstriche, kein ß, keine Emojis, keine Werbesprache, kein Tenant-Name oder keine Domain.

Streng bei Fakten, Daten und Produkten (passed = false bei einem Fehler). Kleine Stilmängel gehören nur in notes und führen nicht zu passed = false.
Antwort: nur ein JSON-Objekt {"passed": true oder false, "issues": ["konkrete Fehler mit Zitat aus der Kurzfassung und Beleg aus der Quelle"], "notes": "ein kurzer Satz"}. Bei passed = true ist issues leer."""

TEXT_KEYS = [f"{f}_{l}" for f in mc_lib.LANG_FIELDS for l in ("de", "en")]


def parse_json(s):
    s = s.strip()
    s = re.sub(r"^```(?:json)?|```$", "", s, flags=re.M).strip()
    return json.loads(s)


def user_msg(it):
    meta = {k: it.get(k) for k in ("id", "source", "title_original", "products", "category", "tags", "start_date",
                                   "last_modified", "action_required_by")}
    meta["vorgegebene_bedeutung"] = it["importance"]
    meta["regel"] = it["_rule"]
    return "FELDER:\n%s\n\nQUELLTEXT:\n%s" % (json.dumps(meta, ensure_ascii=False, indent=1), it["_source_text"][:12000])


def words(s):
    return re.findall(r"\w+", s.lower())


def local_checks(it, tx):
    """Billige Pruefungen vor dem Modell-Review. Liste von Problemen."""
    probs = []
    src = it["_source_text"] + " " + json.dumps({k: it.get(k) for k in ("start_date", "last_modified", "action_required_by")})
    src_years = set(re.findall(r"\b20\d\d\b", src))
    sw = words(it["_source_text"])
    grams = {" ".join(sw[i:i + 8]) for i in range(len(sw) - 7)}
    for k in TEXT_KEYS:
        v = tx.get(k)
        if not isinstance(v, str) or not v.strip():
            probs.append("%s fehlt" % k)
            continue
        if mc_lib.BAD_DASH.search(v):
            probs.append("%s enthält Gedankenstrich" % k)
        if mc_lib.BAD_SZ in v:
            tx[k] = v = v.replace(mc_lib.BAD_SZ, "ss")
        if k.startswith(("what", "how")) and len(v) > mc_lib.MAX_LONG:
            probs.append("%s länger als %d Zeichen" % (k, mc_lib.MAX_LONG))
        vw = words(v)
        if any(" ".join(vw[i:i + 8]) in grams for i in range(len(vw) - 7)):
            probs.append("%s enthält acht oder mehr Wörter in Folge aus der Quelle" % k)
        bad = set(re.findall(r"\b20\d\d\b", v)) - src_years
        if bad:
            probs.append("%s nennt Jahr(e) %s, die nicht in der Quelle stehen" % (k, ", ".join(sorted(bad))))
    return probs


def summarize_and_review(fo, it):
    """Gibt (item_oder_None, grund). Bis zu zwei Runden (Zusammenfassung, Pruefung, bei Fehler eine Korrektur)."""
    feedback = ""
    last_reason = ""
    for runde in (1, 2):
        user = user_msg(it) + (("\n\nKORREKTUR: Die letzte Fassung wurde beanstandet. Behebe genau diese Punkte, ohne neue Fehler:\n" + feedback) if feedback else "")
        txt, _ = fo.chat(SUMMARY_MODEL, SUMMARY_SYS, user, max_tokens=5000, effort="low")
        try:
            tx = parse_json(txt)
        except ValueError:
            feedback, last_reason = "Antwort war kein gültiges JSON.", "Zusammenfassung kein JSON"
            continue
        if tx.get("tenant_specific") is True and runde == 1:
            feedback = "Die Quelle enthält tenantspezifische Angaben. Lass sie vollständig weg."
            last_reason = "tenantspezifische Angaben"
            continue
        probs = local_checks(it, tx)
        if probs:
            feedback, last_reason = "; ".join(probs), "Prüfung im Code: " + "; ".join(probs)
            continue
        rv_user = user_msg(it) + "\n\nKURZFASSUNG:\n" + json.dumps({k: tx[k] for k in TEXT_KEYS}, ensure_ascii=False, indent=1)
        rtxt, _ = fo.chat(REVIEW_MODEL, REVIEW_SYS, rv_user, max_tokens=4000, effort="medium")
        try:
            rv = parse_json(rtxt)
        except ValueError:
            feedback, last_reason = "", "Prüfantwort kein JSON"
            continue
        if rv.get("passed") is True:
            res = {k: v for k, v in it.items() if not k.startswith("_")}
            for k in TEXT_KEYS:
                res[k] = tx[k].strip()
            res["review"] = {"model": REVIEW_MODEL, "passed": True, "notes": str(rv.get("notes", ""))[:300]}
            return res, ""
        issues = rv.get("issues") or []
        feedback = "; ".join(map(str, issues))
        last_reason = "Review durchgefallen: " + feedback
    return None, last_reason


# ------------------------------------------------------------------ Zustand

def load_json(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else default


def save_json(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


def body_hash(it):
    return hashlib.sha256(it["_source_text"].encode("utf-8")).hexdigest()[:16]


# ------------------------------------------------------------------ Hauptlauf

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--limit", type=int, default=0, help="nur die ersten N zu verarbeitenden Eintraege (Probelauf)")
    ap.add_argument("--cap", type=int, default=260, help="Deckel fuer Foundry-HTTP-Versuche")
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--since", default="2026-07-01", help="Learn-Erstimport: nur Eintraege mit Frist in der Zukunft oder seit diesem Datum geaendert")
    ap.add_argument("--only", default="", help="kommagetrennte ids")
    ap.add_argument("--no-learn", action="store_true")
    ap.add_argument("--no-mc", action="store_true")
    ap.add_argument("--payload-dir", default="", help="zusaetzlich Dispatch-Payloads (je 10 Eintraege) hierhin schreiben")
    ap.add_argument("--plan", action="store_true", help="nur zaehlen, nichts senden oder schreiben")
    a = ap.parse_args()

    today = dt.date.today().isoformat()
    state = load_json(STATE_FILE, {"items": {}})
    failed = load_json(FAILED_FILE, {})
    items, info = [], {}

    if not a.no_mc:
        msgs, per = fetch_mc()
        sel = [m for m in msgs.values() if mc_relevant(m)]
        info["mc_tenants_abgerufen"] = per
        info["mc_gesamt"] = len(msgs)
        info["mc_gefiltert"] = len(sel)
        items += [mc_item_base(m, today) for m in sel]
    if not a.no_learn:
        learn, blame_ok = fetch_learn(today)
        info["learn_abschnitte"] = len(learn)
        info["learn_blame_ok"] = blame_ok
        for it in learn:
            known = state["items"].get(it["id"])
            if known:
                keep = known.get("body_hash") != body_hash(it)
            else:
                keep = it["_future_signal"] or it["last_modified"][:10] >= a.since
            if keep:
                items.append(it)
        info["learn_erstimport_gefiltert"] = sum(1 for i in items if i["source"] == "learn")

    only = {x.strip() for x in a.only.split(",") if x.strip()}
    todo = []
    for it in items:
        if only and it["id"] not in only:
            continue
        k = state["items"].get(it["id"])
        if k and k.get("last_modified", "") >= it["last_modified"] and k.get("body_hash") == body_hash(it):
            continue
        fa = failed.get(it["id"])
        if fa and fa.get("last_modified") == it["last_modified"] and fa.get("body_hash") == body_hash(it) and fa.get("attempts", 0) >= 3:
            continue
        todo.append(it)
    info["zu_verarbeiten"] = len(todo)
    if a.limit:
        todo = todo[:a.limit]
    if a.plan:
        info["ids"] = [t["id"] for t in todo]
        print(json.dumps(info, ensure_ascii=False, indent=1))
        return 0

    fo = Foundry(a.cap)
    ok, bad, stopped = [], [], []

    def work(it):
        try:
            return it, *summarize_and_review(fo, it)
        except Deckel:
            return it, None, "__deckel__"
        except Exception as e:
            return it, None, "Fehler: %s" % str(e)[:200]

    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for n, (it, res, why) in enumerate(ex.map(work, todo), 1):
            if res:
                ok.append(res)
                state["items"][it["id"]] = {"last_modified": it["last_modified"], "body_hash": body_hash(it), "status": "published"}
                failed.pop(it["id"], None)
                log("%3d/%d OK      %s [%s]" % (n, len(todo), it["id"], it["importance"]))
            elif why == "__deckel__":
                stopped.append(it["id"])
                log("%3d/%d DECKEL  %s" % (n, len(todo), it["id"]))
            else:
                fa = failed.get(it["id"], {})
                same = fa.get("last_modified") == it["last_modified"]
                failed[it["id"]] = {"reason": why[:600], "last_modified": it["last_modified"], "body_hash": body_hash(it),
                                    "attempts": (fa.get("attempts", 0) + 1) if same else 1, "at": today,
                                    "title_original": it["title_original"]}
                bad.append(it["id"])
                log("%3d/%d FAILED  %s %s" % (n, len(todo), it["id"], why[:140]))

    counts = {"created": 0, "updated": 0, "unchanged": 0}
    for res in ok:
        errs = mc_lib.validate_item(res)
        if errs:
            failed[res["id"]] = {"reason": "Schema: " + "; ".join(errs), "last_modified": res["last_modified"],
                                 "body_hash": "", "attempts": 1, "at": today, "title_original": res["title_original"]}
            state["items"].pop(res["id"], None)
            bad.append(res["id"])
            continue
        counts[mc_lib.write_item(res)] += 1
    save_json(STATE_FILE, state)
    save_json(FAILED_FILE, failed)

    if a.payload_dir and ok:
        pd = Path(a.payload_dir)
        pd.mkdir(parents=True, exist_ok=True)
        good = [r for r in ok if r["id"] not in bad]
        for i in range(0, len(good), mc_lib.MAX_ITEMS_PER_DISPATCH):
            chunk = good[i:i + mc_lib.MAX_ITEMS_PER_DISPATCH]
            payload = {"event_type": "message-center-publication",
                       "client_payload": {"schema": mc_lib.SCHEMA_VERSION, "run_id": "import-%s-%02d" % (today, i // 10 + 1), "items": chunk}}
            save_json(pd / ("dispatch_%02d.json" % (i // 10 + 1)), payload)

    rep = fo.report()
    by_imp, by_src = {}, {}
    for r in ok:
        if r["id"] in bad:
            continue
        by_imp[r["importance"]] = by_imp.get(r["importance"], 0) + 1
        by_src[r["source"]] = by_src.get(r["source"], 0) + 1
    summary = {"datum": today, **info, "bestanden": len(ok) - sum(1 for r in ok if r["id"] in bad), "durchgefallen": len(bad),
               "nicht_verarbeitet_deckel": stopped, "je_quelle": by_src, "je_bedeutung": by_imp, "dateien": counts, "foundry": rep}
    RUNS_DIR.mkdir(exist_ok=True)
    save_json(RUNS_DIR / ("%s_%s.json" % (today, dt.datetime.now().strftime("%H%M%S"))), summary)
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
