"""Jaisa Tha #5: stills from the site's own Toda 3D model (site/3d-toda-dwelling.html).
Serve site/ on localhost:8765 first. Writes portrait stills to /tmp/claude-0/jt5/frames."""
from playwright.sync_api import sync_playwright
# (name, view button, extra toggles, zoom-in clicks)
VIEWS = [('hero', 'Entrance front', [], 0), ('door', 'Entrance front', [], 3), ('side', 'Side', [], 0),
         ('inside', 'Inside (cut open)', [], 0), ('insidez', 'Inside (cut open)', [], 2), ('above', 'From above', [], 0)]
CSS = """
.bj-root{position:fixed!important;left:0;top:0;width:1080px!important;height:1920px!important;z-index:99999;min-height:0!important}
.bj-root>*:not(canvas){display:none!important}
.assist,.wa-fab,.help-fab,.top-fab,[class*=consent]{display:none!important}
"""
CLICK = "(v)=>{const bs=[...document.querySelectorAll('.bj-root button')];bs.find(b=>b.textContent.trim()===v).click()}"
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/3d-toda-dwelling.html'); pg.wait_for_function('window.__todaReady === true', timeout=60000)
    pg.evaluate(CLICK, 'Labels')  # labels off: the reel carries its own checked text
    pg.add_style_tag(content=CSS); pg.evaluate("window.dispatchEvent(new Event('resize'))"); pg.wait_for_timeout(1500)
    for name, view, tog, zin in VIEWS:
        pg.evaluate(CLICK, view); pg.wait_for_timeout(2500)
        for t in tog: pg.evaluate(CLICK, t)
        for k in range(zin): pg.evaluate(CLICK, '+'); pg.wait_for_timeout(150)
        pg.wait_for_timeout(2500)
        pg.screenshot(path=f'/tmp/claude-0/jt5/frames/{name}.png', clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1920})
        for t in tog: pg.evaluate(CLICK, t)
    print(errs[:5]); b.close()
