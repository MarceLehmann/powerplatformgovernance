---
title: 'Purview schützt Daten, nicht Arbeitsbereiche: Governance-Lücken finden und
  schließen'
description: Purview-Funktionen in fünf Schritten pro Dienst und Lizenz kartieren,
  Lücken bei Besitz, Lebenszyklus und Reviews finden und jede Lücke einer benannten
  Person zuweisen.
date: '2026-12-24T05:01:16Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- security
- compliance
- dlp
- ownership
content_type: curated_summary
curation_id: 73702270c683e9f95b3dd227
image:
  path: "/assets/img/curated/73702270c683e9f95b3dd227.png"
  alt: 'Governance-Karte: Purview protects the data. It does not decide who owns the
    site or when it retires.'
permalink: "/de/posts/purview-protects-the-data-not-the-workspace-find-your-governance-gaps-73702270/"
translation_url: "/en/posts/purview-protects-the-data-not-the-workspace-find-your-governance-gaps-73702270/"
source_url: https://rencore.com/en/blog/map-microsoft-purview-coverage/
source_site_url: https://rencore.com/
source_title: How to see what Microsoft Purview covers and where it stops
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Sven Seidenberg
source_published_at: '2026-12-11'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Zeigt Microsoft Purview, wem eine SharePoint-Site oder ein Team gehört?
  answer: Nein. Purview arbeitet am Inhalt, also Bezeichnungen, Datenverlustverhinderung
    und Aufbewahrung. Site-Besitz, ob sie noch gebraucht wird und was beim Weggang
    des Besitzers passiert, bleiben Aufgaben der Arbeitsbereichsebene.
- question: Reicht DSPM für AI, um unseren Tenant auf Copilot vorzubereiten?
  answer: Es ist ein guter Anfang, aber nicht das Ende. DSPM für AI findet vertrauliche
    Daten und Oversharing-Risiken; jemand muss dennoch breite Gruppen entfernen, verwaiste
    Sites archivieren und Besitzer benennen.
- question: Wie oft müssen wir prüfen, welche Dienste Microsoft Purview abdeckt?
  answer: Wann immer sich Lizenzen oder Dienste ändern, mindestens einmal jährlich,
    denn neue Purview-Funktionen, Copilot-Features und Agententypen verändern die
    Abdeckung. Datieren Sie die Karte und benennen Sie deren Verwalter.
---

## TL;DR

Purview deckt Vertraulichkeitsbezeichnungen, Verhinderung von Datenverlust, Aufbewahrung, Audit und DSPM für AI ab, doch die Abdeckung variiert je nach Dienst, Lizenz und Cloud. Fünf Schritte kartieren jede Funktion gegen SharePoint, Teams, OneDrive, Entra ID und Copilot, markieren Zellen als abgedeckt, teilweise abgedeckt oder leer und weisen jeder Lücke eine benannte Person zu: Arbeitsbereichsbesitzer, Lebenszyklus, Zugriffsreviews, Agenteninventar. Karte aktualisieren, wenn Lizenzen oder Dienste sich ändern.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Bauen Sie die Abdeckungstabelle pro Dienst und Lizenz, benennen Sie für jede leere Zelle eine Person, von Site-Besitzern bis zum Agenteninventar, und aktualisieren Sie die Karte bei Lizenz- oder Dienständerungen, datiert und mit verantwortlicher Person.
- Security/Compliance: Eine aktivierte, aber nicht konfigurierte Funktion ist keine Abdeckung; markieren Sie Zellen als teilweise abgedeckt, wo Bezeichnungen existieren, aber nicht als Standard gelten, und bewahren Sie Nachweise für Audits auf.
- Leadership/Business: Ohne Besitzer laufen die konfigurierten Kontrollen zwar weiter, doch niemand entscheidet, ob eine Site noch gebraucht wird oder wer hineingehört; planen Sie die Arbeitsbereichsebene neben den Datentools ein.
