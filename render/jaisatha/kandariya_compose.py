"""Jaisa Tha #4: Kandariya Mahadeva. Assembles the reel from stills of the site's own 3D model
(kandariya_shoot.py; extra close views with negative zoom). Slow push-in, crossfades, checked text in a
panel below a framed picture window (110-970 px, so nothing touches the frame edge), both logos top right on every frame.
Writes OUT/video_hq.mp4 (1080x1920, 30 fps). Score: score/varnamala_score.py (original, synthesised).
Paths: stills in /tmp/claude-0/jt4/frames, fonts in /tmp/claude-0/fonts (Noto Sans and Tiro from
@fontsource, latin + latin-ext merged to TTF)."""
import math, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(D))
FR = "/tmp/claude-0/jt4/frames"
OUT = "/tmp/claude-0/jt4/out"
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
    ("hero", "JAISA THA  ·  AS IT WAS", "Kandariya Mahadeva", "The largest and loftiest standing temple at Khajuraho, rebuilt in 3D from Alexander Cunningham's survey. Every estimated part is tagged.", 5.2, 0.50),
    ("front", "WHEN", "The 11th century CE", "A Śiva temple of the Chandela kings. Krishna Deva's guide for the ASI suggests about 1025–50 CE.", 4.8, 0.45),
    ("close", "MEASURED", "109 by 59½ feet", "Cunningham measured it: 109 ft (33.2 m) long, 59½ ft (18.1 m) wide and 116½ ft (35.5 m) high above the ground. The ASI guide gives about 30.5 m long and high, and 20 m wide, without the platform.", 6.8, 0.42),
    ("section", "MEASURED  ·  DERIVED", "A floor 28½ ft up", "It rises 88 ft (26.8 m) above its own floor, so on Cunningham's figures the floor stands about 28½ ft (8.7 m) up. The moulded plinth alone is 18 ft. The model's terrace height is estimated.", 6.6, 0.42),
    ("plan", "DOCUMENTED  ·  THE PLAN", "A double cross", "Portico, hall, great hall with transepts, vestibule and sanctum. Three open porticoes light a passage round the sanctum. Plan after Cunningham's survey.", 5.6, 0.42),
    ("sec2", "DOCUMENTED  ·  THE ROOFS", "Rising in steps", "Each part has its own pinnacled roof, rising from the low pyramid of the entrance to the lofty spire of the sanctum.", 5.4, 0.40),
    ("spire", "DOCUMENTED  ·  THE SPIRE", "84 smaller copies", "The great spire is decorated with an ascending series of 84 smaller replicas of itself. Their grouping and the tower's curve are estimated.", 5.8, 0.36),
    ("sec2b", "DOCUMENTED  ·  INSIDE", "Four central pillars", "The great hall's ceiling sits between four central pillars, each with eight brackets for statues. Chamber sizes are estimated.", 5.4, 0.46),
    ("hall", "DOCUMENTED  ·  THE SANCTUM", "A marble liṅga", "A passage runs right round the sanctum, which holds a marble liṅga, shown here as a plain shape.", 5.0, 0.40),
    ("closeb", "DOCUMENTED  ·  CARVED", "872 statues", "In the 1860s Cunningham counted 226 statues inside and 646 outside. The model shows plain blocks, not the figures. Khajuraho's sandstone comes in shades of buff, pink or pale yellow.", 6.2, 0.40),
    ("end", "", "", "", 5.0, 0.5),
]
SRC = {"sec2b": "sec2", "closeb": "close"}
XF = 0.45
LABEL = "Reconstruction from published surveys and plans. Estimated parts tagged."

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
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
    for t in ["Turn the temple yourself:", "the 3D model is free on our site."]:
        d.text(((W - d.textlength(t, font=sf)) / 2, y), t, font=sf, fill=PLASTER); y += 76
    uf = sans(34, 700)
    u = "talaash-heritage.pages.dev/3d-kandariya-mahadeva"
    d.text(((W - d.textlength(u, font=uf)) / 2, y + 20), u, font=uf, fill=GOLD); y += 120
    sf2 = sans(32, 400)
    t = "Study Khajuraho's architecture with us:"
    d.text(((W - d.textlength(t, font=sf2)) / 2, y), t, font=sf2, fill=PLASTER); y += 52
    u2 = "talaash-heritage.pages.dev/khajuraho-architecture-deep-dive"
    uf2 = sans(30, 700)
    d.text(((W - d.textlength(u2, font=uf2)) / 2, y), u2, font=uf2, fill=GOLD)
    hf = sans(30, 600)
    for k, s in enumerate(["Instagram @talaashheritage  ·  YouTube @talaashheritage1967",
                           "LinkedIn and Facebook: Talaash Heritage",
                           "3D series with @archaeologywala"]):
        d.text(((W - d.textlength(s, font=hf)) / 2, 1290 + k * 50), s, font=hf, fill=PLASTER)
    rf = sans(26, 400)
    for k, s in enumerate(["Sources: A. Cunningham, ASI Reports vol. II, pp. 419–420;",
                           "Krishna Deva, Khajuraho (Archaeological Survey of India)"]):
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
