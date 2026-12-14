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
| review | `{ "model": "...", "passed": true, "notes": "..." }` | ja | KI-Prüfschritt, nur `passed: true` wird gesendet |

## Bedeutung
- hoch: `action_required_by` gesetzt und in der Zukunft, oder Tag Retirement/Breaking change, oder category preventOrFixIssue
- mittel: category planForChange ohne Frist, oder Admin impact
- niedrig: sonst (stayInformed)

## Filter Message Center
services enthält eines von: Power Platform, Microsoft Copilot (Power Platform), Microsoft Dataverse, Power Apps, Power Apps in Microsoft 365, Microsoft Power Automate, Microsoft Power Automate in Microsoft 365, Power BI, Dynamics 365 Apps; oder Titel nennt Power Apps, Power Automate, Power Platform, Power Pages, Dataverse oder Copilot Studio. Beide Tenants (MC_KMU_*, MC_LWS_*), Dedup über id.

## Texte
Deutsch mit Schweizer ss, keine Gedankenstriche, keine Floskeln, keine Originalsätze kopieren.
