---
title: 'Zombie-Flows automatisch bereinigen: Admin-Flow mit Probelauf zuerst'
description: Ein Admin-Flow liest den Flow-Inventar seitenweise, filtert deaktivierte
  Flows nach Alter und Präfix, protokolliert einen Probelauf und löscht freigegebene
  Kandidaten mit Remove Flow as Admin.
date: '2026-12-18T07:31:16Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- power-automate
- environments
content_type: curated_summary
curation_id: b05a81ac37f9799fd7487dd3
image:
  path: "/assets/img/curated/b05a81ac37f9799fd7487dd3.png"
  alt: 'Governance-Karte: Turned off is not the same as unused. Sweep zombie flows
    with a dry run first.'
permalink: "/de/posts/clean-up-zombie-flows-automatically-with-an-admin-flow-and-a-dry-run-b05a81ac/"
translation_url: "/en/posts/clean-up-zombie-flows-automatically-with-an-admin-flow-and-a-dry-run-b05a81ac/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-198-zombie-flows-cleanup-admin-flow/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 198: 'Clean Up Zombie Flows Automatically (with a
  Dry Run First)'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-18'
source_type: article
faq:
- question: Wie finde und lösche ich deaktivierte Power Automate Flows mit einem Admin-Flow?
  answer: Query Power Platform resources im Konnektor Power Platform for Admins V2
    liefert das Cloud-Flow-Inventar mit Status und Datum der letzten Änderung, seitenweise
    über ein SkipToken.
- question: Wie viele API-Aufrufe pro Minute erlaubt der Power Automate for Admins
    Konnektor?
  answer: Er dokumentiert 100 API-Aufrufe pro Verbindung pro 60 Sekunden, deshalb
    verzögert der Aufräum-Flow jede Löschung; der separate Power Automate Management
    Konnektor erlaubt nur 5 pro 60 Sekunden.
- question: Kann ein gelöschter Power Automate Flow nach dem Admin-Aufräumlauf wiederhergestellt
    werden?
  answer: Nein. Der Aufräumlauf behält kein Archiv und keine Kopie der gelöschten
    Flows, deshalb exportiert oder sichert jeden Flow, der noch gebraucht werden könnte,
    bevor ihr dryRun auf false stellt.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/b05a81ac37f9799fd7487dd3-de.mp4
  poster: /assets/img/animations/b05a81ac37f9799fd7487dd3-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Power Automate Admin-Flow liest das Cloud-Flow-Inventar seitenweise, filtert deaktivierte Flows nach Alter und Praefix, protokolliert einen Probelauf und loescht dann freigegebene Kandidaten."
---

## TL;DR

Ein Power Automate Admin-Flow liest das Cloud-Flow-Inventar seitenweise über Query Power Platform resources, filtert deaktivierte Flows, die N Tage unangetastet blieben und in freigegebenen Umgebungen liegen, und schreibt zuerst einen Probelauf mit Kandidatenliste. Der Live-Lauf löscht nur freigegebene Kandidaten mit Remove Flow as Admin bei Concurrency 1 und Verzögerung. Ein Dev-Test las 4 Seiten und 8 Flows, fand 3 Kandidaten und löschte genau diese.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Startet den Aufräum-Flow mit Probelauf, prüft die Kandidatenliste, sichert oder exportiert jeden Flow, der noch gebraucht werden könnte, und gebt ihn erst danach für den Live-Lauf frei, denn gelöscht wird ohne Archiv endgültig.
- Security/Compliance: Beschränkt den Trigger auf bestimmte Admin-Konten, denn bei Anyone kann jeder mit der URL dryRun auf false setzen, und legt Live-Löschungen in Produktivumgebungen in ein vereinbartes Wartungsfenster.
- Makers: Ein deaktivierter Flow wird nach Ablauf der Frist zum Löschkandidaten, deshalb exportiert oder sichert alles, was noch gebraucht wird, vor dem Aufräumlauf.
