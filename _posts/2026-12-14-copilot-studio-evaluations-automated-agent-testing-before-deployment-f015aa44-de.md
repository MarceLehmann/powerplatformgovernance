---
title: 'Copilot Studio Auswertungen: Agenten automatisiert vor der Veröffentlichung
  testen'
description: Auswertungen in Copilot Studio führen einen Satz Testfragen mit erwarteten
  Antworten gegen einen Agenten aus und bewerten jede Antwort als bestanden oder durchgefallen.
date: '2026-12-14T07:08:38Z'
author: governance_editorial
lang: de
toc: false
tags:
- copilot-studio
- alm
- governance
content_type: curated_summary
curation_id: f015aa4430f865fa3d8b0ea1
image:
  path: "/assets/img/curated/f015aa4430f865fa3d8b0ea1.png"
  alt: 'Governance-Karte: An untested agent is a deployment gamble. Evaluations score
    every answer before a user ever asks.'
permalink: "/de/posts/copilot-studio-evaluations-automated-agent-testing-before-deployment-f015aa44/"
translation_url: "/en/posts/copilot-studio-evaluations-automated-agent-testing-before-deployment-f015aa44/"
source_url: https://www.matthewdevaney.com/test-your-agent-with-evaluations-in-copilot-studio/
source_site_url: https://www.matthewdevaney.com/
source_title: Test Your Agent With Evaluations In Copilot Studio
source_name: Matthew Devaney
source_language: en
source_language_name: English
source_author: Matthew Devaney
source_published_at: '2026-12-13'
source_type: article
faq:
- question: Wie bewertet die Testmethode Compare Meaning Antworten in Copilot Studio?
  answer: Compare Meaning vergleicht jede Agentenantwort semantisch mit der erwarteten
    Antwort, sodass eine Antwort auch bei anderer Formulierung besteht.
- question: Wie importiere ich Testfragen per CSV in eine Auswertung in Copilot Studio?
  answer: Die CSV Vorlage aus dem Evaluate Menü enthält Spalten für Frage und erwartete
    Antwort; nach dem Hochladen importiert Copilot Studio die Fragen automatisch.
- question: Welche Bestehensgrenze sollte man bei einer Copilot Studio Auswertung
    setzen?
  answer: Eine Bestehensgrenze von 70 von 100 Punkten setzen, damit nur hochwertige
    Antworten als bestanden gewertet werden.
animation:
  video: /assets/img/animations/f015aa4430f865fa3d8b0ea1-de.mp4
  poster: /assets/img/animations/f015aa4430f865fa3d8b0ea1-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Ablauf in fuenf Schritten in Copilot Studio zeigt das Erstellen einer CSV mit Testfragen und erwarteten Antworten, den Import im Evaluate Menue, die Wahl von Compare Meaning, das Setzen der Bestehensgrenze und das Pruefen des Berichts."
---

## TL;DR

Auswertungen in Copilot Studio testen einen Agenten automatisch vor der Veröffentlichung. Testfragen und erwartete Antworten in eine CSV schreiben, sie im Evaluate Menü importieren, die Methode Compare Meaning wählen, die semantische Ähnlichkeit bewertet, eine Bestehensgrenze von 70 von 100 setzen und den Bericht mit bestandenen und durchgefallenen Fragen prüfen.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Eine CSV mit Testfragen und erwarteten Antworten erstellen, im Evaluate Menü importieren, die Auswertung ausführen und durchgefallene Fragen vor der Veröffentlichung beheben.
- Admins/CoE: Verlangen eine Auswertung vor jedem Release, damit Agenten nur mit bestandener Bewertung bei Nutzern ankommen und niemand Antworten von Hand bewertet.
- Security/Compliance: Durchgefallene Fragen genau prüfen, denn eine nicht bestandene Frage zeigt, dass der Agent aus etwas anderem als der erwarteten Wissensquelle geantwortet hat.
