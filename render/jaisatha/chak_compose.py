"""Jaisa Tha #9: the potter's wheel, as recorded in 1895. Assembles the reel from stills of chak_scene.html
(chak_shoot.py). Slow push-in, crossfades, checked text in a
panel below a framed picture window (110-970 px, so nothing touches the frame edge), both logos top right on every frame.
Writes OUT/video_hq.mp4 (1080x1920, 30 fps). Score: score/varnamala_score.py (original, synthesised).
Paths: stills in /tmp/claude-0/jt9/frames, fonts in /tmp/claude-0/fonts (Noto Sans and Tiro from
@fontsource, latin + latin-ext merged to TTF)."""
import math, subprocess, os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(D))
FR = "/tmp/claude-0/jt9/frames"
OUT = "/tmp/claude-0/jt9/out"
W, H, FPS = 1080, 1920, 30
F = "/tmp/claude-0/fonts/"
SERIF = F + "Tiro.ttf"
GOLD = (221, 166, 56)
PLASTER = (250, 248, 243)
SOFT = (230, 225, 214)
CHARCOAL = (34, 31, 36)

def sans(size, weight=400):
    return ImageFont.truetype(F + "NotoSans-%d.ttf" % weight, size)

# (still, eyebrow, heading, body, seconds, focus_y)
SEG = [
    ("hero", "JAISA THA  \u00b7  AS IT WAS", "The potter\u2019s wheel, 1895", "How the common potter\u2019s wheel of the North-Western Provinces and Oudh (roughly today\u2019s Uttar Pradesh and Uttarakhand) was built and spun, in plain 3D shapes from H. R. C. Dobbs\u2019s monograph of 1895.", 6.6, 0.5),
    ("chak", "DOCUMENTED  \u00b7  THE CH\u0100K", "The common wheel", "The commonest wheel was the single wheel, the ch\u0101k, turned by hand. Most were made of clay; some of stone or wood.", 5.2, 0.5),
    ("earth", "DOCUMENTED  \u00b7  EARTH AND HAIR", "Made by the potter", "The potter made a clay wheel himself, from earth mixed with goat\u2019s hair, and dried it in the sun.", 4.8, 0.5),
    ("size", "DOCUMENTED  \u00b7  SIZE", "About 3 feet across", "About 3 ft (0.9 m) across and 3 in (7.6 cm) thick, it weighed about 2 maunds: roughly 75 kg, taking the standard maund.", 5.8, 0.5),
    ("pivot", "DOCUMENTED  \u00b7  THE PIVOT", "A socket and a pin", "A stone slab with a hole, set in the centre of the underside, took the axle: a wooden or iron pin fixed in the ground. A slab of baked clay or stone was let into the top.", 6.6, 0.5),
    ("spin", "DOCUMENTED  \u00b7  SPINNING", "A stick in a hole", "The potter fitted a turning stick about 3 ft (0.9 m) long into a hole near the rim. A few vigorous turns kept the wheel spinning steadily for at least five minutes.", 6.6, 0.5),
    ("throw", "DOCUMENTED  \u00b7  THROWING", "Cut off with a string", "The rough shape of the pot was drawn up on top of a pillar of clay on the wheel, then cut off with a string.", 5.2, 0.5),
    ("beat", "DOCUMENTED  \u00b7  BEATING", "Pestle and mallet", "A big pot such as a gharra was only roughly formed on the wheel. After 24 hours\u2019 drying, its bottom was filled in and it was beaten out: an earthenware pestle inside, a mallet shaped like a thick, flat wooden ladle outside.", 7.4, 0.5),
    ("pit", "DOCUMENTED  \u00b7  A RARER KIND", "The pit wheel", "A double wooden wheel, set in a pit about 3 ft (0.9 m) deep, was turned with the foot.", 4.8, 0.5),
    ("tagged", "ESTIMATED  \u00b7  NOT IN THE RECORD", "Our guesses, in gold", "Dobbs\u2019s account has no drawing. The pin, block, slabs and stick are shaped by us, and all colours are estimated. The 1.7 m figure is for scale.", 6.2, 0.5),
    ("end", "", "", "", 5.2, 0.5),
]
SRC = {}
XF = 0.45
LABEL = "Reconstruction from a published account. Estimated parts tagged."

def wrap(d, text, f, width):
    words, lines, cur = text.split(' '), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

TL = Image.open(f"{REPO}/site/assets/img/logo-badge.png").convert("RGBA").resize((124, 124), Image.LANCZOS)
AW = Image.open(f"{REPO}/site/assets/img/archaeologywala-logo.png").convert("RGBA").resize((96, 97), Image.LANCZOS)

def logos(im):
    im.alpha_composite(AW, (W - 84 - 124 - 64 - 96, 68))
    im.alpha_composite(TL, (W - 84 - 124, 54))
    return im

WX0, WY0, WX1, WY1 = 110, 220, 970, 1200   # picture window: nothing touches the frame edge

def text_layer(eyebrow, heading, body):
    body = re.sub(r"(\d) (in|cm|ft|m)\b", "\\1\u00a0\\2", body)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    bf = sans(40, 400)
    lines = wrap(d, body, bf, W - 2 * 84)
    block = 56 + 112 + 56 * len(lines)
    x, y = 84, H - 160 - block
    d.text((x, y), eyebrow, font=sans(32, 700), fill=GOLD + (255,)); y += 56
    d.text((x, y), heading, font=ImageFont.truetype(SERIF, 84), fill=PLASTER + (255,)); y += 112
    for line in lines:
        d.text((x, y), line, font=bf, fill=SOFT + (255,)); y += 56
    lf = sans(25, 400)
    lw = d.textlength(LABEL, font=lf)
    d.rounded_rectangle([(W - lw) / 2 - 22, H - 122, (W + lw) / 2 + 22, H - 70], radius=26, fill=(52, 48, 54, 255))
    d.text(((W - lw) / 2, H - 112), LABEL, font=lf, fill=(240, 236, 228, 245))
    return logos(im)

def end_card():
    im = Image.new("RGBA", (W, H), CHARCOAL + (255,))
    big = Image.open(f"{REPO}/site/assets/img/logo-badge.png").convert("RGBA").resize((340, 340), Image.LANCZOS)
    aw = Image.open(f"{REPO}/site/assets/img/archaeologywala-logo.png").convert("RGBA").resize((264, 268), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    im.alpha_composite(big, (140, 330))
    d.ellipse([W - 140 - 340, 330, W - 140, 670], fill=(250, 248, 243, 255))
    im.alpha_composite(aw, (W - 140 - 340 + 38, 366))
    sf = ImageFont.truetype(SERIF, 54)
    y = 770
    for t in ["The potter\u2019s wheel, as recorded in 1895:", "shape clay by hand in our pottery workshop."]:
        d.text(((W - d.textlength(t, font=sf)) / 2, y), t, font=sf, fill=PLASTER); y += 76
    def fit(t, size, weight):
        while d.textlength(t, font=sans(size, weight)) > W - 2 * 90: size -= 1
        return sans(size, weight)
    u = "talaash-heritage.pages.dev/clay-and-the-past-a-pottery-workshop"
    uf = fit(u, 38, 700)
    d.text(((W - d.textlength(u, font=uf)) / 2, y + 30), u, font=uf, fill=GOLD)
    hf = sans(30, 600)
    for k, s in enumerate(["Instagram @talaashheritage  ·  YouTube @talaashheritage1967",
                           "LinkedIn and Facebook: Talaash Heritage",
                           "3D series with @archaeologywala"]):
        d.text(((W - d.textlength(s, font=hf)) / 2, 1290 + k * 50), s, font=hf, fill=PLASTER)
    rf = sans(26, 400)
    for k, s in enumerate(["Source: H. R. C. Dobbs, A Monograph on the Pottery",
                           "and Glass Industries of the North-Western Provinces",
                           "and Oudh (Allahabad, 1895), pp. 7\u20139"]):
        d.text(((W - d.textlength(s, font=rf)) / 2, 1500 + k * 40), s, font=rf, fill=SOFT)
    lf = sans(25, 400); lw = d.textlength(LABEL, font=lf)
    d.text(((W - lw) / 2, H - 112), LABEL, font=lf, fill=(200, 196, 188))
    return logos(im).convert("RGB")

stills = {s: Image.open(f"{FR}/{SRC.get(s, s)}.png").convert("RGB") for s, *_ in SEG if s != "end"}
END = end_card()
layers = [text_layer(e, h, b) if s != "end" else None for s, e, h, b, _, _ in SEG]

MASK = Image.new("L", (WX1 - WX0, WY1 - WY0), 0)
ImageDraw.Draw(MASK).rounded_rectangle([0, 0, WX1 - WX0 - 1, WY1 - WY0 - 1], radius=28, fill=255)

def base_frame(i, t):
    s, dur, fy = SEG[i][0], SEG[i][4], SEG[i][5]
    if s == "end":
        return END.copy()
    img = stills[s]
    ww, wh = WX1 - WX0, WY1 - WY0
    z = 1.0 + 0.035 * (t / dur)
    w = int(W / z); h = int(w * wh / ww)
    dx = 10 * math.sin(math.pi * (t / dur) - math.pi / 2) * (1 if i % 2 else -1)
    bx = int(max(0, min(W - w, W / 2 + dx - w / 2))); by = int(max(0, min(H - h, H * fy - h / 2)))
    pic = img.crop((bx, by, bx + w, by + h)).resize((ww, wh), Image.BILINEAR)
    canvas = Image.new("RGB", (W, H), CHARCOAL)
    canvas.paste(pic, (WX0, WY0), MASK)
    return canvas

def frame(i, t):
    f = base_frame(i, t).convert("RGBA")
    if layers[i] is not None:
        a = min(1.0, max(0.0, (t - 0.2) / 0.45))
        L = layers[i]
        if a < 1:
            L2 = L.copy(); L2.putalpha(L.getchannel("A").point(lambda v: int(v * a)))
            f = Image.alpha_composite(f, L2)
            f = logos(f)
        else:
            f = Image.alpha_composite(f, L)
    else:
        f = logos(f)
    return f.convert("RGB")

starts, acc = [], 0.0
for k, seg in enumerate(SEG):
    starts.append(acc); acc += seg[4] - (XF if k < len(SEG) - 1 else 0)
TOTAL = acc; N = int(TOTAL * FPS)
os.makedirs(OUT, exist_ok=True)
if os.environ.get("PREVIEW"):
    for i in range(len(SEG)):
        frame(i, SEG[i][4] - 0.6).save(f"{OUT}/p{i:02d}.png")
    print("TOTAL", round(TOTAL, 2))
    raise SystemExit
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", f"{OUT}/video_hq.mp4"], stdin=subprocess.PIPE)
for n in range(N):
    T = n / FPS
    i = max(k for k in range(len(SEG)) if starts[k] <= T)
    t = T - starts[i]
    img = frame(i, t)
    if i > 0 and t < XF:
        img = Image.blend(frame(i - 1, T - starts[i - 1]), img, t / XF)
    ff.stdin.write(img.tobytes())
ff.stdin.close(); ff.wait()
print("TOTAL", round(TOTAL, 2), "frames", N)
