#!/usr/bin/env python3
"""Zehnhoch: allgemeiner Renderer. Laeuft im ElevenLabs-Sandbox (offline) oder lokal.
Aufruf: render.py <audio.mp3> <words.json> <episode.json> <outdir>
  words.json  = Liste {"text","start"} aus ElevenLabs (Audio-Tags wie "[curious," werden ignoriert)
  episode.json = {"sentences":[{"text","sub"}], "scenes":[{"first":int,"type":...}]}
Schreibt <outdir>/video.mp4 und <outdir>/kontaktbogen.png und gibt einen JSON-Pruefbericht aus.
Szenentypen: counter, timeline, cards, bars, board. Letzte Szene zeigt Marke ZEHNHOCH.
Optional "okto": true in der Episode: Okto (tools/maskottchen.py, muss neben render.py liegen) moderiert unten
ueber den Untertiteln; Stimmung pro Szene mit "mood" (calm, alert, focus). Inhalte bleiben dann oberhalb y 1190.
counter mit "static": true zeigt die Zielzahl sofort (Hook im ersten Bild).
"""
import sys, json, subprocess, re, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FONTS = ["/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
FREG = ["/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"] + FONTS
def F(sz, bold=True):
    for p in (FONTS if bold else FREG):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

BG = (12, 20, 42); CARD = (24, 36, 70); LINE = (60, 80, 130)
COL = {"amber": (255, 183, 51), "teal": (45, 212, 191), "pink": (244, 114, 182),
       "green": (74, 222, 128), "red": (248, 90, 90), "white": (240, 244, 255), "dim": (130, 146, 184)}
def C(x): return COL.get(x, x if isinstance(x, (tuple, list)) else COL["white"])

# 2026-12-21: Stille am Anfang und kuenstliche Pausen fast entfernt (Wegwisch-Quote zu hoch).
PAD_START, PAD_END = 0.05, 1.0

def sh(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def de(x, dec=0):
    s = f"{x:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

# ---------- Timing ----------
def clean_words(words):
    out, skip = [], False
    for w in words:
        t = w["text"]
        if t.startswith("["): skip = not t.endswith("]")
        elif skip:
            if t.endswith("]"): skip = False
        else: out.append(w)
        if t.startswith("[") and t.endswith("]"): skip = False
    return out

def silences(audio):
    r = sh(["ffmpeg", "-v", "info", "-i", audio, "-af", "silencedetect=noise=-38dB:d=0.12", "-f", "null", "-"])
    s, res = None, []
    for ln in r.stderr.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", ln)
        if m: s = float(m.group(1))
        m = re.search(r"silence_end: ([\d.]+)", ln)
        if m and s is not None: res.append((s, float(m.group(1)))); s = None
    return res

def plan(audio, words, ep):
    sents = ep["sentences"]; ws = clean_words(words)
    total = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", audio]).stdout)
    sil = silences(audio)
    idx, st, en = 0, [], []
    for s in sents:
        n = len(s["text"].split())
        chunk = ws[idx: idx + n]
        if len(chunk) < n: raise SystemExit(f"FEHLER: Wortzahl passt nicht (Satz '{s['text'][:30]}')")
        st.append(chunk[0]["start"]); last = chunk[-1]["start"]; idx += n
        e = next((a for a, b in sil if a >= last), total)
        en.append(e)
    for i in range(len(en) - 1): en[i] = min(en[i], st[i + 1])
    if idx != len(ws): print("WARNUNG: uebrige Woerter", len(ws) - idx, file=sys.stderr)
    cuts = []
    for sc in ep["scenes"][1:]:
        s0 = st[sc["first"]]
        cand = [(a, b) for a, b in sil if s0 - 0.2 <= b <= s0 + 0.08]
        cuts.append((cand[-1][0] + cand[-1][1]) / 2 if cand else s0 - 0.05)
    n = len(ep["scenes"])
    gap = 0.3  # kurzer Atemzug am Szenenwechsel; KEIN Strecken auf eine Mindestlaenge mehr
    return dict(total=total, st=st, en=en, cuts=cuts, gap=gap)

# ---------- Zeitabbildung ----------
class T:
    def __init__(s, p): s.p = p
    def new(s, t): return t + PAD_START + s.p["gap"] * sum(1 for c in s.p["cuts"] if t >= c)
    def dur(s): return s.new(s.p["total"]) + PAD_END
    def sent(s, i): return s.new(s.p["st"][i])
    def sent_end(s, i): return s.new(s.p["en"][i])

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def prog(t, a, b): return ease((t - a) / (b - a)) if b > a else 1.0

def make_audio(src, out, p):
    n = len(p["cuts"]) + 1; b = [0.0] + p["cuts"] + [p["total"] + 1]
    f = "".join(f"[0:a]atrim={b[i]}:{b[i+1]},asetpts=PTS-STARTPTS[a{i}];" for i in range(n))
    f += f"aevalsrc=0:d={PAD_START}:s=44100:c=mono[p0];"
    gs = "".join(f"[g{i}]" for i in range(n - 1))
    f += f"aevalsrc=0:d={p['gap']}:s=44100:c=mono[gg];[gg]asplit={n-1}{gs};"
    f += f"aevalsrc=0:d={PAD_END}:s=44100:c=mono[pe];"
    seq = "[p0]" + "".join(f"[a{i}]" + (f"[g{i}]" if i < n - 1 else "") for i in range(n)) + "[pe]"
    f += f"{seq}concat=n={2*n+1}:v=0:a=1,aresample=44100[out]"
    r = sh(["ffmpeg", "-y", "-v", "error", "-i", src, "-filter_complex", f, "-map", "[out]", "-c:a", "pcm_s16le", out])
    if r.returncode: raise SystemExit("Audio-Fehler: " + r.stderr)

# ---------- Zeichnen ----------
def center(d, text, y, font, fill):
    bb = d.textbbox((0, 0), text, font=font)
    d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y), text, font=font, fill=fill)
def rr(d, box, r, fill=None, outline=None, width=2): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

OKTO = {"on": False}
def sc_counter(d, t, a, b, sc, T_):
    col = C(sc.get("color", "amber"))
    center(d, sc["title"], 200, F(66), col)
    p = 1.0 if sc.get("static") else prog(t, a + 0.5, b - 1.2)
    v = sc["from"] + (sc["to"] - sc["from"]) * p
    dec = sc.get("decimals", 0)
    center(d, de(v, dec) if p < 0.995 else de(sc["to"], dec), 560, F(170), C("white"))
    center(d, sc.get("unit", ""), 790, F(76), col)
    ni = sc.get("note_at")
    if ni is not None and (t >= T_.sent(ni) or (sc.get("static") and ni == 0)):
        q = 1.0 if (sc.get("static") and ni == 0) else prog(t, T_.sent(ni), T_.sent(ni) + 0.5)
        oy = -70 if OKTO["on"] else 0
        rr(d, (90, 980 + oy + int((1 - q) * 40), 990, 1180 + oy + int((1 - q) * 40)), 40, fill=CARD, outline=C(sc.get("note_color", "teal")), width=5)
        center(d, sc["note"], 1040 + oy + int((1 - q) * 40), F(72), C(sc.get("note_color", "teal")))

def sc_timeline(d, t, a, b, sc, T_):
    center(d, sc["title"], 170, F(60), C(sc.get("color", "teal")))
    y0, y1, x = 300, 1280, 250
    d.line((x, y0, x, y1), fill=LINE, width=8)
    center_x = lambda s: s
    d.text((30, y0 - 22), sc["top"], font=F(34, False), fill=C("dim"))
    d.text((30, y1 - 22), sc["bottom"], font=F(34, False), fill=C("dim"))
    shown = [m for m in sc["markers"] if t >= T_.sent(m["at"])]
    if shown:
        ymax = y0 + max(m["pos"] for m in shown) * (y1 - y0)
        d.line((x, y0, x, ymax), fill=C(sc.get("color", "teal")), width=14)
    for m in sc["markers"]:
        ts = T_.sent(m["at"])
        if t < ts: continue
        q = prog(t, ts, ts + 0.45)
        y = y0 + m["pos"] * (y1 - y0); r = int(26 * q); col = C(m.get("color", "amber"))
        d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=BG, width=5)
        off = int((1 - q) * 40)
        d.text((x + 60 + off, y - 50), m["time"], font=F(50), fill=col)
        d.text((x + 60 + off, y + 6), m["label"], font=F(38, False), fill=C("white"))

def sc_cards(d, t, a, b, sc, T_):
    p = prog(t, a, a + 0.5)
    items = sc["items"]; n = len(items); h = min(190, int(760 / n) - 30)
    y0 = 330
    for i, it in enumerate(items):
        y = y0 + i * (h + 30) + int((1 - p) * 40); col = C(it.get("color", "teal"))
        rr(d, (90, y, 990, y + h), 34, fill=CARD, outline=col, width=5)
        d.text((130, y + h / 2 - 34), it["label"], font=F(48), fill=col)
        bb = d.textbbox((0, 0), it["value"], font=F(48)); d.text((950 - bb[2], y + h / 2 - 34), it["value"], font=F(48), fill=C("white"))
    if sc.get("brand", True):
        q = prog(t, a + 1.8, a + 2.4)
        k = lambda c: tuple(int(C("white")[i] * q + C("dim")[i] * (1 - q)) for i in range(3))
        yb = 860 if OKTO["on"] else 1150
        center(d, "ZEHNHOCH", yb, F(100), k(0))
        center(d, "Zahlen, die man nicht fühlen kann", yb + 130, F(42), C("amber"))

def sc_bars(d, t, a, b, sc, T_):
    center(d, sc["title"], 200, F(64), C(sc.get("color", "amber")))
    items = sc["items"]; y = 420
    for i, it in enumerate(items):
        ts = T_.sent(it.get("at", sc["first"]))
        q = prog(t, ts, ts + 1.2) if t >= ts else 0
        col = C(it.get("color", "teal"))
        d.text((90, y), it["label"], font=F(46), fill=C("white"))
        rr(d, (90, y + 80, 990, y + 160), 22, fill=CARD)
        wv = max(6, int(900 * it["value"] * q))
        if q > 0: rr(d, (90, y + 80, 90 + wv, y + 160), 22, fill=col)
        if q > 0.95: d.text((90, y + 175), it["text"], font=F(44), fill=col)
        y += 330
    if sc.get("note") and t >= T_.sent(sc.get("note_at", sc["first"])):
        center(d, sc["note"], (1080 if OKTO["on"] else 1370), F(46), C("pink"))

def sc_board(d, t, a, b, sc, T_):
    """Schachbrett: Felder fuellen sich nacheinander (Verdopplung), Beschriftungen je Satz."""
    center(d, sc["title"], 170, F(60), C(sc.get("color", "amber")))
    n, cs, x0, y0 = 8, 96, 156, 330
    t0 = T_.sent(sc.get("fill_from", sc["first"])); t1 = T_.sent(sc.get("fill_to", sc["first"] + 1))
    k = int(64 * prog(t, t0, t1)) if t >= t0 else 0
    if t >= t1: k = 64
    for i in range(64):
        r, c = divmod(i, 8)
        X, Y = x0 + c * cs, y0 + (7 - r) * cs if sc.get("bottom_up", False) else y0 + r * cs
        base = (34, 48, 88) if (r + c) % 2 == 0 else (22, 32, 64)
        d.rectangle((X, Y, X + cs - 2, Y + cs - 2), fill=base)
        if i < k:
            q = (i + 1) / 64; col = C(sc.get("fill", "amber"))
            f = tuple(int(base[j] + (col[j] - base[j]) * (0.25 + 0.75 * q)) for j in range(3))
            m = int(4 + 40 * q ** 0.8)
            d.rectangle((X + 48 - m, Y + 48 - m, X + 48 + m - 2, Y + 48 + m - 2), fill=f)
            if i < sc.get("numbers", 6):
                center_txt = str(2 ** i); fnt = F(34)
                bb = d.textbbox((0, 0), center_txt, font=fnt)
                d.text((X + 47 - (bb[2] - bb[0]) / 2 - bb[0], Y + 28), center_txt, font=fnt, fill=C("white"), stroke_width=3, stroke_fill=BG)
    if k >= 64:
        X, Y = x0 + 7 * cs, y0 + 7 * cs
        d.rectangle((X - 3, Y - 3, X + cs + 1, Y + cs + 1), outline=C("pink"), width=7)
    for lab in sc.get("labels", []):
        ts = T_.sent(lab["at"])
        if t < ts or ("until" in lab and t >= T_.sent(lab["until"])): continue
        q = prog(t, ts, ts + 0.4); col = C(lab.get("color", "white"))
        y = lab.get("y", 1110) + int((1 - q) * 30)
        center(d, lab["text"], y, F(lab.get("size", 54)), col)

SC_FN = {"counter": sc_counter, "timeline": sc_timeline, "cards": sc_cards, "bars": sc_bars, "board": sc_board}

_SPR = {}
def okto_layer(im, t, mood):
    import maskottchen
    PH = 48; per = 2 * 3.14159265 / 1.7
    ph = int((t % per) / per * PH)
    key = (mood, ph)
    if key not in _SPR: _SPR[key] = maskottchen.okto_sprite(OKTO["size"], mood, ph / PH * per)
    sp = _SPR[key]; n, nh = sp.size
    bob = int(7 * __import__("math").sin(t * 2.4))
    im.paste(sp, (int(W / 2 - n / 2), int(OKTO["y"] - nh * 0.37 + bob)), sp)

def subtitle(d, t, ep, T_):
    for i, s in reversed(list(enumerate(ep["sentences"]))):
        a, b = T_.sent(i) - 0.05, T_.sent_end(i) + 0.2
        if a <= t <= b:
            lines = s["sub"].split("\n"); fnt = F(60); y = 1480 - (len(lines) - 1) * 40
            for k, ln in enumerate(lines):
                bb = d.textbbox((0, 0), ln, font=fnt)
                d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y + k * 80), ln, font=fnt, fill=C("white"), stroke_width=8, stroke_fill=BG)
            return

def frame(t, ep, T_, ranges):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    k = max(i for i in range(len(ranges)) if t >= ranges[i][0] - 1e-9)
    sc = ep["scenes"][k]; SC_FN[sc["type"]](d, t, ranges[k][0], ranges[k][1], sc, T_)
    if OKTO["on"]: okto_layer(im, t, sc.get("mood", "calm")); d = ImageDraw.Draw(im)
    subtitle(d, t, ep, T_)
    return im

def main():
    audio, wj, ej, out = sys.argv[1:5]
    os.makedirs(out, exist_ok=True)
    words = json.load(open(wj)); ep = json.load(open(ej))
    if ep.get("okto"):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        OKTO.update(on=True, size=ep.get("okto_size", 105), y=ep.get("okto_y", 1300))
    p = plan(audio, words, ep); T_ = T(p)
    ep["scenes"][0]["first"] = 0
    ranges = []
    for k, sc in enumerate(ep["scenes"]):
        a = 0.0 if k == 0 else T_.new(p["cuts"][k - 1] + 1e-6)
        b = T_.new(p["cuts"][k] - 1e-6) + p["gap"] if k < len(p["cuts"]) else T_.dur()
        ranges.append((a, b))
    dur = T_.dur()
    wav = os.path.join(out, "audio.wav"); make_audio(audio, wav, p)
    n = int(dur * FPS); video = os.path.join(out, "video.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
           "-shortest", "-movflags", "+faststart", video]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n): pr.stdin.write(frame(i / FPS, ep, T_, ranges).tobytes())
    pr.stdin.close(); pr.wait(); os.remove(wav)
    # Kontaktbogen: je Szene 2 Bilder
    ts = []
    for a, b in ranges: ts += [a + (b - a) * 0.45, b - 0.4]
    ims = [frame(min(x, dur - 0.05), ep, T_, ranges).resize((216, 384)) for x in ts]
    sheet = Image.new("RGB", (216 * len(ims), 384)); [sheet.paste(im, (i * 216, 0)) for i, im in enumerate(ims)]
    sheet.save(os.path.join(out, "kontaktbogen.png"))
    # Pruefung
    pr_ = sh(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height", "-show_entries", "format=duration", "-of", "json", video])
    info = json.loads(pr_.stdout)
    rep = dict(dauer=round(float(info["format"]["duration"]), 2), streams=[s["codec_type"] for s in info["streams"]],
               aufloesung=[(s.get("width"), s.get("height")) for s in info["streams"] if s["codec_type"] == "video"],
               lueckenlaenge=round(p["gap"], 2), satz_starts=[round(T_.sent(i), 2) for i in range(len(ep["sentences"]))],
               szenen=[(round(a, 2), round(b, 2)) for a, b in ranges], dauer_ok=18 <= dur <= 40)
    json.dump(rep, open(os.path.join(out, "bericht.json"), "w"), indent=1)
    print(json.dumps(rep, ensure_ascii=False))

if __name__ == "__main__": main()
