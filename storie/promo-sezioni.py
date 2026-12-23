#!/usr/bin/env python3
"""Storie Instagram 1080x1920 per promuovere Blog, Virtual Lab, Corsi e Trova lavoro.
Uso: python storie/promo-sezioni.py [cartella_uscita]
Lascia libera la fascia y 1420-1580 per lo sticker link."""
import asyncio, os, sys

QUI = os.path.dirname(os.path.abspath(__file__))
RAD = os.path.dirname(QUI)
REEL = os.path.join(RAD, "reel")
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(QUI, "promo-sezioni"))
F = lambda n: "file://" + os.path.join(REEL, n)

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,'Helvetica Neue',Arial,sans-serif;color:#0B0D12}
.s{width:1080px;height:1920px;position:relative;overflow:hidden}
.dark{background:#0B0D12;color:#fff}.light{background:#F4F8FB}.blue{background:#1FA2E0;color:#fff}
.logo{position:absolute;top:150px;left:80px;height:58px}
.n{position:absolute;top:150px;right:80px;font-weight:800;font-size:34px;opacity:.6}
.box{position:absolute;left:80px;right:80px;top:330px}
.pill{display:inline-block;font-weight:800;font-size:32px;letter-spacing:.08em;border-radius:999px;padding:14px 30px}
.az{background:#1FA2E0;color:#fff}.dk{background:#0B0D12;color:#fff}.wh{background:#fff;color:#1FA2E0}
h1{font-weight:900;letter-spacing:-.025em;line-height:1.04}
.hl{color:#1FA2E0}.blue .hl{color:#0B0D12}
.big{font-weight:900;letter-spacing:-.04em;line-height:.95}
p.t{font-size:46px;line-height:1.32;margin-top:40px}
.dark p.t{color:#C9D3DD}.light p.t{color:#3A4550}.blue p.t{color:#EAF6FD}
.cta{position:absolute;left:0;right:0;top:1290px;text-align:center;font-weight:800;font-size:42px}
.cta span{display:block;font-size:64px;line-height:1;margin-top:14px}
.list{margin-top:36px;display:grid;gap:18px}
.list div{background:#fff;border-radius:26px;padding:26px 32px;font-size:40px;font-weight:700;box-shadow:0 10px 30px rgba(11,13,18,.08);color:#0B0D12}
.list b{color:#1FA2E0}
.opt{display:flex;gap:24px;margin-top:50px}
.opt div{flex:1;border-radius:30px;padding:34px 20px;text-align:center;font-size:46px;font-weight:800;background:#fff;color:#0B0D12;border:4px solid #1FA2E0}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:50px}
.grid div{background:#161A21;border:2px solid #263040;border-radius:24px;padding:24px 26px;font-size:34px;font-weight:700;color:#fff}
.grid div small{display:block;font-size:26px;color:#1FA2E0;font-weight:800;margin-bottom:6px;letter-spacing:.06em}
.amsler{width:340px;height:340px;background-color:#000;background-image:linear-gradient(#fff 2px,transparent 2px),linear-gradient(90deg,#fff 2px,transparent 2px);background-size:17px 17px;border:3px solid #fff;position:relative;margin-top:44px;box-shadow:0 30px 60px rgba(0,0,0,.25)}
.amsler:after{content:"";position:absolute;left:50%;top:50%;width:22px;height:22px;margin:-11px;border-radius:50%;background:#fff}
.badge{display:inline-block;margin-top:28px;background:#FFF3D6;color:#7A5200;border-radius:18px;padding:18px 28px;font-size:36px;font-weight:800}
"""

def cta(txt, dark=True):
    return f"<div class='cta'>{txt}<span>↓</span></div>"

def S(sid, cls, n, inner, logo="w"):
    lg = F("logo-white.png") if logo == "w" else F("logo-black.png")
    return f"<section class='s {cls}' id='{sid}'><img class='logo' src='{lg}'><div class='n'>{n}</div>{inner}</section>"

foto1, foto3, foto2 = F("foto-1.webp"), F("foto-3.webp"), F("foto-2.webp")

ST = []
# ---------- BLOG ----------
ST.append(S("blog-1", "dark", "1/4", f"""<div class='box'><span class='pill az'>DAL BLOG</span>
<h1 style='font-size:120px;margin-top:50px'>3 errori che costano <span class='hl'>diottrie</span> (e clienti)</h1>
<p class='t' style='max-width:640px'>Tre guide nuove, pratiche, per il centro ottico. Scorri e scegli la tua.</p></div>
<img src='{foto1}' style='position:absolute;right:-40px;bottom:0;height:860px'>
<div style='position:absolute;left:80px;bottom:340px;font-size:42px;font-weight:800;color:#1FA2E0'>Scorri →</div>"""))
ST.append(S("blog-2", "light", "2/4", f"""<div class='box'><span class='pill dk'>SCHIASCOPIA</span>
<div class='big hl' style='font-size:300px;margin-top:40px'>10 cm</div>
<h1 style='font-size:78px;margin-top:10px'>più vicino al cliente e hai già sbagliato di 0,25 D</h1>
<p class='t'>La distanza di lavoro fa parte della formula. La procedura completa, statica e dinamica.</p></div>
{cta('Leggi la guida')}""", logo="b"))
ST.append(S("blog-3", "blue", "3/4", f"""<div class='box'><span class='pill wh'>GRIGLIA DI AMSLER</span>
<div class='big' style='font-size:300px;margin-top:40px'>1 su 3</div>
<h1 style='font-size:78px;margin-top:10px'>casi di DMLE neovascolare sfuggono al test</h1>
<p class='t'>Come farlo bene, come leggerlo e quando inviare subito all'oculista.</p></div>
{cta('Leggi la guida')}"""))
ST.append(S("blog-4", "dark", "4/4", f"""<div class='box'><span class='pill az'>DISTANZA INTERPUPILLARE</span>
<div class='big hl' style='font-size:300px;margin-top:40px'>2 mm</div>
<h1 style='font-size:78px;margin-top:10px'>di errore su una −6,00 D fanno 1,2 Δ di prisma</h1>
<p class='t'>Regolo o pupillometro, da lontano e da vicino: come misurarla senza errori.</p></div>
{cta('Leggi la guida')}"""))

# ---------- VIRTUAL LAB ----------
ST.append(S("lab-1", "dark", "1/4", f"""<div class='box'><span class='pill az'>VIRTUAL LAB · GRATIS</span>
<h1 style='font-size:108px;margin-top:50px'>Il laboratorio di ottica <span class='hl'>in tasca</span></h1>
<p class='t'>Calcolatori e simulatori per ottici optometristi. Dal telefono, in 30 secondi.</p>
<div class='grid'><div><small>SIMULATORE</small>Retinoscopia</div><div><small>SIMULATORE</small>Forottero digitale</div>
<div><small>CALCOLATORE</small>Occhiale ↔ LAC</div><div><small>NUOVO</small>Griglia di Amsler</div></div></div>
<div style='position:absolute;left:80px;bottom:340px;font-size:42px;font-weight:800;color:#1FA2E0'>Scorri →</div>"""))
ST.append(S("lab-2", "light", "2/4", f"""<div class='box'><span class='pill dk'>QUIZ LAMPO</span>
<h1 style='font-size:84px;margin-top:50px'>In schiascopia il riflesso si muove <span class='hl'>nello stesso verso</span> della striscia.</h1>
<p class='t' style='font-weight:800;color:#0B0D12'>Che lente aggiungi?</p>
<div class='opt'><div>Positiva</div><div>Negativa</div></div></div>
{cta('Verifica sul paziente virtuale')}""", logo="b"))
ST.append(S("lab-3", "blue", "3/4", f"""<div class='box'><span class='pill wh'>NUOVO</span>
<h1 style='font-size:88px;margin-top:40px'>La griglia di Amsler, sul telefono</h1>
<div class='amsler'></div>
<p class='t' style='margin-top:36px'>Con le 5 domande da fare al cliente e la versione da stampare in PDF.</p></div>
{cta('Provala ora')}"""))
ST.append(S("lab-4", "dark", "4/4", f"""<div class='box'><span class='pill az'>CALCOLATORE</span>
<h1 style='font-size:104px;margin-top:50px'>−8,00 in occhiale. <span class='hl'>Quanto in lente a contatto?</span></h1>
<p class='t'>Distanza al vertice su entrambi i meridiani, OD e OS, e la lente commerciale consigliata. Senza fare i conti a mano.</p></div>
{cta('Calcola in 2 secondi')}"""))

# ---------- CORSI ----------
ST.append(S("corsi-1", "dark", "1/3", f"""<div class='box'><span class='pill az'>DOMANDA PER TE</span>
<h1 style='font-size:104px;margin-top:50px'>Qual è il test dell'esame visivo che ti mette <span class='hl'>più in difficoltà?</span></h1>
<p class='t'>Rispondi qui sotto: leggo tutte le risposte.</p></div>
<img src='{foto3}' style='position:absolute;right:-60px;bottom:0;height:640px;opacity:.95'>"""))
ST.append(S("corsi-2", "light", "2/3", f"""<div class='box'><span class='pill dk'>MASTERCLASS</span>
<h1 style='font-size:84px;margin-top:40px'>Esame visivo completo: <span class='hl'>dall'anamnesi alla prescrizione</span></h1>
<div class='list'><div><b>11 moduli</b> · oltre 8 ore di video</div><div><b>Protocolli</b> e casi clinici commentati</div><div><b>Accesso a vita</b>, da PC e telefono</div></div>
<div class='badge'>Prezzo di lancio fino al 31 gennaio</div></div>
{cta('Scopri il programma')}""", logo="b"))
ST.append(S("corsi-3", "blue", "3/3", f"""<div class='box'><span class='pill wh'>LENTI PROGRESSIVE</span>
<h1 style='font-size:104px;margin-top:46px'>Le progressive tornano indietro?</h1>
<p class='t' style='font-size:58px;font-weight:800;color:#0B0D12'>Spesso il problema non è la lente. È la misura.</p>
<p class='t'>Misure, centratura e scelta della geometria per ridurre i casi di non adattamento.</p></div>
{cta('Scopri la Masterclass')}"""))

# ---------- TROVA LAVORO ----------
ST.append(S("lavoro-1", "dark", "1/3", f"""<div class='box'><span class='pill az'>TROVA LAVORO</span>
<h1 style='font-size:108px;margin-top:50px'>Quanto si guadagna oggi come <span class='hl'>ottico optometrista?</span></h1>
<p class='t'>Guarda gli annunci veri: quando l'azienda lo indica, lo stipendio è in chiaro.</p></div>
<img src='{foto1}' style='position:absolute;right:-40px;bottom:0;height:600px;transform:scaleX(-1)'>
{cta('Guarda gli annunci')}"""))
ST.append(S("lavoro-2", "light", "2/3", f"""<div class='box'><span class='pill dk'>COME FUNZIONA</span>
<h1 style='font-size:96px;margin-top:46px'>Il lavoro giusto, <span class='hl'>senza scorrere 10 siti</span></h1>
<div class='list'><div><b>Annunci</b> per ottici, optometristi e contattologi</div><div><b>Filtri</b> per zona, stipendio, orario e benefit</div><div><b>Il corso consigliato</b> per ogni offerta</div></div></div>
{cta('Cerca il tuo prossimo lavoro')}""", logo="b"))
ST.append(S("lavoro-3", "blue", "3/3", f"""<div class='box'><span class='pill wh'>PER I CENTRI OTTICI</span>
<h1 style='font-size:108px;margin-top:46px'>Cerchi un ottico o un optometrista?</h1>
<p class='t' style='font-size:62px;font-weight:800;color:#0B0D12'>Pubblica il tuo annuncio gratis.</p>
<p class='t'>Lo vedono ogni settimana colleghi e studenti che seguono Optometria Giovane.</p></div>
{cta('Pubblica l’annuncio')}"""))

HTML = f"<!doctype html><html lang='it'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(ST)}</body></html>"

async def main():
    from playwright.async_api import async_playwright
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        tmp = os.path.join(QUI, "_promo.html"); open(tmp, "w").write(HTML)
        await pg.goto("file://" + tmp, wait_until="networkidle"); os.remove(tmp)
        for sid in [s.split("id='")[1].split("'")[0] for s in ST]:
            await pg.locator("#" + sid).screenshot(path=os.path.join(OUT, sid + ".png"))
        await b.close()

asyncio.run(main())
