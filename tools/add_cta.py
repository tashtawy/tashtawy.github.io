#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add the office call-to-action block to the government-service pages.

Two blocks per page: one under the page intro, one before the secondary
list. Idempotent: pages that already carry the block are skipped.
"""
import sys

WA = "https://wa.me/201220458034?text=" + "%D8%A7%D8%B3%D8%AA%D9%81%D8%B3%D8%A7%D8%B1%20%D9%85%D9%86%20%D8%AF%D9%84%D9%8A%D9%84%20%D8%AA%D8%B4%D8%AA%D8%A7%D9%88%D9%8A%3A%20%D9%85%D8%AD%D8%AA%D8%A7%D8%AC%20%D8%A3%D8%AE%D9%84%D8%B5%20%D8%AE%D8%AF%D9%85%D8%A9%20%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9"

CTA = (
    '<div class="gov-cta" style="margin:14px 0;padding:14px 16px;border:1px solid #d8e3dc;'
    'border-inline-start:4px solid #c9a227;border-radius:14px;background:#f6faf7;display:flex;'
    'flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between">'
    '<div style="flex:1 1 220px;min-width:0">'
    '<div style="font-weight:800;color:#0f3a2b;font-size:15.5px;margin:0 0 3px">محتاج تخلصها؟</div>'
    '<div style="font-size:13px;color:#4a5a52;line-height:1.7">'
    'مكتب البصمة الرائدة للخدمات الحكومية — تصديقات، توكيلات، سجل مدني، مرور، شهر عقاري، وحجز تذاكر.'
    '</div></div>'
    '<div style="display:flex;gap:8px;flex-wrap:wrap">'
    '<a href="' + WA + '" target="_blank" rel="nofollow noopener" '
    'style="background:#25d366;color:#fff;font-weight:800;font-size:13.5px;text-decoration:none;'
    'padding:10px 16px;border-radius:999px;display:inline-block">كلم المكتب على واتساب</a>'
    '<a href="tel:01220458034" dir="ltr" '
    'style="background:#fff;color:#0f5c43;border:1px solid #cfdcd4;font-weight:700;font-size:13.5px;'
    'text-decoration:none;padding:10px 16px;border-radius:999px;display:inline-block">01220458034</a>'
    '</div></div>'
)

PAGES = ["b/23.html", "b/24.html", "b/25.html", "b/26.html", "b/27.html",
         "b/28.html", "b/29.html", "b/90.html", "c/government.html"]

MID_ANCHORS = {
    "c/government.html": '<section class="sx-sec"><h2>القائمة</h2>',
}
DEFAULT_MID = '<section class="sx-sec"><h2>مصالح حكومية وخدمات عامة تانية في أبوتشت</h2>'


def add(text, anchor, before=True):
    if before:
        if anchor not in text:
            return None
        return text.replace(anchor, CTA + "\n" + anchor, 1)
    if anchor not in text:
        return None
    return text.replace(anchor, anchor + "\n" + CTA, 1)


def main():
    changed, skipped = [], []
    for path in PAGES:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        if "gov-cta" in text:
            skipped.append(path)
            continue
        start = text.find('<p class="sx-intro">')
        end = text.find("</p>", start)
        if start == -1 or end == -1:
            print("SKIP (no intro): %s" % path)
            skipped.append(path)
            continue
        top = add(text, text[start:end + 4], before=False)
        if top is None:
            print("SKIP (intro anchor): %s" % path)
            skipped.append(path)
            continue
        mid_anchor = MID_ANCHORS.get(path, DEFAULT_MID)
        final = add(top, mid_anchor, before=True)
        if final is None:
            print("SKIP (mid anchor): %s" % path)
            skipped.append(path)
            continue
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(final)
        changed.append(path)
    print("pages scanned: %d" % len(PAGES))
    print("pages changed: %d" % len(changed))
    print("pages skipped: %d" % len(skipped))
    return 0


if __name__ == "__main__":
    sys.exit(main())
