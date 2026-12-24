---
title: 'KI-Agenten neben Microsoft Agent 365 steuern: Eigentümer, Umgebungen und Lebenszyklus'
description: Agent 365 gibt Agenten Identitäten und ein zentrales Inventar, doch Eigentümer,
  Umgebungshygiene und die Abschaltung ungenutzter Agenten bleiben Aufgabe Ihres Betriebsmodells.
date: '2026-12-24T05:01:09Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- ownership
- environments
- copilot-studio
- alm
content_type: curated_summary
curation_id: 49068ed31cfe31da3c3baa5c
image:
  path: "/assets/img/curated/49068ed31cfe31da3c3baa5c.png"
  alt: 'Governance-Karte: Agent 365 gives every agent an identity. It does not give
    it an owner.'
permalink: "/de/posts/governing-ai-agents-alongside-microsoft-agent-365-owners-environments-49068ed3/"
translation_url: "/en/posts/governing-ai-agents-alongside-microsoft-agent-365-owners-environments-49068ed3/"
source_url: https://rencore.com/en/blog/govern-ai-agents-alongside-agent-365/
source_site_url: https://rencore.com/
source_title: How to govern AI agents alongside Microsoft Agent 365
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Maximilian Götz
source_published_at: '2026-11-30'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Behebt Agent 365 offene SharePoint Berechtigungen hinter meinen Agenten?
  answer: Nein. Es inventarisiert Agenten und setzt Sicherheitsrichtlinien durch,
    doch Websites, Berechtigungen und Flows dahinter liegen ausserhalb des Agentenregisters,
    die Bereinigung bleibt Ihre Aufgabe.
- question: Wer genehmigt, dass ein Copilot Studio Agent weiterbetrieben wird?
  answer: Jeder Agent braucht einen erfassten Geschäftseigentümer, der für Zweck und
    Reichweite antwortet; geschäftskritische Agenten brauchen zusätzlich einen zweiten
    Eigentümer.
- question: Bleiben Microsoft Entra und Purview neben Agent 365 weiterhin im Einsatz?
  answer: Ja. Entra liefert die Agentenidentitäten und Purview die Datensicherheit;
    die Governance ergänzt pro Agent einen Eintrag mit Eigentümer, Zweck, Risikoeinstufung
    und Prüfdatum.
---

## TL;DR

Agent 365 verwaltet Agenten als Identitäten mit zentralem Inventar und Sicherheitsrichtlinie, bereinigt aber weder die Websites und Flows, die Agenten lesen, noch klärt es, wer für sie verantwortlich ist. Den Rest decken Sie selbst ab: ein Inventar über alle Agenten, pro Agent Eigentümer und Zweck, Behebung zu grosszügiger Freigaben sowie ein fester Prüfzyklus mit Abschaltung ungenutzter Agenten.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Prüfen, welche Agententypen Agent 365 für Ihren Plan abdeckt, jede Lücke einer benannten Person zuweisen und ein Inventar führen, das auch Agenten ausserhalb der Konsole erfasst.
- Makers: Erfassen, wer jeden Agenten gebaut hat, in welcher Umgebung und was er lesen darf, denn Eigentümer bestätigen oder schalten ihn im Prüfzyklus ab.
- Security/Compliance: Zu grosszügige Freigaben auf Websites und Dateien als Agentenrisiko behandeln, denn Agenten antworten aus den Berechtigungen darum, und Prüfentscheide als Nachweis aufbewahren.
- Leadership/Business: Eine Leitungsperson für den Prüfzyklus benennen, die an die Führung berichtet, damit beim Abschalten von Agenten jemand verantwortlich zeichnet.
