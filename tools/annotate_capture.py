"""Annotate benchmark screenshots with numbered (+)/(-) markers and a legend panel.

Usage:
    pip install pillow
    python tools/annotate_capture.py images/benchmark/annotations.json

For each tool in the JSON file, the script reads the raw screenshot in `src`,
blurs the areas listed in `blur` (names, grades of other people), draws one
numbered marker per note at (x, y) given as fractions of the image size
(0,0 = top left, 1,1 = bottom right), and writes `out` with a legend on the right.
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

GREEN, CORAL, INK, MUTED, BG = (31, 127, 84), (255, 122, 89), (22, 27, 43), (95, 102, 123), (250, 248, 243)

def font(size, bold=False):
    for name in (["DejaVuSans-Bold.ttf", "Arial Bold.ttf", "arialbd.ttf"] if bold else ["DejaVuSans.ttf", "Arial.ttf", "arial.ttf"]):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()

def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + [cur]

def annotate(spec, base):
    im = Image.open(os.path.join(base, spec["src"])).convert("RGB")
    max_w = 1400
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)))
    W, H = im.size
    for x0, y0, x1, y1 in spec.get("blur", []):
        box = (int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))
        im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(14)), box)
    d = ImageDraw.Draw(im)
    r = max(16, W // 55)
    for i, n in enumerate(spec["notes"], 1):
        cx, cy = int(n["x"] * W), int(n["y"] * H)
        col = GREEN if n["sign"] == "+" else CORAL
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline="white", width=3)
        f = font(int(r * 1.1), True)
        d.text((cx, cy), str(i), fill="white", font=f, anchor="mm")
    panel_w = 520
    out = Image.new("RGB", (W + panel_w, max(H, 400)), BG)
    out.paste(im, (0, 0))
    d = ImageDraw.Draw(out)
    x, y = W + 32, 32
    d.text((x, y), spec["title"], fill=INK, font=font(24, True)); y += 42
    d.text((x, y), spec.get("subtitle", ""), fill=MUTED, font=font(17)); y += 40
    fb = font(18)
    for i, n in enumerate(spec["notes"], 1):
        col = GREEN if n["sign"] == "+" else CORAL
        d.ellipse((x, y, x + 30, y + 30), fill=col)
        d.text((x + 15, y + 15), str(i), fill="white", font=font(16, True), anchor="mm")
        tag = "[+] " if n["sign"] == "+" else "[-] "
        for k, line in enumerate(wrap(d, tag + n["text"], fb, panel_w - 90)):
            d.text((x + 44, y + 4 + k * 25), line, fill=INK, font=fb)
        y += max(40, 25 * len(wrap(d, tag + n["text"], fb, panel_w - 90)) + 16)
    d.text((x, out.height - 40), "[+] strength   [-] gap   B1-B5: benchmark dimensions", fill=MUTED, font=font(15))
    path = os.path.join(base, spec["out"])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    out.save(path, optimize=True)
    return path

if __name__ == "__main__":
    cfg_path = sys.argv[1]
    base = os.path.abspath(os.path.join(os.path.dirname(cfg_path), "..", ".."))
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    for key, spec in cfg.items():
        src = os.path.join(base, spec["src"])
        if not os.path.exists(src):
            print(f"skip {key}: missing {spec['src']}")
            continue
        print("wrote", annotate(spec, base))
