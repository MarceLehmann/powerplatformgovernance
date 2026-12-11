---
title: 'Seven real AI projects on Power Platform: what broke, what they cost, who
  owns them'
description: Gerjon Kunst's seven AI projects on Power Automate, AI Builder and Copilot
  Studio broke on data, process and people, not the model. Costs ranged from 5 cents
  to 27 euros per run.
date: '2026-12-11T04:42:15Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- copilot-studio
- power-automate
- dataverse
- ownership
content_type: curated_summary
curation_id: 42a8d24ff63143b2a4ab5b67
image:
  path: "/assets/img/curated/42a8d24ff63143b2a4ab5b67.png"
  alt: 'Governance card: AI cannot fix a broken process. It only makes it more expensive.'
permalink: "/en/posts/seven-real-ai-projects-on-power-platform-what-broke-what-they-cost-42a8d24f/"
translation_url: "/de/posts/seven-real-ai-projects-on-power-platform-what-broke-what-they-cost-42a8d24f/"
source_url: https://www.karlex.fi/the-tech-is-the-easy-part-gerjon-kunsts-failure-wall-at-power-conference-2026/
source_site_url: https://www.karlex.fi/
source_title: 'The tech is the easy part: Gerjon Kunst''s failure wall at Power Conference
  2026'
source_name: Karlex
source_language: en
source_language_name: English
source_author: Karl-Johan Spiik
source_published_at: '2026-12-11'
source_type: article
faq:
- question: How did one bad query turn into a 27 euro AI bill?
  answer: The study advice agent pulled the whole Dynamics dataset into memory on
    every run. Storing the selection in a Dataverse table brought the cost down to
    27 cents.
- question: Why does an AI call quality flow need a Power Automate Process license?
  answer: Because its Azure Blob Storage and HTTP connectors are premium. The money
    sits in the licenses around the AI, while unpredictable credits cause the real
    surprises.
- question: How do you stop help desk agents from gaming AI call scoring?
  answer: Score the same calls in two or three different ways, because with a leaderboard
    and prizes, agents learned to talk so the AI gave them top marks.
---

## TL;DR

Seven AI projects on Power Automate, AI Builder and Copilot Studio all reached production, each hitting a wall with data, process or people, not the model. A study advice agent cost 27 euros per run by pulling a whole Dynamics dataset into memory; a Dataverse table for the selection cut it to 27 cents. Licenses were rarely the problem, unpredictable credits were.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Budget weeks for the last 30 percent with security and an agreed KPI, and ask first whether plain automation would already do the job.
- Admins/CoE: Assign an owner and budget to every agent, track premium connector licenses and per-run credits against the November 2026 list prices, and expect connectivity to break after platform changes like the Copilot Studio orchestration switch.
- Leadership/Business: Define good enough instead of waiting for done, because running AI on a broken process only makes the process more expensive.
