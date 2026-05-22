#!/usr/bin/env python3
"""Generate placeholder Play Store feature and promo graphics."""
from PIL import Image, ImageDraw, ImageFont
import os

out_dir = os.path.dirname(__file__)

specs = [
    (1024, 500, 'feature_graphic_1024x500.png'),
    (1024, 500, 'promo_graphic_1024x500.png'),
    (3840, 1200, 'feature_graphic_3840x1200.png')
]

bg = (5, 10, 24)
accent = (36, 233, 255)
text_color = (232, 246, 255)

def make(size, fname):
    w, h = size
    img = Image.new('RGB', (w, h), bg)
    draw = ImageDraw.Draw(img)
    # center rectangle
    rect_w = int(w * 0.9)
    rect_h = int(h * 0.75)
    rx = (w - rect_w)//2
    ry = (h - rect_h)//2
    draw.rectangle([rx, ry, rx+rect_w, ry+rect_h], fill=(36,233,255,30))
    try:
        font = ImageFont.truetype('arial.ttf', size=max(24, w//20))
    except Exception:
        font = ImageFont.load_default()
    title = 'Lumina Runner'
    bbox = draw.textbbox((0,0), title, font=font)
    tw = bbox[2]-bbox[0]
    draw.text(((w-tw)/2, ry + rect_h/2 - 20), title, font=font, fill=text_color)
    out = os.path.join(out_dir, fname)
    img.save(out, 'PNG')
    print('Wrote', out)

def main():
    for s in specs:
        make((s[0], s[1]), s[2])

if __name__ == '__main__':
    main()
