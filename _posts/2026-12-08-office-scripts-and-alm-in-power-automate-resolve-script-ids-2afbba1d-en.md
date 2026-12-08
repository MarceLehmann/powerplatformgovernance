---
title: 'Office Scripts and ALM in Power Automate: Resolve Script IDs Dynamically with
  Environment Variables'
description: 'Make Power Automate flows that run Office Scripts ALM-safe: environment
  variables for site URL and script name, plus SharePoint HTTP calls to fetch driveId
  and scriptId at runtime.'
date: '2026-12-08T16:47:39Z'
author: governance_editorial
lang: en
toc: false
tags:
- alm
- environments
- power-automate
content_type: curated_summary
curation_id: 2afbba1d790f079dd0fb0092
image:
  path: "/assets/img/curated/2afbba1d790f079dd0fb0092.png"
  alt: 'Governance card: Hardcoded script IDs break the moment a flow moves environments.
    Resolve them at runtime instead.'
permalink: "/en/posts/office-scripts-and-alm-in-power-automate-resolve-script-ids-2afbba1d/"
translation_url: "/de/posts/office-scripts-and-alm-in-power-automate-resolve-script-ids-2afbba1d/"
source_url: https://veronicageek.com/2026/office-scripts-and-alm-in-power-automate/
source_site_url: https://veronicageek.com/
source_title: Office Scripts and ALM in Power Automate
source_name: Veronique's Blog
source_language: en
source_language_name: English
source_author: Veronique Lengelle
source_published_at: '2026-12-08'
source_type: article
faq:
- question: How do I set the Script parameter of the Run a script from a SharePoint
    library action dynamically?
  answer: Resolve it at runtime with a SharePoint HTTP request and reference the returned
    id in the action's Script parameter. No pre-run or manual copying of the ID is
    needed.
- question: Which values should I store as environment variables when a flow runs
    an Excel script?
  answer: Store the SharePoint site URL and the script name including its extension.
    These two values drive the lookups for the document library and the script itself.
- question: How do I find the driveId of a SharePoint document library in Power Automate?
  answer: Use an HTTP request to SharePoint that returns all library driveIds, then
    a Filter array keyed on the library name to keep the one hosting your scripts.
animation:
  video: /assets/img/animations/2afbba1d790f079dd0fb0092-en.mp4
  poster: /assets/img/animations/2afbba1d790f079dd0fb0092-en.poster.webp
  width: 800
  height: 450
  alt: "A Power Automate flow uses environment variables for site URL and script name, calls SharePoint to get the library driveId and scriptId, then passes the scriptId into Run a script."
---

## TL;DR

Flows that run Office Scripts belong in a solution with two environment variables: site URL and script name including its extension. Two SharePoint HTTP calls then resolve the document library driveId and the scriptId at runtime, and the Run a script action receives that dynamic scriptId. Hardcoded IDs disappear, so deployments between environments work without pre-running the flow.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Put flows that run Office Scripts in a solution and add environment variables for the site URL and the script name with extension. Two SharePoint HTTP calls plus a Filter array then resolve driveId and scriptId at runtime, so no hardcoded ID ships with your flow.
- Admins/CoE: Back this pattern in your ALM standards and reviews, since dynamic lookups let flows move between environments without anyone pre-running them just to capture an ID.
