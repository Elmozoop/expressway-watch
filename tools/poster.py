"""The still pictures of the opening scene (made by make_poster.py), put into a built page.

A tiny blurred copy of each is written into the page itself, so there is something to see before the first image has
arrived. The single-file page also gets the pictures themselves, and loses the lines that fetch files ahead of time."""
import base64, io, pathlib, re
from PIL import Image

IMG = pathlib.Path(__file__).resolve().parents[1] / "docs/img"
uri = lambda b: "data:image/webp;base64," + base64.b64encode(b).decode()

def tiny(name):
    im = Image.open(IMG / name).convert("RGB")
    out = io.BytesIO()
    im.resize((round(im.width * 22 / im.height), 22), Image.LANCZOS).save(out, "WEBP", quality=45, method=6)
    return uri(out.getvalue())

def finish(html, inline):
    for key, name in (("__TINY__", "scene.webp"), ("__TINYTALL__", "scene-tall.webp")):
        if html.count(key) != 1:
            raise SystemExit(f"{key} should be in the template once")
        html = html.replace(key, tiny(name))
    if inline:
        html, n = re.subn(r"  /\*HOSTED\*/.*?/\*END HOSTED\*/\n", "", html, flags=re.S)
        assert n == 1
        for name in ("scene.webp", "scene-tall.webp"):
            html = html.replace(f"url(img/{name})", f"url({uri((IMG / name).read_bytes())})")
    return html
