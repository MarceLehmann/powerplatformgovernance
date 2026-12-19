---
title: 'Filter your Dataverse prompt column: stop paying credits for rows that need
  no AI'
description: A filter condition on a prompt column makes the AI run only for eligible
  records. Status 2000 shows skipped rows, and the Automation center shows credit
  use.
date: '2026-12-19T07:31:06Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- dataverse
- power-apps
- power-automate
content_type: curated_summary
curation_id: '044865a7138c3654757ed1c1'
image:
  path: "/assets/img/curated/044865a7138c3654757ed1c1.png"
  alt: 'Governance card: A prompt column runs on every change. A filter condition
    is the cheapest control you have.'
permalink: "/en/posts/filter-your-dataverse-prompt-column-stop-paying-credits-for-rows-that-044865a7/"
translation_url: "/de/posts/filter-your-dataverse-prompt-column-stop-paying-credits-for-rows-that-044865a7/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-199-prompt-column-filter-stop-burning-credits/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 199: 'Add a Filter to Your Prompt Column and Stop
  Burning Credits'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-18'
source_updated_at: '2026-12-18'
source_type: article
faq:
- question: What does status 2000 mean on a Dataverse prompt column?
  answer: Status 2000 means the prompt column was skipped because the record did not
    meet the filter conditions, so no AI call was made and no credits were used.
- question: Do prompt columns recalculate existing records after I change the prompt?
  answer: No. Existing records are not processed by default and on-demand execution
    is not supported; a prompt runs again only on create or when an input column is
    updated.
- question: Where can I see which credits a prompt column consumed?
  answer: In Power Automate, open Automation center, Monitor, AI Builder activity;
    the Estimated consumption column shows credits per execution and whether AI Builder
    or Copilot Credits were used.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/044865a7138c3654757ed1c1-en.mp4
  poster: /assets/img/animations/044865a7138c3654757ed1c1-en.poster.webp
  width: 800
  height: 450
  alt: "A Dataverse prompt column is filtered with Apply filter, nonmatching rows are skipped with status 2000 or 2001, and credit use is checked in Automation center."
---

## TL;DR

Add a filter condition to a Dataverse prompt column via Apply filter on the table variable so the prompt runs only for matching records, such as feedback rows with free text. Skipped rows get status 2000, unchanged inputs get 2001, and neither makes an AI call. Credit use per execution shows in Automation center, AI Builder activity, under Estimated consumption.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Add the filter condition inside the prompt column definition itself rather than gating in a flow, and keep the required PromptColumnRecordId input variable untouched when saving.
- Admins/CoE: Compare executions and Estimated consumption in the Automation center AI Builder activity before and after adding filters, and confirm the Apply filter enhancement has rolled out to your environment.
- Security/Compliance: Prompt columns are not audited, so treat them as unlogged AI processing, and never disable Block unmanaged customizations in production just to edit a column.
- Leadership/Business: AI Builder credits are retiring, so budget prompt column consumption in Copilot Credits and read status 2000 rows as spend the filter already avoided.
