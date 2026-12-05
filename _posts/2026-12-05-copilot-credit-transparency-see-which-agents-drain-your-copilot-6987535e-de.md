---
title: 'Copilot Credit Transparency: Dashboard zeigt, welche Agenten das Credit-Budget
  verbrauchen'
description: 'Lokales Dashboard von Ragnar Heil: PowerShell-Skript holt die Credit-Nutzungsdaten,
  der CSV-Import liefert Analysen zu Top-Agenten, Kosten pro Umgebung und Anomalien.'
date: '2026-12-05T16:52:25Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- copilot-studio
- environments
content_type: curated_summary
curation_id: 6987535ee2382c3e894d1df5
image:
  path: "/assets/img/curated/6987535ee2382c3e894d1df5.png"
  alt: 'Governance-Karte: Agents spend credits around the clock. If nobody watches
    the meter, the surprise lands on your next bill.'
permalink: "/de/posts/copilot-credit-transparency-see-which-agents-drain-your-copilot-6987535e/"
translation_url: "/en/posts/copilot-credit-transparency-see-which-agents-drain-your-copilot-6987535e/"
source_url: https://www.mvptreff.de/2026/12/05/copilot-credits-im-griff-wer-verbraucht-eigentlich-mein-ki-budget/
source_site_url: https://www.mvptreff.de/
source_title: 'Copilot Credits im Griff: Wer verbraucht eigentlich mein KI-Budget?'
source_name: MVPTreff
source_language: de
source_language_name: Deutsch
source_author: Ragnar Heil
source_published_at: '2026-12-05'
source_type: article
faq:
- question: Wie kann ich sehen, welche Copilot Studio Agenten die meisten Credits
    verbrauchen?
  answer: Das Dashboard zeigt unter Top Agents, welche Agenten den höchsten Credit-Verbrauch
    haben; die Daten liefert ein PowerShell-Skript als CSV.
- question: Wo bekomme ich das Copilot Credit Transparency Dashboard von Ragnar Heil?
  answer: Es steht als GitHub-Repository bereit, läuft lokal und muss nicht als öffentlich
    zugänglicher Webdienst betrieben werden; Demodaten erleichtern erste Tests.
- question: Lohnt sich ein KI-Agent, der viele Copilot Credits verbraucht?
  answer: Ja, wenn er einen aufwendigen Geschäftsprozess automatisiert und deutlich
    Zeit spart; entscheidend ist der Geschäftswert, nicht die Zahl der Credits allein.
animation:
  video: /assets/img/animations/6987535ee2382c3e894d1df5-de.mp4
  poster: /assets/img/animations/6987535ee2382c3e894d1df5-de.poster.webp
  width: 800
  height: 450
  alt: "Die Abfolge zeigt: GitHub-Repository holen, PowerShell-Skript fuer Nutzungsdaten ausfuehren, CSV importieren und dann Agenten, Umgebungen, Anomalien und Kosten im Dashboard analysieren."
---

## TL;DR

Ragnar Heil hat Copilot Credit Transparency entwickelt, ein lokal laufendes Dashboard zur Analyse des Copilot-Studio-Credit-Verbrauchs. Repository herunterladen, PowerShell-Skript für die Nutzungsdaten ausführen, CSV importieren, dann Auswertungen zu Top-Agenten, Funktionen, Power-Platform-Umgebungen, Billing, Anomalien und geschätzten Kosten. Diese Transparenz hilft, Kostentreiber früh zu erkennen und den Verbrauch gegen den geschaffenen Geschäftswert zu stellen.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Das Dashboard regelmässig ausführen, um zu erkennen, welche Agenten, Funktionen und Power-Platform-Umgebungen die meisten Credits verbrauchen und wo ungewöhnliche Spitzen auftreten.
- Leadership/Business: Den Fachbereichen Budgets zuordnen und Agenten anhand ihres Geschäftswerts beurteilen, denn hoher Verbrauch kann sich bei aufwendiger Prozessautomatisierung rechnen.
- Makers: Funktions- und Modellwahl bewusst treffen, weil das Dashboard sichtbar macht, welche Features und Modelle besonders viele Credits kosten.
