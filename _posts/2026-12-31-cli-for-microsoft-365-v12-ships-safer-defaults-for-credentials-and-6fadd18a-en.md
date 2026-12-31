---
title: CLI for Microsoft 365 v12 ships safer defaults for credentials and deletions
description: The 2026 wrap-up of CLI for Microsoft 365 reports 891 commands; v12 stores
  tokens in the OS credential store, sends deletions to the recycle bin by default
  and documents minimal permissions.
date: '2026-12-31T19:31:02Z'
author: governance_editorial
lang: en
toc: false
tags:
- security
- governance
- alm
content_type: curated_summary
curation_id: 6fadd18af8f1b1e50995d19d
image:
  path: "/assets/img/curated/6fadd18af8f1b1e50995d19d.png"
  alt: 'Governance card: Safe defaults beat careful hands. v12 puts tokens in the
    credential store and deletions in the recycle bin.'
permalink: "/en/posts/cli-for-microsoft-365-v12-ships-safer-defaults-for-credentials-and-6fadd18a/"
translation_url: "/de/posts/cli-for-microsoft-365-v12-ships-safer-defaults-for-credentials-and-6fadd18a/"
source_url: https://pnp.github.io/blog/cli-for-microsoft-365/cli-for-microsoft-365-2026-wrapped/
source_site_url: https://pnp.github.io/
source_title: CLI for Microsoft 365 2026 Wrapped
source_name: Microsoft 365 and Power Platform Community Blog
source_language: en
source_language_name: English
source_author: Milan Holemans
source_published_at: '2026-12-31'
source_type: article
faq:
- question: Where does CLI for Microsoft 365 v12 store my access tokens?
  answer: In version 12 the CLI keeps tokens in the credential store of your operating
    system instead of a plain JSON file.
- question: How do I permanently delete a SharePoint item with CLI for Microsoft 365
    v12?
  answer: Deletions go to the recycle bin by default, so pass the new permanent flag
    when an item really should be removed for good.
- question: Can I list the agents in my Microsoft 365 tenant with CLI for Microsoft
    365?
  answer: Yes, new commands list Entra agents, agent blueprints and blueprint principals,
    and a separate command adds an agent to a SharePoint site.
---

## TL;DR

CLI for Microsoft 365 ended 2026 with 891 commands and a v12 major release that hardens defaults: tokens now sit in the operating system credential store, deleted items go to the recycle bin unless --permanent is used, spo file add needs --overwrite, and minimal permissions are documented for many commands. New commands list tenant agents and agent blueprints.

{% include curated-attribution.html %}

## Governance takeaway

- Admins/CoE: Review the ten v12 breaking changes before upgrading, since recycle bin defaults and the overwrite requirement change what existing tenant scripts do.
- Security/Compliance: Note that CLI tokens now live in the operating system credential store, and documented minimal permissions support least-privilege app access.
- Makers: Check spfx doctor and project upgrade coverage for SPFx 1.23 and 1.24 before updating solutions.
