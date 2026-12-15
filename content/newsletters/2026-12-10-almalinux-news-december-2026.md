---
title: "AlmaLinux News for December '26"
type: newsletters
date: "2026-12-10"
summary: "AlmaLinux OS 10.3 and 9.9 are now available, there's a new version of ELevate, we're looking for more mirrors, and TuxCare is running its annual open source security survey."
image: /newsletter-images/dec-26.png
draft: false
---

Welcome to the final newsletter of 2026! Here's what is new with AlmaLinux as we get ready to welcome 2027.

## Quick notes

- [AlmaLinux OS 10.3 and AlmaLinux OS 9.9](/blog/2026-11-16-almalinux_103_and_99_stable/) are now available!
- We're looking for more mirrors. More information available below!
- There have been a number of new CVEs that our team has patched since the last newsletter. Get the recap below.
- We've released a new version of ELevate! Check out what's new below.
- Our sponsor TuxCare is running their annual survey on the open source security landscape. Learn more in [this blog post](/blog/2026-12-02-tuxcare-2027-open-source-survey/) or below!
- There are also some new videos on our YouTube channel and some January events we're gearing up for, so check that out below as well.

## New mirrors needed!

Our Mirror system is the backbone serving all of our users updates to AlmaLinux. We have a few new hotspots of activity developing and we'd love to have new mirrors set up there! The list of critical places is below. If you're able to host the hardware, it's a very simple process! Follow the [guide on the wiki](https://wiki.almalinux.org/Mirrors.html), and then hop into the ~mirrors channel on [chat.almalinux.org](http://chat.almalinux.org) and say hi!

Our current mirrors:

![World map of current AlmaLinux mirrors](/newsletter-images/dec-26-mirrors.png)

New mirrors needed:

- Austin, Houston, and San Antonio Texas
- Bogota, Colombia
- Mumbai, India
- Madagascar

## New on the AlmaLinux blog

**CVE roundup**

There has been some more CVE patching since our last newsletter, so rather than list them all separately, here's the list of them together with their current statuses:

- Nov 22nd - [Upload2Shell (CVE-2026-125396) - in production](/blog/2026-11-22-upload2shell-cve-2026-125396/)
- Nov 19th - [PHP 2026-11-19 - in production](/blog/2026-11-19-php-security-release/)
- Nov 18th - [NGINX2Root (CVE-2026-123633, CVE-2026-123007, CVE-2026-123634, CVE-2026-113425, CVE-2026-121810) - in production](/blog/2026-11-18-nginx2root/)
- Nov 16th - [NoisyTCP (CVE-2026-99288) - in production](/blog/2026-11-16-noisytcp-cve-2026-99288/)

Thanks to everyone who has helped us with testing, and to the Core and Infra SIG members who help get these out the door.

**Who actually owns open source security where you work?**

TuxCare, our longtime sponsor and partner, is running its annual survey on how teams patch, vet, and retire open source, and we'd love to see AlmaLinux users well represented in the results. It takes about 12 minutes, and every 100 completed responses sends $500 to open source community initiatives.

[Find the link to the survey and learn more in this blog post](/blog/2026-12-02-tuxcare-2027-open-source-survey/).

**All Things Open 2026, Texas Linux Fest 2026, and SC26**

2026 has been full of a lot of in person events, and we're so grateful for everyone who came to find our booth, attended an AlmaLinux session, and said hi to Cinnamon (our new mascot, see the blog post for pictures) on the show floor! We also want to give a big shout out to our community members who helped staff these events. We couldn't do this without you!

[Get a recap of our recent events in this blog post](/blog/2026-12-01-q4-2026-events-recap/).

**ELevate updates: upgrades to x86_64_v2 and from the installation ISO**

A new release of ELevate, the AlmaLinux project for in-place upgrades between major versions of Enterprise Linux distributions, is now available in ELevate Stable. This version brings the upgrade path to AlmaLinux OS 10 x86_64_v2, the ability to upgrade from the installation ISO on air-gapped systems, and a sync with the current upstream leapp-repository version 0.25.0.

[Learn more in this blog post](/blog/2026-11-20-elevate-updates/).

**AlmaLinux OS 10.3 and 9.9 are now available**

November marked the release of AlmaLinux OS 10.3 and 9.9!

What's new in AlmaLinux OS 10.3:

- ModSecurity returns (2.9.14 with OWASP CRS 4.22.0)
- Podman 6.1.1, with container configuration moved to /usr/share/containers
- GCC Toolset 16
- Node.js 26.12.1
- .NET 11 (preview)

What's new in AlmaLinux OS 9.9:

- GCC Toolset 16
- fapolicyd 2.0.1
- authselect group merging is now opt-in
- .NET 11
- Node.js 26

[Download them and get the full release notes in this blog post](/blog/2026-11-16-almalinux_103_and_99_stable/).

## New on the AlmaLinux YouTube channel

{{< youtube id="QP3muBYS4bM" width="50%" title="AlmaLinux Community Spotlight - How Biogipuzkoa Uses AlmaLinux for Biomedical HPC and AI Research" duration="1:14" >}}

This video is another in our series of community spotlights, this time featuring Marcos Arauzo Bravo, Ikerbasque Research Professor at the Biogipuzkoa Health Research Institute and head of its Computational Biology and Systems Biomedicine Research Group. He discusses why his team chose to run AlmaLinux on their HPC infrastructure. Thank you to AlmaLinux OS Foundation Silver Sponsor SIE for recording and editing this video!

{{< youtube id="Sw67M--TWT8" width="50%" title="AlmaLinux Community Spotlight: Del CentOS a AlmaLinux en el CSIC" duration="1:35" >}}

In another new addition to our community spotlight series, Antonio Díaz-Pozuelo, head of IT at the Blas Cabrera Institute of Physical Chemistry (CSIC), explains why his team moved its entire infrastructure to AlmaLinux. Thank you to AlmaLinux OS Foundation Silver Sponsor SIE for recording and editing this video!

{{< youtube id="6Mfz3WBz9KU" width="50%" title="AlmaTips: How to Deploy AlphaFold3 on AlmaLinux 10.2" duration="5:40" >}}

In this new AlmaTips video, learn how to easily deploy AlphaFold 3 on AlmaLinux 10 with Antonio Díaz-Pozuelo, IT Manager at the Blas Cabrera Institute of Physical Chemistry. Our thanks to AlmaLinux OS Foundation Silver Sponsor SIE for sponsoring the creation of this video, DHUMA Audiovisual for producing it, and Antonio Díaz-Pozuelo for the tutorial!

{{< youtube id="IbCEnDLe0a0" width="50%" title="AlmaLinux AltArch SIG - Q&A with Koichiro Iwao, AlmaLinux Developer" duration="3:12" >}}

In this new installment of our SIG Q&A series, benny Vasquez interviews AlmaLinux developer Koichiro Iwao about the AltArch SIG, including what they do, how it impacts the AlmaLinux community, and how new people can get involved.

## AlmaLinux events

We've got big plans for 2027! Here's a look at the upcoming events we're currently planning to attend in the next few months:

- January 20: [AlmaLinux Day: Tokyo](/almalinux-day-tokyo-2027/) - Say hi to the crew, including the [Japan AlmaLinux User Group](https://almalinux.connpass.com/)!
- January 28-29: [CentOS Connect](https://www.centos.org/events/connect/) - Say hi to the crew!
- January 30-31: [FOSDEM](https://fosdem.org/2027/) - Say hi to the crew!

If you have thoughts on other events that we should attend, let us know! Our global community is growing quickly, and we love to connect with them wherever they are.

## Stay connected

Sign up for the [Newsletters mailing list](https://lists.almalinux.org/mailman3/lists/newsletters.lists.almalinux.org/) or [subscribe on LinkedIn](https://www.linkedin.com/newsletters/almalinux-news-7123058222835376128/) to make sure you catch every update.
