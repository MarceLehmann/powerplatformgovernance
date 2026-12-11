---
title: 'Ja/Nein-Triggerspalte: Power-Automate-Flow gezielt starten und Flagge zurücksetzen'
description: Wird eine eigene Ja/Nein-Spalte auf Ja gesetzt, läuft der Flow, gefiltert
  auf Ja, und setzt die Spalte im letzten Schritt auf Nein zurück.
date: '2026-12-11T07:12:31Z'
author: governance_editorial
lang: de
toc: false
tags:
- power-automate
- dataverse
- power-apps
- security
content_type: curated_summary
curation_id: d855eae2da6a4f161d5cf292
image:
  path: "/assets/img/curated/d855eae2da6a4f161d5cf292.png"
  alt: 'Governance-Karte: An explicit Yes column fires the flow only on intent. The
    flow resets it to No, so the flag doubles as a done signal.'
permalink: "/de/posts/yes-no-trigger-column-start-a-power-automate-flow-on-demand-and-reset-d855eae2/"
translation_url: "/en/posts/yes-no-trigger-column-start-a-power-automate-flow-on-demand-and-reset-d855eae2/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-190-trigger-column-yes-no-flow-canvas-app/
source_site_url: https://www.powerplatformtip.com/
source_title: 'PowerPlatformTip 190: A Yes/No Trigger Column That Starts a Flow and
  Resets Itself'
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-11'
source_type: article
faq:
- question: Wie verhindere ich, dass ein Power Automate Flow bei jeder Dataverse-Änderung
    auslöst?
  answer: Eine Ja/Nein-Spalte als Trigger anlegen, im Trigger nur diese Spalte auswählen
    und die Zeilen auf startflow eq true filtern, damit fremde Änderungen ignoriert
    werden.
- question: Warum setzt der Flow die Ja/Nein-Triggerspalte am Ende auf Nein zurück?
  answer: Das Zurücksetzen zeigt, dass der Lauf abgeschlossen ist, und macht die Flagge
    wiederverwendbar. Weil der Trigger nur auf Ja filtert, startet der Nein-Schreibvorgang
    keine neue Ausführung.
- question: Braucht ein Flow mit Ja/Nein-Triggerspalte in Dataverse eine Premium-Lizenz?
  answer: Ja, der Dataverse-Connector ist Premium, der Flow-Besitzer braucht Power
    Automate Premium oder Power Apps Premium. Die Variante über SharePoint läuft mit
    Standard-Connectors.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/d855eae2da6a4f161d5cf292-de.mp4
  poster: /assets/img/animations/d855eae2da6a4f161d5cf292-de.poster.webp
  width: 800
  height: 450
  alt: "Eine Dataverse-Zeile nutzt eine Ja/Nein-Spalte als gezielten Trigger: Spalte anlegen, den Trigger fuer geaenderte Zeilen auf Ja filtern, die Flow-Logik in einem Scope ausfuehren und danach die Spalte auf Nein zuruecksetzen."
---

## TL;DR

Eine Ja/Nein-Spalte wie Start Flow mit Standard Nein dient als absichtlicher Trigger. Der Flow nutzt den Dataverse-Trigger für geänderte Zeilen, wählt nur diese Spalte aus und filtert auf startflow eq true. Die Logik liegt in einem Scope, danach setzt ein Update die Spalte auf Nein, auch im Fehlerpfad. Da der Trigger nur auf Ja feuert, erzeugt das Zurücksetzen keine Endlosschleife.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Das Muster umsetzen mit Ja/Nein-Spalte, gefiltertem Trigger und Zurücksetzen als letztem Schritt sowie im Fehlerpfad, damit der Flow nur auf Absicht läuft und die Flagge als Fertig-Signal dient.
- Admins/CoE: Das Muster standardisieren, um unnötige Läufe durch laute Create/Modify-Trigger zu vermeiden; der Dataverse-Connector ist Premium, Flow-Besitzer brauchen Power Automate Premium, die SharePoint-Variante läuft mit Standard-Connectors.
- Security/Compliance: Schreibrechte auf die Trigger-Spalte einschränken, im Flow prüfen, ob die auslösende Person die Aktion auf dem Datensatz darf, und den Verbindungen nur die nötigen Rechte geben.
