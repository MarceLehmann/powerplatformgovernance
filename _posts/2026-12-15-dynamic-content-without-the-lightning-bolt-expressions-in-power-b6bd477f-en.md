---
title: 'Dynamic content without the lightning bolt: expressions in Power Automate
  string settings'
description: A missing dynamic content icon in Power Automate does not lock a setting.
  Plain string properties like Timeout accept typed expressions and apply them at
  runtime.
date: '2026-12-15T07:31:04Z'
author: governance_editorial
lang: en
toc: false
tags:
- power-automate
- alm
- governance
content_type: curated_summary
curation_id: b6bd477f0d0d4693aa34344b
image:
  path: "/assets/img/curated/b6bd477f0d0d4693aa34344b.png"
  alt: 'Governance card: A missing lightning bolt is a Designer choice, not a platform
    limit. Typed expressions work in plain string settings like Timeout.'
permalink: "/en/posts/dynamic-content-without-the-lightning-bolt-expressions-in-power-b6bd477f/"
translation_url: "/de/posts/dynamic-content-without-the-lightning-bolt-expressions-in-power-b6bd477f/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-195-dynamic-content-without-lightning-bolt/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 195: 'Dynamic Content Without the Lightning Bolt'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-15'
source_type: article
faq:
- question: Can the Power Automate Timeout field take an expression even without the
    dynamic content icon?
  answer: Yes. Fields like limit.timeout are plain ISO 8601 strings in the workflow
    JSON, so a typed expression is accepted and evaluated at runtime.
- question: Why does a Power Automate setting without the Add dynamic content icon
    still accept expressions?
  answer: The lightning bolt is only a Designer convenience. The underlying action
    is JSON, and plain string properties accept expressions even when no picker is
    offered.
- question: How do I make one Power Automate flow serve different timeout values from
    the trigger?
  answer: Expose a string field such as cardTimeoutIso in the trigger body, reference
    it in the Timeout setting, then add a coalesce fallback and validate the value.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/b6bd477f0d0d4693aa34344b-en.mp4
  poster: /assets/img/animations/b6bd477f0d0d4693aa34344b-en.poster.webp
  width: 800
  height: 450
  alt: "A Power Automate flow is configured by typing a trigger based expression into Timeout, adding a coalesce fallback, checking code view, and then running a test."
---

## TL;DR

In Power Automate, a setting without the Add dynamic content lightning bolt, such as Timeout on an approval action, still accepts a typed expression if it is a plain string property in the underlying JSON. The expression is evaluated at runtime, so one flow can serve different callers instead of being duplicated per fixed value.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Click into settings that show no dynamic content icon, type an expression sourced from your trigger, add a coalesce fallback for missing values, then check code view and run a test.
- Admins/CoE: Treat the Designer as unreliable for audits since dynamic values can sit in fields that look static, and back one configurable flow over duplicate hardcoded variants to limit sprawl.
