---
title: 'Power Automate Approvals: First to Respond Plus Timeout Escalation'
description: Use the Approve/Reject - First to respond approval type so any single
  approver completes the request, then add a Timeout and Configure run after to escalate
  when nobody answers.
date: '2026-12-07T10:35:40Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- power-automate
content_type: curated_summary
curation_id: ef7b3438e800ab0c6f147e59
image:
  path: "/assets/img/curated/ef7b3438e800ab0c6f147e59.png"
  alt: 'Governance card: First to respond ends the waiting. A timeout turns silence
    into escalation.'
permalink: "/en/posts/power-automate-approvals-first-to-respond-plus-timeout-escalation-ef7b3438/"
translation_url: "/de/posts/power-automate-approvals-first-to-respond-plus-timeout-escalation-ef7b3438/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-186-approvals-first-to-respond-escalation-power-automate/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 186: Scale Approvals - One of Many Approves, Plus
  Deadline Escalation"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-07'
source_updated_at: '2026-12-07'
source_type: article
faq:
- question: How do I let any one of several managers approve in Power Automate?
  answer: Use the Approve/Reject - First to respond approval type and put all managers
    in Assigned to, semicolon-separated or as a Microsoft 365 group.
- question: How do I escalate a Power Automate approval when nobody responds before
    the deadline?
  answer: Set a Timeout on the approval action, for example P2D for two days, then
    run your escalation step with Configure run after set to has timed out.
- question: Why does my Power Automate approval still show as pending after the flow
    timed out?
  answer: The timeout only stops the flow from waiting; the request stays open in
    the Approvals center, so a late answer can be recorded without reaching the flow.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/ef7b3438e800ab0c6f147e59-en.mp4
  poster: /assets/img/animations/ef7b3438e800ab0c6f147e59-en.poster.webp
  width: 800
  height: 450
  alt: "A 3 step flow shows choosing First to respond, adding all approvers in Assigned to, and using Timeout with Configure run after to escalate if nobody answers."
---

## TL;DR

In Power Automate, choose the Approve/Reject - First to respond approval type and list all eligible approvers in Assigned to, separated by semicolons or as a Microsoft 365 group, so the first decision completes the request. Set a Timeout in ISO 8601 format such as P2D and branch an escalation step on has timed out via Configure run after.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Build one-of-many sign-offs with the First to respond approval type, list every approver in Assigned to, and set an ISO 8601 timeout caught by Configure run after so stalled requests escalate instead of hanging.
- Admins/CoE: Standardise this pattern in templates and tell users a timeout only stops the flow; the original approval can stay pending in the Approvals center and a late answer may still be recorded there.
