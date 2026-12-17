---
title: Add a flow co-owner with an admin flow and know what it cannot change
description: A reusable admin flow reads flow owners, adds a successor as co-owner
  with Edit Flow Owner Role as Admin, and verifies the result, but cannot remove the
  primary Owner.
date: '2026-12-17T07:30:32Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- ownership
- power-automate
- security
content_type: curated_summary
curation_id: 9a8c9e6b18f3041e78cb8029
image:
  path: "/assets/img/curated/9a8c9e6b18f3041e78cb8029.png"
  alt: 'Governance card: Adding a co-owner is step one. The primary owner stays until
    you change it in the solution.'
permalink: "/en/posts/add-a-flow-co-owner-with-an-admin-flow-and-know-what-it-cannot-change-9a8c9e6b/"
translation_url: "/de/posts/add-a-flow-co-owner-with-an-admin-flow-and-know-what-it-cannot-change-9a8c9e6b/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-197-hand-over-flow-owner-with-admin-flow/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 197: 'Add a Successor as Flow Co-Owner with an Admin
  Flow (and What It Cannot Do)'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-17'
source_updated_at: '2026-12-17'
source_type: article
faq:
- question: How do I add a co-owner to a Power Automate flow as an admin?
  answer: Use the Power Automate for Admins connector action Edit Flow Owner Role
    as Admin with the flow ID, the new owner's object ID and the role CanEdit.
- question: Can the Power Automate for Admins connector remove the primary owner of
    a flow?
  answer: No. The delete call for the original Owner returned Forbidden in testing.
    It can remove co-owners, while the primary owner is changed in the solution details.
- question: How do you change the owner of a non-solution cloud flow?
  answer: Add the flow to a solution first, or recreate it through export and import,
    Save as or Send a copy, because the owner is part of the flow identity.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
---

## TL;DR

Build one admin flow with the Power Automate for Admins connector: read owners with Get Flow Owner Role as Admin, add the successor as CanEdit via Edit Flow Owner Role as Admin, then read the owners again. Use a dryRun switch and protect the premium HTTP trigger. Testing showed the co-owner is added, the primary Owner stays, and deleting the Owner returns Forbidden.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Wrap Get and Edit Flow Owner Role as Admin in a reusable flow with dryRun, Try/Catch and a restricted log so offboarding adds co-owners repeatably and verifiably.
- Security/Compliance: Restrict the premium HTTP trigger with Entra ID and an allow list, because whoever can call the URL can add any user as co-owner of any flow, and return owner data only to authorised callers.
- Makers: Add non-solution flows to a solution first, since the primary owner is part of the flow identity and can only be edited in place there.
- Leadership/Business: Budget the full handover, including old connections and the successor&\#39;s licence, before calling it downtime-free.
