#!/usr/bin/env python3
"""Weihnachtsfolge 25.12.2026: Rentieraugen leuchten im Sommer golden, im Winter blau (Bildsystem 2.0)"""
import sys, os, math, random
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Diese Augen leuchten golden.", "Aber an Weihnachten leuchten sie blau.", "Kein Trick, sondern ein echtes Rentier.",
  "Hinten im Auge sitzt ein Spiegel.", "Er wirft das Licht zurück, im Sommer golden.",
  "Im dunklen Winter bleiben die Pupillen monatelang weit offen.", "Dadurch steigt wahrscheinlich der Druck im Auge.",
  "Er presst die Fasern im Spiegel zusammen, und der wird blau.", "Jetzt reagiert das Auge viel empfindlicher auf Licht.",
  "Frohe Weihnachten von Okto.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 3, 5, 6, 8]
ZEIGE = {}
GOLD, BLAU = (255, 200, 40), (50, 130, 255)
mix = lambda a, b, k: tuple(int(lerp(a[i], b[i], k)) for i in range(3))

# ---------- Rentier ----------
@lru_cache(None)
def rentier():
    """Kopf von vorn, 1000x1150, Augen bei (330,640) und (670,640)"""
    def z(d, s, im):
        P = lambda p: [(a * s, b * s) for a, b in p]
        def beide(f):
            f(lambda x: x); f(lambda x: 1000 - x)
        def geweih(m):
            aeste = [([(420, 430), (350, 330), (230, 270), (150, 170), (160, 40)], 40), ([(236, 272), (130, 290), (60, 230)], 30), ([(165, 185), (80, 130), (60, 50)], 26), ([(330, 318), (320, 210), (270, 120)], 30), ([(396, 390), (440, 300), (430, 220)], 26)]
            for r, f in ((18, TINTE), (0, (226, 178, 120))):
                for a, w in aeste:
                    p = [(m(x) * s, y * s) for x, y in a]; d.line(p, fill=f, width=int((w + r) * s), joint="curve")
                    for x, y in (p[0], p[-1]): q = (w + r) * s / 2; d.ellipse((x - q, y - q, x + q, y + q), fill=f)
        beide(geweih)
        def ohr(m):
            for f, k in ((TINTE, 0), ((150, 92, 62), 1), ((255, 160, 170), 2)):
                p = [(345, 520), (190, 440), (90, 480), (150, 570), (320, 600)]; c = (215, 520); q = [(m(c[0] + (x - c[0]) * (1 - .2 * k)), c[1] + (y - c[1]) * (1 - .2 * k)) for x, y in p]; d.polygon(P(q), fill=f)
        beide(ohr)
        E = lambda x0, y0, x1, y1, f, w=0: d.ellipse((x0 * s, y0 * s, x1 * s, y1 * s), fill=f, outline=TINTE if w else None, width=w * s)
        kopf = [(500, 395), (640, 420), (735, 520), (745, 660), (690, 800), (665, 960), (600, 1060), (500, 1085), (400, 1060), (335, 960), (310, 800), (255, 660), (265, 520), (360, 420)]
        # weiche Kontur ueber Catmull-Rom
        k = []; n = len(kopf)
        for i in range(n):
            a, b, c, e = (kopf[(i + j) % n] for j in (-1, 0, 1, 2))
            for q in range(12):
                t = q / 12; k.append(tuple(.5 * (2 * b[v] + (c[v] - a[v]) * t + (2 * a[v] - 5 * b[v] + 4 * c[v] - e[v]) * t * t + (3 * b[v] - a[v] - 3 * c[v] + e[v]) * t ** 3) for v in (0, 1)))
        d.polygon(P(k), fill=(164, 100, 66)); 
        d.polygon(P([(455, 430), (545, 430), (560, 700), (600, 880), (400, 880), (440, 700)]), fill=(190, 124, 84))
        E(345, 830, 655, 1078, (240, 214, 184)); d.line(P(k + k[:2]), fill=TINTE, width=17 * s, joint="curve")
        E(410, 850, 590, 965, (70, 36, 52), 10); E(440, 868, 510, 895, (160, 110, 130)); d.arc((420 * s, 940 * s, 580 * s, 1040 * s), 20, 160, fill=TINTE, width=11 * s)
        for x in (330, 670): E(x - 92, 548, x + 92, 732, (92, 50, 44), 12)
    return sprite(1000, 1150, z, 2)
@lru_cache(None)
def auge(stufe):
    """leuchtendes Auge; stufe 0 = gold .. 8 = blau"""
    k = stufe / 8; f = mix(GOLD, BLAU, k); hell = mix((255, 246, 170), (170, 240, 255), k)
    def z(d, s, im):
        c = 200 * s; E = lambda a, b, g: d.ellipse((c - a * s, c - b * s, c + a * s, c + b * s), fill=g)
        E(74, 74, TINTE); E(66, 66, f); E(48, 48, hell); E(lerp(34, 40, k), lerp(9, 30, k), (20, 12, 50)); d.ellipse((c - 44 * s, c - 46 * s, c - 14 * s, c - 18 * s), fill=(255, 255, 255))
    gl = sprite(400, 400, lambda d, s, im: d.ellipse((90 * s, 90 * s, 310 * s, 310 * s), fill=hell + (210,)), 1).filter(ImageFilter.GaussianBlur(34))
    return Image.alpha_composite(gl, sprite(400, 400, z, 2))
def setz_rentier(im, x, y, sk, stufe, puls=1.0):
    setze(im, rentier(), x, y, sk)
    for v in (-170, 170): setze(im, auge(stufe), x + v * sk, y + 65 * sk, sk * puls)

# ---------- Hintergruende ----------
@lru_cache(None)
def sommer():
    im = verlauf(W, H, [(0, (40, 190, 220)), (.35, (255, 214, 110)), (.6, (255, 150, 60)), (1, (255, 120, 60))])
    setze(im, sprite(520, 520, lambda d, s, i: d.ellipse((4 * s, 4 * s, 516 * s, 516 * s), fill=(255, 244, 170))), 860, 420)
    d = ImageDraw.Draw(im); d.polygon([(0, 1050), (250, 860), (520, 1000), (800, 820), (1080, 980), (1080, 1920), (0, 1920)], fill=(120, 170, 60)); d.polygon([(0, 1250), (400, 1160), (1080, 1260), (1080, 1920), (0, 1920)], fill=(60, 130, 60))
    raster(im, (255, 90, 60), (0, 300, W, 1000), 8, 30, 60); return im
@lru_cache(None)
def winter():
    im = verlauf(W, H, [(0, (10, 8, 50)), (.35, (34, 24, 110)), (.6, (90, 50, 170)), (1, (60, 40, 140))]).convert("RGBA")
    p = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    for f, y0, a in (((40, 255, 180), 100, .0), ((255, 60, 190), 150, 1.3), ((60, 220, 255), 60, 2.4)):
        o = [(x, y0 + 22 * math.sin(x / 34 + a)) for x in range(0, 280, 6)]; d.polygon(o + [(x, y + 62) for x, y in o[::-1]], fill=f + (130,))
    im.alpha_composite(p.filter(ImageFilter.GaussianBlur(7)).resize((W, H), Image.BICUBIC)); d = ImageDraw.Draw(im); r = random.Random(2)
    for _ in range(90): x, y, q = r.randint(0, W), r.randint(0, 900), r.choice([2, 3, 5]); d.ellipse((x - q, y - q, x + q, y + q), fill=(255, 255, 255))
    for x, h in ((70, 520), (230, 380), (890, 400), (1020, 560)):
        for k in range(4): b = 60 + k * 34; y = 1260 - h + k * h * .22; d.polygon([(x, y - 40), (x - b, y + h * .30), (x + b, y + h * .30)], fill=(24, 70, 96)); d.polygon([(x, y - 40), (x - b * .4, y + h * .09), (x + b * .4, y + h * .09)], fill=(230, 244, 255))
    d.polygon([(0, 1240), (300, 1170), (700, 1250), (1080, 1170), (1080, 1920), (0, 1920)], fill=(214, 232, 255)); d.polygon([(0, 1400), (500, 1310), (1080, 1400), (1080, 1920), (0, 1920)], fill=(150, 180, 236))
    im = im.convert("RGB"); raster(im, (90, 90, 200), (0, 1400, W, H), 9, 30, 90); return im
FL = [(random.Random(i).random(), random.Random(i + 99).random(), 4 + i % 7, 90 + 37 * (i % 6)) for i in range(70)]
def schnee(im, t):
    d = ImageDraw.Draw(im)
    for a, b, r, v in FL: x = (a * W + 40 * math.sin(t * 1.3 + a * 9)) % W; y = (b * H + t * v) % H; d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
@lru_cache(None)
def strahlen(f1, f2):
    im = Image.new("RGB", (W, H), f1); d = ImageDraw.Draw(im)
    for k in range(18): a, b = math.radians(k * 20), math.radians(k * 20 + 10); d.polygon([(540, 800), (540 + 2200 * math.cos(a), 800 + 2200 * math.sin(a)), (540 + 2200 * math.cos(b), 800 + 2200 * math.sin(b))], fill=f2)
    raster(im, TINTE, (0, 900, W, H), 10, 30, 60); return im
@lru_cache(None)
def muetze():
    def z(d, s, im):
        P = lambda p: [(a * s, b * s) for a, b in p]
        p = [(50, 200), (80, 100), (170, 40), (280, 70), (350, 170), (300, 180), (260, 140), (270, 205)]
        d.polygon(P(p), fill=(255, 40, 60)); d.line(P(p + p[:2]), fill=TINTE, width=12 * s, joint="curve"); d.ellipse((290 * s, 150 * s, 370 * s, 230 * s), fill=(255, 255, 255), outline=TINTE, width=10 * s); d.rounded_rectangle((26 * s, 180 * s, 292 * s, 246 * s), 32 * s, fill=(255, 255, 255), outline=TINTE, width=11 * s)
    return sprite(390, 260, z)
@lru_cache(None)
def okto_m(ph, gr):
    o = maskottchen.okto_sprite(gr, "alert", ph / 16 * 2 * math.pi / 1.7); r = Image.new("RGBA", (o.width, o.height + gr // 2), (0, 0, 0, 0)); r.paste(o, (0, gr // 2))
    m = muetze(); k = gr * .68 / 266; m = m.resize((int(m.width * k), int(m.height * k)), Image.LANCZOS); r.alpha_composite(m, (int(r.width / 2 - 160 * k), int(gr // 2 + o.height * .37 - gr * .60 - 215 * k))); return r
def okt(t, gr): return okto_m(int(t * 1.7 / (2 * math.pi) * 16) % 16, gr)

# ---------- Auge im Schnitt, Pupille, Fasern ----------
@lru_cache(None)
def augapfel():
    def z(d, s, im):
        E = lambda x, y, r, f, w=0: d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=f, outline=TINTE if w else None, width=w * s)
        E(110, 400, 98, (150, 240, 255), 14); E(410, 400, 380, (255, 244, 236), 16); E(410, 400, 330, (74, 30, 96))
        d.pieslice((0, 0, 0, 0), 0, 1); d.polygon([(20 * s, 300 * s), (100 * s, 300 * s), (100 * s, 500 * s), (20 * s, 500 * s)], fill=(74, 30, 96))
        d.ellipse((70 * s, 270 * s, 170 * s, 530 * s), fill=(190, 240, 255), outline=TINTE, width=11 * s)
        d.arc((92 * s, 82 * s, 728 * s, 718 * s), -62, 62, fill=TINTE, width=66 * s); d.arc((104 * s, 94 * s, 716 * s, 706 * s), -60, 60, fill=GOLD, width=42 * s); d.arc((112 * s, 102 * s, 708 * s, 698 * s), -54, 54, fill=(255, 246, 180), width=12 * s)
    return sprite(810, 800, z, 2)
def strahl(d, p, k, farbe, br=26):
    """Linienzug bis Anteil k zeichnen"""
    L = [math.dist(a, b) for a, b in zip(p, p[1:])]; r = sum(L) * k; q = [p[0]]
    for (a, b), l in zip(zip(p, p[1:]), L):
        if r <= 0: break
        f = min(1, r / l); q.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); r -= l
    if len(q) > 1:
        for w, f in ((br + 16, TINTE), (br, farbe)):
            d.line(q, fill=f, width=w, joint="curve"); x, y = q[-1]; d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=f)
def grossauge(im, auf, f, hell):
    im2 = Image.new("RGB", (W, H)); im2.paste(im); d = ImageDraw.Draw(im2); x, y = 540, 800
    E = lambda a, b, g: d.ellipse((x - a, y - b, x + a, y + b), fill=g)
    E(462, 462, TINTE); E(444, 444, (92, 50, 44)); E(384, 384, TINTE); E(366, 366, (150, 92, 40))
    for k in range(48): a = math.radians(k * 7.5); d.line((x + 120 * math.cos(a), y + 120 * math.sin(a), x + 350 * math.cos(a), y + 350 * math.sin(a)), fill=(196, 130, 56), width=9)
    a, b = lerp(230, 320, auf), lerp(50, 300, auf); E(a + 14, b + 14, TINTE); E(a, b, f); E(a * .78, b * .74, hell); d.ellipse((x - 270, y - 290, x - 150, y - 180), fill=(255, 255, 255)); im.paste(im2)

def bild(S, t):
    k, a, b = S.szene(t); u = t - a
    if k == 0:
        w = S.wort(1, 2); q = ease((t - S.a(1) - .1) / .35); im = sommer().copy()
        if q > 0:                                     # Winter wischt von rechts herein
            x = int(W * (1 - q)); im.paste(winter().crop((x, 0, W, H)), (x, 0))
            if q < 1: ImageDraw.Draw(im).rectangle((x - 10, 0, x + 10, H), fill=(255, 255, 255))
            else: schnee(im, t)
        st = int(8 * ease((t - S.a(1) - .3) / .5)); pu = 1.08 + .10 * math.sin(t * 6)
        setz_rentier(im, 540, 810 + 8 * math.sin(t * 2.2), .86, st, pu)
        im = zoom(im, 1 + .30 * ease(t / 1.6) - .30 * ease((t - S.a(1)) / .5) + .16 * ease((t - S.a(1) - .8) / 2), 540, 860)
        if t < S.a(1): setze(im, text("GOLD!", 150, GELB), 540, 215, feder((t + .25) / .4), 3)
        elif t < S.a(2) - .1: setze(im, text("BLAU?!", 160, TUERKIS), 540, 215, feder((t - S.wort(1, 5) + .3) / .4), -3)
        else: setze(im, okt(t, 230), 850, lerp(1500, 1180, feder((t - S.a(2) + .1) / .6))); setze(im, text("ECHT!", 150, GELB), 540, 215, feder((t - S.wort(2, 4)) / .4), 3)
        return im
    if k == 1:
        im = strahlen((230, 90, 40), (246, 112, 50)).copy(); setze(im, augapfel(), 590, 800, .6 + .4 * feder(u / .5)); d = ImageDraw.Draw(im)
        q = (t - S.a(3) - .7) / .7
        for v in (-1, 1):
            y0 = 800 + v * 70; y1 = 800 + v * 130; strahl(d, [(-60, y0 - v * 30), (300, y0), (840, y1)], max(0, min(1, q)), (255, 255, 255))
            strahl(d, [(840, y1), (330, 800 + v * 24), (-60, 800 + v * 10)], max(0, min(1, (t - S.a(4)) / .8)), GOLD, 30)
        if t > S.wort(3, 5) - .1: setze(im, text("SPIEGEL", 130, GELB), 540, 250, feder((t - S.wort(3, 5) + .1) / .4), -3)
        return im
    if k == 2:
        im = strahlen((40, 30, 120), (54, 42, 150)).copy(); auf = ease((t - S.a(5) - .5) / 2.0); grossauge(im, auf, (24, 14, 50), mix((60, 40, 80), (40, 60, 150), auf)); schnee(im, t)
        if t > S.wort(5, 7) - .1: setze(im, text("WEIT OFFEN!", 112, GELB), 540, 215, feder((t - S.wort(5, 7) + .1) / .4), 3)
        return im
    if k == 3:                                        # Fasern im Spiegel werden zusammengepresst
        q = ease((t - S.wort(7, 1) + .1) / 1.6); im = strahlen(mix((190, 110, 20), (20, 60, 190), round(q, 1)), mix((210, 128, 30), (30, 78, 214), round(q, 1))).copy(); d = ImageDraw.Draw(im)
        hh = lerp(330, 205, q); zitter = 5 * math.sin(t * 40) * (1 if 0 < q < 1 else 0); d.rounded_rectangle((84, 800 - hh - 80, 996, 800 + hh + 80), 60, fill=(36, 18, 66), outline=TINTE, width=16)
        for j in range(5):
            for i in range(7 if j % 2 == 0 else 6):
                x = 540 + (i - (3 if j % 2 == 0 else 2.5)) * 122 + zitter; y = 800 + (j - 2) * hh / 2; f = mix(GOLD, BLAU, q); r = 50
                d.ellipse((x - r, y - r, x + r, y + r), fill=f, outline=TINTE, width=9); d.ellipse((x - 26, y - 30, x - 4, y - 10), fill=mix((255, 250, 200), (190, 240, 255), q))
        if t > S.wort(6, 4) - .1:
            pf = feder((t - S.wort(6, 4) + .1) / .4); sh = 16 * math.sin(t * 8)
            for x in (300, 780): setze(im, druckpfeil(-90), x, 800 - hh - 190 + sh, pf * .8); setze(im, druckpfeil(90), x, 800 + hh + 190 - sh, pf * .8)
        if t > S.wort(7, 10) - .1: setze(im, text("BLAU!", 150, TUERKIS), 540, 190, feder((t - S.wort(7, 10) + .1) / .4), -3)
        elif t > S.wort(6, 4) - .1: setze(im, text("DRUCK!", 150, GELB), 540, 190, feder((t - S.wort(6, 4) + .1) / .4), 3)
        return im
    im = winter().copy(); ende = S.a(10); st = 8 - int(8 * ease((t - ende - .9) / .5)); setz_rentier(im, 540 - 150 * ease((t - S.a(9) + .3) / .5), 830 + 8 * math.sin(t * 2.2), .80, st, 1.1 + .1 * math.sin(t * 6)); schnee(im, t)
    im = zoom(im, 1.6 - .6 * ease((t - S.a(9) + .4) / .7), 540, 880)
    if t > S.a(9) - .2: setze(im, okt(t, 300), lerp(1400, 800, feder((t - S.a(9) + .2) / .6)), 1090 + 10 * math.sin(t * 4))
    if S.wort(8, 5) - .1 < t < S.a(9) - .25: setze(im, text("LICHTFÄNGER!", 100, TUERKIS), 540, 215, feder((t - S.wort(8, 5) + .1) / .4), -3)
    if t > S.a(9) - .05: q = feder((t - S.a(9) + .05) / .4); setze(im, text("FROHE", 120, GELB), 540, 170, q, 3); setze(im, text("WEIHNACHTEN!", 100, (255, 70, 90)), 540, 300, q, 3)
    return im
@lru_cache(None)
def druckpfeil(w): return pfeil(230, 70, PINK).rotate(w, expand=True)

if __name__ == "__main__": szene.start(sys.modules[__name__])
