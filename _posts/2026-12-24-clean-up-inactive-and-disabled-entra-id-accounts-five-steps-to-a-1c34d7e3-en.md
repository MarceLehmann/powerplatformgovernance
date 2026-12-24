---
title: 'Clean up inactive and disabled Entra ID accounts: five steps to a repeatable
  sweep'
description: Define inactivity thresholds, list accounts by last sign-in, hand over
  their Teams, groups and licenses, then disable or delete them on a monthly or quarterly
  schedule.
date: '2026-12-24T05:01:23Z'
author: governance_editorial
lang: en
toc: false
tags:
- governance
- security
- ownership
- compliance
content_type: curated_summary
curation_id: 1c34d7e3df45ad31e1849f87
image:
  path: "/assets/img/curated/1c34d7e3df45ad31e1849f87.png"
  alt: 'Governance card: Disabling an account ends nothing. It still owns Teams, groups
    and a paid license.'
permalink: "/en/posts/clean-up-inactive-and-disabled-entra-id-accounts-five-steps-to-a-1c34d7e3/"
translation_url: "/de/posts/clean-up-inactive-and-disabled-entra-id-accounts-five-steps-to-a-1c34d7e3/"
source_url: https://rencore.com/en/blog/clean-up-inactive-entra-accounts/
source_site_url: https://rencore.com/
source_title: How to clean up inactive and disabled accounts in Microsoft Entra ID
source_name: Rencore Blog
source_language: en
source_language_name: English
source_author: Sven Seidenberg
source_published_at: '2026-11-03'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: Which Entra ID license do I need to see the last sign-in date of a user?
  answer: Seeing a user's lastSignInDateTime requires Microsoft Entra ID P1 or P2,
    and automated inactive-user access reviews need Entra ID Governance licensing.
- question: Does Microsoft Entra ID delete inactive accounts automatically?
  answer: No. Entra ID Governance access reviews and lifecycle workflows can act on
    accounts, but they do not report which Teams, groups or licenses the account still
    holds.
- question: What happens to Teams and licenses when an employee's Entra account is
    disabled?
  answer: Nothing is removed. Licenses keep being billed and the account can stay
    the only owner of a Team or site until ownership is transferred.
animation:
  video: /assets/img/animations/1c34d7e3df45ad31e1849f87-en.mp4
  poster: /assets/img/animations/1c34d7e3df45ad31e1849f87-en.poster.webp
  width: 800
  height: 450
  alt: "A five step sweep shows setting inactivity thresholds, listing accounts by last sign in, handing over Teams and groups, reclaiming licenses, and disabling or deleting accounts on a monthly or quarterly schedule."
---

## TL;DR

Disabled Entra ID accounts keep their licenses, group memberships and ownership of Teams, groups, sites and OneDrive. Set inactivity thresholds in days for internal users and guests separately, list accounts by last sign-in, which requires Entra ID P1 or P2, then hand over ownership, reclaim licenses and delete accounts on a monthly or quarterly schedule, keeping records as audit evidence.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Run the five-step sweep monthly or quarterly, transfer Team and group ownership before disabling accounts, and keep the decisions as evidence an auditor can follow.
- Security/Compliance: Enabled but inactive accounts are the riskier case because they can still sign in with weak passwords or missing MFA, so agree day thresholds and exemptions in a written rule.
- Leadership/Business: Disabled leaver and guest accounts keep costing license money every month, so a recurring cleanup turns stale accounts into reclaimed budget.
