---
title: Schatten-Agenten mit Microsoft Agent 365 über jede Plattform hinweg steuern
description: Agent 365 nimmt Agenten von Anthropic Claude, Amazon Bedrock und Google
  Vertex auf und verwaltet sie mit Telemetrie in M365 Admin Center, Entra, Purview
  und Defender.
date: '2026-11-29T22:32:16Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- security
content_type: curated_summary
curation_id: c194c8546579857fbb6e969f
image:
  path: "/assets/img/curated/c194c8546579857fbb6e969f.png"
  alt: 'Governance-Karte: Shadow agents on any platform still need governance. One
    control plane beats none.'
permalink: "/de/posts/governing-shadow-agents-from-any-platform-with-microsoft-agent-365-c194c854/"
translation_url: "/en/posts/governing-shadow-agents-from-any-platform-with-microsoft-agent-365-c194c854/"
source_url: https://www.matthewdevaney.com/turn-shadow-agents-into-governed-coworkers-with-agent-365/
source_site_url: https://www.matthewdevaney.com/
source_title: Turn Shadow Agents Into Governed Coworkers With Agent 365
source_name: Matthew Devaney
source_language: en
source_language_name: English
source_author: Matthew Devaney
source_published_at: '2026-11-29'
source_type: article
faq:
- question: Funktioniert Microsoft Agent 365 auch mit Agenten, die ausserhalb von
    Microsoft gebaut wurden, etwa Claude oder Bedrock?
  answer: Ja. Agent 365 kann Agenten aus jeder Plattform beobachten, absichern und
    steuern, darunter Anthropic Claude, Amazon Bedrock und Google Vertex neben Microsoft-Agenten.
- question: In welchen Admin Centern sehe ich die Telemetrie eines Agenten, der in
    Agent 365 eingebunden ist?
  answer: Der eingebundene Agent wird im M365 Admin Center, Entra Admin Center, Purview
    und Defender verwaltet, wo auch seine Telemetrie sichtbar ist.
- question: Wie binde ich einen eigenen Python-Agenten in Agent 365 ein?
  answer: Die Präsentation zeigt den gesamten Einbindungsprozess live, wobei ein eigener
    Python-Agent verbunden wird, um ihn danach mit dem übrigen Agentenbestand zu verwalten.
---

## TL;DR

Schatten-Agenten von Drittplattformen müssen nicht unkontrolliert bleiben. Agent 365 kann Agenten aus jeder Plattform beobachten, absichern und steuern, darunter Anthropic Claude, Amazon Bedrock und Google Vertex. In der Live-Demo von Ignite wird ein eigener Python-Agent eingebunden und danach in M365 Admin Center, Entra Admin Center, Purview und Defender verwaltet und überwacht.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Schatten-Agenten erfassen und in Agent 365 einbinden, dann über M365 Admin Center und Entra Admin Center von einem Ort aus verwalten.
- Security/Compliance: Purview- und Defender-Kontrolle auf Agenten aus Anthropic Claude, Amazon Bedrock oder Google Vertex ausdehnen, damit auch deren Telemetrie sichtbar wird.
- Leadership/Business: Agenten-Wildwuchs als Governance-Lücke behandeln; eine zentrale Steuerungsebene über alle Plattformen macht aus unbekannten Agenten verwaltete Kollegen.
