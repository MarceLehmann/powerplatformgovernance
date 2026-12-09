---
title: Share a Power App with a Security-Enabled Microsoft 365 Group - PowerPlatformTip
  188
description: Enable security on the Microsoft 365 group behind your Team, then share
  the canvas app and set SharePoint list permissions through that single group.
date: '2026-12-09T10:38:54Z'
author: governance_editorial
lang: en
toc: false
tags:
- security
- power-apps
- dataverse
- governance
content_type: curated_summary
curation_id: 2672a9f703b4ef161bdaf12c
image:
  path: "/assets/img/curated/2672a9f703b4ef161bdaf12c.png"
  alt: 'Governance card: Stop sharing apps one person at a time. One security-enabled
    group runs app, data and team access.'
permalink: "/en/posts/share-a-power-app-with-a-security-enabled-microsoft-365-group-2672a9f7/"
translation_url: "/de/posts/share-a-power-app-with-a-security-enabled-microsoft-365-group-2672a9f7/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-188-share-power-apps-m365-group-security-enabled/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 188: Share a Power App the Easy Way with a Security-Enabled
  Microsoft 365 Group"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-08'
source_updated_at: '2026-12-08'
source_type: article
faq:
- question: Why doesn't the Microsoft 365 group behind my Team appear when I share
    a canvas app?
  answer: Groups created through Teams have SecurityEnabled set to False. Enable it
    with Update-MgGroup, then the group appears in the sharing panel after a few minutes.
- question: Can I assign Dataverse security roles to a Microsoft 365 group when sharing
    a canvas app?
  answer: No, the sharing panel assigns Dataverse roles only to users and Entra security
    groups. Create an Entra group team in the environment and assign the role to it.
- question: Does enabling security on a Microsoft 365 group change anything for existing
    Teams members?
  answer: No, Microsoft documents no change to Power Apps or Microsoft 365 behavior.
    The flag only makes the group selectable for app sharing and able to receive security
    tokens.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/2672a9f703b4ef161bdaf12c-en.mp4
  poster: /assets/img/animations/2672a9f703b4ef161bdaf12c-en.poster.webp
  width: 800
  height: 450
  alt: "Three steps show how to use one Microsoft 365 group for access: enable security on the Team group with Update-MgGroup, share the canvas app with that group, then grant the same group SharePoint list permission."
---

## TL;DR

A Microsoft 365 group created through Teams has SecurityEnabled set to False, so it cannot be picked in the Power Apps sharing panel. Enable it with Update-MgGroup (requires group ownership and admin-consented Group.ReadWrite.All), share the app with the group, and grant the group the SharePoint list permission. Membership then drives app and list access; Dataverse roles need an Entra group team.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Enable security on the Team&\#39;s Microsoft 365 group with Update-MgGroup before sharing, add yourself as a member, and use Set-PowerAppRoleAssignment when a solution app needs a group Co-owner.
- Admins/CoE: Plan for admin consent on Group.ReadWrite.All, and audit direct user shares and other group memberships because they persist when someone leaves the Team.
- Security/Compliance: Check effective permissions on the target SharePoint list, grant at the smallest level such as the list itself, and test access outside the app since site-level grants reach everything that inherits.
