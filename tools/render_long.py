#!/usr/bin/env python3
"""Zehnhoch: Renderer fuers Langformat (16:9, 1920x1080, 24 fps) mit Okto.
Aufruf: render_long.py <audio.mp3> <words.json> <episode.json> <outdir> [--workers N] [--maskottchen PFAD]
  words.json   = Liste {"text","start"} aus ElevenLabs (Audio-Tags wie "[curious," werden ignoriert)
  episode.json = {"title","sentences":[{"text","sub","mood"?}], "scenes":[{"first":int,"type":...,"chapter"?:str,"mood"?:str}]}
Szenentypen: hook, scale, counter, bars, cards, outro.   Teilrender mit --from SEK --to SEK (fuer lange Videos in mehreren Laeufen; danach mit ffmpeg concat -c copy verbinden).
Schreibt <outdir>/video.mp4, kontaktbogen.png, bericht.json.
Die Szene beginnt mit dem Satz "first"; Zeiten kommen direkt aus den Wortzeiten (keine Pausen eingefuegt).
Mehrere Prozesse rendern je ein Zeitstueck und kodieren es selbst (kein Daten-Stau), danach wird verbunden und der Ton gemischt."""
import sys, os, json, math, re, subprocess, time
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 24
PAD_START, PAD_END = 0.5, 1.8
BG = (12, 20, 42); CARD = (24, 36, 70); LINE = (60, 80, 130)
COL = {"amber": (255, 183, 51), "teal": (45, 212, 191), "pink": (244, 114, 182), "green": (74, 222, 128),
       "red": (248, 90, 90), "white": (240, 244, 255), "dim": (130, 146, 184), "violet": (160, 120, 255)}
def C(x): return COL.get(x, x if isinstance(x, (tuple, list)) else COL["white"])
FB = ["/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
FR = ["/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"] + FB
_fc = {}
def F(sz, bold=True):
    k = (sz, bold)
    if k not in _fc:
        for p in (FB if bold else FR):
            if os.path.exists(p): _fc[k] = ImageFont.truetype(p, sz); break
        else: _fc[k] = ImageFont.load_default()
    return _fc[k]

def sh(cmd): return subprocess.run(cmd, capture_output=True, text=True)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def prog(t, a, b): return ease((t - a) / (b - a)) if b > a else 1.0
def de(x, dec=0):
    return f"{x:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")

# ---------- Zeichenhilfen ----------
def text_c(d, s, x, y, font, fill, stroke=0):
    d.text((x, y), s, font=font, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=BG)

def pow10(d, x, y, exp, size, fill, anchor="m"):
    """zeichnet 10^exp: Basis gross, Exponent klein und hochgestellt"""
    fb, fe = F(size), F(int(size * 0.55))
    e = str(exp).replace("-", "−")
    wb = d.textlength("10", font=fb); we = d.textlength(e, font=fe)
    x0 = x - (wb + we) / 2 if anchor == "m" else x
    d.text((x0, y), "10", font=fb, fill=fill, anchor="lm")
    d.text((x0 + wb + size * 0.02, y - size * 0.32), e, font=fe, fill=fill, anchor="lm")

def wrap(d, s, font, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    return out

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

def plan(audio, words, ep):
    ws = clean_words(words); st, idx = [], 0
    for s in ep["sentences"]:
        n = len(s["text"].split()); chunk = ws[idx: idx + n]
        if len(chunk) < n: raise SystemExit(f"FEHLER: Wortzahl passt nicht (Satz '{s['text'][:30]}')")
        st.append(chunk[0]["start"] + PAD_START); idx += n
    if idx != len(ws): print("WARNUNG: uebrige Woerter", len(ws) - idx, file=sys.stderr)
    total = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", audio]).stdout)
    dur = total + PAD_START + PAD_END
    en = [st[i + 1] if i + 1 < len(st) else dur - 0.4 for i in range(len(st))]
    ranges = []
    for k, sc in enumerate(ep["scenes"]):
        a = 0.0 if k == 0 else st[sc["first"]]
        b = st[ep["scenes"][k + 1]["first"]] if k + 1 < len(ep["scenes"]) else dur
        ranges.append((a, b))
    return dict(st=st, en=en, dur=dur, ranges=ranges)

# ---------- Okto ----------
SPR = {}; SPR_N = 36; SPR_PERIOD = 2 * math.pi / 1.7
def build_sprites(moods, size, path):
    sys.path.insert(0, path)
    import maskottchen as mk
    mk.S = 2
    for m in moods:
        SPR[m] = [mk.okto_sprite(size, m, SPR_PERIOD * i / SPR_N) for i in range(SPR_N)]

def okto(im, t, mood, cx, cy, big=1.0):
    fr = SPR[mood][int((t % SPR_PERIOD) / SPR_PERIOD * SPR_N) % SPR_N]
    if big != 1.0: fr = fr.resize((int(fr.width * big), int(fr.height * big)), Image.LANCZOS)
    im.paste(fr, (int(cx - fr.width / 2), int(cy - fr.height * 0.37)), fr)

# ---------- Szenen ----------
CX0, CX1 = 110, 1440            # Inhaltsbereich (rechts davon steht Okto)
def head(d, sc, ep, ki, n):
    if sc.get("title"): d.text((CX0, 120), sc["title"], font=F(60), fill=C(sc.get("color", "amber")), anchor="lm")
    d.text((W - 60, 56), "ZEHNHOCH", font=F(34), fill=C("dim"), anchor="rm")
    if sc.get("chapter"): d.text((CX0, 56), f"Kapitel {sc['_cn']}: {sc['chapter']}", font=F(32, False), fill=C("dim"), anchor="lm")

def sc_hook(d, t, a, b, sc, T):
    e0, e1 = sc.get("exp_from", 0), sc["exp"]
    p = prog(t, a + 0.4, a + 3.0); ev = int(round(e0 + (e1 - e0) * p))
    pow10(d, 780, 420, ev, 300, C(sc.get("color", "amber")))
    if t > a + 2.6:
        q = prog(t, a + 2.6, a + 3.4)
        for i, ln in enumerate(wrap(d, sc["label"], F(58), 1150)):
            d.text((780, 640 + i * 74 + int((1 - q) * 30)), ln, font=F(58, False), fill=tuple(int(c * q + BG[j] * (1 - q)) for j, c in enumerate(C("white"))), anchor="mm")

def sc_scale(d, t, a, b, sc, T):
    e0, e1, step = sc["from"], sc["to"], sc.get("step", 5)
    x = lambda e: CX0 + 60 + (e - e0) / (e1 - e0) * (CX1 - CX0 - 120)
    y0 = 560
    d.line((x(e0), y0, x(e1), y0), fill=LINE, width=8)
    e = e0
    while e <= e1:
        d.line((x(e), y0 - 14, x(e), y0 + 14), fill=LINE, width=5)
        pow10(d, x(e), y0 + 52, e, 30, C("dim"))
        e += step
    shown = [m for m in sc["marks"] if t >= T.sent(m["at"])]
    if shown:
        d.line((x(e0), y0, x(shown[-1]["exp"]), y0), fill=C(sc.get("color", "amber")), width=12)
    for i, m in enumerate(sc["marks"]):
        ts = T.sent(m["at"])
        if t < ts: continue
        q = prog(t, ts, ts + 0.5); col = C(m.get("color", "amber")); cx = x(m["exp"]); last = (m is shown[-1])
        r = int((20 if last else 14) * q)
        d.ellipse((cx - r, y0 - r, cx + r, y0 + r), fill=col, outline=BG, width=5)
        up = (i % 2 == 0); dy = (-1 if up else 1) * (170 if True else 0)
        yy = y0 + dy + (-int((1 - q) * 30) if up else int((1 - q) * 30))
        d.line((cx, y0 + (-r if up else r), cx, yy + (88 if up else -36)), fill=col, width=4)
        text_c(d, m["label"], cx, yy, F(46 if last else 40), C("white"))
        text_c(d, m["value"], cx, yy + 54, F(34, False), col)

def sc_counter(d, t, a, b, sc, T):
    col = C(sc.get("color", "amber")); p = prog(t, a + 0.6, b - 1.5)
    v = sc["from"] + (sc["to"] - sc["from"]) * p; dec = sc.get("decimals", 0)
    text_c(d, de(v, dec) if p < 0.995 else de(sc["to"], dec), 780, 450, F(230), C("white"))
    text_c(d, sc.get("unit", ""), 780, 650, F(72), col)
    ni = sc.get("note_at")
    if ni is not None and t >= T.sent(ni):
        q = prog(t, T.sent(ni), T.sent(ni) + 0.5); oy = int((1 - q) * 30)
        d.rounded_rectangle((300, 760 + oy, 1260, 880 + oy), 36, fill=CARD, outline=C(sc.get("note_color", "teal")), width=5)
        text_c(d, sc["note"], 780, 820 + oy, F(54), C(sc.get("note_color", "teal")))

def sc_bars(d, t, a, b, sc, T):
    items = sc["items"]; lo, hi = sc["exp_min"], sc["exp_max"]; y = 250; gap = min(150, 640 // max(1, len(items)))
    for it in items:
        ts = T.sent(it.get("at", sc["first"])); q = prog(t, ts, ts + 1.2) if t >= ts else 0; col = C(it.get("color", "teal"))
        d.text((CX0, y), it["label"], font=F(42), fill=C("white"), anchor="lm")
        d.rounded_rectangle((CX0, y + 38, CX1 - 40, y + 86), 18, fill=CARD)
        wv = int((CX1 - 40 - CX0) * (it["exp"] - lo) / (hi - lo) * q)
        if q > 0: d.rounded_rectangle((CX0, y + 38, CX0 + max(14, wv), y + 86), 18, fill=col)
        if q > 0.9: d.text((CX1 - 40, y), it["text"], font=F(38), fill=col, anchor="rm")
        y += gap
    if sc.get("note") and t >= T.sent(sc.get("note_at", sc["first"])):
        text_c(d, sc["note"], 780, 900, F(44), C("pink"))

def sc_cards(d, t, a, b, sc, T):
    items = sc["items"]; n = len(items); h = min(150, int(620 / n) - 24); y0 = 230; p = prog(t, a, a + 0.5)
    for i, it in enumerate(items):
        ts = T.sent(it["at"]) if "at" in it else a
        if t < ts: continue
        q = prog(t, ts, ts + 0.4); y = y0 + i * (h + 24) + int((1 - q) * 30); col = C(it.get("color", "teal"))
        d.rounded_rectangle((CX0, y, CX1 - 40, y + h), 30, fill=CARD, outline=col, width=5)
        d.text((CX0 + 40, y + h / 2), it["label"], font=F(44), fill=col, anchor="lm")
        d.text((CX1 - 80, y + h / 2), it["value"], font=F(44), fill=C("white"), anchor="rm")

def sc_outro(d, t, a, b, sc, T):
    q = prog(t, a + 0.3, a + 1.2)
    text_c(d, "ZEHNHOCH", 780, 330, F(150), tuple(int(c * q + BG[j] * (1 - q)) for j, c in enumerate(C("white"))))
    text_c(d, "Zahlen, die man nicht fühlen kann", 780, 460, F(54), C("amber"))
    if sc.get("question") and t > a + 1.4:
        q2 = prog(t, a + 1.4, a + 2.2)
        for i, ln in enumerate(wrap(d, sc["question"], F(54), 1150)):
            d.text((780, 620 + i * 72), ln, font=F(54, False), fill=tuple(int(c * q2 + BG[j] * (1 - q2)) for j, c in enumerate(C("white"))), anchor="mm")

SC_FN = {"hook": sc_hook, "scale": sc_scale, "counter": sc_counter, "bars": sc_bars, "cards": sc_cards, "outro": sc_outro}

def subtitle(d, t, ep, T):
    for i, s in enumerate(ep["sentences"]):
        if T.p["st"][i] - 0.05 <= t <= T.p["en"][i] + 0.15:
            lines = s["sub"].split("\n"); fnt = F(54); y = 960 - (len(lines) - 1) * 34
            for k, ln in enumerate(lines): d.text((780, y + k * 68), ln, font=fnt, fill=C("white"), anchor="mm", stroke_width=8, stroke_fill=BG)
            return

class TT:
    def __init__(s, p): s.p = p
    def sent(s, i): return s.p["st"][i]

def mood_at(t, ep, T, sc):
    m = sc.get("mood", "calm")
    for i, s in enumerate(ep["sentences"]):
        if "mood" in s and T.p["st"][i] <= t < T.p["en"][i]: m = s["mood"]
    return m

G = {}
def frame(t):
    ep, T, ranges = G["ep"], G["T"], G["ranges"]
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    k = max(i for i in range(len(ranges)) if t >= ranges[i][0] - 1e-9)
    sc = ep["scenes"][k]; head(d, sc, ep, k, len(ranges))
    SC_FN[sc["type"]](d, t, ranges[k][0], ranges[k][1], sc, T)
    big = 1.0
    okto(im, t, mood_at(t, ep, T, sc), 1590, 540, big)
    subtitle(d, t, ep, T)
    return im

def work(job):
    i, f0, f1, out = job
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-g", str(FPS * 2), "-bf", "0", "-an", out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(f0, f1): pr.stdin.write(frame(n / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    return out

def main():
    args = [a for a in sys.argv[1:]]
    workers = 4; mk = os.path.dirname(os.path.abspath(__file__))
    if "--workers" in args: i = args.index("--workers"); workers = int(args[i + 1]); del args[i:i + 2]
    t_from, t_to = None, None
    if "--from" in args: i = args.index("--from"); t_from = float(args[i + 1]); del args[i:i + 2]
    if "--to" in args: i = args.index("--to"); t_to = float(args[i + 1]); del args[i:i + 2]
    if "--maskottchen" in args: i = args.index("--maskottchen"); mk = args[i + 1]; del args[i:i + 2]
    audio, wj, ej, out = args[:4]; os.makedirs(out, exist_ok=True)
    t0 = time.time()
    words = json.load(open(wj)); ep = json.load(open(ej)); p = plan(audio, words, ep); T = TT(p)
    cn = 0
    for sc in ep["scenes"]:
        if sc.get("chapter"): cn += 1; sc["_cn"] = cn
    moods = {sc.get("mood", "calm") for sc in ep["scenes"]} | {s["mood"] for s in ep["sentences"] if "mood" in s}
    build_sprites(sorted(moods), 270, mk)
    G.update(ep=ep, T=T, ranges=p["ranges"])
    nf = int(p["dur"] * FPS)
    part = t_from is not None or t_to is not None            # Teilrender: nur Zeitabschnitt [from, to]
    a_s = t_from or 0.0; b_s = min(t_to if t_to is not None else p["dur"], p["dur"])
    f_a, f_b = int(round(a_s * FPS)), min(nf, int(round(b_s * FPS))); per = math.ceil((f_b - f_a) / workers)
    jobs = [(i, f_a + i * per, min(f_b, f_a + (i + 1) * per), os.path.join(out, f"seg{i}.mp4")) for i in range(workers) if f_a + i * per < f_b]
    with Pool(len(jobs)) as pool: segs = pool.map(work, jobs)
    lst = os.path.join(out, "list.txt"); open(lst, "w").write("".join(f"file '{os.path.abspath(s)}'\n" for s in segs))
    video = os.path.join(out, "video.mp4")
    r = sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", audio, "-filter_complex",
            f"[1:a]adelay={int(PAD_START*1000)}:all=1,apad=pad_dur={PAD_END + 1},atrim=start={f_a / FPS:.3f}:end={f_b / FPS:.3f},asetpts=PTS-STARTPTS[a]",
            "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{(f_b - f_a) / FPS:.3f}", "-movflags", "+faststart", video])
    if r.returncode: raise SystemExit("Mux-Fehler: " + r.stderr)
    for s in segs: os.remove(s)
    ts = []
    if not part:
      for a, b in p["ranges"]: ts += [a + (b - a) * 0.5]
    ims = [frame(min(x, p["dur"] - 0.05)).resize((384, 216)) for x in ts] or [Image.new("RGB", (384, 216))]
    cols = 4; rows = math.ceil(len(ims) / cols); sheet = Image.new("RGB", (384 * cols, 216 * rows))
    for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * 384, (i // cols) * 216))
    sheet.save(os.path.join(out, "kontaktbogen.png"))
    info = json.loads(sh(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height", "-show_entries", "format=duration", "-of", "json", video]).stdout)
    def mmss(x): return f"{int(x // 60):02d}:{int(x % 60):02d}"
    chap = [f"{mmss(p['ranges'][k][0])} {sc['chapter']}" for k, sc in enumerate(ep["scenes"]) if sc.get("chapter")]
    rep = dict(dauer=round(float(info["format"]["duration"]), 2), streams=[s["codec_type"] for s in info["streams"]],
               aufloesung=[(s.get("width"), s.get("height")) for s in info["streams"] if s["codec_type"] == "video"],
               szenen=[(round(a, 1), round(b, 1)) for a, b in p["ranges"]], kapitel=chap, renderzeit_s=round(time.time() - t0, 1),
               dauer_ok=240 <= p["dur"] <= 600)
    json.dump(rep, open(os.path.join(out, "bericht.json"), "w"), indent=1, ensure_ascii=False)
    print(json.dumps(rep, ensure_ascii=False))

if __name__ == "__main__": main()
