---
title: 'Generative Pages vs. Custom Pages: Zwei ALM-Wege in einer modellgesteuerten
  App'
description: Custom Pages und Generative Pages leben beide in Solutions, publizieren
  und umziehen aber anders. Was zwischen Umgebungen wandert, was zurückbleibt und
  wer den Code prüfen muss.
date: '2026-12-24T13:31:14Z'
author: governance_editorial
lang: de
toc: false
tags:
- alm
- environments
- power-apps
- dataverse
- security
content_type: curated_summary
curation_id: cc641deb19a175e0ffe80fed
image:
  path: "/assets/img/curated/cc641deb19a175e0ffe80fed.png"
  alt: 'Governance-Karte: The solution moves the code, not the agent chat. Keep your
    prompts in source control.'
permalink: "/de/posts/generative-pages-vs-custom-pages-two-alm-paths-in-one-model-driven-app-cc641deb/"
translation_url: "/en/posts/generative-pages-vs-custom-pages-two-alm-paths-in-one-model-driven-app-cc641deb/"
source_url: https://aidevme.com/generative-pages-vs-custom-pages-model-driven-apps/
source_site_url: https://aidevme.com/
source_title: 'Generative Pages vs Custom Pages: Which Page Type for Your Model-Driven
  App?'
source_name: aidevme.com
source_language: en
source_language_name: English
source_author: Zsolt Zombik
source_published_at: '2026-12-24'
source_updated_at: '2026-12-24'
source_type: article
faq:
- question: Was passiert mit der Agent-Unterhaltung, wenn ich eine Generative Page
    in eine andere Umgebung umziehe?
  answer: Nur der erste Prompt und der zuletzt publizierte Code reisen mit der Solution.
    Die komplette Agent-Unterhaltung bleibt in der Quellumgebung, daher Prompts und
    Code in der Quellcodeverwaltung halten.
- question: Aktualisiert sich eine Custom Page in der modellgesteuerten App automatisch
    nach einer Änderung?
  answer: Nein. Sie veröffentlichen die Seite in Power Apps Studio und müssen danach
    jede App neu publizieren, die sie nutzt, sonst sehen Anwender die alte Version.
- question: Bekommen Anwender Connector-Zustimmungsanfragen für Custom Pages, die
    sie nie öffnen?
  answer: Ja. Die Zustimmung gilt für alle Custom Pages der App, daher wird für jeden
    Connector gefragt, auch bei ungenutzten Seiten. Microsoft empfiehlt höchstens
    10 Connectors und 20 Verbindungsverweise.
animation:
  video: /assets/img/animations/cc641deb19a175e0ffe80fed-de.mp4
  poster: /assets/img/animations/cc641deb19a175e0ffe80fed-de.poster.webp
  width: 800
  height: 450
  alt: "Dreistufige Abfolge fuer den Update-Weg einer Custom Page: Seite in Power Apps Studio veroeffentlichen, danach jede nutzende modellgesteuerte App neu publizieren, dann sehen Anwender die aktualisierte statt der alten Version."
---

## TL;DR

Custom Pages und Generative Pages folgen in Solutions unterschiedlichen ALM-Wegen. Eine Custom Page ist eine eigene Solution-Komponente, und jede modellgesteuerte App, die sie nutzt, muss nach einem Page-Publish neu veröffentlicht werden. Eine Generative Page zieht mit der App als UX Agent Project Row um und nimmt nur den ersten Prompt und den letzten publizierten Code mit; die Agent-Unterhaltung bleibt in der Quellumgebung.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Nach jeder Änderung einer Custom Page jede modellgesteuerte App neu veröffentlichen, Prompts und Code von Generative Pages in Git halten und das einmalige Upgrade für Seiten aus der Preview durchführen.
- Admins/CoE: Mit UX Agent Project Rows in Solutions rechnen, die Generative Pages enthalten, und nicht mehr als 25 Custom Pages pro App einplanen, damit der erste Start schnell bleibt.
- Security/Compliance: Generierten React-Code erst freigeben, wenn jemand mit TypeScript-Kenntnissen ihn geprüft hat, da Microsoft Produktionsreife und Konformität nicht garantiert.
