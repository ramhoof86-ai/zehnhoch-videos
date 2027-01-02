#!/usr/bin/env python3
"""Folge 26 (02.01.2027): Warum ist der Himmel blau, aber abends rot? (Bildsystem 2.1)
Aufbau: blauer Himmel mit grosser Sonne wird rot (Raetsel bleibt im Bild) -> Okto leuchtet mit Lampe ins Milchwasser (zweiter Knall:
von der Seite blau, hinten orange) -> kurzer gegen langer Weg (Mittag/Abend) -> zurueck zum blauen Himmel (Schleife)"""
import sys, os, math, random
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Dieser Himmel ist strahlend blau.", "Am Abend ist derselbe Himmel rot.", "Die Sonne hat ihre Farbe nicht gewechselt.",
  "Okto leuchtet mit einer Lampe ins Milchwasser.", "Von der Seite wird es blau, hinten kommt Orange heraus.",
  "Luft streut blaues Licht am stärksten.", "Mittags ist der Weg durch die Luft kurz.", "Abends ist er lang, das Blau geht verloren.",
  "Nur der Weg des Lichts ändert sich.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 3, 5, 8]
ZEIGE = {}
WEISS = (255, 255, 255)

@lru_cache(None)
def okto(ph, gr, mood="alert"): return maskottchen.okto_sprite(gr, mood, ph / 16 * 2 * math.pi / 1.7)
def okt(t, gr, mood="alert"): return okto(int(t * 1.7 / (2 * math.pi) * 16) % 16, gr, mood)
@lru_cache(None)
def strahlen(f1, f2, cy=800):
    im = Image.new("RGB", (W, H), f1); d = ImageDraw.Draw(im)
    for k in range(18):
        a, b = math.radians(k * 20), math.radians(k * 20 + 10)
        d.polygon([(540, cy), (540 + 2200 * math.cos(a), cy + 2200 * math.sin(a)), (540 + 2200 * math.cos(b), cy + 2200 * math.sin(b))], fill=f2)
    raster(im, TINTE, (0, 900, W, H), 10, 30, 60); return im
def mix(a, b, k): return tuple(int(lerp(a[i], b[i], k)) for i in range(3))

@lru_cache(None)
def sonne(r):
    def z(d, s, im):
        c = (r + 60) * s
        for k in range(16):
            a = math.radians(k * 22.5); b = math.radians(k * 22.5 + 9)
            d.polygon([(c + (r + 4) * s * math.cos(a), c + (r + 4) * s * math.sin(a)), (c + (r + 55) * s * math.cos(a + .07), c + (r + 55) * s * math.sin(a + .07)), (c + (r + 4) * s * math.cos(b), c + (r + 4) * s * math.sin(b))], fill=(255, 235, 90), outline=TINTE)
        d.ellipse((c - r * s, c - r * s, c + r * s, c + r * s), fill=(255, 225, 40), outline=TINTE, width=12 * s)
        d.ellipse((c - r * .55 * s, c - r * .6 * s, c - r * .15 * s, c - r * .2 * s), fill=(255, 250, 190))
    return sprite(2 * r + 120, 2 * r + 120, z)
@lru_cache(None)
def wolke(w):
    def z(d, s, im):
        for (x, y, r) in ((60, 80, 50), (120, 55, 64), (190, 82, 50), (125, 100, 55)): d.ellipse(((x - r) * s * w, (y - r) * s * w, (x + r) * s * w, (y + r) * s * w), fill=(255, 255, 255), outline=TINTE, width=8 * s)
    return sprite(int(260 * w), int(170 * w), z)
@lru_cache(None)
def huegel():
    def z(d, s, im):
        d.polygon([(0, 260 * s)] + [(x * s, (170 - 60 * math.sin(x / 1080 * math.pi * 2 + 1)) * s) for x in range(0, 1081, 30)] + [(1080 * s, 260 * s)], fill=(30, 140, 90), outline=TINTE)
        d.line([(x * s, (170 - 60 * math.sin(x / 1080 * math.pi * 2 + 1)) * s) for x in range(0, 1081, 30)], fill=TINTE, width=12 * s)
    return sprite(1080, 260, z)

def himmel(t, k, schleife=False):
    """k 0 = blauer Mittag, 1 = Abendrot. Sonne sinkt, Himmel wird orange-rot. Raetsel bleibt gross im Bild."""
    top = mix((30, 130, 255), (200, 50, 120), k); mid = mix((90, 200, 255), (255, 110, 50), k); bot = mix((170, 235, 255), (255, 200, 60), k)
    im = verlauf(W, H, [(0, top), (.55, mid), (1, bot)]).copy()
    sy = lerp(640, 1040, ease(k)); setze(im, sonne(210), 540, sy, 1.0 + .03 * math.sin(t * 5), t * 6)
    for i, (x, y, w) in enumerate(((150, 330, 1.0), (820, 460, .8), (500, 240, .7))):
        setze(im, wolke(w), (x + t * 45 * (1 + i * .3)) % 1300 - 110, y, 1.0)
    setze(im, huegel(), 540, 1350, 1.0)
    return im

def s_himmel(S, t, schleife=False):
    """Szene 1 (Satz 0-2): blauer Himmel -> Abendrot. Schleife: Satz 8-9 zurueck zu Blau"""
    if schleife:
        v = t - S.a(8); k = 1 - ease(min(1, v / 1.4))
    else:
        k = prog(t, S.a(1) + .1, S.a(1) + 2.2)
    im = himmel(t, k)
    setze(im, okt(t, 170, "alert" if not schleife else "calm"), 840, 1240, .85)
    if not schleife:
        if t > .25 and k < .5: setze(im, text("BLAU!", 124, TUERKIS), 540, 190, feder((t - .25) / .3), -4)
        if k >= .5: setze(im, text("ROT!", 124, PINK), 540, 190, feder((k - .5) / .3 + .1), -4)
    else:
        if v > 1.2: setze(im, text("NUR DER WEG", 104, GELB), 540, 190, feder((v - 1.2) / .3), -4)
    return zoom(im, 1 + .03 * ease(min(1, t / 3)), 540, 760) if not schleife else im

def glas(im, x0, y0, x1, y1, fuell=(235, 240, 255)):
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=fuell + (235,), outline=TINTE, width=12)
    d.rounded_rectangle((x0 + 22, y0 + 22, x0 + 50, y1 - 22), 12, fill=(255, 255, 255, 120))
def lampe(im, x, y):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 150, y - 42, x - 10, y + 42), 20, fill=(90, 90, 120), outline=TINTE, width=9)
    d.polygon([(x - 10, y - 42), (x + 40, y - 70), (x + 40, y + 70), (x - 10, y + 42)], fill=GELB, outline=TINTE)
def strahl(im, pts, farbe, breite):
    d = ImageDraw.Draw(im, "RGBA"); d.line(pts, fill=farbe, width=breite)

def s_milch(S, t):
    """Szene 2 (Satz 3-4): Lampe + Milchwasser: seitlich blau, hinten orange auf weissem Karton"""
    a3, a4 = S.a(3), S.a(4)
    im = strahlen((40, 60, 160), (60, 86, 190)).copy()
    gx0, gx1, gy0, gy1 = 380, 700, 520, 1080
    blau = prog(t, a3 + .5, a4 + .4)
    glas(im, gx0, gy0, gx1, gy1, mix((235, 240, 255), (205, 225, 255), blau))
    d = ImageDraw.Draw(im, "RGBA")
    for k in range(7):   # Milchtropfen fallen ins Glas
        yy = 260 + ((t * 420 + k * 130) % 800) if t < a3 + .6 else None
        if yy and yy < gy0 + 250: d.ellipse((540 + 40 * math.sin(k) - 16, yy - 22, 540 + 40 * math.sin(k) + 16, yy + 22), fill=(255, 255, 255), outline=TINTE, width=5)
    lampe(im, 190, 800)
    if t > a3 + .3:
        g = prog(t, a3 + .3, a3 + 1.0)
        strahl(im, [(230, 800), (230 + (gx0 - 230) * g, 800)], (255, 255, 230, 230), 44)
        if g >= 1:
            strahl(im, [(gx0, 800), (gx1, 800)], (255, 255, 255, 230), 30)
            for k in range(22):   # blaues Streulicht nach oben und unten
                x = gx0 + 30 + (k * 53) % 260; s = 40 + (k * 37) % 120
                a = int(200 * blau * (.5 + .5 * math.sin(t * 6 + k)))
                d.ellipse((x - 10, 800 - s - 10, x + 10, 800 - s + 10), fill=(60, 140, 255, a)); d.ellipse((x - 10, 800 + s - 10, x + 10, 800 + s + 10), fill=(60, 140, 255, a))
            d.ellipse((gx0 + 10, 800 - 200, gx1 - 10, 800 + 200), fill=(60, 140, 255, int(110 * blau)))
    o = prog(t, a4 + 1.4, a4 + 2.0)
    d.rounded_rectangle((830, 560, 1010, 1040), 20, fill=(255, 255, 250), outline=TINTE, width=10)
    if o > 0:
        strahl(im, [(gx1, 800), (gx1 + (870 - gx1) * o, 800)], (255, 140, 30, 240), 30)
        d.ellipse((870 - 90 * o, 800 - 90 * o, 870 + 90 * o, 800 + 90 * o), fill=(255, 120, 30, 200))
    setze(im, okt(t, 170, "focus"), 250, 1250, .85)
    if t > a4 + .2 and o < .3: setze(im, text("BLAU!", 124, TUERKIS), 540, 190, feder((t - a4 - .2) / .3), -4)
    if o >= .3: setze(im, text("ORANGE!", 124, ORANGE), 540, 190, feder((o - .3) / .3 + .05), -4)
    return im

def s_weg(S, t):
    """Szene 3 (Satz 5-7): kurzer Weg = weisses Licht, langer Weg = orange (Mittag / Abend)"""
    a5, a6, a7 = S.a(5), S.a(6), S.a(7)
    im = strahlen((20, 190, 140), (50, 214, 164)).copy(); d = ImageDraw.Draw(im, "RGBA")
    # oben: kurzes Glas + hohe Sonne
    glas(im, 330, 330, 530, 720, (225, 235, 255))
    lampe(im, 190, 525); strahl(im, [(230, 525), (330, 525)], (255, 255, 240, 235), 30)
    g6 = prog(t, a6 - .1, a6 + .8); strahl(im, [(330, 525), (330 + 200 * g6, 525)], (255, 250, 225, 235), 30)
    if g6 >= 1: strahl(im, [(530, 525), (700, 525)], (255, 250, 225, 235), 30)
    setze(im, sonne(60), 880, 500, .9, t * 20)
    # unten: langer Trog, Licht wird orange
    glas(im, 120, 920, 960, 1180, (225, 235, 255))
    lampe(im, 190, 1050); strahl(im, [(230, 1050), (120, 1050)], (255, 255, 240, 235), 30)
    g7 = prog(t, a7 - .1, a7 + 1.6)
    n = int(60 * g7)
    for i in range(n):
        x0 = 120 + 840 * i / 60; x1 = x0 + 15; f = i / 60
        strahl(im, [(x0, 1050), (x1, 1050)], mix((255, 255, 240), (255, 110, 30), f) + (240,), 30)
    if g7 >= 1: strahl(im, [(960, 1050), (1030, 1050)], (255, 110, 30, 240), 30)
    setze(im, sonne(60), 880, 870, .9, t * 20); 
    setze(im, okt(t, 150, "calm"), 850, 1290, .9)
    if t > a5 + .3 and t < a7: setze(im, text("KURZ", 112, WEISS), 540, 190, feder((t - a5 - .3) / .3), -4)
    if t >= a7 + .5: setze(im, text("LANG!", 124, ORANGE), 540, 190, feder((t - a7 - .5) / .3), -4)
    return im

def s_schluss(S, t): return s_himmel(S, t, True)
def bild(S, t):
    k = S.szene(t)[0]
    return [s_himmel, s_milch, s_weg, s_schluss][k](S, t)
if __name__ == "__main__": szene.start(sys.modules[__name__])
