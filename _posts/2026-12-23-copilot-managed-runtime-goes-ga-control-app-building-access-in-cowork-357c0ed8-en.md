---
title: 'Copilot Managed Runtime goes GA: control app building access in Cowork, Code
  and Copilot Studio'
description: Build access and use access to Copilot Managed Runtime apps are controlled
  separately, via settings, spending policies, the Power Platform CLI and Power Apps
  Premium.
date: '2026-12-23T13:31:11Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- copilot-studio
- security
- power-apps
content_type: curated_summary
curation_id: 357c0ed8022255dd90b3b277
image:
  path: "/assets/img/curated/357c0ed8022255dd90b3b277.png"
  alt: 'Governance card: Frontier enrollment is not an access gate. The gate opens
    for everyone when a feature graduates.'
permalink: "/en/posts/copilot-managed-runtime-goes-ga-control-app-building-access-in-cowork-357c0ed8/"
translation_url: "/de/posts/copilot-managed-runtime-goes-ga-control-app-building-access-in-cowork-357c0ed8/"
source_url: https://brightideasagency.com/blog/2026-12-copilot-managed-runtime-goes-ga-how-to-control-access-to-app-building-in-copilot-cowork-code-and-copilot-studio
source_site_url: https://brightideasagency.com/
source_title: 'Copilot Managed Runtime Goes GA: How to Control Access to App Building
  in Copilot Cowork, Code and Copilot Studio'
source_name: Bright Ideas Agency
source_language: en
source_language_name: English
source_author: Sadie Pepperrell
source_published_at: '2026-12-23'
source_type: article
faq:
- question: Can I let users into Copilot Cowork without letting them build apps there?
  answer: Yes. The Build apps in Copilot setting is separate from Cowork spending
    policy access, so you can grant Cowork without build rights to all, none or chosen
    groups.
- question: What do users need to run Copilot Managed Runtime apps after GA?
  answer: App users need a spending policy that includes Copilot Managed Runtime or
    a Power Apps Premium license, because build and use access are handled separately.
- question: How do I restrict the Copilot Studio app building preview in my tenant?
  answer: Restrict the Copilot Studio app building preview through the Power Platform
    CLI, while Managed Runtime access itself has a separate setting in the Power Platform
    admin center.
---

## TL;DR

Cowork offers a dedicated Build apps in Copilot setting for All, No or specific users, separate from spending policy access. Copilot Code access follows its Copilot spending policy only. Copilot Studio app building stays in preview, limited via Power Platform CLI. Build and use access differ: app users need a Managed Runtime spending policy or Power Apps Premium. Frontier graduation opens access to all.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Scope app building per tool, with Cowork&\#39;s Build apps in Copilot setting, spending policies for Code and the Power Platform CLI for the Copilot Studio preview.
- Security/Compliance: Do not rely on Frontier enrollment as a control, because a feature opens to every user in the tenant once it graduates.
- Leadership/Business: Plan spending policies and Power Apps Premium licences for app users, since use access is provisioned separately from build access.
