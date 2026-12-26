#!/usr/bin/env python3
"""Folge 20 (26.12.2026): Warum wirkt der Mond am Horizont so riesig? (Bildsystem 2.0)
Aufbau: Mond ueber Stadt (riesig, steigt und schrumpft) -> zwei Fotos, gleiche Breite + Gehirn -> Ponzo-Schienen mit zwei gleichen Monden
-> Weltraum, Astronaut-Okto, Fragezeichen -> zurueck zur Stadt, Fingernagel neben dem Mond (Schleife)"""
import sys, os, math, random
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Dieser Mond ist nicht größer geworden.", "Am Horizont riesig, oben winzig.", "Fotos beweisen: Er ist gleich breit.",
  "Dein Gehirn macht ihn größer.", "Wahrscheinlich hält dein Gehirn ihn dort für weiter weg.", "Und was weit weg ist, müsste größer sein.",
  "Ganz sicher erklärt ist das bis heute nicht.", "Selbst Astronauten im Orbit sehen den Effekt.",
  "Probier es heute Abend mit dem Fingernagel.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 2, 4, 6, 8]
ZEIGE = {}
ROSA, VIOLETT, NACHT = (255, 130, 170), (110, 40, 170), (24, 20, 90)

# ---------- Bausteine ----------
@lru_cache(None)
def mond(r):
    def z(d, s, im):
        d.ellipse((6 * s, 6 * s, (2 * r - 6) * s, (2 * r - 6) * s), fill=(255, 238, 150), outline=TINTE, width=max(7, r // 16) * s)
        for fx, fy, fr in ((.35, .35, .16), (.66, .5, .2), (.4, .72, .12), (.7, .24, .09), (.24, .56, .08)):
            x, y, q = fx * 2 * r * s, fy * 2 * r * s, fr * r * s; d.ellipse((x - q, y - q, x + q, y + q), fill=(244, 208, 110), outline=(210, 170, 80), width=3 * s)
    return sprite(2 * r, 2 * r, z, 2)
def mond_an(im, x, y, r, glanz=False):
    r = max(8, int(r));
    if glanz:
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k, a in ((1.5, 40), (1.28, 60)): d.ellipse((x - r * k, y - r * k, x + r * k, y + r * k), fill=(255, 240, 170, a))
        im.paste(lay, (0, 0), lay)
    setze(im, mond(r), x, y)
@lru_cache(None)
def skyline(seed, col, fenster):
    r = random.Random(seed)
    def z(d, s, im):
        x = 0
        while x < W:
            w = r.choice([100, 130, 170]); h = r.randint(120, 420); d.rectangle((x * s, (520 - h) * s, (x + w) * s, 540 * s), fill=col, outline=TINTE, width=7 * s)
            for a in range(x + 16, x + w - 24, 34):
                for b in range(520 - h + 26, 490, 48):
                    if r.random() < .45: d.rectangle((a * s, b * s, (a + 14) * s, (b + 22) * s), fill=fenster)
            x += w
    return sprite(W, 540, z, 2)
@lru_cache(None)
def dusk():
    im = verlauf(W, H, [(0, (50, 16, 110)), (.3, (170, 30, 140)), (.5, (255, 96, 110)), (.62, (255, 180, 80)), (1, (255, 180, 80))])
    raster(im, (255, 60, 150), (0, 250, W, 950), 9, 30, 70); return im
def stadt_szene(mx, my, mr, t, okto_x=870):
    im = dusk().copy(); mond_an(im, mx, my, mr, True)
    setze(im, skyline(3, (92, 22, 118), (255, 176, 80)), 540, 1240); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(40, 14, 80))
    setze(im, okt(t, 300), okto_x, 1290 + 10 * math.sin(t * 3)); return im
@lru_cache(None)
def okto(ph, gr, mood="alert"): return maskottchen.okto_sprite(gr, mood, ph / 16 * 2 * math.pi / 1.7)
def okt(t, gr, mood="alert"): return okto(int(t * 1.7 / (2 * math.pi) * 16) % 16, gr, mood)
@lru_cache(None)
def strahlen(f1, f2, cy=800):
    im = Image.new("RGB", (W, H), f1); d = ImageDraw.Draw(im)
    for k in range(18): a, b = math.radians(k * 20), math.radians(k * 20 + 10); d.polygon([(540, cy), (540 + 2200 * math.cos(a), cy + 2200 * math.sin(a)), (540 + 2200 * math.cos(b), cy + 2200 * math.sin(b))], fill=f2)
    raster(im, TINTE, (0, 900, W, H), 10, 30, 60); return im

# ---------- Fotos ----------
@lru_cache(None)
def foto(hoch):
    w, h = 440, 560; im = Image.new("RGB", (w, h), TINTE); d = ImageDraw.Draw(im)
    im.paste(verlauf(w - 28, h - 28, [(0, (40, 20, 110)), (.6, (200, 50, 130)), (1, (255, 170, 80))]), (14, 14)); d = ImageDraw.Draw(im)
    my = 130 if hoch else 380
    d.ellipse((w / 2 - 110, my - 110, w / 2 + 110, my + 110), fill=(255, 238, 150), outline=TINTE, width=8)
    for fx, fy, fr in ((.42, my - 30, 26), (.6, my + 20, 30), (.5, my + 60, 16)): d.ellipse((w * fx - fr, fy - fr, w * fx + fr, fy + fr), fill=(244, 208, 110))
    if not hoch:
        r = random.Random(8); x = 14
        while x < w - 14:
            bw = r.choice([50, 70, 90]); bh = r.randint(50, 110); d.rectangle((x, h - 14 - bh, min(x + bw, w - 14), h - 14), fill=(70, 18, 100), outline=TINTE, width=4); x += bw
    d.rectangle((0, 0, w - 1, h - 1), outline=TINTE, width=14); return im.convert("RGBA")
@lru_cache(None)
def gehirn(n):
    def z(d, s, im):
        c = n * s / 2; P = lambda r, dx=0, dy=0: [(c + dx * s + math.cos(a) * r * s * (1 + .06 * math.sin(a * 5)), c + dy * s + math.sin(a) * r * s * (.82 + .05 * math.sin(a * 4))) for a in [k / 60 * 6.283 for k in range(60)]]
        d.polygon(P(.46 * n + 10), fill=TINTE); d.polygon(P(.46 * n), fill=ROSA)
        for k in range(6):
            a = k * 1.05; x0 = c + math.cos(a) * .22 * n * s; y0 = c + math.sin(a) * .16 * n * s
            d.arc((x0 - .12 * n * s, y0 - .09 * n * s, x0 + .12 * n * s, y0 + .09 * n * s), 20 + k * 40, 220 + k * 40, fill=(210, 70, 120), width=7 * s)
        for ex in (-.12, .12): d.ellipse((c + (ex * n - .075 * n) * s, c + (-.02 * n - .075 * n) * s, c + (ex * n + .075 * n) * s, c + (-.02 * n + .075 * n) * s), fill=WEISS, outline=TINTE, width=6 * s); d.ellipse((c + (ex * n - .03 * n) * s, c + (-.03 * n - .03 * n) * s, c + (ex * n + .03 * n) * s, c + (-.03 * n + .03 * n) * s), fill=TINTE)
    return sprite(n, n, z)
WEISS = (255, 255, 255)

# ---------- Szenen ----------
def s_stadt(S, t):
    k = S.a(1); p = ease((t - k - .15) / 1.7)
    mx, my, mr = lerp(540, 790, p), lerp(900, 390, p), lerp(360, 105, p)
    im = stadt_szene(mx, my, mr, t); z = 1 + .06 * ease(t / 1.2) - .06 * p
    im = zoom(im, z, 540, 900)
    if t < k + .1: setze(im, text("RIESIG!", 118, GELB), 540, 250, feder(t / .4), -4)
    return im
def s_fotos(S, t):
    im = strahlen((96, 30, 150), (120, 40, 176)).copy(); a = S.a(2); q = feder((t - a) / .5)
    setze(im, foto(False), lerp(-300, 290, min(1, q)), 560, 1, -3); setze(im, foto(True), lerp(1380, 790, min(1, q)), 560, 1, 3)
    d = ImageDraw.Draw(im)
    if t > a + .5:
        e = ease((t - a - .5) / .5)
        for X in (290, 790):
            for dx in (-110, 110): d.line((X + dx, 940, X + dx, 1010), fill=GRUEN, width=14)
            d.line((X - 110 * e, 975, X + 110 * e, 975), fill=GRUEN, width=14)
        setze(im, text("=", 220, GELB), 540, 975, feder((t - a - .9) / .4))
        if t > a + 1.0 and t < S.a(3): setze(im, text("GLEICH!", 112, GELB), 540, 215, feder((t - a - 1.0) / .4), -3)
    if t >= S.a(3):
        u = t - S.a(3); g = feder(u / .45); gr = 1 + .75 * ease((u - .3) / 1.2)
        setze(im, gehirn(380), 540, 1210, g)
        if u > .2: mond_an(im, 810, 1130, 38 * gr * min(1, g))
    return im
@lru_cache(None)
def schienen():
    im = Image.new("RGB", (W, H), (255, 190, 60)); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 360), fill=(255, 130, 70)); im.paste(verlauf(W, 220, [(0, (255, 130, 70)), (1, (255, 190, 60))]), (0, 250)); d = ImageDraw.Draw(im)
    d.polygon([(500, 330), (580, 330), (1180, 1500), (-100, 1500)], fill=(120, 60, 160))
    for k in range(12):
        f = (k / 12) ** 1.7; y = 340 + f * 1150; w = 60 + f * 1100; d.polygon([(540 - w / 2, y), (540 + w / 2, y), (540 + w / 2 + 22, y + 12 + 20 * f), (540 - w / 2 - 22, y + 12 + 20 * f)], fill=(190, 120, 70), outline=TINTE)
    for sx in (-1, 1): d.line([(540 + sx * 40, 330), (540 + sx * 640, 1500)], fill=TINTE, width=34); d.line([(540 + sx * 40, 330), (540 + sx * 640, 1500)], fill=(235, 235, 245), width=18)
    d.rectangle((0, 1500, W, H), fill=(120, 60, 160)); d.rectangle((0, 1500, W, 1516), fill=TINTE); raster(im, (255, 60, 150), (0, 1000, W, 1500), 9, 30, 60); return im
def s_ponzo(S, t):
    im = schienen().copy(); a = S.a(4); q = feder((t - a) / .5)
    mond_an(im, 540, 640, 105 * q); mond_an(im, 540, 1180, 105 * q)
    d = ImageDraw.Draw(im)
    if t > S.a(5):
        u = t - S.a(5);
        for Y, o in ((640, 0), (1180, 0)):
            ex = ease(u / .5) * 105
            d.line((540 - ex, Y + 150, 540 + ex, Y + 150), fill=TINTE, width=22); d.line((540 - ex, Y + 150, 540 + ex, Y + 150), fill=GRUEN, width=12)
        setze(im, text("GLEICH?!", 104, GELB), 800, 330, feder(u / .4), 4)
    setze(im, okt(t, 260), 190, 1260 + 8 * math.sin(t * 3)); return im
@lru_cache(None)
def weltall():
    im = Image.new("RGB", (W, H), (16, 10, 56)); d = ImageDraw.Draw(im); r = random.Random(2)
    for _ in range(90): x, y, s_ = r.randint(0, W), r.randint(0, 1400), r.choice([3, 4, 6]); d.ellipse((x, y, x + s_, y + s_), fill=(255, 255, 255))
    d.ellipse((-700, 1500, 1780, 3500), fill=TINTE); d.ellipse((-688, 1512, 1768, 3488), fill=(30, 130, 220)); d.ellipse((-640, 1560, 1720, 3440), fill=(36, 170, 240))
    for x, y, w, h in ((100, 1620, 360, 120), (620, 1700, 300, 100), (320, 1830, 420, 110)): d.ellipse((x, y, x + w, y + h), fill=(120, 240, 120), outline=TINTE, width=6)
    return im
def s_all(S, t):
    im = weltall().copy(); a = S.a(6); mond_an(im, 800, 520, 150, True)
    for i, (x, y, g) in enumerate(((260, 520, 230), (520, 330, 170), (160, 860, 150))): setze(im, text("?", g, TUERKIS if i % 2 else GELB), x, y + 14 * math.sin(t * 4 + i), feder((t - a - .15 * i) / .5), 8 * math.sin(t * 3 + i))
    if t >= S.a(7):
        u = t - S.a(7); x = lerp(-300, 400, min(1, feder(u / .6))); y = 1100 + 24 * math.sin(t * 2.2)
        d = ImageDraw.Draw(im); R_ = 215; d.ellipse((x - R_, y - R_ + 30, x + R_, y + R_ + 30), fill=(150, 220, 255), outline=TINTE, width=12)
        setze(im, okt(t, 300), x, y + 30); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((x - R_ + 40, y - R_ + 60, x - R_ + 110, y - R_ + 110), fill=(255, 255, 255, 140)); im.paste(lay, (0, 0), lay)
    elif t > a + .3: setze(im, text("UNGEKLÄRT", 104, GELB), 540, 215, feder((t - a - .3) / .4), 3)
    return im
@lru_cache(None)
def finger():
    def z(d, s, im):
        d.rounded_rectangle((20 * s, 90 * s, 190 * s, 700 * s), 85 * s, fill=(255, 196, 150), outline=TINTE, width=12 * s)
        d.rounded_rectangle((52 * s, 112 * s, 158 * s, 245 * s), 50 * s, fill=(255, 232, 226), outline=TINTE, width=9 * s)
        d.line((40 * s, 420 * s, 170 * s, 420 * s), fill=(220, 150, 110), width=7 * s)
    return sprite(210, 700, z)
def s_schluss(S, t):
    a = S.a(8); b = S.a(9); p = ease((t - a - .4) / 1.1) if t < b else 1 - feder((t - b) / .5)
    mx, my, mr = lerp(540, 690, p), lerp(900, 760, p), lerp(360, 66, p)
    im = stadt_szene(mx, my, mr, t, 880)
    if t >= a: setze(im, finger(), 420, lerp(2300, 1050, feder((t - a) / .6)) if t < b else lerp(1050, 2300, ease((t - b) / .4)), 1.0, 2)
    return im

def bild(S, t):
    k = S.szene(t)[0]
    return [s_stadt, s_fotos, s_ponzo, s_all, s_schluss][k](S, t)

if __name__ == "__main__": szene.start(sys.modules[__name__])
