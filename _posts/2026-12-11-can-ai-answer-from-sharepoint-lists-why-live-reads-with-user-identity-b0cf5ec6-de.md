---
title: Kann KI aus SharePoint-Listen antworten? Live-Lesezugriff mit Nutzeridentität
  schlägt Kopien
description: KI-Assistenten können Fragen aus SharePoint-Listen nur zuverlässig beantworten,
  wenn sie live mit der Identität der fragenden Person lesen. Kopierte Indizes werden
  veraltet und legen Zeilen offen.
date: '2026-12-11T19:13:26Z'
author: governance_editorial
lang: de
toc: false
tags:
- security
- compliance
- governance
- copilot-studio
- dataverse
content_type: curated_summary
curation_id: b0cf5ec6877281304961ec02
image:
  path: "/assets/img/curated/b0cf5ec6877281304961ec02.png"
  alt: 'Governance-Karte: An AI that copies your list can show rows you could never
    open. Live reads with user identity close that gap.'
permalink: "/de/posts/can-ai-answer-from-sharepoint-lists-why-live-reads-with-user-identity-b0cf5ec6/"
translation_url: "/en/posts/can-ai-answer-from-sharepoint-lists-why-live-reads-with-user-identity-b0cf5ec6/"
source_url: https://pnp.github.io/blog/post/can-ai-answer-from-sharepoint-lists-row-permissions/
source_site_url: https://pnp.github.io/
source_title: Can AI answer from SharePoint lists? Registers, rows and each person's
  permissions
source_name: Microsoft 365 and Power Platform Community Blog (PnP)
source_language: en
source_language_name: English
source_author: Kaspars Jurjāns
source_published_at: '2026-12-10'
source_type: article
faq:
- question: Wie verhindere ich, dass ein KI-Agent SharePoint-Zeilen zeigt, für die
    meine Berechtigung fehlt?
  answer: Der Assistent muss die Liste live mit dem Konto der fragenden Person lesen
    statt aus einer Kopie. Dann entscheidet SharePoint, welche Zeilen in der Antwort
    erscheinen.
- question: Welche Grenzen gelten für SharePoint-Listen als Wissensquelle in Agent
    Builder?
  answer: Agent Builder akzeptiert maximal eine SharePoint-Liste pro Agent, begrenzt
    auf 20.000 Einträge und 50 MB Rohtext, und weist in der Antwort auf Kürzungen
    hin.
- question: Wie halte ich sensible Spalten wie Ausweisnummern aus KI-Antworten zu
    SharePoint-Listen heraus?
  answer: Führen Sie eine Liste gesperrter Spalten, die vor dem Modell angewendet
    wird, und verwenden Sie den internen SharePoint-Spaltennamen, der vom sichtbaren
    Namen abweichen kann.
---

## TL;DR

Ein Assistent kann SharePoint-Listen nur dann korrekt auswerten, wenn er sie zum Fragezeitpunkt live mit dem Konto der fragenden Person liest, sodass die Zeilenberechtigungen von SharePoint gelten. Kopierte Indizes liefern veraltete Antworten und können Zeilen zeigen, die die Person nicht öffnen darf. Copilot Studio übernimmt Listen in Dataverse und authentifiziert Nutzer; Agent Builder erlaubt eine Liste mit maximal 20.000 Einträgen.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Prüfen Sie jeden Assistenten mit einer Testliste und zwei Konten: Brechen Sie die Vererbung für zwei überfällige Zeilen, entziehen Sie Nutzer B den Zugriff und kontrollieren Sie, dass keine verborgene Zeile in der Antwort auftaucht.
- Security/Compliance: Pflegen Sie eine Liste gesperrter Spalten passend zum internen Spaltennamen, damit Werte wie Personalausweisnummern vor dem Modell entfernt werden.
- Makers: Beachten Sie die dokumentierten Grenzen: Agent Builder nimmt eine Liste pro Agent, maximal 20.000 Einträge und 50 MB Text, und meldet Kürzungen in der Antwort.
- Leadership/Business: Fragen Sie Anbieter, ob Listen live gelesen oder kopiert werden, mit welcher Identität das geschieht und was passiert, wenn eine Liste mehr Zeilen enthält als eine Frage liest.
