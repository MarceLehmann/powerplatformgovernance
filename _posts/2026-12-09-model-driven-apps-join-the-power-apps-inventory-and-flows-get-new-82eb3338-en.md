---
title: Model-driven apps join the Power Apps inventory, and flows get new automation
  actions
description: Rencore Governance now inventories model-driven apps per environment,
  separates flow primary owners from co-owners, and adds actions to reassign apps,
  remove tenant-wide sharing and disable flows.
date: '2026-12-09T22:39:47Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- power-apps
- power-automate
- ownership
- environments
content_type: curated_summary
curation_id: 82eb3338647cc13d71de0a4e
image:
  path: "/assets/img/curated/82eb3338647cc13d71de0a4e.png"
  alt: 'Governance card: A flow with co-owners can still have nobody responsible.
    Separate the primary owner from the crowd.'
permalink: "/en/posts/model-driven-apps-join-the-power-apps-inventory-and-flows-get-new-82eb3338/"
translation_url: "/de/posts/model-driven-apps-join-the-power-apps-inventory-and-flows-get-new-82eb3338/"
source_url: https://rencore.com/en/blog/power-platform-update-model-driven-apps/
source_site_url: https://rencore.com/
source_title: Model-driven apps join the Power Apps inventory, and flows get new automation
  actions
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Rencore
source_published_at: '2026-12-09'
source_updated_at: '2026-12-09'
source_type: article
faq:
- question: What permission does Rencore Governance need to discover model-driven
    apps?
  answer: It reads model-driven apps through the Power Platform connection and needs
    the optional delegated permission ResourceQuery.Resources.Read, which a reconsent
    adds. Without it a warning shows and the list stays empty.
- question: Do policies and automations work on model-driven apps yet?
  answer: Not yet. They are visible in the inventory with counts per environment,
    while the built-in Power Apps policies and automations still apply only to canvas
    apps.
- question: Why does a flow with co-owners still count as ownerless?
  answer: Because co-owners keep a simple owner count full even after the primary
    owner has left. Reporting them separately shows which flows need a new primary
    owner.
---

## TL;DR

Model-driven apps now appear in the Rencore Governance Power Apps inventory, with a report ranking the ten environments holding the most of them. New automation actions reassign a Power App, remove sharing with everyone, and enable, disable or delete a Flow. Flow reports now separate primary owners from co-owners. Discovery needs the ResourceQuery.Resources.Read permission added by reconsent.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Reconsent the Power Platform connection with an account holding Global, Power Platform or Dynamics 365 admin or Global reader rights, or the model-driven app list stays empty; then compare the by-environment report with expected counts.
- Security/Compliance: List Power Apps shared with everyone, confirm with owners whether tenant-wide sharing is intended, and remove it where it is not, since it opens the data behind an app to all users.
- Makers: Expect Power Apps reviews in the Teams App and confirm or hand over ownership there, because apps keep running long after their builder leaves.
