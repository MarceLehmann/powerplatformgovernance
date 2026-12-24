---
title: 'Microsoft 365 tenant consolidation: inventory every tenant before anything
  moves'
description: Fewer tenants mean fewer duplicated admin roles and one policy baseline.
  Five steps from the decision through a full inventory with owners to the target
  governance checked after the move.
date: '2026-12-24T05:01:12Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- ownership
- power-apps
- power-automate
- compliance
content_type: curated_summary
curation_id: 8bcb20dc19660744bd9ab0b6
image:
  path: "/assets/img/curated/8bcb20dc19660744bd9ab0b6.png"
  alt: 'Governance card: Merging tenants moves the clutter too. Inventory every tenant
    before anything moves.'
permalink: "/en/posts/microsoft-365-tenant-consolidation-inventory-every-tenant-before-8bcb20dc/"
translation_url: "/de/posts/microsoft-365-tenant-consolidation-inventory-every-tenant-before-8bcb20dc/"
source_url: https://rencore.com/en/blog/plan-m365-tenant-consolidation/
source_site_url: https://rencore.com/
source_title: How to plan a Microsoft 365 tenant consolidation
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Sven Seidenberg
source_published_at: '2026-11-20'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Do Microsoft 365 licence costs go down automatically when tenants are
    consolidated?
  answer: No. Costs only fall when duplicate licences, inactive users and unused workspaces
    are found through the inventory and removed before the move.
- question: When should a company keep separate Microsoft 365 tenants instead of merging
    them?
  answer: Keep them apart for legal or data residency requirements, a subsidiary being
    sold, or different security regimes, and govern each tenant to the same baseline.
- question: What should you check before merging identities and external access in
    Entra ID?
  answer: Check which users exist in more than one tenant, which guests have access,
    and which apps and sharing links depend on the old domain, then sequence and test
    the identity merge.
animation:
  video: /assets/img/animations/8bcb20dc19660744bd9ab0b6-en.mp4
  poster: /assets/img/animations/8bcb20dc19660744bd9ab0b6-en.poster.webp
  width: 800
  height: 450
  alt: "A five step sequence shows tenant consolidation planning: decide if consolidation fits, inventory tenant items with owners and activity, classify items, check identity access and residency, then set and compare the target governance baseline."
---

## TL;DR

Tenant consolidation means merging several Microsoft 365 tenants so one set of policies, admins and identities applies. The plan has five steps: decide whether to consolidate, inventory teams, sites, groups, apps, flows, guests and licences with owners and activity, classify items as move, merge, retire or keep, check identity, access and residency, then set the target governance baseline and compare it afterwards.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Inventory every tenant into one list with owner and last activity before anything moves, and flag inactive and ownerless workspaces as the first candidates to retire so clutter is not carried into the new tenant.
- Security/Compliance: Check duplicate users, guests, sharing links and data residency rules per tenant, and give the Entra ID identity merge its own sequence and testing so links and guest accounts do not break on move day.
- Leadership/Business: Decide whether consolidation is the right move first, since legal, data residency or sale reasons can require separate tenants, and licence costs only fall when duplicate and unused items are found and removed.
