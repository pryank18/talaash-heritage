# Jaisa Tha (As it was): Talaash Heritage reel series

One episode per field of TALAASH (archaeology, linguistics, anthropology, arts, Sanskrit, history, heritage), never two archaeology episodes in a row. Each episode points to a Talaash programme or guide. Rules: docs/SOCIAL.md and the project note "social-content-split".

## Episode 1: Purana Qila (made 10 Nov 2026)
- Script, caption, sources and fact-check notes: 01-purana-qila.md
- 3D stills: `pip install bpy` (Blender 5.2 wheel, Python 3.13), then `python3 purana_qila_scene.py STAGE SAMPLES` for STAGE 1..11 (40 samples, about 2 min a still on 2 CPUs). Stage 11 also writes the label positions.
- Assembly: `python3 purana_qila_compose.py` (needs the stills in frames/, the Noto Sans and Tiro Devanagari Sanskrit fonts in fonts/, and site/assets/img/logo-badge.png), then the two-pass encode at 560 kbit/s video + 64 kbit/s mono AAC keeps a 46 s reel under 3.8 MB, the largest file the browser upload accepts.
- Paths inside the scripts point to /home/claude/jaisatha; change them when reusing.

## Episode 2: Sabz Burj, Delhi (made 14 Nov 2026, arts)
- Script, caption, sources, three-check notes: 02-sabz-burj.md
- Stills: three.js r158 in headless Chromium, `python3 sabz_burj_shoot.py` (renders sabz_burj_scene.html for 9 scenes and writes label positions); then `python3 sabz_burj_compose.py` and the two-pass encode at 420 kbit/s + 64 kbit/s mono AAC (55.7 s, 3.45 MB). Paths in the scripts point to /tmp/claude-0/jt2 and /tmp/claude-0/fonts (Noto Sans and Tiro from @fontsource, converted to TTF); change them when reusing.
- From this episode on, both logos sit on every frame: archaeologywala top left, Talaash top right, and both on the end card.

## Making the next episode
1. Script from primary sources; two independent fact checks (one opens every source, one tries to disprove each claim) before rendering.
2. Render, then check every segment frame by frame: text clear of objects, labels on the right layers. Run `python3 edgecheck.py <reel.mp4>`: it must report 0 frames touching an edge (a vertical frame is narrow, so the camera auto-fits each scene inside 110–970 px; the push-in is kept to 3.5% and the sway to 12 px so they never crop).
3. Schedule on @talaashheritage (not at 08:10 or 19:40, the daily slide times), add the entry to content/reels.json, and fill its "instagram" link once it is live.

## Episode 3: the Sanskrit alphabet, a map of the mouth (made 28 Nov 2026, linguistics)
- Script, caption, LinkedIn text, sources, three-check notes: 03-varnamala.md
- Stills: three.js r158 in headless Chromium, `python3 varnamala_shoot.py` (renders varnamala_scene.html from /tmp/claude-0/jt3 for 9 scenes and writes label positions); `python3 varnamala_compose.py`; score `python3 score/varnamala_score.py out.wav 51.5`, then acompressor + volume 19 dB + alimiter 0.56 (gives -14.6 LUFS, -1.9 dBTP); two-pass x264 at 480 kbit/s + 64 kbit/s mono AAC (51.5 s, 3.63 MB). Fonts: Noto Sans latin + latin-ext merged, Tiro Devanagari Sanskrit (latin and devanagari) from @fontsource, converted to TTF with fontTools.
- One framing for every scene so the head never touches the frame edge (edgecheck 0). Logos as in episode 2 v2: archaeologywala at 96 px beside the Talaash badge, no backing disc (tools/reel_qc.py --3d PASS).

## Episode 4: Kandariya Mahadeva (made 5 Dec 2026, history)
- Script, caption, LinkedIn text, sources, three-check notes: 04-kandariya.md
- Stills from the site's own model: serve site/ on localhost:8765, then `python3 kandariya_shoot.py` (wide views) and `python3 kandariya_shoot_close.py` (close views; negative wheel zoom), both into /tmp/claude-0/jt4/frames. `python3 kandariya_compose.py` puts each still in a picture window 110-970 px wide on charcoal with the text below, so edgecheck passes on a full-bleed landscape model. Score: score/varnamala_score.py 57.3 s; acompressor, volume 19 dB, alimiter limit 0.56 with level=disabled (current ffmpeg renormalises without it); two-pass x264 at 430 kbit/s + 64 kbit/s mono AAC (3.65 MB).

## Episode 5: the Toda house of the Nilgiris (made 12 Dec 2026, anthropology)
- Script, caption, LinkedIn text, sources, three-check notes: 05-toda-house.md
- Stills from the site's own model: serve site/ on localhost:8765, then `python3 toda_shoot.py` (into /tmp/claude-0/jt5/frames); `python3 toda_compose.py` (same picture-window layout as #4; numbers keep their units on one line). Fonts: Noto Sans 400/600/700 and Tiro Devanagari Sanskrit from @fontsource via `npm pack`, latin + latin-ext merged to TTF in /tmp/claude-0/fonts. Score: score/varnamala_score.py 58.5 s; acompressor, volume 19 dB, alimiter limit 0.56 level=disabled; two-pass x264 at 430 kbit/s + 64 kbit/s mono AAC (3.75 MB).

## Episode 6: Bhaja Cave 12 chaitya (made 12 Dec 2026, archaeology)
- Script, caption, LinkedIn text, sources, three-check notes: 06-bhaja.md
- Stills from the site's own model: `python3 bhaja_shoot.py` (into /tmp/claude-0/jt6/frames; the Stupa view is blocked by a pillar in portrait, so the stupa segment uses the Nave view); `python3 bhaja_compose.py`; score 51.8 s as #5; two-pass x264 at 450 kbit/s + 64 kbit/s mono AAC (3.46 MB).

## Episode 7: Nahr-i-Bihisht, Red Fort (made 19 Dec 2026, heritage)
- Script, caption, LinkedIn text, sources, three-check notes: 07-nahr-i-bihisht.md
- No site model exists for this subject, so the scene is a standalone three.js r158 page: `python3 nahr_shoot.py` copies nahr_scene.html and the vendored three.min.js to /tmp/claude-0/jt7 and writes the stills; `python3 nahr_compose.py` (same picture-window layout as #4–#6); score score/varnamala_score.py at 56.75 s; acompressor, volume 19 dB, alimiter limit 0.56 level=disabled; two-pass x264 at 430 kbit/s + 64 kbit/s mono AAC (3.64 MB).

## Episode 8: Ajanta, layer by layer (made 26 Dec 2026, arts)
- Script, caption, LinkedIn text, sources, three-check notes: 08-ajanta-layers.md
- No site model for this subject: standalone three.js r158 scene ajanta_scene.html; `python3 ajanta_shoot.py` (into /tmp/claude-0/jt8/frames); `python3 ajanta_compose.py` (picture-window layout as #4–#7). Score: score/varnamala_score.py at 59.5 s; acompressor, volume 22 dB, alimiter limit 0.40 level=disabled attack 1 release 20 (keeps the true peak below -1 dBTP after AAC); two-pass x264 at 400 kbit/s + 64 kbit/s mono AAC (3.61 MB). Fonts: brotli is needed to convert the @fontsource woff2 files.

## Episode 9: the potter's wheel, as recorded in 1895 (made 2 Jan 2027, anthropology)
- Script, caption, LinkedIn text, sources, three-check notes: 09-potters-wheel.md
- No site model: standalone three.js r158 scene chak_scene.html, with the camera fitted to each subject's bounding sphere inside the reel's central window; `python3 chak_shoot.py` (into /tmp/claude-0/jt9/frames); `python3 chak_compose.py` (picture-window layout as #4–#8). Score: score/varnamala_score.py at 59.9 s; acompressor, volume 23 dB, alimiter limit 0.40 level=disabled attack 1 release 20; two-pass x264 at 400 kbit/s + 64 kbit/s mono AAC (3.66 MB). Fonts as #8 (pip install fonttools brotli).
