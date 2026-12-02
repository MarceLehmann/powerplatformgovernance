---
title: 'Daten von Dataverse zu Databricks: Power Automate mit einem eingeschränkten
  Service Principal'
description: Ein Power-Automate-Flow lädt Dokumente aus Dataverse per HTTP nach Databricks.
  Statt der persönlichen Anmeldung läuft er mit einem Service Principal, der nur in
  einen Ordner schreiben darf.
date: '2026-12-02T17:07:34Z'
author: governance_editorial
lang: de
toc: false
tags:
- security
- dataverse
- power-automate
content_type: curated_summary
curation_id: f136c05ca10bee976f4d4ef1
image:
  path: "/assets/img/curated/f136c05ca10bee976f4d4ef1.png"
  alt: 'Governance-Karte: Never run a production flow on a personal login. Scope its
    service principal to one folder and one job.'
permalink: "/de/posts/from-dataverse-to-databricks-with-power-automate-and-a-least-f136c05c/"
translation_url: "/en/posts/from-dataverse-to-databricks-with-power-automate-and-a-least-f136c05c/"
source_url: https://www.mvptreff.de/2026/12/02/dataverse-databricks-daten-auftauen/
source_site_url: https://www.mvptreff.de/
source_title: Daten von Dataverse zu Databricks für bessere Auswertungen
source_name: MVPTreff
source_language: de
source_language_name: Deutsch
source_author: Michael Megel
source_published_at: '2026-12-02'
source_type: article
faq:
- question: Warum sollte ein Power-Automate-Flow mit einem Service Principal statt
    mit meinem Konto laufen?
  answer: Eine persönliche Anmeldung genügt für Tests, aber nicht für den Dauerbetrieb.
    Ein auf einen Ordner begrenzter Service Principal hält jeden Schaden klein.
- question: Wie übertrage ich Dokumente aus Dataverse automatisch nach Databricks?
  answer: Erstellt einen Power-Automate-Flow, der beim Eintreffen eines Dokuments
    in Dataverse auslöst und die Datei per HTTP in ein Databricks-Volume lädt.
- question: Muss ich Tabellen prüfen, die Genie Code in Databricks erstellt hat?
  answer: Ja. Der Autor verglich die extrahierten Zahlen selbst und rät, KI-Ergebnisse
    stets nachzuprüfen, bevor man ihnen vertraut.
animation:
  video: /assets/img/animations/f136c05ca10bee976f4d4ef1-de.mp4
  poster: /assets/img/animations/f136c05ca10bee976f4d4ef1-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Ablauf in vier Schritten zeigt ein Dokument in Dataverse als Ausloeser fuer Power Automate, den HTTP Upload in ein Databricks Volume, den Wechsel zu einem eingeschraenkten Service Principal und die manuelle Pruefung der Tabellen."
---

## TL;DR

Dokumente aus Dataverse gelangen per Power-Automate-Flow über HTTP nach Databricks. Der Autor lief den Flow zuerst mit seiner persönlichen Anmeldung und stellte ihn dann auf einen Service Principal um, der nur in einen einzigen Ordner schreiben darf, damit ein Fehler begrenzten Schaden anrichtet. Genie Code erstellte daraus Tabellen im Unity Catalog, die der Autor manuell nachprüfte, bevor er ihnen vertraute.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Stellt einen funktionierenden Flow vor dem Dauerbetrieb von der persönlichen Anmeldung auf einen Service Principal um und prüft jede von Genie Code erstellte Tabelle von Hand, bevor ihr den Zahlen in Auswertungen vertraut.
- Security/Compliance: Begrenzt den Service Principal auf genau einen Ordner und eine Schreibberechtigung, damit ein Fehler im Flow nur überschaubaren Schaden verursacht und keine breiten persönlichen Zugänge riskiert.
