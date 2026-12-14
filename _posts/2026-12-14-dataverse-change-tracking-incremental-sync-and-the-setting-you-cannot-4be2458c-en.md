---
title: 'Dataverse Change Tracking: Incremental Sync and the Setting You Cannot Undo'
description: How Dataverse Change Tracking sends only created, updated and deleted
  records to external apps via Web API delta links, and the irreversible table setting
  admins must weigh first.
date: '2026-12-14T13:19:11Z'
author: governance_editorial
lang: en
toc: false
tags:
- dataverse
- power-apps
- environments
content_type: curated_summary
curation_id: 4be2458ca0fc8d087c50a8d0
image:
  path: "/assets/img/curated/4be2458ca0fc8d087c50a8d0.png"
  alt: 'Governance card: Change tracking is a one-way door. Once enabled on a Dataverse
    table, it cannot be disabled.'
permalink: "/en/posts/dataverse-change-tracking-incremental-sync-and-the-setting-you-cannot-4be2458c/"
translation_url: "/de/posts/dataverse-change-tracking-incremental-sync-and-the-setting-you-cannot-4be2458c/"
source_url: https://softchief.com/dataverse-change-tracking-incremental-sync/
source_site_url: https://softchief.com/
source_title: 'Dataverse Change Tracking: How to Capture Incremental Data Changes
  for External Applications'
source_name: Softchief Technologies
source_language: en
source_language_name: English
source_author: Softchief
source_published_at: '2026-12-14'
source_type: article
faq:
- question: Is it possible to turn change tracking off again for a Dataverse table?
  answer: No. Microsoft documents that the setting cannot be reversed once enabled,
    so test the integration and check table eligibility before production use.
- question: How do I get only the changed records from a Dataverse table into an external
    system?
  answer: Add the Prefer odata.track-changes header to your initial Web API request,
    then call the returned delta link to receive only created, updated and deleted
    records.
- question: How are deleted records marked in the data Dataverse sends to an external
    sync?
  answer: It appears as a deleted-entity object containing the record id and the reason
    deleted, which the consuming system must apply as a deletion or soft deletion.
animation:
  video: /assets/img/animations/4be2458ca0fc8d087c50a8d0-en.mp4
  poster: /assets/img/animations/4be2458ca0fc8d087c50a8d0-en.poster.webp
  width: 800
  height: 450
  alt: "Sequence shows Dataverse change tracking setup and sync flow: check eligibility, enable Track changes, request with odata.track-changes, store the delta link, then advance the checkpoint only after commit."
---

## TL;DR

Dataverse Change Tracking lets external applications retrieve only the records created, updated or deleted since the last sync instead of full extracts. Enable it per table in Power Apps, confirm eligibility via the CanChangeTrackingBeEnabled property, request changes with the odata.track-changes header, store the returned delta link, and never advance the checkpoint before the external database commits the changes.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Enable Track changes in a table&\#39;s advanced options in Power Apps, limit responses with $select to needed columns, and handle deleted-entity objects in delta responses as deletions your target store must apply.
- Admins/CoE: Check table eligibility and the integration design before enabling tracking in production, since the setting cannot be disabled later and full-table polling wastes API capacity and bandwidth.
- Security/Compliance: Run the synchronization worker with Microsoft Entra ID authentication through MSAL and a securely configured application identity, and store delta links as opaque values without modifying or decoding them.
