---
title: Use Version 2 Managed Identity for Dataverse Plug-ins
description: A practical guide to replacing plug-in secrets with Microsoft Entra federation,
  signed assemblies and environment-specific identity bindings.
date: '2026-12-18T13:31:06Z'
author: governance_editorial
lang: en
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
  alt: 'Governance card: Remove stored secrets from Dataverse plug-ins. Trust only
    signed code in the right environment.'
permalink: "/en/posts/use-version-2-managed-identity-for-dataverse-plug-ins-277d7b8b/"
translation_url: "/de/posts/use-version-2-managed-identity-for-dataverse-plug-ins-277d7b8b/"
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
- question: How does IManagedIdentityService let a Dataverse plug-in access Azure
    Key Vault?
  answer: The plug-in requests a token through IManagedIdentityService, then calls
    Key Vault with the returned bearer token instead of storing a credential.
- question: What changes when upgrading a Dataverse plug-in to managed identity version
    2?
  answer: Version 2 uses SHA-256 Base64URL hashes of the certificate issuer and subject
    in the federated identity subject, and the Dataverse record must use version 2.
- question: Why does a Dataverse managed identity setup return AADSTS700213?
  answer: AADSTS700213 means Entra ID found no federated credential matching the presented
    subject, commonly because an environment, certificate DN hash or other value is
    incorrect.
animation:
  video: /assets/img/animations/277d7b8b503e3c7cf38d107b-en.mp4
  poster: /assets/img/animations/277d7b8b503e3c7cf38d107b-en.poster.webp
  width: 800
  height: 450
  alt: "A four step sequence shows using Dataverse plug-ins with version 2 managed identity: use version 2, sign production assemblies, create environment specific identity bindings, then grant Azure access with RBAC."
---

## TL;DR

Dataverse plug-ins can call Azure resources such as Key Vault through IManagedIdentityService and Microsoft Entra workload identity federation, without stored credentials. Use version 2 for new and existing plug-ins, sign production assemblies, create one federated identity credential and managed identity record per environment, then grant Azure access with RBAC.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Keep third-party API keys in Key Vault when the target does not accept Entra ID tokens, because managed identity does not remove that requirement.
- Admins/CoE: Configure version 2 with one federated identity credential and managed identity record per environment, because the trust subject includes the environment ID.
- Security/Compliance: Require trusted code-signing certificates in production and review Azure RBAC, because unsigned or wrongly signed code receives no token and the identity can be audited or revoked centrally.
