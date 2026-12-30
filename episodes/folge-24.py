#!/usr/bin/env python3
"""Folge 24 (30.12.2026): Warum dreht sich ein gekochtes Ei, ein rohes kaum? (Bildsystem 2.1)
Aufbau: zwei gleiche Eier, eins kreiselt, eins eiert und stockt (Raetsel bleibt im Bild bis zum Schluss)
-> Okto stoppt das rohe Ei kurz und laesst los: es dreht sich von allein weiter (zweiter Knall, Alltagsgegenstand)
-> Schnitt: Inneres ist fluessig und kreist weiter -> gekochtes Ei ist innen fest -> zurueck zu den zwei Eiern (Schleife)"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [D, os.path.join(D, "..", "tools")]
from szene import *
import szene, maskottchen
from functools import lru_cache

SAETZE = ["Dieses Ei dreht sich kaum.", "Das andere kreiselt wie verrückt.", "Beide sehen gleich aus.", "Okto hält das müde Ei kurz an.",
  "Okto lässt los, und es dreht sich weiter.", "Innen ist es flüssig.", "Die Flüssigkeit kreist noch und schiebt die Schale an.",
  "Das gekochte Ei ist innen fest.", "Dort dreht sich alles zusammen.", "Dieses Ei war nie müde, nur roh.", "Folge mir für mehr Rätsel."]
SZENEN = [0, 3, 5, 7, 9]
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

HB, HH = 300, 400     # halbe Eibreite / ganze Eihoehe (Basis, Skalierung per setze)
def eihalb(u): return HB * math.sqrt(max(0, 1 - u * u)) * (1 + .16 * u)   # u -1 (oben, spitz) .. 1 (unten, breit)
@lru_cache(None)
def ei(ph, tilt, modus):
    """Ei von der Seite. ph = Drehwinkel (Grad, gerundet), tilt = Neigung (Grad), modus: 'roh' | 'gar' | 'schnitt_roh' | 'schnitt_gar'"""
    w, h = 700, 860
    def z(d, s, im):
        cx, top, hh = w / 2, 40, 780
        P = []; L = []
        for i in range(61):
            u = -1 + i / 30 if i <= 60 else 1
            y = top + hh * (u + 1) / 2; hw = eihalb(u) * .95
            P.append((cx + hw, y)); L.append((cx - hw, y))
        poly = [(x * s, y * s) for x, y in P + L[::-1]]
        d.polygon(poly, fill=TINTE);
        # Fuellung
        inner = [((cx + (x - cx) * .93) * s, (y * .985 + 8) * s) for x, y in P + L[::-1]]
        d.polygon([(x * s, y * s) for x, y in P + L[::-1]], fill=CREME, outline=TINTE)
        d.line(poly + poly[:1], fill=TINTE, width=14 * s, joint="curve")
        if modus.startswith("schnitt"):
            # Fenster in die Schale: Inneres sichtbar
            wx0, wx1, wy0, wy1 = 150, 550, 330, 680
            d.rounded_rectangle((wx0 * s, wy0 * s, wx1 * s, wy1 * s), 60 * s, fill=(255, 255, 255), outline=TINTE, width=14 * s)
            if modus == "schnitt_roh":
                d.rounded_rectangle((wx0 * s + 10 * s, wy0 * s + 10 * s, wx1 * s - 10 * s, wy1 * s - 10 * s), 50 * s, fill=(190, 240, 255))
                d.ellipse((260 * s, 440 * s, 440 * s, 600 * s), fill=GELB, outline=TINTE, width=10 * s)
                # kreisende Fluessigkeitsstroeme (drehen mit ph)
                for k in range(3):
                    a0 = ph + k * 120
                    d.arc((190 * s + k * 10 * s, 370 * s + k * 8 * s, 510 * s - k * 10 * s, 650 * s - k * 8 * s), a0, a0 + 100, fill=TUERKIS, width=14 * s)
                    d.arc((190 * s + k * 10 * s, 370 * s + k * 8 * s, 510 * s - k * 10 * s, 650 * s - k * 8 * s), a0, a0 + 100, fill=TINTE, width=5 * s)
            else:
                d.rounded_rectangle((wx0 * s + 10 * s, wy0 * s + 10 * s, wx1 * s - 10 * s, wy1 * s - 10 * s), 50 * s, fill=(250, 250, 250))
                d.ellipse((250 * s, 430 * s, 450 * s, 600 * s), fill=GELB, outline=TINTE, width=10 * s)
        else:
            # Punkte rotieren mit der Schale (Drehwinkel ph)
            for k in range(5):
                a = math.radians(ph + k * 72)
                if math.cos(a) <= .05: continue
                for (u, r) in ((-.15 + .5 * (k % 2), 26), (.3 - .35 * (k % 3) / 2, 22)):
                    px = cx + eihalb(u) * .9 * math.sin(a); py = top + hh * (u + 1) / 2
                    q = r * math.cos(a) + 6
                    d.ellipse(((px - q) * s, (py - q * 1.3) * s, (px + q) * s, (py + q * 1.3) * s), fill=(255, 122, 40) if modus == "roh" else (30, 226, 208), outline=TINTE, width=5 * s)
    sp = sprite(w, h, z)
    return sp.rotate(tilt, Image.BICUBIC, expand=True) if abs(tilt) > .3 else sp
def egg(im, x, y, skal, ph, tilt, modus):
    setze(im, ei(int(ph) % 360 // 6 * 6, round(tilt / 2) * 2, modus), x, y, skal)
def schatten(im, x, y, br):
    d = ImageDraw.Draw(im); d.ellipse((x - br, y - 36, x + br, y + 36), fill=(22, 12, 40))
def tisch(im, y):
    d = ImageDraw.Draw(im); d.rounded_rectangle((-40, y, W + 40, y + 140), 40, fill=(176, 96, 40), outline=TINTE, width=12)
    d.line([(0, y + 70), (W, y + 70)], fill=(140, 72, 28), width=6)
def arm(im, von, nach):
    d = ImageDraw.Draw(im)
    for br, fa in ((54, TINTE), (36, (226, 104, 92))):
        d.line([von, nach], fill=fa, width=br)
        for p in (von, nach): d.ellipse((p[0] - br / 2, p[1] - br / 2, p[0] + br / 2, p[1] + br / 2), fill=fa)

# Dreh-Modell: Winkel = Integral der Drehzahl; Drehzahl in Grad/s
def winkel_roh(t, stopp0=None, stopp1=None, los=None):
    """rohes Ei: dreht schnell los, wird sofort langsamer; nach Stopp+Loslassen kurz wieder Fahrt"""
    return 0
def rohphase(t):
    """freies rohes Ei: Winkel und Taumeln (klingt aus)"""
    v0 = 520.0; tau = .9
    ph = v0 * tau * (1 - math.exp(-t / tau)); tilt = 9 * math.exp(-t / 2.5) * math.sin(t * 5) + 6 * math.sin(t * 2.1) * math.exp(-t / 3)
    return ph, tilt
def garphase(t):
    return 780 * t, 1.2 * math.sin(t * 3)

# ---------- Szenen ----------
def s_zwei(S, t, schleife=False):
    """Szene 1 (Satz 0-2): zwei gleiche Eier, rechts kreiselt, links eiert"""
    im = strahlen((255, 196, 40), (255, 222, 90), 800).copy(); tisch(im, 1180)
    schatten(im, 290, 1190, 190); schatten(im, 790, 1190, 190)
    pr, tr = rohphase(t + (1.2 if schleife else 0)); pg, tg = garphase(t)
    egg(im, 290, 880, .68, pr, tr, "roh"); egg(im, 790, 880, .68, pg, tg, "gar")
    if not schleife:
        setze(im, okt(t, 170, "alert"), 540, 1360, 1.0)
        if t > S.a(0) + .6: setze(im, text("KAUM!", 112, PINK), 290, 420, feder((t - S.a(0) - .6) / .3), -5)
        if t > S.a(1) + .5: setze(im, text("WILD!", 112, TUERKIS), 790, 420, feder((t - S.a(1) - .5) / .3), 5)
    return zoom(im, 1 + .04 * ease(min(1, t / 3)), 540, 900)
def s_stopp(S, t):
    """Szene 2 (Satz 3-4): Okto stoppt das rohe Ei kurz, laesst los, es dreht sich von allein weiter"""
    a3, a4 = S.a(3), S.a(4); go = a4 + .15
    im = strahlen((30, 190, 230), (60, 214, 244), 800).copy(); tisch(im, 1300)
    schatten(im, 540, 1320, 230)
    if t < a3 + .5: ph, tl = rohphase(t - a3 + 1.5 if t > a3 else 1.5); ph = 900 + ph * .3; ph += (t - a3) * 90 if t > a3 else 0
    elif t < go: ph, tl = 960, 0                                           # gehalten: steht still
    else:
        v = t - go; ph = 960 + 300 * (1 - math.exp(-v / .5)) * 1.0; tl = 5 * math.exp(-v / 1.1) * math.sin(v * 7)
        ph += 120 * v if v < 2 else 240
    egg(im, 540, 1000, .8, ph, tl, "roh")
    d = ImageDraw.Draw(im)
    # Okto steht rechts, Arm legt Hand von der Seite aufs Ei
    setze(im, okt(t, 190, "focus"), 880, 1450 if False else 1230, 1.0)
    halte = a3 + .5 <= t < go
    ziel = (770, 960) if halte else (930, 1110)
    arm(im, (880, 1150), ziel)
    if halte and t > a3 + .7: setze(im, text("STOPP!", 120, ORANGE), 340, 460, feder((t - a3 - .7) / .3), -5)
    if t >= go + .5: setze(im, text("WEITER!", 130, GELB), 540, 380, feder((t - go - .5) / .3), -4)
    return im
def s_fluessig(S, t):
    """Szene 3 (Satz 5-6): Fenster im rohen Ei: Inneres kreist weiter und schiebt die Schale an"""
    a5, a6 = S.a(5), S.a(6)
    im = strahlen((235, 40, 130), (255, 80, 165), 800).copy(); tisch(im, 1330); schatten(im, 540, 1350, 220)
    # Schale steht erst still und wird dann vom kreisenden Inneren mitgenommen
    innen = 400 * t
    schale = 0 if t < a6 else 260 * ease((t - a6) / 1.6)
    egg(im, 540, 1000, .84, innen % 360, 0, "schnitt_roh")
    if t < a6: setze(im, text("DRIN KREIST ES", 80, GELB), 540, 420, feder((t - a5) / .3), -4) if t > a5 + .3 else None
    else:
        d = ImageDraw.Draw(im)
        setze(im, text("SCHUBS!", 130, GELB), 540, 420, feder((t - a6) / .3), -4)
    setze(im, okt(t, 150, "calm"), 880, 1260, 1.0)
    return zoom(im, 1 + .04 * ease(min(1, (t - a5) / 3)), 540, 1000)
def s_fest(S, t):
    """Szene 4 (Satz 7-8): gekochtes Ei ist innen fest, alles dreht zusammen"""
    a7, a8 = S.a(7), S.a(8)
    im = strahlen((120, 220, 70), (150, 240, 100), 800).copy(); tisch(im, 1330); schatten(im, 540, 1350, 220)
    egg(im, 540, 1000, .84, 0, 0, "schnitt_gar")
    if t > a7 + .3: setze(im, text("FEST!", 130, GELB), 540, 420, feder((t - a7 - .3) / .3), -4)
    if t > a8: egg(im, 540, 1000, .84, 700 * (t - a8), 0, "gar");
    if t > a8 + .3: setze(im, text("ALLES ZUSAMMEN", 70, CREME), 540, 300, feder((t - a8 - .3) / .3), 3)
    setze(im, okt(t, 150, "calm"), 880, 1260, 1.0)
    return im
def s_schluss(S, t):
    """Szene 5 (Satz 9-10): zurueck zu den zwei Eiern (Schleife)"""
    c = S.a(9); v = t - c
    im = s_zwei(S, v + .1, True)
    setze(im, okt(t, 170, "calm"), 540, 1360, feder(v / .3))
    return im
def bild(S, t): return [s_zwei, s_stopp, s_fluessig, s_fest, s_schluss][S.szene(t)[0]](S, t)
if __name__ == "__main__": szene.start(sys.modules[__name__])
