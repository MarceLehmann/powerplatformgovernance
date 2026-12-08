---
title: Microsoft 365 Lizenzen deaktivierter Benutzer mit Graph API und PowerShell
  zurückfordern
description: Automatisiertes Entfernen von Lizenzen deaktivierter Entra-Konten per
  Graph PowerShell, mit least-privilege Berechtigungen und geplanten Bereinigungen
  gegen unnötige Lizenzkosten.
date: '2026-12-08T10:37:22Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- security
- coe
content_type: curated_summary
curation_id: 6837edf2edf9986391306f4b
image:
  path: "/assets/img/curated/6837edf2edf9986391306f4b.png"
  alt: 'Governance-Karte: Disabled accounts can still hold paid licenses. Every license
    left on a leaver is budget quietly burning.'
permalink: "/de/posts/reclaim-microsoft-365-licenses-from-disabled-users-with-graph-api-and-6837edf2/"
translation_url: "/en/posts/reclaim-microsoft-365-licenses-from-disabled-users-with-graph-api-and-6837edf2/"
source_url: https://pnp.github.io/blog/post/use-graphapi-reclaim-microsoft365-licence-of-disabled-users/
source_site_url: https://pnp.github.io/
source_title: Use Graph API to Reclaim Microsoft 365 Licence of Disabled Users
source_name: Microsoft 365 and Power Platform Community Blog
source_language: en
source_language_name: English
source_author: Sujin Nelladath
source_published_at: '2026-12-08'
source_type: article
faq:
- question: Welche Graph API Berechtigungen brauche ich, um Microsoft 365 Lizenzen
    deaktivierter Benutzer zu entfernen?
  answer: Für das Entfernen genügt LicenseAssignment.ReadWrite.All, zum Lesen der
    Abonnements LicenseAssignment.Read.All; Microsoft empfiehlt diese Berechtigungen
    nach dem Prinzip der kleinstmöglichen Rechte.
- question: Wie finde ich lizenzierte deaktivierte Benutzer in Entra ID mit PowerShell?
  answer: Filtern Sie mit Get-MgUser über assignedLicenses/$count ne 0 und accountEnabled
    eq false, mit ConsistencyLevel eventual und dem Parameter All, um alle Konten
    zu erhalten.
- question: Wie gebe ich Microsoft 365 Lizenzen von deaktivierten Konten mit PowerShell
    frei?
  answer: Sammeln Sie die SkuIds der zugewiesenen Lizenzen und übergeben Sie sie an
    Set-MgUserLicense als RemoveLicenses mit leerer AddLicenses Liste; planen Sie
    das Skript regelmässig ein.
animation:
  video: /assets/img/animations/6837edf2edf9986391306f4b-de.mp4
  poster: /assets/img/animations/6837edf2edf9986391306f4b-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Ablauf mit drei Schritten zeigt das Filtern lizenzierter deaktivierter Entra-Benutzer mit \"Get-MgUser\", das Entfernen ihrer SkuIds mit \"Set-MgUserLicense\" und die regelmaessige Planung der Bereinigung."
---

## TL;DR

Deaktivierte Entra-Konten behalten oft ihre Microsoft 365 Lizenzen und binden unnötig Kosten. Mit Get-MgUser lassen sich lizenzierte deaktivierte Benutzer über assignedLicenses und accountEnabled filtern, danach entfernt Set-MgUserLicense jede SkuId. Statt breiter Berechtigungen bevorzugen LicenseAssignment.ReadWrite.All und LicenseAssignment.Read.All das Prinzip der kleinstmöglichen Rechte; eine geplante Ausführung hält Zuweisungen aktuell.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Planen Sie den Get-MgUser Filter für assignedLicenses und accountEnabled eq false und fordern Sie jede SkuId per Set-MgUserLicense zurück, da manuelle Pflege mit wachsender Benutzerzahl scheitert.
- Security/Compliance: Genehmigen Sie LicenseAssignment.ReadWrite.All und LicenseAssignment.Read.All statt breiter Benutzerrechte, damit die Automatisierung nach dem Prinzip der kleinstmöglichen Rechte arbeitet.
- Leadership/Business: Lizenzen deaktivierter Benutzer stehen anderen Mitarbeitenden nicht zur Verfügung; geplante Rückforderung kann unnötige Einkäufe vermeiden.
