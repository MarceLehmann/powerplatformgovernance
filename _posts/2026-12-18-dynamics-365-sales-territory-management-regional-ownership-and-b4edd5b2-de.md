---
title: 'Dynamics 365 Sales Territory Management: Regionale Verantwortung und Kontozuweisung
  gestalten'
description: Territorien in Dynamics 365 Sales aufbauen, Mitgliedschaft von Datensatzownership
  trennen und Kontozuweisung mit Power Automate inklusive Ausnahmequeue automatisieren.
date: '2026-12-18T07:31:16Z'
author: governance_editorial
lang: de
toc: false
tags:
- ownership
- dataverse
- power-automate
content_type: curated_summary
curation_id: b4edd5b20270f3c928a6d611
image:
  path: "/assets/img/curated/b4edd5b20270f3c928a6d611.png"
  alt: 'Governance-Karte: Territory membership is not record ownership. Assigning
    a region never assigns the account.'
permalink: "/de/posts/dynamics-365-sales-territory-management-regional-ownership-and-b4edd5b2/"
translation_url: "/en/posts/dynamics-365-sales-territory-management-regional-ownership-and-b4edd5b2/"
source_url: https://softchief.com/dynamics-365-sales-territory-management/
source_site_url: https://softchief.com/
source_title: 'Dynamics 365 Sales Territory Management: How to Design Regional Ownership
  and Account Assignment Rules'
source_name: Softchief
source_language: en
source_language_name: English
source_author: Softchief
source_published_at: '2026-12-18'
source_type: article
faq:
- question: Wer ist Owner eines Kontos, das einem Dynamics 365 Sales Territory zugewiesen
    wurde?
  answer: Nicht automatisch der Territory-Mitgliederkreis. Territory-Mitgliedschaft
    und Datensatzownership sind getrennt; der Account Owner ändert sich nur durch
    eine eigene Zuweisungsaktion.
- question: Darf ein Manager in Dynamics 365 Sales mehrere Territorien gleichzeitig
    leiten?
  answer: Nein. Ein Nutzer kann laut Microsoft nur ein Territorium als Manager verantworten;
    breitere Verantwortung abbilden Sie über ein übergeordnetes Territorium.
- question: Wann ist statt Power Automate ein Plug-in für die Territory-Zuweisung
    von Konten sinnvoll?
  answer: Wenn ein Konto ohne gültiges Territory nicht speicherbar sein soll, denn
    nur ein synchrones Plug-in kann den Speichervorgang bei fehlgeschlagener Validierung
    abweisen.
animation:
  video: /assets/img/animations/b4edd5b20270f3c928a6d611-de.mp4
  poster: /assets/img/animations/b4edd5b20270f3c928a6d611-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Power Automate Flow pruift Geodaten, gleicht eine Territory Mappingtabelle ab, setzt das Territory Lookup des Kontos und weist danach den Owner separat zu."
---

## TL;DR

Dynamics 365 Sales unterstützt Territorien mit Hierarchie, Manager und Mitgliedern, doch die Mitgliedschaft macht niemanden zum Owner der Konten. Die Zuweisung läuft über das territoryid-Feld, automatisiert mit einem Power Automate Flow, der Geodaten prüft, eine Mappingtabelle abgleicht, das Territory-Feld setzt und den Owner separat zuweist. Nicht zuordenbare Konten landen in einer Queue; ein Nutzer kann nicht mehrere Territorien managen.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Power Automate Kontozuweisung auf eine Territory-Mappingtabelle stützen, Geodaten vorab normalisieren und nicht passende Konten in eine Queue statt zu einem beliebigen Owner leiten.
- Admins/CoE: Vor der Konfiguration prüfen, ob die hierarchische Territory-Beziehung aktiviert ist; ein Nutzer kann nicht mehrere Territorien managen, dafür gibt es Parent-Territorien.
- Security/Compliance: Die Territory-Hierarchie ist keine Alternative zum Business Unit Sicherheitsmodell von Dataverse; Mitgliedschaft verleiht keine Datensatzownership.
- Leadership/Business: Territorien nach Umsatzpotenzial und Vertriebskapazität bemessen, nicht nur nach Kontenzahl, denn 120 Mittelstandskonten und 40 Enterprise-Konten bedeuten unterschiedliche Arbeit.
