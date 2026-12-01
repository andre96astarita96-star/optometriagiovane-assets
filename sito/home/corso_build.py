import json, re
exec(open('pagine.py',encoding='utf-8').read().split('# ------------------------------------------------------------------ CORSI ONLINE')[0])
PA=json.load(open('parti.json',encoding='utf-8'))
nav=PA['nav']; foot=PA['footer']
# per slug corso: illustrazione
SLUG_ILL={'ortocheratologia':'orto','sclerali':'scler','rgp':'lac','multifocali':'lac','lenti-a-contatto-morbide':'lac','lenti-progressive':'prog','visual-training':'vt',
 'binoculare':'bino','pediatrica':'ped','astigmatismo':'astig','dominanza':'domin','lampada':'lampada','topografia':'topo','vendita':'sales','lavoro':'lavoro','webinar':'esame','esame-visivo':'esame'}
LIVJS={k:{'bg':v[0],'ink':v[1]} for k,v in LIV.items()}
LIVJS['Webinar']={'bg':'linear-gradient(135deg,#22364A,#0B0D12)','ink':'#7FD0F5'}
FOTOJS={n:img('docente-'+f+'.jpg') for n,f in FOTO.items()}
js='''/* Optometria Giovane: nuova grafica delle pagine dei corsi (menu, footer, testata colorata per livello, docente, rate) */
(function(){if(!document.body.classList.contains('single-courses'))return;
var NAV=%s,FOOT=%s,ILL=%s,LIV=%s,FOTO=%s,MAP=%s;
function el(h){var d=document.createElement('div');d.innerHTML=h;return d}
document.body.insertBefore(el(NAV),document.body.firstChild);
var wrap=document.querySelector('.tutor-wrap.tutor-page-wrap');var f=el('<div style="height:72px"></div>'+FOOT);if(wrap&&wrap.parentNode)wrap.parentNode.insertBefore(f,wrap.nextSibling);else document.body.appendChild(f);
var t=document.querySelector('.tutor-course-details-title');var head=document.querySelector('.tutor-course-details-header');if(!t||!head)return;
var title=t.textContent.trim();var m=title.match(/^(Base|Masterclass|Avanzato|Webinar)\\s*[|:]\\s*(.+)$/i);var liv=m?m[1].charAt(0).toUpperCase()+m[1].slice(1).toLowerCase():'Masterclass';if(m)t.textContent=m[2];
var L=LIV[liv]||LIV.Masterclass;head.style.setProperty('--og-liv',L.bg);head.style.setProperty('--og-ink',L.ink);
var k=document.createElement('span');k.className='og-c-kick';k.textContent=liv==='Webinar'?'Webinar registrato':liv+' · Corso online con attestato';head.insertBefore(k,head.firstChild);
var slug=location.pathname;var ill='esame';for(var s in MAP){if(slug.indexOf(s)>-1){ill=MAP[s];break}}
head.insertAdjacentHTML('beforeend','<svg class="og-c-ill" viewBox="0 0 120 80" fill="none" stroke="'+L.ink+'" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+ILL[ill]+'</svg>');
var price=document.querySelector('.tutor-course-sidebar-card-pricing');if(price){var a=price.querySelector('.amount bdi, .amount');var v=a?parseFloat(a.textContent.replace(/[^0-9,]/g,'').replace(',','.')):0;
if(v>0){var r=Math.ceil(v*100/3)/100;price.insertAdjacentHTML('afterend','<span class="og-c-rate">oppure <b>3 rate da '+r.toFixed(2).replace('.',',').replace(',00','')+' €</b> senza interessi con Klarna o PayPal</span>')}}
var btn=document.querySelector('.tutor-sidebar-card .tutor-card-body form, .tutor-sidebar-card .tutor-card-body .tutor-btn');if(btn&&!document.querySelector('.og-c-trust'))btn.insertAdjacentHTML('afterend','<ul class="og-c-trust"><li>Accesso a vita alle lezioni</li><li>Attestato di frequenza finale</li><li>Da computer, tablet e telefono</li></ul>');
var top=document.querySelector('.tutor-course-details-top');var by=top&&top.textContent.match(/di\\s+([A-ZÀ-Ü][\\wÀ-ü']+(?:\\s+(?:Di|De|Del|Della)?\\s*[A-ZÀ-Ü][\\wÀ-ü']+)+)/);
var side=document.querySelector('.tutor-single-course-sidebar');if(by&&side){var n=by[1].replace(/\\s+e\\s+.*/,'').trim();var nm=Object.keys(FOTO).filter(function(x){return n.indexOf(x)>-1||x.indexOf(n)>-1})[0];
if(nm)side.insertAdjacentHTML('beforeend','<div class="og-c-doc"><img src="'+FOTO[nm]+'" alt="'+nm+'" width="64" height="64"><div><small>Il docente</small><strong>'+nm+'</strong></div></div>')}
})();'''%(json.dumps(nav,ensure_ascii=False),json.dumps(foot,ensure_ascii=False),json.dumps(ILL),json.dumps(LIVJS),json.dumps(FOTOJS),json.dumps(SLUG_ILL))
open('corso.js','w',encoding='utf-8').write(js)
print(len(js))
