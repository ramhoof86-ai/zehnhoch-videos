#!/usr/bin/env python3
"""Folge 17: Warum drehen sich Raeder im Film rueckwaerts? (Vorlage fuer das Bildsystem 2.0)"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Dieses Auto fährt vorwärts.", "Aber seine Räder drehen sich rückwärts.",
  "Die Kamera legt dich rein.", "Ein Film besteht aus vierundzwanzig Fotos pro Sekunde.",
  "Zwischen zwei Fotos dreht sich das Rad weiter.", "Die nächste Speiche landet fast da, wo eben die alte stand.", "Aber nur fast.",
  "Dein Gehirn hält beide für dieselbe Speiche.", "Also läuft das Rad für dich rückwärts.",
  "Und beim richtigen Tempo steht es sogar still.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 2, 4, 7, 9]
ZEIGE = {"vierundzwanzig": "24"}
N = 5; TEIL = 360 / N; FEHLT = 9          # Speichen; Grad, die bis zur alten Stelle fehlen

# ---------- Bausteine ----------
@lru_cache(None)
def rad(n, orange=False, tuerkis=False):
    """Rad, Durchmesser n; Speiche 0 zeigt nach oben. Zweite Speiche im Uhrzeigersinn davor = Nachbar."""
    def z(d, s, im):
        c = n * s / 2; R_ = lambda q, f: d.ellipse((c - q * c, c - q * c, c + q * c, c + q * c), fill=f)
        R_(1, TINTE); R_(.96, (52, 44, 78)); R_(.80, TINTE); R_(.765, (214, 222, 240)); R_(.70, TINTE); R_(.675, (60, 34, 98))
        for i in range(N):
            a = math.radians(-90 + i * TEIL); u = (math.cos(a), math.sin(a)); v = (-u[1], u[0])
            P = lambda l, b: (c + (u[0] * l + v[0] * b) * c, c + (u[1] * l + v[1] * b) * c)
            f = ORANGE if orange and i == 0 else TUERKIS if tuerkis and i == N - 1 else (232, 238, 250)
            d.polygon([P(.1, -.115), P(.72, -.085), P(.72, .085), P(.1, .115)], fill=TINTE); d.polygon([P(.1, -.085), P(.715, -.055), P(.715, .055), P(.1, .085)], fill=f)
        R_(.2, TINTE); R_(.17, GELB); R_(.08, TINTE)
        for a0 in (200,): d.arc((c * .1, c * .1, c * 1.9, c * 1.9), a0, a0 + 50, fill=(120, 110, 160), width=int(c * .045))
    return sprite(n, n, z)
def felge(im, n, x, y, w, **k): setze(im, rad(n, **k).rotate(-w, Image.BICUBIC), x, y)

@lru_cache(None)
def auto():
    """Cabrio von der Seite, 920x330, faehrt nach rechts"""
    def z(d, s, im):
        P = lambda *p: [(a * s, b * s) for a, b in p]
        kar = P((22, 196), (30, 130), (90, 104), (300, 96), (330, 128), (560, 128), (600, 100), (780, 112), (872, 146), (900, 200), (896, 250), (860, 268), (60, 268), (26, 246))
        d.polygon(P((560, 122), (500, 20), (520, 14), (606, 108)), fill=(150, 240, 255)); d.line(P((560, 122), (500, 20), (520, 14), (606, 108)), fill=TINTE, width=11 * s, joint="curve")
        d.polygon(kar, fill=PINK); d.polygon(P((26, 214), (900, 214), (896, 250), (860, 268), (60, 268), (26, 246)), fill=(190, 24, 112))
        d.polygon(P((60, 150), (300, 118), (330, 150), (560, 150), (610, 122), (770, 134), (860, 160), (60, 170)), fill=(255, 120, 186))
        d.line(kar + kar[:2], fill=TINTE, width=13 * s, joint="curve"); d.line(P((26, 212), (900, 212)), fill=CREME, width=9 * s)
        d.line(P((345, 135), (350, 262), (545, 262), (560, 135)), fill=TINTE, width=6 * s, joint="curve"); d.rounded_rectangle(P((370, 165), (420, 178)), 6 * s, fill=TINTE)
        d.ellipse(P((846, 152), (892, 200)), fill=GELB, outline=TINTE, width=8 * s); d.rounded_rectangle(P((16, 148), (44, 188)), 8 * s, fill=(255, 60, 50), outline=TINTE, width=7 * s)
        for x in (200, 720): d.pieslice(P((x - 112, 156), (x + 112, 380)), 180, 360, fill=TINTE)
    return sprite(920, 330, z)

@lru_cache(None)
def himmel():
    im = verlauf(W, H, [(0, (40, 14, 98)), (.28, (150, 26, 140)), (.47, (255, 92, 110)), (.6, (255, 190, 80)), (1, (255, 190, 80))])
    so = sprite(700, 700, lambda d, s, i: d.ellipse((6 * s, 6 * s, 694 * s, 694 * s), fill=(255, 226, 90))); d = ImageDraw.Draw(so)
    for k in range(6): d.rectangle((0, 380 + k * 50, 700, 388 + k * 53), fill=(0, 0, 0, 0))
    setze(im, so, 560, 800); raster(im, (255, 60, 150), (0, 300, W, 1000), 9, 30, 70); return im
def kachel(b, h, z): return sprite(b, h, z, 2)
@lru_cache(None)
def stadt():
    import random; r = random.Random(4)
    def z(d, s, im):
        x = 0
        while x < 1400:
            w = min(r.choice([90, 120, 150]), 1400 - x); y = r.randint(40, 210); d.rectangle((x * s, y * s, (x + w) * s, 400 * s), fill=(92, 22, 118))
            for a in range(x + 18, x + w - 20, 32):
                for b in range(y + 22, 380, 44):
                    if r.random() < .5: d.rectangle((a * s, b * s, (a + 13) * s, (b + 20) * s), fill=(255, 176, 80))
            x += w
    return kachel(1400, 400, z)
@lru_cache(None)
def palmen():
    def z(d, s, im):
        for x, h in ((260, 60), (900, 0)):
            d.line([((x + 26 * math.sin(k / 9)) * s, (640 - k * (560 - h) / 20) * s) for k in range(21)], fill=(34, 10, 62), width=24 * s, joint="curve")
            tx, ty = x + 26 * math.sin(20 / 9), 80 + h
            for a in (-165, -130, -90, -50, -15, 20, 160):
                L = 170; c = math.radians(a); p = [(tx + math.cos(c) * L * q, ty + math.sin(c) * L * q * .7 + 130 * q * q) for q in [i / 12 for i in range(13)]]
                o = [(X, Y - 30 * math.sin(math.pi * i / 12)) for i, (X, Y) in enumerate(p)]; d.polygon([(X * s, Y * s) for X, Y in p + o[::-1]], fill=(34, 10, 62))
    return kachel(1500, 640, z)
def band(im, sp, x, y):
    x = -int(x % sp.width)
    while x < W: im.paste(sp, (x, y), sp); x += sp.width
@lru_cache(None)
def okto(ph, mood="alert", gr=170): return maskottchen.okto_sprite(gr, mood, ph / 16 * 2 * math.pi / 1.7)
def okt(t, mood="alert", gr=170): return okto(int(t * 1.7 / (2 * math.pi) * 16) % 16, mood, gr)
@lru_cache(None)
def fahrerkopf():
    o = okto(0, "alert", 250); return o.crop((0, 0, o.width, int(o.height * .50)))

def fahrt(t, winkel, tempo=1.0):
    im = himmel().copy(); x = t * 1500 * tempo; band(im, stadt(), x * .08, 770); band(im, palmen(), x * .42, 560)
    d = ImageDraw.Draw(im); d.rectangle((0, 1165, W, H), fill=(58, 28, 92)); d.rectangle((0, 1165, W, 1180), fill=TINTE); d.rectangle((0, 1180, W, 1200), fill=TUERKIS)
    for k in range(-1, 4): X = k * 460 - (x * 1.0) % 460; d.polygon([(X, 1330), (X + 250, 1330), (X + 225, 1352), (X - 25, 1352)], fill=GELB)
    for k in range(9):
        y = 640 + (k * 137) % 560; l = 160 + (k * 91) % 220; X = W + 400 - ((x * 1.6 + k * 577) % (W + 900)); d.line((X, y, X + l, y), fill=(255, 255, 255), width=5)
    b = 5 * math.sin(t * 17)
    setze(im, fahrerkopf(), 500, 860 + b); setze(im, auto(), 540, 1045 + b); d = ImageDraw.Draw(im); d.ellipse((130, 1216, 950, 1254), fill=(30, 12, 54))
    for X in (280, 800): felge(im, 216, X, 1138, winkel)
    return im

@lru_cache(None)
def strahlen(f1, f2):
    im = Image.new("RGB", (W, H), f1); d = ImageDraw.Draw(im)
    for k in range(18): a, b = math.radians(k * 20), math.radians(k * 20 + 10); d.polygon([(540, 800), (540 + 2200 * math.cos(a), 800 + 2200 * math.sin(a)), (540 + 2200 * math.cos(b), 800 + 2200 * math.sin(b))], fill=f2)
    raster(im, TINTE, (0, 900, W, H), 10, 30, 60); return im
@lru_cache(None)
def kamera():
    def z(d, s, im):
        E = lambda x, y, r, f: d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=f, outline=TINTE, width=12 * s)
        d.polygon([(500 * s, 330 * s), (640 * s, 270 * s), (640 * s, 470 * s), (500 * s, 410 * s)], fill=(60, 60, 96)); d.line([(500 * s, 330 * s), (640 * s, 270 * s), (640 * s, 470 * s), (500 * s, 410 * s)], fill=TINTE, width=12 * s, joint="curve")
        d.rounded_rectangle((90 * s, 250 * s, 510 * s, 500 * s), 30 * s, fill=TUERKIS, outline=TINTE, width=13 * s); d.rectangle((110 * s, 420 * s, 490 * s, 450 * s), fill=CREME); E(440, 320, 24, (255, 50, 50))
    return sprite(660, 520, z)
@lru_cache(None)
def spule():
    def z(d, s, im):
        c = 110 * s; d.ellipse((6 * s, 6 * s, 214 * s, 214 * s), fill=ORANGE, outline=TINTE, width=12 * s)
        for k in range(5): a = k * 2 * math.pi / 5; x, y = c + 60 * s * math.cos(a), c + 60 * s * math.sin(a); d.ellipse((x - 24 * s, y - 24 * s, x + 24 * s, y + 24 * s), fill=(70, 26, 90), outline=TINTE, width=7 * s)
        d.ellipse((c - 16 * s, c - 16 * s, c + 16 * s, c + 16 * s), fill=TINTE)
    return sprite(220, 220, z)
@lru_cache(None)
def foto(k):
    """ein Filmbild mit dem Rad, jedes Mal etwas weitergedreht"""
    im = Image.new("RGB", (330, 400), TINTE); d = ImageDraw.Draw(im)
    for x in range(20, 330, 55): d.rounded_rectangle((x, 14, x + 30, 42), 6, fill=CREME); d.rounded_rectangle((x, 358, x + 30, 386), 6, fill=CREME)
    im.paste(verlauf(306, 296, [(0, (255, 120, 120)), (1, (255, 206, 90))]), (12, 52)); felge(im, 262, 165, 200, -FEHLT * k, orange=True); return im

@lru_cache(None)
def pf_vor(): return pfeil(420, 62, GRUEN)
@lru_cache(None)
def pf_rueck(n): return drehpfeil(n, int(n * .3), -20, -165, GELB)
@lru_cache(None)
def geist(n):
    """gestrichelter Umriss der alten Speiche (oben)"""
    def z(d, s, im):
        c = n * s / 2; x0, x1, y0, y1 = c - .1 * c, c + .1 * c, c - .72 * c, c - .2 * c
        for X in (x0, x1):
            y = y0
            while y < y1: d.line((X, y, X, min(y + 22 * s, y1)), fill=ORANGE, width=9 * s); y += 38 * s
        d.line((x0, y0, x1, y0), fill=ORANGE, width=9 * s)
    return sprite(n, n, z)

# ---------- Folge ----------
def bild(S, t):
    k, a, b = S.szene(t); u = t - a; f = int(round(t * 30))
    if k == 0:
        im = fahrt(t, -3.2 * f); q = feder((t - S.a(1)) / .5)
        if t < S.a(1) + .15: setze(im, pf_vor(), 540 + 26 * math.sin(t * 9), 520); setze(im, text("VORWÄRTS", 120, GRUEN), 540, 380)
        else:
            for X in (280, 800): setze(im, pf_rueck(150), X, 1138, q)
        z = 1 + .04 * ease(t / .8) + .5 * ease((t - S.a(1) - .5) / 1.5); im = zoom(im, z, 760, 1010)
        if t >= S.a(1) + .15: setze(im, text("RÜCKWÄRTS?!", 112, GELB), 540, 330, q, 3 * math.sin(t * 14))
        return im
    if k == 1:
        im = strahlen((96, 30, 150), (122, 40, 176)).copy(); st = S.a(3)
        q = feder((u + .1) / .5); w = t * 200; y = 560
        if t > st: 
            x0 = 1080 - (t - st) * 760; n = 0
            for i in range(40):
                X = x0 + i * 330
                if -330 < X < W: im.paste(foto(i), (int(X), 900))
        setze(im, spule(), 330, y - 120, q, -w); setze(im, spule(), 550, y - 120, q, -w); setze(im, kamera(), 540, y, q)
        if t > S.wort(3, 4) - .05: setze(im, text("24 FOTOS!", 130, GELB), 540, 215, feder((t - S.wort(3, 4) + .05) / .45), 3)
        return im
    if k == 2:
        im = strahlen((14, 120, 150), (20, 142, 170)).copy(); n = 900; cy = 800
        w = (TEIL - FEHLT) * ease((t - S.a(4) - .5) / (S.a(5) + 1.6 - S.a(4) - .5))
        felge(im, n, 540, cy, w, orange=True, tuerkis=True); setze(im, geist(n), 540, cy)
        if u < .22: im = Image.blend(im, Image.new("RGB", (W, H), (255, 255, 255)), 1 - u / .22)
        if t > S.a(6) - .05:
            im = zoom(im, 1 + .55 * ease((t - S.a(6)) / .5), 540, 560); setze(im, text("DANEBEN!", 128, GELB), 540, 215, feder((t - S.a(6) + .05) / .4), -4)
        return im
    if k == 3:
        im = strahlen((214, 40, 120), (232, 58, 138)).copy(); st = a; n = 0; x = st + .25; dt = .62   # Klick, Klick, immer schneller
        while x < t: n += 1; dt = max(1 / 30, dt * .80); x += dt
        j = x - dt; felge(im, 860, 540, 800, -FEHLT * n if dt > .05 else -FEHLT * n, orange=True)
        if t - j < .09 and dt > .12: im = Image.blend(im, Image.new("RGB", (W, H), (255, 255, 255)), .35)
        if t > S.a(8): setze(im, pf_rueck(330), 540, 800, feder((t - S.a(8)) / .4)); setze(im, text("RÜCKWÄRTS!", 116, GELB), 540, 250, feder((t - S.a(8)) / .4), 3 * math.sin(t * 12))
        return im
    # Schluss: Raeder stehen, Auto faehrt; am Ende wieder rueckwaerts (Schleife zum Anfang)
    st = S.a(10); im = fahrt(t, 20 if t < st else 20 - 3.2 * int((t - st) * 30), 1.35)
    im = zoom(im, 1.45 - .45 * ease((t - st + 1) / 1.2), 640, 1040)
    if S.wort(9, 4) - .1 < t < st - .05: setze(im, text("STILLSTAND?!", 108, TUERKIS), 540, 330, feder((t - S.wort(9, 4) + .1) / .4))
    if t >= st: setze(im, text("Noch ein Rätsel?", 96, GELB), 540, 380, feder((t - st) / .4))
    return im

if __name__ == "__main__": szene.start(sys.modules[__name__])
