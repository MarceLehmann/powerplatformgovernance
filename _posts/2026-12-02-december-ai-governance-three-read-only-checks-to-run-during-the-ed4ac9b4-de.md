---
title: 'KI-Governance im Dezember: drei Checks, die nichts am Tenant ändern'
description: 'Der Weihnachtsfreeze stoppt Deployments, nicht die Analyse. Lesende
  Dezember-Checks: Owner zählen, organisationsweite Freigaben prüfen, Agents erfassen
  und sehen, was Copilot schon erreicht.'
date: '2026-12-02T10:36:46Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- ownership
- security
- compliance
- copilot-studio
content_type: curated_summary
curation_id: ed4ac9b496888ceaeb1f8487
image:
  path: "/assets/img/curated/ed4ac9b496888ceaeb1f8487.png"
  alt: 'Governance-Karte: A freeze stops deployments, not discovery. The quietest
    month is the best time to see what your AI can reach.'
permalink: "/de/posts/december-ai-governance-three-read-only-checks-to-run-during-the-ed4ac9b4/"
translation_url: "/en/posts/december-ai-governance-three-read-only-checks-to-run-during-the-ed4ac9b4/"
source_url: https://rencore.com/en/blog/december-ai-governance/
source_site_url: https://rencore.com/
source_title: 'Before you log off for Christmas: why December is the best month to
  govern your AI'
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Matthias Einig
source_published_at: '2026-12-01'
source_updated_at: '2026-12-01'
source_type: article
faq:
- question: Darf man Inventory und Owner-Zählungen durchführen, während ein Change-Freeze
    aktiv ist?
  answer: Ja, solange alles nur lesend ist. Bestandsaufnahmen, Owner-Zählungen und
    Freigabeberichte ändern nichts am Tenant, man sammelt die Ergebnisse und behebt
    sie nach dem Freeze.
- question: Warum zeigt Microsoft 365 Copilot Dateien, die zu breit geteilt wurden?
  answer: Copilot antwortet nur aus Inhalten, die der angemeldete Nutzer bereits öffnen
    darf. Es erteilt keinen neuen Zugriff, darum werden Sites für alle, Anyone-Links
    und alte Gäste zu Quellen.
- question: Wie behalten wir Agents im Blick, die ausserhalb der IT gebaut wurden?
  answer: Zuerst alle Copilot Studio-, SharePoint- und Teams-Agents zählen und festhalten,
    wer sie gebaut hat und ob diese Person noch angestellt ist; dann erhält jeder
    Agent einen Owner und einen gepflegten Status.
animation:
  video: /assets/img/animations/ed4ac9b496888ceaeb1f8487-de.mp4
  poster: /assets/img/animations/ed4ac9b496888ceaeb1f8487-de.poster.webp
  width: 800
  height: 450
  alt: "Eine Abfolge mit 3 Schritten zeigt lesende Dezember-Checks: Owner in Teams, Sites und Gruppen zaehlen, organisationsweite Freigaben und aktive Anyone-Links auflisten, dann Agents und Ersteller in Copilot Studio, SharePoint und Teams erfassen."
---

## TL;DR

Der Change-Freeze über Weihnachten stoppt Deployments, nicht die Analyse. Dezember eignet sich für drei Checks ohne Änderungen: Owner für jedes Team, jede Site und jede Gruppe zählen; Sites auflisten, die mit allen geteilt sind, inklusive aktiver Anyone-Links; Copilot Studio-, SharePoint- und Teams-Agents samt Erstellern erfassen. Copilot nutzt nur bestehende Berechtigungen, daher kommen übermässige Freigaben und besitzerlose Agents schnell ans Licht.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Die drei lesenden Checks diesen Monat ausführen, Owner zählen, organisationsweit geteilte Sites und das Agent-Inventar erfassen, dann jede Site mit null oder einem Owner und jeder Agent eines ausgeschiedenen Erstellers auf die Januarliste.
- Security/Compliance: Internes Oversharing statt Angreifern als Hauptrisiko behandeln; Gartner erwartet bis 2026 80 Prozent unbefugter KI-Aktivität daraus, darum mit den 20 am weitesten geteilten Sites beginnen.
- Leadership/Business: Januar-Budgets, Verlängerungen und Prioritäten auf den Dezemberzahlen aufbauen, weil lesende Reviews den Freeze respektieren und echte Zahlen statt eines Rückstaus liefern.
