"""Regression check for issue #1124: the page TOC sidebar must be the sticky element.

Parses assets/scss/main.scss and verifies that, inside the desktop media query,
the `.al-page-toc` nav has `position: sticky`. Its containing block is the
<aside>, which the flex row stretches to full height. Sticky on
`.al-page-toc-inner` alone does nothing because its containing block (the nav)
is exactly as tall as it is.

Run from the repository root: python tools/test_toc_sticky.py
"""

import re
import sys

SCSS_PATH = "assets/scss/main.scss"


def extract_blocks(text, header_regex):
    """Return the body of every block whose opening line matches header_regex."""
    bodies = []
    for match in re.finditer(header_regex, text):
        depth = 1
        i = match.end()
        start = i
        while i < len(text) and depth > 0:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        bodies.append(text[start : i - 1])
    return bodies


def rules_for(body, selector):
    """Return declaration bodies of rules whose selector is exactly `selector`."""
    return [
        m.group(1)
        for m in re.finditer(re.escape(selector) + r"\s*\{([^{}]*)\}", body)
    ]


def main():
    with open(SCSS_PATH, encoding="utf-8") as fh:
        text = fh.read()

    desktop_blocks = extract_blocks(text, r"@media\s*\(min-width:\s*992px\)\s*\{")
    if not desktop_blocks:
        print("FAIL: no @media (min-width: 992px) block found in " + SCSS_PATH)
        return 1

    nav_sticky = any(
        "position: sticky" in decl
        for body in desktop_blocks
        for decl in rules_for(body, ".al-page-toc")
    )
    inner_sticky = any(
        "position: sticky" in decl
        for body in desktop_blocks
        for decl in rules_for(body, ".al-page-toc-inner")
    )

    if not nav_sticky:
        print(
            "FAIL: position: sticky is not applied to .al-page-toc "
            "(sticky on .al-page-toc-inner only: %s)" % inner_sticky
        )
        return 1

    if inner_sticky:
        print("FAIL: sticky should move off .al-page-toc-inner onto .al-page-toc")
        return 1

    print("PASS: .al-page-toc is the sticky element in the desktop media query")
    return 0


if __name__ == "__main__":
    sys.exit(main())
