#!/usr/bin/env python3
"""Generate placeholder Play Store screenshots using Pillow.

This script creates simple branded PNGs for use as placeholders. For real releases, replace these with actual device screenshots.
"""
from PIL import Image, ImageDraw, ImageFont
import os

out_dir = os.path.dirname(__file__)

sizes = [
    (1080, 1920),
    (720, 1280),
    (1242, 2688),
]

bg_color = (5, 10, 24)
accent = (36, 233, 255)
text_color = (232, 246, 255)

def make_image(size, index):
    img = Image.new('RGB', size, bg_color)
    draw = ImageDraw.Draw(img)
    w, h = size
    # Draw a translucent accent rectangle
    rect_w = int(w * 0.8)
    rect_h = int(h * 0.5)
    rect_x = (w - rect_w)//2
    rect_y = (h - rect_h)//2
    draw.rectangle([rect_x, rect_y, rect_x+rect_w, rect_y+rect_h], fill=(36,233,255,30))
    # Text
    try:
        font = ImageFont.truetype('arial.ttf', size=max(24, w//18))
    except Exception:
        font = ImageFont.load_default()
    title = 'Lumina Runner'
    subtitle = f'Placeholder screenshot {index+1} ({w}x{h})'
    # Use textbbox for accurate sizing across Pillow versions
    bbox = draw.textbbox((0, 0), title, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((w-tw)/2, rect_y+24), title, font=font, fill=text_color)
    sbbox = draw.textbbox((0, 0), subtitle, font=font)
    stw = sbbox[2] - sbbox[0]
    sth = sbbox[3] - sbbox[1]
    draw.text(((w-stw)/2, rect_y+24+th+12), subtitle, font=font, fill=text_color)
    return img

def main():
    for i, s in enumerate(sizes):
        img = make_image(s, i)
        fname = os.path.join(out_dir, f'screenshot_{s[0]}x{s[1]}.png')
        img.save(fname, 'PNG')
        print('Wrote', fname)

if __name__ == '__main__':
    main()
