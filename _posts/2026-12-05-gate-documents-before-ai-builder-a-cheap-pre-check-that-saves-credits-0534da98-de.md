---
title: 'Dokumente vor AI Builder filtern: Eine günstige Vorprüfung, die Credits spart'
description: Die Dokumentenverarbeitung von AI Builder rechnet pro Seite ab. Eine
  kostenlose Power Automate Vorprüfung filtert nach Dateityp, Größe und Schlüsselwörtern,
  bevor das Modell startet.
date: '2026-12-05T10:31:59Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- power-automate
content_type: curated_summary
curation_id: 0534da9818cf0bfcbf9e19fa
image:
  path: "/assets/img/curated/0534da9818cf0bfcbf9e19fa.png"
  alt: 'Governance-Karte: Every page you send to AI Builder burns credits, even the
    ones with no business value. Gate the junk before the model.'
permalink: "/de/posts/gate-documents-before-ai-builder-a-cheap-pre-check-that-saves-credits-0534da98/"
translation_url: "/en/posts/gate-documents-before-ai-builder-a-cheap-pre-check-that-saves-credits-0534da98/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-184-ai-builder-document-pre-check-power-automate/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 184: Gate Documents Before AI Builder – A Cheap Pre-Check
  That Saves Credits"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-05'
source_updated_at: '2026-12-05'
source_type: article
faq:
- question: Wie verhindere ich, dass Power Automate unnütze E-Mail-Anhänge an AI Builder
    schickt?
  answer: 'Drei Bedingungen vor der AI Builder Aktion filtern: erlaubte Dateiendungen,
    Größenbereich und ein Schlüsselwort im Dateinamen. Nur wer alle drei besteht,
    erreicht das Modell.'
- question: Wo sehe ich, wie viel AI Builder Kapazität meine Vorprüfung einspart?
  answer: AI Builder Kapazität und Nutzung stehen im Power Platform Admin Center.
    Vergleichen Sie vor und nach der Änderung und nutzen Sie Ihr Skip-Protokoll zur
    Zuordnung.
- question: Was tun, wenn Dateinamen kein verlässliches Schlüsselwort für die Vorprüfung
    liefern?
  answer: Endungs- und Größenprüfung beibehalten, das Schlüsselwort aber gegen einen
    günstigen Textauszug aus Thumbnail oder erster OCR-Seite prüfen statt gegen den
    Dateinamen.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/0534da9818cf0bfcbf9e19fa-de.mp4
  poster: /assets/img/animations/0534da9818cf0bfcbf9e19fa-de.poster.webp
  width: 800
  height: 450
  alt: "Eine Power Automate Vorpruefung filtert Anhaenge nach Endung, Groesse und Schluesselwort, dann gehen nur passende Dateien an AI Builder und Uebersprungenes wird protokolliert."
---

## TL;DR

Die Dokumentenverarbeitung mit AI Builder kostet Kapazität pro Seite, deshalb verbrennen Signaturbilder, leere Scans und AGB-Anhänge Credits ohne Nutzen. Vor dem Modellaufruf baut man in Power Automate eine kostenlose Vorprüfung ein: Zuladeliste für Dateiendungen, ein Größenbereich bei rund 20 KB bis 20 MB und ein Schlüsselwortabgleich im Dateinamen. Nur Dateien, die alle Prüfungen bestehen, erreichen das Modell; Übersprungenes wird protokolliert.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Vor jeder AI Builder Dokumentenverarbeitung eine Bedingung mit Endung-, Größen- und Schlüsselwortprüfung einbauen, übersprungene Anhänge mit Grund protokollieren und Schwellenwerte regelmässig nachjustieren.
- Admins/CoE: Modellaufrufe, verarbeitete Seiten und Verbrauch im Power Platform Admin Center vor und nach der Änderung an vergleichbaren Postfächern vergleichen, denn die Skip-Quote allein belegt keine Einsparung.
- Security/Compliance: Dateinamen können vertrauliche Details enthalten, deshalb Run-Historie einschränken und im Protokoll lieber eine interne Referenz als den vollen Dateinamen ablegen.
- Leadership/Business: Die Vorprüfung stoppt bezahlte Verarbeitung von nutzlosen Anhängen und beschleunigt Flows, ohne Premium-Konnektoren zu benötigen.
