#!/usr/bin/env python3
"""Zehnhoch Bildsystem 2.0 (ab 2026-12-23): gezeichnete Comic-Szenen statt Karten und Balken.
Nur Pillow + numpy (laeuft im ElevenLabs-Sandbox). Braucht render.py (Zeitplanung, Ton) im selben Ordner.
Eine Folge ist ein eigenes Python-Skript (Vorlage: episodes/folge-17.py) mit SAETZE, SZENEN, ZEIGE und bild(S, t).
Aufruf: folge-NN.py <audio> <words.json> <outdir>          fertiges Video
        folge-NN.py --vorschau <outdir>                    stumme Vorschau mit geschaetzten Wortzeiten
        folge-NN.py --bilder <outdir> [t1 t2 ...]          nur Standbilder zum Ansehen
"""
import sys, os, json, math, subprocess
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
W, H, FPS = 1080, 1920, 30
TINTE = (22, 12, 40)
GELB, TUERKIS, PINK, ORANGE, CREME, GRUEN = (255, 214, 40), (30, 226, 208), (255, 60, 150), (255, 122, 40), (255, 244, 220), (120, 240, 90)
F = R.F
ease, prog = R.ease, R.prog
def lerp(a, b, k): return a + (b - a) * k
def feder(x):
    """Einspringen mit leichtem Ueberschwingen, 0..1"""
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return 1 - math.cos(x * math.pi * 2.2) * (1 - x) ** 3.6
def verlauf(w, h, stops):
    y = np.linspace(0, 1, h); a = np.zeros((h, w, 3), np.uint8)
    for c in range(3): a[:, :, c] = np.interp(y, [s[0] for s in stops], [s[1][c] for s in stops])[:, None]
    return Image.fromarray(a)
def raster(im, farbe, box, r=7, step=26, alpha=60):
    """Comic-Rasterpunkte, nach unten groesser"""
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); x0, y0, x1, y1 = box
    for j, y in enumerate(range(y0, y1, step)):
        q = r * (y - y0) / max(1, y1 - y0)
        for x in range(x0 + (step // 2 if j % 2 else 0), x1, step): d.ellipse((x - q, y - q, x + q, y + q), fill=farbe + (alpha,))
    im.paste(lay, (0, 0), lay)
def sprite(w, h, zeichne, s=3):
    """scharf gezeichnetes RGBA-Bild: zeichne(draw, s) bekommt Koordinaten mal s"""
    im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0)); zeichne(ImageDraw.Draw(im), s, im)
    return im.resize((w, h), Image.LANCZOS)
def setze(im, sp, x, y, skal=1.0, dreh=0.0):
    """Sprite mittig auf x,y setzen"""
    if skal <= 0.01: return
    if dreh: sp = sp.rotate(dreh, Image.BICUBIC, expand=True)
    if abs(skal - 1) > 0.004: sp = sp.resize((max(1, int(sp.width * skal)), max(1, int(sp.height * skal))), Image.BILINEAR)
    im.paste(sp, (int(x - sp.width / 2), int(y - sp.height / 2)), sp)
def zoom(im, k, x, y):
    """Kamera: k-fach auf den Punkt x,y"""
    if k <= 1.001: return im
    w, h = W / k, H / k; x0 = min(max(0, x - w / 2), W - w); y0 = min(max(0, y - h / 2), H - h)
    return im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))
_TXT = {}
def text(s, gr, farbe=GELB, rand=None, schraeg=0.18):
    """Comic-Schrift: fett, schraeg, dicke schwarze Kontur, Schlagschatten; als Sprite (gecacht)"""
    k = (s, gr, farbe, schraeg)
    if k in _TXT: return _TXT[k]
    f = F(gr); r = rand or max(5, gr // 9); bb = f.getbbox(s, stroke_width=r); hh = f.getbbox("ÄÜgpqy|", stroke_width=r); bb = (bb[0], hh[1], bb[2], hh[3]); p = gr // 3
    w, h = int(bb[2] - bb[0] + 2 * p + h_schraeg(gr, schraeg)), int(bb[3] - bb[1] + 2 * p)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = (p - bb[0], p - bb[1])
    d.text((o[0] + gr // 14, o[1] + gr // 11), s, font=f, fill=TINTE, stroke_width=r, stroke_fill=TINTE)
    d.text(o, s, font=f, fill=farbe, stroke_width=r, stroke_fill=TINTE)
    if schraeg: im = im.transform(im.size, Image.AFFINE, (1, schraeg, -schraeg * h / 2, 0, 1, 0), Image.BICUBIC)
    _TXT[k] = im; return im
def h_schraeg(gr, s): return gr * 1.6 * abs(s)
def pfeil(l, dick, farbe):
    """waagerechter Comic-Pfeil nach rechts"""
    def z(d, s, im):
        m = dick * 1.5; p = [(20, m - dick / 2 + 20), (l - dick * 1.3, m - dick / 2 + 20), (l - dick * 1.3, 20), (l, m + 20), (l - dick * 1.3, 2 * m + 20), (l - dick * 1.3, m + dick / 2 + 20), (20, m + dick / 2 + 20)]
        p = [(a * s, b * s) for a, b in p]; d.polygon(p, fill=farbe); d.line(p + p[:2], fill=TINTE, width=12 * s, joint="curve")
    return sprite(int(l + 24), int(dick * 3 + 44), z)
def drehpfeil(r, dick, a0, a1, farbe):
    """Bogenpfeil um den Mittelpunkt, von Winkel a0 nach a1 (Grad, 0 = rechts, im Uhrzeigersinn positiv)"""
    n = int(r * 2 + dick * 4)
    def z(d, s, im):
        c = n * s / 2; v = 1 if a1 > a0 else -1
        P = lambda a, q: (c + math.cos(math.radians(a)) * q * s, c + math.sin(math.radians(a)) * q * s)
        k = [a0 + (a1 - a0) * i / 40 for i in range(41)]; sp = a1 + v * math.degrees(dick * 1.7 / r)
        p = [P(a, r + dick / 2) for a in k] + [P(a1, r + dick * 1.25), P(sp, r), P(a1, r - dick * 1.25)] + [P(a, r - dick / 2) for a in reversed(k)]
        d.polygon(p, fill=farbe); d.line(p + p[:2], fill=TINTE, width=11 * s, joint="curve")
    return sprite(n, n, z)

class S:
    """Zeitachse einer Folge: S.a(i)/S.e(i) = Beginn/Ende von Satz i, S.szene(t) = (Nummer, Beginn, Ende)"""
    def __init__(s, mod, audio, words):
        s.mod = mod; s.audio = audio; ep = {"sentences": [{"text": x} for x in mod.SAETZE], "scenes": [{"first": k} for k in mod.SZENEN]}
        s.p = R.plan(audio, words, ep); s.p["gap"] = 0.0; s.T = R.T(s.p); s.dauer = s.T.dur()
        c = [0.0] + [s.T.new(x) - s.p["gap"] / 2 for x in s.p["cuts"]] + [s.dauer + 1]
        s.sz = list(zip(c, c[1:])); ws = [w for w in R.clean_words(words)]; z = getattr(mod, "ZEIGE", {})
        s.w = [(s.T.new(w["start"]), z.get(w["text"].strip(".,!?"), w["text"].strip(".,"))) for w in ws]
        # Untertitel in Haeppchen von 1 bis 3 Woertern, nie ueber eine Satzgrenze
        s.h = []; i = 0
        for x in mod.SAETZE:
            n = len(x.split()); g = []
            for j in range(i, i + n):
                neu = " ".join(s.w[q][1] for q in g + [j])
                if g and (len(g) == 3 or len(neu) > 17): s.h.append(g); g = []
                g.append(j)
            s.h.append(g); i += n
    def a(s, i): return s.T.sent(i)
    def e(s, i): return s.T.sent_end(i)
    def wort(s, i, k): return s.w[sum(len(x.split()) for x in s.mod.SAETZE[:i]) + k][0]
    def szene(s, t): k = max(i for i, x in enumerate(s.sz) if t >= x[0]); return k, s.sz[k][0], s.sz[k][1]
    def untertitel(s, im, t, y=1430):
        for n, g in enumerate(s.h):
            b = s.w[s.h[n + 1][0]][0] if n + 1 < len(s.h) else s.dauer
            b = min(b, s.szene(s.w[g[0]][0] + 0.02)[2] + 0.04)      # nie in die naechste Szene hineinragen
            if not (s.w[g[0]][0] - 0.04 <= t < min(b - 0.04, s.w[g[-1]][0] + 1.3)): continue
            akt = max([j for j in g if t >= s.w[j][0] - 0.04] or [g[0]]); gr = 92
            while sum(F(gr).getlength(s.w[j][1] + " ") for j in g) > 930: gr -= 4
            sp = F(gr).getlength(" ") * 1.15; br = [F(gr).getlength(s.w[j][1]) for j in g]; x = (W - sum(br) - sp * (len(g) - 1)) / 2
            for j, b_ in zip(g, br):
                q = 1 + 0.10 * max(0, 1 - (t - s.w[j][0]) / 0.16) if j == akt else 1
                setze(im, text(s.w[j][1], gr, GELB if j == akt else (255, 255, 255), schraeg=0), x + b_ / 2, y, q); x += b_ + sp
            return
    def frame(s, t):
        im = s.mod.bild(s, t).convert("RGB"); s.untertitel(im, t); return im

def ton(src, out):
    """Aufnahme UNGESCHNITTEN uebernehmen: nur Vorlauf, Nachlauf und gleichmaessige Lautstaerke (-15 LUFS).
    Seit 2026-12-23 keine eingefuegten Pausen mehr: sie schnitten in Wortanfaenge, die Stimme hackte."""
    import re
    e = R.sh(["ffmpeg", "-v", "info", "-i", src, "-af", "ebur128", "-f", "null", "-"]).stderr
    m = re.findall(r"^ +I: +(-?[\d.]+) LUFS", e, re.M); g = max(-9.0, min(12.0, -15.0 - float(m[-1]))) if m else 0.0
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:attack=5:release=80:level=disabled:latency=1,adelay={int(R.PAD_START * 1000)}:all=1,apad=pad_dur={R.PAD_END}", "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", out], check=True)

_G = {}
def _teil(a):
    k, i0, i1, pfad = a; s = _G["s"]
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-threads", "1",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", pfad], stdin=subprocess.PIPE)
    for i in range(i0, i1): pr.stdin.write(s.frame(i / FPS).tobytes())
    pr.stdin.close(); assert pr.wait() == 0; return pfad

def start(mod):
    av = sys.argv[1:]; vor = av[0].startswith("--")
    out = av[1] if vor else av[2]; os.makedirs(out, exist_ok=True)
    if vor:
        t, words = 0.12, []
        for x in mod.SAETZE:
            for w in x.split(): words.append({"text": w, "start": round(t, 3)}); t += 0.12 + 0.052 * len(w) + (0.18 if w[-1] == "," else 0)
            t += 0.42
        audio = os.path.join(out, "stumm.wav"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(t), audio], check=True)
        # Stille ueberall wuerde die Satzenden verwirren: leises Rauschen genuegt der Zeitplanung nicht, daher Enden schaetzen
        alt = R.silences; R.silences = lambda a: [(words[sum(len(y.split()) for y in mod.SAETZE[:k + 1]) - 1]["start"] + 0.45, words[sum(len(y.split()) for y in mod.SAETZE[:k + 1])]["start"]) for k in range(len(mod.SAETZE) - 1)]
    else: audio, words = av[0], json.load(open(av[1]))
    s = S(mod, audio, words); _G["s"] = s
    if vor and av[0] == "--bilder":
        ts = [float(x) for x in av[2:]] or [a + (min(b, s.dauer) - a) * q for a, b in s.sz for q in (0.1, 0.5, 0.9)]
        bl = [s.frame(min(x, s.dauer - 0.04)) for x in ts]
        for x, b in zip(ts, bl): b.save(os.path.join(out, f"bild-{x:05.2f}.png"))
        sp = min(6, len(bl)); z = -(-len(bl) // sp); bo = Image.new("RGB", (sp * 360, z * 640))
        for i, b in enumerate(bl): bo.paste(b.resize((360, 640)), (i % sp * 360, i // sp * 640))
        bo.save(os.path.join(out, "kontaktbogen.png")); print("Dauer", round(s.dauer, 2), [round(x, 2) for x in ts]); return
    n = int(s.dauer * FPS); k = os.cpu_count() or 2; g = [n * i // k for i in range(k + 1)]
    job = [(i, g[i], g[i + 1], os.path.join(out, f"teil{i}.mp4")) for i in range(k)]
    with ProcessPoolExecutor(k, mp_context=mp.get_context("fork")) as ex: teile = list(ex.map(_teil, job))
    li = os.path.join(out, "liste.txt"); open(li, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in teile))
    wav = os.path.join(out, "ton.wav"); ton(audio, wav); v = os.path.join(out, "video.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", li, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", v], check=True)
    for p in teile + [li, wav]: os.remove(p)
    print(json.dumps(dict(dauer=round(s.dauer, 2), dauer_ok=18 <= s.dauer <= 40, erstes_wort=round(s.w[0][0], 2), szenen=[round(a, 2) for a, b in s.sz])))
