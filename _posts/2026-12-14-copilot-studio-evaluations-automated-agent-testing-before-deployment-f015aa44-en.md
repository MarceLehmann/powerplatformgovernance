---
title: 'Copilot Studio Evaluations: Automated Agent Testing Before Deployment'
description: Copilot Studio evaluations run a set of test questions and expected responses
  against an agent and grade each answer as pass or fail before deployment.
date: '2026-12-14T07:08:38Z'
author: governance_editorial
lang: en
toc: false
tags:
- copilot-studio
- alm
- governance
content_type: curated_summary
curation_id: f015aa4430f865fa3d8b0ea1
image:
  path: "/assets/img/curated/f015aa4430f865fa3d8b0ea1.png"
  alt: 'Governance card: An untested agent is a deployment gamble. Evaluations score
    every answer before a user ever asks.'
permalink: "/en/posts/copilot-studio-evaluations-automated-agent-testing-before-deployment-f015aa44/"
translation_url: "/de/posts/copilot-studio-evaluations-automated-agent-testing-before-deployment-f015aa44/"
source_url: https://www.matthewdevaney.com/test-your-agent-with-evaluations-in-copilot-studio/
source_site_url: https://www.matthewdevaney.com/
source_title: Test Your Agent With Evaluations In Copilot Studio
source_name: Matthew Devaney
source_language: en
source_language_name: English
source_author: Matthew Devaney
source_published_at: '2026-12-13'
source_type: article
faq:
- question: How does the compare meaning test method grade agent responses in Copilot
    Studio?
  answer: Compare meaning compares each agent response to the expected response for
    semantic similarity, so an answer still passes when it is worded differently.
- question: How do I import test questions from a CSV file into a Copilot Studio evaluation?
  answer: Download the CSV template from the Evaluate menu, fill in the question and
    expected response columns, then upload the file and the questions are imported.
- question: What passing score should a Copilot Studio evaluation use?
  answer: Set a passing score of 70 out of 100 so only high quality answers receive
    a pass.
animation:
  video: /assets/img/animations/f015aa4430f865fa3d8b0ea1-en.mp4
  poster: /assets/img/animations/f015aa4430f865fa3d8b0ea1-en.poster.webp
  width: 800
  height: 450
  alt: "A five step Copilot Studio flow shows creating a CSV of test questions and expected responses, importing it from Evaluate, choosing Compare meaning, setting a passing score and runner account, then reviewing the report."
---

## TL;DR

Copilot Studio evaluations test an agent automatically before deployment. Write test questions and expected responses in a CSV, import it under the Evaluate menu, select the compare meaning method that grades answers on semantic similarity, set a passing score of 70 out of 100, choose a runner account, and review the report showing which questions passed and failed.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Build a CSV of test questions and expected responses, import it in the Evaluate menu, run the evaluation, and fix failed questions before publishing the agent.
- Admins/CoE: Make an evaluation run a release gate so agents reach users only with a passing score and no one grades answers by hand.
- Security/Compliance: Inspect failed grades, because a failing question means the agent answered from something other than the expected knowledge.
