"""Jaisa Tha #6: stills from the site's own Bhaja 3D model (site/3d-bhaja-chaitya.html).
Serve site/ on localhost:8765 first. Writes portrait stills to /tmp/claude-0/jt6/frames."""
from playwright.sync_api import sync_playwright
VIEWS = [('exterior', 'Exterior', []), ('timber', 'Exterior', ['Timber front (hypothetical)']), ('nave', 'Nave', []),
         ('stupa', 'Stupa', []), ('section', 'Section', []), ('plan', 'Plan', [])]
CSS = """
.bj-root{position:fixed!important;left:0;top:0;width:1080px!important;height:1920px!important;z-index:99999;min-height:0!important}
.bj-root>*:not(canvas){display:none!important}
.assist,.wa-fab,.help-fab,.top-fab,[class*=consent]{display:none!important}
"""
CLICK = "(v)=>{const bs=[...document.querySelectorAll('.bj-root button')];const b=bs.find(b=>b.textContent.trim()===v); if(!b) throw new Error('no button '+v); b.click()}"
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/3d-bhaja-chaitya.html'); pg.wait_for_timeout(9000)
    pg.evaluate(CLICK, 'Labels')
    pg.add_style_tag(content=CSS); pg.evaluate("window.dispatchEvent(new Event('resize'))"); pg.wait_for_timeout(3000)
    for name, view, tog in VIEWS:
        pg.evaluate(CLICK, view); pg.wait_for_timeout(3000)
        for t in tog: pg.evaluate(CLICK, t)
        pg.wait_for_timeout(9000)
        pg.screenshot(path=f'/tmp/claude-0/jt6/frames/{name}.png', clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1920})
        for t in tog: pg.evaluate(CLICK, t)
    print(errs[:5]); b.close()
