---
title: 'Dynamischer Inhalt ohne Blitzsymbol: Ausdrücke in Power Automate Timeout und
  anderen Einstellungen'
description: Fehlt das Blitzsymbol für dynamischen Inhalt, ist ein Power Automate
  Feld nicht statisch. Zeichenketten wie Timeout nehmen getippte Ausdrücke an und
  werten sie zur Laufzeit aus.
date: '2026-12-15T07:31:04Z'
author: governance_editorial
lang: de
toc: false
tags:
- power-automate
- alm
- governance
content_type: curated_summary
curation_id: b6bd477f0d0d4693aa34344b
image:
  path: "/assets/img/curated/b6bd477f0d0d4693aa34344b.png"
  alt: 'Governance-Karte: A missing lightning bolt is a Designer choice, not a platform
    limit. Typed expressions work in plain string settings like Timeout.'
permalink: "/de/posts/dynamic-content-without-the-lightning-bolt-expressions-in-power-b6bd477f/"
translation_url: "/en/posts/dynamic-content-without-the-lightning-bolt-expressions-in-power-b6bd477f/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-195-dynamic-content-without-lightning-bolt/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 195: 'Dynamic Content Without the Lightning Bolt'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-15'
source_type: article
faq:
- question: Funktioniert das Power Automate Timeout mit einem Ausdruck, obwohl kein
    Blitzsymbol daneben steht?
  answer: Ja. Felder wie limit.timeout sind einfache ISO 8601 Zeichenketten im JSON,
    daher wird ein getippter Ausdruck akzeptiert und zur Laufzeit ausgewertet.
- question: Warum wirkt eine Power Automate Einstellung im Designer statisch, läuft
    aber dynamisch?
  answer: Der Blitz ist nur ein Designer-Komfort. Hinter jeder Aktion steckt JSON,
    und einfache Zeichenketten-Eigenschaften nehmen Ausdrücke an, auch ohne Auswahlliste.
- question: Wie übergebe ich einen dynamischen Timeout an eine Genehmigung oder Adaptive
    Card Aktion in Power Automate?
  answer: Im Trigger ein Zeichenkettenfeld wie cardTimeoutIso ergänzen, im Feld Timeout
    darauf verweisen und den Wert mit Coalesce als Fallback und einer Prüfung absichern.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/b6bd477f0d0d4693aa34344b-de.mp4
  poster: /assets/img/animations/b6bd477f0d0d4693aa34344b-de.poster.webp
  width: 800
  height: 450
  alt: "Ein Power Automate Flow wird konfiguriert, indem ein triggerbasierter Ausdruck in Timeout eingetippt, ein Coalesce Fallback hinzugefuegt, die Codeansicht geprueft und dann ein Testlauf ausgefuehrt wird."
---

## TL;DR

Fehlt in Power Automate neben einer Einstellung wie Timeout das Blitzsymbol für dynamischen Inhalt, nimmt das Feld trotzdem einen getippten Ausdruck an, solange es im zugrunde liegenden JSON eine einfache Zeichenkette ist. Der Ausdruck wird zur Laufzeit ausgewertet, sodass ein Flow verschiedene Aufrufer bedienen kann, statt ihn für jeden festen Wert zu duplizieren.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: In Felder ohne Blitzsymbol klicken, einen Ausdruck aus dem Trigger eintippen, bei fehlenden Werten einen Fallback mit coalesce ergänzen, dann Codeansicht und einen Testlauf prüfen.
- Admins/CoE: Der Designer kann dynamische Werte als statisch anzeigen, darum Flows in der Codeansicht prüfen und einen konfigurierbaren Flow duplizierten Hartcodierungen vorziehen, um Flow-Wildwuchs zu begrenzen.
