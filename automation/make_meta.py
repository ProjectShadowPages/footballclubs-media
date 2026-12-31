"""4:5 versions of the 4 post images for Instagram/Facebook/Threads (Lars 31.12.2026).
Instagram only accepts 4:5 to 1.91:1 in the feed, our post images are 2:3 (1000x1500).
Usage: python3 make_meta.py <slug> [<slug> ...]  -> ../media/<slug>/<slug>-meta-1..4.jpg (1080x1350)"""
import os, sys
from PIL import Image, ImageFilter, ImageEnhance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for slug in sys.argv[1:]:
    for k in range(1, 5):
        src = os.path.join(ROOT, "media", slug, f"{slug}-post-{k}.jpg")
        im = Image.open(src).convert("RGB")
        h = 1350; w = round(im.width * h / im.height)
        im = im.resize((w, h), Image.LANCZOS)
        bg = im.resize((1080, round(1080 * im.height / im.width))).crop((0, 0, 1080, 1350))  # blurred, darkened copy as side fill
        bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(0.35)
        bg.paste(im, ((1080 - w) // 2, 0))
        out = os.path.join(ROOT, "media", slug, f"{slug}-meta-{k}.jpg")
        bg.save(out, quality=90); print(out)
