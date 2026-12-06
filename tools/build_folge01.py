#!/usr/bin/env python3
"""Zehnhoch Pilotfolge: Audio -> Pausen einfuegen -> Szenen/Untertitel nach Aufnahme-Timing -> mp4.
Aufruf: build.py <voice.mp3> <out.mp4> [--preview]
"""
import sys, subprocess, math, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/opentype/inter/"
def F(sz, w="Bold"): return ImageFont.truetype(f"{FD}Inter-{w}.otf", sz)

BG = (12, 20, 42); CARD = (24, 36, 70)
AMBER = (255, 183, 51); TEAL = (45, 212, 191); PINK = (244, 114, 182)
GREEN = (74, 222, 128); RED = (248, 90, 90); WHITE = (240, 244, 255); DIM = (130, 146, 184)

# Satz-Timing der Originalaufnahme (Sekunden) aus den Wortzeiten
SENT = [
    (0.30, 3.22, "Eine Million Sekunden.\nOder eine Milliarde."),
    (3.82, 4.97, "Klingt fast gleich, oder?"),
    (5.51, 8.07, "Eine Million Sekunden\nsind gut elfeinhalb Tage."),
    (8.35, 9.66, "Also ein langer Urlaub."),
    (10.24, 13.28, "Eine Milliarde Sekunden\nsind fast zweiunddreißig Jahre."),
    (13.41, 14.87, "Das ist tausendmal so lang."),
    (15.20, 17.84, "Und die deutsche Billion,\nalso tausend Milliarden,"),
    (17.99, 20.14, "sind über\neinunddreißigtausend Jahre."),
    (20.49, 22.31, "Zwischen diesen Zahlen\nliegen Welten."),
    (22.79, 25.03, "Folge mir für mehr Zahlen,\ndie man nicht fühlen kann."),
]
# Schnittpunkte im Original (in den Luecken zwischen Szenen) und zugehoeriges Szenenende
CUTS = [5.24, 9.95, 15.03, 20.31]
TOTAL_ORIG = 25.23
PAD_START, GAP, PAD_END = 0.45, 0.95, 1.4

def seg_of(t):
    return sum(1 for c in CUTS if t >= c)
def newt(t):
    return t + PAD_START + GAP * seg_of(t)
def scene_range(k):
    a = ([0.0] + CUTS)[k]; b = (CUTS + [TOTAL_ORIG])[k]
    return newt(a) if k == 0 else newt(a) - 0.0, newt(b - 1e-6) + (GAP if k < 4 else PAD_END)
SCENES = []
for k in range(5):
    a = 0.0 if k == 0 else newt(CUTS[k-1] + 1e-6) - GAP * 0  # Start direkt am Schnitt (nach Pause)
    a = newt(CUTS[k-1] + 1e-6) if k else 0.0
    b = newt(CUTS[k] - 1e-6) + GAP if k < 4 else newt(TOTAL_ORIG) + PAD_END
    SCENES.append((a, b))
DURATION = newt(TOTAL_ORIG) + PAD_END

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def prog(t, a, b): return ease((t - a) / (b - a)) if b > a else 1.0

def make_audio(src, out):
    parts, idx = [], []
    bounds = [0.0] + CUTS + [TOTAL_ORIG + 1]
    fl = []
    for i in range(5):
        fl.append(f"[0:a]atrim={bounds[i]}:{bounds[i+1]},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,[s{i}]")
    # einfacher: Teile mit Stille davor/dazwischen
    f = ""
    for i in range(5):
        f += f"[0:a]atrim={bounds[i]}:{bounds[i+1]},asetpts=PTS-STARTPTS[a{i}];"
    f += f"aevalsrc=0:d={PAD_START}:s=44100:c=mono[p0];"
    f += f"aevalsrc=0:d={GAP}:s=44100:c=mono[g];"
    f += "[g]asplit=4[g1][g2][g3][g4];"
    f += f"aevalsrc=0:d={PAD_END}:s=44100:c=mono[pe];"
    f += "[p0][a0][g1][a1][g2][a2][g3][a3][g4][a4][pe]concat=n=11:v=0:a=1,aresample=44100[out]"
    subprocess.run(["ffmpeg","-y","-v","error","-i",src,"-filter_complex",f,"-map","[out]","-c:a","pcm_s16le",out],check=True)

def center(d, text, y, font, fill, w=W):
    bb = d.textbbox((0, 0), text, font=font); d.text(((w - (bb[2]-bb[0]))/2 - bb[0], y), text, font=font, fill=fill)

def rr(d, box, r, fill=None, outline=None, width=2): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def scene1(d, t, a, b):
    p = prog(t, a, a + 0.5)
    for i, (big, small, col) in enumerate([("1 Million", "Sekunden", TEAL), ("1 Milliarde", "Sekunden", AMBER)]):
        y = 420 + i * 420 + int((1 - p) * 60)
        rr(d, (90, y, 990, y + 340), 40, fill=CARD, outline=col, width=5)
        center(d, big, y + 70, F(120, "ExtraBold"), col)
        center(d, small, y + 220, F(60, "SemiBold"), WHITE)
    q = prog(t, a + 2.2, a + 2.8)
    if q > 0: center(d, "≈ ?", 1230, F(130, "ExtraBold"), PINK)
    center(d, "ZEHNHOCH", 170, F(56, "ExtraBold"), DIM)

def scene2(d, t, a, b):
    center(d, "1 Million Sekunden", 200, F(66, "ExtraBold"), TEAL)
    fill = prog(t, a + 0.6, b - 1.0) * 11.57
    cols, tile, gap = 3, 270, 30; x0, y0 = 90, 330
    for i in range(12):
        r, c = divmod(i, cols)
        x = x0 + c * (tile + gap); y = y0 + r * (200 + gap)
        rr(d, (x, y, x + tile, y + 200), 26, fill=CARD, outline=(60, 80, 130), width=3)
        frac = max(0, min(1, fill - i))
        if frac > 0: rr(d, (x, y, x + int(tile * frac), y + 200), 26, fill=TEAL)
        center_x = x + tile // 2
        tt = f"Tag {i+1}"; fnt = F(44, "Bold")
        bb = d.textbbox((0, 0), tt, font=fnt)
        d.text((center_x - (bb[2]-bb[0])/2, y + 78), tt, font=fnt, fill=BG if frac > 0.5 else DIM)
    v = prog(t, a + 0.6, b - 1.0)
    if v > 0.99: center(d, "= 11,57 Tage", 1230 - 30 + 0, F(110, "ExtraBold"), AMBER)

def scene3(d, t, a, b):
    center(d, "1 Milliarde Sekunden", 200, F(66, "ExtraBold"), AMBER)
    fill = prog(t, a + 0.6, b - 1.2) * 31.7
    cols, sq, gap = 8, 100, 15; x0 = (W - (cols * sq + (cols - 1) * gap)) // 2; y0 = 320
    for i in range(32):
        r, c = divmod(i, cols); x = x0 + c * (sq + gap); y = y0 + r * (sq + gap)
        rr(d, (x, y, x + sq, y + sq), 18, fill=CARD, outline=(60, 80, 130), width=2)
        frac = max(0, min(1, fill - i))
        if frac > 0: rr(d, (x, y, x + int(sq * frac), y + sq), 18, fill=AMBER)
    center(d, f"{int(fill)} Jahre" if fill < 31.65 else "31,7 Jahre", 840, F(100, "ExtraBold"), WHITE)
    # Balkenvergleich
    pb = prog(t, b - 3.3, b - 1.2)
    rr(d, (90, 1010, 990, 1070), 20, fill=CARD)
    rr(d, (90, 1010, 90 + 9, 1070), 4, fill=TEAL)
    center(d, "1 Million s = 11,57 Tage", 1085, F(40, "SemiBold"), TEAL)
    rr(d, (90, 1160, 990, 1220), 20, fill=CARD)
    rr(d, (90, 1160, 90 + int(900 * pb), 1220), 20, fill=AMBER)
    center(d, "1 Milliarde s = 31,7 Jahre", 1235, F(40, "SemiBold"), AMBER)
    x = prog(t, b - 2.2, b - 1.2)
    if x > 0: center(d, "× 1000", 1330, F(90, "ExtraBold"), PINK)

def scene4(d, t, a, b):
    center(d, "1 Billion Sekunden", 200, F(66, "ExtraBold"), RED)
    center(d, "(deutsch: 10¹²)", 290, F(44, "SemiBold"), DIM)
    p = prog(t, a + 0.9, b - 0.6)
    yrs = int(31700 * p)
    center(d, f"{yrs:,}".replace(",", ".") + " Jahre", 480, F(120, "ExtraBold"), WHITE)
    # roter Balken gross, gruene Linie (1 Mrd) winzig
    rr(d, (90, 760, 90 + int(900 * p), 940), 24, fill=RED)
    rr(d, (90, 1010, 990, 1070), 12, fill=CARD)
    rr(d, (90, 1010, 93, 1070), 2, fill=GREEN)
    center(d, "Die grüne Linie oben ist nur noch ein Strich.", 1110, F(40, "SemiBold"), GREEN)
    center(d, "1 Billion s = 31.700 Jahre", 1220, F(70, "ExtraBold"), RED if p > 0.98 else DIM)

def scene5(d, t, a, b):
    p = prog(t, a, a + 0.5)
    items = [("1 Mio s", "11,57 Tage", TEAL), ("1 Mrd s", "31,7 Jahre", AMBER), ("1 Bio s", "31.700 Jahre", RED)]
    for i, (l, r_, col) in enumerate(items):
        y = 360 + i * 230 + int((1 - p) * 40)
        rr(d, (90, y, 990, y + 190), 34, fill=CARD, outline=col, width=5)
        d.text((140, y + 52), l, font=F(62, "ExtraBold"), fill=col)
        bb = d.textbbox((0, 0), r_, font=F(62, "Bold")); d.text((940 - bb[2], y + 52), r_, font=F(62, "Bold"), fill=WHITE)
    q = prog(t, a + 2.0, a + 2.6)
    center(d, "ZEHNHOCH", 1130, F(100, "ExtraBold"), (int(240*q+DIM[0]*(1-q)), int(244*q+DIM[1]*(1-q)), int(255*q+DIM[2]*(1-q))))
    center(d, "Zahlen, die man nicht fühlen kann", 1260, F(44, "SemiBold"), AMBER)

SCENE_FN = [scene1, scene2, scene3, scene4, scene5]

def subtitle(d, t):
    for s, e, txt in SENT:
        a, b = newt(s) - 0.05, newt(e) + 0.15
        if a <= t <= b:
            lines = txt.split("\n"); fnt = F(62, "ExtraBold"); y = 1480 - (len(lines) - 1) * 40
            for i, ln in enumerate(lines):
                bb = d.textbbox((0, 0), ln, font=fnt)
                x = (W - (bb[2] - bb[0])) / 2 - bb[0]
                d.text((x, y + i * 80), ln, font=fnt, fill=WHITE, stroke_width=8, stroke_fill=BG)
            return

def frame(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    k = max(i for i in range(5) if t >= SCENES[i][0] - 1e-9)
    SCENE_FN[k](d, t, *SCENES[k])
    subtitle(d, t)
    return im

if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    audio = out + ".wav"
    make_audio(src, audio)
    n = int(DURATION * FPS)
    cmd = ["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
           "-i",audio,"-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p",
           "-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(audio)
    print("dauer", round(DURATION, 2), "szenen", [(round(a,2), round(b,2)) for a, b in SCENES])
