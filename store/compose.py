"""Snap Store banner (2160x720) + framed screenshots for Checksum Checker.

    python3 compose.py SHOTS_DIR OUT_DIR
SHOTS_DIR holds capture.py's output (real app window grabs at 2x scale).
Writes OUT_DIR/banner.png and OUT_DIR/screenshots/{1-generate,2-verify-ok,3-verify-fail,4-start}.png.
Needs Pillow + Ubuntu Sans/Mono fonts (run in devbox).
"""
import os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SANS = "/usr/share/fonts/truetype/ubuntu/UbuntuSans[wdth,wght].ttf"
MONO = "/usr/share/fonts/truetype/ubuntu/UbuntuMono[wght].ttf"
HERE = os.path.dirname(os.path.abspath(__file__))
ICON = os.path.join(HERE, "..", "snap", "gui", "checksum_checker.png")
shots, out = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(out, "screenshots"), exist_ok=True)

BLUE = (46, 159, 219)

def sans(size, weight):
    f = ImageFont.truetype(SANS, size); f.set_variation_by_name(weight); return f

def gradient(w, h, top, bot):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bot)))
    return im

def framed(grab, width):
    """The app window at `width` px, with a plain light title bar and a soft shadow."""
    g = Image.open(grab).convert("RGB")
    s = width / g.width
    g = g.resize((width, round(g.height * s)), Image.LANCZOS)
    bar = max(36, round(56 * s * 1.2))
    win = Image.new("RGBA", (width, g.height + bar), (0, 0, 0, 0))
    mask = Image.new("L", win.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, win.width - 1, win.height - 1], round(bar * 0.4), fill=255)
    body = Image.new("RGB", win.size, (235, 235, 235))
    d = ImageDraw.Draw(body)
    d.rectangle([0, 0, win.width, bar], fill=(250, 250, 250))
    d.line([(0, bar - 1), (win.width, bar - 1)], fill=(218, 218, 218), width=2)
    d.text((win.width / 2, bar / 2), "Checksum Checker", font=sans(round(bar * 0.42), "Bold"), fill=(50, 50, 50), anchor="mm")
    r = bar * 0.2
    for i, mark in enumerate(("x", "max", "min")):
        cx, cy = win.width - bar * (0.6 + i * 0.72), bar / 2
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(222, 222, 222))
    body.paste(g, (0, bar))
    win.paste(body, (0, 0), mask)
    pad = 60
    shadow = Image.new("RGBA", (win.width + 2 * pad, win.height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([pad, pad + 14, pad + win.width, pad + win.height + 14], round(bar * 0.4), fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(22))
    shadow.alpha_composite(win, (pad, pad))
    return shadow, pad

def hex_rain(im, keep_out, seed, color):
    """Faint columns of hex digits in the background, kept clear of keep_out boxes."""
    d = ImageDraw.Draw(im); f = ImageFont.truetype(MONO, 22); rnd = random.Random(seed)
    for x in range(20, im.width, 34):
        for y in range(10, im.height, 30):
            if any(a <= x <= c and b <= y <= e for a, b, c, e in keep_out) or rnd.random() < 0.8:
                continue
            d.text((x, y), rnd.choice("0123456789abcdef"), font=f, fill=color)

# ---- banner ----
W, H = 2160, 720
bn = gradient(W, H, (12, 36, 64), (16, 74, 118))
hex_rain(bn, [(110, 80, 1130, 600), (1180, 40, 2110, 680)], 3, (24, 58, 92))
d = ImageDraw.Draw(bn)
icon = Image.open(ICON).convert("RGBA").resize((136, 136), Image.LANCZOS)
bn.paste(icon, (146, 112), icon)
tf = sans(92, "Bold")
d.text((310, 222), "Checksum ", font=tf, fill=(255, 255, 255), anchor="ls")
d.text((310 + tf.getlength("Checksum "), 222), "Checker", font=tf, fill=BLUE, anchor="ls")
d.text((146, 360), "Generate and verify file checksums.", font=sans(56, "Medium"), fill=(232, 242, 250), anchor="ls")
d.text((146, 432), "SHA-256, SHA-512, SHA-3, BLAKE2, MD5 and more.", font=sans(42, "Regular"), fill=(170, 200, 224), anchor="ls")
d.text((148, 548), "snap install checksumchecker", font=ImageFont.truetype(MONO, 42), fill=(120, 205, 245), anchor="ls")
win, pad = framed(os.path.join(shots, "banner.png"), 860)
bn.paste(win, (1230 - pad, (H - (win.height - 2 * pad)) // 2 - pad), win)
bn.save(os.path.join(out, "banner.png"), optimize=True)

# ---- screenshots: each app state framed on a calm background ----
for i, (name, src) in enumerate([("1-generate", "generate"), ("2-verify-ok", "verify-ok"),
                                 ("3-verify-fail", "verify-fail"), ("4-start", "empty")], 1):
    sw, sh = 1920, 1200
    bg = gradient(sw, sh, (226, 236, 245), (196, 216, 234))
    win, pad = framed(os.path.join(shots, src + ".png"), 1600)
    bg.paste(win, ((sw - win.width) // 2, (sh - win.height) // 2 + 6), win)
    bg.save(os.path.join(out, "screenshots", name + ".png"), optimize=True)
