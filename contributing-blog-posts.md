# Contributing - Blog Posts

We welcome blog posts of almost any kind from our community! We accept content that covers topics that relate to AlmaLinux OS, the AlmaLinux OS Foundation. If you aren't sure if your blog post topic would be a good one, feel free to create an issue on this repo and ask! You can also join our chat and ask in the Promo SIG channel.

### Process

- Before you begin writing the blog post, we strongly recommend that you search existing open and closed issues [and existing blog posts](https://github.com/AlmaLinux/almalinux.org/tree/master/content/blog) for similar content, to prevent duplication.
- We also recommend that you open an issue on the repo to propose your blog post before you begin writing it, to ensure that your blog post would be appropriate for the AlmaLinux blog.
- Please fork the [almalinux.org](https://github.com/AlmaLinux/almalinux.org) repo and submit a pull request with your blog post addition from there.
- Once you submit your pull request, tag @bennyvasquez for a review.

#### The content of your .md file

Our website is built in Hugo and served using CloudFlare pages, so you may find some quirks. To add a blog post successfully to the website, take the steps below, and reach out in the [Promo SIG channel](https://chat.almalinux.org/almalinux/channels/marketing) on our chat server if you have any problems.

**The blog file**

Blog content is served using the `layouts/blog/single.html` format. Note: if you would like to suggest changes to this format, they should be submitted in a PR outside the PR of your blog post.

The easiest way to create a new blog post is with the Hugo archetype, which generates a file with the correct front matter pre-populated:

```bash
npx hugo new blog/YYYY-MM-DD-your-post-title.md
```

For example:

```bash
npx hugo new blog/2026-03-01-announcing-new-feature.md
```

This creates a file in `./content/blog/` with the title derived from the filename and the current year pre-filled in the image paths. You'll still need to fill in your author info and image paths before submitting.

Alternatively, you can create the file manually: create a new file in `./content/blog` named what you'd like the slug (URL) to be, with a file extension of '.md'. For example, the blog post at [almalinux.org/blog/celebrating-500k-docker-pulls](almalinux.org/blog/celebrating-500k-docker-pulls) is in a file named `./content/blog/celebrating-500k-docker-pulls.md`.

**The Meta data**

- The top of your file should be the metadata for your post. The meta information should be updated to include your posts information. The content is defined and further explained below.

```
---
title: ""
type: blog
author:
 name: ""
 bio: ""
 image: /users/
date: ''
images:
  - /blog-images/
post:
	title: ""
	image: /blog-images/
---
```

- The **title** is what you'd like displayed at the top of the post.
- The **type** should always be blog.
- The **name** listed should be yours (either legal name or chosen name or moniker)
- Your **bio** will be displayed directly under your name, so please keep this to 60 characters or less. If you would like to leave this blank, you may do so.
- Your author **image** should be appropriate for an all-audiences website and added to `./static/users/` in .png format. The file will serve from `/users/`, so do not change the beginning of this path.
- The **date** is the date (in YYYY-MM-DD format) you want to see the blog post published, but we cannot always guarantee a publishing timeline.
- The **images** image is the social image that's used, and should be put in `./static/blog-images/`
- The post **title** is the short summary of your post (one or two sentences) shown on the [almalinux.org/blog/](almalinux.org/blog/) listing page, as the excerpt beneath the post image. Despite the field name, this is **not** a copy of the title above — write a real summary that entices readers to click through.
- The post **title** is also used as the page's description for search engines and social link previews, unless you set a `description` field. Add `description: ""` to the front matter when your summary runs longer than about 155 characters, since search results cut off anything past that.
- A post **image** should be included, and will be displayed both on the [almalinux.org/blog/](almalinux.org/blog/) feed, and as the header image on the full-page blog post. Use this template to get started: `./static/blog-images/blog_images_template.svg`
  - Your image should not violate any trademarks or copyrights, and should be relevant to blog content. Once created, a PNG version of your image should be placed in `./static/blog-images/` The file will serve from `/blog-images/`, so do not change the beginning of this path.

**Generated header images**

For posts that follow a standard look (security advisories, for example), you don't need to make an image. Replace `images` and the post `image` with a `header` block, and Hugo draws the text onto a template when it builds the site:

```yaml
header:
  template: vulnerability
  title: "GhostLock: patched"
  subtitle: "CVE-2026-43499"
```

- The image is used as the header, on the blog listing, and as the social image, with the title and subtitle as its alt text.
- Keep the title short (about 20 characters fits on one line). Longer titles wrap upward. To choose where a title breaks, write it with a line break: `title: "Januscape and\nBad Epoll: patched"`.
- The subtitle is optional.
- If the text doesn't fit the template well, you can override any of the template's options for this post under `style`, for example a smaller title:

  ```yaml
  header:
    template: vulnerability
    title: "IPV6_FRAG_ESCAPE: patched"
    subtitle: "Call for testing"
    style:
      title:
        size: 120
  ```

  The options are the ones listed for `title` and `subtitle` in `data/header_templates.yaml`.

- For a security advisory, start from the security advisory archetype, which already has the `header` block and the sections our advisories use, with a short note in each one describing what goes there:

  ```bash
  npx hugo new --kind security-advisory blog/YYYY-MM-DD-name.md
  ```

- For a release announcement, start from the release archetype:

  ```bash
  npx hugo new --kind release blog/YYYY-MM-DD-almalinux_XY_and_AB_stable.md
  ```

  It has a `description` field and a heading for each version with a short anchor such as `{#10-3}`. Keep those anchors: the wiki release notes link to them, for example `/blog/2026-11-16-almalinux_103_and_99_stable/#10-3`.

  Right under each version heading is a Release highlights box, made with the `release-highlights` shortcode. In a post about a single version, put the box at the very top of the body, before the intro, so the intro wraps beside it. It floats beside that version's section on wide screens and sits above it on phones:

  ```
  {{< release-highlights version="10.3" codename="Mauve Lion" released="November 16, 2026" kernel="6.12.0-264.16.1.el10_3" rhel="10.3" arches="x86_64, x86_64_v2, aarch64, ppc64le, s390x, i686 userspace" >}}

  - ModSecurity returns (2.9.14 with OWASP CRS 4.22.0)
  - Podman 6.1.1

  {{< /release-highlights >}}
  ```

  The list inside is "What's new": 3 to 5 headline changes. Keep the blank lines around the list, or Prettier (which runs when you commit) indents the closing tag into the last list item and breaks the box. The box links to the wiki release notes for `version` automatically. For a release whose wiki page isn't named after the version alone (such as `8.4-arm`), add `notes="https://wiki.almalinux.org/release-notes/8.4-arm.html"`. Leave out any parameter you don't have, and its row is left out of the box. Copy the codename, date, kernel, architectures, and "What's new" exactly as they appear in the [wiki release notes](https://wiki.almalinux.org/release-notes/) box for the same version, so readers and search engines see the same facts in both places.

- Templates are listed in `data/header_templates.yaml`, and their backgrounds live in `assets/header-templates/`. To add one, export a background with the logo but no text at 1920x1080, put it in that folder, and add an entry with the font, size and position of each line.

**The meat of your post**

- Below the --- of the metadata block, you should place the content of your blog post. This content should be in markdown format, and any images you want to include in your post can be added to `./static/blog-images/` and will serve from `/blog-images/`.
- Using the '[figure](https://gohugo.io/content-management/shortcodes/#figure)' short code for images can give you more control in how they're displayed. For example:
  `{{< figure src="/images/certificationimages/certificationprocess.svg" link="/images/certificationimages/certificationprocess.svg" caption="The Hardware Certification Process" width="100%">}}`
- To put two or more photos side by side (for example, in an event recap), wrap their figures in a row. Leave out `width` on these figures, since the row sizes them. Add `class="al-blog-figure-tall"` to a portrait (3:4) photo so it lines up at the same height as a landscape (4:3) photo beside it. The row stacks on phones.

  ```
  <div class="al-blog-figure-row">
  {{</* figure src="/blog-images/2026/first-photo.jpg" alt="Short description" */>}}
  {{</* figure src="/blog-images/2026/second-photo.jpg" alt="Short description" */>}}
  </div>
  ```

- To make a note stand out (for example, a note from benny Vasquez on a sponsor's post), put it in a `note` block. It shows as a dark box across the full width of the post, with the text in italics automatically. `title` is the label at the top of the box, and it says "Note" if you leave it out. Keep the blank lines around the text, or Prettier can break the block:

  ```
  {{< note title="A note from benny Vasquez" >}}

  Your text here, with normal Markdown links.

  {{< /note >}}
  ```

- Before submitting your PR, please test that your content loads correctly by building the site locally with the command `npx hugo server`
- Adding YouTube embeds:\
  To embed YouTube videos we suggest you use the [YouTube shortcode](https://gohugo.io/content-management/shortcodes/#youtube) supplied by Hugo and modified by our contributors to include height and width customization with better mobile support, here is an overview of how to use it:
  - **YouTube ID** - The youtube ID can be allocated from the video link, for example in this video `https://www.youtube.com/watch?v=dQw4w9WgXcQ`, the ID is `dQw4w9WgXcQ`. (the value of "v" is the video ID)
  - `allowFullScreen=true` - Whether the video can activate full screen mode.
  - `autoplay=false` - Whether to automatically play the video. Forces mute to be true.
  - `class` - An extra class for the video card. When you set it, the card gets no width of its own, so your class needs to set one.
  - `controls=true` - Whether to display the video controls.
  - `end` - The time, in seconds from the video start, when the player should stop playing.
  - `id` - The video id. Optional if provided as the first positional argument.
  - `loading=eager` - The loading attribute of the iframe.
  - `loop=false` - Whether to indefinitely repeat the video. Ignores start and end after the first play.
  - `mute=false` - Whether to mute the video. Always true when autoplay is true.
  - `start` - The time, in seconds from the video start, when the player should start playing.
  - `title` - Required. The video's title, copied from YouTube. See "Why every video needs a title and a duration" below.
  - `duration` - Required for a single video. The video's length exactly as YouTube shows it, such as `7:56` or `1:02:15`. Leave it out for a playlist, which has no single length.
  - `width` - The width of the video card as a share of the column, such as `65%`. It can also be px, vw, em, rem, cm, in, mm, pt, or pc.
  - `height` - No longer used. Every video is 16:9, so its height follows from the width. Older posts still pass it, and it's ignored.

  For example:

  ```html
  {{< youtube id="Video ID" width="65%" autoplay="false" controls="true"
  mute="false" title="I love AlmaLinux" duration="7:56" >}}
  ```

  Every video is shown as a centered card with a green "Video" label, the title, and the length underneath, so you don't need to add your own `<figure>` or caption around it.

  **Why every video needs a title and a duration**
  - The `title` is the only label the video has. Sighted readers see it in the caption, and it's also the name screen readers announce for the card and for the video player itself. Without it, the card has no caption, and someone using a screen reader who tabs into the player only hears "YouTube video", with no way to tell one video from another.
  - The `duration` tells readers how long the video is before they press play, so they can decide whether to watch it now. Sighted readers see it as "(7:56)". Screen readers don't read that as a length (it can sound like a time of day), so the site hides it from them and reads "7 minutes 56 seconds" instead. That spoken version is built from the `duration` you enter, so a missing or mistyped duration means screen reader users get no length, or the wrong one.
  - Hugo can't look either one up from YouTube when it builds the site, so they have to be typed into the post. Copy the title from the video's YouTube page, and the length from the bottom corner of the video's thumbnail or player.

### Some notes about content

- define all terms used (especially acronyms) so that all readers may understand your content.
- content submitted to the AlmaLinux blog should be unique and not posted elsewhere on the internet.
- by submitting content to the AlmaLinux website, you acknowledge that you are aware of our [license policy](https://almalinux.org/p/the-almalinux-os-licensing-policy/), are affirming that you own all rights to publish said content.
- external links are allowed, but links to paywalled websites or obvious use of a blog post on the AlmaLinux site as an SEO builder for another website is prohibited. By default, external links should include a '[nofollow](https://en.wikipedia.org/wiki/Nofollow)' value. Exceptions can be requested in your pull request.

### Styling Guide

Please adhere to the styling guidelines listed below when contributing to the codebase.

#### Code/Syntax Highlighting

Code/Syntax highlighting is achieved by the builtin [Hugo syntax highlighting](https://gohugo.io/content-management/syntax-highlighting/) feature, which utilizes [Chroma](https://github.com/alecthomas/chroma).

While Hugo supports two syntaxes, we use traditional code fencing for code samples:

````plaintext
```go
package main

import "fmt"

func main () {
    fmt.Println("AlmaLinux is neat-o!")
}
```
````

Supported highlighting languages can be found [here](https://gohugo.io/content-management/syntax-highlighting/#list-of-chroma-highlighting-languages).
