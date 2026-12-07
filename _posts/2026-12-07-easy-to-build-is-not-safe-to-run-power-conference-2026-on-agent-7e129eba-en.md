---
title: 'Easy to build is not safe to run: Power Conference 2026 on agent governance
  by default'
description: Emma Cooper's Prague keynote argued that built-in governance, admin visibility
  and managed runtime controls are what make easy-to-build agents safe to run.
date: '2026-12-07T04:35:14Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- security
- copilot-studio
- dataverse
- power-automate
content_type: curated_summary
curation_id: 7e129eba83f139962c467eeb
image:
  path: "/assets/img/curated/7e129eba83f139962c467eeb.png"
  alt: 'Governance card: Easy to build is not safe to run. The gap between the two
    is where governance earns its keep.'
permalink: "/en/posts/easy-to-build-is-not-safe-to-run-power-conference-2026-on-agent-7e129eba/"
translation_url: "/de/posts/easy-to-build-is-not-safe-to-run-power-conference-2026-on-agent-7e129eba/"
source_url: https://www.karlex.fi/easy-to-build-safe-to-run-no-cliffs-from-cowork-to-vs-code-at-power-conference-2026/
source_site_url: https://www.karlex.fi/
source_title: 'Easy to build, safe to run: no cliffs from Cowork to VS Code at Power
  Conference 2026'
source_name: Karlex
source_language: en
source_language_name: English
source_author: Karl-Johan Spiik
source_published_at: '2026-12-07'
source_type: article
faq:
- question: What does the Copilot Managed Runtime do for apps built outside Power
    Platform?
  answer: It accepts apps built in tools like VS Code, Claude Code or Lovable and
    runs them as fully managed, enterprise-governed apps connected to Work IQ.
- question: Can admins see who built an agent and what data it uses in the Microsoft
    365 admin center?
  answer: Yes, administrators see every agent and app, its builder and its data sources,
    and they can block or delete it from there.
- question: How do you change a Copilot Studio agent's instructions safely from VS
    Code?
  answer: Connect GitHub Copilot CLI to the Copilot Studio MCP server, review the
    drafted diff, and apply it as a draft after a clean dry run.
animation:
  video: /assets/img/animations/7e129eba83f139962c467eeb-en.mp4
  poster: /assets/img/animations/7e129eba83f139962c467eeb-en.poster.webp
  width: 800
  height: 450
  alt: "A 3 step sequence shows how to change a Copilot Studio agent safely from VS Code by connecting GitHub Copilot CLI to the MCP server, reviewing the drafted diff, and applying it as a draft after a clean dry run."
---

## TL;DR

At Power Conference 2026 in Prague, Microsoft&\#39;s Emma Cooper argued that easy to build is not safe to run. Demos showed Copilot Cowork triaging an underwriter inbox, a Copilot Studio agent team drafted in about eleven minutes, and the Copilot Managed Runtime, generally available since Ignite, governing apps from any build tool, with cascading spend limits and budgets.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Use the Power Platform admin center for spend by agent and user with cascading limits and budgets, and the Microsoft 365 admin center to see every agent, its builder and its data, then block or delete as needed.
- Makers: A workflow is where you get determinism; the new designer adds Classify nodes, a mid-flow Copilot handoff and a monitor that shows the credits each run spends.
- Security/Compliance: Default policies cover allowed connector actions, sharing limits, content security policies and trusted sources, and least privilege still applies, as in the author&\#39;s mailbox agent that cannot send mail.
- Leadership/Business: Existing apps and flows become context for agents through Work IQ, so current Power Platform investments carry into the agent era instead of starting over.
