---
title: 'Office Scripts und ALM in Power Automate: Script-IDs dynamisch mit Umgebungsvariablen
  ermitteln'
description: 'Power Automate Flows mit Office Scripts ALM-tauglich machen: Umgebungsvariablen
  für Site-URL und Scriptnamen, dazu SharePoint HTTP-Aufrufe, die driveId und scriptId
  zur Laufzeit ermitteln.'
date: '2026-12-08T16:47:39Z'
author: governance_editorial
lang: de
toc: false
tags:
- alm
- environments
- power-automate
content_type: curated_summary
curation_id: 2afbba1d790f079dd0fb0092
image:
  path: "/assets/img/curated/2afbba1d790f079dd0fb0092.png"
  alt: 'Governance-Karte: Hardcoded script IDs break the moment a flow moves environments.
    Resolve them at runtime instead.'
permalink: "/de/posts/office-scripts-and-alm-in-power-automate-resolve-script-ids-2afbba1d/"
translation_url: "/en/posts/office-scripts-and-alm-in-power-automate-resolve-script-ids-2afbba1d/"
source_url: https://veronicageek.com/2026/office-scripts-and-alm-in-power-automate/
source_site_url: https://veronicageek.com/
source_title: Office Scripts and ALM in Power Automate
source_name: Veronique's Blog
source_language: en
source_language_name: English
source_author: Veronique Lengelle
source_published_at: '2026-12-08'
source_type: article
faq:
- question: Wie setze ich den Script-Parameter der Aktion Run a script in Power Automate
    dynamisch?
  answer: Ermittle die ID des Scripts zur Laufzeit über eine SharePoint HTTP-Anfrage
    und referenziere diesen Ausgabewert in der Aktion. Ein vorheriger Testlauf oder
    manuelles Kopieren der ID entfällt.
- question: Welche Umgebungsvariablen brauche ich, wenn ein Flow ein Excel-Script
    per Office Scripts ausführt?
  answer: Lege die Site-URL und den Scriptnamen samt Dateiendung an. Diese beiden
    Werte steuern die dynamische Ermittlung von Bibliothek und Script.
- question: Wie finde ich die driveId einer SharePoint-Dokumentbibliothek in einem
    Flow heraus?
  answer: Führe eine HTTP-Anfrage an SharePoint aus, die alle driveIds der Bibliotheken
    liefert, und filtere das Ergebnis mit einem Filter-Array nach dem Namen deiner
    Bibliothek.
animation:
  video: /assets/img/animations/2afbba1d790f079dd0fb0092-de.mp4
  poster: /assets/img/animations/2afbba1d790f079dd0fb0092-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Power Automate Flow nutzt Umgebungsvariablen fuer Site-URL und Scriptname, ruft SharePoint fuer driveId und scriptId auf und uebergibt dann die scriptId an Run a script."
---

## TL;DR

Flows mit Office Scripts gehören in eine Solution mit zwei Umgebungsvariablen: Site-URL und Scriptname samt Dateiendung. Zwei SharePoint HTTP-Aufrufe ermitteln dann zur Laufzeit die driveId der Dokumentbibliothek und die scriptId, welche die Aktion Run a script dynamisch erhält. Feste IDs entfallen, sodass Deployments zwischen Umgebungen ohne vorherigen Testlauf des Flows funktionieren.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Maker: Lege Flows mit Office Scripts in eine Solution und ergänze Umgebungsvariablen für die Site-URL und den Scriptnamen samt Dateiendung. Zwei SharePoint HTTP-Aufrufe plus ein Filter-Array ermitteln dann zur Laufzeit driveId und scriptId, sodass kein hart kodierter Identifier mit deinem Flow mitreist.
- Admins/CoE: Verankert dieses Muster in euren ALM-Standards und Reviews, denn dynamische Lookups erlauben Deployments zwischen Umgebungen, ohne dass jemand den Flow vorher nur zum Erfassen der ID ausführen muss.
