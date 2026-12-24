---
title: Ausführungsverlauf von Cloud-Flows länger als 28 Tage in Dataverse aufbewahren
description: FlowRunTimeToLiveInSeconds auf der Organization-Tabelle steuert, wie
  lange der Flow-Verlauf in Dataverse bleibt. So gehen Sie über die 28 Tage des Admin-Centers
  hinaus, etwa auf 60 Tage.
date: '2026-12-24T07:31:13Z'
author: governance_editorial
lang: de
toc: false
tags:
- power-automate
- dataverse
- governance
- compliance
content_type: curated_summary
curation_id: faffbc4bb122fe77086c952a
image:
  path: "/assets/img/curated/faffbc4bb122fe77086c952a.png"
  alt: 'Governance-Karte: Flow run history vanishes after 28 days. One column on the
    Organization table decides how long it stays.'
permalink: "/de/posts/keep-cloud-flow-run-history-longer-than-28-days-in-dataverse-faffbc4b/"
translation_url: "/en/posts/keep-cloud-flow-run-history-longer-than-28-days-in-dataverse-faffbc4b/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-210-keep-cloud-flow-run-history-longer-than-28-days/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 210: 'Keep Cloud Flow Run History Longer Than 28
  Days'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-24'
source_type: article
faq:
- question: Wie stelle ich den Flow-Verlauf in Power Automate auf 60 Tage statt 28
    ein?
  answer: Tragen Sie auf der Organization-Tabelle bei FlowRunTimeToLiveInSeconds den
    Wert 5184000 ein, im Tabellen-Browser oder per Web-API-PATCH.
- question: Gilt der neue Aufbewahrungswert auch für bestehende FlowRun-Datensätze
    in Dataverse?
  answer: Nein. Nur nach der Änderung erstellte FlowRun-Datensätze erhalten die neue
    Lebensdauer; bestehende Zeilen behalten ihre ursprüngliche Zeit.
- question: Was bewirkt FlowRunTimeToLiveInSeconds gleich null auf der Organization-Tabelle?
  answer: Null stoppt das Schreiben neuer FlowRun-Datensätze, der Verlauf wird für
    diese Umgebung nicht mehr aufgezeichnet.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/faffbc4bb122fe77086c952a-de.mp4
  poster: /assets/img/animations/faffbc4bb122fe77086c952a-de.poster.webp
  width: 800
  height: 450
  alt: "Eine Abfolge mit 3 Schritten zeigt, wo der Flow-Verlauf gespeichert ist, wie FlowRunTimeToLiveInSeconds in Dataverse auf 5184000 gesetzt wird und dass nur neue Ausfuehrungen den neuen Wert nutzen."
---

## TL;DR

Der Ausführungsverlauf von Lösungs-Flows liegt in der FlowRun-Tabelle von Dataverse; seine Lebensdauer steuert die Spalte FlowRunTimeToLiveInSeconds auf der Organization-Tabelle. Das Admin-Center bietet nur 7, 14 oder 28 Tage; für 60 Tage tragen Sie 5.184.000 Sekunden über den Tabellen-Browser oder einen Web-API-PATCH ein. Die Änderung gilt nur für neue Ausführungen, und FlowRun verbraucht Dataverse-Datenbankkapazität.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Setzen Sie FlowRunTimeToLiveInSeconds pro Umgebung über den Tabellen-Browser oder einen Web-API-PATCH und prüfen Sie nach wenigen Wochen die Kapazitätsseite, denn längere Aufbewahrung füllt die Datenbank und eine volle Tabelle pausiert die Synchronisation.
- Security/Compliance: Prüfen Sie vor einer Verlängerung, wer die FlowRun-Tabelle lesen darf, denn fehlgeschlagene Ausführungen und Fehlermeldungen bleiben umgebungsweit für den ganzen Zeitraum verfügbar.
- Makers: Nur Flows in Lösungen schreiben Verlauf nach Dataverse, und ein neuer Wert gilt erst für Ausführungen nach der Änderung, planen Sie die Verlängerung also vor dem Audit.
