#!/usr/bin/env python3
"""Taegliche Neueinstufung der Bedeutung aller Eintraege in _message_center (CONTRACT.md Fassung 2).

Liest je Datei category, tags und action_required_by aus dem Front Matter, rechnet mc_lib.compute_importance mit dem
Datum des Laufs neu und schreibt nur bei Aenderung (Frist abgelaufen ergibt niedrig). Kein Modellaufruf, kein Netz.
Aufruf: python tools/message_center/recompute_importance.py [--today YYYY-MM-DD] [--root Ordner]
Ausgabe: Anzahl geaenderter Dateien (JSON). Exit 0.
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mc_lib  # noqa: E402


def fm_value(text, key):
    m = re.search(r"^%s: (.*)$" % re.escape(key), text, re.M)
    return json.loads(m.group(1)) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--today", default=dt.date.today().isoformat())
    ap.add_argument("--root", default=str(mc_lib.COLLECTION))
    a = ap.parse_args()
    changed = []
    for p in sorted(Path(a.root).glob("*.md")):
        text = p.read_text(encoding="utf-8")
        imp, _ = mc_lib.compute_importance(fm_value(text, "category"), fm_value(text, "tags"),
                                           fm_value(text, "action_required_by"), a.today,
                                           bool(fm_value(text, "no_action_needed")))
        if imp != fm_value(text, "importance"):
            p.write_text(mc_lib.set_fm(text, "importance", imp), encoding="utf-8", newline="\n")
            changed.append(p.name)
    print(json.dumps({"today": a.today, "geaendert": len(changed), "dateien": changed[:50]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
