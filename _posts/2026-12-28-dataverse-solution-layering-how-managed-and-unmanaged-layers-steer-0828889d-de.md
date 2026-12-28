---
title: 'Dataverse-Layering verstehen: Wie Managed- und Unmanaged-Layer Anpassungen
  steuern'
description: Managed Layer liegen unter einem unmanaged aktiven Layer, der sie übersteuern
  kann. So prüfen Sie die Layer-Reihenfolge und entfernen aktive Anpassungen mit Bedacht.
date: '2026-12-28T07:30:55Z'
author: governance_editorial
lang: de
toc: false
tags:
- alm
- dataverse
- environments
- governance
- power-apps
content_type: curated_summary
curation_id: '0828889d15a8ba1b09c1bdef'
image:
  path: "/assets/img/curated/0828889d15a8ba1b09c1bdef.png"
  alt: 'Governance-Karte: A successful import does not mean your change is in charge.
    Check the solution layers first.'
permalink: "/de/posts/dataverse-solution-layering-how-managed-and-unmanaged-layers-steer-0828889d/"
translation_url: "/en/posts/dataverse-solution-layering-how-managed-and-unmanaged-layers-steer-0828889d/"
source_url: https://softchief.com/dataverse-solution-layering/
source_site_url: https://softchief.com/
source_title: 'Dataverse Solution Layering Explained: How Managed and Unmanaged Layers
  Influence Customization Behaviour'
source_name: Softchief Technologies
source_language: en
source_language_name: English
source_author: Softchief Author
source_published_at: '2026-12-28'
source_type: article
faq:
- question: Wie kann ich prüfen, welche Lösungen eine Tabelle oder ein Formular in
    Dataverse geändert haben?
  answer: Komponente in der Lösung auswählen, dann Advanced und See solution layers
    öffnen. Die Liste zeigt Lösung, Publisher und Reihenfolge, der zuletzt geltende
    Layer steht oben.
- question: Warum sind meine Anpassungen nach dem Import einer managed Lösung nicht
    sichtbar?
  answer: Meist liegt ein unmanaged aktiver Layer über den managed Layern, oder eine
    andere Lösung oder Merge-Verhalten bei Formularen und Ansichten hält die alte
    Definition wirksam.
- question: Wie entferne ich unmanaged Anpassungen von einer Dataverse Komponente?
  answer: In See solution layers den unmanaged Layer auswählen und Remove active customizations
    wählen. Das ist unwiderruflich und scheitert, wenn der unmanaged Layer der Basis
    Layer ist.
animation:
  video: /assets/img/animations/0828889d15a8ba1b09c1bdef-de.mp4
  poster: /assets/img/animations/0828889d15a8ba1b09c1bdef-de.poster.webp
  width: 800
  height: 450
  alt: "Eine Dataverse Komponente wird in ihrer Loesung geoeffnet, die Layerliste wird ueber Advanced und See solution layers geprueft, dann wird der unmanaged Layer gewaehlt und Remove active customizations verwendet."
---

## TL;DR

Dataverse legt Anpassungen in Layern ab: managed Layer unten, ein unmanaged aktiver Layer oben, der alle übersteuern kann. Ignoriert Dataverse nach einem Import die neue Lösung, steckt meist der aktive Layer dahinter, eine andere Lösung oder Merge-Verhalten bei Formularen und Ansichten. Mit See solution layers in Power Apps prüfen Sie die Reihenfolge, mit Remove active customizations entfernen Sie den unmanaged Layer; das ist unwiderruflich.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Bevor Sie eine scheinbar wirkungslose Lösung erneut importieren, öffnen Sie See solution layers der Komponente; ein unmanaged aktiver Layer darüber kann sie blockieren, und das Entfernen ist unwiderruflich.
- Admins/CoE: Verbieten Sie direkte Anpassungen in der Produktivumgebung und verteilen Sie alles als managed Lösung; Update behält entfernte Komponenten, Upgrade löscht sie, das müssen Sie bewusst wählen.
- Leadership/Business: Ein erfolgreicher Import ist kein Beweis; verlangen Sie eine Prüfung zentraler Szenarien nach dem Deployment, da Merge-Verhalten bei Formularen und Ansichten alte Definitionen wirksam halten kann.
