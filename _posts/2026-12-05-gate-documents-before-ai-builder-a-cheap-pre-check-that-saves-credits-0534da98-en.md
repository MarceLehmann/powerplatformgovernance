---
title: 'Gate Documents Before AI Builder: A Cheap Pre-Check That Saves Credits'
description: AI Builder document processing bills every page. Add a free Power Automate
  pre-check on file extension, size and keywords so only real invoices reach the model.
date: '2026-12-05T10:31:59Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- power-automate
content_type: curated_summary
curation_id: 0534da9818cf0bfcbf9e19fa
image:
  path: "/assets/img/curated/0534da9818cf0bfcbf9e19fa.png"
  alt: 'Governance card: Every page you send to AI Builder burns credits, even the
    ones with no business value. Gate the junk before the model.'
permalink: "/en/posts/gate-documents-before-ai-builder-a-cheap-pre-check-that-saves-credits-0534da98/"
translation_url: "/de/posts/gate-documents-before-ai-builder-a-cheap-pre-check-that-saves-credits-0534da98/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-184-ai-builder-document-pre-check-power-automate/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 184: Gate Documents Before AI Builder – A Cheap Pre-Check
  That Saves Credits"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-05'
source_updated_at: '2026-12-05'
source_type: article
faq:
- question: How do I stop Power Automate from sending junk email attachments into
    AI Builder?
  answer: 'Add three Condition gates before the AI Builder action: extension allowlist,
    size range and a keyword match. Only files passing all three reach the model.'
- question: Where can I see how much AI Builder capacity my document pre-check actually
    saves?
  answer: Review AI Builder capacity and usage in the Power Platform admin center
    before and after adding the gate, and pair it with your skip and accept log.
- question: What if my invoice file names are unreliable for a keyword pre-check?
  answer: Keep the extension and size gates, but run the keyword match on a cheap
    text extract from a thumbnail or first-page OCR pass instead of the file name.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/0534da9818cf0bfcbf9e19fa-en.mp4
  poster: /assets/img/animations/0534da9818cf0bfcbf9e19fa-en.poster.webp
  width: 800
  height: 450
  alt: "A Power Automate pre-check filters attachments by extension, size and keyword, then sends only passing files to AI Builder while skipped files are logged."
---

## TL;DR

AI Builder document processing bills every page, so signature images, blank scans and terms appendices burn credits. Add a free Power Automate pre-check before the model: an extension allowlist, a size range near 20 KB to 20 MB, and a keyword match on the file name. Only files passing all gates reach the model; skips are logged.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Put a Condition with extension, size and keyword checks before every AI Builder document processing action, log skipped attachments with a reason, and retune thresholds and keywords from the skip log.
- Admins/CoE: Compare model calls, processed pages and consumption in the Power Platform admin center before and after the gate on a comparable inbox, since skip rates alone do not prove savings.
- Security/Compliance: Attachment names can contain confidential details, so restrict who can see run history and log an internal reference instead of the full file name.
- Leadership/Business: The gate removes paid processing of junk attachments and speeds up flows, with no premium connector cost added.
