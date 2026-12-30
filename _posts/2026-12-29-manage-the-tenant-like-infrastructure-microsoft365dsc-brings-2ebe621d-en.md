---
title: 'Manage the tenant like infrastructure: Microsoft365DSC brings configuration
  as code to Microsoft 365'
description: Mirko Peters explains how to export, compare and deploy Microsoft 365
  tenant configuration as code with Microsoft365DSC, catch drift, and where the new
  Graph APIs fit in.
date: '2026-12-29T19:31:39Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- alm
- security
content_type: curated_summary
curation_id: 2ebe621da01ec24777b6cbf5
image:
  path: "/assets/img/curated/2ebe621da01ec24777b6cbf5.png"
  alt: 'Governance card: Your tenant configuration is code. Export it, compare it,
    deploy it like infrastructure.'
permalink: "/en/posts/manage-the-tenant-like-infrastructure-microsoft365dsc-brings-2ebe621d/"
translation_url: "/de/posts/manage-the-tenant-like-infrastructure-microsoft365dsc-brings-2ebe621d/"
source_url: https://www.spreaker.com/episode/microsoft365dsc-and-configuration-as-code-managing-your-tenant-like-infrastructure--77062330
source_site_url: https://www.spreaker.com/
source_title: 'Microsoft365DSC and Configuration as Code: Managing Your Tenant Like
  Infrastructure'
source_name: M365.FM Podcast (Spreaker)
source_language: en
source_language_name: English
source_author: Mirko Peters
source_published_at: '2026-12-29'
source_type: article
submitted_by:
  publish_credit: true
  name: Mirko Peters
  linkedin: https://www.linkedin.com/in/m365showpodcast/
faq:
- question: What does Microsoft365DSC do for a Microsoft 365 tenant?
  answer: It exports your tenant configuration as code so you can compare it against
    the live state and redeploy it, managing the tenant the way infrastructure is
    managed.
- question: How can I detect configuration drift in my Microsoft 365 tenant settings?
  answer: Export the configuration with Microsoft365DSC and compare it against the
    deployed tenant; differences that show up are drift from hand-edited changes.
- question: Which role do the new Graph APIs play in tenant configuration as code?
  answer: The new Graph APIs fit into the export, compare and deploy workflow for
    tenant configuration, complementing existing configuration-as-code practice.
animation:
  video: /assets/img/animations/2ebe621da01ec24777b6cbf5-en.mp4
  poster: /assets/img/animations/2ebe621da01ec24777b6cbf5-en.poster.webp
  width: 800
  height: 450
  alt: "Three steps show the Microsoft365DSC loop for a Microsoft 365 tenant: export configuration as code, compare it with the live tenant to find drift, then deploy it consistently."
---

## TL;DR

Treat the Microsoft 365 tenant like infrastructure: with Microsoft365DSC you export tenant configuration as code, compare it against the deployed state to catch drift, and deploy it consistently. The export, compare and deploy loop keeps hand-edited changes visible, and the new Graph APIs fit into this configuration-as-code approach to tenant management.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Export the tenant configuration with Microsoft365DSC, keep it as code, and compare it regularly so hand-edited drift becomes visible instead of piling up unnoticed.
- Security/Compliance: Use the exported configuration as an audit baseline; comparing it against the live tenant reveals unapproved changes to tenant settings.
- Leadership/Business: Ask how tenant settings are documented and restored today; configuration as code makes review and recovery repeatable instead of manual.
