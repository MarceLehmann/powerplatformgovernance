---
title: 'Agent 365 registry is not legal evidence: use Microsoft Purview eDiscovery
  for agent content'
description: The Agent 365 registry stores only agent metadata such as identity, configuration
  and ownership. Purview eDiscovery handles legal holds and export of agent interaction
  content.
date: '2026-12-14T13:19:02Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- compliance
- security
content_type: curated_summary
curation_id: f1088481319f07475edc729d
image:
  path: "/assets/img/curated/f1088481319f07475edc729d.png"
  alt: 'Governance card: The agent registry is not evidence. Legal holds live in Purview
    eDiscovery.'
permalink: "/en/posts/agent-365-registry-is-not-legal-evidence-use-microsoft-purview-f1088481/"
translation_url: "/de/posts/agent-365-registry-is-not-legal-evidence-use-microsoft-purview-f1088481/"
source_url: https://reshmeeauckloo.com/posts/agent365_purview_ediscovery/
source_site_url: https://reshmeeauckloo.com/
source_title: Agent 365 registry vs Microsoft Purview eDiscovery for agent interaction
  evidence
source_name: reshmeeauckloo.com
source_language: en
source_language_name: English
source_type: article
faq:
- question: Why is Agent 365 registry telemetry rejected as a primary source for regulatory
    investigations?
  answer: It stores only agent metadata such as identity, configuration, ownership
    and health, not the content of agent interactions that investigations need.
- question: Which Microsoft Purview capability should legal use for agent interaction
    evidence?
  answer: Microsoft Purview eDiscovery supports searching, preserving, placing legal
    holds on and exporting supported agent interaction content for investigations.
- question: What must be in place before eDiscovery can retrieve agent interaction
    content?
  answer: Agent interaction content must be captured and retained in a supported location
    first; otherwise eDiscovery has nothing to retrieve for the investigation.
---

## TL;DR

The Agent 365 registry holds only agent metadata such as identity, configuration, ownership and health, not interaction content. Microsoft Purview eDiscovery is the capability for searching, holding and exporting agent interaction content as legal evidence, provided the content is captured and retained in a supported location.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Treat the Agent 365 registry as governance and visibility for agent identity, configuration and ownership, not as an evidence store for legal investigations.
- Security/Compliance: Point legal teams to Microsoft Purview eDiscovery for searching, holding and exporting agent interaction content, and verify the content is captured in a supported location before an investigation starts.
- Leadership/Business: Accepting registry telemetry as the primary evidence source risks a failed regulatory investigation, so retention in supported locations must be ensured.
