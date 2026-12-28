#!/usr/bin/env python3
"""Folge 22 (28.12.2026): Warum sieht der Loeffel im Wasserglas geknickt aus? (Bildsystem 2.0, Regel 11 "zweiter Knall")
Aufbau: Loeffel im Glas geknickt, gestrichelt der echte gerade Loeffel -> Okto zieht ihn heraus: gerade, wieder hinein: geknickt (zweiter Knall)
-> Lichtstrahl Wasser/Luft: im Wasser langsam (dichte Punkte), Knick an der Oberflaeche -> Okto sieht den Strahl geradeaus zurueck, falsche Position
-> zurueck zum Glas (Schleife)."""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Dieser Löffel ist geknickt.", "Dabei ist er völlig gerade.", "Okto zieht den Löffel heraus.", "Draußen gerade, drinnen geknickt.",
  "Schuld ist das Licht.", "Im Wasser wird es langsamer.", "Darum knickt sein Weg an der Oberfläche ab.", "Dein Auge verfolgt Strahlen geradeaus zurück.",
  "Es sieht einen Knick, den es nie gab.", "Dieser Löffel war nie kaputt.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 2, 4, 7]
ZEIGE = {}
WEISS, STAHL, STAHL_D = (255, 255, 255), (214, 224, 244), (140, 156, 196)
GX0, GY0, GB, GH = 90, 150, 900, 1200            # Ausschnitt des Glas-Sprites (Weltkoordinaten)
SURF = 880                                        # Wasseroberflaeche im Glas
GL = [(330, 700), (850, 700), (800, 1330), (380, 1330)]
RICHT = (0.30, 0.954); RL = math.hypot(*RICHT); RICHT = (RICHT[0] / RL, RICHT[1] / RL)
A0 = (470, 560); LANG = 560                       # Griffende, Laenge des Loeffels
FAKT = 0.45                                       # scheinbare Tiefe (zur Deutlichkeit uebertrieben)

def lx(y): return 330 + (y - 700) / 630 * 50
def rx(y): return 850 - (y - 700) / 630 * 50

# ---------- Loeffel im Glas ----------
@lru_cache(None)
def glas(lift, k, geist):
    """lift = Anheben entlang der Loeffelachse (px), k = Brechung 0..1 (in Zehnteln), geist = echter Loeffel gestrichelt"""
    lift, k = lift / 10.0, k / 10.0
    s = 2; P = lambda x, y: ((x - GX0) * s, (y - GY0) * s)
    im = Image.new("RGBA", (GB * s, GH * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([P(*p) for p in GL], fill=(230, 250, 255, 70))
    A = (A0[0] - RICHT[0] * lift, A0[1] - RICHT[1] * lift); T = (A[0] + RICHT[0] * LANG, A[1] + RICHT[1] * LANG)
    f = 1 - (1 - FAKT) * k
    def schein(p): return p if p[1] <= SURF else (p[0], SURF + (p[1] - SURF) * f)
    if T[1] > SURF:
        Q = (A[0] + RICHT[0] * (SURF - A[1]) / RICHT[1], SURF); pts = [A, Q, schein(T)]
    else: pts = [A, T]
    if geist and T[1] > SURF:                                             # echter, gerader Loeffel gestrichelt
        n = 16
        for i in range(0, n, 2):
            a = (Q[0] + (T[0] - Q[0]) * i / n, Q[1] + (T[1] - Q[1]) * i / n); b = (Q[0] + (T[0] - Q[0]) * (i + 1) / n, Q[1] + (T[1] - Q[1]) * (i + 1) / n)
            d.line([P(*a), P(*b)], fill=GRUEN, width=16 * s)
        d.ellipse([*P(T[0] - 22, T[1] - 22), *P(T[0] + 22, T[1] + 22)], outline=GRUEN, width=10 * s)
    for br, fa in ((46, TINTE), (28, STAHL)):                              # Stiel mit Kontur
        for a, b in zip(pts, pts[1:]): d.line([P(*a), P(*b)], fill=fa, width=br * s)
        for p in pts: d.ellipse([*P(p[0] - br / 2, p[1] - br / 2), *P(p[0] + br / 2, p[1] + br / 2)], fill=fa)
    dx, dy = pts[-1][0] - pts[-2][0], pts[-1][1] - pts[-2][1]; l = math.hypot(dx, dy); dx, dy = dx / l, dy / l; w = math.atan2(dy, dx)
    cx, cy = pts[-1][0] + dx * 34, pts[-1][1] + dy * 34                    # Loeffelkelle
    def ov(a, b, m=0.0): return [P(cx + math.cos(w) * (a + m) * math.cos(t) - math.sin(w) * (b + m) * math.sin(t), cy + math.sin(w) * (a + m) * math.cos(t) + math.cos(w) * (b + m) * math.sin(t)) for t in [i / 40 * 2 * math.pi for i in range(40)]]
    d.polygon(ov(84, 58, 8), fill=TINTE); d.polygon(ov(84, 58), fill=STAHL); d.polygon(ov(54, 34), fill=STAHL_D); d.polygon(ov(32, 18), fill=STAHL)
    wl = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(wl).polygon([P(lx(SURF), SURF), P(rx(SURF), SURF), P(rx(1330), 1330), P(lx(1330), 1330)], fill=(24, 120, 236, 120))
    im.alpha_composite(wl); d = ImageDraw.Draw(im)
    d.line([P(lx(SURF), SURF), P(rx(SURF), SURF)], fill=(190, 255, 250, 255), width=9 * s)
    d.line([P(*p) for p in GL] + [P(*GL[0])], fill=TINTE, width=15 * s, joint="curve")
    d.line([P(380, 740), P(404, 1250)], fill=WEISS + (200,), width=9 * s)
    return im.resize((GB, GH), Image.LANCZOS)
def setz_glas(im, lift=0.0, k=1.0, geist=False):
    g = glas(int(round(lift * 10)), int(round(k * 10)), geist); im.paste(g, (GX0, GY0), g)
    return (A0[0] - RICHT[0] * lift, A0[1] - RICHT[1] * lift)

@lru_cache(None)
def okto(ph, gr, mood="alert"): return maskottchen.okto_sprite(gr, mood, ph / 16 * 2 * math.pi / 1.7)
def okt(t, gr, mood="alert"): return okto(int(t * 1.7 / (2 * math.pi) * 16) % 16, gr, mood)
@lru_cache(None)
def strahlen(f1, f2, cy=800):
    im = Image.new("RGB", (W, H), f1); d = ImageDraw.Draw(im)
    for k in range(18): a, b = math.radians(k * 20), math.radians(k * 20 + 10); d.polygon([(540, cy), (540 + 2200 * math.cos(a), cy + 2200 * math.sin(a)), (540 + 2200 * math.cos(b), cy + 2200 * math.sin(b))], fill=f2)
    raster(im, TINTE, (0, 900, W, H), 10, 30, 60); return im
def arm(im, von, nach, t):
    """Oktos Arm als geschwungene dicke Linie von 'von' nach 'nach'"""
    d = ImageDraw.Draw(im); mx, my = (von[0] + nach[0]) / 2 + 40 * math.sin(t * 5), (von[1] + nach[1]) / 2 + 90
    pts = [((1 - q) ** 2 * von[0] + 2 * q * (1 - q) * mx + q * q * nach[0], (1 - q) ** 2 * von[1] + 2 * q * (1 - q) * my + q * q * nach[1]) for q in [i / 24 for i in range(25)]]
    for br, fa in ((54, TINTE), (36, (226, 104, 92))):
        d.line(pts, fill=fa, width=br, joint="curve")
        for p in (pts[0], pts[-1]): d.ellipse((p[0] - br / 2, p[1] - br / 2, p[0] + br / 2, p[1] + br / 2), fill=fa)

# ---------- Strahlen-Zeichnung (Szene 3 und 4) ----------
OB = 850                                         # Wasseroberflaeche im Schaubild
B = (300, 1250); Q = (471, OB); E = (770, 360); BS = (300, 1128)   # echte Kelle, Austritt, Auge, scheinbare Kelle
@lru_cache(None)
def becken():
    """Luft oben (Hintergrund bleibt), Wasserblock unten mit Wellenkante; Loeffelkelle (echt) im Wasser"""
    s = 2; im = Image.new("RGBA", (W * s, 700 * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y0 = OB - 150
    wasser = verlauf(W, 1050 - 0, [(0, (0, 196, 226)), (.4, (16, 104, 214)), (1, (34, 26, 130))]).convert("RGBA").resize((W * s, 1050 * s))
    m = Image.new("L", (W * s, 700 * s), 0); md = ImageDraw.Draw(m); o = [(x * s, (150 + 8 * math.sin(x / 200 * 2 * math.pi)) * s) for x in range(0, W + 1, 6)]
    md.polygon(o + [(W * s, 700 * s), (0, 700 * s)], fill=170); lay = wasser.crop((0, 0, W * s, 700 * s)); lay.putalpha(m); im.alpha_composite(lay)
    d.line(o, fill=TINTE + (255,), width=14 * s, joint="curve"); d.line([(x, y + 14 * s) for x, y in o], fill=(190, 255, 250, 255), width=8 * s, joint="curve")
    return im.resize((W, 700), Image.LANCZOS)
@lru_cache(None)
def kelle(w, gr=1.0, alpha=255):
    def z(d, s, im):
        c = 100 * s; P = lambda x, y: (c + x * s, c + y * s)
        e = lambda a, b, m=0: [P(math.cos(t) * (a + m), math.sin(t) * (b + m)) for t in [i / 40 * 2 * math.pi for i in range(40)]]
        d.polygon(e(84, 58, 8), fill=TINTE + (alpha,)); d.polygon(e(84, 58), fill=STAHL + (alpha,)); d.polygon(e(54, 34), fill=STAHL_D + (alpha,)); d.polygon(e(32, 18), fill=STAHL + (alpha,))
        d.line([P(-84, 0), P(-250, 0)], fill=TINTE + (alpha,), width=46 * s); d.line([P(-84, 0), P(-250, 0)], fill=STAHL + (alpha,), width=28 * s)
    return sprite(200, 200, z)
def stern(im, x, y, r, f=GELB):
    d = ImageDraw.Draw(im); p = [(x + math.cos(i * math.pi / 8) * (r if i % 2 == 0 else r * .5), y + math.sin(i * math.pi / 8) * (r if i % 2 == 0 else r * .5)) for i in range(16)]
    d.polygon(p, fill=f); d.line(p + p[:2], fill=TINTE, width=9, joint="curve")
def punkte(im, a, b, t, dicht, bis=1.0):
    """Lichtpunkte entlang a->b, dicht = Abstand in px; bewegen sich in Richtung b"""
    d = ImageDraw.Draw(im); l = math.dist(a, b); n = int(l * bis / dicht)
    for i in range(n + 1):
        q = ((i * dicht + (t * dicht * 3.2) % dicht) / l)
        if q > bis: continue
        x, y = lerp(a[0], b[0], q), lerp(a[1], b[1], q); d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=GELB, outline=TINTE, width=6)
def strich(im, a, b, br, farbe, bis=1.0):
    d = ImageDraw.Draw(im); b = (lerp(a[0], b[0], bis), lerp(a[1], b[1], bis)); d.line([a, b], fill=TINTE, width=br + 12); d.line([a, b], fill=farbe, width=br)
def gestrichelt(im, a, b, farbe, bis=1.0, br=10, n=22):
    d = ImageDraw.Draw(im)
    for i in range(0, n, 2):
        q0, q1 = i / n, min(bis, (i + 1) / n)
        if q0 >= bis: break
        d.line([(lerp(a[0], b[0], q0), lerp(a[1], b[1], q0)), (lerp(a[0], b[0], q1), lerp(a[1], b[1], q1))], fill=farbe, width=br)

# ---------- Szenen ----------
def s_glas(S, t):
    """Szene 1: Rätsel (Satz 0-1)"""
    a, b = S.a(0), S.a(1)
    im = strahlen((20, 170, 215), (46, 198, 238)).copy()
    geist = t > S.wort(1, 2) - .05                                         # "völlig gerade": echter Loeffel erscheint gestrichelt
    setz_glas(im, 0, 1, geist); setze(im, okt(t, 190), 170, 1160, 1.0)
    d = ImageDraw.Draw(im)
    if t < b - .25: setze(im, text("KNICK!", 150, GELB), 540, 330, feder((t + .2) / .4), -5)
    return zoom(im, 1 + .08 * ease((t - a) / 2.5), 600, 1000)
def s_okto(S, t):
    """Szene 2: Okto zieht den Loeffel heraus (gerade!) und taucht ihn wieder ein (geknickt!) - zweiter Knall"""
    a = S.a(2); u0 = S.wort(2, 1) - .1; w3 = S.wort(3, 0); w4 = S.wort(3, 2); w5 = S.wort(3, 3)
    hoch = ease((t - u0) / (S.wort(3, 0) - u0 + .1)); runter = ease((t - (w4 - .2)) / .9)
    lift = 330 * hoch * (1 - runter)
    k = 1.0 if lift < 110 else 1.0
    im = strahlen((255, 66, 150), (255, 100, 176)).copy()
    sp = setz_glas(im, lift, k); okt_c = (210, 470 - 14 * hoch * math.sin(t * 8))
    setze(im, okt(t * 2, 200), *okt_c, 1.0); arm(im, (okt_c[0] + 60, okt_c[1] - 10), (sp[0], sp[1] + 6), t)
    if hoch > .85 and runter < .1: setze(im, text("GERADE!", 150, GRUEN), 560, 1500 - 1500 + 215, feder((t - (w3 + .1)) / .35), -4)
    if runter > .7: setze(im, text("KNICK!", 150, GELB), 560, 215, feder((runter - .7) / .25), 5)
    return im
def strahl_szene(t, farbe, ptn=None):
    im = strahlen(*farbe).copy(); im.paste(becken(), (0, OB - 150), becken()); return im
def s_licht(S, t):
    """Szene 3: Lichtweg (Satz 4-6)"""
    a, b, c = S.a(4), S.a(5), S.a(6); im = strahl_szene(t, ((255, 200, 30), (255, 226, 90)))
    v = min(1, max(0, (t - a) / max(.6, b - a - .15)))
    ku = lerp(0, 1, v)
    setze(im, kelle(1), *B, 1.0)
    d = ImageDraw.Draw(im)
    strich(im, B, Q, 12, WEISS, min(1, ku * 2)) if ku < .5 else strich(im, B, Q, 12, WEISS)
    if ku > .5: strich(im, Q, E, 12, WEISS, min(1, (ku - .5) * 2))
    okto_c = (E[0] + 120, E[1] - 20); setze(im, okt(t, 170, "calm"), *okto_c, 1.0)
    # Lichtpunkte: im Wasser dicht (langsam), in der Luft weit (schnell)
    if t > b - .05:
        punkte(im, B, Q, t, 46); punkte(im, Q, E, t, 150)
        pass
    if t > c: stern(im, Q[0], Q[1], 70 + 10 * math.sin(t * 14))
    if t < b + .5 and t > a: setze(im, text("LICHT!", 150, TUERKIS), 540, 230, feder((t - a) / .35), -4)
    return im
def s_auge(S, t):
    """Szene 4: Auge denkt gerade (Satz 7-8), danach Glas (Satz 9-10, Schleife)"""
    a, b, c = S.a(7), S.a(8), S.a(9)
    if t >= c:
        v = t - c; im = strahlen((20, 170, 215), (46, 198, 238)).copy(); setz_glas(im, 0, 1, False); setze(im, okt(t, 190, "calm"), 170, 1160, feder(v / .3))
        return zoom(im, 1.08 - .08 * ease(v / 1.6), 600, 1000) if v < 1.6 else im
    im = strahl_szene(t, ((130, 60, 210), (154, 84, 232)))
    setze(im, kelle(1), *B, 1.0); strich(im, B, Q, 12, WEISS); strich(im, Q, E, 12, WEISS)
    z = ease((t - a - .2) / 1.2)                                         # gestrichelte Gerade vom Auge zurueck ins Wasser
    gestrichelt(im, E, BS, GRUEN, z)
    setze(im, okt(t, 170, "alert"), E[0] + 120, E[1] - 20, 1.0)
    if t > a + 1.2: setze(im, kelle(1, alpha=140), BS[0], BS[1], feder((t - a - 1.2) / .4))
    if t > b: setze(im, text("TRICK!", 140, PINK), 540, 230, feder((t - b) / .35), -4)
    return im

def bild(S, t): return [s_glas, s_okto, s_licht, s_auge][S.szene(t)[0]](S, t)

if __name__ == "__main__": szene.start(sys.modules[__name__])
