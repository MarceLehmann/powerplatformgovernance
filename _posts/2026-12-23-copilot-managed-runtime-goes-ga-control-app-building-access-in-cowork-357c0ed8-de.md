---
title: 'Copilot Managed Runtime ist GA: App-Zugriff in Cowork, Code und Copilot Studio
  steuern'
description: Build- und Nutzungszugriff auf Copilot Managed Runtime Apps werden getrennt
  gesteuert, über Einstellungen, Spending Policies, Power Platform CLI und Power Apps
  Premium.
date: '2026-12-23T13:31:11Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- copilot-studio
- security
- power-apps
content_type: curated_summary
curation_id: 357c0ed8022255dd90b3b277
image:
  path: "/assets/img/curated/357c0ed8022255dd90b3b277.png"
  alt: 'Governance-Karte: Frontier enrollment is not an access gate. The gate opens
    for everyone when a feature graduates.'
permalink: "/de/posts/copilot-managed-runtime-goes-ga-control-app-building-access-in-cowork-357c0ed8/"
translation_url: "/en/posts/copilot-managed-runtime-goes-ga-control-app-building-access-in-cowork-357c0ed8/"
source_url: https://brightideasagency.com/blog/2026-12-copilot-managed-runtime-goes-ga-how-to-control-access-to-app-building-in-copilot-cowork-code-and-copilot-studio
source_site_url: https://brightideasagency.com/
source_title: 'Copilot Managed Runtime Goes GA: How to Control Access to App Building
  in Copilot Cowork, Code and Copilot Studio'
source_name: Bright Ideas Agency
source_language: en
source_language_name: English
source_author: Sadie Pepperrell
source_published_at: '2026-12-23'
source_type: article
faq:
- question: Kann ich Benutzern Cowork erlauben, ohne ihnen das App-Bauen dort zu erlauben?
  answer: Ja. Die Einstellung Build apps in Copilot ist getrennt vom Cowork Zugriff
    über Spending Policies, so dass Cowork ohne App-Bau-Rechte für alle, keine oder
    bestimmte Gruppen möglich ist.
- question: Was brauchen Nutzer, um Copilot Managed Runtime Apps zu verwenden?
  answer: App-Benutzer brauchen eine Spending Policy mit Copilot Managed Runtime oder
    eine Power Apps Premium Lizenz, denn Bau- und Nutzungszugriff werden getrennt
    behandelt.
- question: Wie schränke ich die App-Bau-Vorschau in Copilot Studio ein?
  answer: Über die Power Platform CLI schränken Sie die Vorschau ein, während der
    Copilot Managed Runtime Zugriff eine eigene Einstellung im Power Platform Admin
    Center erhält.
---

## TL;DR

Cowork bietet eine eigene Einstellung Build apps in Copilot für alle, keine oder bestimmte Benutzer, getrennt vom Spending-Policy-Zugriff. Copilot Code wird nur über seine Spending Policy gesteuert. Das App-Bauen in Copilot Studio bleibt in der Vorschau und wird per Power Platform CLI begrenzt. App-Benutzer brauchen eine Spending Policy mit Copilot Managed Runtime oder Power Apps Premium. Der Frontier-Abschluss öffnet den Zugang für alle.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Begrenzen Sie den App-Bau pro Werkzeug, über die Cowork Einstellung, Spending Policies für Code und die Power Platform CLI für die Copilot Studio Vorschau.
- Security/Compliance: Verlassen Sie sich nicht auf die Frontier-Teilnahme als Kontrolle, denn nach dem Abschluss steht die Funktion allen im Mandanten offen.
- Leadership/Business: Planen Sie Spending Policies und Power Apps Premium Lizenzen für App-Benutzer, denn Nutzungs- und Bauzugriff werden getrennt verwaltet.
