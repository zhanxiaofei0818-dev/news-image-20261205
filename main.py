#!/usr/bin/env python3
"""Entry for make.fun news-image-20261205.

Writes the front-page image for Saturday 5 December 2026 to
/output/entry.png. The image ships in this repository as entry.png
(1024x1024 PNG); this program copies it byte for byte and makes the
output readable by every user (mode 0644), as the sandbox collects
outputs as another user. Running it twice writes identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def fallback():
    """Draw a minimal dated front page if entry.png is missing."""
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (1024, 1024), (247, 242, 231))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1024, 110], fill=(20, 20, 20))
    try:
        big = ImageFont.truetype(
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf", 54)
        small = ImageFont.truetype(
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 22)
    except OSError:
        big = small = ImageFont.load_default()
    d.text((30, 24), "THE WORLD TODAY", font=big, fill=(255, 255, 255))
    d.text((30, 140), "SATURDAY 5 DECEMBER 2026", font=big, fill=(176, 42, 30))
    d.text((30, 230), "12 killed as Russia hits Kyiv and Kaniv dam",
           font=small, fill=(20, 20, 20))
    d.text((30, 270), "26 dead in Fujian tunnel fire · 1.14M Gambians vote",
           font=small, fill=(20, 20, 20))
    img.save(DST, format="PNG", optimize=True)


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    if os.path.exists(SRC):
        shutil.copyfile(SRC, DST)
    else:
        fallback()
    os.chmod(DST, 0o644)


if __name__ == "__main__":
    main()
