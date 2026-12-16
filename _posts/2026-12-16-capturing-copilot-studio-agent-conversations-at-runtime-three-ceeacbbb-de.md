---
title: 'Copilot Studio Agentengespräche zur Laufzeit erfassen: drei Muster für vollständige
  Transkripte'
description: 'Drei Wege, das laufende Gespräch eines Copilot Studio Agents an Tickets,
  Cases und CRM-Datensätze anzuhängen: Rekonstruktion durch den Agent, Application-Insights-Hook
  oder eigener Client.'
date: '2026-12-16T19:30:34Z'
author: governance_editorial
lang: de
toc: false
tags:
- copilot-studio
- governance
- security
- dataverse
content_type: curated_summary
curation_id: ceeacbbb0427250f2a09be33
image:
  path: "/assets/img/curated/ceeacbbb0427250f2a09be33.png"
  alt: 'Governance-Karte: A summary is the model''s version. The ticket needs the
    user''s exact words.'
permalink: "/de/posts/capturing-copilot-studio-agent-conversations-at-runtime-three-ceeacbbb/"
translation_url: "/en/posts/capturing-copilot-studio-agent-conversations-at-runtime-three-ceeacbbb/"
source_url: https://microsoft.github.io/mcscatblog/posts/capture-conversation-transcript-at-runtime/
source_site_url: https://microsoft.github.io/
source_title: 'Every Word Counts: Capturing Agent Conversations at Runtime'
source_name: The Custom Engine (Microsoft Copilot Studio CAT blog)
source_language: en
source_language_name: English
source_author: Petros Feleskouras
source_published_at: '2026-12-16'
source_updated_at: '2026-12-16'
source_type: article
faq:
- question: Wie hänge ich das Gespräch eines Copilot Studio Agents an ein Ticket an,
    ohne die originalen Formulierungen zu verlieren?
  answer: Ein Pre-tool-use-Hook zieht die Nutzer- und Agent-Nachrichten aus Application
    Insights, oder der Agent rekonstruiert das Gespräch Zug um Zug als Workfloweingabe.
- question: Was kostet es an Copilot Credits, wenn der Agent das gesamte Gespräch
    in eine Workfloweingabe schreibt?
  answer: Je länger das Gespräch, desto mehr Ausgabetokens erzeugt die Rekonstruktion
    und desto mehr Copilot Credits verbraucht jeder Toolaufruf.
- question: Welche Grenzen hat der Pre-tool-use-Hook mit Application Insights in Copilot
    Studio?
  answer: Telemetrie kann verspätet, unvollständig oder in falscher Reihenfolge eintreffen,
    das Beispiel begrenzt 500 Zeilen und 100.000 Zeichen, und Teams wird nicht unterstützt.
---

## TL;DR

Copilot Studio schreibt Agent-Transkripte erst Stunden nach dem Gespräch in Dataverse. Für Übergaben zur Laufzeit gibt es zwei Muster: Der Agent rekonstruiert das Gespräch Zug um Zug als Pflichteingabe des Workflows, oder ein Pre-tool-use-Hook zieht die tatsächlichen Nachrichten aus Application Insights in den Toolaufruf. Ein eigener Agents-SDK-Client erfasst das vollständige Transkript, wenn man das Chat-Frontend selbst besitzt.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Rekonstruktion für schnelle, kanalunabhängige Übergaben wählen, den Pre-tool-use-Hook für wortgetreuen Kontext in Microsoft 365 Copilot, einen eigenen Client, wenn ein vollständiger Datensatz nötig ist.
- Admins/CoE: Application Insights Export auf Environment-Ebene sicherstellen, den Capture-Workflow unter einem dedizierten Dienstkonto mit nur dem nötigen Lesezugriff betreiben und den Bearbeiterkreis einschränken.
- Security/Compliance: Jeden Transkript-Schnappschuss als Kontext behandeln, nicht als Audit-Aufzeichnung, und seinen Text als nicht vertrauenswürdige Daten einstufen.
