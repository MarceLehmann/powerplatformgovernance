---
title: 'Yes/No trigger column: start a Power Automate flow on demand and reset the
  flag'
description: 'Use a dedicated Yes/No column as a deliberate flow trigger: set it to
  Yes to run, filter the trigger to Yes only, and have the flow set it back to No
  as its last step.'
date: '2026-12-11T07:12:31Z'
author: governance_editorial
lang: en
toc: false
tags:
- power-automate
- dataverse
- power-apps
- security
content_type: curated_summary
curation_id: d855eae2da6a4f161d5cf292
image:
  path: "/assets/img/curated/d855eae2da6a4f161d5cf292.png"
  alt: 'Governance card: An explicit Yes column fires the flow only on intent. The
    flow resets it to No, so the flag doubles as a done signal.'
permalink: "/en/posts/yes-no-trigger-column-start-a-power-automate-flow-on-demand-and-reset-d855eae2/"
translation_url: "/de/posts/yes-no-trigger-column-start-a-power-automate-flow-on-demand-and-reset-d855eae2/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-190-trigger-column-yes-no-flow-canvas-app/
source_site_url: https://www.powerplatformtip.com/
source_title: 'PowerPlatformTip 190: A Yes/No Trigger Column That Starts a Flow and
  Resets Itself'
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-11'
source_type: article
faq:
- question: How do I stop a Power Automate Dataverse flow from firing on every column
    edit?
  answer: Create a Yes/No trigger column, select only it in the trigger and filter
    rows to that column eq true, so unrelated edits never start the flow.
- question: Why does the flow reset the Yes/No trigger column to No as its last step?
  answer: The reset marks the run as finished and re-arms the flag for the next request.
    Filtering the trigger to Yes only stops the No write from looping the flow.
- question: Does a Yes/No trigger column flow need a premium license in Power Automate?
  answer: The Dataverse variant is premium, so the flow owner needs Power Automate
    Premium or Power Apps Premium. A SharePoint version of the pattern runs on standard
    connectors.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/d855eae2da6a4f161d5cf292-en.mp4
  poster: /assets/img/animations/d855eae2da6a4f161d5cf292-en.poster.webp
  width: 800
  height: 450
  alt: "A Dataverse row uses a Yes/No column as an on demand trigger: add the column, filter the modified row trigger to Yes, run the flow logic in a Scope, then reset the column to No."
---

## TL;DR

Add a Yes/No column such as Start Flow, default No. Trigger the flow on the Dataverse modified-row trigger with only that column selected and filter rows to startflow eq true. The flow runs its logic in a Scope, then sets the column back to No, with a failure-path update doing the same. Filtering to Yes prevents the reset from looping the flow.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Build the deliberate trigger pattern with a Yes/No column, a filtered trigger, and a reset as the last step plus a failure-path update, so flows run only on intent and the flag doubles as a done signal.
- Admins/CoE: Standardize this pattern to cut wasted runs from noisy create/modify triggers; note the Dataverse connector is premium, so flow owners need Power Automate Premium (or Power Apps Premium if app-associated), while the SharePoint variant runs on standard connectors.
- Security/Compliance: Limit write access to the trigger column, check in the flow that the requesting person may run the privileged action on that record, and give flow connections only the rights they need.
