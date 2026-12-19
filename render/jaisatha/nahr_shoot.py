"""Jaisa Tha #7: stills of nahr_scene.html (three.js r158, headless Chromium) into /tmp/claude-0/jt7/frames."""
import json, os, shutil, sys
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(D))
WD = "/tmp/claude-0/jt7"; os.makedirs(WD + "/frames", exist_ok=True)
shutil.copy(D + "/nahr_scene.html", WD + "/scene.html")
shutil.copy(REPO + "/site/assets/js/vendor/three-r158/three.min.js", WD + "/three.min.js")
scenes = sys.argv[1:] or ["hero", "row", "canal", "diwan", "screen", "rang", "garden", "plan"]
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    errs = []; pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e: errs.append(str(e)))
    for s in scenes:
        pg.goto(f"file://{WD}/scene.html?s={s}"); pg.wait_for_function("window.DONE===true", timeout=90000)
        pg.locator("canvas").screenshot(path=f"{WD}/frames/{s}.png")
        print(s, "pillars", pg.evaluate("window.PILLARS"))
    print("errors", errs); b.close()
