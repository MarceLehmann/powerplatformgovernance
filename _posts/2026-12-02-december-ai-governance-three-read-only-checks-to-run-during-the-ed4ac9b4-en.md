---
title: 'December AI governance: three read-only checks to run during the Christmas
  change freeze'
description: The Christmas change freeze stops deployments, not discovery. Read-only
  December checks cover owner counts, org-wide sharing, agent inventories and what
  Copilot can already reach.
date: '2026-12-02T10:36:46Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- ownership
- security
- compliance
- copilot-studio
content_type: curated_summary
curation_id: ed4ac9b496888ceaeb1f8487
image:
  path: "/assets/img/curated/ed4ac9b496888ceaeb1f8487.png"
  alt: 'Governance card: A freeze stops deployments, not discovery. The quietest month
    is the best time to see what your AI can reach.'
permalink: "/en/posts/december-ai-governance-three-read-only-checks-to-run-during-the-ed4ac9b4/"
translation_url: "/de/posts/december-ai-governance-three-read-only-checks-to-run-during-the-ed4ac9b4/"
source_url: https://rencore.com/en/blog/december-ai-governance/
source_site_url: https://rencore.com/
source_title: 'Before you log off for Christmas: why December is the best month to
  govern your AI'
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Matthias Einig
source_published_at: '2026-12-01'
source_updated_at: '2026-12-01'
source_type: article
faq:
- question: Is it safe to run tenant inventories and owner counts while a change freeze
    is active?
  answer: Yes, if the checks are read-only. Inventories, owner counts and sharing
    reports read the tenant without changing it, so collect findings now and fix them
    once the freeze lifts.
- question: Why does Microsoft 365 Copilot surface files that were shared too widely?
  answer: Copilot answers only from content the signed-in user can already open. It
    grants no new access, so org-wide sites, active Anyone links and lingering guests
    all become answer sources.
- question: How do we keep track of agents built outside IT?
  answer: Count every Copilot Studio, SharePoint and Teams agent, note who built it
    and whether that person still works for you, then give each agent an owner and
    a status you keep current.
animation:
  video: /assets/img/animations/ed4ac9b496888ceaeb1f8487-en.mp4
  poster: /assets/img/animations/ed4ac9b496888ceaeb1f8487-en.poster.webp
  width: 800
  height: 450
  alt: "A 3 step sequence shows December read-only checks: count owners across Teams, sites and groups, list org-wide sharing and active Anyone links, then inventory agents and makers across Copilot Studio, SharePoint and Teams."
---

## TL;DR

The Christmas change freeze stops deployments, not discovery. December suits three read-only checks: count owners on every Team, site and group; list sites shared with everyone and active Anyone links; inventory Copilot Studio, SharePoint and Teams agents and their makers. Copilot answers only from access the tenant already grants, so oversharing and ownerless agents surface fast.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Run the three read-only checks this month, owner counts, sites shared with everyone, and the agent inventory, then put every workspace with zero or one owner and every agent of a departed maker on the January fix list.
- Security/Compliance: Treat internal oversharing, not attackers, as the main AI risk; Gartner expects 80 percent of unauthorized AI activity through 2026 to come from it, so start with the 20 most widely shared sites.
- Leadership/Business: Set January budgets, renewals and priorities from December findings, since read-only reviews respect the change freeze and turn the break into real numbers instead of a backlog.
