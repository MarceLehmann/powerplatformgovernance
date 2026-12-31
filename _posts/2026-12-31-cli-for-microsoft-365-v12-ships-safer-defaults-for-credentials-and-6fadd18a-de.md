---
title: 'CLI für Microsoft 365 v12: sicherere Standards für Zugangsdaten und Löschungen'
description: 'Der Rückblick zur CLI für Microsoft 365: 891 Befehle, Tokens neu im
  Credential-Store des Betriebssystems, Löschungen standardmässig im Papierkorb, dokumentierte
  Minimalberechtigungen.'
date: '2026-12-31T19:31:02Z'
author: governance_editorial
lang: de
toc: false
tags:
- security
- governance
- alm
content_type: curated_summary
curation_id: 6fadd18af8f1b1e50995d19d
image:
  path: "/assets/img/curated/6fadd18af8f1b1e50995d19d.png"
  alt: 'Governance-Karte: Safe defaults beat careful hands. v12 puts tokens in the
    credential store and deletions in the recycle bin.'
permalink: "/de/posts/cli-for-microsoft-365-v12-ships-safer-defaults-for-credentials-and-6fadd18a/"
translation_url: "/en/posts/cli-for-microsoft-365-v12-ships-safer-defaults-for-credentials-and-6fadd18a/"
source_url: https://pnp.github.io/blog/cli-for-microsoft-365/cli-for-microsoft-365-2026-wrapped/
source_site_url: https://pnp.github.io/
source_title: CLI for Microsoft 365 2026 Wrapped
source_name: Microsoft 365 and Power Platform Community Blog
source_language: en
source_language_name: English
source_author: Milan Holemans
source_published_at: '2026-12-31'
source_type: article
faq:
- question: Wo speichert die CLI für Microsoft 365 ab v12 ihre Tokens?
  answer: Ab Version 12 legt die CLI Tokens im Credential-Store des Betriebssystems
    ab und nicht mehr in einer einfachen JSON-Datei.
- question: Wie lösche ich ein SharePoint Element mit der CLI für Microsoft 365 endgültig?
  answer: Gelöschte Elemente landen standardmässig im Papierkorb. Nur mit dem neuen
    permanenten Flag werden sie endgültig entfernt.
- question: Kann ich mit der CLI für Microsoft 365 Agents im Mandanten auflisten?
  answer: Ja, neue Befehle listen Entra Agents, Agent Blueprints und Blueprint Principals
    auf, und ein weiterer Befehl fügt einen Agent zu einer SharePoint Site hinzu.
---

## TL;DR

Die CLI für Microsoft 365 schliesst das Jahr mit 891 Befehlen und dem Major-Release v12 ab, das Standards verschärft: Tokens liegen neu im Credential-Store des Betriebssystems, gelöschte Elemente landen im Papierkorb, ausser das permanente Flag ist gesetzt, spo file add braucht Overwrite, und für viele Befehle sind Minimalberechtigungen dokumentiert. Neue Befehle listen Agents und Agent Blueprints im Mandanten auf.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Vor dem Upgrade auf v12 die zehn Breaking Changes prüfen, denn Löschungen landen neu im Papierkorb und Dateien werden nur noch mit Overwrite ersetzt.
- Security/Compliance: Tokens liegen neu im Credential-Store des Betriebssystems, und dokumentierte Minimalberechtigungen geben Apps nur den Zugriff, den sie brauchen.
- Makers: Vor einem SPFx-Update prüfen, ob spfx doctor und project upgrade die Versionen 1.23 und 1.24 abdecken.
