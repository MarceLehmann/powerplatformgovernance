---
title: Dynamics 365 Knowledge Article Review, Approval and Publishing Workflows Explained
description: How to build review and multi-level approval workflows for Dynamics 365
  knowledge articles with Power Automate, security roles and Dataverse auditing.
date: '2026-12-12T07:14:11Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- security
- compliance
- dataverse
- power-automate
content_type: curated_summary
curation_id: 8111bf503688d686214a5a62
image:
  path: "/assets/img/curated/8111bf503688d686214a5a62.png"
  alt: 'Governance card: An approval workflow only holds if publishing rights are
    locked down. A hidden button is not a security control.'
permalink: "/en/posts/dynamics-365-knowledge-article-review-approval-and-publishing-8111bf50/"
translation_url: "/de/posts/dynamics-365-knowledge-article-review-approval-and-publishing-8111bf50/"
source_url: https://softchief.com/dynamics-365-customer-service-knowledge-article-workflow/
source_site_url: https://softchief.com/
source_title: 'Dynamics 365 Customer Service Knowledge Management: Article Review,
  Approval, and Publishing Workflows'
source_name: Softchief Technologies
source_language: en
source_language_name: English
source_author: Softchief Author
source_published_at: '2026-12-12'
source_type: article
faq:
- question: Which Dataverse trigger starts an approval flow when a knowledge article
    is submitted for review?
  answer: The When a row is added, modified or deleted trigger on the Knowledge Article
    table, filtered so it fires only when the status reason changes to Needs Review.
- question: What privileges does a user need to publish knowledge articles in Dynamics
    365 Customer Service?
  answer: Publish and Update privileges on the Knowledge Article record type are required
    for publishing operations, and security roles should restrict them to authorized
    publishers.
- question: Can I still use the KBArticle entity for new knowledge management development?
  answer: No, KBArticle, KBArticleTemplate and KBArticleComment are deprecated. Build
    on the KnowledgeArticle table, which supports versions, translations and the full
    article lifecycle.
animation:
  video: /assets/img/animations/8111bf503688d686214a5a62-en.mp4
  poster: /assets/img/animations/8111bf503688d686214a5a62-en.poster.webp
  width: 800
  height: 450
  alt: "A five step flow shows a knowledge article moving through Draft, Review, Approved, Published and Expired in Dynamics 365 Customer Service."
---

## TL;DR

Dynamics 365 Customer Service moves knowledge articles through Draft, Review, Approved, Published and Expired stages using a Business Process Flow on the Dataverse KnowledgeArticle table. Reviewers verify accuracy and compliance, Power Automate can start approvals on a Needs Review status change, and publishing requires Publish and Update privileges, since a Business Process Flow never replaces server-side authorization.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Grant Publish and Update privileges only to dedicated publisher roles, because a Business Process Flow or hidden button never replaces server-side Dataverse authorization.
- Makers: Trigger Power Automate approvals from the Needs Review status change on the KnowledgeArticle table, and add trigger conditions plus idempotency checks so duplicate updates do not create duplicate approval requests.
- Security/Compliance: Use multi-level approvals with a dedicated compliance reviewer stage and enable Dataverse auditing on the KnowledgeArticle table to keep a record of who approved and published what.
- Leadership/Business: Track articles pending review and average approval time in views or Power BI dashboards to spot review bottlenecks before they slow support operations.
