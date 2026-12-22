---
title: Connect Copilot Studio agents across environments using A2A
description: Step-by-step guide to connecting a primary Copilot Studio agent to a
  remote agent in another Power Platform environment with the A2A protocol, including
  Entra app registration and OAuth setup.
date: '2026-12-21T19:30:32Z'
author: governance_editorial
lang: en
toc: false
tags:
- copilot-studio
- environments
- governance
- security
content_type: curated_summary
curation_id: 20f05e19321a44620a6898c8
image:
  path: "/assets/img/curated/20f05e19321a44620a6898c8.png"
  alt: 'Governance card: Agents in different environments can still work together.
    Every A2A link adds permissions, data sharing and cost to govern.'
permalink: "/en/posts/connect-copilot-studio-agents-across-environments-using-a2a-20f05e19/"
translation_url: "/de/posts/connect-copilot-studio-agents-across-environments-using-a2a-20f05e19/"
source_url: https://reshmeeauckloo.com/posts/copilotstudio-a2a-different-environments/
source_site_url: https://reshmeeauckloo.com/
source_title: Connect Copilot Studio agents across environments using A2A
source_name: reshmeeauckloo.com
source_language: en
source_language_name: English
source_author: Reshmee Auckloo
source_published_at: '2026-12-20'
source_type: article
faq:
- question: How do I add an A2A agent as a connected agent in Copilot Studio?
  answer: In the primary agent, open Build, select Connected agents, then Add A2A
    agent, and paste the remote agent's agent card URL.
- question: What Entra permissions does the Copilot Studio A2A connection need?
  answer: Create an app registration with the delegated MCS.InvokeAsA2A permission
    for the Copilot Studio agent channel API and grant administrator consent where
    required.
- question: Is the Copilot Studio A2A channel still in preview?
  answer: Yes, the A2A exposure experience shown in the walkthrough was in preview
    as of December 2026, so labels and availability may change.
animation:
  video: /assets/img/animations/20f05e19321a44620a6898c8-en.mp4
  poster: /assets/img/animations/20f05e19321a44620a6898c8-en.poster.webp
  width: 800
  height: 450
  alt: "The animation shows copying the remote agent card URL, adding an A2A agent in Build, setting OAuth 2.0, creating the Entra app permission, and testing delegation."
---

## TL;DR

A primary Copilot Studio agent can call a specialist agent hosted in a different Power Platform environment through the A2A protocol. The walkthrough covers copying the remote agent card URL, adding the A2A agent with OAuth 2.0, creating an Entra app registration with the delegated MCS.InvokeAsA2A permission, registering the redirect URL, and testing delegation. The A2A exposure experience was in preview as of December 2026.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Write a specific description of the remote agent&\#39;s tasks so the primary agent delegates only matching requests, and test both in-domain and out-of-domain prompts in preview.
- Admins/CoE: Create the Entra app registration with the delegated MCS.InvokeAsA2A permission, register the redirect URI exactly, and treat the client secret as sensitive data.
- Security/Compliance: Review permissions, data sharing, environment policies and Copilot Credit costs before using cross-environment A2A connections for real workloads.
- Leadership/Business: Separate environments exist for governance, connector policies and credit control; A2A reuses specialist agents without forcing every agent into one environment.
