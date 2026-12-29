---
title: 'Claude 5.6 in Copilot, Copilot Studio, Foundry und GitHub: vier Oberflächen,
  vier Datenregeln'
description: Claude Opus 5.6 und Sonnet 5.6 laufen in Copilot, Copilot Studio, Foundry
  und GitHub unter unterschiedlichen Datenschutzbedingungen. Modellaktivierung wird
  zum gesteuerten Change.
date: '2026-12-29T07:31:06Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- compliance
- security
- copilot-studio
- environments
content_type: curated_summary
curation_id: 00e5a3e6699e2be59fd869cc
image:
  path: "/assets/img/curated/00e5a3e6699e2be59fd869cc.png"
  alt: 'Governance-Karte: The model picker is no longer a quality choice. Every model
    name carries its own data terms.'
permalink: "/de/posts/claude-5-6-in-copilot-copilot-studio-foundry-and-github-four-surfaces-00e5a3e6/"
translation_url: "/en/posts/claude-5-6-in-copilot-copilot-studio-foundry-and-github-four-surfaces-00e5a3e6/"
source_url: https://holgerimbery.blog/claude-5-6-copilot-foundry-github-data-retention
source_site_url: https://holgerimbery.blog/
source_title: 'One Model Family, Four Sets of Rules: What Claude 5.6 in Copilot, Foundry
  and GitHub Means for Your Data'
source_name: Holger Imbery Blog
source_language: en
source_language_name: English
source_author: Holger Imbery
source_published_at: '2026-12-29'
source_type: article
faq:
- question: Welche Datenschutzbedingungen gelten für Claude Sonnet 5.6 in Microsoft
    365 Copilot?
  answer: Anthropic ist Subprozessor und behält keine Daten. Microsoft bleibt Verantwortlicher,
    und die bestehenden Microsoft-Vertragsbedingungen gelten weiter.
- question: Wie ist die Datenrückhaltung für Claude Opus 5.6 in GitHub Copilot geregelt?
  answer: Rückhaltung gilt standardmässig für Anthropics Sicherheitsklassifizierer.
    Berechtigte Unternehmen erhalten Zero Data Retention, alle anderen brauchen eine
    Admin-Prüfung des Hinweises vor der Aktivierung.
- question: Erbt ein Copilot-Studio-Agent mit Claude Opus 5.6 die Retention-Entscheidung
    der Organisation?
  answer: Ja. Der Agent erbt die Einwilligung zur Rückhaltung für jede Unterhaltung,
    deshalb sollte der Agent-Owner die Bedingungen dokumentieren und abzeichnen.
---

## TL;DR

Claude Opus 5.6 und Sonnet 5.6 laufen in Microsoft 365 Copilot, Copilot Studio, Foundry und GitHub Copilot unter unterschiedlichen Datenschutzbedingungen. Sonnet 5.6 nutzt Anthropic als Subprozessor unter der Microsoft-DPA. Opus 5.6 braucht für nicht berechtigte Organisationen eine ausdrückliche Zustimmung zur Datenrückhaltung (Retention). GitHub verlangt für Opus standardmässig Rückhaltung, mit Zero Data Retention für berechtigte Unternehmen. Die Aktivierung eines Modells wird zum gesteuerten Change mit Datenschutz-Freigabe.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Klären Sie die Berechtigung für Opus 5.6 in Microsoft Copilot und GitHub Copilot getrennt und führen Sie alle drei Aktivierungsschalter durch eine gemeinsame Prüfung mit demselben Datenschutzkontakt.
- Security/Compliance: Behandeln Sie die Retention-Zustimmung als Datenschutzentscheidung und prüfen Sie Verarbeitungsverzeichnis, Datenschutz-Folgenabschätzung, Betriebsvereinbarung und interne Vorgaben zu zugelassenen Tools vor der Freigabe.
- Makers: Dokumentieren Sie, welches Modell ein Copilot-Studio-Agent nutzt und warum, denn ein Opus-Agent erbt die Retention-Entscheidung für jede Unterhaltung.
- Leadership/Business: Planen Sie zwei Kostenmessstellen ein, GitHub-Nutzungsabrechnung und Copilot Credits, und stellen Sie sicher, dass das FinOps-Reporting beide abdeckt.
