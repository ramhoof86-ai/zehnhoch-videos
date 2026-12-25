#!/usr/bin/env python3
"""Folge 19 (25.12.2026): Warum riecht Weihnachten nach Kindheit? (Bildsystem 2.0)
Aufbau: Kueche mit Zimtstern-Uhr -> Zeittunnel -> Kinderzimmer -> Schaltstelle im Kopf -> Abkuerzung durch die Nase
-> Schneekugel -> Abdruck im Teig -> zurueck in die Kueche (Schleife)"""
import sys, os, math, random
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Dieses Plätzchen ist eine Zeitmaschine.", "Ein Atemzug, und du bist wieder sechs.",
  "Bilder und Geräusche laufen im Gehirn durch eine Schaltstelle.", "Düfte nehmen die Abkürzung.",
  "Sie landen direkt bei den Gefühlen.", "Gleich nebenan sitzt dein Gedächtnis.",
  "In einer Studie weckten Düfte besonders oft Erinnerungen aus der Kindheit.",
  "Wahrscheinlich, weil du Zimt und Tanne damals zum ersten Mal gerochen hast.", "Das erste Mal bleibt hängen.",
  "Frohe Weihnachten, und jetzt tief einatmen.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 2, 3, 6, 7, 9]
ZEIGE = {}
ROT, WEISS, ZIMT, TEIG = (255, 50, 70), (255, 255, 255), (190, 104, 48), (246, 208, 140)
mix = lambda a, b, k: tuple(int(lerp(a[i], b[i], k)) for i in range(3))

# ---------- Bausteine ----------
def glatt(p, n=12, zu=True):
    """weiche Kurve durch Punkte (Catmull-Rom)"""
    o = []; m = len(p)
    for i in range(m if zu else m - 1):
        g = (lambda j: p[(i + j) % m]) if zu else (lambda j: p[min(max(i + j, 0), m - 1)])
        a, b, c, e = (g(j) for j in (-1, 0, 1, 2))
        for q in range(n):
            t = q / n; o.append(tuple(.5 * (2 * b[v] + (c[v] - a[v]) * t + (2 * a[v] - 5 * b[v] + 4 * c[v] - e[v]) * t * t + (3 * b[v] - a[v] - 3 * c[v] + e[v]) * t ** 3) for v in (0, 1)))
    return o if zu else o + [p[-1]]
def sternpunkte(x, y, r, ri=.58, n=6, w=-90, rund=False):
    return [(x + math.cos(math.radians(w + k * 180 / n)) * (r if k % 2 == 0 else r * ri), y + math.sin(math.radians(w + k * 180 / n)) * (r if k % 2 == 0 else r * ri)) for k in range(2 * n)]
def linie(d, p, f, w):
    d.line(p, fill=f, width=int(w), joint="curve")
    for x, y in (p[0], p[-1]): d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=f)
def duft(im, p, t, dick=46, amp=26, farben=(PINK, (255, 150, 205))):
    """Duftband: Punkte p, wellt sich mit der Zeit"""
    p = glatt(p, 16, False); o = []
    for i, (x, y) in enumerate(p):
        a, b = p[max(0, i - 1)], p[min(len(p) - 1, i + 1)]; l = math.dist(a, b) or 1; v = amp * math.sin(i * .28 - t * 7) * min(1, i / 10, (len(p) - 1 - i) / 6 + .25)
        o.append((x - (b[1] - a[1]) / l * v, y + (b[0] - a[0]) / l * v))
    d = ImageDraw.Draw(im); linie(d, o, TINTE, dick + 20); linie(d, o, farben[0], dick); q = [(x - dick * .16, y - dick * .16) for x, y in o]; linie(d, q, farben[1], dick * .3); return o
@lru_cache(None)
def plaetzchen(gr):
    """Zimtstern mit Zuckerguss, darauf ein Zifferblatt ohne Zeiger"""
    def z(d, s, im):
        c = 300 * s; P = lambda r, dx=0: glatt([(a + dx, b + dx) for a, b in sternpunkte(c, c, r * s, .68)], 8)
        d.polygon(P(292), fill=TINTE); d.polygon(P(274), fill=ZIMT); d.polygon(P(236), fill=(120, 58, 34)); d.polygon(P(230), fill=(255, 250, 240))
        r = random.Random(5)
        for _ in range(26):
            a, q = r.random() * 6.28, r.uniform(205, 225); x, y = c + math.cos(a) * q * s, c + math.sin(a) * q * s; f = r.choice([PINK, TUERKIS, GELB, GRUEN]); d.ellipse((x - 8 * s, y - 8 * s, x + 8 * s, y + 8 * s), fill=f, outline=TINTE, width=3 * s)
        for k in range(12):
            a = math.radians(k * 30); l = 28 if k % 3 == 0 else 16; d.line((c + math.cos(a) * 148 * s, c + math.sin(a) * 148 * s, c + math.cos(a) * (148 - l) * s, c + math.sin(a) * (148 - l) * s), fill=TINTE, width=(13 if k % 3 == 0 else 8) * s)
        d.ellipse((c - 168 * s, c - 168 * s, c + 168 * s, c + 168 * s), outline=ROT, width=11 * s)
    return sprite(600, 600, z).resize((gr, gr), Image.LANCZOS)
def keks_uhr(im, x, y, gr, w, dreh=0):
    setze(im, plaetzchen(600), x, y, gr / 600, dreh); d = ImageDraw.Draw(im); k = gr / 600
    for a, l, b in ((w / 12 - 60, 84, 24), (w - 90, 124, 17)):
        a = math.radians(a); e = (x + math.cos(a) * l * k, y + math.sin(a) * l * k); linie(d, [(x, y), e], TINTE, (b + 14) * k); linie(d, [(x, y), e], ROT, b * k)
    d.ellipse((x - 20 * k, y - 20 * k, x + 20 * k, y + 20 * k), fill=TINTE)
@lru_cache(None)
def okto(ph, gr, mood="alert"): return maskottchen.okto_sprite(gr, mood, ph / 16 * 2 * math.pi / 1.7)
def okt(t, gr, mood="alert"): return okto(int(t * 1.7 / (2 * math.pi) * 16) % 16, gr, mood)
@lru_cache(None)
def bommel():
    """Strickmuetze fuer den kleinen Okto"""
    def z(d, s, im):
        d.pieslice((30 * s, 60 * s, 270 * s, 330 * s), 180, 360, fill=TUERKIS, outline=TINTE, width=12 * s)
        for k in range(3): d.arc((30 * s, (84 + k * 34) * s, 270 * s, (330 + k * 34) * s), 200, 340, fill=WEISS, width=9 * s)
        d.rounded_rectangle((16 * s, 176 * s, 284 * s, 232 * s), 24 * s, fill=ROT, outline=TINTE, width=12 * s); d.ellipse((105 * s, 6 * s, 195 * s, 96 * s), fill=WEISS, outline=TINTE, width=12 * s)
    return sprite(300, 240, z)
@lru_cache(None)
def klein(ph, gr):
    o = okto(ph, gr); r = Image.new("RGBA", (o.width, o.height + gr // 2), (0, 0, 0, 0)); r.paste(o, (0, gr // 2)); m = bommel(); k = gr * .66 / 268; m = m.resize((int(300 * k), int(240 * k)), Image.LANCZOS)
    r.alpha_composite(m, (r.width // 2 - m.width // 2, int(gr / 2 + o.height * .37 - gr * .47 - 176 * k))); return r
def kl(t, gr): return klein(int(t * 1.7 / (2 * math.pi) * 16) % 16, gr)
@lru_cache(None)
def baum(b, h):
    """Weihnachtsbaum mit Stern, ohne Lichter"""
    def z(d, s, im):
        P = lambda p: [(x * b * s, y * h * s) for x, y in p]
        d.polygon(P([(.44, .86), (.56, .86), (.56, .99), (.44, .99)]), fill=(130, 70, 40), outline=TINTE); q = []
        for y0, y1, w in ((.60, .90, .47), (.36, .68, .37), (.12, .44, .26)):
            zack = [(.5 - w + 2 * w * i / 8, y1 - (.035 if i % 2 else 0)) for i in range(9)]; p = P([(.5, y0)] + zack[::-1]); d.polygon(p, fill=(24, 160, 90)); d.line(p + p[:2], fill=TINTE, width=12 * s, joint="curve")
            d.line(P([(.5 - w * .55, lerp(y0, y1, .62)), (.5, lerp(y0, y1, .80)), (.5 + w * .62, lerp(y0, y1, .66))]), fill=GELB, width=9 * s, joint="curve")
        p = sternpunkte(.5 * b * s, .10 * h * s, .10 * h * s * .9, .45, 5); d.polygon(p, fill=GELB); d.line(p + p[:2], fill=TINTE, width=10 * s, joint="curve")
    return sprite(b, h, z, 2)
KUG = [(.34, .82), (.62, .84), (.76, .79), (.50, .74), (.24, .86), (.38, .60), (.60, .58), (.70, .63), (.50, .50), (.42, .38), (.58, .37), (.50, .28)]
def baum_an(im, x, y, b, h, t):
    setze(im, baum(b, h), x, y); d = ImageDraw.Draw(im)
    for i, (a, q) in enumerate(KUG):
        f = [PINK, TUERKIS, GELB, ORANGE, WEISS][(i + int(t * 4)) % 5]; r = b * .036 * (1.15 if (i + int(t * 4)) % 2 else .95); X, Y = x + (a - .5) * b, y + (q - .5) * h; d.ellipse((X - r, Y - r, X + r, Y + r), fill=f, outline=TINTE, width=max(3, b // 110))
FL = [(random.Random(i).random(), random.Random(i + 77).random(), 4 + i % 6, 80 + 31 * (i % 6)) for i in range(60)]

# ---------- Kueche (Anfang und Schluss) ----------
@lru_cache(None)
def kueche():
    im = Image.new("RGB", (W, H), (16, 150, 150)); d = ImageDraw.Draw(im)
    for y in range(0, 1240, 135):                                 # Fliesen
        for x in range(-1, 9): X = x * 135 + (67 if y // 135 % 2 else 0); d.rounded_rectangle((X + 5, y + 5, X + 130, y + 130), 12, fill=(24, 172, 168) if (x + y // 135) % 3 else (40, 194, 186))
    raster(im, (8, 90, 110), (0, 500, W, 1240), 10, 30, 90); d = ImageDraw.Draw(im)
    d.rectangle((0, 1240, W, H), fill=(214, 96, 52)); d.rectangle((0, 1240, W, 1262), fill=TINTE); d.rectangle((0, 1262, W, 1290), fill=(255, 146, 84))
    for y, x in ((1370, 80), (1530, 500), (1680, 200), (1800, 700)): d.line((x, y, x + 330, y), fill=(170, 66, 40), width=9)
    k = glatt([(-20, 60), (200, 130), (430, 70), (660, 135), (890, 72), (1100, 120)], 10, False); d.line(k, fill=TINTE, width=9, joint="curve"); return im
def kueche_t(t, zeiger, saug=0.0):
    im = kueche().copy(); d = ImageDraw.Draw(im)
    for i in range(9):
        x = 60 + i * 120; y = 100 + 34 * math.sin(i * 1.45 - .9); f = [PINK, GELB, GRUEN, ORANGE][(i + int(t * 3)) % 4]; d.ellipse((x - 22, y, x + 22, y + 58), fill=f, outline=TINTE, width=8)
    # Okto taucht hinter der Tischkante auf, der Duft zieht zu ihm hinunter
    o = okt(t, 330); nase = (540, 1190); setze(im, o, 540, 1215 - 12 * math.sin(t * 3) - 26 * saug)
    kx, ky = 540, 600 + 10 * math.sin(t * 2.4); s = 1 + .05 * math.sin(t * 5)
    for v, ph in ((-1, 0), (1, 1.7)): duft(im, [(kx + v * 190, ky + 130), (kx + v * 360, ky + 270), (kx + v * 350, ky + 440), (nase[0] + v * 150, nase[1] - 10)], t + ph, 38 + 16 * saug, 22 + 10 * saug, (PINK, (255, 160, 210)) if v < 0 else (ORANGE, (255, 206, 130)))
    keks_uhr(im, kx, ky, 620 * s, zeiger, 7 * math.sin(t * 2.1)); return im

# ---------- Zeittunnel ----------
def tunnel(t):
    f = [PINK, (90, 20, 150), ORANGE, (40, 20, 110), TUERKIS, (120, 24, 140)]; im = Image.new("RGB", (W, H), TINTE); d = ImageDraw.Draw(im); q = t * 5.0; n = int(q)
    for i in range(11, -1, -1):
        r = 60 * 1.5 ** (i + (q - n)) ; d.polygon(sternpunkte(540, 800, r * 1.08, .72, 6, t * 160 + i * 14), fill=TINTE); d.polygon(sternpunkte(540, 800, r, .72, 6, t * 160 + i * 14), fill=f[(i - n) % 6])
    return im

# ---------- Kinderzimmer ----------
@lru_cache(None)
def zimmer():
    im = Image.new("RGB", (W, H), (92, 44, 170)); d = ImageDraw.Draw(im)
    for j, y in enumerate(range(60, 1080, 150)):
        for x in range(60 + (90 if j % 2 else 0), W + 60, 180): d.polygon(sternpunkte(x, y, 26, .45, 5), fill=(122, 66, 206))
    d.rounded_rectangle((90, 380, 430, 800), 30, fill=(18, 20, 84), outline=TINTE, width=16); d.ellipse((270, 430, 370, 530), fill=(255, 244, 180))
    for x, y in ((140, 460), (200, 590), (350, 640), (160, 700)): d.ellipse((x, y, x + 12, y + 12), fill=WEISS)
    d.line((260, 388, 260, 792), fill=CREME, width=16); d.line((98, 600, 422, 600), fill=CREME, width=16); d.rounded_rectangle((60, 790, 460, 834), 14, fill=CREME, outline=TINTE, width=11)
    for v in (0, 1): p = [(70, 360), (240, 360), (190, 560), (70, 720)] if not v else [(450, 360), (280, 360), (330, 560), (450, 720)]; d.polygon(p, fill=ROT); d.line(p + p[:2], fill=TINTE, width=11, joint="curve")
    d.rectangle((0, 1100, W, H), fill=(236, 140, 60)); d.rectangle((0, 1086, W, 1112), fill=TINTE)
    for y in (1220, 1360, 1500, 1660): d.line((0, y, W, y), fill=(200, 104, 44), width=8)
    d.ellipse((60, 1130, 1020, 1390), fill=TUERKIS, outline=TINTE, width=14); d.ellipse((140, 1160, 940, 1360), outline=WEISS, width=12); raster(im, (50, 16, 110), (0, 300, W, 1080), 8, 30, 70); return im
@lru_cache(None)
def paket(b, h, f, g):
    def z(d, s, im):
        d.rounded_rectangle((8 * s, 60 * s, (b - 8) * s, (h - 8) * s), 10 * s, fill=f, outline=TINTE, width=11 * s); d.rectangle(((b / 2 - 16) * s, 66 * s, (b / 2 + 16) * s, (h - 14) * s), fill=g)
        for v in (-1, 1): x = b / 2 + v * 32; d.ellipse(((x - 34) * s, 12 * s, (x + 34) * s, 66 * s), fill=g, outline=TINTE, width=9 * s)
    return sprite(b, h, z)
@lru_cache(None)
def lok():
    def z(d, s, im):
        R_ = lambda b, f, r=12: d.rounded_rectangle([v * s for v in b], r * s, fill=f, outline=TINTE, width=11 * s)
        R_((20, 60, 150, 220), ROT); R_((44, 84, 122, 142), (160, 240, 255)); R_((8, 40, 164, 72), GELB); R_((140, 118, 320, 220), PINK, 22); R_((250, 58, 292, 126), TINTE); R_((238, 40, 304, 72), GELB); d.ellipse((300 * s, 140 * s, 340 * s, 184 * s), fill=GELB, outline=TINTE, width=9 * s)
        for x in (80, 180, 270): d.ellipse(((x - 38) * s, 190 * s, (x + 38) * s, 266 * s), fill=GELB, outline=TINTE, width=11 * s); d.ellipse(((x - 10) * s, 218 * s, (x + 10) * s, 238 * s), fill=TINTE)
    return sprite(350, 276, z)
@lru_cache(None)
def wagen():
    def z(d, s, im):
        d.line((0, 196 * s, 60 * s, 196 * s), fill=TINTE, width=14 * s); d.line((330 * s, 196 * s, 390 * s, 196 * s), fill=TINTE, width=14 * s); d.rounded_rectangle((40 * s, 80 * s, 350 * s, 220 * s), 16 * s, fill=GRUEN, outline=TINTE, width=12 * s); d.polygon(sternpunkte(195 * s, 150 * s, 48 * s, .45, 5), fill=GELB)
        for x in (110, 280): d.ellipse(((x - 38) * s, 190 * s, (x + 38) * s, 266 * s), fill=GELB, outline=TINTE, width=11 * s); d.ellipse(((x - 10) * s, 218 * s, (x + 10) * s, 238 * s), fill=TINTE)
    return sprite(390, 276, z)
def kinderzimmer(t, u):
    im = zimmer().copy(); baum_an(im, 780, 760, 560, 860, t); setze(im, paket(190, 200, PINK, GELB), 600, 1130); setze(im, paket(230, 170, TUERKIS, ROT), 960, 1140)
    x = lerp(-620, 330, ease(u / 1.0)) + 60 * max(0, u - .5); y = 1190 + 5 * math.sin(t * 22)
    setze(im, kl(t, 210), x, y - 178); setze(im, wagen(), x, y); setze(im, lok(), x + 372, y); d = ImageDraw.Draw(im)
    for k in range(3): q = (t * 1.6 + k / 3) % 1; r = 16 + 34 * q; X, Y = x + 465 - 130 * q, y - 120 - 170 * q; d.ellipse((X - r, Y - r, X + r, Y + r), fill=WEISS, outline=TINTE, width=7)
    return im

# ---------- Kopf im Schnitt ----------
KOPF = [(800, 1180), (770, 960), (870, 780), (930, 540), (880, 280), (720, 120), (500, 70), (300, 110), (185, 230), (160, 370), (172, 450), (142, 520), (52, 640), (92, 696), (166, 706), (140, 752), (168, 786), (142, 826), (182, 876), (190, 960), (300, 1010), (430, 990), (450, 1180)]
HIRN = [(230, 400), (250, 250), (380, 160), (560, 130), (740, 190), (840, 330), (850, 490), (770, 600), (640, 640), (500, 610), (360, 560), (260, 500)]
@lru_cache(None)
def kopf(haut, hirn, furche):
    """Profil nach links, 1000x1200"""
    def z(d, s, im):
        P = lambda p: [(a * s, b * s) for a, b in p]
        k = P(glatt(KOPF)); d.polygon(k, fill=haut); d.line(k + k[:2], fill=TINTE, width=20 * s, joint="curve")
        h = P(glatt(HIRN)); d.polygon(h, fill=hirn); d.line(h + h[:2], fill=TINTE, width=15 * s, joint="curve")
        for p in ([(300, 330), (380, 290), (400, 220), (480, 230)], [(520, 180), (560, 250), (640, 230), (690, 270)], [(740, 270), (730, 350), (800, 390)], [(690, 560), (740, 500), (800, 520)], [(300, 440), (350, 400), (400, 420)]): d.line(P(glatt(p, 10, False)), fill=furche, width=13 * s, joint="curve")
        d.arc((106 * s, 654 * s, 156 * s, 700 * s), 180, 330, fill=TINTE, width=11 * s)                    # Nasenloch
        d.arc((206 * s, 560 * s, 316 * s, 650 * s), 20, 160, fill=TINTE, width=14 * s)                      # Auge zu, geniesst
        d.line(P(glatt([(150, 790), (210, 780), (262, 742)], 8, False)), fill=TINTE, width=13 * s, joint="curve")   # Laecheln
    return sprite(1000, 1200, z, 2)
@lru_cache(None)
def wellen(f1, f2):
    """Hintergrund aus geschwungenen Baendern"""
    im = Image.new("RGB", (W, H), f1); d = ImageDraw.Draw(im)
    for k in range(-1, 9):
        y = k * 260; o = [(x, y + 70 * math.sin(x / 170)) for x in range(-20, W + 40, 20)]; d.polygon(o + [(x, v + 130) for x, v in o[::-1]], fill=f2)
    raster(im, TINTE, (0, 1000, W, H), 10, 30, 60); return im
@lru_cache(None)
def bildchen():
    def z(d, s, im):
        d.rounded_rectangle((6 * s, 6 * s, 174 * s, 154 * s), 14 * s, fill=WEISS, outline=TINTE, width=11 * s); d.rectangle((26 * s, 26 * s, 154 * s, 134 * s), fill=(90, 200, 255)); d.polygon([(26 * s, 134 * s), (80 * s, 60 * s), (112 * s, 104 * s), (128 * s, 84 * s), (154 * s, 134 * s)], fill=(40, 160, 80)); d.ellipse((112 * s, 36 * s, 142 * s, 66 * s), fill=GELB)
    return sprite(180, 160, z)
@lru_cache(None)
def note():
    def z(d, s, im):
        for f, w in ((TINTE, 16), (GELB, 0)):
            for x, y in ((44, 126), (124, 108)): d.ellipse(((x - 30 - w / 2) * s, (y - 22 - w / 2) * s, (x + 30 + w / 2) * s, (y + 22 + w / 2) * s), fill=f)
            d.line([(68 * s, 124 * s), (68 * s, 40 * s), (148 * s, 22 * s), (148 * s, 106 * s)], fill=f, width=(12 + w) * s, joint="curve"); d.line([(66 * s, 46 * s), (150 * s, 28 * s)], fill=f, width=(22 + w) * s)
    return sprite(180, 160, z)
@lru_cache(None)
def haus():
    """Schaltstelle: Waerterhaeuschen mit offenem Fenster"""
    def z(d, s, im):
        R_ = lambda b, f, r=14: d.rounded_rectangle([v * s for v in b], r * s, fill=f, outline=TINTE, width=13 * s)
        R_((40, 90, 360, 400), ORANGE); p = [(10 * s, 110 * s), (200 * s, 12 * s), (390 * s, 110 * s)]; d.polygon(p, fill=ROT); d.line(p + p[:2], fill=TINTE, width=13 * s, joint="curve"); R_((80, 140, 320, 300), (44, 22, 84)); 
        for k in range(4): d.rectangle(((60 + k * 74) * s, 330 * s, (96 + k * 74) * s, 384 * s), fill=GELB)
    return sprite(400, 410, z)
def schaltstelle(S, t, a):
    u = t - a; im = wellen((20, 60, 190), (28, 78, 214)).copy(); k = 1.06; ox, oy = 560, 860; setze(im, kopf((255, 150, 90), (255, 176, 206), (220, 100, 150)), ox, oy, k)
    X = lambda x, y: (ox + (x - 500) * k, oy + (y - 600) * k); d = ImageDraw.Draw(im)
    weg = [(-120, 560), X(130, 480), X(330, 470), X(560, 470), X(720, 440), X(830, 330)]; g = glatt(weg, 24, False)
    linie(d, g, TINTE, 74); linie(d, g, (74, 46, 140), 52)
    for i in range(0, len(g) - 4, 6): d.line((g[i], g[i + 2]), fill=GELB, width=8)
    tor = 60                                                       # Index auf der Strecke, an dem die Schranke steht
    takt = 1.15; n = int(u / takt); r = u / takt - n               # alle 1,15 s darf einer durch
    for j in range(7, -1, -1):
        p = j - n                                                 # Platz in der Schlange (0 = vorn)
        if p < -1: continue
        if p == -1: i = tor + (len(g) - 1 - tor) * ease(r * 1.6); q = 1 - ease((r - .5) / .2)
        else: i = tor - p * 20 - 20 * (1 - ease(r / .35)) + (0 if p else 0); q = 1
        i -= max(0, .45 - u) * 60
        if i < 0: continue
        x, y = g[min(len(g) - 1, int(i))]; setze(im, bildchen() if j % 2 == 0 else note(), x, y - 14, q, 7 * math.sin(t * 9 + j))
    hx, hy = X(560, 330); setze(im, haus(), hx, hy, .92); ok = okt(t, 128); setze(im, ok, hx, hy + 34)
    d = ImageDraw.Draw(im); offen = r < .4; sx, sy = X(478, 520)
    w = math.radians(-78 if offen else -2); e = (sx + 170 * math.cos(w) * -1, sy + 170 * math.sin(w)); linie(d, [(sx, sy), e], TINTE, 38); linie(d, [(sx, sy), e], WEISS, 20)
    for q in (.25, .6, .95): p, p2 = [(lerp(sx, e[0], v), lerp(sy, e[1], v)) for v in (q - .1, q)]; d.line((p, p2), fill=ROT, width=20)
    d.ellipse((sx - 24, sy - 24, sx + 24, sy + 24), fill=GELB, outline=TINTE, width=9)
    return im
@lru_cache(None)
def herz():
    def z(d, s, im):
        p = [(150 + 16 * 8.4 * math.sin(a) ** 3, 135 - 8.4 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [i * math.pi / 40 for i in range(80)]]; p = [(x * s, y * s) for x, y in p]
        d.polygon(p, fill=ROT); d.line(p + p[:2], fill=TINTE, width=14 * s, joint="curve"); d.ellipse((66 * s, 62 * s, 112 * s, 106 * s), fill=(255, 180, 190))
    return sprite(300, 290, z)
@lru_cache(None)
def truhe(auf):
    """Schatztruhe = Gedaechtnis; auf 0..6"""
    q = auf / 6
    def z(d, s, im):
        if q: d.polygon([(70 * s, 210 * s), (250 * s, 210 * s), ((250 + 60 * q) * s, (210 - 190 * q) * s), ((70 - 60 * q) * s, (210 - 190 * q) * s)], fill=(255, 240, 130, 200))
        hh = 74 * (1 - q) + 26; y = 200 - 34 * q; d.rounded_rectangle((44 * s, (y - hh) * s, 276 * s, (y + 12) * s), 26 * s, fill=(176, 88, 40), outline=TINTE, width=13 * s); d.rounded_rectangle((36 * s, 200 * s, 284 * s, 330 * s), 14 * s, fill=ORANGE, outline=TINTE, width=13 * s)
        d.rectangle((90 * s, 206 * s, 112 * s, 324 * s), fill=GELB); d.rectangle((208 * s, 206 * s, 230 * s, 324 * s), fill=GELB); d.rounded_rectangle((136 * s, 206 * s, 184 * s, 262 * s), 8 * s, fill=GELB, outline=TINTE, width=9 * s)
    return sprite(320, 340, z)
def abkuerzung(S, t, a):
    im = wellen((20, 160, 110), (30, 184, 128)).copy(); k = 1.06; ox, oy = 560, 860; X = lambda x, y: (ox + (x - 500) * k, oy + (y - 600) * k)
    setze(im, kopf((255, 206, 90), (255, 150, 190), (226, 84, 140)), ox, oy, k)
    g = [(-120, 1230), (-10, 1120), (70, 1030), X(112, 688), X(200, 590), X(330, 440), X(440, 420)]; e = ease((t - a + .05) / .95); voll = glatt(g, 16, False); nn = max(3, int(len(voll) * e))
    hx, hy = X(450, 400); tx, ty = X(690, 405); m = S.a(4); g2 = S.a(5)
    q = feder((t - g2 + .1) / .5); setze(im, truhe(int(6 * ease((t - S.wort(5, 1)) / .5))), tx, ty - 20, .92 * q)
    if t > S.a(4) - .3: setze(im, herz(), hx, hy, feder((t - S.a(4) + .3) / .5) * (.92 + .12 * abs(math.sin((t - m) * 6))))
    # Duftband waechst durch die Nase bis zum Herz, Okto surft vorn
    d = ImageDraw.Draw(im); v = voll[:nn]; duft(im, v[::16] + [v[-1]] if len(v) > 20 else v, t, 44, 15)
    x, y = v[-1]; ruhe = ease((t - S.a(4) + .1) / .5)
    if t < S.a(4) + .2: setze(im, okt(t * 2, 190), x + 10, y - 70, 1, -14 * (1 - ruhe) + 6 * math.sin(t * 9))
    else: setze(im, okt(t, 190), lerp(x + 10, hx - 10, ruhe), lerp(y - 70, hy - 205, ruhe))
    if t > S.wort(5, 4):                                            # Erinnerungen springen aus der Truhe
        for i, (sp, dx, dy) in enumerate(((lok(), -40, -230), (paket(190, 200, PINK, GELB), 150, -190))):
            w = feder((t - S.wort(5, 4) - i * .12) / .5); setze(im, sp, tx + dx * w, ty + dy * w, .55 * w, 10 * math.sin(t * 5 + i))
    return im

# ---------- Schneekugel ----------
@lru_cache(None)
def welt():
    """Inhalt der Kugel, 760x760, rund beschnitten"""
    im = verlauf(760, 760, [(0, (24, 24, 110)), (.55, (120, 70, 200)), (.8, (255, 140, 170)), (1, (255, 200, 170))]).convert("RGBA"); d = ImageDraw.Draw(im); d.ellipse((520, 90, 620, 190), fill=(255, 246, 190))
    d.polygon(glatt([(-40, 380), (150, 400), (400, 560), (600, 600), (900, 560), (900, 900), (-40, 900)], 10), fill=(236, 244, 255)); d.line(glatt([(-40, 380), (150, 400), (400, 560), (600, 600), (900, 560)], 10, False), fill=TINTE, width=9)
    d.rectangle((500, 420, 680, 580), fill=ORANGE, outline=TINTE, width=10); d.polygon([(470, 430), (590, 320), (710, 430)], fill=WEISS); d.line([(470, 430), (590, 320), (710, 430), (470, 430)], fill=TINTE, width=10, joint="curve"); d.rectangle((530, 460, 580, 510), fill=GELB, outline=TINTE, width=7); d.rectangle((606, 480, 656, 578), fill=ROT, outline=TINTE, width=7)
    im.alpha_composite(baum(200, 290), (20, 130)); return im
@lru_cache(None)
def rund():
    m = Image.new("L", (1520, 1520), 0); ImageDraw.Draw(m).ellipse((10, 10, 1510, 1510), fill=255); return m.resize((760, 760), Image.LANCZOS)
@lru_cache(None)
def sockel():
    def z(d, s, im):
        p = glatt([(60, 30), (300, 60), (540, 30), (590, 150), (560, 210), (300, 236), (40, 210), (10, 150)], 10); p = [((x + 10) * s, y * s) for x, y in p]; d.polygon(p, fill=ROT); d.line(p + p[:2], fill=TINTE, width=15 * s, joint="curve")
        for k in range(5): d.polygon(sternpunkte((110 + k * 100) * s, 140 * s, 34 * s, .45, 5), fill=GELB)
    return sprite(620, 250, z)
@lru_cache(None)
def schlitten():
    def z(d, s, im):
        d.line([(20 * s, 40 * s), (60 * s, 90 * s), (290 * s, 90 * s), (320 * s, 50 * s)], fill=TINTE, width=22 * s, joint="curve"); d.line([(22 * s, 44 * s), (62 * s, 90 * s), (288 * s, 90 * s), (318 * s, 54 * s)], fill=TUERKIS, width=9 * s, joint="curve"); d.rounded_rectangle((40 * s, 24 * s, 290 * s, 56 * s), 10 * s, fill=(196, 104, 50), outline=TINTE, width=10 * s)
    return sprite(340, 110, z)
def kugel(S, t, a):
    u = t - a; im = wellen((206, 24, 120), (226, 44, 140)).copy(); w = welt().copy(); fahrt = min(.90, u * .19 + .14)
    p = glatt([(-60, 372), (150, 400), (400, 556), (600, 604), (860, 566)], 20, False); i = min(len(p) - 1, int(fahrt * len(p))); x, y = p[i]; j = min(len(p) - 1, i + 3); n = -math.degrees(math.atan2(p[j][1] - p[i][1], p[j][0] - p[i][0])) if j > i else 0
    gr = Image.new("RGBA", (420, 460), (0, 0, 0, 0)); gr.alpha_composite(kl(t, 150).resize((375, 375)), (22, 20)); gr.alpha_composite(schlitten(), (40, 300)); gr = gr.rotate(n, Image.BICUBIC); w.alpha_composite(gr, (int(x - 210), int(y - 385))) if -200 < x - 210 and x - 210 > 0 and y - 385 > 0 else w.paste(gr, (int(x - 210), int(y - 385)), gr)
    d = ImageDraw.Draw(w)
    for f, b, r, v in FL: X = (f * 760 + 60 * math.sin(t * 2 + f * 9)) % 760; Y = (b * 760 + t * v * 1.3) % 760; d.ellipse((X - r, Y - r, X + r, Y + r), fill=WEISS)
    sch = 16 * math.sin(t * 24) * max(0, 1 - u / .9); cx, cy = 540 + sch, 740; q = .75 + .25 * feder((u + .12) / .5)
    duft(im, [(-60, 1420), (160, 1290), (60, 1000), (100, 560), (150, 200), (60, -60)], t, 44, 26); duft(im, [(1140, 1420), (930, 1290), (1030, 1000), (990, 560), (930, 200), (1030, -60)], t + 1, 44, 26, (ORANGE, (255, 206, 130)))
    setze(im, sockel(), cx, cy + 420 * q, q); k = 760 * q / 2; ImageDraw.Draw(im).ellipse((cx - k - 20, cy - k - 20, cx + k + 20, cy + k + 20), fill=TINTE)
    w = w.convert("RGB").resize((int(2 * k), int(2 * k)), Image.BILINEAR); im.paste(w, (int(cx - k), int(cy - k)), rund().resize(w.size))
    d = ImageDraw.Draw(im); d.arc((cx - k + 34, cy - k + 34, cx + k - 34, cy + k - 34), 195, 250, fill=WEISS, width=24); d.arc((cx - k + 34, cy - k + 34, cx + k - 34, cy + k - 34), 258, 266, fill=WEISS, width=24); return im

# ---------- Teig ----------
@lru_cache(None)
def blech():
    im = Image.new("RGB", (W, H), (255, 196, 30)); d = ImageDraw.Draw(im)
    for y in range(0, H, 120):
        for x in range(0, W, 120):
            if (x + y) // 120 % 2: d.rectangle((x, y, x + 119, y + 119), fill=(255, 220, 90))
    raster(im, (255, 120, 40), (0, 900, W, H), 10, 30, 90); d = ImageDraw.Draw(im)
    p = glatt([(90, 640), (300, 520), (620, 540), (930, 560), (1010, 820), (960, 1180), (700, 1300), (340, 1290), (100, 1180), (50, 900)], 12); p = [(x, y + 65) for x, y in p]; d.polygon([(x + 8, y + 26) for x, y in p], fill=TINTE); d.polygon(p, fill=TEIG); d.line(p + p[:2], fill=TINTE, width=17, joint="curve")
    r = random.Random(8)
    for _ in range(60): x, y, q = r.randint(130, 940), r.randint(690, 1290), r.choice([4, 6, 9]); d.ellipse((x - q, y - q, x + q, y + q), fill=(255, 240, 206))
    return im
@lru_cache(None)
def form():
    """Ausstechform Stern"""
    def z(d, s, im):
        p = sternpunkte(260 * s, 260 * s, 232 * s, .60)
        d.line(p + p[:2], fill=TINTE, width=58 * s, joint="curve"); d.line(p + p[:2], fill=(170, 214, 240), width=34 * s, joint="curve"); d.line(p + p[:2], fill=WEISS, width=8 * s, joint="curve")
    return sprite(520, 520, z)
@lru_cache(None)
def zimtstangen():
    def z(d, s, im):
        for y, f in ((40, (176, 92, 42)), (108, (204, 116, 56))): d.rounded_rectangle((12 * s, y * s, 388 * s, (y + 70) * s), 32 * s, fill=f, outline=TINTE, width=12 * s); d.line((60 * s, (y + 35) * s, 350 * s, (y + 35) * s), fill=(120, 58, 30), width=8 * s); d.ellipse((20 * s, (y + 12) * s, 62 * s, (y + 58) * s), fill=(110, 50, 28))
        d.rounded_rectangle((180 * s, 22 * s, 230 * s, 196 * s), 12 * s, fill=ROT, outline=TINTE, width=11 * s)
    return sprite(400, 210, z)
@lru_cache(None)
def zweig():
    def z(d, s, im):
        a = [(30, 200), (200, 150), (390, 60)]; g = glatt(a, 14, False)
        for br, f in ((22, TINTE), (10, (30, 180, 96))):
            for i in range(1, len(g) - 1, 2):
                for v in (-1, 1): x, y = g[i]; l = 78 * (1 - i / len(g) * .45); w = math.radians(-24 + v * 52); linie(d, [(x * s, y * s), ((x + l * math.cos(w)) * s, (y + l * math.sin(w)) * s)], f, br * s)
        linie(d, [(x * s, y * s) for x, y in g], TINTE, 24 * s); linie(d, [(x * s, y * s) for x, y in g], (150, 84, 44), 12 * s)
        d.ellipse((150 * s, 170 * s, 220 * s, 240 * s), fill=ROT, outline=TINTE, width=10 * s)
    return sprite(470, 260, z)
def teig(S, t, a):
    im = blech().copy(); d = ImageDraw.Draw(im); cx, cy = 530, 980; st = S.wort(8, 1); auf = ease((t - st - .45) / .4); zu = ease((t - st + .22) / .22)
    if t > st:                                                      # bleibender Abdruck
        p = sternpunkte(cx, cy, 262, .60); d.polygon(p, fill=(206, 146, 78)); d.line(p + p[:2], fill=TINTE, width=20, joint="curve"); q = sternpunkte(cx + 6, cy + 12, 226, .60); d.polygon(q, fill=mix((224, 168, 100), PINK, auf)); 
        if auf > .3:
            for k in range(12): w = math.radians(k * 30 + t * 40); r0, r1 = 300, 300 + 60 * auf; linie(d, [(cx + math.cos(w) * r0, cy + math.sin(w) * r0), (cx + math.cos(w) * r1, cy + math.sin(w) * r1)], WEISS, 16)
    # Okto schwebt mit der Ausstechform darueber und drueckt sie hinein
    hoch = 1 - zu + .8 * auf; y = cy - 260 * hoch + 8 * math.sin(t * 4) * hoch; f = 1 + .12 * hoch
    if auf < 1: setze(im, form(), cx, y, f * 1.0, 6 * math.sin(t * 3) * (1 - zu))
    else: setze(im, form(), cx, y, f * 1.0)
    setze(im, okt(t, 270), cx, y - 190, 1)
    fort = ease((t - st + .1) / .4)
    for sp, w, x0, x1, yy, dr in ((zimtstangen(), S.wort(7, 3), -300, 225, 1240, 14), (zweig(), S.wort(7, 5), 1400, 850, 1230, -6)):
        q = feder((t - w + .15) / .5)
        if t > w - .15: setze(im, sp, lerp(x0, x1, q) + (x0 - x1) * fort * .0, yy + 60 * fort, 1, dr + 4 * math.sin(t * 5))
    if st < t < st + .25: im = zoom(im, 1.05, 540 + 200 * math.sin(t * 90), 960)
    return im

# ---------- Folge ----------
def blitz(im, u, l=.18): return Image.blend(im, Image.new("RGB", (W, H), WEISS), max(0, 1 - u / l) * .9) if u < l else im
def bild(S, t):
    k, a, b = S.szene(t); u = t - a
    if k == 0:
        s1 = S.a(1); t2 = S.wort(1, 2) - .02; t3 = S.wort(1, 4) + .05    # Atemzug | Tunnel | Kinderzimmer
        if t < t2:
            im = kueche_t(t, -t * 200 - 700 * max(0, t - .5) ** 2 / 2, ease((t - s1 + .1) / .4)); z = 1.10 - .10 * ease(t / .5) + 2.6 * ease((t - s1 - .1) / (t2 - s1 - .05)) ** 2; im = zoom(im, z, 540, 640 + 130 * (1 - min(1, z - 1)))
            if .7 < t < s1 - .02: setze(im, text("TICK TACK!", 124, GELB), 540, 262, feder((t - .7) / .4), 3 * math.sin(t * 12))
            return im
        if t < t3:
            im = tunnel(t - t2); q = (t - t2) / (t3 - t2); keks_uhr(im, 540 + 330 * math.cos(q * 5), 500 + 200 * math.sin(q * 5), 230, -t * 1400, q * 500); setze(im, okt(t, 330), 540, 860, 1 - .55 * q, -q * 400); return blitz(im, t - t2, .12)
        im = kinderzimmer(t, t - t3); im = blitz(zoom(im, 1.25 - .25 * ease((t - t3) / .5), 540, 900), t - t3)
        if t > S.wort(1, 6) - .08: setze(im, text("SECHS!", 170, GELB), 540, 262, feder((t - S.wort(1, 6) + .08) / .4), -4)
        return im
    if k == 1:
        im = zoom(schaltstelle(S, t, a), 1.35 - .35 * ease(u / .6), 520, 720)
        if t > S.wort(2, 8) - .1: setze(im, text("STOPP!", 160, ROT), 540, 215, feder((t - S.wort(2, 8) + .1) / .4), -4)
        return im
    if k == 2:
        im = abkuerzung(S, t, a); im = zoom(im, 1 + .32 * ease((t - S.a(4) + .1) / .6), 560, 690)
        if S.wort(3, 3) - .1 < t < S.a(4) + .1: setze(im, text("ABKÜRZUNG!", 118, GELB), 540, 215, feder((t - S.wort(3, 3) + .1) / .4), 3)
        return im
    if k == 3:
        im = kugel(S, t, a); im = zoom(im, 1 + .10 * ease((t - a) / (b - a)), 540, 800)
        if t > S.wort(6, 10) - .1: setze(im, text("KINDHEIT!", 140, GELB), 540, 230, feder((t - S.wort(6, 10) + .1) / .4), -3)
        return im
    if k == 4:
        im = teig(S, t, a)
        if t > S.wort(8, 3) - .05: setze(im, text("BLEIBT!", 135, TUERKIS), 540, 215, feder((t - S.wort(8, 3) + .05) / .4), 4)
        return im
    st = S.a(10); im = kueche_t(t, -(t - S.dauer) * 200, ease((t - S.wort(9, 4)) / .5) * (1 - ease((t - st) / .6))); im = zoom(im, 1 + .35 * (1 - ease(u / .7)) + .10 * ease((t - S.dauer + .6) / .55), 540, 760)
    if S.wort(9, 4) - .1 < t < st - .02: setze(im, text("SCHNUPPER!", 122, GELB), 540, 262, feder((t - S.wort(9, 4) + .1) / .4), 3)
    return im

if __name__ == "__main__": szene.start(sys.modules[__name__])
