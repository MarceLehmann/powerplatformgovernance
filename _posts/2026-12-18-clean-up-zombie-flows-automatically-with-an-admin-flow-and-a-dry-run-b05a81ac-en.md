---
title: Clean up zombie flows automatically with an admin flow and a dry run first
description: An admin flow reads the Power Platform flow inventory page by page, filters
  deactivated flows by age and prefix, logs a dry run, then deletes approved candidates
  with Remove Flow as Admin.
date: '2026-12-18T07:31:16Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- power-automate
- environments
content_type: curated_summary
curation_id: b05a81ac37f9799fd7487dd3
image:
  path: "/assets/img/curated/b05a81ac37f9799fd7487dd3.png"
  alt: 'Governance card: Turned off is not the same as unused. Sweep zombie flows
    with a dry run first.'
permalink: "/en/posts/clean-up-zombie-flows-automatically-with-an-admin-flow-and-a-dry-run-b05a81ac/"
translation_url: "/de/posts/clean-up-zombie-flows-automatically-with-an-admin-flow-and-a-dry-run-b05a81ac/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-198-zombie-flows-cleanup-admin-flow/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 198: 'Clean Up Zombie Flows Automatically (with a
  Dry Run First)'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-18'
source_type: article
faq:
- question: How do I find and delete deactivated Power Automate flows with an admin
    flow?
  answer: Query Power Platform resources in the Power Platform for Admins V2 connector
    returns the cloud flow inventory, including status and last modified date, page
    by page using a skip token.
- question: How many API calls per minute does the Power Automate for Admins connector
    allow?
  answer: The connector documents 100 API calls per connection per 60 seconds, which
    is why the cleanup flow adds a delay between deletions; the separate Power Automate
    Management connector allows only 5 per 60 seconds.
- question: Can a deleted Power Automate flow be restored after an admin cleanup run?
  answer: No. This sweep keeps no archive or copy of deleted flows, so export or back
    up every flow you might still need before switching dryRun to false.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/b05a81ac37f9799fd7487dd3-en.mp4
  poster: /assets/img/animations/b05a81ac37f9799fd7487dd3-en.poster.webp
  width: 800
  height: 450
  alt: "A Power Automate admin flow reads cloud flow inventory page by page, filters deactivated flows by age and prefix, logs a dry run, then deletes approved candidates."
---

## TL;DR

Build a Power Automate admin flow that reads the cloud flow inventory page by page, filters for Deactivated flows untouched for N days in approved environments, and logs a dry run first. The live run deletes only approved candidates with Remove Flow as Admin at concurrency 1 with a delay. A dev test read 8 flows, found 3 candidates and deleted exactly those.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Run the sweep with dryRun true, review the candidate list, export or back up every flow you might still need, and only then approve the live run, because deletion keeps no archive or copy.
- Security/Compliance: Restrict the trigger to specific admin accounts, because with Anyone anyone holding the URL could set dryRun to false, and run live production deletes in an agreed change window.
- Makers: A deactivated flow becomes a deletion candidate once it ages past the cutoff, so export or back up anything you still need before the sweep.
