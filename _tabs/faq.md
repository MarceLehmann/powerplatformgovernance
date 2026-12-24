---
layout: page
title: FAQ
icon: fas fa-circle-question
order: 3
permalink: /faq/
description: "Frequently asked questions about Power Platform Governance: what this site is, how we curate, and the basics of Power Platform governance."
# Single source for the visible FAQ below and for the FAQPage JSON-LD (_includes/page-faq-jsonld.html).
# Answers are Markdown, one paragraph each. Use plain site paths for links (baseurl is empty), no Liquid.
faq_sections:
  - title: About this site
    items:
      - question: What is Power Platform Governance?
        answer: >-
          A curated collection of Power Platform governance articles from different blogs, brought into one place. Each entry is a short summary with a clear governance takeaway and a direct link to the original article. See the [About page](/about/) for the full editorial approach.
      - question: Do you republish full articles?
        answer: >-
          No. We write an independent short summary and a governance takeaway, and link directly to the original. We never reproduce or translate a full article.
      - question: How do you choose what to feature?
        answer: >-
          Every candidate goes through an automated relevance check before it is summarized: it has to be substantially about Power Platform governance, security, compliance, DLP, environments, ALM, ownership, CoE, Dataverse, Power Apps, Power Automate or Copilot Studio administration. Articles about the Microsoft 365 services around the Power Platform, such as SharePoint, Intune or Entra ID, also qualify when they are about how these services are governed or secured alongside it. The article needs enough original content to summarize responsibly. Generic AI news or marketing does not pass.
      - question: Is this affiliated with Microsoft?
        answer: >-
          No. This is an independent project edited by [Marcel Lehmann](https://www.linkedin.com/in/marcelehmann/), a Microsoft MVP and founder of [KMUpower](https://kmupower.com/). It is not an official Microsoft publication.
      - question: How do I suggest a blog or article?
        answer: >-
          Use the [submission page](/submit/). A link is enough; your name and LinkedIn profile are optional. Every suggestion is reviewed before publication.
      - question: "Why isn't a specific blog listed yet?"
        answer: >-
          Either it hasn't been suggested yet, or it didn't pass the relevance check for this site's scope. Suggest it through the [submission page](/submit/) and it will be reviewed.
      - question: Who is behind this site?
        answer: >-
          **Marcel Lehmann**, founder of [KMUpower](https://kmupower.com/), a Swiss Power Platform consultancy and training business. He also edits [PowerPlatformTip](https://www.powerplatformtip.com) and [Power Platform Daily](https://powerplatformdaily.com); that connection is disclosed when featuring either of them here.
  - title: Power Platform governance basics
    items:
      - question: What is Power Platform governance, in practice?
        answer: >-
          The set of decisions and controls around who can build what, where, with which data and connectors: environment strategy, Data Loss Prevention (DLP) policies, ALM and ownership of what gets built. It's less about restricting makers and more about making sure the platform stays manageable as adoption grows.
      - question: What is the Power Platform admin center?
        answer: >-
          The Power Platform admin center at admin.powerplatform.microsoft.com is where admins manage environments, environment groups, tenant settings, security, Copilot, monitoring, deployments, licensing and support for Power Apps, Power Automate, Power Pages and Copilot Studio. Power BI has its own admin portal. An admin role in the tenant does not open the data inside an environment; that needs a security role in the environment, as explained in [Dataverse security roles](/knowledge/dataverse-security-roles/).
      - question: Do I need Premium licensing for basic governance?
        answer: >-
          No. Environment strategy and DLP policies are set by admins in the Power Platform admin center and need no Premium licence for your makers. Security roles apply in environments with Dataverse. Premium connectors, Dataverse and Managed Environments (which need licences with Premium use rights) become relevant for specific controls, not for governance as a whole.
      - question: "What's the difference between governance and a Center of Excellence (CoE)?"
        answer: >-
          Governance is the set of rules and controls themselves. A CoE is the team and the tooling (often Microsoft's CoE Starter Kit) that applies those rules in practice: inventories, approvals, nudges and reporting. You can have governance without a formal CoE team, especially in smaller organizations.
      - question: How do we stop shadow IT sprawl in Power Platform?
        answer: >-
          Give makers an official place to build that is faster than the workaround: environment routing sends new makers into their own developer environments instead of the default environment. Protect the default environment with a strict data policy and review the inventory every month to see what was built where. Why shadow IT appears is covered in [Shadow IT isn't a discipline problem, it's a latency problem](/en/posts/gov-shadow-it-root-cause/), how to measure it in [Detect and measure shadow IT](/knowledge/detect-shadow-it/).
      - question: How do I roll back a Power Platform release safely?
        answer: >-
          Plan the rollback before the release. With pipelines in Power Platform you can redeploy an earlier solution version from the run history if the pipeline setting Allow redeployments of older versions is on; Microsoft warns that this overwrites the newer version and the data within it, also removes its updates such as new tables, and can't be undone. Without that setting only higher versions can be imported. Before larger changes, take a manual environment backup: backups restore only to sandbox environments, so a production environment has to switch to sandbox temporarily for a restore. Our summary [Planning a controlled rollback when a new release breaks production](/en/posts/power-platform-planning-a-controlled-rollback-when-a-new-release-4af99a91/) walks through the planning.
      - question: "What's the difference between Power Platform Governance and Power Platform Daily?"
        answer: >-
          Different scope, same curation approach. Governance covers the administrative side: security, compliance, DLP, ALM, environments and Center of Excellence. Our sister site [Power Platform Daily](https://powerplatformdaily.com/) covers product news and how-to guidance for Copilot Studio, Power Apps, Power Automate, Power BI and Fabric. An article only ever appears on one of the two sites.
  - title: Microsoft 365 and AI agent governance
    items:
      - question: How do unmanaged Microsoft 365 collaboration spaces increase audit preparation effort?
        answer: >-
          Collaboration spaces without an accountable owner, recent activity or a regular review force admins to reconstruct by hand who has access and why the space still exists, and every ownerless or abandoned Teams or SharePoint site adds to that evidence list. SharePoint Advanced Management, included with Microsoft 365 Copilot licences or available as an add-on, automates this with site ownership policies, inactive site policies and site attestations that notify owners and record their answers. Inactive sites can move to Microsoft 365 Archive, where they no longer use active SharePoint storage. Our summaries [Reduce Microsoft 365 audit preparation with five governance steps](/en/posts/reduce-microsoft-365-audit-preparation-with-five-governance-steps-4076a8e1/) and [Stop unmanaged Microsoft 365 workspaces driving up storage](/en/posts/stop-unmanaged-microsoft-365-workspaces-driving-up-storage-and-36c77773/) go deeper.
      - question: How do I find out which AI agents exist in my tenant and who owns them?
        answer: >-
          The Microsoft 365 admin center lists the agents of your organization in one place under Agents > All agents > Registry, across platforms and publishers, including a count of agents without owners. Viewing the registry needs the AI Reader or AI Administrator role, not an extra licence. For agents, apps and flows built in Power Platform environments, use the inventory in the Power Platform admin center as described in [Detect and measure shadow IT in Power Platform](/knowledge/detect-shadow-it/), and see our summary [How to inventory AI tools, agents and assistants](/en/posts/how-to-inventory-ai-tools-agents-and-assistants-across-your-ec1e5cfc/).
      - question: Which tools give a cross-tenant view of Microsoft 365 governance?
        answer: >-
          Microsoft's own option for partners who manage many customer tenants is Microsoft 365 Lighthouse: multi-tenant views, recommended configuration baselines and alerts for small and mid-sized customers. It is available at no extra cost to partners in the Cloud Solution Provider program with delegated access, for customer tenants with up to 2,500 licensed users. Third-party platforms add their own cross-tenant policy templates and reports; our summary [Cross-tenant Microsoft 365 governance tools compared](/en/posts/cross-tenant-microsoft-365-governance-tools-compared-avepoint-a2154c2f/) looks at several of them.
---

<div class="page-faq" markdown="1">
{% for section in page.faq_sections %}
## {{ section.title }}
{% for item in section.items %}
### {{ item.question }}

{{ item.answer }}
{% endfor %}
{% endfor %}
</div>

## Still have a question?

Email [info@kmupower.com](mailto:info@kmupower.com) or use the [submission page]({{ '/submit/' | relative_url }}) if it's about a specific article or source.

{% include page-faq-jsonld.html %}
