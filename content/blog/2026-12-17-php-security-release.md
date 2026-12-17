---
title: "PHP 2026-12-17 security release: Patched packages available in testing"
type: blog
author:
  name: "Eduard Abdullin"
  bio: "The Release and Automation Engineer."
  image: /users/eduard-abdullin.jpg
date: "2026-12-17"
post:
  title: "PHP's 2026-12-17 security release fixes a batch of vulnerabilities, several of them rated critical, including SQL injection and command injection. Patched PHP packages for the supported PHP streams on AlmaLinux 8, 9, and 10 are available only in the testing repository."
header:
  template: vulnerability
  title: "PHP\nSecurity Update"
  subtitle: "2026-12-17 • Available in Testing"
---

The PHP project published a [critical security release](https://www.php.net/archive/2026.php#2026-12-16-1) today, 2026-12-17, with PHP [8.2.37, 8.3.38, 8.4.29, 8.5.14, and 8.6.1](https://www.php.net/archive/2026.php#2026-12-17-1). It fixes a batch of vulnerabilities, several of them rated **9.2 or 9.3 (Critical)**, including flaws that can lead to SQL injection and command injection. According to PHP's announcement, the issues rated critical require either non-default configuration or uncommon setups. **AlmaLinux 8, 9, and 10 all ship affected PHP versions.**

Patched packages for the supported PHP streams on AlmaLinux 8, 9, and 10 are available only in the **Testing repository**. To install them, run:

```bash
sudo dnf install -y almalinux-release-testing
sudo dnf update 'php*' --enablerepo=almalinux-testing
sudo systemctl restart php-fpm
```

If you use mod_php on AlmaLinux 8, restart Apache with `sudo systemctl restart httpd` instead. If you do not want the testing repo enabled afterwards (and on a production box you almost certainly do not), disable it:

```bash
sudo dnf config-manager --disable almalinux-testing
```

## What is fixed

The table lists each vulnerability and the PHP versions that received a fix for it in AlmaLinux. Each CVE links to PHP's advisory. Severity scores are the CVSS scores from those advisories.

| CVE                                                                                       | Issue                                                                           | CVSS           | PHP versions patched    |
| ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | -------------- | ----------------------- |
| [CVE-2026-151070](https://github.com/php/php-src/security/advisories/GHSA-2pc2-jj6q-5rph) | MySQL string escaping bypass with the gb18030 charset can lead to SQL injection | 9.3 (Critical) | 7.4, 8.0, 8.2, 8.3, 8.4 |
| [CVE-2026-128988](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | Shell escaping bypass with legacy charsets can lead to command injection        | 9.2 (Critical) | 7.4, 8.0, 8.2, 8.3, 8.4 |
| [CVE-2026-150691](https://github.com/php/php-src/security/advisories/GHSA-72xx-jh52-448m) | JIT memory corruption after a process is terminated during a compilation        | 9.2 (Critical) | 8.0, 8.2, 8.3, 8.4      |
| [CVE-2026-150630](https://github.com/php/php-src/security/advisories/GHSA-q3c8-9r63-7m6r) | PHP Apache module memory corruption after an included script is aborted         | 9.2 (Critical) | 7.4, 8.0, 8.2, 8.4      |
| [CVE-2026-151113](https://github.com/php/php-src/security/advisories/GHSA-6mvj-rw88-vq2q) | PHP Apache module use-after-free during internal redirects                      | 9.2 (Critical) | 7.4, 8.0, 8.2, 8.4      |
| [CVE-2026-150185](https://github.com/php/php-src/security/advisories/GHSA-m3cg-vcm6-v2vc) | Stale multibyte state in shell escaping can hang requests on ZTS builds         | 8.7 (High)     | 7.4, 8.0, 8.2, 8.3, 8.4 |
| [CVE-2024-8928](https://github.com/php/php-src/security/advisories/GHSA-626f-5vcj-8h2p)   | Temporary files left behind by aborted requests can fill the disk               | 8.7 (High)     | 7.4, 8.0, 8.2, 8.3, 8.4 |
| [CVE-2026-150739](https://github.com/php/php-src/security/advisories/GHSA-2cjx-4p9f-p5vq) | Unbounded loop in DateTimeZone::getTransitions() can lead to denial of service  | 8.2 (High)     | 8.2, 8.3, 8.4           |
| [CVE-2026-151056](https://github.com/php/php-src/security/advisories/GHSA-2j6r-mvv5-p6pf) | SOAP WSDL schema group references resolved without a depth limit can crash PHP  | 6.9 (Medium)   | 7.4, 8.0, 8.2, 8.3, 8.4 |
| [CVE-2026-151055](https://github.com/php/php-src/security/advisories/GHSA-m3cq-rxj5-32q9) | SOAP WSDL schema attribute that refers to itself can crash PHP                  | 6.9 (Medium)   | 7.4, 8.0, 8.2, 8.3, 8.4 |
| [CVE-2026-151083](https://github.com/php/php-src/security/advisories/GHSA-588p-2r25-9crr) | Mysqlnd over-reads in greeting and column definition packets                    | 6.9 (Medium)   | 7.4, 8.0, 8.2, 8.3, 8.4 |
| [CVE-2026-151112](https://github.com/php/php-src/security/advisories/GHSA-jh9v-8282-q3w8) | PDO Firebird BLOB fetch can return uninitialized memory                         | 6.9 (Medium)   | 8.4                     |
| [CVE-2026-150690](https://github.com/php/php-src/security/advisories/GHSA-846w-7xwm-8x7c) | OPcache shared cache type confusion can crash PHP workers                       | 6.3 (Medium)   | 7.4, 8.0, 8.2, 8.3, 8.4 |
| [CVE-2026-150728](https://github.com/php/php-src/security/advisories/GHSA-8mvj-9vcm-2r68) | Session files handler leaks path existence in strict mode                       | 6.3 (Medium)   | 7.4, 8.0, 8.2, 8.3, 8.4 |
| [CVE-2026-150387](https://github.com/php/php-src/security/advisories/GHSA-q8fm-p8fx-h6r6) | PHP-FPM sample status page XSS via status values inserted as HTML               | 5.3 (Medium)   | 7.4, 8.0, 8.2, 8.3, 8.4 |

Our fixes are backported, so the upstream PHP version number of a package does not change. Check the package version, not `php -v`.

## Patched package versions

Install the version listed for your release and stream, or higher. Confirm with `rpm -q php-common` (or `rpm -q php8.4-common` for PHP 8.4 on AlmaLinux 10).

**AlmaLinux 8**

- `php:7.4` stream: `php-7.4.33-9.module_el8.10.0+4419+9bfcebdd.alma.1`
- `php:8.2` stream: `php-8.2.36-1.module_el8.10.0+4420+aed8d034.alma.1`

**AlmaLinux 9**

- Default (PHP 8.0): `php-8.0.30-8.el9_9.2.alma.1`
- `php:8.2` stream: `php-8.2.36-1.module_el9.9.0+391+eb5f7315.alma.1`
- `php:8.3` stream: `php-8.3.37-1.module_el9.9.0+390+6a85f109.alma.1`
- `php:8.4` stream: `php-8.4.28-1.module_el9.9.0+392+7b86d887.alma.1`

**AlmaLinux 10**

- Default (PHP 8.3): `php-8.3.37-1.el10_3.alma.1`
- PHP 8.4 (`php8.4` packages): `php8.4-8.4.28-1.el10_3.alma.1`

Our packages only update PHP installed from AlmaLinux's own repositories. If you get PHP from somewhere else, such as a web hosting control panel, a hosting provider, or a third-party repository, check with that vendor for their fixes and timeline.

## Testing first

Security is a top priority at AlmaLinux. Several of these flaws are rated critical, and PHP announced the release in advance as a critical one. These packages are available only in the testing repository, and we would like your help verifying them before we release them to production.

The PHP project released fixes for PHP 8.2 and later. AlmaLinux also ships PHP 7.4 on AlmaLinux 8 and PHP 8.0 on AlmaLinux 9, and those needed the fixes backported.

### Retired streams

This update covers the PHP streams that are still supported. `php:7.2`, `php:7.3`, and `php:8.0` on AlmaLinux 8, and `php:8.1` on AlmaLinux 9, have reached the end of their [RHEL Application Streams life cycle](https://access.redhat.com/support/policy/updates/rhel-app-streams-life-cycle) and are **not part of this update**. If you are on one of them, plan to move to a supported stream.

`php:7.2` is still the default stream on AlmaLinux 8, so if you installed PHP there without choosing a stream, that is what you have. The [php2shell post](/blog/2026-10-21-php2shell-cve-2026-109618-cve-2026-109619/#retired-streams) explains how to check your stream and switch.

If you run into anything with the updated packages, please let us know in [AlmaLinux chat](https://chat.almalinux.org) or on [bugs.almalinux.org](https://bugs.almalinux.org).

## Thanks

Thanks to the researchers who found and reported these flaws (credited in PHP's advisories), to the PHP developers who wrote the fixes, and to the PHP security team for coordinating the release.

## Stay informed

Remaining aware of these vulnerabilities and acting quickly can keep your systems and data safe. Follow the AlmaLinux Blog, join the [Mattermost Community Chat](https://chat.almalinux.org/), and subscribe to the [Announce](https://lists.almalinux.org/mailman3/lists/announce.lists.almalinux.org/) and [Security](https://lists.almalinux.org/mailman3/lists/security.lists.almalinux.org/) mailing lists to stay informed.

## Changelog

- **2026-12-17:** Initial post published. Patched PHP packages available only in `almalinux-testing` for the supported PHP streams on AlmaLinux 8, 9, and 10.
