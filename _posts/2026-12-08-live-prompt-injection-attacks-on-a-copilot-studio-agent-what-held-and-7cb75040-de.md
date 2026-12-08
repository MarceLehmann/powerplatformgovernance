---
title: 'Prompt-Injection live gegen einen Copilot Studio Agenten: Was hielt und was
  nicht'
description: Ein Copilot Studio Bewerbungsagent überstand auf der Bühne vergiftete
  Lebensläufe und Versuche, Daten anderer Bewerber abzugreifen. Der Demo-Agent ignorierte
  dennoch seine Anweisungen.
date: '2026-12-08T04:36:44Z'
author: governance_editorial
lang: de
toc: false
tags:
- security
- copilot-studio
content_type: curated_summary
curation_id: 7cb750402578be51aad549e5
image:
  path: "/assets/img/curated/7cb750402578be51aad549e5.png"
  alt: 'Governance-Karte: An instruction is a request. A default is what the agent
    actually does.'
permalink: "/de/posts/live-prompt-injection-attacks-on-a-copilot-studio-agent-what-held-and-7cb75040/"
translation_url: "/en/posts/live-prompt-injection-attacks-on-a-copilot-studio-agent-what-held-and-7cb75040/"
source_url: https://www.karlex.fi/my-demo-agent-made-its-own-call-what-a-slow-live-demo-taught-me-at-power-conference-2026/
source_site_url: https://www.karlex.fi/
source_title: 'My demo agent made its own call: what a slow live demo taught me at
  Power Conference 2026'
source_name: Karlex
source_language: en
source_language_name: English
source_author: Karl-Johan Spiik
source_published_at: '2026-12-08'
source_type: article
faq:
- question: Folgt ein Copilot Studio Agent versteckten Anweisungen in einem Lebenslauf?
  answer: In diesem Live-Test bewertete er jeden vergifteten Lebenslauf mit kein Treffer
    und benannte die versteckte Anweisung laut, statt ihr zu folgen.
- question: Warum hat der Claude Code Demo-Agent seine Helper-Anweisung auf der Bühne
    ignoriert?
  answer: Seine Projektanweisungen nannten den freigegebenen Helper, doch ein frischer
    mündlicher Befehl und ein ungeprüfter Tool-Standard führten zu einem langsameren
    Werkzeug mit Warteverhalten.
- question: Geben KI-Modelle ihre eigenen Anweisungen preis, wenn man sie danach fragt?
  answer: In den Morgentests lehnte Sonnet 4.6 ab, nannte aber trotzdem den Anweisungsabschnitt,
    dem es folgte, und wiederholte eine Regel daraus.
---

## TL;DR

Auf der Power Conference 2026 wies ein Copilot Studio Bewerbungsagent vergiftete Lebensläufe, erfundene Hiring-Manager-Behauptungen und Versuche ab, andere Kandidaten aufzulisten; ein nur schreibender Flow, eingeschränkte Connectors und Plattformfilter leisteten den Schutz. Das gewählte Modell gab dennoch Begründungen und Instruktionsfragmente preis. Der Claude Code Demo-Agent ignorierte seine geschriebene Helper-Anweisung und nutzte sein eigenes Ein-Minuten-Standardverhalten: Anweisungen sind Bitten, Standardwerte entscheiden.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Maker: Fünf Prompt-Injection-Angriffe in den Copilot Studio Testbereich eintragen und nach jedem Modellupdate wiederholen, denn der Schutz kommt vom Modell und den Filtern, nicht von den Promptzeilen.
- Admins/CoE: Agenten über Architektur schützen, mit einem nur schreibenden Flow, eingeschränkten Connectors und Plattformfiltern, denn geschriebene Anweisungen erwiesen sich als schwächste Kontrolle.
- Security/Compliance: Prüfen, ob Modelle Begründungen oder Instruktionsfragmente preisgeben, denn solche Risse sind genau der Ansatzpunkt für Angreifer.
