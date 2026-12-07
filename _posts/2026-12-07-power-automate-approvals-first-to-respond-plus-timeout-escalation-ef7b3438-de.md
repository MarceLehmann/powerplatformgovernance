---
title: 'Power Automate Genehmigungen: Einer entscheidet, Timeout löst Eskalation aus'
description: Der Genehmigungstyp Approve/Reject - First to respond lässt den ersten
  Entscheider den Vorgang abschliessen; Timeout und Configure run after lösen die
  Eskalation aus, wenn niemand reagiert.
date: '2026-12-07T10:35:40Z'
author: governance_editorial
lang: de
toc: false
tags:
- governance
- power-automate
content_type: curated_summary
curation_id: ef7b3438e800ab0c6f147e59
image:
  path: "/assets/img/curated/ef7b3438e800ab0c6f147e59.png"
  alt: 'Governance-Karte: First to respond ends the waiting. A timeout turns silence
    into escalation.'
permalink: "/de/posts/power-automate-approvals-first-to-respond-plus-timeout-escalation-ef7b3438/"
translation_url: "/en/posts/power-automate-approvals-first-to-respond-plus-timeout-escalation-ef7b3438/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-186-approvals-first-to-respond-escalation-power-automate/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 186: Scale Approvals - One of Many Approves, Plus
  Deadline Escalation"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-07'
source_updated_at: '2026-12-07'
source_type: article
faq:
- question: Welchen Genehmigungstyp nutze ich in Power Automate, damit die erste Antwort
    genügt?
  answer: Wählen Sie den Genehmigungstyp Approve/Reject - First to respond und tragen
    Sie alle Manager in Assigned to ein, getrennt per Semikolon oder als Microsoft
    365 Gruppe.
- question: Wie eskaliere ich eine Power Automate Genehmigung, wenn bis zur Frist
    niemand reagiert?
  answer: Setzen Sie für die Genehmigungsaktion einen Timeout, zum Beispiel P2D, und
    lassen Sie den Eskalationsschritt über Configure run after nur bei has timed out
    ausführen.
- question: Warum zeigt mein Power Automate Approval nach dem Flow-Timeout noch ausstehend
    an?
  answer: Der Timeout beendet nur das Warten des Flows, die Anfrage bleibt im Genehmigungscenter
    offen, sodass eine späte Antwort noch eingehen kann, ohne Ihren Flow zu erreichen.
publisher_disclosure: Beide Publikationen werden von Marcel Lehmann herausgegeben.
animation:
  video: /assets/img/animations/ef7b3438e800ab0c6f147e59-de.mp4
  poster: /assets/img/animations/ef7b3438e800ab0c6f147e59-de.poster.webp
  width: 800
  height: 450
  alt: "Ein 3 Schritt Ablauf zeigt First to respond auswaehlen, alle Genehmiger in Assigned to eintragen und Timeout mit \"Configure run after\" fuer Eskalation nutzen, wenn niemand antwortet."
---

## TL;DR

Wählen Sie in Power Automate den Genehmigungstyp Approve/Reject - First to respond und tragen Sie alle Kandidaten in Assigned to ein, per Semikolon getrennt oder als Microsoft 365 Gruppe. Die erste Entscheidung schliesst den Vorgang ab. Setzen Sie einen Timeout wie P2D und verzweigen Sie per Configure run after auf has timed out in eine Eskalation.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Bauen Sie Sammelgenehmigungen mit First to respond und allen Kandidaten in Assigned to, setzen einen ISO 8601 Timeout und fangen ihn mit Configure run after has timed out ab, damit Anfragen eskalieren statt zu warten.
- Admins/CoE: Standardisieren Sie das Muster in Vorlagen und weisen Sie darauf hin, dass ein Timeout nur den Flow stoppt; die ursprüngliche Genehmigung bleibt im Genehmigungscenter offen und späte Antworten können dort ankommen.
