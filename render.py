"""Uso: python3 render.py <cartella_lavoro> [--guide]
La cartella deve contenere slides.html (che richiama mercoledi.css e assets/).
Produce slide-01.png… , anteprima.png e Carosello.zip"""
import sys, os, zipfile
from playwright.sync_api import sync_playwright
from PIL import Image

d = os.path.abspath(sys.argv[1])
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    pg.goto('file://' + os.path.join(d, 'slides.html'))
    pg.wait_for_timeout(800)
    slides = pg.locator('.s')
    files = []
    for i in range(slides.count()):
        f = os.path.join(d, f'slide-{i+1:02d}.png')
        slides.nth(i).screenshot(path=f)
        files.append(f)
    # controllo overflow: segnala elementi che escono dalla slide
    bad = pg.evaluate("""() => [...document.querySelectorAll('.s')].map((s,i)=>{
      const r=s.getBoundingClientRect(); const c=s.querySelector('.c'); if(!c) return null;
      return c.scrollHeight>c.clientHeight+2 ? i+1 : null}).filter(x=>x)""")
    b.close()
print('slide:', len(files), '| overflow su slide:', bad or 'nessuna')
W, H, g = 360, 450, 20
sheet = Image.new('RGB', (g + len(files) * (W + g), H + 2 * g), '#d9dde2')
for i, f in enumerate(files):
    sheet.paste(Image.open(f).resize((W, H)), (g + i * (W + g), g))
sheet.save(os.path.join(d, 'anteprima.png'))
with zipfile.ZipFile(os.path.join(d, 'Carosello.zip'), 'w') as z:
    for f in files:
        z.write(f, os.path.basename(f))
