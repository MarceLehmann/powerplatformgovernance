---
title: Warum Microsoft 365 Copilot und Copilot Studio Agents zwei getrennte Governance-Programme
  brauchen
description: Microsoft 365 Copilot wird über Zugriff und Labels gesteuert, während
  jeder Copilot Studio Agent eigene Prüfungen zu Anmeldung, Wissen, Zielgruppe und
  Owner braucht.
date: '2026-12-24T05:01:22Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- copilot-studio
- ownership
- security
- environments
content_type: curated_summary
curation_id: 0cf1f62ce4b344627fde5cab
image:
  path: "/assets/img/curated/0cf1f62ce4b344627fde5cab.png"
  alt: 'Governance-Karte: Copilot risk sits in access. Agent risk sits in what the
    maker configured.'
permalink: "/de/posts/why-copilot-and-copilot-studio-agents-need-two-separate-governance-0cf1f62c/"
translation_url: "/en/posts/why-copilot-and-copilot-studio-agents-need-two-separate-governance-0cf1f62c/"
source_url: https://rencore.com/en/blog/govern-copilot-vs-copilot-studio/
source_site_url: https://rencore.com/
source_title: How to govern Microsoft 365 Copilot and Copilot Studio differently
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Maximilian Götz
source_published_at: '2026-12-04'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Kann ein Copilot Studio Agent Daten zeigen, die der Nutzer selbst nicht
    öffnen darf?
  answer: Ja, wenn seine Tools mit den Anmeldedaten des Makers laufen. Admins können
    Endnutzer-Anmeldungen im Power Platform Admin Center verlangen, beide Optionen
    sind standardmäßig aktiv.
- question: Was passiert mit geplanten Copilot Studio Agents bei Endnutzer-Anmeldungen?
  answer: Sie stoppen, weil Agents mit Zeitplan oder Hintergrundlauf einen anderen
    Ansatz brauchen, sobald Maker-Anmeldungen blockiert sind. Bereiten Sie Maker vor
    der Umstellung vor.
- question: Wo wird Copilot Studio gegenüber Microsoft 365 Copilot verwaltet?
  answer: Microsoft verwaltet Copilot hauptsächlich im Microsoft 365 Admin Center,
    Copilot Studio dagegen im Power Platform Admin Center mit Umgebungen, Datenrichtlinien
    und Connector-Kontrollen.
---

## TL;DR

Microsoft 365 Copilot antwortet nur mit Inhalten, die die anfragende Person ohnehin öffnen darf; daher greift die Steuerung über Freigabelinks und fehlende Labels. Copilot Studio Agents laufen mit der Konfiguration ihres Makers, deshalb gehören Owner, Wissensquellen, Zielgruppe und Anmeldeart pro Agent dokumentiert. Maker-Anmeldungen sind standardmäßig aktiv und können Daten zeigen, die Nutzer nicht selbst öffnen dürfen; die Pflicht zu Endnutzer-Anmeldungen stoppt geplante Agents.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Benennen Sie für das Copilot-Programm und das Agent-Programm je einen Owner, damit kein Risiko zwischen Microsoft 365 und Power Platform Team durchrutscht, und führen Sie ein Inventar über alle Agents.
- Security/Compliance: Prüfen zuerst Agents mit Maker-Anmeldungen, öffentlicher Website als Wissensquelle oder mandantenweiter Zielgruppe und halten Sie vierteljährliche Reviews mit Entscheidungen als Nachweis fest.
- Makers: Rechnen Sie mit Prüfungen pro Agent, denn eine Pflicht zu Endnutzer-Anmeldungen im Power Platform Admin Center stoppt Agents, die nach Zeitplan laufen.
- Leadership/Business: Kalkulieren Sie Kosten getrennt, denn eine Copilot Lizenz ist ein Sitzplatz, während Agents nach Nutzung abgerechnet werden.
