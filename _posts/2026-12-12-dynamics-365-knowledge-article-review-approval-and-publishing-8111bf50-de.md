---
title: 'Wissensartikel in Dynamics 365: Review-, Freigabe- und Veröffentlichungs-Workflows'
description: So lassen sich Review- und mehrstufige Freigaben für Dynamics 365 Wissensartikel
  mit Power Automate, Sicherheitsrollen und Dataverse-Prüfung aufbauen.
date: '2026-12-12T07:14:11Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- security
- compliance
- dataverse
- power-automate
content_type: curated_summary
curation_id: 8111bf503688d686214a5a62
image:
  path: "/assets/img/curated/8111bf503688d686214a5a62.png"
  alt: 'Governance-Karte: An approval workflow only holds if publishing rights are
    locked down. A hidden button is not a security control.'
permalink: "/de/posts/dynamics-365-knowledge-article-review-approval-and-publishing-8111bf50/"
translation_url: "/en/posts/dynamics-365-knowledge-article-review-approval-and-publishing-8111bf50/"
source_url: https://softchief.com/dynamics-365-customer-service-knowledge-article-workflow/
source_site_url: https://softchief.com/
source_title: 'Dynamics 365 Customer Service Knowledge Management: Article Review,
  Approval, and Publishing Workflows'
source_name: Softchief Technologies
source_language: en
source_language_name: English
source_author: Softchief Author
source_published_at: '2026-12-12'
source_type: article
faq:
- question: Welcher Dataverse-Trigger startet einen Freigabefluss, wenn ein Wissensartikel
    zur Prüfung eingereicht wird?
  answer: Der Trigger When a row is added, modified or deleted auf der Tabelle Knowledge
    Article, gefiltert so, dass er nur beim Wechsel des Status auf Needs Review auslöst.
- question: Welche Berechtigungen braucht ein Benutzer, um Wissensartikel in Dynamics
    365 Customer Service zu veröffentlichen?
  answer: Dafür sind Publish- und Update-Berechtigungen auf dem Datensatztyp Knowledge
    Article erforderlich; Sicherheitsrollen sollten sie auf autorisierte Herausgeber
    beschränken.
- question: Kann ich für neue Entwicklungen noch die Entität KBArticle für Wissensmanagement
    verwenden?
  answer: Nein, KBArticle, KBArticleTemplate und KBArticleComment sind veraltet. Bauen
    Sie auf der Tabelle KnowledgeArticle auf, die Versionen, Übersetzungen und den
    ganzen Lebenszyklus unterstützt.
animation:
  video: /assets/img/animations/8111bf503688d686214a5a62-de.mp4
  poster: /assets/img/animations/8111bf503688d686214a5a62-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Ablauf mit fuenf Schritten zeigt, wie ein Wissensartikel in Dynamics 365 Customer Service durch Draft, Review, Approved, Published und Expired laeuft."
---

## TL;DR

Dynamics 365 Customer Service führt Wissensartikel über die Phasen Draft, Review, Approved, Published und Expired, gesteuert durch einen Geschäftsprozessfluss auf der Dataverse-Tabelle KnowledgeArticle. Prüfer kontrollieren Inhalt und Compliance, Power Automate kann Freigaben beim Wechsel auf Needs Review starten, und zum Veröffentlichen sind Publish- und Update-Rechte nötig, weil ein Geschäftsprozessfluss die serverseitige Autorisierung nie ersetzt.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Publish- und Update-Rechte nur einer eigenen Herausgeber-Rolle geben, denn ein Geschäftsprozessfluss oder ausgeblendete Schaltflächen ersetzen die serverseitige Dataverse-Autorisierung nicht.
- Makers: Power Automate-Freigaben beim Statuswechsel auf Needs Review auf der Tabelle KnowledgeArticle auslösen und Trigger-Bedingungen sowie Idempotenzprüfungen einbauen, damit doppelte Updates keine doppelten Freigaben erzeugen.
- Security/Compliance: Mehrstufige Freigaben mit einer eigenen Compliance-Prüfstufe nutzen und die Dataverse-Prüfung auf der Tabelle KnowledgeArticle aktivieren, um festzuhalten, wer was freigegeben und veröffentlicht hat.
- Leadership/Business: Artikel in Prüfung und die durchschnittliche Freigabedauer in Views oder Power BI-Dashboards beobachten, um Engpässe zu erkennen, bevor sie den Support verlangsamen.
