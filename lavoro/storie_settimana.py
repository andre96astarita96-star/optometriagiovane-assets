#!/usr/bin/env python3
"""Crea le storie Instagram "I 5 annunci della settimana" (1080x1920 PNG).

Uso: python lavoro/storie_settimana.py [cartella_uscita]
Legge lavoro/settimana.json e i loghi/foto in reel/.
Crea: 00-copertina.png, 01..05-annuncio.png, 06-finale.png
Serve Playwright con Chromium (o Chrome in /usr/bin/google-chrome).
"""
import asyncio
import datetime as dt
import html
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
REEL = os.path.join(RADICE, "reel")
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(QUI, "storie"))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,'Helvetica Neue',Arial,sans-serif;color:#0B0D12}
.s{width:1080px;height:1920px;position:relative;overflow:hidden}
.dark{background:#0B0D12;color:#fff}.light{background:#F4F8FB}.blue{background:#1FA2E0;color:#fff}
.logo{position:absolute;top:150px;left:80px;height:62px}
.pill{display:inline-block;font-weight:800;font-size:34px;letter-spacing:.08em;border-radius:999px;padding:14px 30px}
.az{background:#1FA2E0;color:#fff}.dk{background:#0B0D12;color:#fff}.wh{background:#fff;color:#1FA2E0}
h1{font-weight:900;letter-spacing:-.02em;line-height:1.03}
.hl{color:#1FA2E0}
.num{position:absolute;top:140px;right:80px;font-weight:900;font-size:64px;color:#1FA2E0}
.card{position:absolute;left:70px;right:70px;background:#fff;border-radius:40px;box-shadow:0 20px 60px rgba(11,13,18,.14);overflow:hidden;color:#0B0D12}
.tag{display:inline-block;border-radius:999px;padding:12px 26px;font-weight:700;font-size:32px;margin:0 12px 16px 0}
.g{background:#E6F5E9;color:#1D6B2C}.n{background:#EEF1F3;color:#5B6670}
.corso{background:#E3F4FC;padding:36px 50px;font-size:36px;line-height:1.3}
.corso b{color:#1FA2E0}
.sticker{position:absolute;left:0;right:0;text-align:center;font-size:40px;font-weight:700}
"""


def esc(s):
    return html.escape(str(s or ""))


def corto(s, n):
    s = " ".join(str(s or "").split())
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def descr(s):
    s = corto(s, 210).lstrip(" .,;:-")
    return ("…" + s) if s[:1].islower() else s


def quando(g):
    if g is None or g >= 99:
        return ""
    return "oggi" if g <= 0 else "ieri" if g == 1 else f"{g} giorni fa"


def pagina(annunci, data_txt):
    logo_w = "file://" + os.path.join(REEL, "logo-white.png")
    logo_b = "file://" + os.path.join(REEL, "logo-black.png")
    foto = "file://" + os.path.join(REEL, "foto-1.webp")
    foto2 = "file://" + os.path.join(REEL, "foto-3.webp")
    s = [f"<!doctype html><html lang='it'><head><meta charset='utf-8'><style>{CSS}</style></head><body>"]
    # Copertina
    s.append(f"""<section class='s dark' id='p0'><img class='logo' src='{logo_w}'>
<div style='position:absolute;top:380px;left:80px;right:80px'><span class='pill az'>TROVA LAVORO · {esc(data_txt)}</span>
<h1 style='font-size:132px;margin-top:50px'>I 5 annunci <span class='hl'>della settimana</span></h1>
<p style='font-size:50px;line-height:1.3;margin-top:46px;color:#C9D3DD;max-width:780px'>Per ottici, optometristi e contattologi. Scelti per stipendio e condizioni.</p></div>
<img src='{foto}' style='position:absolute;right:-30px;bottom:0;height:880px'>
<div style='position:absolute;left:80px;bottom:330px;font-size:40px;font-weight:800;color:#1FA2E0'>Scorri →</div></section>""")
    # Annunci
    for i, a in enumerate(annunci, 1):
        chiaro = i % 2 == 1
        tags = "".join(
            f"<span class='tag {'g' if t.startswith('€') else 'n'}'>{esc(t)}</span>" for t in a.get("etichette", [])
        )
        meta = " · ".join(x for x in [corto(a.get("azienda"), 40), corto(a.get("citta"), 40), quando(a.get("giorni_fa"))] if x)
        fonte = "Pubblicato su Optometria Giovane" if a.get("fonte") == "centro ottico" else ""
        s.append(f"""<section class='s {'light' if chiaro else 'dark'}' id='p{i}'>
<img class='logo' src='{logo_b if chiaro else logo_w}'><div class='num'>{i}/5</div>
<div style='position:absolute;top:330px;left:80px;right:80px'><span class='pill {'dk' if chiaro else 'az'}'>ANNUNCIO DELLA SETTIMANA</span></div>
<div class='card' style='top:520px'>
<div style='padding:56px 50px 40px'>
<div style='font-size:62px;font-weight:900;line-height:1.12;letter-spacing:-.01em'>{esc(corto(a.get('titolo'), 90))}</div>
<div style='font-size:36px;color:#5B6670;margin:22px 0 32px'>{esc(meta)}</div>
{tags}
<div style='font-size:32px;line-height:1.45;color:#3D4551;margin-top:18px'>{esc(descr(a.get('descrizione')))}</div>
{f"<div style='font-size:28px;font-weight:800;color:#1FA2E0;margin-top:22px'>{fonte}</div>" if fonte else ''}
</div>
<div class='corso'>Corso consigliato: <b>{esc(a.get('corso'))}</b></div></div>
<div class='sticker' style='top:1560px;color:{'#5B6670' if chiaro else '#C9D3DD'}'>Candidati da optometriagiovane.it/lavoro ↓</div>
</section>""")
    # Finale
    s.append(f"""<section class='s blue' id='p6'><img class='logo' src='{logo_w}'>
<div style='position:absolute;top:360px;left:80px;right:80px'><span class='pill wh'>OGNI SETTIMANA NUOVE OFFERTE</span>
<h1 style='font-size:118px;margin-top:44px'>Centinaia di annunci, <span style='background:#0B0D12;padding:0 18px;border-radius:18px'>filtrati</span> per te</h1>
<p style='font-size:48px;line-height:1.3;margin-top:44px;max-width:820px'>Città, distanza, contratto, part-time, no domeniche, buoni pasto.</p>
<div style='margin-top:50px;display:inline-block;background:#0B0D12;color:#fff;font-weight:800;font-size:46px;border-radius:24px;padding:28px 40px'>optometriagiovane.it/lavoro</div></div>
<div class='sticker' style='top:1300px'>Tocca il link qui sotto ↓</div>
<img src='{foto2}' style='position:absolute;right:-40px;bottom:0;height:520px'>
</section>""")
    s.append("</body></html>")
    return "".join(s)


async def render(html_path, n):
    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        kw = {}
        if os.path.exists("/usr/bin/google-chrome"):
            kw["executable_path"] = "/usr/bin/google-chrome"
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + html_path)
        await pg.wait_for_timeout(800)
        nomi = ["00-copertina"] + [f"{i:02d}-annuncio" for i in range(1, n + 1)] + ["06-finale"]
        ids = ["p0"] + [f"p{i}" for i in range(1, n + 1)] + ["p6"]
        for nome, i in zip(nomi, ids):
            await pg.locator("#" + i).screenshot(path=os.path.join(OUT, nome + ".png"))
        await b.close()
        return nomi


def main():
    with open(os.path.join(QUI, "settimana.json"), encoding="utf-8") as f:
        d = json.load(f)
    annunci = d.get("annunci", [])[:5]
    if not annunci:
        sys.exit("settimana.json non contiene annunci")
    os.makedirs(OUT, exist_ok=True)
    gen = dt.datetime.fromisoformat(d["generato"])
    mesi = ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"]
    data_txt = f"{gen.day} {mesi[gen.month - 1].upper()}"
    hp = os.path.join(OUT, "storie.html")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(pagina(annunci, data_txt))
    nomi = asyncio.run(render(hp, len(annunci)))
    print("\n".join(os.path.join(OUT, n + ".png") for n in nomi))


if __name__ == "__main__":
    main()
