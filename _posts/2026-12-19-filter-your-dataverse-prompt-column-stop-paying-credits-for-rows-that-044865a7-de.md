---
title: 'Prompt-Spalte in Dataverse filtern: keine Credits für Datensätze ohne KI-Bedarf'
description: Eine Filterbedingung in der Prompt-Spalte sorgt dafür, dass die KI nur
  für passende Datensätze läuft. Status 2000 zeigt übersprungene Zeilen, den Credit-Verbrauch
  misst das Automation center.
date: '2026-12-19T07:31:06Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- dataverse
- power-apps
- power-automate
content_type: curated_summary
curation_id: '044865a7138c3654757ed1c1'
image:
  path: "/assets/img/curated/044865a7138c3654757ed1c1.png"
  alt: 'Governance-Karte: A prompt column runs on every change. A filter condition
    is the cheapest control you have.'
permalink: "/de/posts/filter-your-dataverse-prompt-column-stop-paying-credits-for-rows-that-044865a7/"
translation_url: "/en/posts/filter-your-dataverse-prompt-column-stop-paying-credits-for-rows-that-044865a7/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-199-prompt-column-filter-stop-burning-credits/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 199: 'Add a Filter to Your Prompt Column and Stop
  Burning Credits'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-18'
source_updated_at: '2026-12-18'
source_type: article
faq:
- question: Was bedeutet Status 2000 bei einer Prompt-Spalte in Dataverse?
  answer: Status 2000 heisst, dass der Prompt übersprungen wurde, weil der Datensatz
    die Filterbedingungen nicht erfüllt; es gab keinen KI-Aufruf und keinen Credit-Verbrauch.
- question: Berechnet eine Prompt-Spalte bestehende Datensätze neu, wenn ich den Prompt
    ändere?
  answer: Nein. Bestehende Datensätze werden nicht verarbeitet, Ausführung auf Abruf
    ist nicht unterstützt; der Prompt läuft erst wieder bei Neuerstellung oder Änderung
    einer Eingabespalte.
- question: Wo sehe ich, welche Credits eine Prompt-Spalte verbraucht hat?
  answer: Im Power Automate Automation center unter Monitor und AI Builder activity
    zeigt die Spalte Estimated consumption den Verbrauch pro Ausführung und ob AI
    Builder oder Copilot Credits genutzt wurden.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/044865a7138c3654757ed1c1-de.mp4
  poster: /assets/img/animations/044865a7138c3654757ed1c1-de.poster.webp
  width: 800
  height: 450
  alt: "Eine Dataverse Prompt-Spalte wird mit Apply filter gefiltert, unpassende Zeilen werden mit Status 2000 oder 2001 uebersprungen, und der Verbrauch wird im Automation center geprueft."
---

## TL;DR

Über Apply filter an der Tabellenvariablen fügt man einer Dataverse-Prompt-Spalte eine Filterbedingung hinzu, sodass der Prompt nur für passende Datensätze läuft, zum Beispiel Feedbackzeilen mit Freitext. Übersprungene Zeilen erhalten Status 2000, unveränderte Eingaben Status 2001, beides ohne KI-Aufruf. Der Credit-Verbrauch pro Ausführung steht im Automation center unter AI Builder activity in der Spalte Estimated consumption.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Filterbedingung direkt in der Definition der Prompt-Spalte hinterlegen statt über einen Flow, und die Pflichtvariable PromptColumnRecordId beim Speichern nicht entfernen.
- Admins/CoE: Im Automation center unter AI Builder activity Ausführungen und Estimated consumption vor und nach dem Filter vergleichen und prüfen, ob Apply filter in der Umgebung schon verfügbar ist.
- Security/Compliance: Prompt-Spalten werden nicht auditiert, also als unprotokollierte KI-Verarbeitung einstufen, und Block unmanaged customizations niemals in der Produktivumgebung abschalten, nur um eine Spalte zu bearbeiten.
- Leadership/Business: AI Builder Credits laufen aus, den Verbrauch also in Copilot Credits planen; Zeilen mit Status 2000 sind Ausgaben, die der Filter bereits vermieden hat.
