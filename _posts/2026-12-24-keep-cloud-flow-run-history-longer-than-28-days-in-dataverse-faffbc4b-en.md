---
title: Keep Cloud Flow Run History Longer Than 28 Days in Dataverse
description: FlowRunTimeToLiveInSeconds on the Organization table controls how long
  solution cloud flow run history stays in Dataverse. Set it beyond the admin center's
  28-day cap.
date: '2026-12-24T07:31:13Z'
author: governance_editorial
lang: en
toc: false
tags:
- power-automate
- dataverse
- governance
- compliance
content_type: curated_summary
curation_id: faffbc4bb122fe77086c952a
image:
  path: "/assets/img/curated/faffbc4bb122fe77086c952a.png"
  alt: 'Governance card: Flow run history vanishes after 28 days. One column on the
    Organization table decides how long it stays.'
permalink: "/en/posts/keep-cloud-flow-run-history-longer-than-28-days-in-dataverse-faffbc4b/"
translation_url: "/de/posts/keep-cloud-flow-run-history-longer-than-28-days-in-dataverse-faffbc4b/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-210-keep-cloud-flow-run-history-longer-than-28-days/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 210: 'Keep Cloud Flow Run History Longer Than 28
  Days'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-24'
source_type: article
faq:
- question: How do I set Power Automate cloud flow run history to 60 days instead
    of 28?
  answer: Set FlowRunTimeToLiveInSeconds on the Organization table to 5184000, either
    in the table browser or with a Web API PATCH.
- question: Do existing flow runs get the new FlowRun retention value in Dataverse?
  answer: No. Only FlowRun records created after the change get the new lifetime;
    existing rows keep the time to live they were created with.
- question: What happens if FlowRunTimeToLiveInSeconds is set to zero on the Organization
    table?
  answer: Zero stops the ingestion of new FlowRun records, so run history is no longer
    written for that environment.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/faffbc4bb122fe77086c952a-en.mp4
  poster: /assets/img/animations/faffbc4bb122fe77086c952a-en.poster.webp
  width: 800
  height: 450
  alt: "A 3 step sequence shows where flow run history is stored, how to set FlowRunTimeToLiveInSeconds to 5184000 in Dataverse, and that only new runs use the new lifetime."
---

## TL;DR

Cloud flow run history for solution flows is stored in the Dataverse FlowRun table, and its lifetime is set by FlowRunTimeToLiveInSeconds on the Organization table. The admin center only offers 7, 14 or 28 days or disabled; for 60 days write 5,184,000 seconds via the table browser or a Web API PATCH. The change affects only new runs, and FlowRun consumes Dataverse database capacity.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Set FlowRunTimeToLiveInSeconds per environment through the table browser or a Web API PATCH, then monitor the capacity tab after a few weeks, because longer retention fills Dataverse database storage and a full table pauses run synchronisation.
- Security/Compliance: Check who can read the FlowRun table and which data is affected before extending retention, since failed runs, error messages and run data stay available environment-wide for the whole period.
- Makers: Only cloud flows in solutions write run history to Dataverse, and a new value applies only to runs started after the change, so extend retention before the audit window starts.
