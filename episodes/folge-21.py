#!/usr/bin/env python3
"""Folge 21 (27.12.2026): Warum schwimmt ein Schiff aus Stahl? (Bildsystem 2.0, erste Folge mit "zweitem Knall", WACHSTUM.md Regel 11)
Aufbau: Schraube sinkt, Schiff schwimmt -> Okto knuellt das Schiff zur Kugel, Waage gleich schwer, Kugel versinkt (zweiter Knall, Sekunde 5-10)
-> Schnitt durch den Rumpf: Luft, Wasser drueckt nach oben -> Leck, Schiff sinkt neben die Schraube -> neue Schraube faellt (Schleife)"""
import sys, os, math, random
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Diese Schraube sinkt sofort.", "Dieses Schiff aus Stahl schwimmt.", "Dabei ist es millionenfach schwerer.",
  "Jetzt knüllen wir das Schiff zusammen.", "Gleicher Stahl, gleiches Gewicht, und es sinkt.",
  "Das Geheimnis ist die Luft im Bauch.", "Ein hohler Rumpf schiebt viel mehr Wasser weg.", "Das Wasser drückt zurück und trägt den Stahl.",
  "Läuft der Bauch voll, sinkt auch das Schiff.", "Genau wie diese Schraube.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 3, 5, 8]
ZEIGE = {}
WEISS, ROT, STAHL, STAHL_D, BLAU = (255, 255, 255), (255, 62, 72), (190, 204, 226), (118, 132, 168), (20, 120, 230)
SEE = 800                                   # Hoehe der Wasseroberflaeche

# ---------- Bausteine ----------
@lru_cache(None)
def schraube(b=230):
    """Sechskantschraube, Kopf oben"""
    h = int(b * 2.1)
    def z(d, s, im):
        q = b * s / 230; P = lambda p: [(x * q, y * q) for x, y in p]
        d.polygon(P([(70, 130), (160, 130), (160, 420), (115, 462), (70, 420)]), fill=STAHL, outline=TINTE); d.line(P([(70, 130), (70, 420), (115, 462), (160, 420), (160, 130)]), fill=TINTE, width=int(13 * q), joint="curve")
        for k in range(7): y = 190 + k * 34; d.line(P([(62, y + 16), (168, y - 12)]), fill=TINTE, width=int(12 * q))
        k = P([(15, 45), (45, 14), (185, 14), (215, 45), (215, 105), (185, 136), (45, 136), (15, 105)]); d.polygon(k, fill=STAHL)
        d.polygon(P([(150, 14), (185, 14), (215, 45), (215, 105), (185, 136), (150, 136)]), fill=STAHL_D); d.line(P([(80, 16), (80, 134)]), fill=TINTE, width=int(8 * q)); d.line(P([(150, 16), (150, 134)]), fill=TINTE, width=int(8 * q))
        d.line(k + k[:2], fill=TINTE, width=int(14 * q), joint="curve"); d.line(P([(40, 48), (40, 92)]), fill=WEISS, width=int(10 * q))
    return sprite(b, h, z)
RUMPF = [(20, 262), (150, 300), (800, 300), (965, 236), (880, 520), (840, 548), (130, 548), (80, 520)]
INNEN = [(88, 326), (160, 336), (810, 336), (908, 300), (842, 498), (820, 512), (146, 512), (118, 496)]
@lru_cache(None)
def schiff(schnitt=False, voll=0):
    """Frachter 990x570; schnitt = aufgeschnitten (innen Luft), voll = 0..20 Fuellstand"""
    def z(d, s, im):
        P = lambda p: [(x * s, y * s) for x, y in p]; w = 13 * s
        d.rectangle(P([(130, 90), (290, 300)]), fill=CREME, outline=TINTE, width=w); d.rectangle(P([(108, 66), (312, 112)]), fill=ORANGE, outline=TINTE, width=w)
        for x in (150, 200, 250): d.rectangle(P([(x, 135), (x + 30, 168)]), fill=TUERKIS, outline=TINTE, width=6 * s)
        for x in (155, 225): d.ellipse(P([(x, 200), (x + 40, 240)]), fill=TUERKIS, outline=TINTE, width=6 * s)
        d.rectangle(P([(175, 8), (240, 70)]), fill=ROT, outline=TINTE, width=w); d.rectangle(P([(180, 30), (235, 46)]), fill=WEISS)
        f = [PINK, GELB, GRUEN, TUERKIS, ORANGE, (150, 90, 255)]
        for r in range(3):
            for k in range(4 if r < 2 else 3):
                x, y = 330 + k * 118, 232 - r * 68; d.rectangle(P([(x, y), (x + 118, y + 68)]), fill=f[(k * 2 + r * 3) % 6], outline=TINTE, width=9 * s)
                for q in (30, 59, 88): d.line(P([(x + q, y + 14), (x + q, y + 54)]), fill=TINTE, width=4 * s)
        d.polygon(P(RUMPF), fill=ROT); d.polygon(P([(48, 390), (922, 390), (880, 520), (840, 548), (130, 548), (80, 520)]), fill=(176, 26, 74)); d.line(P([(48, 390), (922, 390)]), fill=WEISS, width=10 * s)
        if schnitt:
            d.polygon(P(INNEN), fill=(255, 236, 130))
            if voll:
                m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(P(INNEN), fill=255); y = int((512 - 210 * voll / 20) * s); l = Image.new("L", im.size, 0); l.paste(m.crop((0, y, *im.size)), (0, y)); im.paste((30, 130, 240, 255), (0, 0), l)
            for x in (360, 590): d.line(P([(x, 336), (x, 512)]), fill=TINTE, width=10 * s)
            d.line(P(INNEN + INNEN[:2]), fill=TINTE, width=11 * s, joint="curve")
        else:
            for x in (400, 520, 640): d.ellipse(P([(x, 326), (x + 38, 364)]), fill=TUERKIS, outline=TINTE, width=7 * s)
        d.line(P(RUMPF + RUMPF[:2]), fill=TINTE, width=15 * s, joint="curve")
    return sprite(990, 570, z, 2)
@lru_cache(None)
def kugel(n=330):
    """das zusammengeknuellte Schiff: zerbeulter Klumpen in den Farben des Frachters"""
    r = random.Random(5); m = [((k + r.uniform(-.25, .25)) / 11 * 2 * math.pi, r.choice([.33, .38, .43, .47])) for k in range(11)]
    def z(d, s, im):
        c = n * s / 2; P = lambda a, q: (c + math.cos(a) * q * n * s, c + math.sin(a) * q * n * s); w = 7 * s
        for a, f, l in ((-1.9, CREME, .47), (.5, GELB, .46), (2.5, TUERKIS, .46), (-.7, PINK, .47)):      # Reste von Bruecke und Containern
            q = [P(a - .22, .3), P(a - .17, l), P(a + .17, l), P(a + .22, .3)]; d.polygon(q, fill=f); d.line(q + q[:2], fill=TINTE, width=w, joint="curve")
        p = [P(a, q * .93) for a, q in m]; d.polygon(p, fill=ROT); kn = [P(r.uniform(0, 6.28), r.uniform(.05, .2)) for _ in range(5)]; f = [(236, 48, 62), (150, 20, 62), STAHL, (200, 34, 70), STAHL_D]
        for k in range(11):
            x = min(kn, key=lambda u: math.dist(u, p[k])); q = [p[k], p[(k + 1) % 11], x]; d.polygon(q, fill=f[(k * 3) % 5]); d.line(q + q[:1], fill=TINTE, width=w, joint="curve")
        d.line(kn + kn[:1], fill=TINTE, width=w, joint="curve")
        for k in (1, 4, 8): x, y = P(m[k][0], .22); d.line([(x - 26 * s, y - 10 * s), (x, y + 8 * s), (x + 24 * s, y - 14 * s)], fill=WEISS, width=6 * s, joint="curve")
        d.line(p + p[:2], fill=TINTE, width=14 * s, joint="curve")
    return sprite(n, n, z)
@lru_cache(None)
def okto(ph, gr, mood="alert"): return maskottchen.okto_sprite(gr, mood, ph / 16 * 2 * math.pi / 1.7)
def okt(t, gr, mood="alert"): return okto(int(t * 1.7 / (2 * math.pi) * 16) % 16, gr, mood)
@lru_cache(None)
def himmel():
    im = verlauf(W, H, [(0, (255, 70, 150)), (.25, (255, 130, 90)), (.42, (255, 220, 100)), (1, (255, 220, 100))]); d = ImageDraw.Draw(im)
    d.ellipse((700, 330, 1000, 630), fill=(255, 244, 170), outline=TINTE, width=10); raster(im, (255, 40, 130), (0, 60, W, 800), 9, 30, 70); return im
@lru_cache(None)
def wasser():
    """Wasser als Ueberzug (halb durchsichtig), oben gewellt, kachelbar um 270 px"""
    b = W + 270; lay = verlauf(b, H - SEE + 40, [(0, (0, 196, 226)), (.45, (16, 104, 214)), (1, (34, 26, 130))]).convert("RGBA")
    m = Image.new("L", lay.size, 0); d = ImageDraw.Draw(m); o = [(x, 24 + 14 * math.sin(x / 270 * 2 * math.pi)) for x in range(0, b + 1, 6)]
    d.polygon(o + [(b, lay.height), (0, lay.height)], fill=172); lay.putalpha(m); d = ImageDraw.Draw(lay); d.line(o, fill=TINTE + (255,), width=16, joint="curve"); d.line([(x, y + 14) for x, y in o], fill=(190, 255, 250, 255), width=9, joint="curve"); return lay
def see(t, dinge=(), davor=()):
    """Meer mit Dingen im Wasser: (sprite, x, y, skal, dreh); 'davor' liegt ueber dem Wasser-Ueberzug"""
    im = himmel().copy(); d = ImageDraw.Draw(im); d.rectangle((0, SEE + 6, W, H), fill=(12, 80, 190))
    for a in dinge: setze(im, *a)
    w = wasser(); im.paste(w, (-int(t * 150 % 270), SEE - 24), w); d = ImageDraw.Draw(im)
    d.ellipse((-300, 1560, 800, 2100), fill=(250, 190, 90), outline=TINTE, width=12); d.ellipse((420, 1590, 1500, 2150), fill=(255, 208, 110), outline=TINTE, width=12)
    for a in davor: setze(im, *a)
    return im
def blasen(im, x, y, t, n=9, breit=90):
    d = ImageDraw.Draw(im)
    for k in range(n):
        q = (t * .9 + k * .37) % 1; X = x + breit * math.sin(k * 2.4) + 12 * math.sin(t * 6 + k); Y = y - q * 330; r = 8 + (k * 5) % 17
        if Y > SEE + 40: d.ellipse((X - r, Y - r, X + r, Y + r), fill=(190, 250, 255), outline=TINTE, width=5)
def spritzer(im, x, u):
    if not 0 < u < .55: return
    d = ImageDraw.Draw(im)
    for k in range(11):
        a = math.radians(-160 + k * 14); v = 620 + (k * 97) % 260; X, Y, r = x + math.cos(a) * v * u, SEE + math.sin(a) * v * u + 1300 * u * u, 26 * (1 - u) + (k * 7) % 12; d.ellipse((X - r, Y - r * 1.2, X + r, Y + r * 1.2), fill=(130, 240, 255), outline=TINTE, width=7)
@lru_cache(None)
def strahlen(f1, f2, cy=800):
    im = Image.new("RGB", (W, H), f1); d = ImageDraw.Draw(im)
    for k in range(18): a, b = math.radians(k * 20), math.radians(k * 20 + 10); d.polygon([(540, cy), (540 + 2200 * math.cos(a), cy + 2200 * math.sin(a)), (540 + 2200 * math.cos(b), cy + 2200 * math.sin(b))], fill=f2)
    raster(im, TINTE, (0, 900, W, H), 10, 30, 60); return im
@lru_cache(None)
def pf_hoch(l=300): return pfeil(l, 74, GRUEN).rotate(90, expand=True)
@lru_cache(None)
def pf_seit(links): p = pfeil(230, 58, TUERKIS); return p.rotate(180) if links else p
def wank(t): return 1.6 * math.sin(t * 2.6), 10 * math.sin(t * 3.1)

# ---------- Szenen ----------
def s_raetsel(S, t):
    b, c = S.a(1), S.a(2); g, h = wank(t)
    fall = lambda u: min(1290, 850 + 560 * u ** 1.25)                       # Schraube faellt ab Bild 1
    sy = fall(max(0, t)); sx = 250
    kommt = feder((t - b + .15) / .6); schx = lerp(1700, 600, kommt) if t < c else 600
    im = see(t, [(schiff(), schx, 660 + h, .86, g)], [(schraube(), sx, sy, 1, 14 * math.sin(t * 5) if sy < 1285 else 24)])
    blasen(im, sx, sy - 150, t); spritzer(im, sx, t + .08)
    if t < b - .1: setze(im, text("PLUMPS!", 150, GELB), 540, 420, feder((t + .25) / .4), -5)
    elif t < c: im = zoom(im, 1 + .10 * ease((t - b) / 1.2), 600, 760)
    else:
        im = zoom(im, 1.10 + .16 * ease((t - c) / .5) , 560, 720); setze(im, text("SO SCHWER!", 112, GELB), 540, 285, feder((t - c - .15) / .4), 3 * math.sin(t * 11))
    return im
def s_knuell(S, t):
    a, b = S.a(3), S.a(4); u = t - a; ku = S.wort(3, 1); un = S.wort(4, 4) - .1
    if t < b - .05:
        im = strahlen((255, 196, 30), (255, 224, 80)).copy(); q = max(0, min(1, (t - ku) / 1.1)); j = 0 if q in (0, 1) else 1
        zi = 14 * j * math.sin(t * 70); setze(im, okt(t * 2, 400), 540, 760 + 8 * math.sin(t * 9))
        if q < .8:
            st = int(q * 6) / 6; sx, sy = 1 - .62 * st, 1 - .22 * st; sp = schiff(); sp = sp.resize((int(sp.width * sx), int(sp.height * sy)), Image.BILINEAR); setze(im, sp, 540 + zi, 1130, feder((u + .2) / .4), st * 40 * (1 if int(q * 6) % 2 else -1))
        else: setze(im, kugel(), 540, 1130, 1.15 * feder((q - .8) / .2 + .25))
        if 0 < q < 1:
            d = ImageDraw.Draw(im)
            for k in range(12): w = math.radians(k * 30 + int(t * 12) * 13); r0, r1 = 370, 470 + 40 * (k % 3); d.line((540 + math.cos(w) * r0, 1130 + math.sin(w) * r0 * .8, 540 + math.cos(w) * r1, 1130 + math.sin(w) * r1 * .8), fill=TINTE, width=14)
        if t > ku: setze(im, text("KNÜLL!", 150, PINK), 540, 235, feder((t - ku) / .35), 5 * math.sin(t * 16))
        return im
    if t < un:                                                             # Waage: beide gleich schwer
        im = strahlen((110, 40, 180), (138, 62, 206)).copy(); v = t - b; n = 7 * math.sin(v * 9) * max(0, 1 - v / .9); d = ImageDraw.Draw(im); w = math.radians(n)
        d.polygon([(540, 760), (680, 1330), (400, 1330)], fill=ORANGE); d.line([(540, 760), (680, 1330), (400, 1330), (540, 760)], fill=TINTE, width=14, joint="curve")
        L, Rr = (540 - 330 * math.cos(w), 800 - 330 * math.sin(w)), (540 + 330 * math.cos(w), 800 + 330 * math.sin(w)); d.line((*L, *Rr), fill=TINTE, width=48); d.line((*L, *Rr), fill=GELB, width=24)
        for X, Y in (L, Rr): d.rounded_rectangle((X - 190, Y - 40, X + 190, Y), 14, fill=TUERKIS, outline=TINTE, width=11)
        setze(im, schiff(), L[0], L[1] - 150, .41); setze(im, kugel(), Rr[0], Rr[1] - 148, .80); setze(im, text("GLEICH!", 140, GELB), 540, 300, feder((v - .15) / .4), -4); return im
    v = t - un; y = 520 + 900 * v * v if v < .55 else min(1310, 792 + 640 * (v - .55)); im = see(t, [], [(kugel(), 540, y, 1.05, -v * 70)])
    spritzer(im, 540, v - .5)
    if y > SEE + 60: blasen(im, 540, y - 120, t, 12, 150); setze(im, text("WEG IST ES!", 118, GELB), 540, 380, feder((v - .7) / .35), -4)
    return im
def s_luft(S, t):
    a, b, c = S.a(5), S.a(6), S.a(7); g, h = wank(t); y = 700 + h
    im = see(t, [], [(schiff(True), 540, y, 1.0, 0)])
    d = ImageDraw.Draw(im); lu = S.wort(5, 4) - .08
    # Wasserlinie auch vor dem Schiff andeuten
    for X in (0, 1010): d.line((X, SEE + 10, X + 70, SEE + 10), fill=(190, 255, 250), width=9)
    if t > lu:
        for k, X in enumerate((265, 515, 745)): setze(im, okt(t + k, 105, "calm") if k == 1 else text("LUFT", 64, WEISS), X, y + 140 + 8 * math.sin(t * 5 + k), feder((t - lu - .1 * k) / .4), 0)
    if t < b and t > lu: setze(im, text("LUFT!", 170, GELB), 540, 260, feder((t - lu) / .4), 4)
    if b <= t < c:
        v = t - b
        for k, X in enumerate((150, 930)): setze(im, pf_seit(k == 0), X + (-1 if k == 0 else 1) * 30 * math.sin(v * 7), 1090, feder((v - .1) / .4))
        setze(im, pf_seit(False).rotate(-90, expand=True), 540, 1130 + 26 * math.sin(v * 7), feder((v - .25) / .4)); setze(im, text("PLATZ DA!", 130, TUERKIS), 540, 260, feder((v - .1) / .4), -4)
    if t >= c:
        v = t - c
        for k, X in enumerate((230, 435, 645, 850)): setze(im, pf_hoch(), X, 1190 - 34 * abs(math.sin(v * 6 + k * .5)), feder((v - .07 * k) / .4))
        setze(im, text("HOCH DAMIT!", 122, GRUEN), 540, 260, feder((v - .1) / .4), 3 * math.sin(t * 10))
    return im
def s_leck(S, t):
    a, b, c = S.a(8), S.a(9), S.a(10); u = t - a; f = max(0, min(1, u / max(.6, S.wort(8, 4) - a))); s = ease((t - S.wort(8, 4) + .1) / max(.8, b - S.wort(8, 4) + .3))
    g, h = wank(t); y = lerp(700 + h, 1190, s); setz = lerp(1, .62, s); x = lerp(540, 680, s)
    if t < c - .02:
        im = see(t, [], [(schraube(), 170, 1290, .8, 24), (schiff(True, int(f * 20)), x, y, setz, -16 * s)])
        if u < 1.5 and s < .2: setze(im, text("LECK!", 160, ROT), 540, 260, feder((u - .05) / .35), 5 * math.sin(t * 15))
        if s > .15: blasen(im, x, y - 60, t, 14, 240)
        d = ImageDraw.Draw(im)
        if f < 1:                                                          # Wasserstrahl durch das Loch
            for k in range(6): q = (t * 2.2 + k / 6) % 1; X, Y = lerp(1010, 800, q), 880 + h + 90 * q * q; d.ellipse((X - 20, Y - 20, X + 20, Y + 20), fill=(130, 240, 255), outline=TINTE, width=6)
        if t >= b: setze(im, okt(t, 170), 400, 1080 + 10 * math.sin(t * 4), feder((t - b) / .4)); setze(im, text("ERWISCHT!", 130, GELB), 540, 420, feder((t - b - .1) / .4), -4)
        return im
    v = t - c; sy = lerp(330, 760, min(1, (v / max(.5, S.dauer - c)) ** 2))   # naechste Schraube faellt: Schleife zum Anfang
    im = see(t, [], [(schraube(), 250, sy, 1, 14 * math.sin(t * 5))]); setze(im, okt(t, 330), 770, 640 + 10 * math.sin(t * 4), feder(v / .4)); return im

def bild(S, t): return [s_raetsel, s_knuell, s_luft, s_leck][S.szene(t)[0]](S, t)

if __name__ == "__main__": szene.start(sys.modules[__name__])
