"""Take the still pictures the opening shows until its 3D scene is running: docs/img/scene.webp (wide) and scene-tall.webp (phones).

    python tools/make_poster.py            needs: pip install playwright pillow, and Chrome

Each is the scene's own first frame, from the fixed view (STILL, in the template) that the live scene also starts on, so the
live one takes its place without a jump at any window size. Run it after changing the scene or the
layout of the opening, then build the pages again (dashboard.html has the pictures inside it)."""
import functools, http.server, io, pathlib, threading
from PIL import Image
from playwright.sync_api import sync_playwright

DOCS = pathlib.Path(__file__).resolve().parents[1] / "docs"

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(DOCS)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=False, args=["--window-position=-3000,0"])
    # the wide one is far wider than any screen: the page fits it by height, and what it cuts off left and right is what
    # the scene's camera would not see either
    for name, vw, vh, scale, out_h, q in [("scene", 1944, 810, 1, 700, 50), ("scene-tall", 684, 860, 1.5, 1150, 50)]:
        pg = b.new_page(viewport={"width": vw, "height": vh}, device_scale_factor=scale)
        # no scrollbar: it would shift the scene's middle by half its width
        pg.add_init_script("document.addEventListener('DOMContentLoaded', () => { document.documentElement.style.scrollbarWidth = 'none'; })")
        pg.goto(f"http://127.0.0.1:{srv.server_port}/", wait_until="domcontentloaded")
        pg.wait_for_function("document.querySelector('#intro').matches('.i3-ready')", timeout=30000)
        pg.add_style_tag(content=".lead,.i3-top,.i3-ctl,#dlabels,#i3labels,.i3-cap,.i3-stages,#progress{visibility:hidden!important}.lead *{visibility:hidden!important}"
                                 ".intro3d .i3-stage::after,.i3-poster{display:none!important}#i3canvas{transition:none!important;opacity:1!important}")
        pg.evaluate("I3.paused = true; I3.t = I3.ct = I3.lt = I3.p = 0; new Promise(r => setTimeout(() => { I3.sc.start(); i3Draw(0, 0); r(); }, 500))")
        im = Image.open(io.BytesIO(pg.locator("#i3stage").screenshot())).convert("RGB")
        im = im.resize((round(im.width * out_h / im.height), out_h), Image.LANCZOS)
        f = DOCS / f"img/{name}.webp"
        im.save(f, quality=q, method=6)
        print(f"wrote docs/img/{name}.webp {im.size} {f.stat().st_size // 1024} KB")
        pg.close()
    b.close()
