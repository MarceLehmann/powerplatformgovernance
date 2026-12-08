---
title: Reclaim Microsoft 365 licenses from disabled users with Graph API and PowerShell
description: Automate removing licenses from disabled Entra users using Graph PowerShell,
  with least-privilege LicenseAssignment permissions and scheduled cleanups against
  wasted spend.
date: '2026-12-08T10:37:22Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- security
- coe
content_type: curated_summary
curation_id: 6837edf2edf9986391306f4b
image:
  path: "/assets/img/curated/6837edf2edf9986391306f4b.png"
  alt: 'Governance card: Disabled accounts can still hold paid licenses. Every license
    left on a leaver is budget quietly burning.'
permalink: "/en/posts/reclaim-microsoft-365-licenses-from-disabled-users-with-graph-api-and-6837edf2/"
translation_url: "/de/posts/reclaim-microsoft-365-licenses-from-disabled-users-with-graph-api-and-6837edf2/"
source_url: https://pnp.github.io/blog/post/use-graphapi-reclaim-microsoft365-licence-of-disabled-users/
source_site_url: https://pnp.github.io/
source_title: Use Graph API to Reclaim Microsoft 365 Licence of Disabled Users
source_name: Microsoft 365 and Power Platform Community Blog
source_language: en
source_language_name: English
source_author: Sujin Nelladath
source_published_at: '2026-12-08'
source_type: article
faq:
- question: Which Graph API permissions do I need to remove Microsoft 365 licenses
    from disabled users?
  answer: Use LicenseAssignment.ReadWrite.All to remove licenses and LicenseAssignment.Read.All
    to read subscriptions; Microsoft recommends these over broader permissions for
    least privilege.
- question: How do I find licensed disabled users in Entra ID with PowerShell?
  answer: Run Get-MgUser with the filter assignedLicenses/$count ne 0 and accountEnabled
    eq false, using ConsistencyLevel eventual and -All to return every matching account.
- question: How can I automate reclaiming licenses from leavers with Set-MgUserLicense?
  answer: Collect each disabled user's assigned SkuIds and pass them to Set-MgUserLicense
    as RemoveLicenses with an empty AddLicenses list, then schedule the script to
    run regularly.
animation:
  video: /assets/img/animations/6837edf2edf9986391306f4b-en.mp4
  poster: /assets/img/animations/6837edf2edf9986391306f4b-en.poster.webp
  width: 800
  height: 450
  alt: "A three step flow shows filtering disabled licensed Entra users with Get-MgUser, removing their SkuIds with Set-MgUserLicense, and scheduling the cleanup to run regularly."
---

## TL;DR

Disabled Microsoft Entra accounts often keep their Microsoft 365 licenses, wasting subscription spend. Filter licensed disabled users with Get-MgUser using assignedLicenses and accountEnabled, then remove each SkuId with Set-MgUserLicense. Prefer LicenseAssignment.ReadWrite.All and LicenseAssignment.Read.All over broad permissions, and schedule the cleanup so assignments stay accurate and costs stay down.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Schedule the Get-MgUser filter for assignedLicenses and accountEnabled eq false and reclaim each SkuId with Set-MgUserLicense, since manual tracking of disabled accounts fails as the tenant grows.
- Security/Compliance: Grant LicenseAssignment.ReadWrite.All and LicenseAssignment.Read.All instead of broad user permissions so the automation follows least privilege.
- Leadership/Business: Licenses left on disabled users reduce availability for other employees, and scheduled reclamation can avoid unnecessary purchases.
