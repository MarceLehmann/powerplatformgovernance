---
title: Model-driven Apps in der Power Apps Inventur, Flows mit neuen Automation-Aktionen
description: Rencore Governance listet Model-driven Apps pro Umgebung auf, trennt
  Flow-Primary-Owner von Co-Ownern und ermöglicht Apps neu zuzuweisen, mandantenweites
  Teilen zu entfernen und Flows zu deaktivieren.
date: '2026-12-09T22:39:47Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- power-apps
- power-automate
- ownership
- environments
content_type: curated_summary
curation_id: 82eb3338647cc13d71de0a4e
image:
  path: "/assets/img/curated/82eb3338647cc13d71de0a4e.png"
  alt: 'Governance-Karte: A flow with co-owners can still have nobody responsible.
    Separate the primary owner from the crowd.'
permalink: "/de/posts/model-driven-apps-join-the-power-apps-inventory-and-flows-get-new-82eb3338/"
translation_url: "/en/posts/model-driven-apps-join-the-power-apps-inventory-and-flows-get-new-82eb3338/"
source_url: https://rencore.com/en/blog/power-platform-update-model-driven-apps/
source_site_url: https://rencore.com/
source_title: Model-driven apps join the Power Apps inventory, and flows get new automation
  actions
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Rencore
source_published_at: '2026-12-09'
source_updated_at: '2026-12-09'
source_type: article
faq:
- question: Welche Berechtigung braucht Rencore Governance, um Model-driven Apps zu
    erkennen?
  answer: Sie liest die Apps über die Power Platform Verbindung und benötigt die optionale
    delegierte Berechtigung ResourceQuery.Resources.Read, die ein Reconsent ergänzt.
    Ohne sie erscheint eine Warnung und die Liste bleibt leer.
- question: Funktionieren Richtlinien und Automationen schon mit Model-driven Apps?
  answer: Noch nicht. Sie sind in der Inventur mit Anzahl pro Umgebung sichtbar, während
    die integrierten Power Apps Richtlinien und Automationen nur für Canvas-Apps gelten.
- question: Warum gilt ein Flow mit Co-Ownern trotzdem als herrenlos?
  answer: Weil Co-Owner die Owner-Anzahl hoch halten, obwohl der Primary-Owner längst
    weg ist. Getrennte Berichte zeigen, welche Flows einen neuen Primary-Owner brauchen.
---

## TL;DR

Model-driven Apps erscheinen jetzt in der Power Apps Inventur von Rencore Governance, mit einem Bericht zu den zehn Umgebungen mit den meisten Apps. Neue Automation-Aktionen weisen eine Power App neu zu, entfernen das Teilen mit allen und aktivieren, deaktivieren oder löschen einen Flow. Flow-Berichte trennen Primary-Owner von Co-Ownern. Für die Erkennung ist die Berechtigung ResourceQuery.Resources.Read nötig, die ein Reconsent ergänzt.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Die Power Platform Verbindung mit Global-, Power Platform- oder Dynamics 365-Adminrechten oder Global Reader neu zustimmen, sonst bleibt die Liste der Model-driven Apps leer; danach den Umgebung-Bericht mit der Erwartung abgleichen.
- Security/Compliance: Power Apps ermitteln, die mit allen geteilt sind, den Zweck bei den Ownern klären und mandantenweites Teilen entfernen, wo es nicht beabsichtigt ist.
- Makers: Power Apps Reviews im Teams App erwarten und Ownership dort bestätigen oder übergeben, weil Apps nach dem Ausstieg ihrer Erbauer weiterlaufen.
