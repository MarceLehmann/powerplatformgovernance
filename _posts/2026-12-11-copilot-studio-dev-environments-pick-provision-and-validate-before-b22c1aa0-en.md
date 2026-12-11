---
title: 'Copilot Studio dev environments: pick, provision and validate before you build'
description: A community guide to preparing Microsoft 365 and Power Platform environments
  for Copilot Studio, covering licensing, sandbox changes and validation steps.
date: '2026-12-11T19:13:35Z'
author: governance_editorial
lang: en
toc: false
tags:
- environments
- copilot-studio
content_type: curated_summary
curation_id: b22c1aa0466323a4ede9621a
image:
  path: "/assets/img/curated/b22c1aa0466323a4ede9621a.png"
  alt: 'Governance card: One service unlocked does not unlock them all. Verify licences
    and permissions before you build.'
permalink: "/en/posts/copilot-studio-dev-environments-pick-provision-and-validate-before-b22c1aa0/"
translation_url: "/de/posts/copilot-studio-dev-environments-pick-provision-and-validate-before-b22c1aa0/"
source_url: https://pnp.github.io/blog/post/setting-up-microsoft-365-development-environment-copilot-studio/
source_site_url: https://pnp.github.io/
source_title: 'Setting Up a Microsoft 365 Development Environment for Copilot Studio:
  A Practical Guide'
source_name: Microsoft 365 & Power Platform Community Blog
source_language: en
source_language_name: English
source_author: Maycon de Novaes Batista
source_published_at: '2026-12-08'
source_type: article
faq:
- question: Does the Microsoft 365 E5 Developer Sandbox include Copilot Studio capabilities?
  answer: No, an E5 Developer Sandbox does not automatically include every Copilot
    Studio capability, so check the licensing before you start building.
- question: What changed in the Microsoft 365 Developer Program in November 2026?
  answer: Microsoft introduced a new sandbox provisioning experience, billing account
    verification, optional Copilot add-ons and credits, and retired legacy developer
    sandboxes.
- question: How do I validate a Power Platform environment before building a Copilot
    Studio agent?
  answer: Sign in with the correct organizational account, select the intended environment,
    confirm permissions and licensing, then create, test, save and reopen a simple
    agent.
---

## TL;DR

Copilot Studio setup depends on tenants, Power Platform environments, licensing and permissions, and one service never unlocks the rest: an E5 Developer Sandbox does not include every Copilot Studio capability. November 2026 Developer Program changes add billing account verification, optional Copilot add-ons and credits, and retire legacy sandboxes. Pick the environment matching your solution, then validate with a sign-in, permission check and test agent.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Match the environment type to your scenario, from E5 sandbox to Copilot Studio trial, and run the six-step validation before building so configuration gaps surface early.
- Admins/CoE: Track the November 2026 Developer Program changes and help colleagues on legacy sandboxes preserve resources before expiration.
- Security/Compliance: Confirm permissions and licensing on the intended environment before integrations touch SharePoint, Graph or Power Automate.
