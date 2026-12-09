#!/usr/bin/env python3
"""Okto, das Zehnhoch-Maskottchen (eigener Oktopus, per Code gezeichnet, mit Farbverlaeufen).
draw_okto(img, cx, cy, size, mood="happy", t=0.0)   mood: happy, surprised, thinking; t = Zeit (Wippen der Arme)
Die "10" leuchtet wie ein biolumineszentes Muster auf dem Mantel. Vorschau: python3 tools/maskottchen.py out.png"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VIOLET = (120, 70, 215); PINK = (244, 100, 160); CORAL = (255, 140, 130); LIGHT = (255, 215, 232)
AMBER = (255, 190, 60); HOT = (255, 120, 170); INK = (18, 14, 40); CREAM = (255, 244, 225); GOLD = (255, 176, 40)
S = 3

def _lerp(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))

def _vgrad(w, h, stops):
    """senkrechter Farbverlauf, stops = [(pos0..1, (r,g,b)), ...]"""
    ys = np.linspace(0, 1, h)[:, None]
    out = np.zeros((h, w, 3), dtype=np.float32)
    for c in range(3):
        out[:, :, c] = np.interp(ys, [p for p, _ in stops], [col[c] for _, col in stops])
    return Image.fromarray(out.astype(np.uint8), "RGB")

def _paste_grad(layer, mask, box, stops):
    x0, y0, x1, y1 = [int(v) for v in box]
    g = _vgrad(max(1, x1 - x0), max(1, y1 - y0), stops)
    layer.paste(g, (x0, y0), mask.crop((x0, y0, x1, y1)))

def _font(sz):
    for fp in ("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(fp): return ImageFont.truetype(fp, sz)
    return ImageFont.load_default()

def _tentacle(d, x0, y0, u, i, t, side, scale=1.0):
    """ein Arm: konisch, Verlauf Koralle -> Violett, Saugnaepfe, eingerolltes Ende"""
    th = math.pi / 2 + (i - 3.5) * 0.22          # Startrichtung (nach unten, faechernd)
    L = (56 + 10 * abs(i - 3.5) / 3.5) * u * scale
    n = 110; ds = L / n
    x, y = x0, y0
    pts = []
    curl_dir = -1 if i >= 4 else 1
    for k in range(n):
        s = k / (n - 1)
        wave = math.sin(s * 4.2 + i * 1.1 + t * 2.0) * 0.30 * (1 - s * 0.5)
        curl = (max(0, s - 0.58) / 0.42) ** 1.5 * 3.4 * curl_dir
        ang = th + wave + curl
        x += math.cos(ang) * ds; y += math.sin(ang) * ds
        r = (8.2 * (1 - s) ** 0.85 + 1.2) * u
        pts.append((x, y, r, ang, s))
    for (px, py, r, ang, s) in pts:
        col = _lerp(CORAL, VIOLET, min(1, s * 1.15))
        d.ellipse((px - r, py - r, px + r, py + r), fill=tuple(int(c) for c in col))
    for j, (px, py, r, ang, s) in enumerate(pts):          # Saugnaepfe (Unterseite, sichtbar bei den aeusseren Armen)
        if 0.10 < s < 0.86 and j % 7 == 0:
            nx, ny = -math.sin(ang), math.cos(ang)
            sd = side * (1 if i % 2 else -1)
            cx_, cy_ = px + nx * r * 0.45 * sd, py + ny * r * 0.45 * sd
            rr = r * 0.42
            d.ellipse((cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr), fill=LIGHT)
            d.ellipse((cx_ - rr * 0.5, cy_ - rr * 0.5, cx_ + rr * 0.5, cy_ + rr * 0.5), fill=(255, 170, 200))

def draw_okto(img, cx, cy, size, mood="happy", t=0.0):
    n = int(size * 1.3); nh = int(size * 1.6)
    W, H = n * S, nh * S
    u = size * S / 100.0
    ox, oy = W / 2, H * 0.40                      # Mitte des Mantels
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    # Arme (hinten)
    for i in (0, 7, 1, 6, 2, 5, 3, 4):
        _tentacle(d, ox + (i - 3.5) * 8.0 * u, oy + 26 * u, u, i, t, 1)
    # Mantel (hohe Kuppel) mit Verlauf
    mant = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mant)
    mx0, my0, mx1, my1 = ox - 31 * u, oy - 52 * u, ox + 31 * u, oy + 18 * u
    md.ellipse((mx0, my0, mx1, my1), fill=255)
    _paste_grad(layer, mant, (mx0, my0, mx1, my1), [(0, VIOLET), (0.55, PINK), (1, CORAL)])
    # Haut-Flecken
    rng = np.random.RandomState(7)
    for _ in range(26):
        a = rng.rand() * 2 * math.pi; r_ = rng.rand() ** 0.6 * 27 * u
        px, py = ox + math.cos(a) * r_, oy - 17 * u + math.sin(a) * r_ * 1.15
        rr = (0.6 + rng.rand() * 1.1) * u
        if mant.getpixel((int(px), int(py))) > 200 and not (abs(px - ox) < 24 * u and oy - 46 * u < py < oy - 8 * u):
            d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=(190, 80, 170, 255))
    # Glanzlicht
    hl = Image.new("L", (W, H), 0); ImageDraw.Draw(hl).ellipse((ox - 24 * u, oy - 46 * u, ox - 6 * u, oy - 30 * u), fill=110)
    hl = hl.filter(ImageFilter.GaussianBlur(3 * u))
    white = Image.new("RGBA", (W, H), (255, 255, 255, 255)); layer.paste(white, (0, 0), Image.composite(hl, Image.new("L", (W, H), 0), mant))
    # leuchtende "10": Verlauf Bernstein -> Pink, mit Schein, geschwungen auf dem Mantel
    tl = Image.new("L", (W, H), 0); td = ImageDraw.Draw(tl)
    td.text((ox, oy - 27 * u), "10", font=_font(int(25 * u)), fill=255, anchor="mm")
    glow = tl.filter(ImageFilter.GaussianBlur(3.2 * u))
    gl = Image.new("RGBA", (W, H), AMBER + (255,)); layer.paste(gl, (0, 0), glow.point(lambda v: int(v * 0.75)))
    _paste_grad(layer, tl, (ox - 22 * u, oy - 44 * u, ox + 22 * u, oy - 10 * u), [(0, (255, 235, 120)), (0.5, AMBER), (1, HOT)])
    # Gesichtszone (breiter, heller) und Augen
    face = Image.new("L", (W, H), 0); ImageDraw.Draw(face).ellipse((ox - 38 * u, oy - 9 * u, ox + 38 * u, oy + 33 * u), fill=255)
    _paste_grad(layer, face, (ox - 38 * u, oy - 9 * u, ox + 38 * u, oy + 33 * u), [(0, PINK), (1, CORAL)])
    d.ellipse((ox - 38 * u, oy - 9 * u, ox + 38 * u, oy + 33 * u), outline=(190, 70, 130, 255), width=int(1.2 * u))
    big = 1.18 if mood == "surprised" else 1.0
    for sx in (-1, 1):
        ex, ey = ox + sx * 18 * u, oy + 9 * u
        w_, h_ = 13.5 * u * big, 13 * u * big
        d.ellipse((ex - w_, ey - h_, ex + w_, ey + h_), fill=CREAM, outline=(120, 40, 100, 255), width=int(1.3 * u))
        iw, ih = 9.6 * u * big, 9.6 * u * big
        look = 2.2 * u * sx * 0 + (3 * u if mood == "thinking" else 0)
        liy = -2.5 * u if mood == "thinking" else 0
        d.ellipse((ex - iw + look, ey - ih + liy, ex + iw + look, ey + ih + liy), fill=GOLD)
        d.ellipse((ex - iw * 0.62 + look, ey - ih * 0.62 + liy, ex + iw * 0.62 + look, ey + ih * 0.62 + liy), fill=(255, 205, 90))
        ph = (3.4 if mood == "surprised" else 2.9) * u; pw = (6.8 if mood == "surprised" else 7.4) * u   # waagerechte Pupille wie beim Oktopus
        d.rounded_rectangle((ex - pw + look, ey - ph + liy, ex + pw + look, ey + ph + liy), int(ph), fill=INK)
        d.ellipse((ex - 5 * u + look, ey - 6.5 * u + liy, ex - 1.5 * u + look, ey - 3 * u + liy), fill=(255, 255, 255, 255))
        # Oberlid (Kappe oben auf dem Auge)
        if mood != "surprised":
            cut = ey - h_ + 2 * h_ * (0.05 if mood == 'happy' else 0.16)
            lm = Image.new("L", (W, H), 0); ld = ImageDraw.Draw(lm)
            ld.ellipse((ex - w_, ey - h_, ex + w_, ey + h_), fill=255); ld.rectangle((0, cut, W, H), fill=0)
            lc = Image.new("RGBA", (W, H), _lerp(PINK, CORAL, 0.35) + (255,)); layer.paste(lc, (0, 0), lm)
            d.line((ex - w_ * 0.95, cut, ex + w_ * 0.95, cut), fill=(150, 50, 110, 255), width=int(1.4 * u))
    for sx in (-1, 1):                              # Wangen
        d.ellipse((ox + sx * 29 * u - 4.4 * u, oy + 18 * u - 3 * u, ox + sx * 29 * u + 4.4 * u, oy + 18 * u + 3 * u), fill=(255, 150, 170, 150))
    # Mund
    if mood == "surprised":
        d.ellipse((ox - 4.5 * u, oy + 19 * u, ox + 4.5 * u, oy + 29 * u), fill=INK + (255,))
    elif mood == "thinking":
        d.line((ox - 6 * u, oy + 24 * u, ox + 6 * u, oy + 22.5 * u), fill=INK + (255,), width=int(2 * u))
    else:
        d.arc((ox - 9 * u, oy + 17 * u, ox + 9 * u, oy + 29 * u), 20, 160, fill=INK + (255,), width=int(2.3 * u))
    if mood == "thinking":                          # Lupe, von einem Arm gehalten
        d.ellipse((ox + 30 * u, oy + 14 * u, ox + 52 * u, oy + 36 * u), fill=(200, 230, 255, 255), outline=AMBER + (255,), width=int(2.8 * u))
        d.ellipse((ox + 32 * u, oy + 16 * u, ox + 50 * u, oy + 34 * u), fill=(200, 230, 255, 255))
        d.line((ox + 47 * u, oy + 33 * u, ox + 56 * u, oy + 45 * u), fill=AMBER + (255,), width=int(3.4 * u))
    sm = layer.resize((n, nh), Image.LANCZOS)
    img.paste(sm, (int(cx - n / 2), int(cy - nh * 0.40)), sm)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "okto.png"
    Wd = 1650; im = Image.new("RGB", (Wd, 640), (12, 20, 42))
    for i, m in enumerate(["happy", "surprised", "thinking"]):
        draw_okto(im, 280 + i * 550, 250, 400, m, t=i * 0.8)
    im.save(out)
