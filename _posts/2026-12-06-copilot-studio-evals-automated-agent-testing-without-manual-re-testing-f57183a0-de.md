---
title: 'Copilot Studio Evals: Agenten automatisiert testen statt manuell'
description: 'Matthew Devaney zeigt, wie man Evals in Copilot Studio einrichtet: Testfragen,
  erwartete Ergebnisse und Grader, die per Knopfdruck laufen statt manueller Nachtests.'
date: '2026-12-06T22:34:39Z'
author: governance_editorial
lang: de
toc: false
tags:
- copilot-studio
- alm
content_type: curated_summary
curation_id: f57183a0f004d1d941bfb6c8
image:
  path: "/assets/img/curated/f57183a0f004d1d941bfb6c8.png"
  alt: 'Governance-Karte: Manual agent testing does not scale. Evals ask every test
    question and compare the answer for you.'
permalink: "/de/posts/copilot-studio-evals-automated-agent-testing-without-manual-re-testing-f57183a0/"
translation_url: "/en/posts/copilot-studio-evals-automated-agent-testing-without-manual-re-testing-f57183a0/"
source_url: https://www.matthewdevaney.com/video-copilot-studio-evaluations-100-automated-agent-testing/
source_site_url: https://www.matthewdevaney.com/
source_title: 'Video: Copilot Studio Evaluations – 100% Automated Agent Testing'
source_name: Matthew Devaney
source_language: en
source_language_name: English
source_author: Matthew Devaney
source_published_at: '2026-12-06'
source_type: article
faq:
- question: Was sind Evals in Copilot Studio und wie testen sie einen Agenten?
  answer: Evals sind Testfragen, die man einem Copilot-Studio-Agenten stellt und mit
    einem erwarteten Ergebnis vergleicht; Grader bewerten, ob die Antwort passt.
- question: Welche Grader kann man bei Copilot Studio Evals verwenden?
  answer: Grader können prüfen, ob eine Antwort dieselbe Bedeutung hat oder bestimmte
    Stichwörter enthält, und es lassen sich eigene Tests einrichten.
- question: Muss man einen Copilot Studio Agenten nach jeder Änderung noch von Hand
    testen?
  answer: Nein, einmal eingerichtet laufen die Evals per Knopfdruck, weshalb der Autor
    sie dem manuellen Nachtesten vorzieht.
animation:
  video: /assets/img/animations/f57183a0f004d1d941bfb6c8-de.mp4
  poster: /assets/img/animations/f57183a0f004d1d941bfb6c8-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Ablauf mit vier Schritten zeigt Copilot Studio Evals: Testfragen hinzufügen, erwartete Ergebnisse festlegen, Antworten mit Gradern bewerten und die Evals dann per Knopfdruck ausfuehren."
---

## TL;DR

Evals in Copilot Studio sind eine Reihe von Testfragen, die man einem Agenten stellt und mit einem erwarteten Ergebnis vergleicht. Grader prüfen die Antworten auf unterschiedliche Weise, etwa ob sie dieselbe Bedeutung haben, bestimmte Stichwörter enthalten oder eigene Tests erfüllen. Sind die Evals einmal eingerichtet, laufen sie per Knopfdruck, und manuelles Nachtesten entfällt.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: richtet für jeden Copilot-Studio-Agenten Evals ein, mit Gradern für Bedeutung und Stichwörtern, damit Änderungen per Knopfdruck geprüft werden statt durch manuelles Nachtesten.
- Admins/CoE: verankert automatisierte Evals als Qualitätsschritt im Agenten-Lebenszyklus, denn der Autor sieht sie als wichtigen Bestandteil jedes Agenten.
