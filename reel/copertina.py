#!/usr/bin/env python3
"""Copertina dei reel di Optometria Giovane (stile "Misuri male il PPA?", approvato da Andrea il 12/12/2026).

Uso:  python3 copertina.py copertina.json uscita.png

copertina.json (i file sono cercati nella stessa cartella del json):
{
 "sfondo": "broll-20.mp4", "sfondo_t": 2.0,          # clip (o immagine .jpg/.png/.webp) sfocata e scurita
 "pill": "MITO O REALTÀ?",
 "titolo": [["Troppo piccolo"], ["per le ", "LAC?"]],  # righe; in ogni riga il 2° pezzo (se c'è) va nel riquadro rosso
 "sottotitolo": "Chi rischia di più: un bambino di 9 anni o un ragazzo di 15?",
 "scheda": {"titolo": "Infiltrati corneali / anno di porto",
            "barre": [{"etichetta": "8–12 anni", "valore": 0.97, "mostra": "~1%", "tono": "green"},
                      {"etichetta": "13–17 anni", "valore": 3.35, "mostra": ">3%", "tono": "red"}]},
 "bottone": "Il verdetto in 60 s",
 "foto": "foto-3.webp", "specchia": false
}
Formato 1080x1920; tutto il contenuto sta nella zona centrale 1080x1350 (ritaglio della griglia del profilo).
"""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, H = 1080, 1920
SKY = (31, 162, 224); RED = (255, 90, 95); GRN = (47, 211, 138); WHITE = (255, 255, 255)
GREY = (170, 180, 192); CARD = (18, 20, 26, 235); SUB = (220, 236, 248)
TONI = {'red': RED, 'green': GRN, 'sky': SKY, 'grey': GREY}
GF = '/usr/share/fonts/truetype/google-fonts/'
def _f(*n):
    for x in n:
        if os.path.exists(GF + x): return GF + x
    return GF + n[-1]
FX = _f('Poppins-ExtraBold.ttf', 'Poppins-Bold.ttf')
FB = _f('Poppins-Bold.ttf')
FS = _f('Poppins-SemiBold.ttf', 'Poppins-Medium.ttf', 'Poppins-Bold.ttf')
F = lambda p, s: ImageFont.truetype(p, s)

cfg = json.load(open(sys.argv[1])); OUT = sys.argv[2]
BASE = os.path.dirname(os.path.abspath(sys.argv[1]))
P = lambda n: os.path.join(BASE, n)

# sfondo
src = P(cfg['sfondo'])
if src.lower().endswith(('.mp4', '.mov')):
    try:
        FF = 'ffmpeg'; subprocess.run([FF, '-version'], capture_output=True, check=True)
    except Exception:
        import imageio_ffmpeg; FF = imageio_ffmpeg.get_ffmpeg_exe()
    tmp = OUT + '.bg.jpg'
    subprocess.run([FF, '-loglevel', 'quiet', '-y', '-ss', str(cfg.get('sfondo_t', 1.5)), '-i', src, '-frames:v', '1',
                    '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', tmp], check=True)
    bg = Image.open(tmp).convert('RGB'); os.remove(tmp)
else:
    bg = ImageOps.fit(Image.open(src).convert('RGB'), (W, H))
bg = bg.filter(ImageFilter.GaussianBlur(28))
bg = Image.blend(bg, Image.new('RGB', (W, H), (16, 18, 24)), 0.72).convert('RGBA')
d = ImageDraw.Draw(bg)

X = 70
# logo
logo = Image.open(P('logo-white.png')).convert('RGBA')
lw = 340; logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
bg.alpha_composite(logo, (X, 300))
y = 300 + logo.height + 40

# pill
f = F(FX, 34); t = cfg['pill'].upper(); tw = f.getlength(t)
d.rounded_rectangle([X, y, X + tw + 52, y + 76], 14, fill=SKY); d.text((X + 26, y + 15), t, font=f, fill=WHITE)
y += 96

# titolo (si rimpicciolisce finché la riga più lunga sta in 940 px)
size = 150
def rw(r, f): return sum(f.getlength(p) for p in r) + (56 if len(r) > 1 else 0)
while size > 90 and max(rw(r, F(FX, size)) for r in cfg['titolo']) > W - 2 * X: size -= 4
f = F(FX, size); lh = int(size * 1.08)
for r in cfg['titolo']:
    x = X
    d.text((x, y), r[0], font=f, fill=WHITE); x += f.getlength(r[0])
    if len(r) > 1:
        x += 8; bw = f.getlength(r[1]) + 48
        d.rounded_rectangle([x, y + int(size * 0.14), x + bw, y + int(size * 1.12)], 26, fill=RED)
        d.text((x + 24, y), r[1], font=f, fill=WHITE)
    y += lh
y += 55

# sottotitolo
f = F(FS, 42); words = cfg.get('sottotitolo', '').split(); line = ''; lines = []
for w_ in words:
    if f.getlength((line + ' ' + w_).strip()) > 640 and line: lines.append(line); line = w_
    else: line = (line + ' ' + w_).strip()
if line: lines.append(line)
for l in lines: d.text((X, y), l, font=f, fill=SUB); y += 52
y += 40

# scheda
sc = cfg.get('scheda')
if sc:
    cx0, cx1 = 60, 680; cy0 = y; barre = sc.get('barre', [])
    ch = 110 + 120 * len(barre)
    card = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([cx0, cy0, cx1, cy0 + ch], 34, fill=CARD); bg.alpha_composite(card); d = ImageDraw.Draw(bg)
    d.text((cx0 + 36, cy0 + 30), sc.get('titolo', ''), font=F(FB, 31), fill=WHITE)
    mx = max(b['valore'] for b in barre) if barre else 1; by = cy0 + 100
    for b in barre:
        col = TONI.get(b.get('tono', 'sky'), SKY)
        d.text((cx0 + 36, by), b['etichetta'], font=F(FS, 32), fill=WHITE)
        fv = F(FX, 44); d.text((cx1 - 36 - fv.getlength(b['mostra']), by - 10), b['mostra'], font=fv, fill=col)
        d.rounded_rectangle([cx0 + 36, by + 52, cx1 - 36, by + 74], 11, fill=(60, 64, 74))
        d.rounded_rectangle([cx0 + 36, by + 52, cx0 + 36 + max(30, (cx1 - cx0 - 72) * b['valore'] / mx), by + 74], 11, fill=col)
        by += 120
    y = cy0 + ch + 70

# bottone
f = F(FX, 46); t = cfg.get('bottone', 'Guarda il reel')
bw = f.getlength(t) + 120
d.rounded_rectangle([X, y, X + bw, y + 104], 52, fill=WHITE)
d.text((X + 38, y + 20), t, font=f, fill=(11, 13, 18))
tx = X + 38 + f.getlength(t) + 18; d.polygon([(tx, y + 30), (tx, y + 74), (tx + 36, y + 52)], fill=(11, 13, 18))

# foto
ph = Image.open(P(cfg['foto'])).convert('RGBA')
if cfg.get('specchia'): ph = ImageOps.mirror(ph)
ph = ph.crop(ph.getbbox())
hh = 680; ph = ph.resize((int(ph.width * hh / ph.height), hh), Image.LANCZOS)
if ph.width > 420: ph = ph.crop((ph.width - 420, 0, ph.width, hh)) if cfg.get('specchia') else ph.crop((0, 0, 420, hh))
bg.alpha_composite(ph, (W - ph.width + 20, 1635 - hh))

bg.convert('RGB').save(OUT, quality=95)
print('OK', OUT)
