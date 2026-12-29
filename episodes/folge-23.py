#!/usr/bin/env python3
"""Folge 23 (29.12.2026): Warum sieht man Blitze vor dem Donner? (Bildsystem 2.0, Regel 11 "zweiter Knall")
Aufbau: Blitz erlischt, dann erst BUMM -> beide starten gleichzeitig -> Okto startet Wettrennen Licht gegen Schall (zweiter Knall)
-> Schallfront braucht drei Sekunden je Kilometer, Licht ist sofort da -> Okto zaehlt Sekunden, teilt durch drei, Kilometerfahnen -> zurueck zum Blitz (Schleife)."""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Dieser Blitz ist längst vorbei.", "Trotzdem donnert es erst jetzt.", "Beide starten im selben Moment.", "Okto lässt sie um die Wette laufen.",
  "Das Licht gewinnt sofort.", "Schall braucht für einen Kilometer rund drei Sekunden.", "Licht braucht dafür fast keine Zeit.",
  "Zähle die Sekunden und teile durch drei.", "So weit weg ist der Blitz.", "Dieser Blitz war nie zu spät.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 3, 5, 7, 9]
ZEIGE = {"drei": "3"}
WEISS = (255, 255, 255)

@lru_cache(None)
def okto(ph, gr, mood="alert"): return maskottchen.okto_sprite(gr, mood, ph / 16 * 2 * math.pi / 1.7)
def okt(t, gr, mood="alert"): return okto(int(t * 1.7 / (2 * math.pi) * 16) % 16, gr, mood)
@lru_cache(None)
def strahlen(f1, f2, cy=800):
    im = Image.new("RGB", (W, H), f1); d = ImageDraw.Draw(im)
    for k in range(18): a, b = math.radians(k * 20), math.radians(k * 20 + 10); d.polygon([(540, cy), (540 + 2200 * math.cos(a), cy + 2200 * math.sin(a)), (540 + 2200 * math.cos(b), cy + 2200 * math.sin(b))], fill=f2)
    raster(im, TINTE, (0, 900, W, H), 10, 30, 60); return im
def stern(im, x, y, r, f=GELB):
    d = ImageDraw.Draw(im); p = [(x + math.cos(i * math.pi / 8) * (r if i % 2 == 0 else r * .5), y + math.sin(i * math.pi / 8) * (r if i % 2 == 0 else r * .5)) for i in range(16)]
    d.polygon(p, fill=f); d.line(p + p[:2], fill=TINTE, width=9, joint="curve")

@lru_cache(None)
def wolke(b):
    def z(d, s, im):
        for (cx, cy, rx, ry) in [(100, 130, 100, 80), (230, 90, 120, 100), (370, 120, 110, 85), (270, 160, 190, 70)]:
            e = lambda m: [(cx * s + math.cos(t) * (rx + m) * s, cy * s + math.sin(t) * (ry + m) * s) for t in [i / 40 * 2 * math.pi for i in range(40)]]
            d.polygon(e(9), fill=TINTE)
        for (cx, cy, rx, ry) in [(100, 130, 100, 80), (230, 90, 120, 100), (370, 120, 110, 85), (270, 160, 190, 70)]:
            d.polygon([(cx * s + math.cos(t) * rx * s, cy * s + math.sin(t) * ry * s) for t in [i / 40 * 2 * math.pi for i in range(40)]], fill=(112, 104, 150) if b else (84, 78, 122))
    return sprite(500, 260, z)
BOLT = [(0, 0), (-46, 120), (30, 150), (-70, 300), (14, 330), (-110, 520), (-10, 540)]
@lru_cache(None)
def blitz(pr, al):
    """Blitz bis Anteil pr/100 gezeichnet, Deckkraft al/100; Ursprung oben (Mitte x=200)"""
    n = len(BOLT) - 1; pt = []
    for i in range(n):
        q = max(0, min(1, pr / 100 * n - i))
        if q > 0: pt += [(BOLT[i][0] + 200, BOLT[i][1] + 10)] if not pt else []; pt.append((lerp(BOLT[i][0], BOLT[i + 1][0], q) + 200, lerp(BOLT[i][1], BOLT[i + 1][1], q) + 10))
    def z(d, s, im):
        P = [(x * s, y * s) for x, y in pt]
        if len(P) > 1:
            for br, fa in ((70, (255, 220, 60, 90)), (40, TINTE + (255,)), (24, (255, 236, 80, 255)), (9, (255, 255, 255, 255))): d.line(P, fill=fa, width=br * s // 2 if br > 60 else br * s // 3 * 2 // 2 if False else int(br * s / 2), joint="curve")
    sp = sprite(400, 580, z)
    if al < 100: sp.putalpha(sp.getchannel("A").point(lambda v: int(v * al / 100)))
    return sp
def ring(im, x, y, r, br=14, farbe=TUERKIS, a=255):
    d = ImageDraw.Draw(im); d.ellipse((x - r, y - r, x + r, y + r), outline=TINTE, width=br + 10); d.ellipse((x - r, y - r, x + r, y + r), outline=farbe, width=br)
def arm_hoch(im, von, nach):
    d = ImageDraw.Draw(im)
    for br, fa in ((54, TINTE), (36, (226, 104, 92))):
        d.line([von, nach], fill=fa, width=br)
        for p in (von, nach): d.ellipse((p[0] - br / 2, p[1] - br / 2, p[0] + br / 2, p[1] + br / 2), fill=fa)
def flash(im, k):
    if k > 0.02: im.paste(Image.new("RGB", im.size, (255, 250, 210)), (0, 0), Image.new("L", im.size, int(255 * min(1, k))))

# ---------- Szenen ----------
def himmel(t):
    return strahlen((38, 22, 112), (58, 38, 150)).copy()
def s_blitz(S, t, schleife=False):
    """Szene 1 (Satz 0-2): Blitz erlischt, BUMM, beide starten gleichzeitig"""
    a1 = S.wort(1, 1); a2 = S.a(2)
    im = himmel(t); setze(im, wolke(False), 480, 330)
    if t < .0 + 1.3:                                                      # Blitz steht im ersten Bild, erlischt dann
        al = 100 if t < .55 else int(100 * (1 - (t - .55) / .75))
        setze(im, blitz(100, max(8, al)), 480, 840, 1.5)
    setze(im, okt(t, 190, "alert"), 810, 1130, 1.0)
    d = ImageDraw.Draw(im)
    if t > 1.0 and t < a1:                                                # blasser Nachbild-Umriss
        pass
    if t >= a1:
        v = t - a1; setze(im, text("BUMM!", 150, ORANGE), 340, 1200 - 20 * max(0, 1 - v * 3), feder(v / .35), -5)
        ring(im, 480, 1000, 60 + 520 * ease(v / 1.8), 16, TUERKIS) if v < 1.8 else None
    if t >= a2:                                                           # beide starten gleichzeitig: Blitz + Welle am selben Punkt
        v = t - a2; im = himmel(t); setze(im, wolke(False), 480, 330); setze(im, okt(t, 190, "alert"), 810, 1130, 1.0)
        setze(im, blitz(100, 100 if v < .35 else 35), 480, 840, 1.5); ring(im, 480, 1000, 40 + 340 * ease(v / 2.0), 16, TUERKIS)
        setze(im, text("GLEICH!", 130, GELB), 340, 1200, feder(v / .35), 4)
        flash(im, 1 - v * 5)
    flash(im, .9 - t * 6)
    return zoom(im, 1 + .05 * ease(t / 3), 540, 900)
LX0, LX1 = 150, 930
def s_rennen(S, t):
    """Szene 2 (Satz 3-4): Wettlauf Licht gegen Schall"""
    a3, a4 = S.a(3), S.a(4); go = S.wort(3, 5) if len(SAETZE[3].split()) > 5 else a3 + 1.0
    im = strahlen((20, 170, 215), (46, 198, 238), 900).copy(); d = ImageDraw.Draw(im)
    for y, c in ((760, (255, 220, 70)), (1160, (150, 90, 220))):
        d.rounded_rectangle((LX0 - 70, y - 90, LX1 + 70, y + 90), 50, fill=c, outline=TINTE, width=12)
    for y in (760, 1160):                                                 # Ziellinie (Karomuster)
        for j in range(6): d.rectangle((LX1 + 10, y - 90 + j * 30, LX1 + 40, y - 60 + j * 30), fill=TINTE if j % 2 else WEISS)
    setze(im, okt(t, 230, "alert"), 540, 420, feder((t - a3) / .4))
    v = max(0, t - go)
    lichtx = LX0 + (LX1 - LX0) * min(1, v / .3)                           # Licht: praktisch sofort
    schallx = LX0 + (LX1 - LX0) * min(1, (v / 8.0) ** 1) * 0.55 if v > 0 else LX0
    stern(im, lichtx, 760, 70 + (8 * math.sin(t * 18) if v < .4 else 0), GELB)
    for k in range(3): ring(im, schallx - 22 * k, 1160, 56 + 16 * k, 14, TUERKIS) if k == 0 else None
    d = ImageDraw.Draw(im)
    for k in range(3): d.arc((schallx + 20 + 36 * k - 30, 1160 - 40 - 12 * k, schallx + 20 + 36 * k + 30, 1160 + 40 + 12 * k), -60, 60, fill=TUERKIS, width=10)
    if t > go + .35: setze(im, text("GEWONNEN!", 112, GRUEN), 540, 960, feder((t - go - .35) / .3), -4)
    return im
def s_schall(S, t):
    """Szene 3 (Satz 5-6): Schallfront braucht drei Sekunden pro Kilometer, Licht sofort"""
    a5, a6 = S.a(5), S.a(6)
    im = strahlen((255, 130, 40), (255, 168, 80), 700).copy(); d = ImageDraw.Draw(im)
    gy = 1240; d.rounded_rectangle((60, gy, 1020, gy + 90), 30, fill=(60, 30, 120), outline=TINTE, width=12)
    setze(im, wolke(False), 200, 760, .7); setze(im, blitz(100, 100), 200, 960, .6)
    setze(im, okt(t, 190, "alert"), 880, 1090, 1.0)
    w = (t - a5) / max(1.0, (a6 - a5) - .15)                              # Front laeuft ueber die Dauer des Satzes
    x = 250 + 530 * ease(w) if w > 0 else None
    if x is not None and w < 1.02:
        for k in range(3): d.arc((x - 40 - 30 * k, 1060 - 40 * k, x + 40 - 30 * k, 1140 + 40 * k), -70, 70, fill=TUERKIS, width=16)
    if t > a5: setze(im, text("1 KM", 130, GELB), 540, 450, feder((t - a5) / .35), -4)
    if t > a6 + .15:                                                      # Licht: Streifen sofort
        v = min(1, (t - a6 - .15) / .12); d.line([(250, 1100), (250 + 600 * v, 1100)], fill=TINTE, width=40); d.line([(250, 1100), (250 + 600 * v, 1100)], fill=GELB, width=22)
        if v >= 1: stern(im, 880, 960, 50 + 8 * math.sin(t * 20))
    return im
def s_zaehlen(S, t):
    """Szene 4 (Satz 7-8): Okto zaehlt neun Sekunden, teilt durch drei, drei Kilometerfahnen"""
    a7, a8 = S.a(7), S.a(8); n = len(SAETZE[7].split())
    im = strahlen((235, 40, 130), (255, 78, 160), 800).copy(); d = ImageDraw.Draw(im)
    if t < a8: setze(im, okt(t, 190, "calm"), 540, 1140, 1.0)
    if t < a8:
        w0 = S.wort(7, 1); w1 = S.wort(7, 4)
        k = int(max(0, min(1, (t - w0) / max(.5, w1 - w0))) * 9 + (1 if t >= w0 else 0))
        for i in range(min(k, 9)):
            g, j = divmod(i, 3); x = 230 + g * 310 + j * 80; y = 720
            stern(im, x, y, 44 + (14 if i == k - 1 else 0))
        if t >= S.wort(7, 5):
            v = feder((t - S.wort(7, 5)) / .35)
            setze(im, text("÷ 3", 150, TUERKIS), 540, 460, v, -4)
            for g in range(3): d.arc((200 + g * 310, 640, 200 + g * 310 + 200, 840), 180, 360, fill=WEISS, width=10)
    else:
        v = t - a8; d.rounded_rectangle((60, 1250, 1020, 1330), 30, fill=(60, 30, 120), outline=TINTE, width=12)
        setze(im, okt(t, 170, "calm"), 940, 1130, 1.0)
        setze(im, wolke(False), 200, 760, .7); setze(im, blitz(100, 100), 200, 960, .6)
        for g in range(3):
            fx = 340 + g * 220; q = feder((v - .3 - g * .35) / .3)
            if q > 0:
                d.line([(fx, 1250), (fx, 1250 - 190 * q)], fill=TINTE, width=14)
                if q > .5: d.polygon([(fx, 1060), (fx + 100, 1100), (fx, 1140)], fill=GELB, outline=TINTE)
        if v > 1.1: setze(im, text("3 KM!", 150, GELB), 540, 460, feder((v - 1.1) / .3), -4)
    return im
def s_schluss(S, t):
    """Szene 5 (Satz 9-10): zurueck zum Blitz (Schleife)"""
    c = S.a(9); v = t - c
    im = himmel(t); setze(im, wolke(False), 480, 330); setze(im, okt(t, 190, "calm"), 810, 1130, feder(v / .3))
    al = 100 if v < .5 else max(8, int(100 * (1 - (v - .5) / .8)))
    setze(im, blitz(100, al if v < 1.3 else 8), 480, 840, 1.5)
    flash(im, .9 - v * 6)
    return zoom(im, 1.06 - .06 * ease(v / 1.8), 540, 900)
def bild(S, t): return [s_blitz, s_rennen, s_schall, s_zaehlen, s_schluss][S.szene(t)[0]](S, t)
if __name__ == "__main__": szene.start(sys.modules[__name__])
