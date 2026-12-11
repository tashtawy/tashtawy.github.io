#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Optimize images for دليل تشتاوي into /tmp/out (same filenames, smaller files)."""
import os, re, glob
from PIL import Image

REPO, OUT = "/tmp/repo", "/tmp/out"

def save_png(im, path, colors=None):
    if colors:
        im = im.convert("RGBA").quantize(colors=colors, method=Image.FASTOCTREE)
        im.save(path, "PNG", optimize=True)
    else:
        im.save(path, "PNG", optimize=True)

report = []

# category icons: displayed at 20px -> 64px master
for f in glob.glob(os.path.join(REPO, "ic-*.png")):
    im = Image.open(f).convert("RGBA")
    im = im.resize((64, 64), Image.LANCZOS)
    p = os.path.join(OUT, os.path.basename(f))
    save_png(im, p, colors=128)
    report.append((os.path.basename(f), os.path.getsize(f), os.path.getsize(p)))

# header illustrations: max-width 340px on page -> 680px master
for name, w in (("header-wide.png", 680), ("header-square.png", 680)):
    f = os.path.join(REPO, name)
    im = Image.open(f).convert("RGBA")
    h = round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    p = os.path.join(OUT, name)
    save_png(im, p, colors=256)
    report.append((name, os.path.getsize(f), os.path.getsize(p)))

# train ads: keep 1080 wide, ship webp + quantized png fallback
for name in ("train-ad-wide.png", "train-ad-phone.png"):
    f = os.path.join(REPO, name)
    im = Image.open(f).convert("RGB")
    wp = os.path.join(OUT, name.replace(".png", ".webp"))
    im.save(wp, "WEBP", quality=82, method=6)
    pp = os.path.join(OUT, name)
    save_png(im, pp, colors=256)
    report.append((name + " (webp)", os.path.getsize(f), os.path.getsize(wp)))
    report.append((name + " (png)", os.path.getsize(f), os.path.getsize(pp)))

# og image: keep 1200x630, just re-encode
im = Image.open(os.path.join(REPO, "og.png")).convert("RGB")
im.save(os.path.join(OUT, "og.png"), "PNG", optimize=True)
report.append(("og.png", os.path.getsize(os.path.join(REPO, "og.png")), os.path.getsize(os.path.join(OUT, "og.png"))))

for n, a, b in report:
    print(f"{n:32s} {a//1024:5d}KB -> {b//1024:5d}KB")

# ---------- patch index.html picture markup ----------
p = os.path.join(OUT, "index.html")
s = open(p, encoding="utf-8").read()

old_header = '<picture><source media="(max-width:767px)" srcset="header-square.png"><img class="tw-head-ill" src="header-wide.png" alt="رسم توضيحي: شارع في أبوتشت بمحلات وبيت ومئذنة وقطار وعلامة موقع على خريطة، بألوان التركواز والذهبي" loading="lazy"></picture>'
new_header = ('<picture><source media="(max-width:767px)" srcset="header-square.png">'
              '<img class="tw-head-ill" src="header-wide.png" width="680" height="255" '
              'alt="رسم توضيحي: شارع في أبوتشت بمحلات وبيت ومئذنة وقطار وعلامة موقع على خريطة، بألوان التركواز والذهبي" '
              'decoding="async" fetchpriority="high"></picture>')
assert old_header in s, "header markup not found"
s = s.replace(old_header, new_header, 1)

old_ad = '<picture><source media="(max-width:767px)" srcset="train-ad-phone.png"><img src="train-ad-wide.png" alt="حجز تذاكر سكك حديد مصر — تشتاوي" loading="lazy"></picture>'
new_ad = ('<picture>'
          '<source type="image/webp" media="(max-width:767px)" srcset="train-ad-phone.webp">'
          '<source type="image/webp" srcset="train-ad-wide.webp">'
          '<source media="(max-width:767px)" srcset="train-ad-phone.png">'
          '<img src="train-ad-wide.png" width="1080" height="608" alt="حجز تذاكر سكك حديد مصر — تشتاوي" loading="lazy" decoding="async"></picture>')
assert old_ad in s, "ad markup not found"
s = s.replace(old_ad, new_ad, 1)

open(p, "w", encoding="utf-8").write(s)
print("index.html patched for images:", len(s.encode()), "bytes")
