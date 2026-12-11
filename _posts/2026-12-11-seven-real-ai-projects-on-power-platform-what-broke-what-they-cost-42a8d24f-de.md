---
title: 'Sieben echte KI-Projekte auf Power Platform: was scheiterte, was sie kosteten,
  wer sie besitzt'
description: Gerjon Kunsts sieben KI-Projekte auf Power Automate, AI Builder und Copilot
  Studio scheiterten an Daten, Prozessen und Menschen, nicht am Modell. Die Kosten
  reichten von 5 Cent bis 27 Euro pro Lauf.
date: '2026-12-11T04:42:15Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- copilot-studio
- power-automate
- dataverse
- ownership
content_type: curated_summary
curation_id: 42a8d24ff63143b2a4ab5b67
image:
  path: "/assets/img/curated/42a8d24ff63143b2a4ab5b67.png"
  alt: 'Governance-Karte: AI cannot fix a broken process. It only makes it more expensive.'
permalink: "/de/posts/seven-real-ai-projects-on-power-platform-what-broke-what-they-cost-42a8d24f/"
translation_url: "/en/posts/seven-real-ai-projects-on-power-platform-what-broke-what-they-cost-42a8d24f/"
source_url: https://www.karlex.fi/the-tech-is-the-easy-part-gerjon-kunsts-failure-wall-at-power-conference-2026/
source_site_url: https://www.karlex.fi/
source_title: 'The tech is the easy part: Gerjon Kunst''s failure wall at Power Conference
  2026'
source_name: Karlex
source_language: en
source_language_name: English
source_author: Karl-Johan Spiik
source_published_at: '2026-12-11'
source_type: article
faq:
- question: Wie wurde aus einer schlechten Abfrage eine KI-Rechnung von 27 Euro?
  answer: Der Studienberatungs-Agent lud bei jedem Lauf die ganze Datenmenge aus Dynamics
    in den Speicher. Die Auswahl in einer Dataverse-Tabelle senkte die Kosten auf
    27 Cent.
- question: Warum braucht ein KI-Flow zur Anrufqualität eine Power Automate Process-Lizenz?
  answer: Weil die genutzten Connectors für Azure Blob Storage und HTTP Premium sind.
    Das Geld steckt in den Lizenzen rund um die KI, Überraschungen bringen vor allem
    unvorhersehbare Credits.
- question: Wie verhindert man, dass Mitarbeitende die KI-Bewertung ihrer Anrufe austricksen?
  answer: Die Bewertung läuft inzwischen auf zwei oder drei Arten, denn mit Bestenliste
    und Prämien lernten Agenten, so zu sprechen, dass die KI ihnen Topnoten gab.
---

## TL;DR

Sieben KI-Projekte mit Power Automate, AI Builder und Copilot Studio gingen ans Ziel, scheiterten unterwegs aber an Daten, Prozessen oder Menschen, nie am Modell. Ein Studienberatungs-Agent kostete 27 Euro pro Lauf, weil die Abfrage die ganze Datenmenge aus Dynamics in den Speicher lud; eine Dataverse-Tabelle für die Auswahl senkte die Kosten auf 27 Cent. Lizenzen waren selten das Problem, unvorhersehbare Credits schon.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Plane Wochen für die letzten 30 Prozent mit Sicherheit und einer vereinbarten KPI ein und prüfe zuerst, ob simple Automatisierung reicht.
- Admins/CoE: Weise jedem Agenten einen Besitzer und ein Budget zu, prüfe Premium-Connectors und Credits pro Lauf gegen die Listenpreise von November 2026 und rechne damit, dass Verbindungen nach Plattformwechseln wie dem Orchestrierungswechsel in Copilot Studio brechen.
- Leadership/Business: Definiere gut genug statt auf fertig zu warten, denn KI auf einem kaputten Prozess macht diesen nur teurer.
