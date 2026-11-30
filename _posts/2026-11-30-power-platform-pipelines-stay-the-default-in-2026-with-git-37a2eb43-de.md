---
title: Power Platform Pipelines bleiben Standard 2026, Git-Integration und GitHub
  Actions weiten den Weg aus
description: 'Karl-Johan Spiik aktualisiert seine Regel aus 2025: Git-Integration
  hebt das Limit einer Entwicklerumgebung, GitHub Actions sind gleichwertig, und verwaltete
  Umgebungen verschieben die Lizenzkosten.'
date: '2026-11-30T10:43:16Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- alm
- environments
content_type: curated_summary
curation_id: 37a2eb439324b35920770761
image:
  path: "/assets/img/curated/37a2eb439324b35920770761.png"
  alt: 'Governance-Karte: The second developer no longer pushes you off Pipelines.
    The second tenant does.'
permalink: "/de/posts/power-platform-pipelines-stay-the-default-in-2026-with-git-37a2eb43/"
translation_url: "/en/posts/power-platform-pipelines-stay-the-default-in-2026-with-git-37a2eb43/"
source_url: https://www.karlex.fi/power-platform-pipelines-azure-devops-or-github-actions-my-2025-answer-needs-an-update/
source_site_url: https://www.karlex.fi/
source_title: Power Platform Pipelines, Azure DevOps or GitHub Actions? My 2025 answer
  needs an update
source_name: Karlex
source_language: en
source_language_name: English
source_author: Karl-Johan Spiik
source_published_at: '2026-11-30'
source_type: article
faq:
- question: Kann Power Platform Pipelines in einen anderen Mandanten bereitstellen?
  answer: Nein. Pipelines unterstützen keine mandantenübergreifende Bereitstellung,
    Microsoft empfiehlt Azure DevOps oder GitHub Actions, und Git-Integration unterstützt
    mandantenübergreifende Workloads ebenfalls nicht.
- question: Müssen Entwicklungsumgebungen bei der Git-Integration von Power Platform
    verwaltet sein?
  answer: Ja. Verwaltete Umgebungen sind laut Microsoft unabhängig vom Umgebungstyp
    erforderlich, darum werden Entwicklungsumgebungen verwaltet und alle Nutzer müssen
    die Lizenzanforderungen erfüllen.
- question: Ist der ALM Accelerator für Power Platform abgekündigt?
  answer: Ja. Die Dokumentation trägt auf jeder Seite einen Abkündigungshinweis, und
    als Nachfolger gelten Pipelines mit Quellcodeintegration oder Erweiterungen.
animation:
  video: /assets/img/animations/37a2eb439324b35920770761-de.mp4
  poster: /assets/img/animations/37a2eb439324b35920770761-de.poster.webp
  width: 800
  height: 450
  alt: "Ablauf mit Entwicklungsumgebungen an einem Git-Repository, Pipelines zum Weiterbefördern der verwalteten Loesung und mandantenuebergreifenden Lieferungen mit GitHub Actions oder Azure DevOps."
---

## TL;DR

Die Regel von 2025, Entwicklerumgebungen zu zählen, entscheidet nicht mehr über das ALM-Werkzeug. Git-Integration erlaubt mehreren Entwicklern die Zusammenarbeit über separate Entwicklungsumgebungen mit einem gemeinsamen Repository, während Pipelines die verwaltete Lösung weiterbefördern. GitHub Actions entsprechen den Azure DevOps Build Tools. Pipelines bleiben Standard, ausser bei einem Mandantenwechsel, und Git-Integration macht Entwicklungsumgebungen zu verwalteten Umgebungen mit Lizenzanforderungen.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Maker: Eine zweite Entwicklerkraft zwingt nicht mehr zu Azure DevOps. Entwicklungsumgebungen an ein gemeinsames Git-Repository anbinden und Pipelines die verwaltete Lösung befördern lassen.
- Admins/CoE: Seit Oktober 2026 wird eine Bereitstellung auf ein nicht verwaltetes Ziel gemeldet und nach 30 Tagen blockiert, eine Verlängerung ist möglich. Git-Integration macht auch Entwicklungsumgebungen zu verwalteten Umgebungen.
- Führung/Business: Die Lizenzkosten für verwaltete Entwicklungsumgebungen vor der Architekturentscheidung ansprechen. Für mandantenübergreifende Lieferungen bleiben Azure DevOps oder GitHub Actions nötig.
