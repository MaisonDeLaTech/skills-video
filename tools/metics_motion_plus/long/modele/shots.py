# Captures rapides : charge index.html, place la timeline et n'affiche que les scènes actives.
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
H = Path(__file__).resolve().parent
times = [float(x) for x in sys.argv[1:]] or json.loads((H / "times.json").read_text())
out = H / "snapshots"; out.mkdir(exist_ok=True)
for f in out.glob("*"): f.unlink()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1920, "height": 1080})
    err = []; pg.on("pageerror", lambda e: err.append(str(e)))
    pg.goto((H / "index.html").as_uri()); pg.wait_for_timeout(2500)
    shots = []
    for i, t in enumerate(times):
        pg.evaluate("""t=>{document.querySelectorAll('.scene').forEach(s=>{const a=+s.dataset.start,d=+s.dataset.duration;s.style.visibility=(t>=a&&t<a+d)?'visible':'hidden'});
          const M=window.__timelines['agent-3-niveaux'];M.seek(t,false);}""", t)
        pg.wait_for_timeout(40)
        f = out / f"f{i:03d}.jpg"; pg.screenshot(path=str(f), type="jpeg", quality=80); shots.append((t, f))
    b.close()
    for n in range(0, len(shots), 12):
        sheet = Image.new("RGB", (1920, 1080), (40, 40, 40))
        for j, (t, f) in enumerate(shots[n:n + 12]):
            im = Image.open(f).resize((480, 360 * 0 + 270)); ImageDraw.Draw(im).text((8, 8), f"{t:.1f}", fill=(220, 0, 0))
            sheet.paste(im, ((j % 4) * 480, (j // 4) * 360))
        sheet.save(out / f"planche{n // 12 + 1}.jpg", quality=85)
    print(len(shots), "captures ; erreurs JS :", err[:5])
