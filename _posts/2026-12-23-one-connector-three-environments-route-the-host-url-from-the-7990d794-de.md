---
title: 'Ein Connector, drei Umgebungen: Host-URL aus der Verbindung steuern'
description: Mit der Richtlinienvorlage Set host URL und einem Verbindungsparameter
  ruft ein einziger Connector je Umgebung das richtige Backend auf; beim Lösungsimport
  wählt man die passende Verbindung.
date: '2026-12-23T07:30:46Z'
author: governance_editorial
lang: de
toc: false
tags:
- alm
- environments
- security
- governance
- power-automate
content_type: curated_summary
curation_id: 7990d794e35239c9397f608e
image:
  path: "/assets/img/curated/7990d794e35239c9397f608e.png"
  alt: 'Governance-Karte: One connector, three environments. The host belongs in the
    connection, not in a copy of the connector.'
permalink: "/de/posts/one-connector-three-environments-route-the-host-url-from-the-7990d794/"
translation_url: "/en/posts/one-connector-three-environments-route-the-host-url-from-the-7990d794/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-203-one-connector-three-environments-host-url-policy/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 203: 'One Connector, Three Environments - Route the
  Host URL From the Connection'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-23'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Wie ruft ein benutzerdefinierter Connector in Dev, Test und Prod unterschiedliche
    Backends auf?
  answer: Ergänze einen Verbindungsparameter wie hostUrl und die Richtlinienvorlage
    Set host URL mit @connectionParameters('hostUrl'). Die Verbindung jeder Umgebung
    liefert dann ihre eigene Backend-Adresse.
- question: Funktioniert die Richtlinienvorlage Set host URL mit URLs hinter einem
    lokalen Datengateway?
  answer: Nein, die Richtlinie Set host URL unterstützt keine Gateway-URLs. Bei lokalen
    APIs hinter einem Datengateway bleibt der Host auf dem General-Tab stehen.
- question: Wie verhindere ich, dass jemand über die dynamische Host-URL einen nicht
    freigegebenen API-Endpunkt ansteuert?
  answer: Die Vorlage prüft das Ziel nicht vor dem Versand. Prüfe den endgültigen
    HTTPS-Host gegen eine freigegebene Liste je Umgebung und nutze pro Ziel einen
    eigenen API-Schlüssel.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/7990d794e35239c9397f608e-de.mp4
  poster: /assets/img/animations/7990d794e35239c9397f608e-de.poster.webp
  width: 800
  height: 450
  alt: "Die Abfolge zeigt hostUrl als Verbindungsparameter, Set host URL mit einem Ausdruck fuer Verbindungsparameter, die Backend-Adresse pro Verbindung und die Zuordnung per Verbindungsreferenz je Umgebung."
---

## TL;DR

Ein benutzerdefinierter Connector kann je Umgebung ein anderes Backend aufrufen, wenn ein Verbindungsparameter wie hostUrl über @connectionParameters(&\#39;hostUrl&\#39;) in die Richtlinienvorlage Set host URL einfliesst. Wer die Verbindung erstellt, gibt die Backend-Adresse ein. Lösungsflows hängen an der Verbindungsreferenz, dieselbe Lösung läuft in jeder Stufe, dahinter wechselt nur die Verbindung. Benutzerdefinierte Connectors brauchen einen Premium-Plan.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Maker: Ersetze Connector-Kopien pro Stufe durch einen Connector: hostUrl als Verbindungsparameter in der apiProperties.json ergänzen (über paconn oder pac connector) und die Richtlinie Set host URL mit @connectionParameters(&\#39;hostUrl&\#39;) setzen. Änderungen am API-Host werden so ein einziges Edit.
- Admins/CoE: Die Pipeline liefert dieselbe Lösung; beim Import bekommt jede Verbindungsreferenz die Verbindung mit dem Host dieser Umgebung. Beachte: Die Richtlinie unterstützt keine Gateway-URLs, bei lokalen APIs bleibt der Host auf dem General-Tab.
- Security/Compliance: Vor dem Versand mit dem API-Schlüssel prüft nichts das Ziel. Begrenze, wer Verbindungen erstellen darf, prüfe den endgültigen HTTPS-Host gegen eine freigegebene Liste je Umgebung und nutze pro Ziel einen eigenen Schlüssel.
