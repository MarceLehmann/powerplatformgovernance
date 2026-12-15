---
title: 'Duplicate Copilot Studio agents in Copilot: maker sharing and org publishing
  both create listings'
description: Publishing via maker sharing plus a separate ZIP upload puts two identical
  agent cards in Copilot. Decide the distribution owner first, then use the integrated
  Studio-to-Agent 365 approval workflow.
date: '2026-12-15T13:31:13Z'
author: governance_editorial
lang: en
toc: false
tags:
- copilot-studio
- governance
- ownership
content_type: curated_summary
curation_id: 82b6c833495496fa7fc0eccc
image:
  path: "/assets/img/curated/82b6c833495496fa7fc0eccc.png"
  alt: 'Governance card: One agent, two cards. Maker sharing and org publishing each
    create their own listing.'
permalink: "/en/posts/duplicate-copilot-studio-agents-in-copilot-maker-sharing-and-org-82b6c833/"
translation_url: "/de/posts/duplicate-copilot-studio-agents-in-copilot-maker-sharing-and-org-82b6c833/"
source_url: https://microsoft.github.io/mcscatblog/posts/the-case-of-the-duplicate-agents/
source_site_url: https://microsoft.github.io/
source_title: The Case of the Duplicate Agents
source_name: The Custom Engine (Microsoft Copilot Studio CAT team blog)
source_language: en
source_language_name: English
source_author: Eric Scherlinger, Maxime Vignal
source_published_at: '2026-12-01'
source_updated_at: '2026-12-14'
source_type: article
faq:
- question: Why does the same agent appear under Shared with you and Built by your
    org in Copilot?
  answer: Maker sharing lists the agent under Shared with you, while a separately
    uploaded org package lists it under Built by your org. The integrated Agent 365
    workflow merges both into one entry.
- question: Do I need to update the org manifest after every republish in Copilot
    Studio?
  answer: No. Republishing bumps the live agent version; the store listing only needs
    a new package when the manifest details like name, description, logo or starter
    prompts change.
- question: Can I block the Shared by creator record in Agent 365 to remove a duplicate
    listing?
  answer: No. Blocking that record blocks the underlying Copilot Studio agent, cutting
    access through both listings. Resolve duplicates by adjusting explicit sharing
    and org distribution instead.
---

## TL;DR

Publishing a Copilot Studio agent to the Teams and Microsoft 365 channel creates a maker-shared listing, and a separate ZIP upload to the admin center creates an org-published one, so users see two identical cards. The integrated Studio-to-Agent 365 approval workflow keeps one registry entry. Decide between maker-distributed and admin-distributed rollout before publishing.

{% include curated-attribution.html %}

## Governance takeaway

- Leadership/Business: Decide before publishing whether the agent is a maker-distributed team tool or an admin-distributed enterprise rollout, since that choice sets the publishing route and distribution owner.
- Makers: Share explicitly only with the intended team; org-wide use access keeps the agent usable without listing it under Shared with you, and the sharing link cannot install it in Teams mobile.
- Admins/CoE: Prefer the integrated Studio submission with Agent 365 approval over a separate ZIP upload to keep one registry entry, and tag Maker-shared and Enterprise records to distinguish them.
- Security/Compliance: Check the tenant&\#39;s Unified agent and app management status, because installation and pinning must be planned in both admin centers before unification.
