#!/usr/bin/env python3
"""Genera il contenuto HTML delle pagine Corsi online, Formazione in presenza, Webinar e Blog
(widget HTML di Elementor, stesso stile della Home). Uso: python3 pagine.py [--locale]"""
import json, os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
LOCAL = "--locale" in sys.argv
U = "https://www.optometriagiovane.it/wp-content/uploads/2026/11/og-home-"
S = "https://www.optometriagiovane.it"
P = S + "/prodotto/"
IMG_LOCAL = "/home/claude/optometriagiovane-assets/sito/home/img/"
def img(n): return ("file://" + IMG_LOCAL + n) if LOCAL else (U + n)

CHK = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'

ILL = {
'prog': '<rect x="10" y="22" width="42" height="36" rx="14"/><rect x="68" y="22" width="42" height="36" rx="14"/><path d="M52 34c5-4 11-4 16 0"/><path d="M18 34h26M22 42h18M27 50h8M76 34h26M80 42h18M85 50h8" stroke-width="2" opacity=".6"/>',
'bino': '<path d="M6 32c6-10 14-14 22-14s16 4 22 14c-6 10-14 14-22 14S12 42 6 32z"/><circle cx="31" cy="32" r="6"/><path d="M70 32c6-10 14-14 22-14s16 4 22 14c-6 10-14 14-22 14s-16-4-22-14z"/><circle cx="89" cy="32" r="6"/><path d="M31 52l29 18 29-18" stroke-dasharray="4 5"/><circle cx="60" cy="70" r="3" fill="currentColor"/>',
'lac': '<path d="M22 56c4-26 20-40 38-40s34 14 38 40"/><ellipse cx="60" cy="56" rx="38" ry="8"/><path d="M40 32c4-6 9-9 14-10" opacity=".6"/><path d="M100 14v8M96 18h8M16 20v6M13 23h6" stroke-width="2"/>',
'scler': '<path d="M14 60c6-30 24-46 46-46s40 16 46 46"/><ellipse cx="60" cy="60" rx="46" ry="9"/><path d="M36 34c5-8 12-12 20-13" opacity=".6"/>',
'vt': '<path d="M6 40c7-12 16-17 26-17s19 5 26 17c-7 12-16 17-26 17S13 52 6 40z"/><circle cx="32" cy="40" r="7"/><circle cx="94" cy="40" r="20"/><circle cx="94" cy="40" r="11"/><circle cx="94" cy="40" r="3" fill="currentColor"/><path d="M62 40h8M66 36l4 4-4 4"/>',
'astig': '<path d="M60 70V14M60 70 32 21.5M60 70 88 21.5M60 70 11.5 42M60 70 108.5 42M60 70H4M60 70h56"/><path d="M60 70 74 45.8M60 70 46 45.8" stroke-width="5"/>',
'orto': '<path d="M40 12a22 22 0 1 0 22 30 18 18 0 0 1-22-30z"/><path d="M62 64c3-18 13-26 24-26s21 8 24 26"/><ellipse cx="86" cy="64" rx="24" ry="5"/><path d="M84 14v6M81 17h6M104 26v5M101.5 28.5h5" stroke-width="2"/>',
'lampada': '<rect x="6" y="30" width="22" height="20" rx="4"/><path d="M28 36 70 38M28 44l42-2"/><path d="M64 40c7-12 15-17 24-17s17 5 24 17c-7 12-15 17-24 17s-17-5-24-17z"/><circle cx="88" cy="40" r="8"/><path d="M85 30v20" stroke-width="3.4"/>',
'esame': '<rect x="30" y="6" width="60" height="68" rx="6"/><path d="M68 16H52v16h16M52 24h12" stroke-width="3.6"/><path d="M42 42v10h8M42 47h6M42 42h8M72 42v10h-8M72 47h-6M72 42h-8" stroke-width="2.4"/><path d="M40 62h4M50 62h4M60 62h4M70 62h4" stroke-width="2"/>',
'domin': '<path d="M4 40c8-13 18-19 28-19s20 6 28 19c-8 13-18 19-28 19S12 53 4 40z"/><circle cx="32" cy="40" r="9" fill="currentColor"/><path d="M66 40c6-9 13-13 22-13s16 4 22 13c-6 9-13 13-22 13s-16-4-22-13z" opacity=".45"/><circle cx="88" cy="40" r="6" opacity=".45"/>',
'ped': '<circle cx="60" cy="40" r="26"/><circle cx="50" cy="36" r="7"/><circle cx="70" cy="36" r="7"/><path d="M57 36h6"/><path d="M50 52c6 5 14 5 20 0"/><path d="M48 16c5 5 14 6 22 0"/>',
'topo': '<ellipse cx="60" cy="40" rx="42" ry="31"/><ellipse cx="60" cy="40" rx="31" ry="23"/><ellipse cx="60" cy="40" rx="20" ry="15"/><ellipse cx="60" cy="40" rx="9" ry="7" fill="currentColor"/>',
'sales': '<path d="M14 16h70a8 8 0 0 1 8 8v24a8 8 0 0 1-8 8H44L28 68V56H14a8 8 0 0 1-8-8V24a8 8 0 0 1 8-8z"/><path d="M58 28a9 9 0 1 0 0 16M40 34h14M40 39h14"/><path d="M100 28l14-8M102 40h14M100 52l14 8" opacity=".6"/>',
'lavoro': '<rect x="20" y="26" width="80" height="44" rx="8"/><path d="M46 26v-8a6 6 0 0 1 6-6h16a6 6 0 0 1 6 6v8"/><path d="M20 44h80"/><rect x="54" y="40" width="12" height="9" rx="2"/>',
'secco': '<path d="M60 10c12 18 22 30 22 44a22 22 0 0 1-44 0c0-14 10-26 22-44z"/><path d="M50 56c2 6 6 9 12 10" opacity=".6"/>',
'news': '<rect x="14" y="12" width="92" height="58" rx="8"/><path d="M28 28h40M28 40h64M28 52h52" stroke-width="2.4"/><rect x="76" y="22" width="18" height="12" rx="2"/>',
}
LIV = {'Base': ('linear-gradient(135deg,#F4FBFF,#C4E9FA)', '#0C7FB8'),
       'Masterclass': ('linear-gradient(135deg,#45BBEF,#0C7FB8)', '#FFFFFF'),
       'Avanzato': ('linear-gradient(135deg,#22364A,#0B0D12)', '#7FD0F5')}
def svg(k, ink, w=150, h=100, label=''):
    a = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (f'<svg {a} width="{w}" height="{h}" viewBox="0 0 120 80" fill="none" stroke="{ink}" stroke-width="2.6" '
            f'stroke-linecap="round" stroke-linejoin="round" style="color:{ink}">{ILL[k]}</svg>')

FOTO = {'Andrea Astarita': 'astarita', 'Nicola Rizzieri': 'rizzieri', 'Stefano Gianesin': 'gianesin', 'Charles Di Benedetto': 'dibenedetto',
        'Marco Di Somma': 'disomma', 'Pietro Viglietti': 'viglietti', 'Alessandro Piovanelli': 'piovanelli', 'Giulia Quarta': 'quarta',
        'Maria Giulia Muzzi': 'muzzi', 'Marta Mosci': 'mosci', 'Marko Jablanovic': 'jablanovic'}
def foto(doc): return img('docente-' + FOTO[doc.split(' e ')[0]] + '.jpg')

def rata(p):
    r = int(p * 100 / 3 + 0.9999) / 100
    s = f'{r:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return s[:-3] if s.endswith(',00') else s
def euro(p): return f'{p:,}'.replace(',', '.')

def sec(h): return '<div class="og">' + h + '</div>'
def kick(t): return f'<span class="og-kicker">{t}</span>'

# ------------------------------------------------------------------ CORSI ONLINE
BM = 'Bambini e controllo progressione miopica'
CORSI = [
 ('Esame visivo completo', 'esame', 'Esame visivo', 'Base', 'Andrea Astarita', None, None, []),
 ('La prescrizione dell’astigmatismo', 'astig', 'Esame visivo', 'Base', 'Andrea Astarita', 159, 'la-prescrizione-dellastigmatismo-corso-masterclass-con-attestato-finale/', []),
 ('Dominanza oculare', 'domin', 'Esame visivo', 'Masterclass', 'Andrea Astarita', 84, 'dominanza-oculare-corso-masterclass-con-attestato-finale-di-andrea-astarita/', []),
 ('Anomalie della visione binoculare', 'bino', 'Binoculare', 'Avanzato', 'Stefano Gianesin', 249, 'avanzato-anomalie-della-visione-binoculare/', []),
 ('Visual Training Optometrico', 'vt', 'Binoculare', 'Avanzato', 'Nicola Rizzieri', 1497, 'visual-training-optometrico-corso-premium-con-attestato-finale-dott-nicola-rizzieri/', []),
 ('Optometria pediatrica', 'ped', BM, 'Avanzato', 'Stefano Gianesin', 249, 'avanzato-optometria-pediatrica/', []),
 ('Ortocheratologia', 'orto', BM, 'Avanzato', 'Charles Di Benedetto', 647, 'ortocheratologia-corso-premium-con-attestato-finale-dott-charles-di-benedetto/', ['Contattologia']),
 ('Lenti a contatto morbide', 'lac', 'Contattologia', 'Base', 'Giulia Quarta', 229, 'lenti-a-contatto-morbide-corso-base/', []),
 ('Lenti a contatto morbide multifocali', 'lac', 'Contattologia', 'Masterclass', 'Marco Di Somma e Andrea Astarita', 297, 'lenti-a-contatto-morbide-multifocali-corso-masterclass-con-attestato-finale-marco-di-somma-e-andrea-astarita/', []),
 ('Lenti a contatto RGP', 'lac', 'Contattologia', 'Base', 'Pietro Viglietti', 349, 'lenti-a-contatto-rgp-corso-base/', []),
 ('Lenti a contatto sclerali', 'scler', 'Contattologia', 'Base', 'Alessandro Piovanelli', 149, 'lenti-a-contatto-sclerali-corso-base/', []),
 ('Lenti progressive', 'prog', 'Lenti oftalmiche', 'Masterclass', 'Andrea Astarita', 234, 'lenti-progressive-corso-masterclass-con-attestato-finale-di-andrea-astarita/', []),
 ('Lampada a fessura', 'lampada', 'Strumenti', 'Base', 'Maria Giulia Muzzi', 59, 'lampada-a-fessura-corso-base/', []),
 ('Lampada a fessura', 'lampada', 'Strumenti', 'Masterclass', 'Marta Mosci', 89, 'masterclass-lampada-a-fessura/', []),
 ('Topografia corneale', 'topo', 'Strumenti', 'Base', 'Maria Giulia Muzzi', 69, 'topografia-corneale-corso-base/', []),
 ('Optometria & Lavoro', 'lavoro', 'Lavoro e vendita', 'Base', 'Andrea Astarita', 299, 'optometria-lavoro-con-attestato-finale-corso-base-consulenza-2-ore-inclusa-di-andrea-astarita/', []),
 ('Opto Sales Master', 'sales', 'Lavoro e vendita', 'Masterclass', 'Marko Jablanovic', 219, 'vendita-professionale-corso-masterclass/', []),
]
TEMI = ['Tutti', 'Esame visivo', 'Binoculare', BM, 'Contattologia', 'Lenti oftalmiche', 'Strumenti', 'Lavoro e vendita']
WEB = [
 ('L’addizione perfetta', 'Come prescrivere l’addizione da vicino nel presbite, gli errori più comuni e come evitarli.', 'laddizione-perfetta-webinar/'),
 ('Anamnesi perfetta', 'Le domande giuste per impostare bene l’esame visivo fin dal primo minuto.', 'anamnesi-perfetta-webinar/'),
 ('Test per le forie', 'Quali test usare per le forie, come eseguirli e come leggere i risultati.', 'test-per-forie-webinar/'),
]
FAQ_CORSI = [
 ('Come funzionano i corsi online?', 'Sono lezioni video registrate, divise in moduli, con materiale scaricabile. Le segui dal tuo account quando vuoi, da computer, tablet o telefono.'),
 ('Per quanto tempo ho accesso?', 'Per sempre: il corso resta nel tuo account e puoi rivederlo tutte le volte che vuoi.'),
 ('Posso pagare a rate?', 'Sì, in 3 rate senza interessi con Klarna o PayPal: scegli l’opzione al momento del pagamento. Puoi pagare anche con carta o bonifico.'),
 ('Ricevo un attestato?', 'Sì: alla fine dei corsi Base, Masterclass e Avanzato ricevi un attestato di frequenza. I corsi non sono accreditati ECM.'),
]
def faq(items, titolo):
    return (f'<section class="og-faq"><h2 class="og-h2">{titolo}</h2>' +
            ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</section>')
def trust(items):
    return ('<section class="og-trust" aria-label="Perché scegliere Optometria Giovane">' +
            ''.join(f'<div><span class="og-check">{CHK}</span><span><strong>{t}</strong><small>{s}</small></span></div>' for t, s in items) + '</section>')

def card_corso(c):
    nome, k, tema, liv, doc, prezzo, slug, altri = c
    bg, ink = LIV[liv]
    temi = '|'.join([tema] + altri)
    up = 'BAMBINI E MIOPIA' if tema == BM else tema.upper()
    if prezzo is None:
        fondo = '<span class="og-soon">In arrivo a dicembre</span>'
        tag, href = 'div', ''
    else:
        fondo = (f'<span class="og-pz"><b>{euro(prezzo)} €</b><small>o 3 rate da {rata(prezzo)} €</small></span>'
                 '<span class="og-more"><span>Scopri di più</span></span>')
        tag, href = 'a', f' href="{P}{slug}"'
    return (f'<{tag} class="og-cc"{href} data-temi="{temi}" data-q="{(nome + " " + doc + " " + temi).lower()}">'
            f'<div class="og-cc-img" style="background:{bg}">{svg(k, ink, label=nome)}'
            f'<span class="og-cc-tema">{up}</span><span class="og-lvl">{liv}</span>'
            f'<img class="og-cc-doc" src="{foto(doc)}" alt="{doc}" width="52" height="52" loading="lazy"></div>'
            f'<div class="og-cc-body"><strong>{nome}</strong><span class="og-info">con {doc}</span>{fondo}</div></{tag}>')

corsi_html = sec(f'''<div class="og-wrap"><section class="og-top">
<div class="og-dark og-top-main">{kick('Corsi online · Accesso a vita · Attestato finale')}
<h1>Tutti i corsi per diventare <span>l'optometrista che i clienti cercano</span></h1>
<p>Esame visivo, visione binoculare, contattologia e lenti oftalmiche: lezioni registrate da professionisti che lavorano sul campo, da seguire quando vuoi.</p>
<div class="og-btns"><a class="og-btn og-btn-blue" href="#catalogo">Vedi tutti i corsi</a><a class="og-btn og-btn-white" href="#webinar">Webinar da 39 €</a></div></div>
<div class="og-card og-guide">{kick('Non sai da dove partire?')}
<button type="button" data-og-pick="Lavoro e vendita"><strong>Sei appena diplomato o laureato?</strong><span>Parti da Optometria &amp; Lavoro →</span></button>
<button type="button" data-og-pick="Esame visivo"><strong>Vuoi fare esami visivi migliori?</strong><span>Esame visivo e binoculare →</span></button>
<button type="button" data-og-pick="Contattologia"><strong>Vuoi far crescere la contattologia?</strong><span>I corsi sulle lenti a contatto →</span></button></div>
</section>
{trust([('Accesso a vita', 'Rivedi le lezioni quando vuoi'), ('Attestato finale', 'Base, Masterclass e Avanzato'), ('3 rate senza interessi', 'Con Klarna o PayPal'), ('4,7 su 5', '67 recensioni dei corsisti')])}
<section id="catalogo" class="og-sec">
<div class="og-head"><div><h2 class="og-h2">Tutti i corsi</h2><span class="og-count" id="og-count">{len(CORSI)} corsi</span></div>
<label class="og-search">Cerca un corso<input type="search" id="og-cerca" placeholder="Es. lenti a contatto"></label></div>
<div class="og-filtri" role="group" aria-label="Filtra per tema">''' +
 ''.join(f'<button type="button" class="og-filtro" aria-pressed="{"true" if t == "Tutti" else "false"}" data-tema="{t}">{t}</button>' for t in TEMI) +
 '</div><div class="og-grid" id="og-grid">' + ''.join(card_corso(c) for c in CORSI) + '</div>'
 '<p class="og-vuoto" id="og-vuoto" hidden>Nessun corso trovato. Prova con un’altra parola o scrivici a <a href="mailto:optometria.giovane@gmail.com">optometria.giovane@gmail.com</a>: ti consigliamo noi il corso giusto.</p></section>'
 f'''<section id="webinar" class="og-sec"><div class="og-head"><div class="og-intro">{kick('Webinar registrati')}<h2 class="og-h2">Un argomento, un'ora e mezza, 39 €</h2><p>Per chiarire un tema preciso in una serata. Accesso a vita, come per i corsi.</p></div></div>
<div class="og-grid3">''' + ''.join(f'<a class="og-wcard" href="{P}{s}">{kick("Webinar · 39 €")}<strong>{n}</strong><span>{d}</span><b>Guardalo ora →</b></a>' for n, d, s in WEB) + '</div></section>'
 f'''<section class="og-sec og-card og-ask"><div>{kick('Non sai quale scegliere?')}<h2>Scrivici: ti consigliamo il corso giusto</h2><p>Raccontaci cosa fai oggi in negozio e cosa vorresti imparare. Ti rispondiamo con il corso più adatto al tuo livello.</p></div>
<a class="og-btn og-btn-dark" href="mailto:optometria.giovane@gmail.com">Scrivi a optometria.giovane@gmail.com</a></section>
<div class="og-sec">{faq(FAQ_CORSI, 'Domande sui corsi')}</div></div>
<script>(function(){{var tema='Tutti',q='';var cards=[].slice.call(document.querySelectorAll('#og-grid .og-cc'));
function run(){{var n=0;cards.forEach(function(c){{var ok=(tema==='Tutti'||c.getAttribute('data-temi').split('|').indexOf(tema)>-1)&&(!q||c.getAttribute('data-q').indexOf(q)>-1);c.hidden=!ok;if(ok)n++}});
document.getElementById('og-count').textContent=n===1?'1 corso':n+' corsi';document.getElementById('og-vuoto').hidden=n>0;
[].forEach.call(document.querySelectorAll('.og-filtro'),function(b){{b.setAttribute('aria-pressed',b.getAttribute('data-tema')===tema?'true':'false')}})}}
[].forEach.call(document.querySelectorAll('.og-filtro'),function(b){{b.addEventListener('click',function(){{tema=b.getAttribute('data-tema');run()}})}});
[].forEach.call(document.querySelectorAll('[data-og-pick]'),function(b){{b.addEventListener('click',function(){{tema=b.getAttribute('data-og-pick');q='';document.getElementById('og-cerca').value='';run();document.getElementById('catalogo').scrollIntoView({{behavior:'smooth'}})}})}});
document.getElementById('og-cerca').addEventListener('input',function(e){{q=e.target.value.trim().toLowerCase();run()}});}})();</script>''')

# ------------------------------------------------------------------ FORMAZIONE IN PRESENZA
FORMATI = [
 (True, '1 giornata in negozio', 'Formazione su misura sull’esame visivo', 'Una giornata intera nel tuo centro ottico: rivediamo insieme il vostro esame visivo e lo rendiamo completo, rapido e ripetibile.', ['Analisi del vostro protocollo attuale', 'Pratica sui vostri strumenti e su casi reali', 'Scheda d’esame e protocollo scritto da tenere']),
 (False, '3 incontri', 'Percorso per lo staff', 'Tre incontri a distanza di qualche settimana, per far crescere tutto il team su un tema scelto insieme.', ['Programma costruito sul vostro centro ottico', 'Compiti pratici tra un incontro e l’altro', 'Verifica finale dei progressi']),
 (False, 'Per chi è appena arrivato', 'Inserimento di un neoassunto', 'Affiancamento per il nuovo ottico od optometrista: in poche settimane lavora con il vostro metodo.', ['Esame visivo secondo il vostro standard', 'Gestione del cliente e dei casi difficili', 'Accesso ai corsi online di supporto']),
]
ARG = ['Esame visivo completo', 'Refrazione e prescrizione', 'Lenti progressive', 'Visione binoculare', 'Optometria pediatrica', 'Controllo della miopia', 'Contattologia', 'Lampada a fessura', 'Gestione dei reclami e degli adattamenti']
presenza_top = sec(f'''<div class="og-wrap"><section class="og-top">
<div class="og-dark og-top-main og-top-foto">{kick('Formazione in presenza · Posti limitati')}
<h1>Porto la clinica <span>nel tuo centro ottico</span></h1>
<p>Formazione dal vivo per te e il tuo staff, costruita sui vostri strumenti, sui vostri clienti e sui vostri casi. Lavoriamo insieme in negozio, sul campo.</p>
<div class="og-btns"><a class="og-btn og-btn-blue" href="#richiesta">Richiedi una proposta</a></div>
<img class="og-top-img" src="{img('andrea-hero.webp')}" alt="Andrea Astarita" width="300" height="340"></div>
<div class="og-card og-steps">{kick('Come funziona')}<ol>
<li><strong>Mi racconti il tuo centro ottico</strong> con il modulo qui sotto</li><li><strong>Call di 30 minuti</strong> per capire obiettivi, staff e strumentazione</li>
<li><strong>Proposta su misura</strong> con programma, date e costo</li><li><strong>Formazione in negozio</strong> e materiali da tenere</li></ol>
<span class="og-note">Accetto pochi centri ottici al mese</span></div></section>
<section class="og-sec"><div class="og-head"><div class="og-intro">{kick('I formati')}<h2 class="og-h2">Scegli come lavorare insieme</h2></div></div><div class="og-grid3">''' +
 ''.join(f'<article class="og-formato{" og-dark" if d else " og-card"}">{kick(dur)}<h3>{n}</h3><p>{desc}</p><ul>' + ''.join(f'<li>{CHK}<span>{p}</span></li>' for p in pp) + '</ul><a href="#richiesta">Richiedi una proposta →</a></article>' for d, dur, n, desc, pp in FORMATI) +
 f'''</div></section>
<section class="og-sec og-duo"><div class="og-card og-pad">{kick('Gli argomenti')}<h2>Su cosa possiamo lavorare</h2><div class="og-tags">''' + ''.join(f'<span>{a}</span>' for a in ARG) + '''</div></div>
<div class="og-blue og-pad"><span class="og-kicker">Perché in presenza</span><h2>Si impara sui vostri strumenti e sui vostri clienti</h2><p>Un corso online insegna il metodo. In negozio lo applichiamo al vostro forottero, alla vostra lampada a fessura e ai casi che vedete ogni giorno, e lo staff torna al lavoro con un protocollo condiviso.</p><strong>Andrea Astarita · Optometrista in clinica oculistica</strong></div></section></div>''')
presenza_form_intro = sec(f'''<div class="og-form-intro" id="richiesta">{kick('Richiedi una proposta')}<h2>Raccontami il tuo centro ottico</h2><p>Ti rispondo entro pochi giorni per fissare la call. Nessun impegno fino alla proposta.</p></div>''')

CF7_FORM = '''<div class="og-cf7-grid">
<label>Nome e cognome [text* nome autocomplete:name]</label>
<label>Email [email* email autocomplete:email]</label>
<label>Nome del centro ottico [text* centro]</label>
<label>Città [text* citta]</label>
<label>Persone nello staff [number staff min:1]</label>
<label>Formato che ti interessa [select formato "Giornata in negozio" "Percorso per lo staff" "Inserimento di un neoassunto" "Non lo so ancora"]</label>
<label class="og-span2">Cosa vorresti migliorare nel tuo centro ottico? [textarea obiettivi x3]</label>
<div class="og-span2 og-acc">[acceptance privacy] Ho letto e accetto l'<a href="https://www.optometriagiovane.it/privacy-policy/" target="_blank">informativa privacy</a>[/acceptance]</div>
<div class="og-span2">[submit "Invia la richiesta"]</div>
</div>'''

# ------------------------------------------------------------------ WEBINAR
WEBINAR = [
 ('addizione', 'L’addizione perfetta', 'Esame visivo', '1 h 09 min', 'Come prescrivere al meglio l’addizione da vicino nel presbite: la procedura di test consigliata, gli errori più comuni e come risolverli.', 'laddizione-perfetta-webinar/', 'linear-gradient(135deg,#45BBEF,#0C7FB8)', '<circle cx="14" cy="20" r="8"/><circle cx="34" cy="20" r="8"/><path d="M22 20c1.3-1.6 2.7-1.6 4 0"/><path d="M6 20 3 16M42 20l3-4"/><path d="M10 34h28M14 40h20"/>'),
 ('anamnesi', 'Anamnesi perfetta', 'Esame visivo', '1 h 30 min', 'Il metodo per un’anamnesi completa e senza perdite di tempo, che orienta tutto l’esame visivo.', 'anamnesi-perfetta-webinar/', 'linear-gradient(135deg,#22364A,#0B0D12)', '<rect x="11" y="8" width="26" height="34" rx="3"/><path d="M19 8h10v5H19z"/><path d="M17 22l2 2 4-4M26 22h6M17 32l2 2 4-4M26 32h6"/>'),
 ('forie', 'Test per le forie', 'Binoculare', '1 h 32 min', 'Cover test, Maddox, Von Graefe e Facchin Card: pro, contro ed errori da non fare per ciascun test.', 'test-per-forie-webinar/', 'linear-gradient(135deg,#3DB5EC,#1A86C2)', '<path d="M4 22c3-5 7-7 10-7s7 2 10 7c-3 5-7 7-10 7s-7-2-10-7z"/><circle cx="14" cy="22" r="3"/><path d="M24 22c3-5 7-7 10-7s7 2 10 7c-3 5-7 7-10 7s-7-2-10-7z"/><circle cx="37" cy="22" r="3"/><path d="M31 37h10M38 34l3 3-3 3"/>'),
]
MESE = 'addizione'
PUNTI_MESE = ['Gli errori di prescrizione, di geometria e di calcolo della distanza', 'I test principali per determinare l’addizione', 'Un metodo comparativo per scegliere il valore giusto', 'Un case report commentato']
def wsvg(p, s=84): return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 48 48" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
m = next(w for w in WEBINAR if w[0] == MESE)
webinar_html = sec(f'''<div class="og-wrap"><section class="og-dark og-wmese">
<div class="og-wmese-txt"><span class="og-pill og-pill-blue">Webinar del mese</span><h1>{m[1]}</h1><p>{m[4]}</p><span class="og-meta">Registrato · {m[3]} · con Andrea Astarita</span>
<ul>''' + ''.join(f'<li>{CHK}<span>{p}</span></li>' for p in PUNTI_MESE) + f'''</ul></div>
<div class="og-wbox"><div class="og-wbox-img" style="background:{m[6]}">{wsvg(m[7], 96)}</div>
<div class="og-wprice"><strong>39 €</strong><span>accesso a vita</span></div><a class="og-btn og-btn-blue" href="{P}{m[5]}">Guardalo ora</a>
<div class="og-chips"><span>Slide incluse</span><span>Guardalo quando vuoi</span><span>Da PC e telefono</span></div></div></section>
<section class="og-sec"><div class="og-head"><div class="og-intro">{kick('Tutti i webinar')}<h2 class="og-h2">Un argomento preciso, in un'ora e mezza</h2><p>Per chiarire un tema in una serata, con gli errori più comuni e come evitarli. Ogni webinar costa 39 € e resta nel tuo account per sempre.</p></div></div>
<div class="og-grid3">''' + ''.join(
 f'<a class="og-cc" href="{P}{slug}"><div class="og-cc-img og-cc-img-s" style="background:{bg}">{wsvg(p)}<span class="og-lvl">{tema}</span>' + ('<span class="og-cc-mese">DEL MESE</span>' if i == MESE else '') +
 f'</div><div class="og-cc-body"><strong>{t}</strong><span class="og-info">{d}</span><span class="og-info">Registrato · {dur}</span><span class="og-wfoot"><b>39 €</b><span>Guardalo ora</span></span></div></a>'
 for i, t, tema, dur, d, slug, bg, p in WEBINAR) + f'''</div></section>
<section class="og-sec og-light og-ask"><div>{kick('Vuoi approfondire?')}<h2>Dal webinar al corso completo</h2><p>Se un tema ti appassiona, nei corsi lo affrontiamo da cima a fondo, con protocolli, casi clinici e attestato finale.</p></div><a class="og-btn og-btn-dark" href="{S}/corsi-di-optometria/">Scopri i corsi</a></section></div>''')

# ------------------------------------------------------------------ BLOG (articoli caricati dal sito)
CAT = {  # id categoria: (nome, illustrazione, livello per il colore)
 91: ('Esame visivo e refrazione', 'astig', 'Base'), 92: ('Visione binoculare', 'bino', 'Avanzato'),
 30: ('Lenti a contatto', 'lac', 'Masterclass'), 93: ('Bambini e miopia', 'ped', 'Masterclass'),
 94: ('Occhio secco e superficie oculare', 'secco', 'Base'), 95: ('Patologie e chirurgia', 'lampada', 'Avanzato'),
 96: ('Lenti oftalmiche', 'prog', 'Base'), 97: ('Professione e mercato', 'lavoro', 'Avanzato'), 1: ('News e salute visiva', 'news', 'Masterclass'),
}
cat_js = {str(i): {'n': n, 'bg': LIV[l][0], 'svg': svg(k, LIV[l][1], 140, 94)} for i, (n, k, l) in CAT.items()}
ORD = [91, 92, 30, 93, 94, 95, 96, 97, 1]
blog_html = sec(f'''<div class="og-wrap"><section class="og-top">
<div class="og-card og-pad og-blog-intro">{kick('Il blog di Optometria Giovane')}<h1>Articoli clinici per ottici e optometristi</h1>
<p>Oltre 500 articoli su refrazione, lenti a contatto, miopia e professione: cosa dice la letteratura e come applicarlo in negozio.</p>
<label class="og-search">Cerca un articolo<input type="search" id="og-bcerca" placeholder="Es. astigmatismo, ortocheratologia"></label></div>
<a class="og-dark og-feat" id="og-feat" href="{S}/blog/"><div class="og-feat-img" id="og-feat-img"></div><div class="og-feat-txt"><span class="og-kicker" id="og-feat-k">Ultimo articolo</span><h2 id="og-feat-t">Caricamento…</h2><p id="og-feat-e"></p><b>Leggi l'articolo →</b></div></a></section>
<section class="og-sec"><div class="og-head"><h2 class="og-h2">Gli articoli</h2><span class="og-count" id="og-bcount"></span></div>
<div class="og-filtri" role="group" aria-label="Filtra per tema"><button type="button" class="og-filtro" aria-pressed="true" data-cat="">Tutti</button>''' +
 ''.join(f'<button type="button" class="og-filtro" aria-pressed="false" data-cat="{i}">{CAT[i][0]}</button>' for i in ORD) +
 '''</div><div class="og-grid" id="og-bgrid" aria-live="polite"></div><p class="og-vuoto" id="og-bvuoto" hidden>Nessun articolo trovato con questa parola. Prova con un altro termine.</p>
<button type="button" class="og-loadmore" id="og-bmore" hidden>Carica altri articoli</button></section>''' +
 f'''<section class="og-sec og-duo og-duo-21"><div class="og-blue og-pad og-nl"><div>{kick('Newsletter gratuita')}<h2>Il caso del lunedì e le news del giovedì</h2><p>Ogni settimana un caso clinico e le notizie che contano, direttamente nella tua email. In regalo la scheda d'esame visivo.</p></div><a class="og-btn og-btn-dark" href="{S}/newsletter/">Iscriviti gratis</a></div>
<div class="og-card og-pad">{kick('Vuoi approfondire?')}<h3>Dagli articoli ai corsi completi</h3><a href="{S}/corsi-di-optometria/" style="font-weight:700">Scopri i corsi →</a></div></section></div>
<script>(function(){{var CAT={json.dumps(cat_js, ensure_ascii=False)};var API='{S}/wp-json/wp/v2/posts?_fields=id,link,title,excerpt,date,categories&per_page=12';
var page=1,cat='',q='',first=true,timer;var grid=document.getElementById('og-bgrid');
function txt(h){{var d=document.createElement('div');d.innerHTML=h;return (d.textContent||'').trim()}}
function cut(s,n){{return s.length>n?s.slice(0,n).replace(/\\s+\\S*$/,'')+'…':s}}
function catOf(p){{for(var i=0;i<p.categories.length;i++){{if(CAT[p.categories[i]])return CAT[p.categories[i]]}}return CAT['1']}}
function data(s){{return new Date(s).toLocaleDateString('it-IT',{{day:'numeric',month:'short',year:'numeric'}})}}
function card(p){{var c=catOf(p);var a=document.createElement('a');a.className='og-cc';a.href=p.link;
a.innerHTML='<div class="og-cc-img og-cc-img-s" style="background:'+c.bg+'">'+c.svg+'</div><div class="og-cc-body"><span class="og-kicker"></span><strong></strong><span class="og-info"></span><b class="og-read">Leggi →</b></div>';
a.querySelector('.og-kicker').textContent=c.n+' · '+data(p.date);a.querySelector('strong').textContent=txt(p.title.rendered);a.querySelector('.og-info').textContent=cut(txt(p.excerpt.rendered),140);return a}}
function load(reset){{if(reset){{page=1;grid.innerHTML=''}}var u=API+'&page='+page+(cat?'&categories='+cat:'')+(q?'&search='+encodeURIComponent(q):'');
fetch(u).then(function(r){{var tot=+r.headers.get('X-WP-Total')||0,pages=+r.headers.get('X-WP-TotalPages')||0;return r.json().then(function(j){{return [j,tot,pages]}})}}).then(function(x){{var j=x[0];
if(first&&j.length){{first=false;var f=j[0],c=catOf(f);document.getElementById('og-feat').href=f.link;document.getElementById('og-feat-img').style.background=c.bg;document.getElementById('og-feat-img').innerHTML=c.svg;
document.getElementById('og-feat-k').textContent='Ultimo articolo · '+c.n;document.getElementById('og-feat-t').textContent=txt(f.title.rendered);document.getElementById('og-feat-e').textContent=cut(txt(f.excerpt.rendered),200)}}
j.forEach(function(p,i){{if(!(page===1&&!cat&&!q&&i===0))grid.appendChild(card(p))}});document.getElementById('og-bcount').textContent=x[1]+(x[1]===1?' articolo':' articoli');
document.getElementById('og-bvuoto').hidden=x[1]>0;document.getElementById('og-bmore').hidden=page>=x[2]}}).catch(function(){{document.getElementById('og-bvuoto').hidden=false}})}}
[].forEach.call(document.querySelectorAll('.og-filtro'),function(b){{b.addEventListener('click',function(){{cat=b.getAttribute('data-cat');[].forEach.call(document.querySelectorAll('.og-filtro'),function(x){{x.setAttribute('aria-pressed',x===b?'true':'false')}});load(true)}})}});
document.getElementById('og-bmore').addEventListener('click',function(){{page++;load(false)}});
document.getElementById('og-bcerca').addEventListener('input',function(e){{clearTimeout(timer);timer=setTimeout(function(){{q=e.target.value.trim();load(true)}},350)}});load(true)}})();</script>''')

# ------------------------------------------------------------------ CSS comune delle pagine
CSS = '''<style>
.og-top{display:grid;grid-template-columns:2fr 1fr;gap:20px;margin-top:32px}
.og-dark{background:#0B0D12;color:#fff;border-radius:28px}
.og-blue{background:#1FA2E0;color:#fff;border-radius:28px}
.og-light{background:#E3F4FC;border-radius:28px}
.og-pad{padding:36px;display:flex;flex-direction:column;gap:14px}
.og-top-main{padding:48px;display:flex;flex-direction:column;gap:18px;position:relative;overflow:hidden;min-height:380px}
.og-top-main .og-kicker{color:#7FD0F5}
.og .og-top-main h1{font-size:50px;line-height:1.06;max-width:700px;color:#fff;position:relative;z-index:1}
.og .og-top-main h1 span{color:#1FA2E0}
.og .og-top-main p{font-size:18px;color:#C9D3DD;max-width:600px;position:relative;z-index:1}
.og-top-main .og-btns{display:flex;flex-wrap:wrap;gap:12px;position:relative;z-index:1}
.og-top-foto h1,.og-top-foto p{max-width:520px!important}
.og .og-top-img{position:absolute!important;right:20px;bottom:0;height:340px!important;width:auto!important;max-width:none!important;margin:0!important}
.og-guide,.og-steps{padding:32px;display:flex;flex-direction:column;gap:14px}
.og .og-guide button{all:unset;box-sizing:border-box;display:flex;flex-direction:column;gap:2px;padding:14px 16px;border-radius:14px;background:#F5F8FB;color:#0B0D12;cursor:pointer;font-family:Inter,sans-serif}
.og .og-guide button:hover{background:#E3F4FC}
.og-guide button strong{font-size:15px}
.og-guide button span{font-size:14px;color:#0C7FB8;font-weight:600}
.og-steps ol{margin:0;padding-left:20px;display:flex;flex-direction:column;gap:14px;color:#5B6573;line-height:1.45}
.og-steps strong{color:#0B0D12}
.og-note{margin-top:auto;background:#E3F4FC;color:#0C7FB8;font-weight:700;font-size:14px;padding:10px 12px;border-radius:10px}
.og .og-trust{margin-top:20px}
.og-count{color:#5B6573;display:block;margin-top:6px}
.og-search{display:flex;flex-direction:column;gap:6px;font-size:13px;font-weight:600}
.og .og-search input{font:inherit!important;font-size:16px!important;font-weight:400!important;padding:12px 16px!important;border-radius:12px!important;border:1.5px solid #C9D3DD!important;min-width:280px;background:#fff!important;color:#0B0D12!important;height:auto!important;margin:0!important;box-shadow:none!important}
.og-filtri{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:20px}
.og .og-filtro{font:inherit!important;font-size:14px!important;font-weight:600!important;padding:10px 16px!important;border-radius:999px!important;border:1.5px solid #C9D3DD!important;background:#fff!important;color:#0B0D12!important;cursor:pointer;line-height:1.3!important;text-transform:none!important;letter-spacing:0!important;box-shadow:none!important;height:auto!important}
.og .og-filtro[aria-pressed="true"]{background:#0B0D12!important;border-color:#0B0D12!important;color:#fff!important}
.og-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:20px}
.og-cc{background:#fff;border:1px solid #E6EBF0;border-radius:24px;overflow:hidden;display:flex;flex-direction:column;color:#0B0D12}
.og a.og-cc,.og a.og-cc:hover{color:#0B0D12}
.og a.og-cc:hover{box-shadow:0 8px 24px rgba(11,13,18,.08)}
.og-cc[hidden]{display:none!important}
.og-cc-img{height:156px;position:relative;display:flex;align-items:center;justify-content:center}
.og-cc-img-s{height:140px}
.og-cc-tema{position:absolute;left:14px;top:14px;background:rgba(255,255,255,.88);color:#0B0D12;font-size:11px;font-weight:700;letter-spacing:.08em;padding:5px 9px;border-radius:999px}
.og-cc-mese{position:absolute;right:14px;top:14px;background:#0B0D12;color:#fff;font-size:11px;font-weight:700;letter-spacing:.08em;padding:6px 10px;border-radius:999px}
.og .og-cc-doc{position:absolute!important;right:14px;bottom:-22px;width:52px!important;height:52px!important;max-width:52px!important;border-radius:50%!important;object-fit:cover;object-position:top;border:3px solid #fff!important;box-shadow:0 4px 12px rgba(11,13,18,.18);background:#E3F4FC;margin:0!important}
.og-cc .og-lvl{left:14px;bottom:14px}
.og-cc-body{padding:24px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.og-cc-body strong{font-family:Poppins,sans-serif;font-size:18px;line-height:1.25;padding-right:48px}
.og-cc-body .og-info{font-size:14px;color:#5B6573;line-height:1.5}
.og-cc-body .og-kicker{letter-spacing:.1em}
.og-pz{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px}
.og-pz b{color:#0C7FB8;font-size:18px}
.og-pz small{font-size:13px;color:#5B6573}
.og-soon{margin-top:auto;display:block;background:#E3F4FC;color:#0C7FB8;font-weight:700;font-size:15px;text-align:center;padding:13px 16px;border-radius:12px}
.og-read{margin-top:auto;padding-top:6px;color:#0C7FB8}
.og-wfoot{margin-top:auto;padding-top:8px;display:flex;justify-content:space-between;align-items:center}
.og-wfoot b{color:#0C7FB8;font-size:18px}
.og-wfoot span{background:#0B0D12;color:#fff;font-weight:700;font-size:14px;padding:11px 16px;border-radius:12px}
.og-vuoto{padding:24px;background:#fff;border-radius:16px;color:#5B6573;margin-top:12px!important}
.og .og-loadmore{display:block;margin:24px auto 0!important;font:inherit!important;font-weight:700!important;border:1.5px solid #0B0D12!important;background:transparent!important;color:#0B0D12!important;padding:14px 24px!important;border-radius:12px!important;cursor:pointer;text-transform:none!important;height:auto!important}
.og .og-loadmore[hidden]{display:none!important}
.og-intro{display:flex;flex-direction:column;gap:8px;max-width:760px}
.og-intro p{color:#5B6573}
.og-wcard{background:#0B0D12;border-radius:24px;padding:28px;display:flex;flex-direction:column;gap:12px}
.og a.og-wcard,.og a.og-wcard:hover{color:#fff}
.og-wcard .og-kicker{color:#7FD0F5}
.og-wcard strong{font-family:Poppins,sans-serif;font-size:22px;line-height:1.2}
.og-wcard span{color:#C9D3DD;font-size:15px}
.og-wcard b{margin-top:auto;color:#7FD0F5}
.og-ask{padding:36px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between}
.og-ask>div{flex:1 1 360px;display:flex;flex-direction:column;gap:10px}
.og .og-ask h2{font-size:28px;line-height:1.2}
.og-ask p{color:#5B6573}
.og-formato{padding:32px;display:flex;flex-direction:column;gap:14px;min-height:320px;border-radius:28px}
.og-formato.og-dark .og-kicker,.og-formato.og-dark a{color:#7FD0F5}
.og .og-formato h3{font-size:24px;line-height:1.2}
.og-formato p{font-size:15px;opacity:.85}
.og-formato ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px;font-size:14px}
.og-formato li{display:flex;gap:8px;align-items:flex-start}
.og-formato li svg{flex:none;margin-top:2px;color:#1FA2E0}
.og-formato a{margin-top:auto;font-weight:700}
.og-duo{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.og-duo-21{grid-template-columns:2fr 1fr}
.og .og-duo h2{font-size:30px;line-height:1.2}
.og .og-duo h3{font-size:22px;line-height:1.25}
.og-tags{display:flex;flex-wrap:wrap;gap:10px}
.og-tags span{background:#F5F8FB;border:1px solid #E6EBF0;border-radius:999px;padding:10px 14px;font-size:14px;font-weight:600}
.og-blue .og-kicker{color:#E3F4FC}
.og .og-blue p{color:#E3F4FC}
.og-blue>strong{margin-top:auto;font-size:14px;color:#0B0D12}
.og-nl{flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between}
.og-nl>div{flex:1 1 320px;display:flex;flex-direction:column;gap:8px}
.og-form-intro{display:flex;flex-direction:column;gap:12px}
.og .og-form-intro h2{font-size:32px}
.og-form-intro p{color:#5B6573}
.og-cf7-box{background:#fff;border:1px solid #E6EBF0;border-radius:28px;padding:40px}
.og-cf7-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;text-align:left}
.og-cf7-grid p{margin:0!important}
.og-acc .wpcf7-list-item{margin:0 8px 0 0!important}
.og-acc label{display:inline-flex!important;flex-direction:row!important;align-items:center;gap:8px;font-weight:400!important}
.og-cf7-grid label{display:flex;flex-direction:column;gap:6px;font-size:13px;font-weight:600;color:#0B0D12;font-family:Inter,sans-serif}
.og-cf7-grid .og-span2{grid-column:span 2}
.og-cf7-grid input[type=text],.og-cf7-grid input[type=email],.og-cf7-grid input[type=number],.og-cf7-grid select,.og-cf7-grid textarea{width:100%!important;font:inherit!important;font-size:16px!important;font-weight:400!important;padding:12px 14px!important;border-radius:12px!important;border:1.5px solid #C9D3DD!important;background:#fff!important;color:#0B0D12!important;height:auto!important;margin:4px 0 0!important;box-shadow:none!important}
.og-cf7-grid textarea{height:96px!important}
.og-acc{font-size:13px;font-family:Inter,sans-serif}
.og-cf7-grid input[type=submit]{width:100%!important;font:inherit!important;font-weight:700!important;font-size:16px!important;background:#0B0D12!important;color:#fff!important;border:0!important;padding:16px!important;border-radius:14px!important;cursor:pointer;text-transform:none!important;height:auto!important;letter-spacing:0!important}
.og-cf7-grid .wpcf7-form-control-wrap{display:block}
.og-wmese{padding:48px;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;margin-top:32px}
.og-wmese-txt{display:flex;flex-direction:column;gap:18px}
.og .og-wmese h1{font-size:46px;line-height:1.08;color:#fff}
.og .og-wmese p{color:#C9D3DD;font-size:17px}
.og-pill-blue{background:#1FA2E0;border:0!important;color:#fff}
.og-meta{color:#7FD0F5;font-weight:600}
.og-wmese ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px}
.og-wmese li{display:flex;gap:10px;align-items:flex-start}
.og-wmese li svg{flex:none;margin-top:3px;color:#1FA2E0}
.og-wbox{background:#1A1E26;border-radius:24px;padding:28px;display:flex;flex-direction:column;gap:18px}
.og-wbox-img{height:160px;border-radius:18px;display:flex;align-items:center;justify-content:center}
.og-wprice{display:flex;align-items:baseline;justify-content:space-between}
.og-wprice strong{font-family:Poppins,sans-serif;font-size:34px}
.og-wprice span{font-size:14px;color:#8A95A3}
.og-wbox .og-chips span{background:#0B0D12}
.og-blog-intro{justify-content:center}
.og .og-blog-intro h1{font-size:44px;line-height:1.08}
.og-blog-intro p{color:#5B6573;font-size:17px}
.og .og-blog-intro .og-search input{min-width:0;width:100%}
.og-feat{display:flex;flex-wrap:wrap;overflow:hidden}
.og a.og-feat,.og a.og-feat:hover{color:#fff}
.og-feat-img{flex:1 1 260px;min-height:260px;display:flex;align-items:center;justify-content:center;background:#22364A}
.og-feat-img svg{width:200px;height:134px}
.og-feat-txt{flex:1 1 300px;padding:36px;display:flex;flex-direction:column;gap:12px;justify-content:center}
.og-feat-txt .og-kicker{color:#7FD0F5}
.og .og-feat-txt h2{font-size:28px;line-height:1.2;color:#fff}
.og .og-feat-txt p{color:#C9D3DD}
.og-feat-txt b{color:#7FD0F5}
.og .og-cc svg,.og .og-feat svg,.og .og-wbox svg{max-width:none!important;height:auto}
@media (max-width:1024px){.og-top,.og-duo,.og-duo-21,.og-wmese{grid-template-columns:1fr}.og .og-top-img{height:260px!important;opacity:.35}}
@media (max-width:767px){.og-top-main,.og-wmese{padding:28px}.og .og-top-main h1{font-size:34px}.og .og-wmese h1{font-size:32px}.og .og-blog-intro h1{font-size:32px}
.og .og-top-img{display:none!important}.og-cf7-box{padding:24px}.og-cf7-grid{grid-template-columns:1fr}.og-cf7-grid .og-span2{grid-column:auto}.og .og-search input{min-width:0;width:100%}.og-search{width:100%}.og-pad,.og-ask{padding:24px}}
</style>'''

out = {'css': CSS, 'corsi': corsi_html, 'presenza_top': presenza_top, 'presenza_form_intro': presenza_form_intro,
       'cf7_form': CF7_FORM, 'webinar': webinar_html, 'blog': blog_html}
json.dump(out, open(os.path.join(QUI, 'pagine.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if LOCAL:
    parti = json.load(open(os.path.join(QUI, 'parti.json'), encoding='utf-8'))
    nav = parti['nav'].replace(U, 'file://' + IMG_LOCAL)
    foot = parti['footer'].replace(U, 'file://' + IMG_LOCAL)
    fake_form = '<form class="og-cf7-grid">' + ''.join(f'<label>{l}<input type="text"></label>' for l in ['Nome e cognome', 'Email', 'Centro ottico', 'Città']) + '<p class="og-span2"><input type="submit" value="Invia la richiesta"></p></form>'
    pres = out['presenza_top'] + '<div class="og"><div class="og-wrap og-sec"><div class="og-cf7-box og-duo">' + presenza_form_intro + '<div class="og">' + fake_form + '</div></div></div></div>'
    for k, body in [('corsi', out['corsi']), ('presenza', pres), ('webinar', out['webinar']), ('blog', out['blog'])]:
        open(os.path.join(QUI, f'anteprima-{k}.html'), 'w', encoding='utf-8').write(
            '<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0">'
            + nav + CSS + body + '<div style="height:72px"></div>' + foot + '</body></html>')
print('ok', {k: len(v) for k, v in out.items()})
