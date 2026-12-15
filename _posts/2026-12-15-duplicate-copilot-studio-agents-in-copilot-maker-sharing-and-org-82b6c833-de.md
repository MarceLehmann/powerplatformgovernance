---
title: 'Doppelte Copilot Studio Agents in Copilot: Maker-Freigabe und Org-Veröffentlichung
  erzeugen je einen Eintrag'
description: Wer einen Copilot Studio Agent zusätzlich zum Maker-Sharing per ZIP-Upload
  veröffentlicht, bekommt zwei identische Karten. Zuerst den Verteilungseigner klären,
  dann den integrierten Workflow nutzen.
date: '2026-12-15T13:31:13Z'
author: governance_editorial
lang: de
toc: false
tags:
- copilot-studio
- governance
- ownership
content_type: curated_summary
curation_id: 82b6c833495496fa7fc0eccc
image:
  path: "/assets/img/curated/82b6c833495496fa7fc0eccc.png"
  alt: 'Governance-Karte: One agent, two cards. Maker sharing and org publishing each
    create their own listing.'
permalink: "/de/posts/duplicate-copilot-studio-agents-in-copilot-maker-sharing-and-org-82b6c833/"
translation_url: "/en/posts/duplicate-copilot-studio-agents-in-copilot-maker-sharing-and-org-82b6c833/"
source_url: https://microsoft.github.io/mcscatblog/posts/the-case-of-the-duplicate-agents/
source_site_url: https://microsoft.github.io/
source_title: The Case of the Duplicate Agents
source_name: The Custom Engine (Microsoft Copilot Studio CAT team blog)
source_language: en
source_language_name: English
source_author: Eric Scherlinger, Maxime Vignal
source_published_at: '2026-12-01'
source_updated_at: '2026-12-14'
source_type: article
faq:
- question: Warum finde ich denselben Agent einmal unter Mit dir geteilt und einmal
    unter Von meiner Organisation erstellt?
  answer: 'Beide Karten sind gültige Verteilungseinträge: explizites Maker-Sharing
    erzeugt die erste, ein separat hochgeladenes Org-Paket die zweite. Der integrierte
    Agent-365-Workflow führt beide in einem Eintrag zusammen.'
- question: Muss ich das Org-Manifest nach jedem Republish in Copilot Studio aktualisieren?
  answer: Nein. Ein Republish erhöht die Live-Version des Agents; ein neues Paket
    braucht das Store-Listing erst, wenn sich Manifestdetails wie Name, Beschreibung,
    Logo oder Starter-Prompts ändern.
- question: Kann ich in Agent 365 den Eintrag Shared by creator blockieren, um eine
    doppelte Karte zu entfernen?
  answer: Nein. Die Blockade trifft den zugrunde liegenden Copilot Studio Agent, sodass
    beide Listen keinen Zugriff mehr bieten. Doppelte Sichtbarkeit stattdessen über
    weniger explizites Maker-Sharing lösen.
---

## TL;DR

Veröffentlicht man einen Copilot Studio Agent für den Teams- und Microsoft-365-Kanal, entsteht ein maker-geteilter Eintrag; lädt man zusätzlich das App-Paket als ZIP ins Admin Center, entsteht ein zweiter, org-publizierter Eintrag, sodass Nutzer zwei identische Karten sehen. Der integrierte Workflow aus Copilot Studio und Agent 365 führt dagegen zu einem Registry-Eintrag. Entscheide die Verteilungsstrategie vor dem Publizieren.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Leadership/Business: Vor dem Publizieren klären, ob der Agent maker-verteilt an ein Team oder admin-verteilt als Enterprise-Rollout ausgerollt wird, denn das bestimmt Publishing-Route und Verteilungseigner.
- Makers: Explizit nur mit dem Zielteam teilen; die Org-weite Nutzungsberechtigung sorgt dafür, dass der Agent nutzbar bleibt, erzeugt aber keinen sichtbaren Freigabe-Eintrag, und der Freigabelink installiert nichts in Teams Mobile.
- Admins/CoE: Den integrierten Studio-Submit mit Agent-365-Freigabe dem separaten ZIP-Upload vorziehen, um einen Registry-Eintrag zu behalten, und die Einträge mit Tags wie Maker-shared und Enterprise kennzeichnen.
- Security/Compliance: Den Status der einheitlichen Agent- und App-Verwaltung prüfen, denn vor der Vereinheitlichung müssen Installation und Anheftung in beiden Admin-Centern geplant werden.
