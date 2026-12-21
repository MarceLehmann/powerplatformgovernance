---
title: 'Copilot Studio Code Interpreter: Let Your Agent Calculate on Excel, CSV and
  PDF'
description: Enable File uploads and Code interpreter in Copilot Studio settings so
  the agent runs Python on uploaded files. Admin switch, authentication, limits and
  licensing.
date: '2026-12-21T07:31:30Z'
author: governance_editorial
lang: en
toc: false
tags:
- copilot-studio
- environments
- security
content_type: curated_summary
curation_id: bae89f7c29c369ae73db5480
image:
  path: "/assets/img/curated/bae89f7c29c369ae73db5480.png"
  alt: 'Governance card: A toggle is not a guarantee. Check in the test pane that
    Python actually ran.'
permalink: "/en/posts/copilot-studio-code-interpreter-let-your-agent-calculate-on-excel-csv-bae89f7c/"
translation_url: "/de/posts/copilot-studio-code-interpreter-let-your-agent-calculate-on-excel-csv-bae89f7c/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-201-copilot-studio-code-interpreter-excel-csv-pdf/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 201: 'Let Your Copilot Studio Agent Do the Maths
  - Code Interpreter for Excel, CSV and PDF'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-20'
source_updated_at: '2026-12-20'
source_type: article
faq:
- question: How do I enable the code interpreter for a Copilot Studio agent?
  answer: Open the agent, go to Settings, Generative AI, and enable File uploads and
    Code interpreter under File processing capabilities, then save and test with a
    file attached.
- question: Why is the code interpreter toggle missing in my Copilot Studio agent?
  answer: The feature is off by default and must be enabled for the environment, the
    agent must use user authentication, and sovereign clouds such as GCC are not supported.
- question: What does code interpreter usage cost in Copilot Studio billing?
  answer: Code generation and execution count as text and generative AI tools, a premium
    feature, in Copilot Studio billing, so check current rates before rollout.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
---

## TL;DR

Turn on File uploads and Code interpreter under Settings, Generative AI in Copilot Studio, and the agent writes Python to calculate on uploaded Excel, CSV or text-based PDF files in a sandbox. An admin enables the feature per environment first, user authentication is required, files max 16 MB and 10 per upload, and execution bills as premium generative AI tools. Preview feature.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Turn on File uploads and Code interpreter in the agent settings, then check in the test pane that code actually ran and compare the result against a control total, because executed code can still sum the wrong column.
- Admins/CoE: Code interpreter is off by default; enable it per environment in the Power Platform admin center or via the Environment Management Settings API, and note sovereign clouds such as GCC and GCC High are not supported.
- Security/Compliance: The agent must use user authentication since Direct Line with No authentication does not work, and downloaded tables and charts should be treated like data exports, so test only with synthetic or approved files.
- Leadership/Business: Code generation and execution count as premium text and generative AI tools features in Copilot Studio billing, so check current rates before rolling this out.
