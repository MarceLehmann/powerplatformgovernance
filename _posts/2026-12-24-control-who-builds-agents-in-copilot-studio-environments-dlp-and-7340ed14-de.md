---
title: 'Steuern, wer in Copilot Studio Agents baut: Umgebungen, DLP und Ownership'
description: Copilot Studio erlaubt jedem mit Zugang, Agents zu bauen, die Unternehmensdaten
  lesen. Umgebungen, DLP-Richtlinien, Freigabelimits und benannte Owner halten das
  unter Kontrolle.
date: '2026-12-24T05:01:20Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- copilot-studio
- environments
- dlp
- ownership
content_type: curated_summary
curation_id: 7340ed14b030dc2c8813a641
image:
  path: "/assets/img/curated/7340ed14b030dc2c8813a641.png"
  alt: 'Governance-Karte: Anyone with access can build an agent that reads company
    data. Decide where they build and who owns the result.'
permalink: "/de/posts/control-who-builds-agents-in-copilot-studio-environments-dlp-and-7340ed14/"
translation_url: "/en/posts/control-who-builds-agents-in-copilot-studio-environments-dlp-and-7340ed14/"
source_url: https://rencore.com/en/blog/control-copilot-studio-agent-makers/
source_site_url: https://rencore.com/
source_title: How to control who builds agents in Copilot Studio
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Maximilian Götz
source_published_at: '2026-11-13'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Sollten wir Maker am Bauen von Agents in Copilot Studio hindern?
  answer: In den meisten Fällen nein, weil die Arbeit dann in unsichtbare Tools ausweicht.
    Bauen in verwalteten Umgebungen offen halten, Konnektoren begrenzen und pro Agent
    einen Owner benennen.
- question: Welche Einstellungen im Power Platform Admin Center begrenzen, worauf
    Copilot Studio Agents zugreifen?
  answer: DLP-Richtlinien legen fest, welche Konnektoren kombiniert werden dürfen,
    Umgebungen mit Sicherheitsgruppen steuern, wo Agents laufen, und Einstellungen
    zu Freigabe und Lizenz regeln, wer bauen und veröffentlichen kann.
- question: Wer besitzt einen Copilot Studio Agent, nachdem der Ersteller das Unternehmen
    verlassen hat?
  answer: Der Agent behält Zugriff auf Wissensquellen und Konnektoren, bis jemand
    anders entscheidet. Deshalb beim Erstellen einen Geschäftseigner erfassen und
    Ownership bei Austritten prüfen.
---

## TL;DR

Copilot Studio läuft auf Power Platform, daher kann jeder mit Lizenz für Apps und Flows auch Agents bauen, die über Konnektoren auf Unternehmensdaten zugreifen. Bestandsaufnahme aller Agents und Ersteller in jeder Umgebung, die Standardumgebung für persönliche Produktivität behalten, DLP-Richtlinien pro Umgebung setzen, pro Agent einen Ersteller und einen Geschäftseigner erfassen und Agents prüfen, die ohne Anmeldung veröffentlicht wurden oder 90 Tage ungenutzt sind.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Alle Agents mit Ersteller und Umgebung erfassen, auch in der Standardumgebung, in der die meisten lizenzierten Nutzer bauen können, und geschäftskritische Agents in eigene Umgebungen mit Sicherheitsgruppen und DLP-Richtlinien verschieben.
- Security/Compliance: Agents ohne Anmeldepflicht, mit breiter Freigabe oder 90 Tagen ungenutzt prüfen und nur bei sensiblen Datenquellen oder riskanten Aktionen hart einschränken.
- Leadership/Business: Neben dem Ersteller einen verantwortlichen Geschäftseigner pro Agent benennen, bei geschäftskritischen Agents einen zweiten Owner ergänzen und die Verantwortung bei Rollenwechseln oder Austritten neu bestätigen.
