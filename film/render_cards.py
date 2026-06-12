#!/usr/bin/env python3
# Render NIL title cards as 1920x1080 PNGs: paper ground, ink Fraunces, centered.
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
PAPER = (251, 250, 247)   # #FBFAF7
INK = (26, 26, 24)        # #1A1A18
DIM = (110, 110, 108)
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fraunces.ttf")
OUT = os.path.join(HERE, "cards"); os.makedirs(OUT, exist_ok=True)

def font(size): return ImageFont.truetype(FONT, size)

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def card(name, blocks):
    # blocks: list of (text, size, color, gap_after)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # measure total height
    rendered = []
    for text, size, color, gap in blocks:
        fnt = font(size)
        lines = wrap(d, text, fnt, 1240)
        lh = int(size * 1.28)
        rendered.append((lines, fnt, color, lh, gap))
    total = sum(len(l)*lh + gap for (l, f, c, lh, gap) in rendered) - rendered[-1][4]
    y = (H - total) // 2
    for lines, fnt, color, lh, gap in rendered:
        for ln in lines:
            tw = d.textlength(ln, font=fnt)
            d.text(((W - tw)//2, y), ln, font=fnt, fill=color)
            y += lh
        y += gap
    img.save(os.path.join(OUT, name))
    print("rendered", name)

card("cardA.png", [("I slept well. I did not check by how much.", 64, INK, 0)])
card("cardB.png", [("Nothing here is being measured.", 64, INK, 0)])
card("cardC.png", [("I am tired. I require no further reason.", 64, INK, 0)])
card("cardD.png", [("There is no version of you to optimise.", 58, INK, 28),
                   ("You were already enough before we arrived.", 58, INK, 0)])
card("cardE.png", [("NIL", 88, INK, 40),
                   ("Già abbastanza · Already Enough", 24, DIM, 0)])
