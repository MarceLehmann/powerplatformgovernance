---
title: 'Copilot Studio Code Interpreter: Agent rechnen lassen mit Excel, CSV und PDF'
description: File uploads und Code interpreter in Copilot Studio aktivieren, damit
  der Agent Python auf Excel, CSV und PDF ausführt. Admin-Schalter, Authentifizierung,
  Limits und Lizenzierung.
date: '2026-12-21T07:31:30Z'
author: governance_editorial
lang: de
toc: false
tags:
- copilot-studio
- environments
- security
content_type: curated_summary
curation_id: bae89f7c29c369ae73db5480
image:
  path: "/assets/img/curated/bae89f7c29c369ae73db5480.png"
  alt: 'Governance-Karte: A toggle is not a guarantee. Check in the test pane that
    Python actually ran.'
permalink: "/de/posts/copilot-studio-code-interpreter-let-your-agent-calculate-on-excel-csv-bae89f7c/"
translation_url: "/en/posts/copilot-studio-code-interpreter-let-your-agent-calculate-on-excel-csv-bae89f7c/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-201-copilot-studio-code-interpreter-excel-csv-pdf/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 201: 'Let Your Copilot Studio Agent Do the Maths
  - Code Interpreter for Excel, CSV and PDF'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-20'
source_updated_at: '2026-12-20'
source_type: article
faq:
- question: Wie aktiviere ich den Code Interpreter für einen Copilot Studio Agent?
  answer: Agent öffnen, unter Settings und Generative AI File uploads und Code interpreter
    unter File processing capabilities einschalten, speichern und mit angehängter
    Datei testen.
- question: Warum fehlt der Code Interpreter Schalter in meinem Copilot Studio Agent?
  answer: Die Funktion ist standardmässig aus und muss für die Umgebung freigeschaltet
    werden, der Agent braucht User-Authentifizierung, sovereign clouds wie GCC werden
    nicht unterstützt.
- question: Was kostet die Code Interpreter Ausführung in Copilot Studio?
  answer: Codeerzeugung und -ausführung zählen als Text- und generative KI-Tools,
    ein Premium-Feature, in der Copilot Studio Abrechnung; aktuelle Tarife vor dem
    Rollout prüfen.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
---

## TL;DR

Unter Settings, Generative AI im Agent File uploads und Code interpreter einschalten; der Agent schreibt dann Python und rechnet auf hochgeladenen Excel-, CSV- oder textbasierten PDF-Dateien in einer Sandbox. Admins schalten die Funktion pro Umgebung frei, User-Authentifizierung ist Pflicht, Dateien dürfen maximal 16 MB und 10 Stück sein, und die Ausführung wird als Premium-Feature abgerechnet. Vorschau, nicht für Produktion.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Maker: File uploads und Code interpreter in den Agent-Einstellungen einschalten, im Testbereich prüfen, ob wirklich Code lief, und das Ergebnis mit einem Kontrollwert vergleichen.
- Admins/CoE: Der Code interpreter ist standardmässig aus; Freigabe pro Umgebung im Power Platform Admin Center oder über die Environment Management Settings API, sovereign clouds wie GCC sind nicht unterstützt.
- Security/Compliance: User-Authentifizierung verlangen, da Direct Line ohne Authentifizierung nicht funktioniert, und Downloads aus dem Chat wie Datenexporte behandeln; Tests nur mit synthetischen Dateien.
- Leadership/Business: Codeerzeugung und -ausführung zählen als Premium-Features in der Copilot Studio Abrechnung, daher Tarife vor dem Rollout prüfen.
