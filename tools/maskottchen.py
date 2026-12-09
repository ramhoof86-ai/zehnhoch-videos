#!/usr/bin/env python3
"""Okto, das Zehnhoch-Maskottchen (eigener Oktopus, per Code gezeichnet).
Aufruf als Modul: draw_okto(img, cx, cy, size, mood="happy", t=0.0)  (t = Zeit in s fuer das Wippen der Arme)
mood: happy, surprised, thinking.  Vorschau: python3 tools/maskottchen.py out.png"""
import math, sys
from PIL import Image, ImageDraw, ImageFont
import os

BODY = (244, 114, 182); BODY_D = (205, 80, 150); BELLY = (255, 190, 225)
WHITE = (250, 250, 255); INK = (12, 20, 42); AMBER = (255, 183, 51); CHEEK = (255, 140, 170)

def _blob(d, p, r, fill):
    d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=fill)

def draw_okto(img, cx, cy, size, mood="happy", t=0.0):
    S = 4  # Supersampling
    n = int(size * 1.25); nh = int(size * 1.45)
    big = Image.new("RGBA", (n * S, nh * S), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
    u = size * S / 100.0          # 1 Einheit = size/100
    ox, oy = n * S / 2, nh * S / 2 - 26 * u   # Mittelpunkt des Kopfes
    # Arme (8)
    for i in range(8):
        a = math.pi * (0.08 + 0.84 * i / 7)          # Faecher unten
        sway = math.sin(t * 2.2 + i * 0.9) * 5 * u
        x0, y0 = ox + math.cos(a) * -26 * u, oy + 30 * u
        L = (36 + 6 * abs(math.cos(a * 1.0))) * u
        for k in range(60):
            s = k / 59
            px = x0 + (math.cos(a) * -1) * 0 + (i - 3.5) * 8.6 * u * s + sway * s * s
            py = y0 + L * s * 1.25 + math.sin(s * 3.1 + i) * 2 * u
            px += math.sin(s * 5 + i * 1.3 + t * 2.2) * 3 * u * s
            _blob(d, (px, py), (7.2 - 5.2 * s) * u, BODY_D if i % 2 else BODY)
    # Kopf
    d.ellipse((ox - 36 * u, oy - 40 * u, ox + 36 * u, oy + 36 * u), fill=BODY)
    d.ellipse((ox - 30 * u, oy - 10 * u, ox + 30 * u, oy + 34 * u), fill=BELLY)
    d.ellipse((ox - 36 * u, oy - 40 * u, ox + 36 * u, oy + 36 * u), outline=BODY_D, width=int(1.6 * u))
    # Abzeichen "10" (Marke)
    d.rounded_rectangle((ox - 11 * u, oy - 34 * u, ox + 11 * u, oy - 20 * u), int(4 * u), fill=INK)
    fnt = None
    for fp in ("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(fp): fnt = ImageFont.truetype(fp, int(11 * u)); break
    d.text((ox, oy - 27 * u), "10", fill=AMBER, font=fnt, anchor="mm")
    # Augen
    er = (13 if mood == "surprised" else 11) * u
    for sx in (-1, 1):
        ex, ey = ox + sx * 16 * u, oy - 2 * u
        _blob(d, (ex, ey), er, WHITE)
        d.ellipse((ex - er, ey - er, ex + er, ey + er), outline=INK, width=int(1.4 * u))
        pdx = 3 * u * sx * (0.4 if mood == "thinking" else 0.0) + (3 * u if mood == "thinking" else 0)
        pdy = -3 * u if mood == "thinking" else 0
        _blob(d, (ex + pdx, ey + pdy), (6.5 if mood != "surprised" else 4.5) * u, INK)
        _blob(d, (ex + pdx + 2 * u, ey + pdy - 2.5 * u), 2.2 * u, WHITE)
    # Wangen
    for sx in (-1, 1): _blob(d, (ox + sx * 26 * u, oy + 12 * u), 4.5 * u, CHEEK)
    # Mund
    if mood == "surprised":
        d.ellipse((ox - 5 * u, oy + 14 * u, ox + 5 * u, oy + 26 * u), fill=INK)
    elif mood == "thinking":
        d.line((ox - 7 * u, oy + 19 * u, ox + 7 * u, oy + 17 * u), fill=INK, width=int(2 * u))
    else:
        d.arc((ox - 10 * u, oy + 8 * u, ox + 10 * u, oy + 24 * u), 15, 165, fill=INK, width=int(2.4 * u))
    # Brille (Gelehrter) nur bei thinking: kleine Lupe
    if mood == "thinking":
        d.ellipse((ox + 24 * u, oy + 12 * u, ox + 44 * u, oy + 32 * u), outline=AMBER, width=int(2.5 * u))
        d.line((ox + 40 * u, oy + 30 * u, ox + 50 * u, oy + 42 * u), fill=AMBER, width=int(3 * u))
    sm = big.resize((n, nh), Image.LANCZOS)
    img.paste(sm, (int(cx - n / 2), int(cy - nh * 0.42)), sm)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "okto.png"
    W = 1500; im = Image.new("RGB", (W, 560), (12, 20, 42))
    for i, m in enumerate(["happy", "surprised", "thinking"]):
        draw_okto(im, 250 + i * 500, 290, 340, m, t=i * 0.7)
    im.save(out)
