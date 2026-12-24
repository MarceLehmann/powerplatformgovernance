---
title: Why Copilot and Copilot Studio agents need two separate governance programmes
description: Microsoft 365 Copilot is controlled through access and labels, while
  each Copilot Studio agent needs its own checks for sign-in, knowledge, audience
  and owner.
date: '2026-12-24T05:01:22Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- copilot-studio
- ownership
- security
- environments
content_type: curated_summary
curation_id: 0cf1f62ce4b344627fde5cab
image:
  path: "/assets/img/curated/0cf1f62ce4b344627fde5cab.png"
  alt: 'Governance card: Copilot risk sits in access. Agent risk sits in what the
    maker configured.'
permalink: "/en/posts/why-copilot-and-copilot-studio-agents-need-two-separate-governance-0cf1f62c/"
translation_url: "/de/posts/why-copilot-and-copilot-studio-agents-need-two-separate-governance-0cf1f62c/"
source_url: https://rencore.com/en/blog/govern-copilot-vs-copilot-studio/
source_site_url: https://rencore.com/
source_title: How to govern Microsoft 365 Copilot and Copilot Studio differently
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Maximilian Götz
source_published_at: '2026-12-04'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Can a Copilot Studio agent show a user data they cannot access themselves?
  answer: Yes, if its tools run with the maker's own credentials. Admins can require
    end-user credentials in the Power Platform admin center, though both options are
    on by default.
- question: What happens to scheduled Copilot Studio agents when end-user credentials
    are required?
  answer: They stop. Agents that run on a schedule or in the background need another
    approach once maker credentials are blocked, so prepare makers before enforcing
    the change.
- question: Where is Copilot Studio managed compared to Microsoft 365 Copilot?
  answer: Microsoft manages Copilot mainly in the Microsoft 365 admin center and Copilot
    Studio mainly in the Power Platform admin center, alongside environments, data
    policies and connector controls.
---

## TL;DR

Microsoft 365 Copilot answers only with content the asking user can open, so control it by fixing sharing links and unlabeled files. Copilot Studio agents run with whatever their maker configured, so record owner, knowledge sources, audience and sign-in per agent. Maker credentials are on by default and can surface data the user cannot open; requiring end-user credentials stops scheduled agents.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Name an owner for the Copilot programme and for the agent programme, so no oversharing risk falls between the Microsoft 365 and Power Platform teams, and keep one inventory listing every agent.
- Security/Compliance: Review agents that use maker credentials, a public website as knowledge source or tenant-wide audience first, and keep quarterly review dates and decisions as audit evidence.
- Makers: Expect per-agent checks before publishing, because end-user credentials required in the Power Platform admin center stop agents that run on a schedule or in the background.
- Leadership/Business: Budget differently, since a Copilot licence is a seat while agents are metered by use.
