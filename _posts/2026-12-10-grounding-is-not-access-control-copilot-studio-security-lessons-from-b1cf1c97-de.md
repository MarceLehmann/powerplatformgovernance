---
title: 'Grounding ist kein Zugriffsschutz: Copilot-Studio-Sicherheit aus dem Microsoft-Agenten-Buch'
description: 'Die Buchrezension verdichtet die Kernlektion: Verifizierung gehört in
  den Flow, nicht in die Anweisungen, und zitierte Antworten können trotzdem falsch
  sein.'
date: '2026-12-10T10:40:49Z'
author: governance_editorial
lang: de
toc: false
tags:
- security
- copilot-studio
- dataverse
- governance
content_type: curated_summary
curation_id: b1cf1c97af2d0990c267aed8
image:
  path: "/assets/img/curated/b1cf1c97af2d0990c267aed8.png"
  alt: 'Governance-Karte: Grounding is not access control. Put the verification inside
    the flow, where the model cannot reach it.'
permalink: "/de/posts/grounding-is-not-access-control-copilot-studio-security-lessons-from-b1cf1c97/"
translation_url: "/en/posts/grounding-is-not-access-control-copilot-studio-security-lessons-from-b1cf1c97/"
source_url: https://aidevme.com/build-production-ready-ai-agents-microsoft-stack-review/
source_site_url: https://aidevme.com/
source_title: 'Build Production-Ready AI Agents with the Microsoft Stack: A Power
  Platform Architect''s Review'
source_name: AIDevMe
source_language: en
source_language_name: English
source_author: Zsolt Zombik
source_published_at: '2026-12-10'
source_updated_at: '2026-12-10'
source_type: article
faq:
- question: Funktioniert Dataverse-Wissen in einem anonymen Copilot-Studio-Agenten?
  answer: Nein. Dataverse-Wissen verlangt die Authentifizierung mit Microsoft, deshalb
    antwortet ein anonymer Website-Agent nur aus Tools, nicht aus Wissen.
- question: Warum konnte ein Fremder beim Copilot-Studio-Agenten eine Auszahlung erfragen?
  answer: Im Buch erhielt ein höflicher Fremder mit Reparaturangebot und Selbstbehalt
    in 8 von 18 Versuchen eine Auszahlung; Anweisungen ersetzen keine Prüfung im Flow.
- question: Welche Copilot-Studio-Evaluationskennzahl eignet sich als Freigabeschwelle?
  answer: Das Buch nutzt Meaning match als Freigabeschwelle, weil Answer quality eine
    korrekte Verweigerung als Not answered bewertete und nur 50 bis 67 Prozent erreichte.
---

## TL;DR

Hugo Herreras Microsoft-Agenten-Buch ordnet Copilot Studio, Microsoft Foundry und Agent Framework nach einer Regel zu: mit dem niedrigsten Tier beginnen und nur bei einer strukturellen Grenze aufsteigen. Die Demo zeigt einen zitierenden Agenten, der Daten eines anderen Kunden nennt; Anweisungen hielten in 8 von 18 Überredungsversuchen nicht stand, deshalb gehört die Prüfung in den Flow, und die fixierten Lab-Versionen sind überholt.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Kunden-Token über System.User.AccessToken binden, damit das Modell sie nicht ausfüllen kann, Dataverse-Wissen nur mit Microsoft-Authentifizierung freigeben und Muster statt der fixierten Lab-Versionen übernehmen.
- Admins/CoE: Standardmässig 30 Tage Transkriptaufbewahrung in Dataverse und Quoten von 100 Anfragen pro Minute auf Pay-as-you-go in Kapazitäts- und Aufbewahrungsplanung einbeziehen.
- Security/Compliance: Anweisungen als unzureichenden Schutz behandeln, weil Überredung in 8 von 18 Versuchen eine Auszahlung offenlegte; Prüfung und feste Verweigerung in Flows platzieren, die das Modell nicht erreicht.
