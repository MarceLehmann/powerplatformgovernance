---
title: Datenrichtlinien für Power Apps und Power Automate festlegen
description: Connectoren in Geschäftlich, Nicht geschäftlich und blockiert sortieren,
  mandantenweite Richtlinie als Basis, strengste Regeln für die Standardumgebung,
  Auswirkungen vorher testen.
date: '2026-12-24T05:01:20Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- dlp
- environments
- power-apps
- power-automate
content_type: curated_summary
curation_id: fdf2272a8457304be734e817
image:
  path: "/assets/img/curated/fdf2272a8457304be734e817.png"
  alt: 'Governance-Karte: A data policy decides which connectors an app may combine.
    Check what it suspends before you assign it.'
permalink: "/de/posts/setting-data-policies-for-power-apps-and-power-automate-fdf2272a/"
translation_url: "/en/posts/setting-data-policies-for-power-apps-and-power-automate-fdf2272a/"
source_url: https://rencore.com/en/blog/set-power-platform-data-policies/
source_site_url: https://rencore.com/
source_title: How to set data policies for Power Apps and Power Automate
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Torsten Mandelkow
source_published_at: '2026-12-08'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Was passiert mit meinen Flows, wenn ich eine neue Power Platform-Datenrichtlinie
    zuweise?
  answer: Ein Flow, der gegen die neue Richtlinie verstösst, lässt sich zwar speichern,
    wird aber als angehalten markiert und läuft nicht mehr. Prüfe betroffene Flows
    vorher und informiere die Owner.
- question: Wie unterscheiden sich Power Platform-Datenrichtlinien von Microsoft Purview
    DLP-Richtlinien?
  answer: Purview-DLP durchsucht sensible Inhalte an Microsoft 365-Speicherorten,
    während Power Platform-Datenrichtlinien steuern, welche Connectoren eine App oder
    ein Flow kombinieren darf.
- question: Ergänzen oder ersetzen Richtlinien auf Umgebungsebene die mandantenweite
    Datenrichtlinie in Power Platform?
  answer: Sie ergänzen nur zusätzliche Regeln für eine Umgebung. Gelten mehrere Richtlinien,
    gewinnt die restriktivste Kombination.
animation:
  video: /assets/img/animations/fdf2272a8457304be734e817-de.mp4
  poster: /assets/img/animations/fdf2272a8457304be734e817-de.poster.webp
  width: 800
  height: 450
  alt: "Eine Abfolge in vier Schritten zeigt Power Platform-Datenrichtlinien: Connectoren sortieren, mandantenweite Basis festlegen, Standardumgebung verschärfen, dann betroffene Apps und Flows vor der Zuweisung pruefen."
---

## TL;DR

Power Platform-Datenrichtlinien sortieren Connectoren in die Gruppen Geschäftlich, Nicht geschäftlich und blockiert; Connectoren aus verschiedenen Gruppen lassen sich nicht in einer App oder einem Flow kombinieren. Lege eine mandantenweite Richtlinie als Basis fest, ergänze Umgebungsausnahmen, die sie nicht übersteuern können, schütze die Standardumgebung am strengsten, prüfe vor dem Zuweisen betroffene Apps und Flows und kontrolliere Ausnahmen quartalsweise.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Sortiere die Connectoren, auf die sich die Teams verlassen, lege eine mandantenweite Richtlinie als Basis fest und gebe der Standardumgebung die strengsten Regeln, weil dort jeder bauen kann.
- Makers: Prüfe vor einer Verschärfung, welche Apps und Flows die eingeschränkten Connectoren nutzen; ein Flow, der gegen die neue Richtlinie verstösst, wird angehalten und läuft erst wieder nach der Korrektur.
- Security/Compliance: Power Platform-Datenrichtlinien steuern Connectorkombinationen, keine Inhaltsprüfung; ergänze Purview-DLP, das den Inhalt selbst im Blick hat.
- Leadership/Business: Plane eine quartalsweise Kontrolle, damit jede Umgebungsausnahme einen geschäftlichen Grund behält und jede betroffene App und jeder Flow einen Owner hat.
