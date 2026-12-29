(function(){
 var v=document.getElementById('sl-v3');if(!v)return;
 var sw=document.getElementById('sl-sw'),hud=document.getElementById('sl-hud'),mg=document.getElementById('sl-eyemag');
 sw.addEventListener('click',function(){var b=v.classList.toggle('big');sw.textContent=b?'Mostra la lampada':"Ingrandisci l'oculare"});
 var FN={w:'Luce bianca',cob:'Blu cobalto',g:'Verde (aneritro)'};
 function nm(x){return x.toFixed(2).replace('.',',')}
 function hd(S){if(!S)return;var m=S.m==1?'10x':(S.m==1.6?'16x':'25x');mg.textContent=m;
  var b=document.querySelector('#ogsl .tb button.on,#ogsl .tb button[aria-pressed="true"]');
  hud.innerHTML='<b>'+(b?b.textContent:'Impostazione libera')+'</b>Fessura '+nm(+S.w)+' mm<br>Altezza '+(+S.h).toString().replace('.',',')+' mm<br>Angolo '+Math.round(S.a)+'°<br>Ingrandimento '+m+'<br>'+(FN[S.f]||'')+(S.dif?' · diffusore':'')}
 window.og3dHud=hd;
 import('https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js').then(function(T){
  var api=og3dInit(T,document.getElementById('sl-3d'));var up=api.update;api.update=function(S){up(S);hd(S)};window.og3d=api;api.update(window._ogS);
 }).catch(function(e){console.warn('og3d',e);v.classList.add('no3d','big')});
})();
