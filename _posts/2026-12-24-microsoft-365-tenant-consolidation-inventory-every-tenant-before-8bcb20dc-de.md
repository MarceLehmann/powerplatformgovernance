---
title: 'Microsoft 365 Tenant-Konsolidierung: Jeden Tenant inventarisieren, bevor etwas
  umzieht'
description: 'Weniger Tenants bedeuten weniger Admins und eine Policy-Baseline. Fünf
  Schritte: jeden Tenant inventarisieren, Move, Merge oder Retire klassifizieren,
  Identität prüfen, Ziel-Governance festlegen.'
date: '2026-12-24T05:01:12Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- ownership
- power-apps
- power-automate
- compliance
content_type: curated_summary
curation_id: 8bcb20dc19660744bd9ab0b6
image:
  path: "/assets/img/curated/8bcb20dc19660744bd9ab0b6.png"
  alt: 'Governance-Karte: Merging tenants moves the clutter too. Inventory every tenant
    before anything moves.'
permalink: "/de/posts/microsoft-365-tenant-consolidation-inventory-every-tenant-before-8bcb20dc/"
translation_url: "/en/posts/microsoft-365-tenant-consolidation-inventory-every-tenant-before-8bcb20dc/"
source_url: https://rencore.com/en/blog/plan-m365-tenant-consolidation/
source_site_url: https://rencore.com/
source_title: How to plan a Microsoft 365 tenant consolidation
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Sven Seidenberg
source_published_at: '2026-11-20'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Senkt eine Microsoft 365 Tenant-Konsolidierung automatisch die Lizenzkosten?
  answer: Nein. Kosten sinken erst, wenn doppelte Lizenzen, inaktive Nutzer und ungenutzte
    Workspaces vor dem Umzug per Inventar gefunden und entfernt werden.
- question: Wann sollten Unternehmen Microsoft 365 Tenants getrennt lassen statt sie
    zusammenzulegen?
  answer: Bei rechtlichen Vorgaben, Datenresidenz, einem zum Verkauf stehenden Tochterunternehmen
    oder unterschiedlichen Sicherheitsregimen, jeweils mit einheitlicher Governance-Baseline.
- question: Was muss vor der Zusammenführung von Identitäten und externem Zugriff
    in Entra ID geprüft werden?
  answer: Prüfen, welche Nutzer in mehreren Tenants existieren, welche Guests Zugriff
    haben und welche Apps und Freigabelinks von der alten Domain abhängen, dann die
    Identitätszusammenführung sequenziell testen.
animation:
  video: /assets/img/animations/8bcb20dc19660744bd9ab0b6-de.mp4
  poster: /assets/img/animations/8bcb20dc19660744bd9ab0b6-de.poster.webp
  width: 800
  height: 450
  alt: "Eine Abfolge mit fuenf Schritten zeigt die Planung der Tenant-Konsolidierung: entscheiden, inventarisieren, klassifizieren, Identitaet und Zugriff pruefen, dann die Ziel-Governance festlegen und vergleichen."
---

## TL;DR

Eine Tenant-Konsolidierung fasst mehrere Microsoft 365 Tenants zusammen, sodass ein Satz Policies, Admins und Identitäten gilt. Der Plan hat fünf Schritte: entscheiden, ob konsolidiert wird, jeden Tenant mit Teams, Sites, Gruppen, Apps, Flows, Guests und Lizenzen samt Eigentümern und Aktivität inventarisieren, Elemente als Move, Merge, Retire oder Keep einstufen, Identität, Zugriff und Residency prüfen, dann die Ziel-Governance festlegen und danach vergleichen.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Jeden Tenant vor dem Umzug in einer Liste mit Eigentümer und letzter Aktivität inventarisieren und inaktive sowie besitzerlose Workspaces zuerst zur Stilllegung markieren, damit kein Ballast mitkommt.
- Security/Compliance: Pro Tenant doppelte Nutzer, Guests, Freigabelinks und Datenresidenzregeln prüfen und die Entra ID Identitätszusammenführung mit eigener Sequenz und Tests planen, damit Links und Gastkonten am Umzugstag nicht brechen.
- Leadership/Business: Zuerst entscheiden, ob eine Konsolidierung passt, denn rechtliche Gründe, Datenresidenz oder ein geplanter Verkauf können getrennte Tenants erfordern, und Lizenzkosten sinken nur, wenn Duplikate und ungenutzte Posten entfernt werden.
