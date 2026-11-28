---
layout: page
title: Offers
icon: fas fa-handshake
order: 2.7
permalink: /offers/
toc: true
description: "AdminHelper flow packages for Power Platform admins (free Starter Kit, Standard, Full, Default environment package) and hands-on governance consulting from Marcel Lehmann."
---

This site collects what is worth reading about Power Platform governance. If you would rather have the checks running than read about them, there are two ways to get help from me: ready-made flows, or a person who sets things up with you.

## AdminHelper: an overview of your Power Platform, even when many people build in it

Over time Microsoft 365 collects apps, flows and Copilot Studio agents. It is often unclear who built what, what has lost its owner and what is shared too openly. AdminHelper is a set of ready-made Power Automate flows that check this for you and send the results by e-mail.

- **The result:** an overview instead of a gut feeling. You see apps and flows without an owner and what is shared too openly.
- **The start:** the import takes about 15 minutes. Then you switch the flows on one by one, read-only ones first. Anything that changes something runs as a dry run first and only reports what it would do.
- **The effort:** once the flows are on, the reports arrive by e-mail without further work. You read them and decide. Now and then check that the flows still run; Standard and Full send a daily overview of failed flows.

Start with the free Starter Kit. If you want more: Standard (CHF 49), Full (CHF 99) or, for the Default environment, the Default package (CHF 79). With setup they cost CHF 449, CHF 899 and CHF 479.

### Starter Kit: free

*10 flows, standard connectors only.* You get the list of all environments, apps, flows and Copilot agents by e-mail. The flows change nothing in your platform. F11 saves the DLP snapshot files to your own SharePoint library. The additional setup flow F51 creates the storage folders there. Details are on the [Admin Flows page](/flows/).

After the first run you have:

- a list of all environments, apps, flows and Copilot agents, by e-mail
- the data policies (DLP) that apply, with a snapshot you can compare later
- a mail every morning that lists the environments created the day before
- a warning before storage runs short
- a list of agents that can be reached without sign-in

Good fit if you want to know how things look before you pay anything. The flows change no environments, apps, flows or agents. F11 saves the DLP snapshot files to your own SharePoint library. The additional setup flow F51 creates the storage folders there.

<p><a class="btn btn-primary" href="https://kmupower.com/vorlagen#adminhelper-starter">Get the free Starter Kit on kmupower.com (page in German)</a></p>

### Standard: CHF 49 (CHF 449 with setup)

*35 flows, standard connectors only.* You get reports on sharing, connections and agents, and you clean up inactive apps and old flows once you have checked the report.

After the first run you have:

- everything from the Starter Kit
- reports on sharing, connections and agents with too open access
- a daily overview of which flows have failed
- inactive apps and old, disabled flows: reported first, cleaned up only once you have checked the report
- an emergency stop for the flow that runs out of control

Good fit if you run the platform alone or in a small team and want order without checking by hand every week.

<p><a class="btn btn-primary" href="https://kmupower.com/vorlagen#adminhelper-standard">Buy Standard on kmupower.com (page in German)</a></p>

### Full: CHF 99 (CHF 899 with setup)

*51 flows, 16 of them need a Premium licence.* You keep owners, roles and selected solutions in view, even when people leave the company: orphaned apps and flows get new owners, selected solutions are backed up daily.

After the first run you have:

- everything from Standard
- new owners for orphaned apps and flows, so nothing keeps running without someone responsible
- a check of who holds administrator roles and whether the app roles match your target list; removing stays manual
- a daily backup of the solutions you select, as files in SharePoint
- documentation for all flows, included in the package

Limit: the other 35 flows use standard connectors only, and you can leave the 16 Premium flows switched off. Good fit if you manage several environments or have to reassign owners when people leave.

<p><a class="btn btn-primary" href="https://kmupower.com/vorlagen#adminhelper-voll">Buy Full on kmupower.com (page in German)</a></p>

### Default environment package: CHF 79 (CHF 479 with setup)

*6 flows, standard connectors only.* The Default environment gets ordered: owners receive a mail with a deadline, after the deadline items are locked (reversible), and nothing is deleted without your approval.

After the first run you have:

- a register of all apps, flows and agents in the Default environment, updated daily
- owners who get a mail with a deadline and a "keep" link
- locking after the deadline, first as a dry run, which can be undone
- deletion only with your approval, with the key facts saved in an archive first
- a weekly report every Monday

Limit: this is not a backup. The archive records name, owner and date, not the app itself. The package never deletes agents. Good fit if your people build in the Default environment and you want to bring order into it without banning the Default environment.

<p><a class="btn btn-primary" href="https://kmupower.com/vorlagen#adminhelper-default">Buy Default package on kmupower.com (page in German)</a></p>

### Compared

| | Starter Kit | Standard | Full | Default package |
|---|---|---|---|---|
| Price, install yourself | Free | CHF 49 | CHF 99 | CHF 79 |
| Price, with setup | by effort, CHF 225 per hour | CHF 449 | CHF 899 | CHF 479 |
| Flows | 10 | 35 | 51 | 6 |
| Connectors | standard only | standard only | 16 flows Premium | standard only |
| Overview of apps, flows, agents | yes | yes | yes | Default environment only |
| Reports on sharing and connections | no | yes | yes | no |
| Clean-up (dry run first) | no | yes | yes | yes, deletion only with approval |
| New owners for orphaned objects | no | no | yes | no |

The flow counts do not include the setup flows: F00 and F51 come on top for the Starter Kit, F51 for Standard and Full.

### How you limit the risk

- The Starter Kit costs nothing, so you see what the flows find in your tenant first.
- Flows that change something run as a dry run first and only report what they would do.
- With setup, I import and configure everything remotely with you.
- Errors in the flows are fixed at no extra charge: report them within 30 days of delivery and I fix them within 5 working days after I have the information needed ([full conditions](https://kmupower.com/vorlagen/bedingungen), in German). Import help, licence questions and changes to your processes are billed at CHF 225 per hour.

Your next step: get the free Starter Kit, look at what is in your platform, then decide.

<p><a class="btn btn-primary" href="https://kmupower.com/vorlagen#adminhelper-starter">Get the free Starter Kit (page in German)</a> <a class="btn btn-secondary" href="https://kmupower.com/vorlagen#adminhelper">See all packages (page in German)</a></p>

How delivery works for paid packages: after payment you usually receive an e-mail within 24 hours with the solution (zip) and the guide (PDF) attached. With setup, you choose your appointment right after payment. There is no download link. Microsoft licences are not included. You need an account with the Power Platform administrator role and a mailbox for the reports. New to importing a solution? The [video guide](/import/) shows every step.

## Governance consulting

Sometimes the problem is not a missing flow but a missing decision: which model for the Default environment, who owns what, which connectors are allowed, how Copilot Studio agents get approved. I help small and mid-sized companies work this out and put it in place in their own tenant.

- A review of your current setup: environments, data policies, ownership, agents
- A short written plan with the few changes that matter first
- Hands-on setup of policies, environment strategy or the AdminHelper flows
- Workshops for your admin team, remote

Work is billed by the hour at CHF 225, after a free 30-minute call to define the scope.

<p><a class="btn btn-primary" href="https://outlook.office.com/book/termin@kmupower.com/">Book an intro call</a></p>

## Terms of purchase in English (summary)

The packages are sold through kmupower.com by Marcel Lehmann, sole proprietorship trading as KMUpower, Weidstrasse 1, 8320 Fehraltorf, Switzerland ([info@kmupower.com](mailto:info@kmupower.com)). The shop pages there and the [full conditions](https://kmupower.com/vorlagen/bedingungen) are in German. This summary follows the version of 17 November 2026; the German version you confirm when you order is binding. The most important points:

- **Business customers only:** the packages are sold only to companies and self-employed people for their business activity, not to private persons. You confirm this when you order.
- **Use:** you may install, use and adapt a package in up to three environments (development, test, production) of one Microsoft tenant, for your own business activity. Use in further tenants, by affiliated companies or for third parties requires the purchase of a further package.
- **Passing on and resale:** trading in the packages is reserved for authorised partners. You may pass a package on completely to another company if you delete all your own copies; the repair promise then passes to that company for the remaining period, provided the transfer is reported to KMUpower. Passing it on while keeping your own copies or installations is not allowed.
- **Contractual penalty (clause 12):** if you culpably break the rules on use, you owe three times the list price of the template concerned (for bundles: its individual price on the product page) for each use in an unlicensed tenant and five times that price for each unauthorised third party who receives it, at most ten times the list price in total. Several breaches from the same act count once. The penalty is credited against damages for the same breach; further damages remain reserved.
- **Errors (repair promise):** if you report an error by e-mail within 30 days of delivery, KMUpower fixes it free of charge within 5 working days after receiving the information needed. If the fix has not worked after a second attempt within a further 5 working days, if the error cannot be fixed, if KMUpower refuses to fix it or if a fix cannot reasonably be expected of you, you can cancel the purchase or ask for a price reduction.
- **Statutory warranty:** check the package within 30 days of delivery and report visible errors within that time; report hidden errors within 10 working days of finding them. Warranty claims become time-barred one year after delivery, except in cases of intent, gross negligence or fraudulently concealed defects.
- **Liability:** unlimited for intent, gross negligence and injury to life, body or health. For slight negligence KMUpower is liable only for breaches of essential contractual duties, limited to foreseeable damage typical for the contract and to at most twice the price of the package concerned. Back up your data and environments before installing.
- **Law and courts:** Swiss law applies; the UN Sales Convention (CISG) is excluded. The exclusive place of jurisdiction is Fehraltorf (Canton of Zurich); KMUpower may also sue you at your registered office. Mandatory places of jurisdiction remain reserved.

## Good to know

- All prices are in CHF. KMUpower is a sole proprietorship in Switzerland and not VAT-registered, so prices are final. Customers outside Switzerland receive a reverse-charge note on the invoice.
- The curated articles on this site stay independent: they are summaries with credit to the original authors, and offers never change what is listed in them.
- Questions before you buy: [info@kmupower.com](mailto:info@kmupower.com).
