---
title: Copilot-Studio-Agent auf SharePoint grounden - sicher, aktuell, berechtigungsgesteuert
description: 'SharePoint als Wissensquelle einbinden: Der Agent antwortet aus live
  gepflegten Dokumenten, respektiert Berechtigungen und lässt sich per Filter eingrenzen.'
date: '2026-12-08T10:37:13Z'
author: governance_editorial
lang: de
toc: false
tags:
- security
- copilot-studio
content_type: curated_summary
curation_id: 6b87e58b55310486d9843265
image:
  path: "/assets/img/curated/6b87e58b55310486d9843265.png"
  alt: 'Governance-Karte: A grounded agent answers only what the user may already
    read. SharePoint permissions do the access control.'
permalink: "/de/posts/ground-a-copilot-studio-agent-on-sharepoint-secure-current-permission-6b87e58b/"
translation_url: "/en/posts/ground-a-copilot-studio-agent-on-sharepoint-secure-current-permission-6b87e58b/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-187-ground-copilot-studio-agent-sharepoint/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 187: Ground a Copilot Studio Agent on SharePoint"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-08'
source_updated_at: '2026-12-07'
source_type: article
faq:
- question: Wie verhindere ich, dass mein Copilot-Studio-Agent aus dem offenen Web
    antwortet?
  answer: Die Optionen Websuche, Allow ungrounded responses auf Agent-Ebene und die
    Allwissen-Option im Generative-Answers-Knoten deaktivieren. Andere registrierte
    Quellen, Themen und Tools bleiben aktiv und sind separat zu prüfen.
- question: Warum findet mein Copilot-Studio-Agent manche SharePoint-Dateien nicht?
  answer: Mit verschlüsselnden Sensitivity Labels oder Passwörtern geschützte Dateien
    können nicht gegründet werden und liefern keine Antwort. Ausserdem muss der Inhalt
    als Wissensquelle registriert sein.
- question: Welche Berechtigungen braucht ein Copilot-Studio-Agent mit manueller Entra-ID-Anmeldung
    für SharePoint?
  answer: Die App-Registrierung benötigt Sites.Read.All und Files.Read.All als delegierte
    Berechtigungen, damit der Agent im Namen der angemeldeten Person liest. Ohne Authentifizierung
    ruft er nichts ab.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/6b87e58b55310486d9843265-de.mp4
  poster: /assets/img/animations/6b87e58b55310486d9843265-de.poster.webp
  width: 800
  height: 450
  alt: "Die Abfolge zeigt, wie in Copilot Studio SharePoint als Wissensquelle hinzugefuegt, die URL eingetragen, eine Beschreibung mit Filtern gesetzt und Websuche sowie nicht fundierte Antworten ausgeschaltet werden."
---

## TL;DR

In Copilot Studio SharePoint als Wissensquelle hinzufügen: URL der Site oder Bibliothek eintragen, eine detaillierte Beschreibung für die generative Orchestrierung schreiben und optional nach Titel, Autor oder Änderungsdatum filtern. Websuche und nicht fundierte Antworten ausschalten, damit nur aus Dokumenten geantwortet wird. Antworten folgen den SharePoint-Berechtigungen der angemeldeten Person, verschlüsselte Dateien lassen sich nicht grounden.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: SharePoint-URL registrieren, Beschreibung präzise formulieren, Websuche und eigenes Modellwissen deaktivieren und im Testbereich eine Frage prüfen, deren Antwort nur in einer anderen Quelle liegt.
- Admins/CoE: Beachten, dass nur registrierte Inhalte gegründet werden, Restricted SharePoint Search die Quelle blockiert und Listen separat mit höchstens zehn gleichzeitig angebunden werden.
- Security/Compliance: Bei manueller Entra-ID-Anmeldung delegierte Berechtigungen Sites.Read.All und Files.Read.All prüfen; verschlüsselte oder passwortgeschützte Dateien lassen sich nicht grounden.
