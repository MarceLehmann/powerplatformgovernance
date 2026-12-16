---
title: 'Capturing Copilot Studio agent conversations at runtime: three patterns for
  full transcripts'
description: 'Three ways to attach a Copilot Studio agent''s live conversation to
  tickets, cases and CRM records: model reconstruction, an Application Insights hook,
  or a custom client.'
date: '2026-12-16T19:30:34Z'
author: governance_editorial
lang: en
toc: false
tags:
- copilot-studio
- governance
- security
- dataverse
content_type: curated_summary
curation_id: ceeacbbb0427250f2a09be33
image:
  path: "/assets/img/curated/ceeacbbb0427250f2a09be33.png"
  alt: 'Governance card: A summary is the model''s version. The ticket needs the user''s
    exact words.'
permalink: "/en/posts/capturing-copilot-studio-agent-conversations-at-runtime-three-ceeacbbb/"
translation_url: "/de/posts/capturing-copilot-studio-agent-conversations-at-runtime-three-ceeacbbb/"
source_url: https://microsoft.github.io/mcscatblog/posts/capture-conversation-transcript-at-runtime/
source_site_url: https://microsoft.github.io/
source_title: 'Every Word Counts: Capturing Agent Conversations at Runtime'
source_name: The Custom Engine (Microsoft Copilot Studio CAT blog)
source_language: en
source_language_name: English
source_author: Petros Feleskouras
source_published_at: '2026-12-16'
source_updated_at: '2026-12-16'
source_type: article
faq:
- question: How do I pass a Copilot Studio agent's conversation to a ticket without
    losing the exact words?
  answer: Use a Pre tool use hook that pulls the user and assistant messages from
    Application Insights, or have the agent reconstruct the chat turn by turn in a
    workflow input.
- question: How many Copilot Credits does the agent burn when it rewrites the whole
    conversation into a workflow input?
  answer: The longer the conversation, the more output tokens the reconstruction produces
    and the more Copilot Credits each tool call consumes.
- question: What are the limits of the Application Insights transcript snapshot in
    Copilot Studio?
  answer: The sample caps the snapshot at 500 rows and 100,000 characters, polls telemetry
    only briefly, and supports Microsoft 365 Copilot but not Teams.
---

## TL;DR

Copilot Studio stores agent transcripts in Dataverse only hours after the conversation ends. For runtime hand-offs, two patterns work: the agent reconstructs the conversation turn by turn into a required workflow input, or a Pre tool use hook pulls the actual messages from Application Insights into the tool call. A custom Agents SDK client captures the full transcript when you own the front end.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Pick reconstruction for quick, channel-independent hand-offs, the Pre tool use hook for word-for-word context in Microsoft 365 Copilot, or a custom client when you need a complete record and can own the front end.
- Admins/CoE: Ensure environment-level Application Insights export is configured, run the capture workflow as a dedicated service account with only the read access it needs, and restrict who can edit it.
- Security/Compliance: Treat every transcript snapshot as context, not as an audit record, and handle its text as untrusted data.
