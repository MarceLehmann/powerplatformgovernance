---
title: 'Claude 5.6 in Copilot, Copilot Studio, Foundry and GitHub: four surfaces,
  four data rulebooks'
description: Claude Opus 5.6 and Sonnet 5.6 run under different data protection terms
  across Copilot, Copilot Studio, Foundry and GitHub. Enabling a model is now a governed
  change, not an admin toggle.
date: '2026-12-29T07:31:06Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- compliance
- security
- copilot-studio
- environments
content_type: curated_summary
curation_id: 00e5a3e6699e2be59fd869cc
image:
  path: "/assets/img/curated/00e5a3e6699e2be59fd869cc.png"
  alt: 'Governance card: The model picker is no longer a quality choice. Every model
    name carries its own data terms.'
permalink: "/en/posts/claude-5-6-in-copilot-copilot-studio-foundry-and-github-four-surfaces-00e5a3e6/"
translation_url: "/de/posts/claude-5-6-in-copilot-copilot-studio-foundry-and-github-four-surfaces-00e5a3e6/"
source_url: https://holgerimbery.blog/claude-5-6-copilot-foundry-github-data-retention
source_site_url: https://holgerimbery.blog/
source_title: 'One Model Family, Four Sets of Rules: What Claude 5.6 in Copilot, Foundry
  and GitHub Means for Your Data'
source_name: Holger Imbery Blog
source_language: en
source_language_name: English
source_author: Holger Imbery
source_published_at: '2026-12-29'
source_type: article
faq:
- question: Which data protection terms apply to Claude Sonnet 5.6 in Microsoft 365
    Copilot?
  answer: Anthropic acts as a subprocessor, retains no data, and Microsoft's Product
    Terms and Data Protection Addendum apply to the service.
- question: How does data retention for Claude Opus 5.6 work in GitHub Copilot?
  answer: Retention is required by default for Anthropic's safety classifiers. Eligible
    enterprises get zero data retention, and non-ZDR organizations need an admin to
    review the retention notice first.
- question: Does a Copilot Studio agent built on Claude Opus 5.6 inherit the retention
    decision?
  answer: Yes. An agent on Opus inherits the retention opt-in for every conversation
    it handles, so the agent owner should document and sign off on the terms.
---

## TL;DR

Claude Opus 5.6 and Sonnet 5.6 run under different data protection terms across Microsoft 365 Copilot, Copilot Studio, Foundry and GitHub Copilot. Sonnet 5.6 uses Anthropic as subprocessor under the Microsoft DPA. Opus 5.6 needs a retention opt-in for non-eligible organizations. GitHub requires retention for Opus by default, with zero data retention for eligible enterprises. Enabling a model becomes a governed change with DPO sign-off.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Determine eligibility for Opus 5.6 on Microsoft Copilot and GitHub Copilot separately, and route all three enablement switches through one review with the same DPO contact.
- Security/Compliance: Treat the retention opt-in as a data protection decision; check the record of processing activities, DPIA, works agreement and internal guidance before sign-off.
- Makers: Document which model a Copilot Studio agent uses and why, because an agent on Opus inherits the retention decision for every conversation it handles.
- Leadership/Business: Plan for two cost meters, GitHub usage billing and Copilot Credits, and make sure FinOps reporting covers both.
