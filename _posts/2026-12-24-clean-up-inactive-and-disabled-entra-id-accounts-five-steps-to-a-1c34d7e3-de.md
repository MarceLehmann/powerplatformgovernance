---
title: 'Inaktive und deaktivierte Entra-Konten bereinigen: fünf Schritte für einen
  wiederholbaren Durchlauf'
description: Schwellenwerte in Tagen festlegen, Konten nach letzter Anmeldung listen,
  Teams, Gruppen und Lizenzen übergeben und dann monatlich deaktivieren oder löschen.
date: '2026-12-24T05:01:23Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- security
- ownership
- compliance
content_type: curated_summary
curation_id: 1c34d7e3df45ad31e1849f87
image:
  path: "/assets/img/curated/1c34d7e3df45ad31e1849f87.png"
  alt: 'Governance-Karte: Disabling an account ends nothing. It still owns Teams,
    groups and a paid license.'
permalink: "/de/posts/clean-up-inactive-and-disabled-entra-id-accounts-five-steps-to-a-1c34d7e3/"
translation_url: "/en/posts/clean-up-inactive-and-disabled-entra-id-accounts-five-steps-to-a-1c34d7e3/"
source_url: https://rencore.com/en/blog/clean-up-inactive-entra-accounts/
source_site_url: https://rencore.com/
source_title: How to clean up inactive and disabled accounts in Microsoft Entra ID
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Sven Seidenberg
source_published_at: '2026-11-03'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Welche Entra ID Lizenz brauche ich, um das Datum der letzten Anmeldung
    eines Nutzers zu sehen?
  answer: Die lastSignInDateTime Eigenschaft braucht Microsoft Entra ID P1 oder P2,
    automatische Zugriffsprüfungen inaktiver Nutzer sogar Entra ID Governance Lizenzierung.
- question: Löscht Microsoft Entra ID inaktive Konten automatisch von selbst?
  answer: Nein. Zugriffsprüfungen und Lifecycle Workflows in Entra ID Governance wirken
    auf das Konto, listen aber nicht, welche Teams, Gruppen und Lizenzen es noch besitzt.
- question: Was passiert mit Teams und Lizenzen, wenn das Entra Konto einer Mitarbeiterin
    deaktiviert wird?
  answer: Nichts wird automatisch entfernt. Die Lizenzen laufen weiter, und das Konto
    kann alleiniger Besitzer eines Teams bleiben, bis jemand den Besitz überträgt.
animation:
  video: /assets/img/animations/1c34d7e3df45ad31e1849f87-de.mp4
  poster: /assets/img/animations/1c34d7e3df45ad31e1849f87-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Fuenf Schritte Ablauf zeigt Schwellenwerte festlegen, Konten nach letzter Anmeldung listen, Teams und Gruppen uebergeben, Lizenzen zurueckholen und Konten monatlich oder quartalsweise deaktivieren oder loeschen."
---

## TL;DR

Deaktivierte Konten in Microsoft Entra ID behalten ihre Lizenzen, Gruppenmitgliedschaften und den Besitz von Teams, Gruppen, Seiten und OneDrive, bis sie jemand entfernt. Legen Sie Inaktivitätsschwellen für interne Nutzer und Gäste getrennt fest, listen Sie Konten nach letzter Anmeldung, was Entra ID P1 oder P2 voraussetzt, übergeben Sie den Besitz und löschen Sie monatlich oder quartalsweise mit Dokumentation.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Admins/CoE: Führen Sie den Fünf-Schritte-Durchlauf monatlich oder quartalsweise aus, übertragen Sie den Team- und Gruppenbesitz vor der Deaktivierung und dokumentieren Sie jede Entscheidung als Nachweis.
- Security/Compliance: Aktivierte, aber inaktive Konten sind das grössere Risiko, weil sie sich noch mit schwachen Passwörtern oder ohne MFA anmelden können; schreiben Sie Schwellenwerte und Ausnahmen als Regel fest.
- Leadership/Business: Deaktivierte Konten von Leavern und Gästen kosten jeden Monat Lizenzgebühren, ein wiederkehrender Durchlauf macht daraus freigesetztes Budget.
