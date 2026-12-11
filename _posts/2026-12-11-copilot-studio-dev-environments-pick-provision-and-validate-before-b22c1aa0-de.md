---
title: 'Copilot Studio Entwicklungsumgebungen: auswählen, einrichten und prüfen'
description: 'Praxisleitfaden für Microsoft 365- und Power Platform-Umgebungen für
  Copilot Studio: Lizenzierung, Sandbox-Änderungen und Validierung vor dem Bauen.'
date: '2026-12-11T19:13:35Z'
author: governance_editorial
lang: de
toc: false
tags:
- environments
- copilot-studio
content_type: curated_summary
curation_id: b22c1aa0466323a4ede9621a
image:
  path: "/assets/img/curated/b22c1aa0466323a4ede9621a.png"
  alt: 'Governance-Karte: One service unlocked does not unlock them all. Verify licences
    and permissions before you build.'
permalink: "/de/posts/copilot-studio-dev-environments-pick-provision-and-validate-before-b22c1aa0/"
translation_url: "/en/posts/copilot-studio-dev-environments-pick-provision-and-validate-before-b22c1aa0/"
source_url: https://pnp.github.io/blog/post/setting-up-microsoft-365-development-environment-copilot-studio/
source_site_url: https://pnp.github.io/
source_title: 'Setting Up a Microsoft 365 Development Environment for Copilot Studio:
  A Practical Guide'
source_name: Microsoft 365 & Power Platform Community Blog
source_language: en
source_language_name: English
source_author: Maycon de Novaes Batista
source_published_at: '2026-12-08'
source_type: article
faq:
- question: Enthält die Microsoft 365 E5 Developer Sandbox alle Funktionen von Copilot
    Studio?
  answer: Nein, die E5 Developer Sandbox umfasst nicht automatisch alle Copilot-Studio-Funktionen.
    Prüfen Sie die Lizenzierung, bevor Sie mit dem Bau beginnen.
- question: Was hat sich im Microsoft 365 Developer Program im November 2026 geändert?
  answer: Microsoft führte eine neue Sandbox-Bereitstellung, Verifizierung des Abrechnungskontos,
    optionale Copilot-Add-ons und Credits ein und mustert alte Sandboxes aus.
- question: Wie prüfe ich eine Power Platform Umgebung vor dem Bau eines Copilot Studio
    Agenten?
  answer: Mit dem richtigen Organisationskonto anmelden, die vorgesehene Umgebung
    wählen, Berechtigungen und Lizenz bestätigen, dann einen einfachen Agenten testen,
    speichern und erneut öffnen.
---

## TL;DR

Die Einrichtung von Copilot Studio hängt von Tenants, Power Platform-Umgebungen, Lizenzierung und Berechtigungen ab, und ein Dienst schaltet die anderen nicht frei: die E5 Developer Sandbox enthält nicht jede Copilot-Studio-Funktion. Die Developer-Programm-Änderungen von November 2026 bringen Kontoverifizierung der Abrechnung, optionale Copilot-Add-ons und Credits sowie die Ausmusterung alter Sandboxes. Wählen Sie die passende Umgebung und prüfen Sie Anmeldung, Berechtigungen und einen Test-Agenten.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Umgebungstyp zur Lösung passend wählen, von E5-Sandbox bis Copilot-Studio-Testversion, und die Prüfschritte vor dem Bauen durchführen, damit Konfigurationslücken früh auffallen.
- Admins/CoE: Die Änderungen am Developer-Programm von November 2026 verfolgen und Kollegen mit alten Sandboxes helfen, Ressourcen vor deren Ablauf zu sichern.
- Security/Compliance: Berechtigungen und Lizenzierung der vorgesehenen Umgebung prüfen, bevor Integrationen SharePoint, Graph oder Power Automate anfassen.
