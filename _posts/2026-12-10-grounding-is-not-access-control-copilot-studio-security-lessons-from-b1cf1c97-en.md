---
title: 'Grounding is not access control: Copilot Studio security lessons from a production
  agent book'
description: 'A review of Hugo Herrera''s Microsoft agent book distills the tier rule
  and the security patterns: verify inside flows, pin customer tokens, and distrust
  cited answers.'
date: '2026-12-10T10:40:49Z'
author: governance_editorial
lang: en
toc: false
tags:
- security
- copilot-studio
- dataverse
- governance
content_type: curated_summary
curation_id: b1cf1c97af2d0990c267aed8
image:
  path: "/assets/img/curated/b1cf1c97af2d0990c267aed8.png"
  alt: 'Governance card: Grounding is not access control. Put the verification inside
    the flow, where the model cannot reach it.'
permalink: "/en/posts/grounding-is-not-access-control-copilot-studio-security-lessons-from-b1cf1c97/"
translation_url: "/de/posts/grounding-is-not-access-control-copilot-studio-security-lessons-from-b1cf1c97/"
source_url: https://aidevme.com/build-production-ready-ai-agents-microsoft-stack-review/
source_site_url: https://aidevme.com/
source_title: 'Build Production-Ready AI Agents with the Microsoft Stack: A Power
  Platform Architect''s Review'
source_name: AIDevMe
source_language: en
source_language_name: English
source_author: Zsolt Zombik
source_published_at: '2026-12-10'
source_updated_at: '2026-12-10'
source_type: article
faq:
- question: Does Dataverse knowledge work in an anonymous Copilot Studio agent?
  answer: No. Dataverse knowledge only works when the agent authenticates with Microsoft,
    so an anonymous website agent answers from tools, not from knowledge.
- question: Why did Copilot Studio agent instructions fail to stop the payout leak?
  answer: In the book's tests a polite stranger with a quote and excess got a payout
    in 8 of 18 attempts; instructions cannot replace verification inside a flow.
- question: Which Copilot Studio evaluation measure should gate an agent release?
  answer: The book sets Meaning match as the release bar because Answer quality scores
    a correct refusal as Not answered, at 50 to 67 percent on its test set.
---

## TL;DR

Hugo Herrera&\#39;s Microsoft agent book ranks Copilot Studio, Microsoft Foundry and Agent Framework by one rule: start at the lowest tier that fits and move up only on a structural limit. Its demo shows a grounded, cited agent leaking another customer&\#39;s data; instructions failed in 8 of 18 persuasion attempts, so verification must sit inside lookup flows, and pinned lab versions lag current releases.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Pin customer tool inputs to System.User.AccessToken so the model cannot fill them, keep Dataverse knowledge behind Microsoft authentication, and copy the book&\#39;s patterns rather than its pinned lab versions.
- Admins/CoE: Plan for the 30-day default transcript retention in Dataverse and generative AI quotas of 100 requests per minute on pay-as-you-go before publishing customer-facing agents.
- Security/Compliance: Treat agent instructions as unreliable protection, since persuasion leaked a payout in 8 of 18 attempts; place verification and one fixed refusal inside lookup flows the model cannot reach.
