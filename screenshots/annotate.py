#!/usr/bin/env python3
"""
Annotate contact-sheet screenshots with highlight rectangles.

Each pick has:
  src: source PNG path (relative to screenshots/)
  out: output PNG path (relative to screenshots/annotated/)
  boxes: list of {bbox: [x1,y1,x2,y2] in 0-1 fractional, label: str, color?: hex}
"""

import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
DEFAULT_COLOR = "#FF6B1A"      # orange
LINE_WIDTH_FRAC = 0.005        # ~5px on a 1000px image
LABEL_BG = (255, 107, 26, 230) # orange w/ alpha
LABEL_FG = (255, 255, 255, 255)


def font(size):
    for path in [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ]:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def annotate(src: Path, out: Path, boxes):
    img = Image.open(src).convert("RGBA")
    W, H = img.size
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    line_w = max(4, int(min(W, H) * LINE_WIDTH_FRAC))
    f_label = font(max(18, int(H * 0.018)))

    for b in boxes:
        x1, y1, x2, y2 = b["bbox"]
        x1, y1, x2, y2 = int(x1 * W), int(y1 * H), int(x2 * W), int(y2 * H)
        color = b.get("color", DEFAULT_COLOR)
        # translucent fill
        fill_rgba = ImageDraw.Image.new
        r = int(color[1:3], 16)
        g = int(color[3:5], 16)
        bl = int(color[5:7], 16)
        draw.rectangle([x1, y1, x2, y2], fill=(r, g, bl, 50), outline=color, width=line_w)
        label = b.get("label")
        if label:
            tw, th = draw.textbbox((0, 0), label, font=f_label)[2:]
            pad = max(6, int(th * 0.4))
            ly = max(0, y1 - th - pad * 2 - 4)
            lx = x1
            draw.rectangle([lx, ly, lx + tw + pad * 2, ly + th + pad * 2], fill=(r, g, bl, 230))
            draw.text((lx + pad, ly + pad), label, font=f_label, fill=(255, 255, 255, 255))

    out.parent.mkdir(parents=True, exist_ok=True)
    Image.alpha_composite(img, overlay).convert("RGB").save(out, "PNG", optimize=True)
    print(f"wrote {out.relative_to(ROOT)}")


def main(config_path):
    cfg = json.loads(Path(config_path).read_text())
    for pick in cfg:
        src = ROOT / pick["src"]
        out = ROOT / "annotated" / pick["out"]
        annotate(src, out, pick["boxes"])


if __name__ == "__main__":
    main(sys.argv[1])
