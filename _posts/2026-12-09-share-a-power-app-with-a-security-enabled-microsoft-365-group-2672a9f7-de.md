---
title: Power App über eine sicherheitsaktivierte Microsoft 365 Gruppe teilen - PowerPlatformTip
  188
description: Aktiviere die Sicherheit der Microsoft 365 Gruppe hinter deinem Team
  und steuere App-Zugriff und SharePoint-Listenberechtigungen über diese eine Gruppe.
date: '2026-12-09T10:38:54Z'
author: governance_editorial
lang: de
toc: false
tags:
- security
- power-apps
- dataverse
- governance
content_type: curated_summary
curation_id: 2672a9f703b4ef161bdaf12c
image:
  path: "/assets/img/curated/2672a9f703b4ef161bdaf12c.png"
  alt: 'Governance-Karte: Stop sharing apps one person at a time. One security-enabled
    group runs app, data and team access.'
permalink: "/de/posts/share-a-power-app-with-a-security-enabled-microsoft-365-group-2672a9f7/"
translation_url: "/en/posts/share-a-power-app-with-a-security-enabled-microsoft-365-group-2672a9f7/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-188-share-power-apps-m365-group-security-enabled/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 188: Share a Power App the Easy Way with a Security-Enabled
  Microsoft 365 Group"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-08'
source_updated_at: '2026-12-08'
source_type: article
faq:
- question: Warum erscheint die Microsoft 365 Gruppe hinter meinem Team nicht bei
    der App-Freigabe?
  answer: Weil Gruppen aus Teams SecurityEnabled False haben. Aktiviere die Sicherheit
    mit Update-MgGroup, nach wenigen Minuten taucht die Gruppe im Freigabebereich
    auf.
- question: Kann ich Dataverse Sicherheitsrollen einer Microsoft 365 Gruppe zuweisen?
  answer: Nein, der Freigabedialog weist Dataverse Rollen nur Nutzern und Entra Sicherheitsgruppen
    zu. Erstelle ein Entra-Gruppenteam in der Umgebung und weise die Rolle diesem
    Team zu.
- question: Ändert das Aktivieren der Sicherheit an einer Microsoft 365 Gruppe etwas
    für bestehende Mitglieder?
  answer: Nein, Microsoft dokumentiert keine Änderung für Power Apps oder Microsoft
    365. Der Flag macht die Gruppe nur für die App-Freigabe wählbar und fähig, Sicherheitstoken
    zu empfangen.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/2672a9f703b4ef161bdaf12c-de.mp4
  poster: /assets/img/animations/2672a9f703b4ef161bdaf12c-de.poster.webp
  width: 800
  height: 450
  alt: "Drei Schritte zeigen den Zugriff ueber eine Microsoft 365 Gruppe: Sicherheit der Team Gruppe mit Update-MgGroup aktivieren, die Canvas App mit dieser Gruppe teilen und derselben Gruppe die SharePoint Listenberechtigung erteilen."
---

## TL;DR

Eine über Teams erstellte Microsoft 365 Gruppe hat SecurityEnabled standardmäßig auf False und taucht daher im Power Apps Freigabebereich nicht auf. Aktiviere sie mit Update-MgGroup (Gruppeneigentum und admin-consentierte Group.ReadWrite.All Berechtigung nötig), teile die App mit der Gruppe und erteile ihr die SharePoint-Listenberechtigung. Die Mitgliedschaft steuert dann App- und Listenzugriff; Dataverse-Rollen brauchen ein Entra-Gruppenteam.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Maker: Aktiviere die Sicherheit der Microsoft 365 Gruppe mit Update-MgGroup, bevor du teilst, füge dich selbst als Mitglied hinzu und nutze für Lösungs-Apps Set-PowerAppRoleAssignment, weil die Oberfläche Gruppen keinen Co-owner zuweisen kann.
- Admins/CoE: Plane Admin-Zustimmung für Group.ReadWrite.All ein und prüfe direkte Nutzerfreigaben sowie andere Gruppen, weil diese erhalten bleiben, wenn jemand das Team verlässt.
- Security/Compliance: Prüfe die effektiven Berechtigungen auf der Zielliste, vergib auf kleinster Ebene, etwa direkt auf der Liste, und teste den Zugriff auch ausserhalb der App.
