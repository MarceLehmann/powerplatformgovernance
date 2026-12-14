---
title: Logic Apps MCP-Tools für Copilot Studio sicher entwerfen
description: Logic Apps Standard kann Workflows als MCP-Tools bereitstellen. Identität,
  Besitzprüfung, Authentifizierung und Tool-Schemas müssen dabei sicher gestaltet
  werden.
date: '2026-12-14T13:19:07Z'
author: governance_editorial
lang: de
toc: false
tags:
- security
- ownership
- copilot-studio
- environments
- alm
content_type: curated_summary
curation_id: a2690a83be2eea9eb34873b9
image:
  path: "/assets/img/curated/a2690a83be2eea9eb34873b9.png"
  alt: 'Governance-Karte: Never make customer identity a tool input. Bind access to
    the caller and verify ownership.'
permalink: "/de/posts/secure-logic-apps-mcp-tools-before-connecting-them-to-copilot-studio-a2690a83/"
translation_url: "/en/posts/secure-logic-apps-mcp-tools-before-connecting-them-to-copilot-studio-a2690a83/"
source_url: https://aidevme.com/copilot-studio-custom-mcp-server-logic-apps/
source_site_url: https://aidevme.com/
source_title: 'Logic Apps Standard MCP Server for Copilot Studio: Low-Code Guide'
source_name: AIDevMe
source_language: en
source_language_name: English
source_author: Zsolt Zombik
source_published_at: '2026-12-14'
source_type: article
faq:
- question: Wie wird ein Logic Apps Standard Workflow in Copilot Studio zu einem MCP-Tool?
  answer: Ein Workflow wird zum Tool, wenn er einen Request-Trigger und eine abschliessende
    Response-Aktion verwendet. Beschreibung und JSON-Schema des Triggers definieren
    den Tool-Vertrag.
- question: Unterstützt Copilot Studio SSE für einen Logic Apps MCP-Server?
  answer: Nein. Copilot Studio unterstützt nur Streamable HTTP. Daher sind die SSE-spezifische
    Netzwerkintegration und die host.json-Einstellung für diesen Client nicht erforderlich.
- question: Warum darf customerId keine Eingabe eines Copilot Studio MCP-Tools sein?
  answer: Die Kundenidentität muss vom Aufrufer stammen, nicht vom Modell. Der Workflow
    soll den Besitz der Bestellung prüfen, damit Kunden keine fremden Bestellungen
    abrufen können.
animation:
  video: /assets/img/animations/a2690a83be2eea9eb34873b9-de.mp4
  poster: /assets/img/animations/a2690a83be2eea9eb34873b9-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Ablauf in vier Schritten zeigt, wie ein Logic Apps Standard Workflow mit Request-Trigger, Response-Aktion, Authentifizierung und Besitzpruefung zum MCP-Tool fuer Copilot Studio wird."
---

## TL;DR

Logic Apps Standard stellt Request- und Response-Workflows für Copilot Studio über Streamable HTTP als MCP-Tools bereit. Verwende API-Schlüssel oder Microsoft Entra ID, übergib die Kundenidentität nicht als Tool-Eingabe, prüfe den Besitz von Bestellungen und behandle den Demo-Kundenheader nicht als echte Sicherheit.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Hinterlegt präzise Tool-Beschreibungen und JSON-Schemas im Request-Trigger, weil Copilot Studio den Vertrag vom Server übernimmt und nicht überschreiben kann.
- Admins/CoE: Verwendet für Copilot Studio Logic Apps Standard mit Streamable HTTP und überwacht Tool-Aufrufe über Ausführungsverlauf, Application Insights oder Log Analytics.
- Security/Compliance: Überlasst die Kundenidentität nicht dem Modell, prüft den Besitz von Ressourcen und betrachtet einen gemeinsamen Verbindungsheader nicht als Kundenauthentifizierung.
- Leadership/Business: Behandelt MCP-Server in Logic Apps Standard als Vorschaufunktion und klärt die dokumentierte Unsicherheit zu Aufrufer-Claims vor produktiven Kundenszenarien.
