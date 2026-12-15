# almalinux.org website

[![almalinux.org](./screenshot.png)](https://almalinux.org)

This repository contains the source code for the AlmaLinux website at [https://almalinux.org](https://almalinux.org).

The site is built using the [Hugo](https://gohugo.io/) static site generator.

## Contributing

We welcome contributions for website updates, design improvements, and translations. Please follow the specific instructions provided for each contribution type:

- For blog content, see [Contributing - Blog Posts](https://github.com/AlmaLinux/almalinux.org/blob/main/contributing-blog-posts.md)
- For newsletter issues, see [Contributing - Newsletters](#contributing---newsletters)
- For event pages, see [Contributing - Event Pages](#contributing-event-pages)
- For code or design improvements, see [Contributing - Code and Design](#contributing-code-and-design)
- For translations, see [Contributing - Translations](#localization-and-translation)

## Contributing - Event Pages

Event landing pages (AlmaLinux Day, ALDT, etc.) use the `event-day` Hugo layout. A new event page requires only two files — no HTML editing needed.

### Step 1: Create the content file

Create `content/your-event-slug.md`:

```yaml
---
title: "AlmaLinux Day: City Year"
type: event-day
images:
  - /images/og/your-og-image.png

# Hero banner
hero_image: "/landingpages/your-event/hero.jpg"
event_name: "AlmaLinux Day: City"
event_tagline: "Optional tagline" # omit if not needed
event_date: "Month Nth, YYYY"
event_time: "HH:MM AM – HH:MM PM" # optional; shown below the date
venue:
  - "Venue Name"
  - "Street Address"
  - "City, Country"
venue_link: "https://maps-or-transit-link"
venue_link_text: "Getting here"
registration_url: "https://events.almalinux.org/e/your-event"
registration_cta: "Reserve your spot!"
registration_button: "al-cta-green" # or al-cta-blue

# Post-event — set to true and fill in after the event
post_event: false
thankyou_city: "City"
thankyou_quote: "Quote from benny after the event."
thankyou_youtube_url: "https://www.youtube.com/watch?v=..."

# Footer bars — omit either field to hide that bar
# Optional: replace the AlmaLinux Day wording in the "Can't make it?" block
# (useful for conferences we attend rather than host)
cant_make_it_heading: "Can't make it to City?"
cant_make_it_text: "What people who can't attend can still do."
coc_url: "/p/your-event-code-of-conduct/"
photo_credit_name: "Photographer Name"
photo_credit_url: "https://unsplash.com/..."

# Must match the filename in data/events/ (without .yaml)
event_data_key: "your-event-slug"
speakers_header: "On stage at AlmaLinux Day: City" # optional; overrides default heading
---
```

The markdown body (below `---`) is rendered between the hero and the speakers section. Use it for the event description, schedule embed, venue photos, and any other event-specific content. Raw HTML is supported.

For styled blocks in the body, use the shared classes in `assets/scss/event-day.scss` instead of inline styles: `al-event-band` (a full-width dark band; alternate bands with plain sections and never stack two), `al-event-card` (a plain column), `al-event-eyebrow` (a date, time, or place above a heading), `al-event-steps` (a numbered list), and `al-event-headshot`. See `content/sc26.md` for an example.

The same layout works for conferences where AlmaLinux has a booth or a talk but isn't the organizer: point `registration_url` at an anchor on the page, leave `speakers` out of the data file, and set `cant_make_it_heading` and `cant_make_it_text`.

### Step 2: Create the data file

Create `data/events/your-event-slug.yaml`:

```yaml
event_sponsors:
  - name: "Sponsor Name"
    url: "https://sponsor.example.com"
    logo: "/brands/sponsor-logo.svg"
    size: "large" # "large" = prominent; omit for smaller display

media_sponsors: # optional, omit the whole block if there are none
  - alt: "Sponsor Name"
    url: "https://media-sponsor.example.com"
    icon: "/landingpages/your-event/media-sponsor.svg"

speakers:
  - name: "Speaker Name"
    photo: "/landingpages/your-event/speaker.jpg"
    title: "Speaker Title or Talk Title" # optional
    org: "Speaker Organization" # optional
```

Media sponsors render in their own small section at the bottom of the page under the heading "Media sponsors for {event_name}". Use this for press, job-board, or community-amplification partners that should be acknowledged but kept separate from the main event sponsor lineup.

### Step 3: Add images

- Hero image → `static/landingpages/your-event/`
- Speaker photos → `static/landingpages/your-event/` (or anywhere under `static/`)
- OG/social preview image → `static/images/og/`

### Step 4: Add it to the menu

The Events column in the Community menu (`layouts/partials/common/nav.html`, search for `al-nav-events-past`) lists AlmaLinux Day events only. Conferences where AlmaLinux has a booth or a talk go in the announcement strip instead (see below).

When an AlmaLinux Day is announced, add an "Upcoming events" block directly above the "Past events" subheading. Upcoming events get a green icon at the normal menu size, so they stand out from the smaller, text-only list of past events. Keep each `{{ i18n }}` tag on one line:

```html
<p class="al-nav-subheading" id="al-nav-events-upcoming">
  {{ i18n "Upcoming events" }}
</p>
<ul class="al-nav-events-upcoming" aria-labelledby="al-nav-events-upcoming">
  <li>
    <a class="dropdown-item" href="{{ "/your-event-slug/" | relLangURL }}">
      <i class="bi bi-calendar-event" aria-hidden="true"></i>
      {{ i18n "AlmaLinux Day: City YYYY" }}
    </a>
  </li>
</ul>
```

Once the event is over, move its `<li>` to the top of the "Past events" list, remove its `<i>` icon (past events are a compact text list), and delete the "Upcoming events" block if it's empty. Run `python3 find_missing_i18n_strings.py` after either change.

Add AlmaLinux Day events to the "Events" section of `static/llms.txt` too: new events go at the top marked "upcoming", and once the event is over, drop the "upcoming" note.

To promote any event more widely, including conferences we're attending, add it to the announcement strip (`#al-motd`, at the bottom of the same file) with the `al-motd-event` class, and remove it from the strip once the event is over. A single Events page is planned (see [#61](https://github.com/AlmaLinux/almalinux.org/issues/61)) and will replace the menu list when it ships.

### Toggling post-event state

Once the event is over, set `post_event: true` in the front matter and fill in `thankyou_quote` and `thankyou_youtube_url`. This automatically shows the thank-you block at the top of the page with a link to the recordings. The button reads "See the recordings on Youtube" by default. To change it (for a page with a single recording, for example), add `thankyou_youtube_cta: "See the recording"`. Leave out `thankyou_youtube_url` and the button is hidden.

### Foundation member sponsors

The foundation member sponsor logos are rendered automatically on every event page — you do not need to add them. To update the list, edit `layouts/partials/common/foundation-members.html`.

## Contributing - Newsletters

Newsletter issues are published by the [Promo SIG](https://wiki.almalinux.org/sigs/Promo.html) as markdown files in `content/newsletters/`. Each file maps to a single newsletter issue.

### Step 1: Create the content file

Name the file `YYYY-MM-DD-almalinux-news-<month>-<YYYY>.md`, where the date is the publish date and the month is the issue's month spelled out in lowercase (for example, `2026-11-11-almalinux-news-november-2026.md`). Start it with the Hugo archetype, which fills in the front matter from the file name:

```bash
npx hugo new newsletters/2026-11-11-almalinux-news-november-2026.md
```

That produces front matter in this shape. Fill in `summary`, then add the issue's content in Markdown:

```markdown
---
title: "AlmaLinux News for Month 'YY"
type: newsletters
date: "YYYY-MM-DD"
summary: "One-sentence summary shown on the newsletters listing page."
image: /newsletter-images/mon-yy.png
draft: false
---

Your newsletter content here in Markdown.
```

**Front matter fields:**

| Field     | Description                                                                  |
| --------- | ---------------------------------------------------------------------------- |
| `title`   | Displayed as the issue heading. Format: `AlmaLinux News for Month 'YY`       |
| `type`    | Must be `newsletters`                                                        |
| `date`    | Publish date in `YYYY-MM-DD` format. Controls sort order on the listing page |
| `summary` | Short description shown on the listing page under the title                  |
| `image`   | Path to the newsletter header image (see Step 2)                             |
| `draft`   | Set to `false` to publish, `true` to hide                                    |

Use sentence case for headings in new issues (for example, `## Quick notes` and `## New on the AlmaLinux blog`). Older issues use Title Case and can stay as they are.

To embed a YouTube video, use `{{< youtube id="<video id>" width="50%" title="<video title>" duration="<length, such as 4:58>" >}}`. To embed a playlist, use `{{< youtube list="<playlist id>" width="50%" title="<playlist title>" >}}`, with no duration. Always include the title, and the duration for a single video. [contributing-blog-posts.md](contributing-blog-posts.md) explains why, along with the other options. Embeds are centered.

To add an image to the body, put it in `static/newsletter-images/` and use `![Short description](/newsletter-images/<file name>)` in a paragraph of its own. It's centered automatically.

### Step 2: Add a header image

Add a header image at `static/newsletter-images/mon-yy.png`, using the three-letter month and two-digit year in lowercase (for example, `nov-26.png`). The archetype sets this path for you. Use a PNG about 1080 to 1200 px wide and under 500 KB. Recent images are 1080×615.

### Step 3: Open a pull request

Open a PR targeting the `master` branch. Once merged, the newsletter will appear on the [newsletters listing page](https://almalinux.org/newsletters/) under its year, and will be included in the RSS feed automatically.

## Contributing - Blog Posts

Blog posts live in `content/blog/` and are written in Markdown with Hugo front matter.

### Creating a New Blog Post

Use the Hugo archetype to generate a pre-populated file:

```bash
npx hugo new blog/YYYY-MM-DD-your-post-title.md
```

For example:

```bash
npx hugo new blog/2026-03-01-announcing-new-feature.md
```

Release announcements and security advisories have their own archetypes (`--kind release` and `--kind security-advisory`). See [contributing-blog-posts.md](contributing-blog-posts.md) for how to use them.

This will create a new file in `content/blog/` with the correct front matter already filled in, including the title (derived from the filename) and the current year in the image paths.

For a security advisory, use `npx hugo new --kind security-advisory blog/YYYY-MM-DD-name.md` instead. It scaffolds the generated `vulnerability` header and the section structure our advisories use; see "Generated header images" in [contributing-blog-posts.md](contributing-blog-posts.md).

### Filling in the Front Matter

Open the generated file and update the following fields:

```yaml
---
title: "Your Post Title" # Update if needed
type: blog
author:
  name: "Your Name" # Your full name
  bio: "Your Title or Role" # e.g., "Chair, board of directors"
  image: /users/username.jpg # Your author photo (add to /static/users/ if new)
date: "YYYY-MM-DD" # Publication date
images:
  - /blog-images/YYYY/image-name.png # Social/OG preview image
post:
  title: "A one- or two-sentence summary of the post" # Shown on the blog listing page — NOT a copy of the title above
  image: /blog-images/YYYY/image-name.png
---
```

> **Note:** Despite its name, `post.title` is the post's **summary**, displayed as the excerpt on the [blog listing page](https://almalinux.org/blog/) beneath the post image. Write a real one- or two-sentence summary here rather than repeating the `title` field.

### Adding Images

- Place blog images in `static/blog-images/YYYY/` (where `YYYY` is the publication year).
- Author photos go in `static/users/`.
- Use the Hugo `figure` shortcode to embed images in the post body:

```
{{</* figure src="/blog-images/YYYY/image-name.png" width="50%" class="text-center" */>}}
```

For more detailed guidance, see [Contributing - Blog Posts](https://github.com/AlmaLinux/almalinux.org/blob/main/contributing-blog-posts.md).

## Contributing - Code and Design

All development for the AlmaLinux website happens through this repository on GitHub.

### Reporting a Bug

Clear and detailed bug reports are incredibly valuable. A bug is a reproducible problem affecting the code or site functionality.

Please check the [GitHub issues](https://github.com/AlmaLinux/almalinux.org/issues) to see if your issue has already been reported. A good bug report should include as many details as possible to avoid unnecessary follow-ups.

### Requesting a Feature

1. [Search existing issues](https://github.com/AlmaLinux/almalinux.org/issues) to see if the feature has already been requested. If so, give it a thumbs up or +1.
2. If no similar request exists, open a new issue. Please clearly explain why the feature is needed and provide a detailed use case.

### Contributing Code or Design Changes

Before submitting code changes, please check if there are any open issues or pull requests that cover your proposal. If not, open an [issue](https://github.com/AlmaLinux/almalinux.org/issues) with a brief description and discuss it with the Promo SIG first.

This helps avoid duplicated work and ensures proposed changes align with project goals.

For smaller contributions, follow this workflow:

- Create an [issue](https://github.com/AlmaLinux/almalinux.org/issues) describing your changes.
- Await confirmation from contributors.
- Fork the project.
- Create a new branch for your feature or bug fix.
- Add your code, documentation, etc.
- Submit a pull request (PR). All PRs should target the `master` branch. Once approved, a development site will automatically generate based on the PR.

New pull requests open with a short checklist from [.github/pull_request_template.md](.github/pull_request_template.md). Please work through it before asking for review.

After review and approval, the changes will be merged into the `master` branch and deployed to the live site. See [README.DEPLOY.md](README.DEPLOY.md) for how deployment works.

For design tokens, components, and conventions, see [DESIGN.md](DESIGN.md).

### For Developers

#### Local Development

To set up a local development environment, you need Node.js 24 or newer (npm 11 or newer).

After cloning, run `npm install`. This installs Hugo (extended) and Dart Sass at the versions the site is built with, and sets up the pre-commit hook (via [husky](https://typicode.github.io/husky/)) that automatically runs [Prettier](https://prettier.io/) on staged files before each commit, keeping formatting consistent with CI.

Run `npx hugo server` to start a near-production local development instance.

The Hugo and Dart Sass versions are pinned in `package.json` (`hugo-extended` and `sass-embedded`), and CI and the devcontainer use the same ones. To upgrade either, change its version there and run `npm install`.

Localization is important! Wrap all visible text in templates in `{{ i18n "..." }}` tags, then run `python3 find_missing_i18n_strings.py` and commit the updated `i18n/en.json`. Don't run `setup-pages-for-supported-languages.py` for everyday changes: it's only for adding a language, and the build workflows already run it (see [Adding a new language](#adding-a-new-language-maintainers)). If you encounter issues with these scripts, please open an [issue](https://github.com/AlmaLinux/almalinux.org/issues) with details.

#### Container Development

To use a container-based development environment, install Docker and use an editor supporting the devcontainer standard. Details can be found in the [README](.devcontainer/README.md).

#### Project Structure

- `/layouts/` — Hugo HTML templates
- `/layouts/partial` — Shared templates (header, footer, etc.)
- `/i18n/` — Localization and translation files
- `/static/` — Static files
- `/static/llms.txt` and `/static/robots.txt`: hand-maintained files for AI agents and crawlers (see [llms.txt and robots.txt](#llmstxt-and-robotstxt))
- `/content/` — Markdown content for site pages
- `/data/` — Source data, currently only for the "Get AlmaLinux" page
- `config.yaml` — Hugo configuration
- `DESIGN.md`: Design system reference (brand colors, components, and conventions)
- `find_missing_i18n_strings.py` — Adds keys missing from `i18n/en.json` and removes keys no longer used in templates. Only touches `en.json`; non-English locale files are managed by Weblate.
- `setup-pages-for-supported-languages.py` — Creates placeholder markdown pages for missing languages

#### Fuzzy 404 Redirects

The 404 page includes a closest-match redirect for mistyped or incomplete URLs.

- Hugo now emits a page `index.json` alongside the normal HTML output. That JSON is generated by `layouts/_default/index.json` and contains each regular page's title and relative permalink.
- `layouts/404.html` fetches that index in the browser, tries a simple prefix match first, then falls back to Fuse.js fuzzy matching on the requested path and page title.
- If a strong match is found, the 404 message is replaced with a short redirect notice and the visitor is sent to the best match automatically. If no match clears the threshold, the page stays on the normal 404 view.
- No manual index maintenance is needed when pages are added or renamed; rebuilding the site regenerates the JSON index automatically.

#### Updating 'Get AlmaLinux' page

The "Get AlmaLinux" page is dynamically generated using structured data and Hugo partial templates. This section explains how the data flows, which files are involved, and how to update the page for new releases or changes.

**How it works:**

- **Data sources:**
  - `data/get_almalinux_spec.yaml`: Defines available AlmaLinux versions, supported architectures, and the configuration for
    each section (e.g., ISO, Cloud, Container).
  - `data/get_almalinux_checksums.yaml`: Contains, for each version, the checksums and detected point release (`fullVersion`)
    for each generated artifact (ISOs and cloud images) per architecture. This file can (and probably will) be generated.
    `fullVersion` is stored on the artifact that uses it, not once per AlmaLinux version.

- **Generation script:**
  - The script `tools/generate_get_almalinux_checksums.py` reads `data/get_almalinux_spec.yaml`, queries
    the CHECKSUM URLs defined for ISO and Cloud images, extracts each artifact's checksum and current minor release
    and produces `data/get_almalinux_checksums.yaml`.
  - The script `tools/generate_get_almalinux_yaml.py` reads both YAML files, merges their data, and produces `data/get_almalinux.yaml`. This merged file is used by the Hugo partials to render the page.
  - `data/get_almalinux.yaml` is **not** tracked in git. It is generated automatically by CI during site builds, but you must run the script manually for local development if you change the source YAML files.

- **Templates:**
  - Hugo partials in `layouts/partials/get-almalinux/` render the page:
    - `tabs.html`: Renders version tabs and architecture dropdowns.
    - `tab-content.html`: Generates the content for each tab panel.
    - `arch-sections.html`: Generates the page for each version+architecture combination.
    - `section-*.html`: Renders each section (ISO, Cloud, Container, etc.) that makes up a full page.

##### Editing for a New Point Release

**In most cases, you only need to update `get_almalinux_checksums.yaml` when a new point release is available.**

1. Run the checksum generation script to update `get_almalinux_checksums.yaml` by looking at the source repos:
   ```bash
   python3 tools/generate_get_almalinux_checksums.py
   ```
2. Optionally, run the generation script to see your changes locally:
   ```bash
   python3 tools/generate_get_almalinux_yaml.py
   ```
   This updates `data/get_almalinux.yaml` for use by Hugo.
   This will be done automatically by GitHub Actions during deployment.
3. Commit the resulting changes to `data/get_almalinux_checksums.yaml` and open a PR.
   Do not commit `data/get_almalinux.yaml`; it is generated output.

##### Editing Sections, Architectures, or URL Patterns

If you need to change which sections or architectures are shown, or adjust how URLs are generated, edit `data/get_almalinux_spec.yaml`:

- The YAML file contains a `common` block, which sets default configuration for each section. These defaults are merged with per-version overrides in the `versions` array.
- Each version entry includes:
  - `id`: The major version (e.g., `10`, `10-kitten`).
  - `label`: The tab title.
  - `arches`: List of supported architectures (becomes dropdowns in the page).
  - `sections`: List of sections to configure for that version.
- Each section (such as `iso` or `cloud`) can inherit from `common` but may be overridden per version or architecture.
  - A section may have its own `arches` array to restrict it to certain architectures. For example, if cloud images for AlmaLinux 10 on `ppc64le` are not supported, the `cloud` section's `arches` array should exclude `ppc64le`.
  - To remove a section entirely for a version, omit it from the version's `sections` list.
  - To remove a specific cloud image within the `cloud` section, define it with no content (see the `oci` section in 10-kitten as an example).

##### URL Patterns and Variables

Most sections define URL templates for artifacts, using variables such as:

- `major`: The major version, from `id` (e.g., `10`, `10-kitten`).
- `full`: The artifact-specific full version, from `fullVersion` in `get_almalinux_checksums.yaml` (e.g., `10.1`). If an artifact does not have `fullVersion` set, it falls back to the first detected version for that AlmaLinux release, then to `id`.
- `arch`: The architecture (e.g., `x86_64`, `x86_64_v2`).

In the generated `data/get_almalinux.yaml`, `fullVersion` is attached to the artifact or provider entry that uses it, such as an ISO block or Generic Cloud image. It is not emitted as a top-level version field. Button labels use `displayVersion`, which usually matches `fullVersion`; special cases such as AlmaLinux Kitten can display the version ID while still using the artifact `fullVersion` in URLs.

Some URLs may allow other variables (like `variant`), or require different patterns per architecture (e.g., `vagrant`'s `registryUrls`). For advanced options, consult the code in `tools/generate_get_almalinux_yaml.py`.

##### Summary of Workflow

1. Edit `get_almalinux_checksums.yaml` for new point releases, or `get_almalinux_spec.yaml` for section/architecture changes.
2. Run the generation script to update the merged YAML:
   ```bash
   python3 tools/generate_get_almalinux_yaml.py
   ```
3. Start or restart the Hugo server to see your changes locally.

If you have questions about advanced configuration or variable support, refer to the script or open an issue for help.

#### llms.txt and robots.txt

`static/llms.txt` gives AI agents and large language models (LLMs) a short overview of AlmaLinux OS and links to the pages most worth reading. `static/robots.txt` tells crawlers what they may crawl and points them to the sitemap. It also mentions llms.txt in a comment, which is for human readers since crawlers ignore comments. Both files are written by hand and nothing generates them, so they're only accurate if we keep them updated.

Update `static/llms.txt` in the same pull request whenever you:

- Add, move, rename, or remove a page that llms.txt links to, or a page important enough to be listed there.
- Change the supported major versions, architectures, or image types.
- Find that a wiki page or other external link in the file has moved.

There's no settled standard for llms.txt yet. Ours follows the current [llmstxt.org](https://llmstxt.org/) proposal: a title, a short summary, then sections of links with a one-line description each. If a standard emerges, we'll update the file to match it.

#### Prettier errors

Sometimes, prettier will fail with very unhelpful errors, such as:

```
[error] layouts/almalinux-day-tokyo-2026/single.html: Error: An error occured during printing. Found invalid node root.
[error]     at Object.print (/home/runner/work/almalinux.org/almalinux.org/node_modules/prettier-plugin-go-template/lib/index.js:65:19)
[error]     at callPluginPrintFunction (file:///home/runner/work/almalinux.org/almalinux.org/node_modules/prettier/index.mjs:16929:20)
[error]     at printAstToDoc (file:///home/runner/work/almalinux.org/almalinux.org/node_modules/prettier/index.mjs:16876:22)
[error]     at async coreFormat (file:///home/runner/work/almalinux.org/almalinux.org/node_modules/prettier/index.mjs:17294:14)
[error]     at async formatWithCursor (file:///home/runner/work/almalinux.org/almalinux.org/node_modules/prettier/index.mjs:17504:14)
[error]     at async formatFiles (file:///home/runner/work/almalinux.org/almalinux.org/node_modules/prettier/internal/legacy-cli.mjs:4279:18)
[error]     at async main (file:///home/runner/work/almalinux.org/almalinux.org/node_modules/prettier/internal/legacy-cli.mjs:4698:5)
[error]     at async Module.run (file:///home/runner/work/almalinux.org/almalinux.org/node_modules/prettier/internal/legacy-cli.mjs:4641:5)
```

The real error is being hidden by the `go-template` plugin, so the best way of figuring out what the problem is is by disabling it temporarily.

In your local checkout, edit `.prettierrc` and edit it so `go-template` isn't applied. For example, by changing the like this:

```
{
  "bracketSameLine": true,
  "plugins": ["prettier-plugin-go-template"],
  "overrides": [
    {
      "files": ["*.html-not-today-my-friend"],
      "options": {
        "parser": "go-template"
      }
    }
  ]
}
```

With that change done, you'll now get a different error when you run `prettier` locally:

```bash
> prettier layouts/almalinux-day-tokyo-2026/single.html
layouts/almalinux-day-tokyo-2026/single.html
[error] layouts/almalinux-day-tokyo-2026/single.html: SyntaxError: Unexpected closing tag "section". It may happen when the tag has already been closed by another tag. For more info see https://www.w3.org/TR/html5/syntax.html#closing-elements-that-have-implied-end-tags (858:7)
[error]   856 |         </div>
[error]   857 | end Attribution block -->
[error] > 858 |       </section>
[error]       |       ^^^^^^^^^^
[error]   859 |     </div>
[error]   860 |   </section>
[error]   861 | {{ end }}
```

Still not a great error, but it's better than before. In this particular case, you now know that `section` was already closed so the HTML is malformed somehow. Sometimes it's relatively easy to spot how because the offending tag is nearby, sometimes it's not. In this particular example, there were two unclosed `divs` in line 148, so it was NOT easy to spot. AI is remarkibly good at parsing HTML and actually giving you a better error than prettier, so you can give it the file and the prettier error and ask it to find the error.

Once you figure out the issue and fix it, undo your changes to `.prettierrc` and run it on the file again to verify that it's all good.

### Localization and Translation

AlmaLinux.org translations are managed on [Weblate](https://hosted.weblate.org/engage/almalinux/). Submissions through Weblate generate automated PRs to this repo, which are reviewed and merged by the Promo SIG or another team lead.

**File ownership:** `i18n/en.json` is the source-of-truth and is managed in this repo — use `find_missing_i18n_strings.py` to keep it in sync with template usage. All other locale files (`es.json`, `de.json`, etc.) are owned by Weblate. Do not edit them directly or run any script that modifies them; doing so causes merge conflicts when Weblate pushes its translator commits back. Stale-key cleanup for non-English locales is handled automatically by Weblate's "Cleanup translation files" add-on (`weblate.cleanup.generic`).

**Don't set `url:` in a page's front matter.** The build copies every page into each language (`content/<page>.<lang>.md`), and each copy keeps the same front matter. A fixed `url:` makes all of those copies write to the same address, so whichever language builds last replaces the English page. That's what happened to `/focus/`, which served the Chinese version. Let the filename set the path, and use `aliases:` if you need an extra address that redirects to it.

If you'd like to **contribute translations**, see the [translation guide on our Wiki](https://wiki.almalinux.org/Help-translating-site.html) — that page walks you through creating a Weblate account and translating strings.

To **request a new language**, open an issue in [GitHub issues](https://github.com/AlmaLinux/almalinux.org/issues).

[![Translation status](https://hosted.weblate.org/widget/almalinux/website-backend/multi-auto.svg)](https://hosted.weblate.org/engage/almalinux/)

#### Adding a new language (maintainers)

When a new language is requested, a project admin needs to enable it on Weblate first and then in this repo. The order matters: the `i18n/<lang>.json` file has to exist before Hugo tries to render the new locale.

1. **Enable the language on Weblate.** As a project admin on [hosted.weblate.org/projects/almalinux/](https://hosted.weblate.org/projects/almalinux/), open the **Operations** menu and choose **Start new translation**. Weblate generates `i18n/<lang>.json` from the English source and pushes it to this repo, usually as a new commit on the open Weblate PR rather than a PR of its own.
2. **Merge the Weblate PR** so the new JSON file is on `master`.
3. **Add the language to `config.yaml`.** In the `languages:` map, add an entry using the same code Weblate used for the JSON filename, in alphabetical order by code. Use the language's native name for `label`, and add `direction: rtl` for right-to-left scripts. For example:
   ```yaml
   eo: { weight: 2, label: Esperanto }
   ```
   Existing entries like `pt-br` and `zh-hans` use lowercase, dashed codes to match Weblate's output, so match that style for the new code.
4. **Build locally** with `npx hugo` and confirm the new language appears in the language picker and its pages render. Strings that aren't translated yet fall back to English.
5. **Open a PR** with the `config.yaml` change. You don't need to generate or commit any content pages: the publish and preview workflows run `setup-pages-for-supported-languages.py` at build time, which creates a `content/<page>.<lang>.md` copy of every page for each language in `config.yaml`.

### Change Approval Process

- Minor or cosmetic changes (typos, small style tweaks) can be reviewed and approved by any contributor with merge rights.
- Non-cosmetic changes require approval from the Marketing Lead.
- Weblate automatically submits PRs for translated strings; these are reviewed and merged by the Promo SIG or team leads.
