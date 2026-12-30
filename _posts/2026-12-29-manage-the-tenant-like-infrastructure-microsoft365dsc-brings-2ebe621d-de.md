---
title: 'Tenant wie Infrastruktur verwalten: Microsoft365DSC bringt Configuration as
  Code nach Microsoft 365'
description: Mirko Peters zeigt, wie Sie die Microsoft 365 Tenant Konfiguration mit
  Microsoft365DSC als Code exportieren, vergleichen und bereitstellen, Drift erkennen
  und wo die neuen Graph APIs passen.
date: '2026-12-29T19:31:39Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- alm
- security
content_type: curated_summary
curation_id: 2ebe621da01ec24777b6cbf5
image:
  path: "/assets/img/curated/2ebe621da01ec24777b6cbf5.png"
  alt: 'Governance-Karte: Your tenant configuration is code. Export it, compare it,
    deploy it like infrastructure.'
permalink: "/de/posts/manage-the-tenant-like-infrastructure-microsoft365dsc-brings-2ebe621d/"
translation_url: "/en/posts/manage-the-tenant-like-infrastructure-microsoft365dsc-brings-2ebe621d/"
source_url: https://www.spreaker.com/episode/microsoft365dsc-and-configuration-as-code-managing-your-tenant-like-infrastructure--77062330
source_site_url: https://www.spreaker.com/
source_title: 'Microsoft365DSC and Configuration as Code: Managing Your Tenant Like
  Infrastructure'
source_name: M365.FM Podcast (Spreaker)
source_language: en
source_language_name: English
source_author: Mirko Peters
source_published_at: '2026-12-29'
source_type: article
submitted_by:
  publish_credit: true
  name: Mirko Peters
  linkedin: https://www.linkedin.com/in/m365showpodcast/
faq:
- question: Was macht Microsoft365DSC mit einem Microsoft 365 Tenant?
  answer: Es exportiert die Tenant-Konfiguration als Code, damit Sie sie mit dem Live-Zustand
    vergleichen und neu bereitstellen können, wie bei Infrastruktur üblich.
- question: Wie erkenne ich Konfigurationsdrift in meinen Microsoft 365 Einstellungen?
  answer: Exportieren Sie die Konfiguration mit Microsoft365DSC und vergleichen Sie
    sie mit dem bereitgestellten Tenant; die Unterschiede zeigen Drift durch handgesetzte
    Änderungen.
- question: Welche Rolle spielen die neuen Graph APIs beim Verwalten des Tenants als
    Code?
  answer: Die neuen Graph APIs passen in den Ablauf aus Export, Vergleich und Bereitstellung
    der Tenant-Konfiguration und ergänzen den Configuration-as-Code-Ansatz.
animation:
  video: /assets/img/animations/2ebe621da01ec24777b6cbf5-de.mp4
  poster: /assets/img/animations/2ebe621da01ec24777b6cbf5-de.poster.webp
  width: 800
  height: 450
  alt: "Drei Schritte zeigen den Microsoft365DSC Ablauf fuer einen Microsoft 365 Tenant: Konfiguration als Code exportieren, mit dem Live Tenant vergleichen und danach konsistent bereitstellen."
---

## TL;DR

Behandeln Sie den Microsoft 365 Tenant wie Infrastruktur: mit Microsoft365DSC exportieren Sie die Tenant-Konfiguration als Code, vergleichen sie mit dem bereitgestellten Zustand und stellen sie konsistent wieder bereit. Der Export-Vergleich-Deploy-Zyklus macht handgesetzte Änderungen sichtbar, und die neuen Graph APIs lassen sich in diesen Configuration-as-Code-Ansatz einfügen.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Exportieren Sie die Tenant-Konfiguration mit Microsoft365DSC, legen sie als Code ab und vergleichen Sie regelmässig, damit handgesetzte Drift sichtbar wird, statt unbemerkt anzuwachsen.
- Security/Compliance: Nutzen Sie den exportierten Stand als Prüfbasis; der Vergleich mit dem Live-Tenant zeigt unautorisierte Änderungen an Tenant-Einstellungen.
- Leadership/Business: Fragen Sie, wie Tenant-Einstellungen heute dokumentiert und wiederhergestellt werden; Konfiguration als Code macht Prüfung und Wiederherstellung wiederholbar statt manuell.
