---
title: 'Copilot Studio Evals: Automated Agent Testing Without Manual Re-Testing'
description: 'Matthew Devaney shows how to set up evals in Copilot Studio: test questions,
  expected results and graders that run with one click instead of manual re-testing.'
date: '2026-12-06T22:34:39Z'
author: governance_editorial
lang: en
toc: false
tags:
- copilot-studio
- alm
content_type: curated_summary
curation_id: f57183a0f004d1d941bfb6c8
image:
  path: "/assets/img/curated/f57183a0f004d1d941bfb6c8.png"
  alt: 'Governance card: Manual agent testing does not scale. Evals ask every test
    question and compare the answer for you.'
permalink: "/en/posts/copilot-studio-evals-automated-agent-testing-without-manual-re-testing-f57183a0/"
translation_url: "/de/posts/copilot-studio-evals-automated-agent-testing-without-manual-re-testing-f57183a0/"
source_url: https://www.matthewdevaney.com/video-copilot-studio-evaluations-100-automated-agent-testing/
source_site_url: https://www.matthewdevaney.com/
source_title: 'Video: Copilot Studio Evaluations – 100% Automated Agent Testing'
source_name: Matthew Devaney
source_language: en
source_language_name: English
source_author: Matthew Devaney
source_published_at: '2026-12-06'
source_type: article
faq:
- question: What are evals in Copilot Studio and how do they test an agent?
  answer: Evals are test questions you ask a Copilot Studio agent and compare against
    an expected result, with graders scoring whether the answer matches.
- question: Which graders can you use in Copilot Studio evals?
  answer: Graders can check whether an answer has the same meaning, whether it includes
    specific keywords, or they can be custom tests you set up yourself.
- question: Do I still have to test my Copilot Studio agent by hand after every change?
  answer: No, once evals are set up they run at the click of a button, which is why
    the author recommends them over manual re-testing.
animation:
  video: /assets/img/animations/f57183a0f004d1d941bfb6c8-en.mp4
  poster: /assets/img/animations/f57183a0f004d1d941bfb6c8-en.poster.webp
  width: 800
  height: 450
  alt: "A four step flow shows Copilot Studio evals: add test questions, define expected results, score answers with graders, then run the evals with one click instead of manual re-testing."
---

## TL;DR

Evals in Copilot Studio are a set of test questions an agent must answer, each compared against an expected result. Graders score the answers in different ways: checking for the same meaning, for specific keywords, or through custom tests. Once set up, evals run at the click of a button, so agents no longer need to be re-tested manually.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: add evals to every Copilot Studio agent you build, with graders for meaning and keywords, so changes are verified by clicking a button instead of re-testing manually.
- Admins/CoE: promote automated evals as a quality step in agent lifecycle practice, since the author treats them as an important part of every agent.
