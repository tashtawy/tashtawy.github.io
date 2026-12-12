#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insert the GoatCounter snippet into every generated page.

Idempotent: files that already carry the snippet are skipped.
index.html is deliberately untouched (it already loads GoatCounter).
"""
import glob
import sys

SNIPPET = '<script data-goatcounter="https://tashtawy.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
CSS_LINK = '<link rel="stylesheet" href="/assets/dir.css">\n'

TARGETS = (
    sorted(glob.glob("b/*.html"))
    + sorted(glob.glob("c/*.html"))
    + sorted(glob.glob("a/*.html"))
    + ["404.html"]
)


def main():
    changed, skipped = [], []
    for path in TARGETS:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        if "data-goatcounter" in text:
            skipped.append(path)
            continue
        if text.count(CSS_LINK) != 1:
            print("SKIP (unexpected head): %s" % path)
            skipped.append(path)
            continue
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text.replace(CSS_LINK, CSS_LINK + SNIPPET + "\n", 1))
        changed.append(path)
    print("pages scanned: %d" % len(TARGETS))
    print("pages changed: %d" % len(changed))
    print("pages skipped: %d" % len(skipped))
    return 0


if __name__ == "__main__":
    sys.exit(main())
