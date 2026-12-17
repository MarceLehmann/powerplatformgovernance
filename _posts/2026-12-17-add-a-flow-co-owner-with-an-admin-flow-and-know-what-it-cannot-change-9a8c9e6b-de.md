---
title: Flow-Mitbesitzer per Admin-Flow hinzufügen und was dabei nicht geht
description: Ein wiederverwendbarer Admin-Flow liest Flow-Besitzer, fügt Nachfolger
  als CanEdit hinzu und prüft das Ergebnis, kann den primären Owner aber nicht entfernen.
date: '2026-12-17T07:30:32Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- ownership
- power-automate
- security
content_type: curated_summary
curation_id: 9a8c9e6b18f3041e78cb8029
image:
  path: "/assets/img/curated/9a8c9e6b18f3041e78cb8029.png"
  alt: 'Governance-Karte: Adding a co-owner is step one. The primary owner stays until
    you change it in the solution.'
permalink: "/de/posts/add-a-flow-co-owner-with-an-admin-flow-and-know-what-it-cannot-change-9a8c9e6b/"
translation_url: "/en/posts/add-a-flow-co-owner-with-an-admin-flow-and-know-what-it-cannot-change-9a8c9e6b/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-197-hand-over-flow-owner-with-admin-flow/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 197: 'Add a Successor as Flow Co-Owner with an Admin
  Flow (and What It Cannot Do)'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-17'
source_updated_at: '2026-12-17'
source_type: article
faq:
- question: Wie füge ich als Admin einen Mitbesitzer zu einem Power Automate Flow
    hinzu?
  answer: Mit der Aktion Edit Flow Owner Role as Admin aus dem Power Automate for
    Admins Connector, mit Flow-ID, Objekt-ID des Nachfolgers und der Rolle CanEdit.
- question: Kann der Power Automate for Admins Connector den primären Owner eines
    Flows entfernen?
  answer: Nein. Im Test gab der Löschaufruf für den ursprünglichen Owner Forbidden
    zurück. Mitbesitzer lassen sich entfernen, den primären Owner ändert man in der
    Solution.
- question: Wie ändert man den Besitzer eines Flows, der nicht in einer Solution liegt?
  answer: Nehmen Sie den Flow zuerst in eine Solution auf oder erstellen Sie ihn neu
    über Export und Import, Save as oder Send a copy, da der Owner zur Flow-Identität
    gehört.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
---

## TL;DR

Ein Admin-Flow mit dem Power Automate for Admins Connector liest die Besitzer mit Get Flow Owner Role as Admin, fügt den Nachfolger über Edit Flow Owner Role as Admin als CanEdit hinzu und liest die Besitzer erneut. Ein dryRun-Schalter und ein geschützter Premium-HTTP-Trigger gehören dazu. Im Test wurde der Mitbesitzer hinzugefügt, der primäre Owner blieb, das Löschen ergab Forbidden.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Get- und Edit-Flow-Owner-Role-as-Admin-Aktionen in einen wiederverwendbaren Flow mit dryRun, Try/Catch und geschütztem Log packen, damit Offboarding Mitbesitzer wiederholbar nachweist.
- Security/Compliance: Den Premium-HTTP-Trigger per Microsoft Entra ID und Zulassungsliste einschränken, denn wer die URL kennt, kann jeden Nutzer als Mitbesitzer jedes Flows eintragen.
- Makers: Nicht lösungsbasierte Flows zuerst in eine Solution aufnehmen, denn der primäre Owner gehört zur Flow-Identität und lässt sich nur dort an Ort und Stelle ändern.
- Leadership/Business: Den ganzen Übergabeplan einpreisen, inklusive alter Verbindungen und Lizenz des Nachfolgers, bevor die Übergabe als unterbrechungsfrei gilt.
