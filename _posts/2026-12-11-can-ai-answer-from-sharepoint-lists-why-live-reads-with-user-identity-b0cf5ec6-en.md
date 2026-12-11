---
title: Can AI answer from SharePoint lists? Why live reads with user identity beat
  copied indexes
description: AI assistants can answer from SharePoint registers only if they read
  rows live with the asking user's identity. Copied indexes risk stale data and leaked
  row permissions.
date: '2026-12-11T19:13:26Z'
author: governance_editorial
lang: en
toc: false
tags:
- security
- compliance
- governance
- copilot-studio
- dataverse
content_type: curated_summary
curation_id: b0cf5ec6877281304961ec02
image:
  path: "/assets/img/curated/b0cf5ec6877281304961ec02.png"
  alt: 'Governance card: An AI that copies your list can show rows you could never
    open. Live reads with user identity close that gap.'
permalink: "/en/posts/can-ai-answer-from-sharepoint-lists-why-live-reads-with-user-identity-b0cf5ec6/"
translation_url: "/de/posts/can-ai-answer-from-sharepoint-lists-why-live-reads-with-user-identity-b0cf5ec6/"
source_url: https://pnp.github.io/blog/post/can-ai-answer-from-sharepoint-lists-row-permissions/
source_site_url: https://pnp.github.io/
source_title: Can AI answer from SharePoint lists? Registers, rows and each person's
  permissions
source_name: Microsoft 365 and Power Platform Community Blog (PnP)
source_language: en
source_language_name: English
source_author: Kaspars Jurjāns
source_published_at: '2026-12-10'
source_type: article
faq:
- question: How do I stop an AI agent from showing SharePoint rows a user has no permission
    to see?
  answer: Have the assistant read the list live with the asking user's identity instead
    of from a copied index. SharePoint row permissions then decide which rows appear.
- question: What limits apply when adding a SharePoint list as knowledge in Agent
    Builder?
  answer: Agent Builder accepts up to one SharePoint list per agent, with a maximum
    of 20,000 items and 50 MB of raw text, and notes any truncation in its response.
- question: How do I keep sensitive columns like personal ID numbers out of AI answers
    from SharePoint lists?
  answer: Keep a blocked column list applied before rows reach the model, matching
    the internal SharePoint column name, which can differ from the name users see.
---

## TL;DR

An assistant can answer from SharePoint lists only if it reads them live at question time with the asking user&\#39;s sign-in, so row permissions decide each answer. Copied indexes go stale and can expose rows the user cannot open. Copilot Studio ingests lists into Dataverse with user authentication; Agent Builder allows one list, max 20,000 items. Blocked columns must match internal names.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Run the two-user test before trusting any assistant with a register: hide two rows from user B by stopping inheritance and check that no hidden row, title or value appears in B&\#39;s answer.
- Security/Compliance: Maintain a blocked column list, matched to internal column names, so values like personal ID numbers are removed before rows reach the model.
- Makers: Note the documented agent limits: Agent Builder takes one list per agent, up to 20,000 items and 50 MB of text, and flags truncation in the response.
- Leadership/Business: Ask vendors whether lists are read live or copied, whose identity reads the rows, and what happens when a list exceeds what one question can read.
