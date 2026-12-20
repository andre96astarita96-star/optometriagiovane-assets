

/* Laboratorio Virtuale: regalo in cambio dell'iscrizione + corso per migliorare (strumenti liberi) + invito all'uscita */
add_action( 'wp_footer', function () {
	if ( ! is_page() ) { return; }
	$p = get_queried_object();
	if ( ! $p ) { return; }
	$is_index = ( (int) $p->ID === 13291 );
	$is_tool  = ( isset( $p->post_parent ) && (int) $p->post_parent === 13291 );
	if ( ! $is_index && ! $is_tool ) { return; }
	if ( $is_tool && function_exists( 'oglab_gated_slugs' ) && in_array( $p->post_name, oglab_gated_slugs(), true ) ) { return; }
	$slug = $is_index ? '' : $p->post_name;
	?>
<div id="oglab-gift-form" hidden><?php echo do_shortcode( '[sibwp_form id=1]' ); ?></div>
<div id="oglab-pop" hidden role="dialog" aria-modal="true" aria-labelledby="oglab-pop-t">
 <div class="ogp-card">
  <button type="button" class="ogp-x" aria-label="Chiudi">&times;</button>
  <p class="ogp-k">Prima di andare</p>
  <h3 id="oglab-pop-t">La scheda d'esame visivo, gratis</h3>
  <p class="ogp-s">Due pagine da stampare e usare in centro ottico, dall'anamnesi alla prescrizione. Ti arriva con l'iscrizione alla newsletter, insieme a un approfondimento clinico ogni settimana.</p>
  <div class="ogp-slot"></div>
 </div>
</div>
<style>
.oglab2{margin:24px 0 0;display:grid;gap:16px;font-family:"Plus Jakarta Sans",system-ui,sans-serif;color:#0f1214}
.oglab2 *{box-sizing:border-box}
.oglab2 .c{border-radius:16px;padding:22px 24px}
.oglab2 .gift{background:#0f1214;color:#fff}
.oglab2 .k{font-size:12px;font-weight:800;letter-spacing:.1em;margin:0 0 6px;text-transform:uppercase}
.oglab2 .gift .k{color:#5cc3f0}
.oglab2 .gift h3{font-size:22px!important;line-height:1.25!important;margin:0 0 8px!important;color:#fff!important;font-weight:800!important}
.oglab2 .gift p{font-size:15px;line-height:1.5;margin:0 0 14px;color:#dfe6ec}
.oglab2 .dl{display:none}
.oglab2.ok .slot{display:none}.oglab2.ok .dl{display:block}
.oglab2 .btn{display:inline-flex;align-items:center;min-height:46px;background:#1a9ad6;color:#fff!important;font-weight:800;font-size:15px;padding:12px 20px;border-radius:10px;text-decoration:none!important;text-transform:none!important}
.oglab2 .btn:focus-visible{outline:3px solid #fff;outline-offset:2px}
.oglab2 .crs{background:#f2f9fd;border-left:5px solid #1a9ad6}
.oglab2 .crs .k{color:#0c7fb8}
.oglab2 .crs h4{font-size:19px!important;line-height:1.3!important;margin:0 0 8px!important;color:#0f1214!important;font-weight:800!important}
.oglab2 .crs p{font-size:15px;line-height:1.5;margin:0 0 14px;color:#33404a}
.oglab2 .crs .btn{background:#0f1214}
.oglab2 .crs .btn:focus-visible{outline:3px solid #1a9ad6}
.oglab2 .gift input[type=text],.oglab2 .gift input[type=email],.oglab2 .gift select,#oglab-pop input[type=text],#oglab-pop input[type=email],#oglab-pop select{width:100%;font:inherit;font-size:16px;padding:10px 12px;min-height:46px;border:1.5px solid #d9e2e8;border-radius:10px;background:#fff;color:#0f1214}
.oglab2 .gift label,.oglab2 .gift p,.oglab2 .gift span{color:#dfe6ec}
.oglab2 .gift a{color:#5cc3f0}
.oglab2 .gift input[type=checkbox],#oglab-pop input[type=checkbox]{width:20px;height:20px;margin:0 8px 0 0;vertical-align:middle;accent-color:#1a9ad6}
.oglab2 .gift input[type=submit],.oglab2 .gift .sib-default-btn,#oglab-pop input[type=submit],#oglab-pop .sib-default-btn{width:100%!important;margin-top:12px;font:inherit;font-weight:800;font-size:16px;min-height:48px;border:0!important;border-radius:10px!important;background:#1a9ad6!important;color:#fff!important;cursor:pointer;text-transform:none!important}
.oglab2 .gift .sib-alert-message,#oglab-pop .sib-alert-message{padding:10px 12px;border-radius:10px;font-size:14px;margin-top:10px}
#oglab-pop{position:fixed;inset:0;z-index:999998;background:rgba(15,18,20,.6);display:flex;align-items:center;justify-content:center;padding:16px;overflow:auto;font-family:"Plus Jakarta Sans",system-ui,sans-serif}
#oglab-pop[hidden]{display:none!important}
#oglab-pop .ogp-card{background:#fff;color:#0f1214;max-width:440px;width:100%;border-radius:18px;padding:26px 24px;position:relative;margin:auto;box-shadow:0 20px 60px rgba(0,0,0,.35)}
#oglab-pop .ogp-x{position:absolute;top:8px;right:10px;width:40px;height:40px;border:0;background:none!important;font-size:26px;line-height:1;color:#5b6670!important;cursor:pointer;box-shadow:none!important}
#oglab-pop .ogp-k{margin:0 0 6px;font-size:12px;font-weight:800;letter-spacing:.1em;color:#0c7fb8;text-transform:uppercase}
#oglab-pop h3{font-size:22px!important;line-height:1.25!important;margin:0 0 8px!important;color:#0f1214!important;font-weight:800!important}
#oglab-pop .ogp-s{font-size:15px;line-height:1.5;margin:0 0 14px;color:#5b6670}
</style>
<script>
(function(){
 var SLUG=<?php echo wp_json_encode( $slug ); ?>;
 var LOGGED=<?php echo is_user_logged_in() ? 1 : 0; ?>;
 var U='https://www.optometriagiovane.it/wp-content/uploads/';
 var SCHEDA={t:'La scheda d\'esame visivo, gratis',d:'Due pagine da stampare e usare in centro ottico, dall\'anamnesi alla prescrizione.',u:U+'2026/11/Scheda-esame-visivo-Optometria-Giovane.pdf'};
 var GIFT={
  'rapporto-ac-a':{t:'Rapporto AC/A: valori, metodo e cosa fare',d:'I due metodi con esempi, i valori di riferimento, come si interpreta e quando inviare all\'oculista. Una pagina da tenere in centro ottico.',u:U+'2026/12/regalo-rapporto-ac-a-optometria-giovane.pdf'}
 };
 var B='https://www.optometriagiovane.it/courses/';
 var LIFE='Accesso a vita: lo segui quando vuoi.';
 var CRS={
  'occhiale-lente-a-contatto':['Vuoi applicare le lenti morbide con sicurezza, dalla prima prova al controllo?','Base | Lenti a contatto morbide','lenti-a-contatto-morbide-corso-base/',LIFE],
  'ricetta-trasposta':['Vuoi prescrivere il cilindro con sicurezza, anche nei casi difficili?','Base | La prescrizione dell\'astigmatismo','la-prescrizione-dellastigmatismo-corso-masterclass-con-attestato-finale/',LIFE],
  'equivalente-sferico':['Quando basta l\'equivalente sferico e quando serve il cilindro pieno?','Base | La prescrizione dell\'astigmatismo','la-prescrizione-dellastigmatismo-corso-masterclass-con-attestato-finale/',LIFE],
  'addizione-da-vicino':['Vuoi trovare l\'addizione giusta al primo colpo, anche per il PC?','Webinar | L\'addizione perfetta','laddizione-perfetta-webinar/',LIFE],
  'cheratometria':['Vuoi leggere tutta la cornea, non solo due meridiani?','Base | Topografia corneale','topografia-corneale/',LIFE],
  'lars':['Le toriche ruotano? Vuoi sceglierle e adattarle senza andare per tentativi?','Base | Lenti a contatto morbide','lenti-a-contatto-morbide-corso-base/',LIFE],
  'lente-lacrimale-rgp':['Vuoi applicare le lenti rigide partendo dalla lente lacrimale?','Base | Lenti a contatto RGP','lenti-a-contatto-rgp-corso-base/',LIFE],
  'regola-di-prentice':['Vuoi evitare il prisma indotto nelle progressive e nelle anisometropie?','Masterclass | Lenti progressive','lenti-progressive-corso-masterclass-con-attestato-finale-di-andrea-astarita/',LIFE],
  'acuita-visiva':['Vuoi un esame visivo completo, dall\'anamnesi alla prescrizione?','Masterclass | Esame visivo completo','masterclass-esame-visivo-completo-dallanamnesi-alla-prescrizione/','Prezzo di lancio fino al 31 gennaio.'],
  'rapporto-ac-a':['Vuoi inserire AC/A, forie e vergenze nel tuo esame visivo, in ordine e senza saltare passaggi?','Masterclass | Esame visivo completo','masterclass-esame-visivo-completo-dallanamnesi-alla-prescrizione/','Prezzo di lancio fino al 31 gennaio.']
 };
 function ev(n,p){window.dataLayer=window.dataLayer||[];p=p||{};p.event=n;window.dataLayer.push(p)}
 function isSub(){if(document.cookie.indexOf('og_lab=1')>-1)return true;try{return localStorage.getItem('og_lab')==='1'}catch(e){return false}}
 function markSub(){try{localStorage.setItem('og_lab','1')}catch(e){}document.cookie='og_lab=1; path=/; max-age=31536000; SameSite=Lax'}
 var form=document.getElementById('oglab-gift-form'), box=null, slot=null, pop=document.getElementById('oglab-pop'), where='';
 function done(){markSub();if(box){box.classList.add('ok')}ev('generate_lead',{form_location:'virtual-lab/'+(where||SLUG||'index'),tool:SLUG||'index'});if(where==='popup'){setTimeout(function(){pop.hidden=true;park()},2500)}}
 if(form){var fired=false;new MutationObserver(function(){if(fired)return;if(form.querySelector('.sib-alert-message-success')){fired=true;done()}}).observe(form,{childList:true,subtree:true,attributes:true});form.hidden=false;form.style.display='none'}
 function park(){if(!form)return;if(slot&&!isSub()){slot.appendChild(form);form.style.display='block';where=SLUG}else{form.style.display='none';document.body.appendChild(form)}}
 /* Riquadro regalo + corso, sotto il risultato degli strumenti liberi */
 var sec=SLUG?(document.querySelector('section.out .w')||document.querySelector('section.in .w')):null;
 if(sec&&CRS[SLUG]){
  var old=document.querySelectorAll('.oglab-rec');for(var i=0;i<old.length;i++){old[i].remove()}
  var g=GIFT[SLUG]||SCHEDA,c=CRS[SLUG];
  var href=B+c[2]+'?utm_source=laboratorio&utm_medium=box&utm_campaign='+encodeURIComponent(SLUG);
  box=document.createElement('div');box.className='oglab2';
  box.innerHTML='<div class="c gift"><p class="k">Regalo gratuito</p><h3></h3><p class="gd"></p><div class="slot"></div><div class="dl"><a class="btn" target="_blank" rel="noopener" data-ev="lab_regalo_download">Scarica il PDF</a></div></div>'+
   '<div class="c crs"><p class="k">Per migliorare in questo</p><h4></h4><p><strong></strong> <span></span></p><a class="btn" data-ev="lab_corso_click">Scopri il corso</a></div>';
  box.querySelector('.gift h3').textContent=g.t;
  box.querySelector('.gift .gd').textContent=g.d+' Iscriviti alla newsletter di Optometria Giovane e scaricala subito: ogni settimana un approfondimento clinico, da collega a collega.';
  box.querySelector('.dl a').href=g.u;
  box.querySelector('.crs h4').textContent=c[0];box.querySelector('.crs strong').textContent=c[1];box.querySelector('.crs span').textContent=c[3];
  box.querySelector('.crs a').href=href;
  box.addEventListener('click',function(e){var a=e.target.closest('[data-ev]');if(a){ev(a.getAttribute('data-ev'),{tool:SLUG})}});
  sec.appendChild(box);slot=box.querySelector('.slot');
  if(isSub()){box.classList.add('ok')}
 }
 park();
 /* Invito all'uscita: una volta ogni 7 giorni, mai a chi e' gia' iscritto o collegato */
 if(!pop||!form||isSub()||LOGGED)return;
 var LAST='og_lab_pop',t=0;try{t=+localStorage.getItem(LAST)||0}catch(e){}
 if(Date.now()-t<7*864e5)return;
 var shown=false;
 function show(){if(shown||isSub())return;shown=true;try{localStorage.setItem(LAST,String(Date.now()))}catch(e){}pop.querySelector('.ogp-slot').appendChild(form);form.style.display='block';where='popup';pop.hidden=false;ev('lab_popup_view',{tool:SLUG||'index'})}
 function close(){pop.hidden=true;park()}
 pop.querySelector('.ogp-x').addEventListener('click',close);
 pop.addEventListener('click',function(e){if(e.target===pop)close()});
 document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!pop.hidden)close()});
 document.addEventListener('mouseout',function(e){if(!e.relatedTarget&&e.clientY<10)show()});
 setTimeout(function(){var top=window.scrollY;window.addEventListener('scroll',function s(){top=Math.max(top,window.scrollY);if(top-window.scrollY>300){show();window.removeEventListener('scroll',s)}},{passive:true})},40000);
})();
</script>
	<?php
}, 30 );
