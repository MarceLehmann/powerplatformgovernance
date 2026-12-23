---
title: 'One Connector, Three Environments: Route the Host URL From the Connection'
description: Use the Set host URL policy template with a connection parameter so one
  custom connector serves dev, test and prod, while the connection reference picks
  the right backend per environment.
date: '2026-12-23T07:30:46Z'
author: governance_editorial
lang: en
toc: false
tags:
- alm
- environments
- security
- governance
- power-automate
content_type: curated_summary
curation_id: 7990d794e35239c9397f608e
image:
  path: "/assets/img/curated/7990d794e35239c9397f608e.png"
  alt: 'Governance card: One connector, three environments. The host belongs in the
    connection, not in a copy of the connector.'
permalink: "/en/posts/one-connector-three-environments-route-the-host-url-from-the-7990d794/"
translation_url: "/de/posts/one-connector-three-environments-route-the-host-url-from-the-7990d794/"
source_url: https://www.powerplatformtip.com/article/powerplatformtip/powerplatformtip-203-one-connector-three-environments-host-url-policy/
source_site_url: https://www.powerplatformtip.com/
source_title: "#PowerPlatformTip 203: 'One Connector, Three Environments - Route the
  Host URL From the Connection'"
source_name: PowerPlatformTip
source_language: en
source_language_name: English
source_author: Marcel Lehmann
source_published_at: '2026-12-23'
source_updated_at: '2026-12-23'
source_type: article
faq:
- question: How do I make one custom connector call different backends in dev, test
    and prod?
  answer: Add a hostUrl connection parameter and the Set host URL policy template
    with @connectionParameters('hostUrl'). Each environment's connection then supplies
    its own backend address.
- question: Does the Set host URL policy template work with on-premises data gateway
    URLs?
  answer: No, the Set host URL policy does not support gateway URLs. For on-premises
    APIs behind a data gateway, keep the host on the General tab.
- question: How do I stop users from pointing a dynamic host connector at an unapproved
    API?
  answer: The template does not check the host before sending, so validate the final
    HTTPS host against an approved list per environment and use a separate API key
    per target.
publisher_disclosure: Both publications are edited by Marcel Lehmann.
animation:
  video: /assets/img/animations/7990d794e35239c9397f608e-en.mp4
  poster: /assets/img/animations/7990d794e35239c9397f608e-en.poster.webp
  width: 800
  height: 450
  alt: "Sequence shows adding a hostUrl connection parameter, applying Set host URL with a connection parameter expression, entering the backend in each connection, and binding imports through a connection reference per environment."
---

## TL;DR

A custom connector can call a different backend per environment if a hostUrl connection parameter feeds the Set host URL policy template via @connectionParameters(&\#39;hostUrl&\#39;). Whoever creates the connection enters the backend address. Solution-aware flows bind to a connection reference, so the same solution ships to every stage and only the connection behind it changes. Custom connectors require a premium plan.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Replace connector copies per stage with one connector: add a hostUrl connection parameter in apiProperties.json via paconn or pac connector, then the Set host URL policy with @connectionParameters(&\#39;hostUrl&\#39;). API host changes become a one-place edit.
- Admins/CoE: The pipeline ships the same solution; on import, each connection reference gets the connection carrying that environment&\#39;s host. Remember the policy does not support gateway URLs, so keep on-premises hosts on the General tab.
- Security/Compliance: Nothing in this setup checks the target before the request leaves with the API key. Limit who can create connections, validate the final HTTPS host against an approved list per environment, and use a separate key per target.
