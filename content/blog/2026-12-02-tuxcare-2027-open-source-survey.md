---
title: "Who actually owns open source security where you work?"
type: blog
author:
  name: "Artem Karasev"
  bio: "Head of Brand & Product Marketing, TuxCare"
  image: /users/akarasev.png
date: "2026-12-02"
description: "AlmaLinux admins, share how your team patches, vets, and retires open source in 12 minutes. Open through Dec 31, with a prize draw."
images:
  - /blog-images/2026/2026-12-02-tuxcare-2027-open-source-survey.png
post:
  title: "TuxCare's 2027 Open Source Landscape Survey is open through December 31. It takes about 12 minutes, and the more AlmaLinux shops show up in the data, the better it reflects how enterprise Linux really gets run."
  image: /blog-images/2026/2026-12-02-tuxcare-2027-open-source-survey.png
---

{{< note >}}

This post comes from TuxCare, one of our platinum sponsors. TuxCare started as a brand of CloudLinux and is now its own company. Its funding has supported AlmaLinux from the beginning, and in the early days you would have seen that sponsorship under the CloudLinux name.

TuxCare is the biggest single sponsor for the AlmaLinux project. Like all our sponsors, it helps them justify sponsoring us when our incredible community shows up for them, too! If you have some time, I'd personally appreciate it if you gave them some time by answering their survey. If you have questions or want to chat, feel free to email me: [benny](mailto:benny@almalinux.org).

{{< /note >}}

At <a href="https://tuxcare.com/" rel="nofollow">TuxCare</a>, the founding platinum sponsor of the AlmaLinux OS project, we run a yearly study of how organizations actually secure the open source they depend on, and the 2027 edition is open now.

It takes about 12 minutes, closes December 31, 2026, and feeds into the 2027 Open Source Landscape Report. It isn't a vote on AlmaLinux features, and only combined results get published.

**<a href="https://survey.survicate.com/a86cf64b3ded1dc5/?_svbep=P3NvdXJjZT1hbG1hbGludXgtYmxvZw==" rel="nofollow">Take the 2027 Open Source Landscape Survey</a>**

## Why share it with the AlmaLinux community?

Because the OS is usually the part of your stack you can check. The AlmaLinux team publishes errata for every security fix with machine-readable data in the OVAL (Open Vulnerability and Assessment Language) and OSV (Open Source Vulnerability) formats, every package is signed with a GPG (GNU Privacy Guard) key and verified by `dnf` by default, and they publish [software bill of materials (SBOM)](/sbom/) information, which lists what the software is made of. The AlmaLinux [security page](/security/) has all of it in one place.

What runs on top of the host is another story. Say a web service on an AlmaLinux 9 server bundles its own copy of a vulnerable Java library. There's no RPM (the package format AlmaLinux uses) involved, so `dnf update` has nothing to offer. Someone has to find that dependency, work out which release fixes it, test the application, and ship it, and that someone may sit on a completely different team. That layer is what we're trying to measure, and AlmaLinux admins see it up close every day.

## What did last year's survey find?

The number that gets quoted most is 61.4%. That's the share of respondents with a reported cybersecurity incident who said a patch was available but hadn't been applied. It describes those respondents, not every incident everywhere, but anyone who has watched a ticket age in a backlog won't argue with it. And 92.6% of that group said their organization already knew about the vulnerability.

Only 22.4% of respondents were very confident their open source components, transitive dependencies included, were up to date and secure. Another 15.9% said they keep running end-of-life components with no updates at all. The full <a href="https://tuxcare.com/downloadables/2026-open-source-landscape-report/" rel="nofollow">2026 Open Source Landscape Report</a> is a free download if you want the rest.

## What does this year's survey ask?

It follows a package through its whole life. Where your packages come from, who checks them before adoption, and whether a malicious or typosquatted one (published under a name that's easy to mistake for a real package) has ever slipped in. It also asks what happens when an AI coding assistant adds a dependency as part of a routine fix, and whether your normal review actually catches it.

Then there's end of life, which this community knows better than most. AlmaLinux exists because CentOS Linux 8 had its end of life pulled in from 2029 to the end of 2021. Distributions at least publish their dates, though. The survey asks how often you've needed a security fix for a library whose maintainers simply went quiet and never announced anything.

The last stretch covers how fast patching happens and what holds it up, how soon you expect a fixed version after a critical CVE (Common Vulnerabilities and Exposures) entry is published, what customers and auditors ask you to prove (SBOMs, provenance, remediation timelines), and which teams own the work compared with whose budget pays for it.

## Who should take it?

Anyone who knows how their organization handles open source. That means sysadmins, site reliability engineers, platform engineers, developers, application security people, and the compliance folks who end up collecting evidence for auditors.

A two-person team running a high-performance computing (HPC) cluster has as much to add as a bank's security group. If supply chain security isn't your area, the survey skips those detailed questions, and if you're not involved with open source at work at all, it ends after the second question.

## Is there anything in it for the community?

For every 100 completed responses, we'll donate $500 to open source community initiatives. That's our commitment to the wider open source world, not a donation earmarked for AlmaLinux.

Finishers can also leave an email address to enter a prize draw for a LEGO Stranger Things set, a Flipper Zero, or a $100 Amazon gift card (or a regional equivalent). Entering is optional, the address is used only to run the draw, and it doesn't go on a marketing list. We run the giveaway, not the AlmaLinux OS Foundation, so eligibility and the January 2027 drawing are covered in our <a href="https://tuxcare.com/blog/2027-open-source-survey/#item-8" rel="nofollow">official giveaway rules</a>.

## How can you help?

Take the survey before December 31, and if someone else on your team owns the application side, send it their way too. The report comes out on tuxcare.com in early 2027, and the more AlmaLinux shops show up in the data, the better it reflects how enterprise Linux really gets run.

**<a href="https://survey.survicate.com/a86cf64b3ded1dc5/?_svbep=P3NvdXJjZT1hbG1hbGludXgtYmxvZw==" rel="nofollow">Take the 2027 Open Source Landscape Survey</a>**
