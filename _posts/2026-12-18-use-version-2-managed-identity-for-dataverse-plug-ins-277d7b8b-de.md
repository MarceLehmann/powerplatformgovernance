---
title: Managed Identity Version 2 für Dataverse-Plug-ins verwenden
description: Ein Leitfaden für Secret-freie Plug-ins mit Microsoft Entra Federation,
  signierten Assemblies und umgebungsspezifischen Identitätsbindungen.
date: '2026-12-18T13:31:06Z'
author: governance_editorial
lang: de
toc: false
tags:
- security
- environments
- alm
- dataverse
- ownership
content_type: curated_summary
curation_id: 277d7b8b503e3c7cf38d107b
image:
  path: "/assets/img/curated/277d7b8b503e3c7cf38d107b.png"
  alt: 'Governance-Karte: Remove stored secrets from Dataverse plug-ins. Trust only
    signed code in the right environment.'
permalink: "/de/posts/use-version-2-managed-identity-for-dataverse-plug-ins-277d7b8b/"
translation_url: "/en/posts/use-version-2-managed-identity-for-dataverse-plug-ins-277d7b8b/"
source_url: https://aidevme.com/power-platform-managed-identity-dataverse-plugins/
source_site_url: https://aidevme.com/
source_title: Power Platform Managed Identity for Dataverse Plug-ins
source_name: Practical AI, Copilot & Modern Development Insights
source_language: en
source_language_name: English
source_author: Zsolt Zombik
source_published_at: '2026-12-18'
source_type: article
faq:
- question: Wie greift ein Dataverse-Plug-in mit IManagedIdentityService auf Azure
    Key Vault zu?
  answer: Das Plug-in fordert über IManagedIdentityService ein Token an und ruft Key
    Vault mit diesem Bearer-Token auf, statt Zugangsdaten zu speichern.
- question: Was ändert sich beim Upgrade eines Dataverse-Plug-ins auf Managed Identity
    Version 2?
  answer: Version 2 verwendet SHA-256-Base64URL-Hashes von Aussteller und Betreff
    des Zertifikats in der Federated Identity Credential, und der Dataverse-Datensatz
    muss Version 2 enthalten.
- question: Warum gibt eine Dataverse-Managed-Identity-Konfiguration AADSTS700213
    zurück?
  answer: AADSTS700213 bedeutet, dass Entra ID keine passende Federated Identity Credential
    für den präsentierten Betreff findet, etwa wegen einer falschen Umgebung oder
    eines falschen Zertifikat-Hashes.
animation:
  video: /assets/img/animations/277d7b8b503e3c7cf38d107b-de.mp4
  poster: /assets/img/animations/277d7b8b503e3c7cf38d107b-de.poster.webp
  width: 800
  height: 450
  alt: "Eine Abfolge mit vier Schritten zeigt Managed Identity Version 2 fuer Dataverse-Plug-ins: Version 2 verwenden, Produktionsassemblies signieren, umgebungsspezifische Identitaetsbindungen erstellen und dann Azure-Zugriff per RBAC vergeben."
---

## TL;DR

Dataverse-Plug-ins können Azure-Ressourcen wie Key Vault über IManagedIdentityService und Microsoft Entra Workload Identity Federation aufrufen, ohne gespeicherte Zugangsdaten. Für neue und bestehende Plug-ins ist Version 2 vorgesehen. Produktionsassemblies müssen signiert sein, jede Umgebung braucht eigene Bindungen, und der Azure-Zugriff wird per RBAC vergeben.

{% include curated-attribution.html %}

## Bedeutung für Governance

- Makers: Legt Schlüssel für Drittanbieter-APIs in Key Vault ab, wenn das Ziel keine Entra-ID-Tokens akzeptiert, denn Managed Identity ersetzt diese Anforderung nicht.
- Admins/CoE: Richtet Version 2 mit einer Federated Identity Credential und einem Managed-Identity-Datensatz je Umgebung ein, weil die Vertrauenskennung die Umgebungs-ID enthält.
- Security/Compliance: Verlangt in der Produktion vertrauenswürdige Signaturzertifikate und prüft Azure-RBAC, denn unsignierter oder falsch signierter Code erhält kein Token und die Identität kann zentral geprüft oder entzogen werden.
