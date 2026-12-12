"""Jaisa Tha #5: the Toda house of the Nilgiris. Assembles the reel from stills of the site's own 3D model
(toda_shoot.py). Slow push-in, crossfades, checked text in a
panel below a framed picture window (110-970 px, so nothing touches the frame edge), both logos top right on every frame.
Writes OUT/video_hq.mp4 (1080x1920, 30 fps). Score: score/varnamala_score.py (original, synthesised).
Paths: stills in /tmp/claude-0/jt4/frames, fonts in /tmp/claude-0/fonts (Noto Sans and Tiro from
@fontsource, latin + latin-ext merged to TTF)."""
import math, subprocess, os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(D))
FR = "/tmp/claude-0/jt5/frames"
OUT = "/tmp/claude-0/jt5/out"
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
    ("hero", "JAISA THA  ·  AS IT WAS", "The Toda house", "The half-barrel house of the Toda people of the Nilgiri hills, rebuilt in 3D from published accounts of the 1860s and 1900s. Every estimated part is tagged.", 5.6, 0.55),
    ("side", "DOCUMENTED  ·  THE NAME", "Ars", "W. H. R. Rivers, whose research among the Todas dates from 1901–02, records the house as the ars, \u201cshaped like half a barrel\u201d.", 5.2, 0.48),
    ("hero2", "DOCUMENTED  ·  THE SHAPE", "A roof beyond the door", "Its barrel-like roof and sides run well beyond the front partition that holds the door (Rivers, 1906).", 5.0, 0.52),
    ("side2", "MEASURED  ·  THE 1860s", "18 by 9 feet", "Dr J. Shortt, quoted by J. W. Breeks in 1873: usually 10 ft (3.05 m) high, 18 ft (5.49 m) long and 9 ft (2.74 m) broad.", 6.0, 0.48),
    ("door", "MEASURED  ·  THE DOORWAY", "32 inches high", "The doorway is 32 in (81 cm) high and 18 in (46 cm) wide. You go in on all fours, and a solid slab of wood slides across it on the inside.", 6.4, 0.50),
    ("insidez", "DOCUMENTED  ·  BUILT OF", "Bamboo, rattan, thatch", "Bamboo laid close together, fastened with rattan and thatched; the end walls are solid blocks of wood (Shortt).", 5.6, 0.42),
    ("inside", "DOCUMENTED  ·  INSIDE", "Platform and fire", "Raised sleeping places, called t\u00fcn (Rivers). Shortt: a clay platform about 2 ft (61 cm) high on one side, the fireplace on the other.", 6.0, 0.50),
    ("insidez2", "DOCUMENTED  ·  THE FLOOR", "A hole for pounding grain", "The floor is divided in two by the hole in which grain is pounded (Rivers). Shortt gives it as 7 to 9 in (18–23 cm) deep.", 6.0, 0.55),
    ("above", "DOCUMENTED  ·  OUTSIDE", "Seats and a stone wall", "Raised seats, called kwott\u00fcn, usually stand either side of the door (Rivers). Shortt: a loose-stone wall 2 to 3 ft (0.6–0.9 m) high round each hut.", 6.2, 0.46),
    ("hero3", "THEN AND NOW", "A living community", "The Todas live in the Nilgiris today; these accounts record their houses as they were in the 1860s and 1900s. The sacred dairies are not modelled; the figure is for scale.", 6.0, 0.55),
    ("end", "", "", "", 5.0, 0.5),
]
SRC = {"hero2": "hero", "hero3": "hero", "side2": "side", "insidez2": "insidez"}
XF = 0.45
LABEL = "Reconstruction from published surveys. Estimated parts tagged."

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
    for t in ["Turn the house yourself:", "the 3D model is free on our site."]:
        d.text(((W - d.textlength(t, font=sf)) / 2, y), t, font=sf, fill=PLASTER); y += 76
    def fit(t, size, weight):
        while d.textlength(t, font=sans(size, weight)) > W - 2 * 90: size -= 1
        return sans(size, weight)
    u = "talaash-heritage.pages.dev/3d-toda-dwelling"
    uf = fit(u, 34, 700)
    d.text(((W - d.textlength(u, font=uf)) / 2, y + 20), u, font=uf, fill=GOLD); y += 120
    sf2 = sans(32, 400)
    t = "Learn anthropology with us:"
    d.text(((W - d.textlength(t, font=sf2)) / 2, y), t, font=sf2, fill=PLASTER); y += 52
    u2 = "talaash-heritage.pages.dev/anthropology-and-tribal-india"
    uf2 = fit(u2, 30, 700)
    d.text(((W - d.textlength(u2, font=uf2)) / 2, y), u2, font=uf2, fill=GOLD)
    hf = sans(30, 600)
    for k, s in enumerate(["Instagram @talaashheritage  ·  YouTube @talaashheritage1967",
                           "LinkedIn and Facebook: Talaash Heritage",
                           "3D series with @archaeologywala"]):
        d.text(((W - d.textlength(s, font=hf)) / 2, 1290 + k * 50), s, font=hf, fill=PLASTER)
    rf = sans(26, 400)
    for k, s in enumerate(["Sources: W. H. R. Rivers, The Todas (1906), preface, pp. 24–30;",
                           "J. Shortt (1868), quoted in J. W. Breeks (1873)"]):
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
