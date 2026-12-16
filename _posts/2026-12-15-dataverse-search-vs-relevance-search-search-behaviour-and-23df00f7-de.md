---
title: 'Dataverse Search vs. Relevance Search: Suchverhalten und Konfiguration verstehen'
description: Dataverse Search ist der aktuelle Name der früheren Relevance Search.
  Warum Datensätze fehlen, wenn Umgebungseinstellung, Suchindex oder Quick Find-Ansicht
  falsch konfiguriert sind.
date: '2026-12-15T19:31:21Z'
author: governance_editorial
lang: de
toc: false
tags:
- dataverse
- power-apps
- environments
content_type: curated_summary
curation_id: 23df00f71e5877f056bb10a1
image:
  path: "/assets/img/curated/23df00f71e5877f056bb10a1.png"
  alt: 'Governance-Karte: When search cannot find a record, the index configuration
    is the first suspect, not the data.'
permalink: "/de/posts/dataverse-search-vs-relevance-search-search-behaviour-and-23df00f7/"
translation_url: "/en/posts/dataverse-search-vs-relevance-search-search-behaviour-and-23df00f7/"
source_url: https://softchief.com/dataverse-search-vs-relevance-search/
source_site_url: https://softchief.com/
source_title: 'Dataverse Search vs Relevance Search: Understanding Search Behaviour
  and Configuration for Business Users'
source_name: Softchief Blog
source_language: en
source_language_name: English
source_author: Softchief Author
source_published_at: '2026-12-15'
source_type: article
faq:
- question: Wie aktiviere ich Dataverse Search für eine Umgebung?
  answer: Im Power Platform Admin Center die Umgebung öffnen, unter Einstellungen,
    Produkt, Funktionen zu Dataverse Search gehen, die Optionen für Indexierung und
    globale Suche prüfen und speichern.
- question: Warum findet Quick Find einen Datensatz nicht, den die globale Suche zeigt?
  answer: Dataverse Search findet jeden Begriff in durchsuchbaren Spalten, Quick Find
    verlangt alle Begriffe in einer einzigen Spalte, daher können die Ergebnisse abweichen.
- question: Warum erscheint meine benutzerdefinierte Tabelle nicht in der Dataverse
    Suche?
  answer: Möglicherweise fehlt die Tabelle im Suchindex, Track changes oder Appear
    in search results ist deaktiviert, oder der Quick Find-Ansicht fehlen die passenden
    Suchspalten.
animation:
  video: /assets/img/animations/23df00f71e5877f056bb10a1-de.mp4
  poster: /assets/img/animations/23df00f71e5877f056bb10a1-de.poster.webp
  width: 800
  height: 450
  alt: "Die Abfolge zeigt: Umgebung im Power Platform Admin Center oeffnen, zu Einstellungen, Produkt, Funktionen, Dataverse Search gehen, Indexierung und globale Suchleiste pruefen und speichern."
---

## TL;DR

Dataverse Search heißt die frühere Relevance Search, kein eigenes zweites Suchmodul. Sie findet jeden Suchbegriff in durchsuchbaren Spalten mehrerer Tabellen, während Quick Find alle Begriffe in einer Spalte verlangt. Datensätze erscheinen nur, wenn die Umgebungsfunktion aktiv ist, die Tabelle im Suchindex steht und die Quick Find-Ansicht die passenden Spalten enthält.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Dataverse Search im Power Platform Admin Center aktivieren, KI-Indexierung und globale Suche als getrennte Umgebungseinstellungen behandeln, eigene Tabellen über Manage search index aufnehmen und Track changes sowie Appear in search results prüfen.
- Makers: Quick Find-Ansichten aktuell halten, denn Spalten zum Suchen bestimmen den Index, angezeigte Spalten die Treffer und Filterkriterien die qualifizierten Datensätze.
- Leadership/Business: Bei fehlenden Treffern die Register der einzelnen Tabellen prüfen, mit Facets wie Besitzer oder Geändert am eingrenzen und exakte Begriffe in Anführungszeichen setzen.
- Security/Compliance: Sicherheitsrollen greifen auch in der Suche, ein fehlender Datensatz kann also ein Berechtigungsproblem sein.
