---
title: 'Power Platform Komponentenbibliotheken: Wiederverwendbare UI über Canvas Apps
  standardisieren'
description: 'Zentrale Komponentenbibliotheken bündeln wiederverwendbare Canvas App
  Steuerelemente: Versionierung, getrenntes Speichern und Veröffentlichen, ALM über
  Dataverse Solutions, klare Verantwortung.'
date: '2026-12-19T13:31:09Z'
author: governance_editorial
lang: de
toc: false
tags:
- alm
- governance
- power-apps
- environments
- ownership
content_type: curated_summary
curation_id: 3a2739ffd808c2304cfa32c2
image:
  path: "/assets/img/curated/3a2739ffd808c2304cfa32c2.png"
  alt: 'Governance-Karte: Standardize what is shared, isolate what is app-specific,
    and manage component changes like app releases.'
permalink: "/de/posts/power-platform-component-libraries-standardize-reusable-ui-across-3a2739ff/"
translation_url: "/en/posts/power-platform-component-libraries-standardize-reusable-ui-across-3a2739ff/"
source_url: https://softchief.com/power-platform-component-libraries-canvas-apps/
source_site_url: https://softchief.com/
source_title: 'Power Platform Component Libraries: How to Standardize Reusable UI
  Components Across Canvas Apps'
source_name: Softchief Technologies
source_language: en
source_language_name: English
source_author: Softchief Author
source_published_at: '2026-12-19'
source_type: article
faq:
- question: Unterstützen Power Apps Komponentenbibliotheken PCF Codekomponenten oder
    Power Automate Flows?
  answer: Nein, Komponentenbibliotheken unterstützen keine PCF Codekomponenten, und
    Power Automate Flows lassen sich nicht direkt in Komponenten einer Bibliothek
    hinzufügen oder ausführen.
- question: Bekommen Canvas Apps automatisch Updates aus einer veröffentlichten Komponentenbibliothek?
  answer: Nein, Maker abhängiger Apps werden benachrichtigt, wenn Updates verfügbar
    sind, und müssen die Änderungen selbst in Power Apps Studio prüfen und übernehmen.
- question: Wie verschiebe ich eine Power Apps Komponentenbibliothek in die Produktivumgebung?
  answer: Packen Sie die Bibliothek samt abhängiger Canvas Apps in Dataverse Solutions
    und deployen Sie sie über Entwicklungs-, Test- und Produktivumgebungen.
animation:
  video: /assets/img/animations/3a2739ffd808c2304cfa32c2-de.mp4
  poster: /assets/img/animations/3a2739ffd808c2304cfa32c2-de.poster.webp
  width: 800
  height: 450
  alt: "Die Animation zeigt, wie eine Aenderung an der Komponentenbibliothek gespeichert, dann als Version veroeffentlicht und danach von abhaengigen Canvas Apps in Power Apps Studio geprueft und uebernommen wird."
---

## TL;DR

Power Apps Komponentenbibliotheken halten wiederverwendbare Canvas App Steuerelemente in einem zentralen Repository statt in Kopien pro App. Konsumierende Apps werden benachrichtigt, wenn eine veröffentlichte Bibliotheksversion vorliegt, denn Speichern und Veröffentlichen sind getrennte Schritte. Komponentenbibliotheken unterstützen keine PCF Codekomponenten oder eingebettete Power Automate Flows, und Bibliotheken samt abhängiger Apps werden über Dataverse Solutions zwischen Umgebungen verschoben.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Komponenten mit klar definierten Eingabe- und Ausgabeeigenschaften bauen, Geschäftslogik in der Host App lassen und daran denken, dass eine nur gespeicherte Änderung erst nach dem Veröffentlichen und der Übernahme durch die Apps ankommt.
- Admins/CoE: Namensstandards, Eigentum, Versionsdokumentation und Freigabeschritte festlegen, bevor die Bibliothek zur Abhängigkeit wird, einen Komponentenkatalog pflegen und Bibliothek samt abhängiger Apps als Dataverse Solutions zwischen Umgebungen verschieben.
- Leadership/Business: Eine gemeinsame Komponentengrundlage statt Neubau identischer Steuerelemente pro App unterstützen, um Wartungsaufwand zu senken und die Nutzererfahrung im wachsenden App Portfolio konsistent zu halten.
