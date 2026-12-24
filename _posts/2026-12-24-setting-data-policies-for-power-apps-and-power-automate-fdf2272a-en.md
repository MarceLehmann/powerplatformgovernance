---
title: Setting data policies for Power Apps and Power Automate
description: Connectors sorted into business, non-business and blocked groups, a tenant-wide
  policy as the floor, strictest rules on the default environment and impact testing
  before assignment.
date: '2026-12-24T05:01:20Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- dlp
- environments
- power-apps
- power-automate
content_type: curated_summary
curation_id: fdf2272a8457304be734e817
image:
  path: "/assets/img/curated/fdf2272a8457304be734e817.png"
  alt: 'Governance card: A data policy decides which connectors an app may combine.
    Check what it suspends before you assign it.'
permalink: "/en/posts/setting-data-policies-for-power-apps-and-power-automate-fdf2272a/"
translation_url: "/de/posts/setting-data-policies-for-power-apps-and-power-automate-fdf2272a/"
source_url: https://rencore.com/en/blog/set-power-platform-data-policies/
source_site_url: https://rencore.com/
source_title: How to set data policies for Power Apps and Power Automate
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Torsten Mandelkow
source_published_at: '2026-12-08'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: What happens to my apps and flows when I assign a new Power Platform data
    policy?
  answer: A flow that breaks the new policy can still be saved but is marked suspended
    and stops running. List affected flows first and warn their owners.
- question: How do Power Platform data policies differ from Microsoft Purview DLP
    policies?
  answer: Purview DLP inspects sensitive content in Microsoft 365 locations, while
    Power Platform data policies control which connectors an app or flow may combine.
- question: Do Power Platform data policies on one environment add to or replace the
    tenant policy?
  answer: They only add extra rules for one environment. Where several policies apply,
    the most restrictive combination wins.
animation:
  video: /assets/img/animations/fdf2272a8457304be734e817-en.mp4
  poster: /assets/img/animations/fdf2272a8457304be734e817-en.poster.webp
  width: 800
  height: 450
  alt: "A four step sequence shows how to set Power Platform data policies: classify connectors, set a tenant wide baseline, tighten the default environment, then test affected apps and flows before assignment."
---

## TL;DR

Power Platform data policies sort connectors into business, non-business and blocked groups; connectors from different groups cannot be combined in one app or flow. Set one tenant-wide policy as the floor, add environment exceptions that cannot override it, give the default environment the strictest rules, list the apps and flows a change would suspend before assigning it, and review exceptions quarterly.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Classify the connectors your teams rely on, set one tenant-wide policy as the floor, and give the default environment the strictest rules since every employee can build there.
- Makers: Before a policy tightens, check which apps and flows use restricted connectors; a flow that breaks a new policy is saved as suspended and stops running until fixed.
- Security/Compliance: Power Platform data policies control connector combinations, not content inspection, so pair them with Purview DLP which covers what the data is.
- Leadership/Business: Budget a quarterly review so each environment exception keeps a business reason and every affected app and flow still has an owner.
