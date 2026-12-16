# AlmaLinux.org Design System

Version 1.0 · Last updated 2026-12-02

Adopted by: Promo SIG 2026-09-24

A reference for contributors working on the almalinux.org website: brand colors, components, and the conventions that keep the site consistent. It complements the AlmaLinux Brand Book: the Brand Book defines the brand itself (identity, print, intent), while this document is the implementation reference for the website's code. Where the two overlap, the Brand Book is authoritative (see [§3](#3-logo-and-brand-assets)).

## Table of contents

1. [Principles](#1-principles)
2. [Brand colors](#2-brand-colors)
3. [Logo and brand assets](#3-logo-and-brand-assets)
4. [Tier accent colors](#4-tier-accent-colors)
5. [Button taxonomy](#5-button-taxonomy)
6. [Typography](#6-typography)
7. [Voice and tone](#7-voice-and-tone)
8. [Iconography](#8-iconography)
9. [SCSS organization](#9-scss-organization)
10. [i18n conventions](#10-i18n-conventions)
11. [Component patterns](#11-component-patterns)
12. [Layout & spacing utilities](#12-layout--spacing-utilities)
13. [Image guidelines](#13-image-guidelines)
14. [Accessibility](#14-accessibility)
15. [Forbidden patterns](#15-forbidden-patterns)
16. [Presentations](#16-presentations)
17. [How to add a new design element](#17-how-to-add-a-new-design-element)
18. [Changelog](#18-changelog)

## 1. Principles

User experience is the success metric for everything built for almalinux.org. If visitors hit a moment of uncomfortable or confusing user experience, the work has failed regardless of how clean the underlying code is. Whenever possible, visitors should never be the ones to discover a problem. The deployment safeguards are not bureaucracy or box-ticking, they are how we keep mistakes away from the people who visit the site.

When you weigh a tradeoff (thorough versus fast, refactor versus ship, add a test versus skip it), lean toward whatever protects the visitor's experience. A slower path that ships a clear, accessible page is better than a quick one that leaves visitors to deal with the rough edges.

## 2. Brand colors

The palette below is generated from `assets/scss/variables.scss`, the source of truth for the palette as implemented on the site. The AlmaLinux Brand Book defines the intended brand colors; where the two disagree, the Brand Book wins (see [§3](#3-logo-and-brand-assets)). Edit colors in `variables.scss` (including the `// @usage` comments), then run `npm run generate:design-colors` to refresh this table.

<!-- BEGIN GENERATED: brand-colors -->

### Base colors

| Variable              | Hex       | Usage                                 |
| --------------------- | --------- | ------------------------------------- |
| `$al-body-background` | `#0f4266` | Default page background               |
| `$al-link-color`      | `#c4e1ff` | Inline text links on dark backgrounds |

### Brand colors

| Variable                | Hex       | Usage                                    |
| ----------------------- | --------- | ---------------------------------------- |
| `$al-c-brand-primary`   | `#0069da` | Primary buttons, active links, key CTAs  |
| `$al-c-brand-secondary` | `#86da2f` | Secondary accents and highlights         |
| `$al-c-brand-tertiary`  | `#ffcb12` | Warning buttons and attention highlights |

### Brand palette

| Variable                         | Hex       | Usage                                                                |
| -------------------------------- | --------- | -------------------------------------------------------------------- |
| `$al-c-science-blue`             | `#0069da` | Brand blue, same value as brand-primary                              |
| `$al-c-science-blue-dark`        | `#004bbc` | Darker blue, hover/pressed states                                    |
| `$al-c-science-blue-lighter`     | `#1e87f8` | Lighter blue, subtle accents                                         |
| `$al-c-science-blue-light`       | `#2891ff` | Lightest blue, backgrounds and tints                                 |
| `$al-c-cta-blue`                 | `#24c2ff` | Bright CTA button blue (al-cta-blue); logo light blue, Pantone 298 C |
| `$al-c-cta-blue-dark`            | `#0bbbff` | CTA blue hover/pressed state                                         |
| `$al-c-atlantis`                 | `#86da2f` | Brand green, same value as brand-secondary                           |
| `$al-c-atlantis-dark`            | `#68bc11` | Darker green, hover/pressed states                                   |
| `$al-c-atlantis-lighter`         | `#a4f84d` | Lighter green, subtle accents                                        |
| `$al-c-atlantis-light`           | `#aeff57` | Lightest green, backgrounds and tints                                |
| `$al-c-candlelight`              | `#ffcb12` | Brand yellow, same value as brand-tertiary                           |
| `$al-c-candlelight-dark`         | `#e1ad00` | Darker yellow, hover/pressed states                                  |
| `$al-c-candlelight-lighter`      | `#ffe930` | Lighter yellow, subtle accents                                       |
| `$al-c-candlelight-light`        | `#fff33a` | Lightest yellow, backgrounds and tints                               |
| `$al-c-black-pearl`              | `#082336` | Dark surface, deep-band section backgrounds                          |
| `$al-c-black-pearl-dark`         | `#000518` | Darkest surface, near-black fills and text                           |
| `$al-c-black-pearl-lighter`      | `#264154` | Lighter dark surface, raised cards                                   |
| `$al-c-black-pearl-light`        | `#304b5e` | Lightest dark surface, borders on dark                               |
| `$al-c-soft-peach`               | `#faf5f5` | Light surface, light-band section backgrounds                        |
| `$al-c-soft-peach-dark`          | `#dcd7d7` | Muted light surface, borders on light                                |
| `$al-c-soft-peach-lighter`       | `#ffffff` | White, light cards and fills                                         |
| `$al-c-soft-peach-light`         | `#ffffff` | White, light surfaces                                                |
| `$al-c-sunburnt-cyclops`         | `#ff4649` | Error and danger states                                              |
| `$al-c-sunburnt-cyclops-dark`    | `#e1282b` | Darker red, error hover/pressed                                      |
| `$al-c-sunburnt-cyclops-lighter` | `#ff6467` | Lighter red, error accents                                           |
| `$al-c-sunburnt-cyclops-light`   | `#ff6e71` | Lightest red, error backgrounds                                      |

<!-- END GENERATED: brand-colors -->

### Pantone reference

Print (spot color) equivalents from the AlmaLinux Brand Book. Hex is the source of truth for screen; use these Pantone values for print and merchandise. This table is maintained by hand (the generated table above does not include it). Colors not listed have no Pantone equivalent in the Brand Book.

**Logo colors** (the five core brand colors used in the mark):

| Color                 | Hex       | Pantone    |
| --------------------- | --------- | ---------- |
| Logo blue             | `#0069da` | 2172 C     |
| Logo light blue (CTA) | `#24c2ff` | 298 C      |
| Logo green            | `#86da2f` | 2285 C     |
| Logo yellow           | `#ffcb12` | 116 C      |
| Logo red              | `#ff4649` | Warm Red C |

**Full ramps:**

| Variable                         | Hex       | Pantone    |
| -------------------------------- | --------- | ---------- |
| `$al-c-science-blue-dark`        | `#004bbc` | 2132 C     |
| `$al-c-science-blue`             | `#0069da` | 2172 C     |
| `$al-c-science-blue-lighter`     | `#1e87f8` | 2727 C     |
| `$al-c-science-blue-light`       | `#2891ff` | 2727 C     |
| `$al-c-atlantis-dark`            | `#68bc11` | 369 C      |
| `$al-c-atlantis`                 | `#86da2f` | 2285 C     |
| `$al-c-atlantis-lighter`         | `#a4f84d` | 2283 C     |
| `$al-c-atlantis-light`           | `#aeff57` | 2283 C     |
| `$al-c-candlelight-dark`         | `#e1ad00` | 110 C      |
| `$al-c-candlelight`              | `#ffcb12` | 116 C      |
| `$al-c-candlelight-lighter`      | `#ffe930` | 107 C      |
| `$al-c-candlelight-light`        | `#fff33a` | 101 C      |
| `$al-c-sunburnt-cyclops-dark`    | `#e1282b` | 1795 C     |
| `$al-c-sunburnt-cyclops`         | `#ff4649` | Warm Red C |
| `$al-c-sunburnt-cyclops-lighter` | `#ff6467` | 2345 C     |
| `$al-c-sunburnt-cyclops-light`   | `#ff6e71` | 2345 C     |
| `$al-c-black-pearl-dark`         | `#000518` | Black 6 C  |
| `$al-c-black-pearl`              | `#082336` | 539 C      |
| `$al-c-black-pearl-lighter`      | `#264154` | 7477 C     |
| `$al-c-black-pearl-light`        | `#304b5e` | 4161 C     |

The CTA / light blue (`#24c2ff`, Pantone 298 C) is a Brand Book logo color, stored as the `$al-c-cta-blue` token in `variables.scss` and used by the `al-cta-blue` button class.

## 3. Logo and brand assets

The AlmaLinux brand assets live in `static/branding/`. The **AlmaLinux Brand Book** (`static/branding/brand-book.html`, published at [/branding/brand-book.html](https://almalinux.org/branding/brand-book.html)) is the authority for anything this section does not cover; when the two disagree, the Brand Book wins. These assets are also surfaced publicly on the [/branding](https://almalinux.org/branding/) page for contributors and the community to download.

**Primary logo (wordmark).** The site navbar uses `/images/logo.svg`, the horizontal AlmaLinux logo. The full color logo is `static/branding/Almalinux-logo-color.png`, with a white version for dark backgrounds at `static/branding/Almalinux-logo-white.svg`.

**Icon (the "A" mark).** The standalone mark is `static/branding/AlmaLinux Icon.svg` (and `.png`), with a circular variant `AlmaLinux Icon Circle.svg` and monochrome `icon-bw.svg` / `icon-gray.svg`. The footer uses the small mark at `/images/icon.svg`.

**"Powered by AlmaLinux" badges.** For showing that a project or product runs on AlmaLinux, use the ready-made badges (do not recreate them by hand). Each comes in SVG, PNG, and PDF in `static/branding/`; the paths below are the same files the site serves from `/branding/`, so updating a badge carries to both places.

| Badge                                                                         | Use on                                   |
| ----------------------------------------------------------------------------- | ---------------------------------------- |
| ![Powered by AlmaLinux, white badge](static/branding/Powered-by-AL-White.svg) | Dark backgrounds (`Powered-by-AL-White`) |
| ![Powered by AlmaLinux, dark badge](static/branding/Powered-by-Dark-AL.svg)   | Light backgrounds (`Powered-by-Dark-AL`) |

The white badge is meant for dark backgrounds, so it will look faint or near-invisible against GitHub's light document background. That is expected: view it on a dark surface (or in GitHub dark mode) to see it properly.

**Favicons and app icons.** The full favicon set lives in `static/fav/` (`favicon.ico`, 16/32 PNGs, `apple-touch-icon.png`, the `android-chrome` sizes, `safari-pinned-tab.svg`, and `site.webmanifest`). If the icon ever changes, regenerate the whole set together so every platform stays consistent.

**Usage rules:**

- Prefer the SVG source. Fall back to PNG only where SVG is not supported.
- Use the white logo on dark backgrounds (the default site background) and the color logo on light surfaces. Keep strong contrast (see [§14](#14-accessibility)).
- Keep clear space around the logo of at least the height of the "A" mark. Do not crowd it with text or other graphics.
- Do not recolor, stretch, squash, rotate, add shadows or effects, or place the logo on a busy or low-contrast background.
- Do not typeset the word "AlmaLinux" as a stand-in for the logo, and do not rebuild the logo from the font.

## 4. Tier accent colors

The Foundation has six membership tiers. Each tier has an accent color used for dots, name text, and card borders on the `/foundation` and `/members` pages.

The four paid tiers use one accent across both pages:

| Tier     | Accent    | Reads as      | Set in                                      |
| -------- | --------- | ------------- | ------------------------------------------- |
| Silver   | `#14b8a6` | Teal          | `members.scss` `[data-tier="silver"]` + dot |
| Ruby     | `#ff6e71` | Light red     | `members.scss` `[data-tier="ruby"]` + dot   |
| Gold     | `#e9b94a` | Muted gold    | `members.scss` `[data-tier="gold"]` + dot   |
| Platinum | `#e8eef5` | Silvery white | `members.scss` `.is-platinum` + dot         |

The two free tiers (Individual and Mirror) currently use different accents on each page:

- On `/members` they are spotlight cards: Individual `--accent: #86da2f` (atlantis green), Mirror `--accent: #ffcb12` (candlelight yellow).
- On `/foundation` they are list rows with a colored dot: Individual `#c4e1ff`, Mirror `#86da2f`.

Individual's accent differing between the two pages is a known inconsistency to reconcile after this lands (see the post-launch cleanup list).

Implementation: the paid-tier accents are set through `[data-tier="..."]` attribute selectors (and `.is-platinum`) in `assets/scss/members.scss`; the foundation tier list sets its dot colors inline in `layouts/foundation/single.html`. There is no shared `--tier-accent` custom property today. When you add a tier or show tiers on a new page, reuse the paid-tier hexes above so a tier stays recognizable across the site.

Platinum is the exception to the pattern: its dot and card use the `.is-platinum` class, while the `/members` comparison matrix uses `[data-tier="platinum"]`. Unifying these onto one selector is on the post-launch cleanup list.

Accessibility: the Ruby accent started as a darker red that failed contrast against the dark card background and was corrected to `#ff6e71`. That is why every tier accent needs a contrast check against the surface it sits on (see [§14](#14-accessibility)).

## 5. Button taxonomy

A call-to-action button combines Bootstrap's base `btn` class with a custom `al-cta-*` color class defined in `assets/scss/_bundle-extras.scss`, for example `class="btn btn-lg al-cta-blue"`. The `al-cta-*` classes set color only; spacing is the template's job via Bootstrap utilities (`gap`, `me-*`, `px-*`).

**CTA color classes** (`_bundle-extras.scss`):

- `al-cta-blue` is the default primary CTA: bright blue `#24c2ff` (hover `#0bbbff`) with dark text. It covers most CTAs on the site.
- `al-cta-blue-deep` is a deeper blue (`$al-c-science-blue-light`) for the rare case where `al-cta-blue` lacks contrast on a lighter background.
- `al-cta-green` is the one approved green CTA (`$al-c-atlantis`), reserved for event registration, certification sign-ups, and certification actions ("Register", "Get Certified", "Run the certification suite"). It is not a general-purpose CTA; use `al-cta-blue` everywhere else.
- `al-cta-yellow` is a yellow CTA (`$al-c-candlelight`) for attention and highlight cases; it supports an inline icon image.

**Sizing and layout modifiers:**

- `btn-sm` / `btn-lg` are Bootstrap's standard size modifiers.
- `al-btn-min` (`_bundle-extras.scss`) sets `min-width: 136px` so adjacent buttons line up to a common width.
- `btn-row` / `btn-box` are not part of this system: they are page-local layout helpers defined inside the `<style>` blocks of the certification list templates, not global button classes.

**Bootstrap buttons:** `btn-primary` (and occasionally `btn-warning`) also appear, mostly on application and membership-apply actions. For brand consistency on marketing CTAs, prefer `al-cta-blue` over `btn-primary`.

**Rule:** never use Bootstrap's `btn-success`. For a green button, use `al-cta-green` within its approved purpose. Green is not a brand action color outside that context.

Real CTA from `layouts/index.html` (the homepage hero, live at <https://almalinux.org/>):

```html
<a href="..." class="btn btn-lg px-4 me-md-2 text-nowrap al-cta-blue">...</a>
```

## 6. Typography

Font stacks are defined in `assets/scss/variables.scss`:

- `$al-font-family` is a system-UI stack used for body text.
- `$al-font-family-accent` is a Montserrat-led stack used for headings and display type. `main.scss` applies it to every heading level, `h1` to `h6`.
- `$al-font-family-mono` is the monospace stack for code. It starts with the system monospace font (`ui-monospace`, `SFMono-Regular`, Menlo, Consolas), because browsers on macOS can't load `'SF Mono'` by name and would fall back to Courier New.

Base size: `$al-font-base-size` is `16px`. Text colors: `$al-font-color` (`#fefefe`) for text on the dark site background, and `$al-font-color-light` (`#000518`) for text on light surfaces.

**Naming rules:**

- "AlmaLinux" keeps its capital A and capital L in prose. Never write "Almalinux" or "almalinux"; lowercase is correct only in URLs, file paths, and package names.

**Casing convention:** headings use sentence case, as do bullet and list items. Proper nouns keep their capitals; existing Title Case headings can stay until the page is next revised.

## 7. Voice and tone

The website speaks for a community project run by volunteers, not a corporation. The copy should sound like a helpful person who is glad you are here.

- **Warm and human.** Welcome newcomers without talking down to them. Write the way you would explain something to a colleague you like.
- **Plain over polished.** Say the thing directly. Prefer short, clear sentences and everyday words over jargon or buzzwords. If a term needs explaining, explain it briefly.
- **Confident, not hype.** State what is true and useful. Skip breathless superlatives ("revolutionary", "world-class") and fear-based messaging. The work speaks for itself.
- **Inclusive and neutral.** Address the reader as "you". When a person's pronouns are not known, use they/them; do not guess from a name.
- **Consistent and specific.** Name things the same way every time and prefer concrete detail over vague claims.

Mechanics that carry the voice (see also [§6](#6-typography)):

- "AlmaLinux" is one word, capital A and L, in all visible copy.
- No long dashes (em-dashes or en-dashes). Use a colon, a period, or parentheses instead.
- "AlmaLinux Day" always takes a colon: "AlmaLinux Day: Tokyo", "AlmaLinux Day: LA".
- Headings use sentence case, as do body lists. Proper nouns keep their capitals.

## 8. Iconography

The site uses [Bootstrap Icons](https://icons.getbootstrap.com/), applied as `<i class="bi bi-name"></i>` (for example `bi-github`, `bi-calendar`, `bi-download`). The icon font is defined in `assets/scss/bootstrap-icons.scss`.

Icons add interest and scannability, but a page crowded with them reads as noise. Use them with restraint:

- **Support meaning, do not decorate.** An icon works best as a small label beside text (a calendar beside a date, a download arrow beside a download link) or in compact UI like nav items and cards. If a word is clearer on its own, use the word.
- **Reuse before adding.** Before introducing a new icon, check what the site already uses (`grep -rho 'bi-[a-z-]*' layouts/`) and reuse the established one so the same idea reads the same way everywhere. Icons already in common use include `bi-github`, `bi-calendar` / `bi-calendar-event`, `bi-download`, `bi-check-circle-fill`, `bi-people-fill`, and `bi-code-square`.
- **Inherit color.** Let an icon take the color of the surrounding text. Do not introduce a new accent color just for an icon.
- **Keep it accessible** (see [§14](#14-accessibility)). An icon that carries meaning on its own needs an accessible label (adjacent visible text or an `aria-label`). A purely decorative icon should be hidden from assistive technology with `aria-hidden="true"`.

## 9. SCSS organization

`assets/scss/main.scss` is the bundle entry point. It imports, in order: `variables`, `functions`, `bootstrap`, then one stylesheet per page or section, and finally `bundle-extras`. `main.scss` also holds the site-wide base styles: body, primary navbar, MOTD bar, footer, and shared utilities.

Files in `assets/scss/`:

- `variables.scss` is the design-token file (colors, fonts, sizing) and the source of truth for the §2 color palette.
- `functions.scss` holds SCSS helpers (for example `al-shadow`).
- `bootstrap.scss` / `bootstrap-icons.scss` are vendor imports.
- `_bundle-extras.scss` holds shared, site-wide custom styles, including the `al-cta-*` buttons and assorted utilities (imported as `./bundle-extras`).
- Page and section stylesheets: one file per page or major section, named after it (for example `home.scss`, `blog.scss`, `members.scss`, `alesco.scss`). To style a new page, add a file here and `@import` it in `main.scss` before `bundle-extras`. Some are partials prefixed with `_` and imported without the underscore (for example `_foundation.scss`, imported as `./foundation`).
- `partials/common/` holds `header.scss` and `footer.scss`.

The compiled `.css` and `.css.map` files in this directory are build artifacts; edit the `.scss` source only.

**Where to add styles:** page-only styles go in that page's file; styles reused across pages go in `_bundle-extras.scss`; a new design token goes in `variables.scss`.

**Class naming:** page-scoped classes are prefixed by page (`al-foundation-*`, `al-members-*`). Shared component classes use a plain `al-*` prefix (for example `al-cta-blue`, `al-sponsor-tier-block`).

**Color workflow:** after editing color variables in `variables.scss`, run `npm run generate:design-colors` to refresh §2. The husky pre-commit hook runs the generator's `--check` whenever `variables.scss` is staged and fails the commit if you forget.

## 10. i18n conventions

- All user-facing copy in templates must be wrapped in `{{ i18n "key" }}`.
- `i18n/en.json` is generated. Never hand-edit it.
- Workflow for copy and template changes: add the `{{ i18n }}` tags, then run `python3 find_missing_i18n_strings.py`. That script (and only that script) updates `en.json`: it adds missing keys and removes unused ones. Stage the result and commit.
- Do **not** run `setup-pages-for-supported-languages.py` for ordinary copy or template edits. It scaffolds per-language pages and is only for adding or changing the set of supported languages.
- Non-English translation happens in [Weblate](https://hosted.weblate.org/engage/almalinux/), not in-repo. Do not edit the non-English locale files. See the README's [Localization and Translation](README.md#localization-and-translation) section and the [translation guide](https://wiki.almalinux.org/Help-translating-site.html).
- Known limitation: event-page markdown body content is not currently translatable.

## 11. Component patterns

Reusable layout patterns across the site. This is a representative catalog, not an exhaustive list; the SCSS in `assets/scss/` is the source of truth for the exact rules. The foundation and members patterns below have live references at <https://almalinux.org/foundation/> and <https://almalinux.org/members/>.

**Spotlight card 2-up** (`al-members-spotlight` / `al-members-spotlight-card`, members free-tier section). Two accent cards side by side, each with an eyebrow, heading, lead, image, an `al-members-stats` strip, and a CTA. The accent comes from a `--accent` custom property set by the `.indiv` / `.mirror` modifier:

```html
<div class="al-members-spotlight">
  <div class="al-members-spotlight-card indiv">
    <div class="eyebrow">...</div>
    <h3>Individual Member</h3>
    <div class="al-members-stats">...</div>
    <div class="ctas"><a class="btn btn-primary">Apply as Individual</a></div>
  </div>
  <div class="al-members-spotlight-card mirror">...</div>
</div>
```

**Comparison matrix** (`al-members-matrix`, members paid-tier section). A CSS grid (`grid-template-columns: 1.4fr repeat(4, 1fr)`) of `head` cells per `[data-tier]`, `group-row` band headers spanning all columns, `cell center` values per tier, and a `footer-row` of CTAs. It collapses to a single column under 992px, labeling each value with its tier via `content: attr(data-tier)`.

**Foundation tier list** (`al-foundation-membership-tiers`, foundation page). A two-column list where each row is a colored `.dot`, a `.name`, and a `.price`:

```html
<ul class="al-foundation-membership-tiers">
  <li>
    <span class="dot" style="background: #14b8a6;"></span>
    <span class="name">Silver</span>
    <span class="price">$2,500/yr</span>
  </li>
</ul>
```

**Sponsor logo wall** (`layouts/partials/common/foundation-members.html`). A shared partial used by both the foundation and members pages. Each tier is an `al-sponsor-tier-block` with an `al-sponsor-tier-label` and an `al-sponsor-tier-logos is-{platinum,gold,ruby,...}` row of lazy-loaded logo links. Check this partial before adding sponsor markup to any page.

**Platinum strip** (`al-members-platinum-strip`, members page). A horizontal highlight band for the premium sponsor tier.

**Long-scroll deep-band layout.** The foundation and members pages are long single-scroll pages built from alternating deep-band sections (dark backgrounds with `al-py-lg` vertical rhythm). Reuse this banding rather than inventing new section spacing.

The following patterns are used site-wide:

**Table of contents and back-to-top** (`al-page-toc`, `al-back-to-top`, `main.scss`). A sticky sidebar table of contents for long-form pages, with small inline back-to-top links beside headings. The `al-page-toc-flat` variant hides nested entries.

**Table card** (`al-table-card`, `main.scss`). A compact reference table that floats beside article body text. The `al-table-card--block` variant never floats, for narrow columns.

**Site header** (`al-site-header`, `main.scss`; partial `layouts/partials/common/nav.html`). Three stacked parts, with the structure agreed in issue #1176. `al-topbar` is a thin row with the `al-topbar-guide` link at the far left (the Focus Guide, in CTA blue, on its own centered line on phones) and quick links on the right (Wiki, Blog, Contribute, Chat, Shop, a Donate dropdown, and the language switcher, which shows a globe only on phones). `al-primary-navbar` is the main bar: the logo, four menus (Why AlmaLinux, Use cases, Community, Foundation), and `al-nav-actions` holding the outlined `al-nav-support` pill and the Download button (`al-cta-blue`), with a 4px stripe in the logo colors along its bottom edge. Each menu (`al-nav-menu`) opens an `al-nav-panel` of three `al-nav-group` columns (four with the `al-nav-columns--four` modifier, which Community uses for its Events list of AlmaLinux Day pages; inside it, `al-nav-subheading` labels an `al-nav-events-upcoming` list with green icons and bold text and an `al-nav-events-past` list of smaller, muted text links with no icons), each with a sentence-case `al-nav-heading` and a list of icon-plus-label `dropdown-item` links. From xl up the panel spans the full width; below xl the menus become an expandable list, Get support moves to the top of the open menu, and Download stays beside the toggler. From xl up the whole header is sticky; below xl only the main bar is, so the top bar and announcements scroll away on phones. The `--al-header-offset` custom property holds the sticky height, and `scroll-padding-top` and the sticky table of contents use it, so update it if the header's height changes. Only link to pages that exist: a new page gets its menu link in the pull request that ships it. Every label is a literal one-line `{{ i18n }}` call (see [§10](#10-i18n-conventions)), which is why the menu isn't generated from data.

**Site footer** (`al-primary-footer`, `main.scss`; partial `layouts/partials/common/footer.html`). Five `al-footer-group` link columns inside a `<nav>`, grouped like the site header so people find things in the same place in both: AlmaLinux OS, Community, Build and test, Foundation, and Legal and governance. Footer-only links (Status page, Repository, GitHub, security.txt, IRC, and the legal pages) live here. Columns collapse from five to three to two as the screen narrows. Below them, `al-footer-bottom` holds the Foundation address (`al-footer-org`) and the social links (`al-footer-social`), each with an icon and its name, followed by the tax note. Headings are `h2.al-footer-heading` in sentence case. When you add a link to the header, check whether it belongs in the matching footer column too.

**MOTD announcement bar** (`#al-motd`, `main.scss`). A site-wide notice bar at the bottom of the site header for announcements. The link variants `al-motd-event` (green) and `al-motd-election` (ruby) tint the message for context.

**"Trusted by" marquee** (`al-trusted-by-marquee`, `home.scss`; partial `layouts/partials/common/trusted-by.html`). A continuously scrolling logo strip on the homepage. It pauses on hover and disables its animation under `prefers-reduced-motion` (see [§14](#14-accessibility)).

**Persona cards** (`al-persona-card`, `_bundle-extras.scss`; partial `layouts/partials/get-almalinux/persona-cards.html`). A row of quick-link cards on the get-almalinux page that route visitors by audience (users, developers, sysadmins).

**Event schedule** (`al-schedule` / `al-sched-*`, `event-schedule.scss`; shortcode `layouts/shortcodes/event-schedule.html`). A two-column morning/afternoon schedule rendered from a Sessionize JSON export, with collapsible session descriptions. Used on event pages.

**Event body blocks** (`al-event-*`, `event-day.scss`). Content blocks for the markdown body of event pages. Sections are separated by color, not boxes: `al-event-band` is a full-width Black Pearl band (it paints past the layout's `.container` with a spread box-shadow trimmed by `clip-path`, so text stays aligned and nothing scrolls sideways), and plain sections sit on the page background between bands. Alternate them, and never put two bands back to back. `al-event-card` is a plain column with no background or border, `al-event-eyebrow` is a date, time, or place shown above a heading (only for that kind of information), `al-event-steps` is a numbered step list with green numbers, and `al-event-headshot` (a circular portrait, with an `al-event-headshot--sm` modifier for headshots sharing a row with other columns). Use these instead of inline styles in event page content. The same file also styles the "Can't make it?" band (`al-event-stop`), whose heading is an `<h2>` so the page keeps a single `<h1>` (see [§14](#14-accessibility)), and the sponsor sections (`al-event-sponsors`, on the event sponsor and media sponsor partials), which sit on `$al-c-black-pearl-lighter` so they never blend into the last section of the page body. Keep that surface dark: the sponsor logos are white versions made for dark backgrounds.

**Focus Guide landing page** (`al-focus-*`, `focus.scss`; content `content/focus.md`). Builds on the event body blocks and adds four pieces, all scoped under `.al-focus-page`. `al-focus-hero` is an `al-event-band` that sits flush under the navbar and carries the page's `<h1>`, with an `al-focus-kicker` line above it and an `al-focus-lead` paragraph below. `al-focus-articles` is a two-column grid of `al-focus-article` cards (Black Pearl, rounded, a small centered image on top, and an `al-focus-related` block pinned to the bottom edge so cards in a row line up). `al-focus-related` is a ruled-off "Related links" list (`al-focus-related-label` plus a `<ul>` of arrow-icon links) that keeps links to pages an article mentions visibly separate from the article itself, with an `al-focus-article--wide` modifier for a full-row card with its image beside the text. `al-focus-page-badge` is a small pill for a page number or topic, used where `al-event-eyebrow` would be wrong because the label isn't a date or place. `al-focus-stats` holds `al-focus-stat` links whose large numbers take a logo color through the `--blue`, `--green`, and `--yellow` modifiers; keep a comment beside the strip saying where each number came from and when it was checked. `al-focus-card-media` gives a card's image a fixed 3:2 area so side-by-side cards line up when their images differ in shape (photos fill it; the `--contain` modifier fits diagrams without cropping). `al-focus-note` is a signed letter with an `al-event-headshot` beside it, stacked on phones.

**Blog posts and blog index** (`blog.scss`; templates `layouts/blog/single.html` and `layouts/blog/list.html`). Both pages sit on the default page background in a 960px column, so text, header images, code blocks, and tables share the same edges. Body text uses `$al-font-base-size` with a 1.5 line height. Headings use Bootstrap's sizes and the accent font at weight 500, as on the Media and Entertainment page: the post title and the index titles at the `h2` size, `##` sections at the `h3` size, and `###` subsections at the `h4` size. Code blocks and table header rows share `$al-c-black-pearl`, and inline code is a dark chip with white text. Muted text (author role, date) is white at 70% opacity. Because Chroma sets the code block background inline, and the templates cap header images at 850px inline, `blog.scss` overrides both with `!important`. The newsletter index and newsletter issues (`layouts/newsletters/`) reuse the `.al-page-blog-post` and `al-wysiwyg` classes, so they pick up these styles too. Newsletter issues also carry `al-page-newsletter`, which centers an image that sits in its own paragraph.

**At a glance fact box** (`fact-box.scss`). A Black Pearl-tinted box with a yellow-ruled title, a two-column list of facts (one column on phones), and an optional verify line at the bottom. It's shared by the FIPS, Common Criteria, and SBOM pages: each page keeps its own class names (`al-fips-*`, `al-ccc-*`, `al-sbom-*` for `infobox`, `infobox-title`, `infobox-verify`, `facts`, and `fact`) and includes the `al-fact-box`, `al-fact-box-title`, `al-fact-box-verify`, `al-fact-box-facts`, and `al-fact-box-fact` mixins. Use the mixins for any new fact box instead of copying the rules.

**SBOM page** (`al-page-sbom`, `sbom.scss`; template `layouts/sbom/single.html`, content stub `content/security/sbom.md` at `/security/sbom/`, with an alias from `/sbom/`). Follows the FIPS page pattern: `al-foundation-band-deep` bands alternating with plain `al-py-lg` sections, `al-foundation-section-title` headings, and the shared fact box. Its thank-you section reuses the sponsor logo row (`al-sponsor-tier-logos is-platinum`) for the organizations it credits. The hero has the same 734×459 illustration column as the FIPS and CC pages (`al-sbom-hero-img`, `static/images/security/sbom.png`). Its editable source is `sbom-source.svg` beside it; the image has no words except the format names, so it doesn't need translating. Export it at 734px wide with Inkscape and run it through `pngquant`. It doesn't use any blog classes.

**Release highlights box** (`al-release-highlights`, `blog.scss`; shortcode `layouts/shortcodes/release-highlights.html`). A spec-sheet card for GA release posts only: a green eyebrow, the version and codename, a label/value grid (Released, Kernel, Compatible, Arches), then "What's new" below a rule and a link to the wiki release notes. It sits on `$al-c-black-pearl` with a `$al-c-black-pearl-light` border. From 768px up it floats right at 340px wide, like `al-table-card` (left in right-to-left languages), and the post's text wraps beside it. Below 768px it sits full width above the text. Headings after it wrap beside it rather than clearing, so it never leaves an empty gap. The exception is an `h2` that opens another box's section (as in combined posts), which clears the previous box. Code blocks and tables drop below it rather than shrinking. Single-version posts put it at the very top of the body, before the intro; combined posts put one right under each version heading. The wiki's release notes pages use a matching `ReleaseHighlights` component with the same fields. Parameters are documented in `contributing-blog-posts.md`.

**Blog note** (`al-blog-note`, `blog.scss`; shortcode `layouts/shortcodes/note.html`). A full-width box for a note that needs to stand out from the post, such as a note from the AlmaLinux OS Foundation on a sponsor's post. It has a green upright eyebrow label and italic body text (set by the design, so writers add no marks), on the same surface as the Release highlights box. Unlike that box, it never floats. The label comes from the `title` parameter, or reads "Note" without one. Usage is documented in `contributing-blog-posts.md`.

**Video card** (`al-video`, `video.scss`; shortcode `layouts/shortcodes/youtube.html`). Every YouTube embed in a blog post or newsletter renders as a centered card on `$al-c-black-pearl` with a `$al-c-black-pearl-light` border, the same surface as the Release highlights box. The video keeps a 16:9 shape inside it, and the caption below has a green `al-video-eyebrow` ("Video" with a play icon), the title, and the length in `al-video-duration`. The length shows as "(8:43)" but is hidden from screen readers (`aria-hidden`), which hear a `visually-hidden` spelled-out version instead, such as "8 minutes 43 seconds". The card's width comes from the shortcode's `width` parameter as an inline width, because it differs per embed, and below 992px the card fills at least 90% of the column. Parameters are documented in `contributing-blog-posts.md`.

**ALESCo RFC cards** (`al-rfc-*`, `alesco.scss`). The proposal-lifecycle UI on the `/alesco` page: status-label pills, a lifecycle stepper, and proposal cards rendered client-side from the GitHub API.

## 12. Layout & spacing utilities

Two custom vertical-spacing utilities exist today, both in `main.scss`:

- `al-py-lg` applies `3rem` top and bottom padding, used on deep-band sections.
- `al-py-md` applies `2.5rem` top and bottom padding.

For everything else, use Bootstrap's spacing utilities (`m-*`, `p-*`, `gap-*`, `me-*`) and the grid (`.container`, `.row`, responsive `col-*` classes, and Bootstrap breakpoints) rather than writing custom media queries. The `.container` max-width widens to `1320px` at the `1400px` breakpoint (`_bundle-extras.scss`). A few page-local helpers exist (for example `gap-30`); prefer the Bootstrap utilities for new work.

## 13. Image guidelines

- **Format preference:** SVG > PNG > JPG. Use SVG for logos and icons, PNG for screenshots or images that need transparency, and JPG for photographs.
- **Optimizing PNGs:** compress PNGs (hero, OG, screenshots) with `pngquant` before committing (`brew install pngquant`): `pngquant --quality=70-95 --force --strip --output /tmp/opt.png <input.png>`, check the result for gradient banding, then replace the original. It typically cuts size 80-90% with no visible loss. Keep hero and OG images as PNG (best social-platform compatibility), not WebP.
- **Blog header images:** 1280×720 (16:9), following `static/blog-images/blog_images_template.svg`. Keep each file at or under 500 KB (optimize before committing, and prefer JPG for photo-heavy headers). The exported file goes in `static/blog-images/` and serves from `/blog-images/`. See [contributing-blog-posts.md](contributing-blog-posts.md) for the full workflow.
- **Board headshots:** 130px.
- **File locations:** `/static/board/` (board photos), `/static/brands/` (sponsor and partner logos), `/static/branding/` (official AlmaLinux logo and brand assets, see [§3](#3-logo-and-brand-assets)), `/static/membership-images/` (membership imagery), `/static/blog-images/` (blog header and in-post images).
- Use `loading="lazy"` on below-the-fold images (the sponsor logos already do).
- Every meaningful image needs descriptive `alt` text (see §14). Use an empty `alt=""` only for purely decorative images.

## 14. Accessibility

- **Color contrast must meet WCAG AA:** 4.5:1 for normal text, 3:1 for large text and UI components. Check any text-on-color and every tier accent against the surface behind it.
- **Example:** the Ruby tier accent was flagged for failing contrast and corrected to `#ff6e71`. This is why tier accents are always contrast-checked (see [§4](#4-tier-accent-colors)).
- Every image needs descriptive `alt` text; reserve empty `alt=""` for purely decorative images.
- Maintain a logical heading hierarchy: one `<h1>` per page, no skipped levels.
- Give each major page section a stable `id` so it can be linked to directly, both for deep links and for in-page navigation. Use short, lowercase, hyphenated anchors (for example `id="colors"`). Surface a small, always-visible anchor indicator beside the heading (a subtle `#` link, using the shared `.al-anchor` class in `_bundle-extras.scss`) so readers can see and copy the link.
- Blog post bodies start at `H2`. The post title is the page's only `<h1>` (rendered by `layouts/blog/single.html`), so never add a second `<h1>` in the post body. See [contributing-blog-posts.md](contributing-blog-posts.md).
- Keep keyboard focus visible: never remove the focus outline from a button or link. Buttons get a 2px CTA blue outline on `:focus-visible` (`main.scss`). CTA blue is only 2.05:1 on white, so a button on a light surface needs a darker outline.
- Let visitors zoom: never add `user-scalable=no` or `maximum-scale` to the viewport tag in `layouts/partials/common/head.html`.
- Respect `prefers-reduced-motion`: any animation (for example the homepage "Trusted by" marquee) must pause or disable itself for visitors who ask for reduced motion.

## 15. Forbidden patterns

- Never use Bootstrap's `btn-success`. For a green CTA, use `al-cta-green` within its approved purpose (see [§5](#5-button-taxonomy)).
- Never hand-edit `i18n/en.json` (see [§10](#10-i18n-conventions)).
- Never lowercase "AlmaLinux" in prose (see [§6](#6-typography)).
- Avoid raw hex colors in page or component SCSS when a `$al-c-*` variable exists for that color (see [§2](#2-brand-colors)). Some legacy raw hex remains and is being migrated; do not add more.
- Don't decorate content blocks with colored accent stripes (a border on one edge of a card) or uppercase kicker labels above headings. Separate sections with full-width bands instead (see `al-event-band` in [§11](#11-component-patterns)).
- Always check `layouts/partials/common/` for an existing shared partial before adding markup to a page. Do not duplicate (for example the sponsor logo wall in `foundation-members.html`).

## 16. Presentations

This section is guidance for building AlmaLinux talk decks: think defaults and a shared vocabulary, not a rulebook. The aim is decks that feel recognizably AlmaLinux while leaving room for the speaker's own style. A few things stay fixed (the brand colors, the two fonts, the logo rules, accessibility, and the voice); everything else below is a strong starting point you can adapt to the talk.

> **Note:** Representing the AlmaLinux OS Foundation anywhere requires official approval. You may always present yourself as a member of the community, but make it clear that you are not representing the Foundation unless you have explicit permission to do so.

Slides are their own medium, so this reconciles our brand system with what most common presentation builders need. Decks are usually **1920x1080 (16:9)**, one idea per slide. A reusable deck template (PPTX or Google Slides) is maintained separately, outside this repository. Ask in the Promo SIG channel on chat.almalinux.org for the most current one.

**Fonts (fixed).** Use Montserrat for headings and display (weights 600 to 800, tight tracking near `-0.02em`) and Arial for body. Both render natively in Google Slides and PowerPoint, so exported decks stay faithful. Use monospace only inside code blocks, and keep to these two families. (The website uses the system-UI body stack in [§6](#6-typography); Arial is the deliberate choice for slide portability.)

**Color (palette fixed, use flexible).** Use the exact palette from [§2](#2-brand-colors). Lean dark: most slides sit on Black Pearl `#082336`, page background `#0f4266`, or the darkest `#000518`, and rotating between them gives a deck rhythm. Yellow `#ffcb12` reads as the signature highlight, and keeping it to about one moment per slide keeps it special. The other brand colors work well as accents, such as card top-borders, eyebrow labels, and timeline bars. A few things stay firm: green is a reserved action color rather than a general fill, text on yellow or green is the dark ink `#000518` (never white), and every pairing must meet WCAG AA (see [§14](#14-accessibility)).

**Section dividers** are the natural home for a full brand-color background. Cycle the palette across sections so consecutive dividers differ, which keeps the chapters distinct. On bright dividers (yellow, green, CTA blue), flip the text and logo to navy for contrast. Keep the divider itself simple, with a small "Section 0N" label, the icon, a big centered title, a one-line description, and a faint oversized mark bleeding off a corner.

**Most content slides share a dependable skeleton** that you can adapt as the slide needs. A quiet header sits at the top, with a small colored dot plus the event and city on the left and the white AlmaLinux logo on the right. The reading order then runs eyebrow to headline to content, and a footer closes the slide with a short section label on the left and an `NN / NN` slide number on the right. Generous margins, roughly 90px top and bottom and 104px left and right, keep it breathing, and a `56x4px` accent-blue underline bar under the headline is a nice signature detail when it fits.

**A starting type scale (1920x1080, adjust to taste):**

| Element                      | Size         | Font                |
| ---------------------------- | ------------ | ------------------- |
| Hero display (title/closing) | 150 to 200px | Montserrat 800      |
| Divider title                | ~200px       | Montserrat 800      |
| Slide headline               | 76 to 104px  | Montserrat 700      |
| Lede / subtitle              | 30 to 36px   | Arial               |
| Body and bullets             | 26 to 32px   | Arial               |
| Card title                   | 30 to 32px   | Montserrat 700      |
| Card body                    | 22 to 24px   | Arial               |
| Eyebrow / labels             | 20 to 24px   | Arial bold, colored |
| Header / footer              | 20 to 22px   | Arial, muted        |

The point is big, legible type: these slides are read from the back of a room, so keep body copy comfortably large (roughly 24px and up).

**Draw from a shared component toolkit** rather than treating it as a checklist. It includes cards (rounded panels on a lighter navy, hairline border, optional colored top-border), tables (hairline separators, bold headers, an optional faint-yellow "hero" row, and small status pills), pills, code blocks (near-black panel, colored spans), callouts (warning, info, and do-vs-don't), timeline bars (a year grid with a "today" marker), and a big-number treatment for one-stat moments.

**Logo (fixed rules).** Use the official files, never recreated (see [§3](#3-logo-and-brand-assets)). Put the white wordmark on dark slides (the default), the navy wordmark on bright dividers, and the icon-only mark in divider corners and on the end slide, kept around 30 to 38px tall in the header.

**Voice.** The voice is casual and peer-to-peer, aimed at sysadmins, researchers, and community folks rather than a boardroom. Use sentence case for titles and prose, and keep the brand naming rules from [§7](#7-voice-and-tone). A signature closer, "No drama, just Linux," and bookending the deck (the closing slide echoing the title) both land well.

**Restraint** is the intangible that ties it together: one idea per slide, white space as a feature, and no clip-art or decorative gradients for their own sake. When a fact is missing, leave a visible `[SUPPLY: ...]` placeholder rather than inventing one.

**Reach for these slide archetypes** as the talk needs them: title, speaker intro, agenda table, section divider, lede plus cards, card grids, bullets plus code, timeline, pull quote, data table, numbered process steps, full-bleed image plus overlay, bullets plus screenshot, callouts, demo break, closing statement, and thanks / Q&A. Mix and match.

## 17. How to add a new design element

1. Propose the change in a GitHub issue or PR and discuss it with the Promo SIG. See the README's [Contributing - Code and Design](README.md#contributing---code-and-design) section for the overall workflow.
2. Add any new tokens to the correct SCSS file. For a new color, add it to `variables.scss` with a `// @usage` comment, then run `npm run generate:design-colors`.
3. Add a real example of the component to an actual page. Do not commit unused CSS.
4. Document the element in the relevant `DESIGN.md` section.
5. Bump the "Last updated" date in the header and add a [§18](#18-changelog) entry.

## 18. Changelog

- **v1.0** (2026-07-01): Initial design system documentation, proposed to the Marketing SIG for adoption.
- **(2026-07-06):** Added a note pointing to the public /branding assets page.
- **(2026-07-07):** Added the Pantone reference from the Brand Book and corrected the brand red to `#ff4649`.
- **(2026-07-09):** Added the Presentations section, and required a stable `id` on major page sections.
- **(2026-07-16):** Promoted the CTA blue to the `$al-c-cta-blue` token, embedded the "Powered by AlmaLinux" badges, clarified the Brand Book relationship and the platinum tier selector, and reworded the palette source-of-truth and free-tier accent notes (review feedback on PR #1101).
- **(2026-09-21):** Added the event body blocks (`al-event-*`) used by event page content, and moved the "Can't make it?" band off inline styles onto `al-event-stop` in `event-day.scss`. Added the `al-event-headshot--sm` modifier for narrow columns.
- **(2026-10-29):** Replaced the boxed event body blocks with full-width bands: added `al-event-band`, removed `al-event-feature` and its accent stripes, made `al-event-card` a plain column, limited `al-event-eyebrow` to dates and places, and dropped the row backgrounds from `al-event-steps`. Added the no-accent-stripes rule to [§15](#15-forbidden-patterns).
- **(2026-11-02):** Added the Focus Guide landing page blocks (`al-focus-*` in `focus.scss`): hero band, article card grid with page badges, fixed-shape card images, stats strip, and signed note.
- **(2026-11-04):** Replaced the single-row navbar with the site header from issue #1176 (`al-site-header`: top bar, main bar with four full-width menus, brand stripe, and the announcement strip). Download moved from green to `al-cta-blue`, the `.with-motd` modifier and `al-download-button` were removed, and the `--al-header-offset` property now drives anchor and table-of-contents offsets. Regrouped the footer to match the header's menus (`al-footer-*`), translated its headings, and gave the social links icons.
- **(2026-11-21):** Restyled blog posts and the blog index for technical articles (960px column, roomier line spacing, Bootstrap heading sizes, Black Pearl code blocks and table headers, full-width header images), documented in [§11](#11-component-patterns). Fixed `$al-font-family-mono` so code renders in the system monospace font on macOS instead of Courier New.
- **(2026-11-23):** Moved the shared "At a glance" fact box into `fact-box.scss` mixins (FIPS and Common Criteria now include them instead of each keeping a copy) and added the SBOM page at `/security/sbom/` (`al-page-sbom`), which no longer uses the blog styles.
- **(2026-12-02):** Added keyboard focus and zoom rules to [§14](#14-accessibility), restored the focus outline on buttons and tabs, and allowed zooming on phones.
- **(2026-12-14):** Added the `al-page-newsletter` class to newsletter issues, which centers images in the body.
