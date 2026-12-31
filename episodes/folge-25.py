#!/usr/bin/env python3
"""Folge 25 (31.12.2026): Warum beschlaegt der Spiegel nach dem Duschen? (Bildsystem 2.1)
Aufbau: Spiegel wird blind (Raetsel bleibt bis zum Schluss im Bild) -> Okto foehnt eine Stelle klar (zweiter Knall)
-> Zoom ins Glas: Dampf trifft kaltes Glas = Tropfen -> warmes Glas = Dampf bleibt Dampf -> zurueck zum klaren Spiegel (Schleife)"""
import sys, os, math, random
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Dieser Spiegel wird plötzlich blind.", "Eben noch war er klar.", "Okto duscht, und alles verschwindet.", "Okto föhnt eine Stelle warm.",
  "Genau dort wird er wieder klar.", "Die Luft im Bad ist warm und feucht.", "Am kalten Glas wird der Dampf zu Tropfen.",
  "Auf warmem Glas bleibt er Dampf.", "Dieser Spiegel war nie blind.", "Er war nur zu kalt.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 3, 5, 7, 8]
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

MX0, MY0, MX1, MY1 = 170, 260, 910, 1250     # Spiegelflaeche
@lru_cache(None)
def spiegel_basis():
    """Spiegel mit Rahmen und Spiegelbild (gelber Stern, Streifen); wird ohne Nebel gezeichnet"""
    def z(d, s, im):
        d.rounded_rectangle((0, 0, (MX1 - MX0 + 80) * s, (MY1 - MY0 + 80) * s), 70 * s, fill=(255, 150, 60), outline=TINTE, width=14 * s)
        d.rounded_rectangle((40 * s, 40 * s, (MX1 - MX0 + 40) * s, (MY1 - MY0 + 40) * s), 40 * s, fill=(150, 225, 255), outline=TINTE, width=12 * s)
        # Spiegelbild: grosser gelber Stern und rosa Kreis
        cx, cy = (MX1 - MX0) / 2 + 40, 430
        P = []
        for i in range(10):
            r = 250 if i % 2 == 0 else 110; a = -math.pi / 2 + i * math.pi / 5
            P.append(((cx + r * math.cos(a)) * s, (cy + r * math.sin(a)) * s))
        d.polygon(P, fill=GELB, outline=TINTE); d.line(P + P[:1], fill=TINTE, width=12 * s, joint="curve")
        d.ellipse(((cx - 70) * s, (cy - 70) * s, (cx + 70) * s, (cy + 70) * s), fill=PINK, outline=TINTE, width=10 * s)
        d.rounded_rectangle((120 * s, 760 * s, (MX1 - MX0 - 40) * s, 860 * s), 40 * s, fill=TUERKIS, outline=TINTE, width=10 * s)
    return sprite(MX1 - MX0 + 80, MY1 - MY0 + 80, z)
@lru_cache(None)
def nebel(a):
    """milchige Schicht ueber der Spiegelflaeche, a 0..1 (gerundet)"""
    w, h = MX1 - MX0, MY1 - MY0
    def z(d, s, im):
        d.rounded_rectangle((0, 0, w * s, h * s), 40 * s, fill=(240, 248, 255, int(238 * a)))
    return sprite(w, h, z)
def zeichne_spiegel(im, t, nb, klar=None, glanz=True):
    """nb = Nebelstaerke 0..1; klar = (x, y, r) freie Stelle (Bildkoordinaten)"""
    setze(im, spiegel_basis(), (MX0 + MX1) / 2, (MY0 + MY1) / 2)
    if nb > .02:
        fl = nebel(round(nb * 20) / 20).copy()
        if klar and klar[2] > 2:
            m = Image.new("L", fl.size, 0); dm = ImageDraw.Draw(m)
            x, y, r = klar[0] - MX0, klar[1] - MY0, klar[2]
            dm.ellipse((x - r, y - r, x + r, y + r), fill=255); m = m.filter(ImageFilter.GaussianBlur(14))
            a = fl.getchannel("A"); a = Image.composite(Image.new("L", fl.size, 0), a, m); fl.putalpha(a)
        im.paste(fl, (MX0, MY0), fl)
        rnd = random.Random(7); d = ImageDraw.Draw(im)
        for k in range(26):   # Tropfen laufen herunter
            x = MX0 + 40 + rnd.random() * (MX1 - MX0 - 80); y0 = MY0 + 60 + rnd.random() * 500; lang = 80 + rnd.random() * 260
            if klar and (x - klar[0]) ** 2 + (y0 + lang / 2 - klar[1]) ** 2 < (klar[2] + 40) ** 2: continue
            v = min(1, max(0, nb * 1.4 - rnd.random() * .5)); ye = y0 + lang * v
            if v > .05: d.line([(x, y0), (x, ye)], fill=(190, 225, 255), width=9); d.ellipse((x - 9, ye - 9, x + 9, ye + 9), fill=(190, 225, 255), outline=(120, 170, 220), width=3)
    if glanz:   # Lichtstreifen wandert ueber das Glas (Bewegung ab Bild 1)
        x = MX0 + 60 + ((t * 160) % (MX1 - MX0 + 300)) - 150
        d = ImageDraw.Draw(im, "RGBA")
        d.polygon([(x, MY0 + 30), (x + 70, MY0 + 30), (x - 150, MY1 - 30), (x - 220, MY1 - 30)], fill=(255, 255, 255, 60))
def dusche(im, t, an):
    d = ImageDraw.Draw(im); d.rounded_rectangle((820, 150, 1010, 215), 28, fill=(190, 190, 205), outline=TINTE, width=10)
    d.polygon([(850, 215), (980, 215), (1000, 260), (830, 260)], fill=(150, 150, 168), outline=TINTE)
    if an:
        for k in range(14):
            x = 842 + k * 11.5; y = 270 + ((t * 700 + k * 61) % 340)
            d.line([(x, y), (x - 6, y + 34)], fill=(255, 255, 255), width=7)
        for k in range(5):   # Dampfwolken steigen
            yy = 700 - ((t * 120 + k * 150) % 600); xx = 120 + (k * 211) % 800
            setze(im, wolke(), xx, yy, .5 + .25 * (k % 3))
@lru_cache(None)
def wolke():
    def z(d, s, im):
        for (x, y, r) in ((60, 70, 50), (120, 50, 62), (185, 75, 48), (120, 95, 52)): d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(255, 255, 255, 215), outline=(150, 175, 205), width=4 * s)
    return sprite(250, 160, z)
def fön(im, x, y, schwenk=0):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 70, y - 50, x + 120, y + 50), 38, fill=PINK, outline=TINTE, width=10)
    d.rounded_rectangle((x - 140, y - 28, x - 60, y + 28), 14, fill=(80, 80, 100), outline=TINTE, width=8)
    d.polygon([(x - 20, y + 40), (x + 40, y + 40), (x + 62, y + 150), (x - 4, y + 150)], fill=(60, 60, 80), outline=TINTE)

# ---------- Szenen ----------
def s_spiegel(S, t, schleife=False):
    """Szene 1 (Satz 0-2): klarer Spiegel mit Stern, Okto duscht, Spiegel wird blind"""
    im = strahlen((255, 196, 40), (255, 222, 90), 800).copy()
    a2 = S.a(2) if not schleife else 0
    nb = 0.0 if schleife else min(1, max(0, (t - .3) / 3.2)) ** 1.4
    zeichne_spiegel(im, t, nb)
    dusche(im, t, (not schleife) and t > a2 - .1)
    if not schleife:
        setze(im, okt(t, 170, "alert"), 540, 1360, 1.0)
        if t > S.a(1) + .3: setze(im, text("BLIND!", 124, PINK), 540, 190, feder((t - S.a(1) - .3) / .3), -4)
    return zoom(im, 1 + .04 * ease(min(1, t / 3)), 540, 760)
def s_foen(S, t):
    """Szene 2 (Satz 3-4): Okto foehnt, die Stelle wird klar, der Rest bleibt blind"""
    a3, a4 = S.a(3), S.a(4)
    im = strahlen((30, 190, 230), (60, 214, 244), 800).copy()
    r = 0 if t < a3 + .4 else 170 * ease(min(1, (t - a3 - .4) / 1.1))
    zeichne_spiegel(im, t, 1.0, (540, 700, r))
    if t > a3 + .2:
        d = ImageDraw.Draw(im, "RGBA")
        for k in range(8):    # warme Luft vom Foen
            y = 720 + k * 14 - 50; x = 300 + ((t * 500 + k * 70) % 220)
            d.line([(x, y), (x + 70, y)], fill=(255, 140, 50, 200), width=8)
    fön(im, 250, 1180 if False else 760)
    setze(im, okt(t, 190, "focus"), 880, 1370, 1.0)
    if t > a4 + .2: setze(im, text("KLAR!", 130, GELB), 540, 190, feder((t - a4 - .2) / .3), -4)
    return im
def teilchen(S, t, t0, warm, seed):
    """Dampfteilchen fliegen auf die Glasscheibe (x 640) zu"""
    rnd = random.Random(seed); out = []
    for k in range(14):
        y = 520 + rnd.random() * 700; ank = t0 + .25 + rnd.random() * 2.2; x0 = 120 + rnd.random() * 260
        v = t - ank
        if v < 0:
            x = x0 + (640 - x0) * (t - t0) / (ank - t0) if t > t0 else x0
            out.append((x, y + 20 * math.sin(t * 4 + k), 20, "dampf", 0))
        elif warm:
            x = 640 - 280 * min(1, v / 1.2) * (1 - .1 * math.sin(k)); out.append((x, y + 20 * math.sin(t * 4 + k), 20, "dampf", 0))
        else:
            out.append((640 + 28, y, 18 + 26 * min(1, v / 1.0), "tropfen", v))
    return out
def s_glas(S, t, warm=False):
    """Szene 3/4: Zoom ins Glas. kalt: Dampf wird zu Tropfen. warm: Dampf prallt ab"""
    a0 = S.a(7) if warm else S.a(5)
    im = strahlen((235, 40, 130), (255, 80, 165), 800).copy() if not warm else strahlen((120, 220, 70), (150, 240, 100), 800).copy()
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((650, 380, 760, 1300), 24, fill=(120, 190, 255) if not warm else (255, 150, 60), outline=TINTE, width=12)
    d.rounded_rectangle((668, 400, 700, 1280), 14, fill=(200, 235, 255) if not warm else (255, 210, 130))
    for (x, y, r, art, v) in teilchen(S, t, a0, warm, 3 if not warm else 5):
        if art == "dampf":
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255), outline=TINTE, width=6)
            d.line([(x - r - 26, y), (x - r - 6, y)], fill=(255, 255, 255), width=6)
        else:
            d.ellipse((x - r, y - r * 1.2, x + r, y + r * 1.2), fill=(130, 210, 255), outline=TINTE, width=7)
            d.ellipse((x - r * .45, y - r * .8, x - r * .1, y - r * .35), fill=(255, 255, 255))
    setze(im, okt(t, 170, "calm"), 250, 1400, 1.0)
    if not warm and t > a0 + 1.4: setze(im, text("KALT!", 130, TUERKIS), 400, 200, feder((t - a0 - 1.4) / .3), -4)
    if warm and t > a0 + .8: setze(im, text("WARM!", 130, ORANGE), 400, 200, feder((t - a0 - .8) / .3), -4)
    return im
def s_schluss(S, t):
    """Szene 5 (Satz 8-10): zurueck zum klaren Spiegel (Schleife)"""
    v = t - S.a(8)
    im = s_spiegel(S, v * .5 + .1, True)
    setze(im, okt(t, 170, "calm"), 540, 1360, feder(v / .3))
    if v > .9: setze(im, text("NUR KALT", 112, GELB), 540, 190, feder((v - .9) / .3), -4)
    return im
def bild(S, t):
    k = S.szene(t)[0]
    return [s_spiegel, s_foen, s_glas, lambda S, t: s_glas(S, t, True), s_schluss][k](S, t)
if __name__ == "__main__": szene.start(sys.modules[__name__])
