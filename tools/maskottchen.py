#!/usr/bin/env python3
"""Okto, das Zehnhoch-Maskottchen: ein vereinfachter, realistisch gebauter Oktopus (flache Farbverlaeufe, ohne Kindchenschema).
Die "10" besteht aus leuchtenden Punkten auf dem Mantel (wie die Leuchtringe beim Blauring-Oktopus).
draw_okto(img, cx, cy, size, mood="calm", t=0.0)   mood: calm, alert, focus;  t = Zeit (s) fuer das Schwingen der Arme
Vorschau: python3 tools/maskottchen.py out.png"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 3
def _lerp(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def _grad(stops, k):
    k = max(0.0, min(1.0, k))
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        if k <= p1: return _lerp(c0, c1, (k - p0) / (p1 - p0) if p1 > p0 else 0)
    return stops[-1][1]
def _vgrad(w, h, stops):
    ys = np.linspace(0, 1, h)[:, None]; out = np.zeros((h, w, 3), np.float32)
    for c in range(3): out[:, :, c] = np.interp(ys, [p for p, _ in stops], [col[c] for _, col in stops])
    return Image.fromarray(out.astype(np.uint8), "RGB")
def _font(sz):
    for fp in ("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(fp): return ImageFont.truetype(fp, sz)
    return ImageFont.load_default()

SKIN = [(0, (78, 36, 104)), (0.45, (158, 52, 96)), (1, (226, 104, 92))]       # Mantel: Dunkelviolett -> Burgund -> Koralle
ARM  = [(0, (140, 44, 90)), (0.5, (196, 78, 94)), (1, (240, 150, 120))]       # Arme: Basis dunkel, Spitze hell
SUCK = (252, 214, 196); SUCK_D = (214, 120, 118)
GLOW = (255, 196, 70); GLOW_L = (255, 238, 170); IRIS = (232, 160, 40); INK = (14, 10, 28); SCL = (238, 226, 200)

def _arm(layer, d, x0, y0, u, i, t):
    side = -1 if i < 4 else 1                       # links / rechts
    k4 = abs(i - 3.5) / 3.5                         # 0 innen .. 1 aussen
    th0 = math.pi / 2 - side * (0.20 + 0.95 * k4)    # Startrichtung: nach unten, aussen flacher
    L = (74 + 26 * k4) * u
    n = 130; ds = L / n; x, y = x0, y0
    pts = []
    ph = i * 1.3
    for k in range(n):
        s = k / (n - 1)
        sway = math.sin(s * 3.4 + ph + t * 1.7) * 0.42 * (0.3 + s)
        back = side * (0.55 * k4) * (s ** 0.8)                    # aussen: Bogen nach unten/innen zurueck
        curl = ((max(0, s - 0.62) / 0.38) ** 1.7) * (2.6 + 0.5 * k4) * (-side)
        ang = th0 + sway + back + curl
        x += math.cos(ang) * ds; y += math.sin(ang) * ds
        r = (8.4 * (1 - s) ** 0.9 + 1.0) * u
        pts.append((x, y, r, ang, s))
    for (px, py, r, ang, s) in pts:                                     # Koerper des Arms
        c = _grad(ARM, s)
        d.ellipse((px - r, py - r, px + r, py + r), fill=c + (255,))
    for j, (px, py, r, ang, s) in enumerate(pts):                       # Saugnaepfe, zwei Reihen, zur Spitze kleiner
        if 0.07 < s < 0.93 and j % 5 == 0:
            nx, ny = -math.sin(ang) * (-side), math.cos(ang) * (-side)  # Innenseite der Kruemmung
            for off in (0.32, 0.72):
                cx_, cy_ = px + nx * r * off, py + ny * r * off
                rr = r * 0.26
                d.ellipse((cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr), fill=SUCK + (255,))
    return pts

def okto_sprite(size, mood="calm", t=0.0):
    """liefert Okto als RGBA-Bild (Breite 2.5*size, Hoehe 2*size); Kopfmitte bei 37 % der Hoehe"""
    n = int(size * 2.5); nh = int(size * 2.0); W, H = n * S, nh * S
    u = size * S / 100.0; ox, oy = W / 2, H * 0.37
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    # Arme (hintere zuerst)
    for i in (0, 7, 1, 6, 2, 5, 3, 4):
        _arm(layer, d, ox + (i - 3.5) * 6.2 * u, oy + 20 * u, u, i, t)
    d.ellipse((ox - 24 * u, oy + 12 * u, ox + 24 * u, oy + 36 * u), fill=(170, 60, 94, 255))   # Ansatz der Arme
    # Mantel: Dunkelviolett -> Burgund -> Koralle
ARM  = [(0, (140, 44, 90)), (0.5, (196, 78, 94)), (1, (240, 150, 120))]       # Arme: Basis dunkel, Spitze hell
SUCK = (252, 214, 196); SUCK_D = (214, 120, 118)
GLOW = (255, 196, 70); GLOW_L = (255, 238, 170); IRIS = (232, 160, 40); INK = (14, 10, 28); SCL = (238, 226, 200)

def _arm(layer, d, x0, y0, u, i, t):
    side = -1 if i < 4 else 1                       # links / rechts
    k4 = abs(i - 3.5) / 3.5                         # 0 innen .. 1 aussen
    th0 = math.pi / 2 - side * (0.20 + 0.95 * k4)    # Startrichtung: nach unten, aussen flacher
    L = (74 + 26 * k4) * u
    n = 130; ds = L / n; x, y = x0, y0
    pts = []
    ph = i * 1.3
    for k in range(n):
        s = k / (n - 1)
        sway = math.sin(s * 3.4 + ph + t * 1.7) * 0.42 * (0.3 + s)
        back = side * (0.55 * k4) * (s ** 0.8)                    # aussen: Bogen nach unten/innen zurueck
        curl = ((max(0, s - 0.62) / 0.38) ** 1.7) * (2.6 + 0.5 * k4) * (-side)
        ang = th0 + sway + back + curl
        x += math.cos(ang) * ds; y += math.sin(ang) * ds
        r = (8.4 * (1 - s) ** 0.9 + 1.0) * u
        pts.append((x, y, r, ang, s))
    for (px, py, r, ang, s) in pts:                                     # Koerper des Arms
        c = _grad(ARM, s)
        d.ellipse((px - r, py - r, px + r, py + r), fill=c + (255,))
    for j, (px, py, r, ang, s) in enumerate(pts):                       # Saugnaepfe, zwei Reihen, zur Spitze kleiner
        if 0.07 < s < 0.93 and j % 5 == 0:
            nx, ny = -math.sin(ang) * (-side), math.cos(ang) * (-side)  # Innenseite der Kruemmung
            for off in (0.32, 0.72):
                cx_, cy_ = px + nx * r * off, py + ny * r * off
                rr = r * 0.26
                d.ellipse((cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr), fill=SUCK + (255,))
    return pts

def okto_sprite(size, mood="calm", t=0.0):
    """liefert Okto als RGBA-Bild (Breite 2.5*size, Hoehe 2*size); Kopfmitte bei 37 % der Hoehe"""
    n = int(size * 2.5); nh = int(size * 2.0); W, H = n * S, nh * S
    u = size * S / 100.0; ox, oy = W / 2, H * 0.37
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    # Arme (hintere zuerst)
    for i in (0, 7, 1, 6, 2, 5, 3, 4):
        _arm(layer, d, ox + (i - 3.5) * 6.2 * u, oy + 20 * u, u, i, t)
    # Schwimmhaut zwischen den Armen (dunkler Verlauf am Ansatz)
    web = Image.new("L", (W, H), 0); wd = ImageDraw.Draw(web)
    wd.polygon([(ox - 31 * u, oy + 18 * u), (ox + 31 * u, oy + 18 * u), (ox + 20 * u, oy + 46 * u), (ox - 20 * u, oy + 46 * u)], fill=255)
    wl = Image.new("RGBA", (W, H), (120, 40, 90, 255)); layer.paste(wl, (0, 0), web.filter(ImageFilter.GaussianBlur(2 * u)))
    # Mantel: Kuppel, leicht nach hinten geneigt (asymmetrisch)
    mant = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mant)
    md.ellipse((ox - 30 * u, oy - 64 * u, ox + 30 * u, oy + 6 * u), fill=255)                # Kuppel
    md.polygon([(ox - 26 * u, oy - 10 * u), (ox + 26 * u, oy - 10 * u), (ox + 22 * u, oy + 20 * u), (ox - 22 * u, oy + 20 * u)], fill=255)  # Uebergang zum Kopf
    mbox = (int(ox - 31 * u), int(oy - 65 * u), int(ox + 31 * u), int(oy + 21 * u))
    g = _vgrad(mbox[2] - mbox[0], mbox[3] - mbox[1], SKIN); layer.paste(g, mbox[:2], mant.crop(mbox))
    # Haut: feine Papillen
    rng = np.random.RandomState(11)
    for _ in range(70):
        a = rng.rand() * 2 * math.pi; r_ = rng.rand() ** 0.7 * 28 * u
        px, py = ox + math.cos(a) * r_, oy - 28 * u + math.sin(a) * r_ * 1.2
        if mant.getpixel((int(px), int(py))) > 200 and not (abs(px - ox) < 27 * u and oy - 56 * u < py < oy - 12 * u):
            rr = (0.5 + rng.rand() * 0.8) * u; c = _lerp((120, 40, 100), (230, 120, 110), py / H * 2)
            d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=c + (150,))
    # Randlicht links oben
    rim = Image.new("L", (W, H), 0); ImageDraw.Draw(rim).ellipse((ox - 30 * u, oy - 64 * u, ox + 30 * u, oy + 6 * u), outline=90, width=int(2.2 * u))
    rim = rim.filter(ImageFilter.GaussianBlur(1.6 * u)); rmask = Image.composite(rim, Image.new("L", (W, H), 0), mant)
    layer.paste(Image.new("RGBA", (W, H), (255, 190, 200, 255)), (0, 0), rmask.point(lambda v: int(v * 0.7)))
    # Kopf unter dem Mantel mit Augenwuelsten
    head = Image.new("L", (W, H), 0); ImageDraw.Draw(head).ellipse((ox - 33 * u, oy - 8 * u, ox + 33 * u, oy + 30 * u), fill=255)
    hbox = (int(ox - 34 * u), int(oy - 9 * u), int(ox + 34 * u), int(oy + 31 * u))
    layer.paste(_vgrad(hbox[2] - hbox[0], hbox[3] - hbox[1], [(0, (168, 56, 98)), (1, (222, 100, 96))]), hbox[:2], head.crop(hbox))
    # "10" aus leuchtenden Punkten (biolumineszent)
    tm = Image.new("L", (W, H), 0); ImageDraw.Draw(tm).text((ox, oy - 34 * u), "10", font=_font(int(34 * u)), fill=255, anchor="mm")
    arr = np.array(tm); step = max(2, int(2.3 * u)); dots = []
    for yy in range(0, H, step):
        for xx in range(0, W, step):
            if arr[yy, xx] > 128: dots.append((xx, yy))
    gl = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(gl)
    for (xx, yy) in dots: gd.ellipse((xx - 1.3 * u, yy - 1.3 * u, xx + 1.3 * u, yy + 1.3 * u), fill=255)
    halo = gl.filter(ImageFilter.GaussianBlur(3.4 * u))
    layer.paste(Image.new("RGBA", (W, H), GLOW + (255,)), (0, 0), halo.point(lambda v: int(v * 0.8)))
    for (xx, yy) in dots:
        c = _lerp(GLOW_L, GLOW, (yy - (oy - 52 * u)) / (30 * u))
        d.ellipse((xx - 0.85 * u, yy - 0.85 * u, xx + 0.85 * u, yy + 0.85 * u), fill=c + (255,))
    # Augen: seitlich am Kopf, waagerechte Pupille
    wide = 1.0 if mood != "alert" else 1.12
    for sx in (-1, 1):
        ex, ey = ox + sx * 21 * u, oy + 6 * u
        bump = Image.new("L", (W, H), 0); ImageDraw.Draw(bump).ellipse((ex - 14 * u, ey - 12 * u, ex + 14 * u, ey + 12 * u), fill=255)
        layer.paste(Image.new("RGBA", (W, H), (120, 36, 84, 255)), (0, 0), bump.filter(ImageFilter.GaussianBlur(0.8 * u)))
        w_, h_ = 10.5 * u * wide, 9.2 * u * wide
        d.ellipse((ex - w_, ey - h_, ex + w_, ey + h_), fill=IRIS + (255,))
        d.ellipse((ex - w_ * 0.78, ey - h_ * 0.78, ex + w_ * 0.78, ey + h_ * 0.78), fill=(246, 190, 70, 255))
        lx = (2.2 * u * (1 if mood == "focus" else 0)) * (1 if sx > 0 else 1)
        ph = (4.2 if mood == "alert" else 2.7) * u; pw = (7.2 if mood == "alert" else 8.4) * u
        d.rounded_rectangle((ex - pw + lx, ey - ph, ex + pw + lx, ey + ph), int(ph * 0.9), fill=INK + (255,))
        d.ellipse((ex - 6.2 * u, ey - 6.2 * u, ex - 2.4 * u, ey - 2.6 * u), fill=(255, 255, 255, 235))
        d.arc((ex - w_, ey - h_, ex + w_, ey + h_), 0, 360, fill=(70, 20, 60, 255), width=int(1.3 * u))
        lid = 0.22 if mood == "calm" else (0.30 if mood == "focus" else 0.06)         # oberes Lid
        cut = ey - h_ + 2 * h_ * lid
        lm = Image.new("L", (W, H), 0); ld = ImageDraw.Draw(lm)
        ld.ellipse((ex - w_ - u, ey - h_ - u, ex + w_ + u, ey + h_ + u), fill=255); ld.rectangle((0, cut, W, H), fill=0)
        layer.paste(Image.new("RGBA", (W, H), (150, 46, 92, 255)), (0, 0), lm)
        d.line((ex - w_, cut, ex + w_, cut), fill=(92, 26, 70, 255), width=int(1.2 * u))
    return layer.resize((n, nh), Image.LANCZOS)

def draw_okto(img, cx, cy, size, mood="calm", t=0.0):
    sm = okto_sprite(size, mood, t); n, nh = sm.size
    img.paste(sm, (int(cx - n / 2), int(cy - nh * 0.37)), sm)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "okto.png"
    im = Image.new("RGB", (2100, 900), (12, 20, 42))
    for i, m in enumerate(["calm", "alert", "focus"]):
        draw_okto(im, 350 + i * 700, 330, 340, m, t=i * 0.9)
    im.save(out)
