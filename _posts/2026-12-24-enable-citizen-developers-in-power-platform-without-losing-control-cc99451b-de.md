---
title: Citizen Developer in der Power Platform aktivieren und die Kontrolle behalten
description: 'Fünf Schritte: Maker-Tiers festlegen, Umgebungen nach Zweck trennen,
  Regeln für alle, einen verantwortlichen Owner plus zweiten Owner pro App und Schulung
  mit regelmässigen Reviews.'
date: '2026-12-24T05:01:18Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- environments
- ownership
- dlp
- power-apps
content_type: curated_summary
curation_id: cc99451b1e73d1a8d7803568
image:
  path: "/assets/img/curated/cc99451b1e73d1a8d7803568.png"
  alt: 'Governance-Karte: Makers ship faster than you can review. Set the guardrails
    before they start.'
permalink: "/de/posts/enable-citizen-developers-in-power-platform-without-losing-control-cc99451b/"
translation_url: "/en/posts/enable-citizen-developers-in-power-platform-without-losing-control-cc99451b/"
source_url: https://rencore.com/en/blog/enable-citizen-developers-power-platform/
source_site_url: https://rencore.com/
source_title: How to enable citizen developers without losing control of the Power
  Platform
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Torsten Mandelkow
source_published_at: '2026-11-19'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Dürfen Maker Apps in der Standardumgebung der Power Platform bauen?
  answer: Nur für die persönliche Produktivität. Die Standardumgebung ist für alle
    im Tenant geteilt, daher gehören geteilte Apps in dedizierte Team- oder kontrollierte
    Umgebungen.
- question: Reichen Data Loss Prevention Policies allein aus, um Power Platform Maker
    einzuschränken?
  answer: Nein, nur teilweise. Data Policies steuern, welche Connectors kombiniert
    werden dürfen, sagen aber nichts über Ownership, Freigaben, Nutzung oder das Ausscheiden
    eines Makers.
- question: Wie viele Maker kann ein Tenant onboarden, bevor es ausser Kontrolle gerät?
  answer: Es gibt keine sichere Kopfzahl. Entscheidend ist, ob jede App einen Owner
    und eine Umgebung hat; erweitere das Programm nur, solange die Zahl ownerloser
    Apps niedrig bleibt.
---

## TL;DR

Teile die Arbeit der Citizen Developer in Tiers auf: persönliche Produktivität, Team-Lösungen und geschäftskritische Apps. Die Standardumgebung bleibt der persönliche Arbeitsbereich, Teams bekommen eigene Umgebungen, gemeinsam genutzte Apps gehören in eine kontrollierte Umgebung. Data Policies und Freigaberegeln gelten für alle, jede App und jeder Flow erhält einen Owner plus zweiten Owner, ergänzt durch Schulungen und turnusmässige Reviews, die ungenutzte Apps ausmustern.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Baue private Produktivität nur in der Standardumgebung, Team-Lösungen in dedizierten Umgebungen, und halte dich an den kurzen Regelsatz, damit Apps innerhalb der Limits bleiben.
- Admins/CoE: Lege Umgebungen nach Zweck an, fordere pro App und Flow einen Owner plus zweiten Owner und prüfe turnusmässig, was ohne Owner oder ungenutzt ist.
- Security/Compliance: Data Policies sind nur die erste Leitplanke; ergänze Inventar und Owner-Reviews, weil Policies nicht zeigen, wem eine App gehört oder ob sie noch läuft.
- Leadership/Business: Setze auf Enablement statt Lockdown, denn Blockaden treiben die App-Entwicklung in die Schatten-IT, während Leitpläne und Schulung skalieren.
