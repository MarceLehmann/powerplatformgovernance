---
title: 'Dataverse Change Tracking: Inkrementelle Synchronisierung und die nicht umkehrbare
  Tabellen-Einstellung'
description: Change Tracking liefert externen Anwendungen nur neue, geänderte und
  gelöschte Datensätze per Web-API-Delta-Link. Die Tabellen-Einstellung ist danach
  nicht mehr umkehrbar.
date: '2026-12-14T13:19:11Z'
author: governance_editorial
lang: de
toc: false
tags:
- dataverse
- power-apps
- environments
content_type: curated_summary
curation_id: 4be2458ca0fc8d087c50a8d0
image:
  path: "/assets/img/curated/4be2458ca0fc8d087c50a8d0.png"
  alt: 'Governance-Karte: Change tracking is a one-way door. Once enabled on a Dataverse
    table, it cannot be disabled.'
permalink: "/de/posts/dataverse-change-tracking-incremental-sync-and-the-setting-you-cannot-4be2458c/"
translation_url: "/en/posts/dataverse-change-tracking-incremental-sync-and-the-setting-you-cannot-4be2458c/"
source_url: https://softchief.com/dataverse-change-tracking-incremental-sync/
source_site_url: https://softchief.com/
source_title: 'Dataverse Change Tracking: How to Capture Incremental Data Changes
  for External Applications'
source_name: Softchief Technologies
source_language: en
source_language_name: English
source_author: Softchief
source_published_at: '2026-12-14'
source_type: article
faq:
- question: Kann man Change Tracking für eine Dataverse-Tabelle wieder ausschalten,
    nachdem es aktiviert wurde?
  answer: Nein. Laut Microsoft ist die Einstellung nach der Aktivierung nicht mehr
    rückgängig zu machen, deshalb sind Integration und Tabellen-Eignung vor dem Produktiveinsatz
    zu prüfen.
- question: Wie lade ich nur geänderte Datensätze aus Dataverse in ein externes System?
  answer: Ergänzen Sie bei der ersten Web-API-Anfrage den Header Prefer odata.track-changes
    und rufen Sie danach den gelieferten Delta-Link auf, um nur neue, geänderte und
    gelöschte Datensätze zu erhalten.
- question: Woran erkenne ich gelöschte Datensätze in den Daten, die Dataverse an
    ein externes System sendet?
  answer: Gelöschte Datensätze erscheinen als deleted-entity Objekt mit Datensatz-ID
    und dem Grund deleted; das empfangende System muss daraus eine Löschung oder Soft-Löschung
    umsetzen.
animation:
  video: /assets/img/animations/4be2458ca0fc8d087c50a8d0-de.mp4
  poster: /assets/img/animations/4be2458ca0fc8d087c50a8d0-de.poster.webp
  width: 800
  height: 450
  alt: "Die Abfolge zeigt den Dataverse Change Tracking Ablauf: Eignung pruefen, Track changes aktivieren, mit odata.track-changes anfragen, Delta-Link speichern und den Pruefpunkt erst nach Commit fortschreiben."
---

## TL;DR

Dataverse Change Tracking liefert externen Anwendungen nur die seit der letzten Synchronisierung erstellten, aktualisierten oder gelöschten Datensätze statt des gesamten Datenbestands. Die Funktion wird pro Tabelle in Power Apps aktiviert, die Eignung über die verwaltete Eigenschaft CanChangeTrackingBeEnabled geprüft, Änderungen mit dem Header odata.track-changes angefordert, der Delta-Link gespeichert und der Prüfpunkt erst fortgeschrieben, wenn die externe Datenbank die Änderungen committed hat.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Track changes in den erweiterten Optionen der Tabelle in Power Apps aktivieren, Antworten mit $select auf die benötigten Spalten begrenzen und deleted-entity Objekte in Delta-Antworten als Löschungen im Zielsystem umsetzen.
- Admins/CoE: Tabellen-Eignung und Integrationsdesign prüfen, bevor Change Tracking in der Produktivumgebung aktiviert wird, denn die Einstellung ist nicht umkehrbar und vollständige Abfragen verschwenden API-Kapazität.
- Security/Compliance: Den Synchronisierungsdienst mit Microsoft Entra ID Authentifizierung über MSAL und einer sicher konfigurierten Anwendungsidentität betreiben und Delta-Links als opake Werte behandeln, ohne sie zu verändern oder zu dekodieren.
