---
title: Ground a Copilot Studio Agent on SharePoint - Secure, Current, Permission-Trimmed
description: Add SharePoint as a knowledge source so a Copilot Studio agent answers
  from live documents, respecting user permissions, with filters and ungrounded answers
  off.
date: '2026-12-08T10:37:13Z'
author: governance_editorial
lang: en
toc: false
tags:
- security
- copilot-studio
content_type: curated_summary
curation_id: 6b87e58b55310486d9843265
image:
  path: "/assets/img/curated/6b87e58b55310486d9843265.png"
  alt: 'Governance card: A grounded agent answers only what the user may already read.
    SharePoint permissions do the access control.'
permalink: "/en/posts/ground-a-copilot-studio-agent-on-sharepoint-secure-current-permission-6b87e58b/"
translation_url: "/de/posts/ground-a-copilot-studio-agent-on-sharepoint-secure-current-permission-6b87e58b/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-187-ground-copilot-studio-agent-sharepoint/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 187: Ground a Copilot Studio Agent on SharePoint"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-08'
source_updated_at: '2026-12-07'
source_type: article
faq:
- question: How do I stop my Copilot Studio agent from answering from the open web?
  answer: Switch off Web Search, the agent-level Allow ungrounded responses and the
    topic-level general knowledge option. These switches do not restrict other registered
    sources, topics or tools, so check those separately.
- question: Why is my Copilot Studio agent not returning answers for some SharePoint
    files?
  answer: Files protected by encrypting sensitivity labels or passwords cannot be
    grounded and may return no response. Also check that the content is registered
    as a knowledge source.
- question: Which permissions does a manually authenticated Copilot Studio agent need
    to read SharePoint?
  answer: The app registration needs Sites.Read.All and Files.Read.All as delegated
    permissions so the agent reads on behalf of the signed-in user. No authentication
    retrieves nothing.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/6b87e58b55310486d9843265-en.mp4
  poster: /assets/img/animations/6b87e58b55310486d9843265-en.poster.webp
  width: 800
  height: 450
  alt: "Sequence shows adding SharePoint as a knowledge source in Copilot Studio, entering the site or library URL, adding a detailed description and optional filters, then turning off Web Search and ungrounded answers."
---

## TL;DR

In Copilot Studio, add SharePoint as a knowledge source: enter the site or library URL, write a detailed description that drives generative orchestration, and optionally filter by Title, Author or Modified on. Turn off Web Search and ungrounded responses to force answers from documents only. Answers are security-trimmed to each user&\#39;s SharePoint permissions, and encryption-protected files cannot be grounded.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Register the SharePoint URL, write a detailed description, turn off Web Search and ungrounded responses, then test a question whose answer exists only in another source to confirm the fallback.
- Admins/CoE: Remember only registered content is grounded, hyperlinks are not crawled, Restricted SharePoint Search blocks the source, and lists count separately with up to ten at a time.
- Security/Compliance: Check that manual Entra ID authentication uses delegated Sites.Read.All and Files.Read.All scopes, and note encrypted-label or password-protected files cannot be grounded.
