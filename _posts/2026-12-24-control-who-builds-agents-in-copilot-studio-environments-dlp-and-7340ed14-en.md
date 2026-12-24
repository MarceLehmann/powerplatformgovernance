---
title: 'Control who builds agents in Copilot Studio: environments, DLP and ownership'
description: Copilot Studio lets anyone with access build agents that read company
  data. Use Power Platform environments, DLP policies, sharing limits and named owners
  to keep it governed.
date: '2026-12-24T05:01:20Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- copilot-studio
- environments
- dlp
- ownership
content_type: curated_summary
curation_id: 7340ed14b030dc2c8813a641
image:
  path: "/assets/img/curated/7340ed14b030dc2c8813a641.png"
  alt: 'Governance card: Anyone with access can build an agent that reads company
    data. Decide where they build and who owns the result.'
permalink: "/en/posts/control-who-builds-agents-in-copilot-studio-environments-dlp-and-7340ed14/"
translation_url: "/de/posts/control-who-builds-agents-in-copilot-studio-environments-dlp-and-7340ed14/"
source_url: https://rencore.com/en/blog/control-copilot-studio-agent-makers/
source_site_url: https://rencore.com/
source_title: How to control who builds agents in Copilot Studio
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Maximilian Götz
source_published_at: '2026-11-13'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Should we block makers from building agents in Copilot Studio?
  answer: In most cases no, because blocking pushes the work to tools you cannot see.
    Keep building open in managed environments with connector limits and a named owner
    per agent.
- question: Which Power Platform admin center settings limit what Copilot Studio agents
    can connect to?
  answer: Data loss prevention policies decide which connectors may be combined, environments
    with security groups control where agents run, and sharing plus licensing settings
    decide who can build and publish.
- question: Who owns a Copilot Studio agent after the maker leaves the company?
  answer: The agent keeps its access to knowledge sources and connectors until someone
    decides otherwise, so record a business owner at creation and review ownership
    when people leave.
---

## TL;DR

Copilot Studio runs on Power Platform, so anyone licensed to build apps and flows can also build agents that read company data through connectors. Inventory agents and makers in every environment, keep the default environment for personal productivity, set data loss prevention policies per environment, record a maker and business owner per agent, and review agents published without sign-in or unused for 90 days.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Inventory every agent with its maker and environment, including the default environment where most licensed users can build, then move business agents into dedicated environments with their own security groups and data loss prevention policies.
- Security/Compliance: Review agents published without sign-in, shared with wide audiences or unused for 90 days, and restrict outright only where data sources are sensitive or actions high risk.
- Leadership/Business: Name an accountable business owner for every agent beside its maker, add a second owner for business-critical ones, and reconfirm ownership when people change roles or leave.
