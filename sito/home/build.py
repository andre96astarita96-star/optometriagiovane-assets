#!/usr/bin/env python3
"""Genera le sezioni HTML della nuova Home (per i widget HTML di Elementor) e un'anteprima locale."""
import json, os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
U = "https://www.optometriagiovane.it/wp-content/uploads/2026/11/og-home-"
S = "https://www.optometriagiovane.it"
LOCAL = "--locale" in sys.argv
IMG_LOCAL = "/home/claude/optometriagiovane-assets/sito/home/img/"

def img(name):
    return ("file://" + IMG_LOCAL + name) if LOCAL else (U + name)

CHK = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
PREV = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>'
NEXT = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>'

ILL = {
 'prog': ('Occhiali con lenti progressive', '<rect x="10" y="22" width="42" height="36" rx="14"/><rect x="68" y="22" width="42" height="36" rx="14"/><path d="M52 34c5-4 11-4 16 0"/><path d="M18 34h26M22 42h18M27 50h8M76 34h26M80 42h18M85 50h8" stroke-width="2" opacity=".6"/>'),
 'bino': ('Due occhi che convergono', '<path d="M6 32c6-10 14-14 22-14s16 4 22 14c-6 10-14 14-22 14S12 42 6 32z"/><circle cx="31" cy="32" r="6"/><path d="M70 32c6-10 14-14 22-14s16 4 22 14c-6 10-14 14-22 14s-16-4-22-14z"/><circle cx="89" cy="32" r="6"/><path d="M31 52l29 18 29-18" stroke-dasharray="4 5"/><circle cx="60" cy="70" r="3" fill="currentColor"/>'),
 'lac': ('Lente a contatto', '<path d="M22 56c4-26 20-40 38-40s34 14 38 40"/><ellipse cx="60" cy="56" rx="38" ry="8"/><path d="M40 32c4-6 9-9 14-10" opacity=".6"/><path d="M100 14v8M96 18h8M16 20v6M13 23h6" stroke-width="2"/>'),
 'vt': ('Occhio che segue un bersaglio', '<path d="M6 40c7-12 16-17 26-17s19 5 26 17c-7 12-16 17-26 17S13 52 6 40z"/><circle cx="32" cy="40" r="7"/><circle cx="94" cy="40" r="20"/><circle cx="94" cy="40" r="11"/><circle cx="94" cy="40" r="3" fill="currentColor"/><path d="M62 40h8M66 36l4 4-4 4"/>'),
 'astig': ('Quadrante per astigmatismo', '<path d="M60 70V14M60 70 32 21.5M60 70 88 21.5M60 70 11.5 42M60 70 108.5 42M60 70H4M60 70h56"/><path d="M60 70 74 45.8M60 70 46 45.8" stroke-width="5"/>'),
 'orto': ('Luna e lente a contatto notturna', '<path d="M40 12a22 22 0 1 0 22 30 18 18 0 0 1-22-30z"/><path d="M62 64c3-18 13-26 24-26s21 8 24 26"/><ellipse cx="86" cy="64" rx="24" ry="5"/><path d="M84 14v6M81 17h6M104 26v5M101.5 28.5h5" stroke-width="2"/>'),
 'lampada': ('Fascio della lampada a fessura sull’occhio', '<rect x="6" y="30" width="22" height="20" rx="4"/><path d="M28 36 70 38M28 44l42-2"/><path d="M64 40c7-12 15-17 24-17s17 5 24 17c-7 12-15 17-24 17s-17-5-24-17z"/><circle cx="88" cy="40" r="8"/><path d="M85 30v20" stroke-width="3.4"/>'),
}
LIV = {'Base': ('linear-gradient(135deg,#F4FBFF,#C4E9FA)', '#0C7FB8'), 'Masterclass': ('linear-gradient(135deg,#45BBEF,#0C7FB8)', '#FFFFFF'), 'Avanzato': ('linear-gradient(135deg,#22364A,#0B0D12)', '#7FD0F5')}
NOMI = {}
P = S + "/prodotto/"
CORSI = [
 ('prog', 'Lenti progressive', 'Masterclass con attestato', 'Masterclass', '234', '78', P + 'lenti-progressive-corso-masterclass-con-attestato-finale-di-andrea-astarita/', 'astarita'),
 ('bino', 'Anomalie della visione binoculare', 'Diagnosi e gestione, caso per caso', 'Avanzato', '249', '83', P + 'avanzato-anomalie-della-visione-binoculare/', 'gianesin'),
 ('lac', 'Lenti a contatto morbide', 'Applicazione passo per passo', 'Base', '229', '76,34', P + 'lenti-a-contatto-morbide-corso-base/', 'quarta'),
 ('vt', 'Visual Training Optometrico', 'Il visual training nel tuo centro ottico', 'Avanzato', '1.497', '499', P + 'visual-training-optometrico-corso-premium-con-attestato-finale-dott-nicola-rizzieri/', 'rizzieri'),
 ('astig', 'La prescrizione dell’astigmatismo', 'Il cilindro senza fastidi di adattamento', 'Base', '159', '53', P + 'la-prescrizione-dellastigmatismo-corso-masterclass-con-attestato-finale/', 'astarita'),
 ('lac', 'Lenti a contatto RGP', 'Le basi della contattologia rigida', 'Base', '349', '116,34', P + 'lenti-a-contatto-rgp-corso-base/', 'viglietti'),
 ('orto', 'Ortocheratologia', 'Le lenti a contatto notturne', 'Avanzato', '647', '215,67', P + 'ortocheratologia-corso-premium-con-attestato-finale-dott-charles-di-benedetto/', 'dibenedetto'),
 ('lampada', 'Lampada a fessura', 'Masterclass sul segmento anteriore', 'Masterclass', '89', '29,67', P + 'masterclass-lampada-a-fessura/', 'mosci'),
 ('lac', 'Lenti a contatto morbide multifocali', 'Masterclass con attestato', 'Masterclass', '297', '99', P + 'lenti-a-contatto-morbide-multifocali-corso-masterclass-con-attestato-finale-marco-di-somma-e-andrea-astarita/', 'disomma'),
]
DOCENTI = [
 ('astarita', 'Andrea Astarita', 'Esame visivo, lenti progressive, astigmatismo'),
 ('rizzieri', 'Nicola Rizzieri', 'Visual Training Optometrico'),
 ('gianesin', 'Stefano Gianesin', 'Optometria pediatrica, visione binoculare'),
 ('dibenedetto', 'Charles Di Benedetto', 'Ortocheratologia'),
 ('disomma', 'Marco Di Somma', 'Lenti a contatto multifocali'),
 ('viglietti', 'Pietro Viglietti', 'Lenti a contatto RGP'),
 ('piovanelli', 'Alessandro Piovanelli', 'Lenti a contatto sclerali'),
 ('quarta', 'Giulia Quarta', 'Lenti a contatto morbide'),
 ('muzzi', 'Maria Giulia Muzzi', 'Lampada a fessura, topografia corneale'),
 ('mosci', 'Marta Mosci', 'Masterclass lampada a fessura'),
 ('jablanovic', 'Marko Jablanovic', 'Vendita consulenziale'),
]
NOMI.update({f: n for f, n, _ in DOCENTI})
TEST = [
 ('LR', 'Leonardo R.', 'Masterclass Lenti progressive', 'Corso veramente ben fatto, il cui valore aggiunto è la relazione che Andrea fornisce tra le evidenze scientifiche e il protocollo applicativo. A distanza di un paio di settimane da quando l’ho finito mi sento molto più consapevole durante la proposta e la consegna.'),
 ('CS', 'Chiara S.', 'Visual Training Optometrico', 'Il docente ha delle ottime doti comunicative ed è in grado di trasmettere i contenuti in modo chiaro ed efficace. Consiglio a tutti i colleghi professionisti della visione di frequentare questo corso per entrare nel mondo del visual training.'),
 ('ML', 'Mikaela L.', 'Optometria & Lavoro', 'Corso dettagliato, fatto con professionalità e precisione. Mi è stato molto utile nel riprendere la professione dopo tanti anni di inattività nel settore.'),
 ('EF', 'Emmanuele F.', 'Lenti a contatto RGP', 'Corso molto completo, ben strutturato e pieno di informazioni. Utile e consigliato soprattutto per chi vuole iniziare da subito ad applicare lenti a contatto RGP e avvicinarsi alla contattologia specialistica.'),
 ('FR', 'Filippo R.', 'Masterclass Dominanza oculare', 'Il corso è strutturato in modo semplice ed efficace, con studi scientifici ad avvalorare quello che viene spiegato. Vengono dati anche utili spunti applicabili nella pratica clinica.'),
 ('GC', 'Giorgio C.', 'Masterclass Lampada a fessura', 'Dottoressa Mosci molto brava e competente, ha espresso in modo chiaro tutti i concetti, dalla prima lezione sulla lampada a fessura fino alla fine del programma.'),
]
FAQ = [
 ('Per quanto tempo ho accesso al corso?', 'Per sempre. Una volta acquistato, il corso resta nel tuo account e puoi rivederlo tutte le volte che vuoi.'),
 ('Posso pagare a rate?', 'Sì, in 3 rate senza interessi con Klarna o PayPal: scegli l’opzione al momento del pagamento. Puoi pagare anche con carta o bonifico.'),
 ('Ricevo un attestato?', 'Sì: alla fine dei corsi Base, Masterclass e Premium ricevi un attestato di frequenza. I corsi non sono accreditati ECM.'),
 ('Ricevo la fattura per il negozio?', 'Sì: scrivi a <a href="mailto:optometria.giovane@gmail.com">optometria.giovane@gmail.com</a> con il numero d’ordine e i dati di fatturazione.'),
 ('Posso avere un rimborso?', 'I corsi sono contenuti digitali con accesso immediato: non sono previsti rimborsi una volta iniziato il corso, tranne in caso di errori di pagamento (per esempio un doppio addebito).'),
]

def sec(html):
    return '<div class="og">' + html + '</div>'

nav = sec(f'''<header class="og-nav" id="og-nav"><div class="og-wrap">
<a href="{S}/" aria-label="Optometria Giovane, home"><img src="{img('logo-black.png')}" alt="Optometria Giovane" width="195" height="40"></a>
<nav aria-label="Menu principale"><a href="{S}/corsi-di-optometria/">Corsi online</a><a href="{S}/negozio/?s=webinar&amp;post_type=product">Webinar</a><a href="{S}/aziende/">Per il centro ottico</a><a href="{S}/blog/">Blog</a><a href="{S}/chi-sono/">Chi sono</a></nav>
<div class="og-cta"><a class="og-login" href="{S}/bacheca/">Accedi</a><a class="og-btn og-btn-blue" href="{S}/corsi-di-optometria/">Scopri i corsi</a>
<button class="og-burger" type="button" aria-label="Apri il menu" aria-expanded="false" onclick="var n=document.getElementById('og-nav');n.classList.toggle('og-open');this.setAttribute('aria-expanded',n.classList.contains('og-open'))"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0B0D12" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div>
</div></header>''')

hero = sec(f'''<div class="og-wrap"><section class="og-hero">
<div class="og-hero-main"><span class="og-pill">FORMAZIONE PER OTTICI E OPTOMETRISTI</span>
<h1>L'optometria che ti serve <span>davvero in centro ottico</span></h1>
<p>Casi clinici reali e protocolli pratici, da chi lavora ogni giorno in clinica. Oltre 6.000 colleghi ci seguono dal 2019.</p>
<div class="og-btns"><a class="og-btn og-btn-dark" href="{S}/corsi-di-optometria/">Scopri i corsi</a><a class="og-btn og-btn-white" href="{S}/aziende/">Formazione per il tuo centro ottico</a></div>
<img class="og-hero-img" src="{img('andrea-hero.webp')}" alt="Andrea Astarita" width="175" height="400"></div>
<div class="og-web"><span class="og-kicker">Webinar del mese</span>
<div class="og-web-t"><span class="og-web-ico"><svg role="img" aria-label="Occhiali da lettura e testo da vicino" width="46" height="46" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="14" cy="20" r="8"/><circle cx="34" cy="20" r="8"/><path d="M22 20c1.3-1.6 2.7-1.6 4 0"/><path d="M6 20 3 16M42 20l3-4"/><path d="M10 34h28M14 40h20"/></svg></span><h3>L’addizione perfetta</h3></div>
<p>Come prescrivere al meglio l’addizione da vicino nel presbite: la procedura di test consigliata, gli errori più comuni e le strategie per risolverli.</p>
<div class="og-chips"><span>Registrato</span><span>Guardalo quando vuoi</span><span>Accesso a vita</span></div>
<a class="og-btn og-btn-blue" href="{P}laddizione-perfetta-webinar/">Guardalo ora · 39 €</a>
<a class="og-link-light" href="{S}/negozio/?s=webinar&amp;post_type=product">Tutti i webinar →</a></div>
</section>
<section class="og-trust" aria-label="Perché scegliere Optometria Giovane">''' + ''.join(f'<div><span class="og-check">{CHK}</span><span><strong>{t}</strong><small>{s}</small></span></div>' for t, s in [('Accesso a vita', 'Rivedi le lezioni quando vuoi'), ('Attestato finale', 'Base, Masterclass e Premium'), ('3 rate senza interessi', 'Con Klarna o PayPal'), ('Paghi come preferisci', 'Carta, PayPal o bonifico')]) + '</section></div>')

gift = sec(f'''<div class="og-gift"><img src="{img('scheda-anteprima.png')}" alt="Anteprima della scheda d'esame visivo, pagina 1" width="120" height="170">
<div class="og-gift-txt"><span class="og-kicker">Regalo per te</span><h2>Scarica gratis la scheda d'esame visivo</h2>
<p>2 pagine A4 da stampare e usare in negozio, dall'anamnesi alle conclusioni. Lasciaci la tua email: ricevi subito la scheda, poi il caso clinico del lunedì e le news del giovedì.</p></div></div>''')
gift_form_css = '''<style>.og-giftform{background:#fff;border:1px solid #E6EBF0;border-top:0;border-radius:0 0 28px 28px;margin-top:-28px;padding:8px 36px 32px}
.og-giftform form p,.og-giftform .sib-form-block{margin:0 0 10px}
.og-giftform input[type=text],.og-giftform input[type=email],.og-giftform select{width:100%;font:inherit;padding:13px 16px;border-radius:12px;border:1.5px solid #C9D3DD;background:#fff}
.og-giftform input[type=submit],.og-giftform button{font:inherit;font-weight:700;background:#0B0D12!important;color:#fff!important;border:0!important;padding:14px 22px!important;border-radius:12px!important;cursor:pointer;width:100%}
.og-giftform label{font-size:13px;font-weight:600}</style>'''
stats = sec('''<div class="og-stats"><div class="og-stat"><strong>6.000+</strong><span>professionisti seguono Optometria Giovane</span></div><div class="og-stat"><strong>20</strong><span>corsi online con attestato finale</span></div></div>''')

def course(i, c):
    k, nome, info, lvl, prezzo, rata, link, doc = c
    bg, fg = LIV[lvl]
    lab, paths = ILL[k]
    dn = NOMI[doc]
    return (f'<a class="og-course" href="{link}"><div class="og-course-img" style="background:{bg};color:{fg}">'
            f'<svg role="img" aria-label="{lab}" width="150" height="96" viewBox="0 0 120 80" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'
            f'<span class="og-lvl">{lvl}</span></div><div class="og-course-body"><strong>{nome}</strong><span class="og-info">{info}</span>'
            f'<span class="og-doc"><img src="{img("docente-" + doc + ".jpg")}" alt="" width="32" height="32" loading="lazy"><span>{dn}</span></span>'
            f'<span class="og-price"><b>{prezzo} €</b><small>o 3 rate da {rata} € senza interessi</small></span>'
            f'<span class="og-more"><span>Scopri di più</span></span></div></a>')

def arrows(name):
    return (f'<div class="og-arrows"><button type="button" class="og-arrow og-prev" data-og-car="{name}" data-dir="-1" aria-label="Precedenti">{PREV}</button>'
            f'<button type="button" class="og-arrow og-next" data-og-car="{name}" data-dir="1" aria-label="Successivi">{NEXT}</button></div>')

corsi = sec(f'''<div class="og-wrap og-sec"><div class="og-head"><h2 class="og-h2">I corsi più richiesti</h2><div class="og-arrows"><a href="{S}/corsi-di-optometria/" style="font-weight:700;margin-right:8px">Catalogo completo →</a>{arrows('corsi')[len('<div class="og-arrows">'):]}</div>
<div class="og-track" id="og-car-corsi">''' + ''.join(course(i, c) for i, c in enumerate(CORSI)) + '</div></div>')

centro = sec(f'''<div class="og-wrap og-sec"><div class="og-centro"><span class="og-kicker">Formazione in presenza · Posti limitati</span><h2>Porto la clinica nel tuo centro ottico</h2>
<p>Formazione dal vivo per te e il tuo staff, sui vostri strumenti e sui vostri casi: una giornata sull'esame visivo, un percorso per tutto il team o l'inserimento di un neoassunto.</p>
<a class="og-btn og-btn-blue" href="{S}/aziende/">Richiedi una proposta</a></div></div>''')

docenti = sec(f'''<div class="og-wrap og-sec"><div class="og-head"><div style="display:flex;flex-direction:column;gap:8px;max-width:760px"><span class="og-kicker">I docenti</span><h2 class="og-h2">Impari da chi lo fa ogni giorno</h2><p style="color:#5B6573">Ogni corso è tenuto da un professionista che lavora sul campo nella sua specialità.</p></div>{arrows('docenti')}</div>
<div class="og-track" id="og-car-docenti">''' + ''.join(f'<figure class="og-teacher"><img src="{img("docente-" + f + ".jpg")}" alt="{n}" loading="lazy" width="210" height="230"><figcaption><strong>{n}</strong><span>{c}</span></figcaption></figure>' for f, n, c in DOCENTI) + '</div></div>')

test = sec('''<div class="og-wrap og-sec"><div class="og-head"><h2 class="og-h2">Cosa dicono i colleghi</h2><div class="og-rating"><span class="og-stars" aria-hidden="true">★★★★★</span><span><strong>4,7 su 5</strong> <span style="color:#5B6573">· 67 recensioni dei corsisti</span></span></div></div>
<div class="og-grid3">''' + ''.join(f'<figure class="og-card og-test"><span class="og-stars" role="img" aria-label="5 stelle su 5">★★★★★</span><blockquote>“{t}”</blockquote><figcaption><span class="og-ini" aria-hidden="true">{i}</span><span><strong>{n}</strong><small>{c}</small></span></figcaption></figure>' for i, n, c, t in TEST) + '</div></div>')

about = sec(f'''<div class="og-wrap og-sec"><section class="og-about"><div class="og-about-img"><img src="{img('andrea-chi-sono.webp')}" alt="Andrea Astarita" loading="lazy" width="333" height="320"></div>
<div class="og-card og-about-txt"><span class="og-kicker">Chi sono</span><h2>Andrea Astarita, optometrista</h2>
<p>Optometrista in clinica oculistica e docente di Clinica Optometrica. Master in Visione e Postura e in Visual Training, specializzazione in calcolo IOL al Barraquer. Nel 2019 ho fondato Optometria Giovane per portare in negozio quello che vedo ogni giorno in clinica.</p>
<a href="{S}/chi-sono/" style="font-weight:700">La mia storia →</a></div></section></div>''')

faq = sec('<div class="og-wrap og-sec"><section class="og-faq"><h2 class="og-h2">Domande frequenti</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ) + '</section></div>')

footer = sec(f'''<footer class="og-foot"><div class="og-wrap og-foot-grid">
<div class="og-foot-col" style="gap:16px"><img src="{img('logo-white.png')}" alt="Optometria Giovane" width="195" height="40"><p style="line-height:1.6">L'optometria che ti serve davvero in centro ottico. Formazione online per ottici e optometristi dal 2019.</p></div>
<div class="og-foot-col"><strong>FORMAZIONE</strong><a href="{S}/corsi-di-optometria/">Corsi online</a><a href="{S}/negozio/?s=webinar&amp;post_type=product">Webinar</a><a href="{S}/blog/">Blog</a></div>
<div class="og-foot-col"><strong>PER I PROFESSIONISTI</strong><a href="{S}/aziende/">Formazione per il centro ottico</a><a href="{S}/chi-sono/">Chi sono</a><a href="{S}/contatti/">Contatti</a></div>
<div class="og-foot-col"><strong>NEWSLETTER GRATUITA</strong><p style="line-height:1.5">Il caso del lunedì e le news del giovedì nella tua email.</p><a class="og-btn og-btn-blue" href="{S}/newsletter/">Iscriviti gratis</a>
<a href="https://www.instagram.com/optometria_giovane/">Instagram @optometria_giovane</a><a href="https://www.linkedin.com/company/79716202/">LinkedIn Optometria Giovane</a><a href="mailto:optometria.giovane@gmail.com">optometria.giovane@gmail.com</a></div>
</div><div class="og-wrap og-foot-bottom"><span>© Optometria Giovane · Andrea Astarita · Via della Pergola 1, Milano · P.IVA IT11532780969</span>
<span><a href="{S}/privacy-policy/">Privacy e cookie</a> · <a href="{S}/termini-e-condizioni/">Termini e condizioni</a> · <a href="{S}/eliminazione-account/">Rimborsi e account</a></span></div></footer>''')

script = '''<script>(function(){function up(t){var p=document.querySelector('[data-og-car="'+t.id.replace('og-car-','')+'"][data-dir="-1"]'),n=document.querySelector('[data-og-car="'+t.id.replace('og-car-','')+'"][data-dir="1"]');if(!p||!n)return;p.disabled=t.scrollLeft<5;n.disabled=t.scrollLeft+t.clientWidth>=t.scrollWidth-5}
document.querySelectorAll('.og-track').forEach(function(t){up(t);t.addEventListener('scroll',function(){up(t)},{passive:true});window.addEventListener('resize',function(){up(t)})});
document.querySelectorAll('.og-arrow').forEach(function(b){b.addEventListener('click',function(){var t=document.getElementById('og-car-'+b.getAttribute('data-og-car'));if(!t)return;var c=t.firstElementChild;var step=c?c.getBoundingClientRect().width+20:300;t.scrollBy({left:step*parseInt(b.getAttribute('data-dir'),10),behavior:'smooth'})})})})();</script>'''

style = open(os.path.join(QUI, 'style.html'), encoding='utf-8').read()
parti = {
 'nav': style + nav, 'hero': hero, 'gift': gift + gift_form_css, 'stats': stats, 'corsi': corsi, 'centro': centro,
 'docenti': docenti, 'test': test, 'about': about, 'faq': faq, 'footer': footer + script,
}
json.dump(parti, open(os.path.join(QUI, 'parti.json'), 'w', encoding='utf-8'), ensure_ascii=False)
if LOCAL:
    form = '<div class="og"><div class="og-giftform"><form><p><label>Email<br><input type="email" placeholder="nome@email.it"></label></p><p><input type="submit" value="Voglio la scheda gratis"></p></form></div></div>'
    body = parti['nav'] + parti['hero'] + ('<style>.pv{display:grid;grid-template-columns:2fr 1fr;gap:20px}@media(max-width:767px){.pv{grid-template-columns:1fr}}</style><div class="og-wrap og-sec pv"><div>' + parti['gift'] + form + '</div><div>' + parti['stats'] + '</div></div>') \
        + ''.join(parti[k] for k in ['corsi', 'centro', 'docenti', 'test', 'about', 'faq', 'footer'])
    open(os.path.join(QUI, 'anteprima.html'), 'w', encoding='utf-8').write('<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0">' + body + '</body></html>')
print('ok', {k: len(v) for k, v in parti.items()})
