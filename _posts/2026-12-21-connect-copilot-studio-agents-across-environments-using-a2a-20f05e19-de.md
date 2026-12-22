---
title: Copilot Studio-Agenten über Umgebungen hinweg mit A2A verbinden
description: Anleitung, um einen Copilot Studio-Agenten über A2A mit einem Agenten
  in einer anderen Power Platform Umgebung zu verbinden, inklusive Entra-App-Registrierung,
  OAuth und Governance-Hinweisen.
date: '2026-12-21T19:30:32Z'
author: governance_editorial
lang: de
toc: false
tags:
- copilot-studio
- environments
- governance
- security
content_type: curated_summary
curation_id: 20f05e19321a44620a6898c8
image:
  path: "/assets/img/curated/20f05e19321a44620a6898c8.png"
  alt: 'Governance-Karte: Agents in different environments can still work together.
    Every A2A link adds permissions, data sharing and cost to govern.'
permalink: "/de/posts/connect-copilot-studio-agents-across-environments-using-a2a-20f05e19/"
translation_url: "/en/posts/connect-copilot-studio-agents-across-environments-using-a2a-20f05e19/"
source_url: https://reshmeeauckloo.com/posts/copilotstudio-a2a-different-environments/
source_site_url: https://reshmeeauckloo.com/
source_title: Connect Copilot Studio agents across environments using A2A
source_name: reshmeeauckloo.com
source_language: en
source_language_name: English
source_author: Reshmee Auckloo
source_published_at: '2026-12-20'
source_type: article
faq:
- question: Wie füge ich in Copilot Studio einen A2A-Agenten als verbundenen Agenten
    hinzu?
  answer: Im primären Agenten unter Build die verbundenen Agenten öffnen, dann A2A-Agent
    hinzufügen wählen und die Agent-Card-URL des entfernten Agenten einfügen.
- question: Welche Entra-Berechtigungen braucht die A2A-Verbindung für Copilot Studio?
  answer: Eine App-Registrierung mit der delegierten Berechtigung MCS.InvokeAsA2A
    für die Copilot Studio Agent Channel API ist nötig, gegebenenfalls mit Administratorzustimmung.
- question: Ist der A2A-Kanal in Copilot Studio noch als Preview gekennzeichnet?
  answer: Ja, die gezeigte A2A-Freigabe war im Dezember 2026 eine Preview, Verfügbarkeit
    und Bezeichnungen können sich ändern.
animation:
  video: /assets/img/animations/20f05e19321a44620a6898c8-de.mp4
  poster: /assets/img/animations/20f05e19321a44620a6898c8-de.poster.webp
  width: 800
  height: 450
  alt: "Die Animation zeigt das Kopieren der Agent-Card-URL, das Hinzufuegen eines A2A-Agenten in Build, das Einrichten von OAuth 2.0, die Entra-App-Berechtigung und den Test."
---

## TL;DR

Ein primärer Copilot Studio-Agent kann über das A2A-Protokoll einen spezialisierten Agenten in einer anderen Power Platform Umgebung aufrufen. Die Anleitung zeigt das Kopieren der Agent-Card-URL, das Hinzufügen des A2A-Agenten mit OAuth 2.0, die Entra-App-Registrierung mit der delegierten Berechtigung MCS.InvokeAsA2A, das Registrieren der Redirect-URL und den Test. Die A2A-Freigabe war im Dezember 2026 als Preview gekennzeichnet.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Die Aufgabenbeschreibung des entfernten Agenten präzise formulieren, damit der primäre Agent nur passende Anfragen delegiert, und Tests mit passenden und fremden Anfragen durchführen.
- Admins/CoE: Entra-App-Registrierung mit der delegierten Berechtigung MCS.InvokeAsA2A anlegen, die Redirect-URL exakt eintragen und das Client Secret vertraulich behandeln.
- Security/Compliance: Berechtigungen, Datenfreigabe, Umgebungsrichtlinien und Copilot Credit Kosten prüfen, bevor A2A-Verbindungen produktiv genutzt werden.
- Leadership/Business: Spezialisierte Agenten können in getrennten Umgebungen bleiben und über A2A wiederverwendet werden, ohne alle Agenten in eine Umgebung zu zwingen.
