---
title: 'Copilot Studio: Standard-, Microsoft Copilot- und Customer Conversation Harness
  im Vergleich'
description: 'Drei Harness-Typen in Copilot Studio: Standard für feste Abläufe, Microsoft
  Copilot für komplexe Ziele, Customer Conversation für Chat und Voice, plus Kosten-
  und Migrationshinweise.'
date: '2026-11-30T22:54:01Z'
author: governance_editorial
lang: de
toc: false
tags:
- copilot-studio
- governance
- alm
content_type: curated_summary
curation_id: 94aeed795c8f4f732afe555d
image:
  path: "/assets/img/curated/94aeed795c8f4f732afe555d.png"
  alt: 'Governance-Karte: The harness decides what an agent can do and what it costs.
    Choose it by scenario, not by habit.'
permalink: "/de/posts/copilot-studio-harness-types-standard-microsoft-copilot-customer-94aeed79/"
translation_url: "/en/posts/copilot-studio-harness-types-standard-microsoft-copilot-customer-94aeed79/"
source_url: https://www.mvptreff.de/2026/11/30/ueberblick-zu-copilot-harness-und-ihre-unterschiede/
source_site_url: https://www.mvptreff.de/
source_title: Überblick zu Copilot Harness und ihre Unterschiede
source_name: MVPTreff
source_language: de
source_language_name: Deutsch
source_author: Michael Plettner
source_published_at: '2026-11-30'
source_type: article
faq:
- question: Wann lohnt sich in Copilot Studio der Customer Conversation Harness?
  answer: Er ist für Kundenservice und Contact Center gedacht und hält Gesprächskontext
    über mehrere Kanäle und Modalitäten hinweg stabil.
- question: Entstehen bei Copilot Studio Agents schon Kosten vor dem produktiven Einsatz?
  answer: Beim Standard-Harness meist erst mit der Nutzung, doch andere Harness-Typen
    können bereits für Tests, Aufbau und Vorschau nutzungsabhängige Kosten erzeugen.
- question: Was passiert beim Wechsel vom Standard-Harness zum Microsoft Copilot Harness?
  answer: Der Wechsel ist in der Vorschau, erstellt eine Kopie des ursprünglichen
    Agents und bietet keinen direkten Weg zurück, daher zuerst Funktionen, Kosten
    und Abläufe prüfen.
---

## TL;DR

Der Harness ist in Copilot Studio die Schicht zwischen Agent und Modell. Der Standard-Harness mit Topics, Triggern und Agent Flows passt auf feste Abläufe, das Microsoft Copilot Harness löst komplexe Ziele mit Dateien, Memory und Reasoning, der Customer Conversation Harness hält Kontext über Chat und Voice. Standard kostet erst bei Nutzung, andere Typen können schon bei Tests abrechnen, der Wechsel ist Vorschau ohne Rückweg.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Harness-Typ nach Szenario wählen, Standard für feste Abläufe und Helpdesk, Microsoft Copilot Harness für komplexe Ziele mit Dateien, Customer Conversation für kanalübergreifenden Service.
- Admins/CoE: Frühe Agent-Experimente bewusst planen und beobachten, denn andere Harness-Typen als der Standard können schon bei Tests, Aufbau und Vorschau Kosten erzeugen.
- Leadership/Business: Den Wechsel vom Standard- zum Microsoft Copilot Harness als Einwegwechsel behandeln, denn er erstellt eine Agent-Kopie und verlangt Prüfung von Funktionen, Kosten und Abläufen.
