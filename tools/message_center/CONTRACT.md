# Schnittstelle Message Center (verbindlich, Koordinator 14.12.2026)

Gilt für den Seitenbau (Branch feat/message-center, Repo MarceLehmann/powerplatformgovernance) und den täglichen Flow in PROD KMUpower. Änderungen nur durch den Koordinator.

## Transport
- GitHub `POST /repos/MarceLehmann/powerplatformgovernance/dispatches`
- `event_type`: `message-center-publication`
- `client_payload`: `{ "schema": 1, "run_id": "<Flow-Run-ID>", "items": [ <Eintrag>, ... ] }`, höchstens 10 Einträge pro Dispatch (GitHub-Limit 10 Top-Level-Felder ist kein Problem, Payload-Grösse unter 60 KB halten; sonst mehrere Dispatches).
- Die GitHub Action `.github/workflows/publish-message-center.yml` schreibt je Eintrag zwei Dateien (DE, EN) in `_message_center/` als Upsert über `id` und committet auf `main`.

## Eintrag
| Feld | Typ | Pflicht | Quelle |
|---|---|---|---|
| id | string | ja | MC-ID (z. B. `MC1310378`) oder `LEARN-<slug-des-H2>` |
| source | `message-center` oder `learn` | ja | |
| source_url | string | ja | MC: `https://admin.microsoft.com/AdminPortal/home#/MessageCenter/:/messages/<id>`, Learn: URL mit Anker |
| title_original | string | ja | Originaltitel (nur Titel, kein Text) |
| products | string[] | ja | Graph `services` bzw. Produktnamen aus Learn |
| category | string | nein | Graph `category` (preventOrFixIssue, planForChange, stayInformed) |
| tags | string[] | nein | Graph `tags` (z. B. Retirement, Admin impact) |
| start_date | YYYY-MM-DD | ja | Graph `startDateTime` (wortgetreu) |
| last_modified | ISO-8601 | ja | Graph `lastModifiedDateTime` |
| action_required_by | YYYY-MM-DD oder null | ja | Graph `actionRequiredByDateTime` (wortgetreu), Learn: Datum aus Text nur wenn eindeutig |
| importance | `hoch`, `mittel`, `niedrig` | ja | Regel unten |
| importance_reason_de / _en | string | ja | ein Satz |
| title_de / title_en | string | ja | eigene Überschrift |
| who_de / who_en | string | ja | Für wen |
| what_de / what_en | string | ja | Was ändert sich (eigene Kurzfassung, max. 600 Zeichen) |
| how_de / how_en | string | ja | Was tun (konkrete Schritte, max. 600 Zeichen) |
| start_date_approx | boolean | nein | `true`, wenn start_date nur angenähert ist (Learn: Datum der ersten Sichtung) |
| no_action_needed | boolean | nein | `true`, wenn die Quelle ausdrücklich sagt, dass nichts zu tun ist («no action required», «no action is needed», «nothing you need to do» u. ä., Gross- und Kleinschreibung egal; Regex `NO_ACTION_RE` in tools/message_center/mc_lib.py). Standard `false` |
| review | `{ "model": "...", "passed": true, "notes": "..." }` | ja | KI-Prüfschritt, nur `passed: true` wird gesendet |

## Bedeutung (Fassung 2.3, Koordinator 14.12.2026 abends)
Stichtag ist der Tag des Laufs.
- hoch: `action_required_by` in der Zukunft; oder Tag Retirement/Breaking change bzw. category preventOrFixIssue, sofern keine Frist gesetzt ist und `no_action_needed` nicht `true` ist
- mittel: category planForChange oder Tag Admin impact, ohne abgelaufene Frist; ausserdem Retirement/Breaking change/preventOrFixIssue ohne Frist, wenn die Quelle ausdrücklich sagt, dass nichts zu tun ist (`no_action_needed: true`)
- niedrig: sonst (stayInformed) und alle Einträge mit abgelaufener Frist (Anzeige «Frist abgelaufen»)
`no_action_needed` geht in die Berechnung ein (Regel a von 2.3): Bei `true` wird ein Eintrag ohne Frist, der nur wegen Tag Retirement/Breaking change oder category preventOrFixIssue hoch wäre, mittel eingestuft. Eine Frist in der Zukunft macht den Eintrag unabhängig von `no_action_needed` hoch.
Änderungsnotiz 2.3.1 (15.12.2026): nur Klarstellung dieses Abschnitts, die Regeln und die Fassung 2.3 bleiben unverändert.
Der Flow berechnet die Bedeutung beim Senden. Die Neuberechnung aller veröffentlichten Einträge (Frist kann ablaufen) macht die Website selbst: die Action `publish-message-center.yml` hat zusätzlich einen täglichen Zeitplan (05:30 UTC), der alle Dateien in `_message_center/` aus action_required_by, category und tags neu einstuft und nur bei Änderung committet. Kein Modellaufruf.

## Filter Message Center (Fassung 2)
services enthält eines von: Power Platform, Microsoft Copilot (Power Platform), Microsoft Dataverse, Power Apps, Power Apps in Microsoft 365, Microsoft Power Automate, Microsoft Power Automate in Microsoft 365, Power BI; oder Titel nennt Power Apps, Power Automate, Power Platform, Power Pages, Dataverse oder Copilot Studio. «Dynamics 365 Apps» zählt nur zusammen mit einem der genannten Dienste oder einem dieser Titelwörter. Beide Tenants (MC_KMU_*, MC_LWS_*), Dedup über id. Gleichlautende Meldungen mit verschiedener id bleiben getrennte Einträge.

## Learn-Regeln
- id `LEARN-<slug-des-H2>`, products aus dem Abschnitt (sonst `Power Platform`), category leer.
- tags: `Retirement`, wenn die Überschrift retire, deprecat, end of support, removal oder «no longer» enthält.
- Quelle (Fassung 2.2): https://learn.microsoft.com/en-us/power-platform/important-changes-coming?accept=text/markdown (Markdown mit Front Matter, gleiche H2 wie die frühere Rohdatei). Slug aus `<a name=...>`, sonst aus der Überschrift; doppelte Überschriften bekommen -2, -3. Das GitHub-Repo MicrosoftDocs/power-platform liefert seit 14.12. ca. 21:50 HTTP 404 (vom Koordinator nachgeprüft), darum kein Raw, kein Blame, keine Commits.
- start_date: erstes ausgeschriebenes Datum im Abschnitt, das vor der Frist liegt; sonst das Datum, an dem der Abschnitt bei uns zum ersten Mal gesehen wurde, mit Feld `start_date_approx: true`.
- last_modified: Hash des Abschnittstexts ändert sich, dann Laufdatum. Seitenweites `ms.date`/«Last updated» der Learn-Seite nur als Zusatzhinweis.
- action_required_by: nur ein eindeutig als Frist genanntes Datum (by, until, on or after, starting, effective), sonst null.

## Anzeige (Fassung 2.3)
Ist `start_date_approx` true und liegt `start_date` nach `action_required_by`, zeigt die Seite das Datum nicht an (das Feld bleibt in den Daten).

## Texte
Deutsch mit Schweizer ss, keine Gedankenstriche, keine Floskeln, keine Originalsätze kopieren.
