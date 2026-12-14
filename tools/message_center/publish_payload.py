#!/usr/bin/env python3
"""Schreibt die Collection-Dateien aus einem repository_dispatch-Payload (Typ message-center-publication).

Aufruf in der GitHub Action: python tools/message_center/publish_payload.py "$GITHUB_EVENT_PATH"
Test lokal: python tools/message_center/publish_payload.py tools/message_center/fixtures/dispatch_sample.json --root <Zielordner>

Erwartet {"client_payload": {"schema": 1, "run_id": "...", "items": [...]}} oder direkt das client_payload.
Ungueltige Eintraege werden abgelehnt und nicht geschrieben (Exit 1, wenn mindestens einer abgelehnt wurde,
aber alle gueltigen Eintraege sind dann bereits geschrieben). Nutzt dieselbe Schreibfunktion wie import_mc.py.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mc_lib  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("payload")
    ap.add_argument("--root", default=None, help="Zielordner (Standard: _message_center)")
    a = ap.parse_args()
    data = json.loads(Path(a.payload).read_text(encoding="utf-8"))
    cp = data.get("client_payload", data)
    if cp.get("schema") != mc_lib.SCHEMA_VERSION:
        print("Unbekannte Schema-Version", cp.get("schema"), file=sys.stderr)
        return 2
    items = cp.get("items")
    if not isinstance(items, list) or not items or len(items) > mc_lib.MAX_ITEMS_PER_DISPATCH:
        print("items fehlt oder mehr als %d Eintraege" % mc_lib.MAX_ITEMS_PER_DISPATCH, file=sys.stderr)
        return 2
    rejected = 0
    counts = {"created": 0, "updated": 0, "unchanged": 0}
    for it in items:
        errs = mc_lib.validate_item(it)
        if errs:
            rejected += 1
            print("ABGELEHNT %s: %s" % (it.get("id") if isinstance(it, dict) else "?", "; ".join(errs)), file=sys.stderr)
            continue
        counts[mc_lib.write_item(it, a.root)] += 1
    print(json.dumps({"run_id": cp.get("run_id"), **counts, "rejected": rejected}))
    return 1 if rejected else 0


if __name__ == "__main__":
    sys.exit(main())
