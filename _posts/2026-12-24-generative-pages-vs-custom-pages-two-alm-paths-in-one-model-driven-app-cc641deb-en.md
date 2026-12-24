---
title: 'Generative Pages vs Custom Pages: Two ALM Paths in One Model-Driven App'
description: Custom pages and generative pages both live in solutions, but they publish,
  travel and get owned differently. What moves between environments, what stays behind,
  and who reviews the code.
date: '2026-12-24T13:31:14Z'
author: governance_editorial
lang: en
toc: false
tags:
- alm
- environments
- power-apps
- dataverse
- security
content_type: curated_summary
curation_id: cc641deb19a175e0ffe80fed
image:
  path: "/assets/img/curated/cc641deb19a175e0ffe80fed.png"
  alt: 'Governance card: The solution moves the code, not the agent chat. Keep your
    prompts in source control.'
permalink: "/en/posts/generative-pages-vs-custom-pages-two-alm-paths-in-one-model-driven-app-cc641deb/"
translation_url: "/de/posts/generative-pages-vs-custom-pages-two-alm-paths-in-one-model-driven-app-cc641deb/"
source_url: https://aidevme.com/generative-pages-vs-custom-pages-model-driven-apps/
source_site_url: https://aidevme.com/
source_title: 'Generative Pages vs Custom Pages: Which Page Type for Your Model-Driven
  App?'
source_name: aidevme.com
source_language: en
source_language_name: English
source_author: Zsolt Zombik
source_published_at: '2026-12-24'
source_updated_at: '2026-12-24'
source_type: article
faq:
- question: What happens to the agent conversation when I move a generative page to
    another environment?
  answer: Only the first prompt and the last published code travel with the solution.
    The full agent chat stays in the source environment, so keep prompts in source
    control.
- question: Does editing a custom page update it automatically inside a model-driven
    app?
  answer: No. You publish the page in Power Apps Studio and then republish each app
    that uses it, or users keep seeing the old version.
- question: Do users get connector consent prompts for custom pages they never open?
  answer: Yes. Consent covers all custom pages in the app, so users are asked for
    every connector even on pages they never open; Microsoft suggests at most 10 connectors.
animation:
  video: /assets/img/animations/cc641deb19a175e0ffe80fed-en.mp4
  poster: /assets/img/animations/cc641deb19a175e0ffe80fed-en.poster.webp
  width: 800
  height: 450
  alt: "Three step sequence for a custom page update path: publish the page in Power Apps Studio, republish each model-driven app that uses it, then users see the updated version instead of the old one."
---

## TL;DR

Custom pages and generative pages follow different ALM paths. A custom page is its own solution component, and every model-driven app using it must be republished after a page publish. A generative page moves with the app as a UX Agent Project row, carrying only the first prompt and last published code, while the agent conversation stays in the source environment.

{% include curated-attribution.html %}

## Governance takeaway

- Makers: Republish every model-driven app that uses a custom page after editing it, keep generative page prompts and code in Git, and run the one-time upgrade on pages built during preview.
- Admins/CoE: Expect UX Agent Project rows in solutions that ship generative pages, and cap custom pages at roughly 25 per app to protect first-launch speed.
- Security/Compliance: Treat generated React code as unreviewed until someone who reads TypeScript has checked it, since Microsoft states it is not guaranteed to be production-ready or compliant.
