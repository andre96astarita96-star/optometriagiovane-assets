{
const $=id=>document.getElementById('f-'+id);
const NS='http://www.w3.org/2000/svg';
const fmt=x=>Math.abs(x)<0.005?'0.00':(x>0?'+':'−')+Math.abs(x).toFixed(2);
const nx=a=>{a=((Math.round(a)%180)+180)%180;return a===0?180:a};
const rad=a=>a*Math.PI/180;
const num=v=>{const x=parseFloat(String(v).replace(',','.'));return isNaN(x)?null:x};
const rnd=(a,b,st)=>Math.round((a+Math.random()*(b-a))/st)*st;
const pick=a=>a[Math.floor(Math.random()*a.length)];
const toMinus=(s,c,a)=>c>0?{s:s+c,c:-c,a:nx(a+90)}:{s,c,a:nx(a)};
const rxTxt=r=>fmt(r.s)+(Math.abs(r.c)>=0.125?' '+fmt(r.c)+' × '+nx(r.a)+'°':'');
const vec=(s,c,a)=>({M:s+c/2,J0:-c/2*Math.cos(2*rad(a)),J45:-c/2*Math.sin(2*rad(a))});
let E={OD:{s:0,c:0,a:180,occ:false,jcc:false},OS:{s:0,c:0,a:180,occ:false,jcc:false}};
const P={OD:{s:0,c:0,a:180},OS:{s:0,c:0,a:180},age:30};
let act='OD',tab='av',jccMode='asse',jccPos=1,prevVA=null,busy=false;
const UX={OD:{cx:380,side:-1},OS:{cx:620,side:1}},CY=330;

// ---------- modello del paziente
function jv(th){return {J0:0.25*Math.cos(2*rad(th)),J45:0.25*Math.sin(2*rad(th))}}
function jccBase(eye){return jccMode==='asse'?E[eye].a+45:E[eye].a}
function resid(eye,extra,withJ){
 const t=P[eye],l=E[eye],rv=vec(t.s,t.c,t.a),lv=vec(l.s,l.c,l.a);
 let M=rv.M-lv.M-(extra||0),J0=rv.J0-lv.J0,J45=rv.J45-lv.J45;
 if(withJ?l.jcc:false){const j=jv(jccBase(eye)+(jccPos===2?90:0));J0-=j.J0;J45-=j.J45}
 return {M,J0,J45};
}
const accAvail=()=>Math.max(0,Math.min(2.5,(15-0.25*P.age)*0.35));
function blur(r,useAcc){let M=r.M;if(useAcc?M>0:false)M=Math.max(0,M-accAvail());return Math.abs(M)+Math.hypot(r.J0,r.J45)}
const logmar=b=>Math.min(1.3,Math.max(-0.1,0.42*Math.pow(b,0.8)-0.08));
const eyeVA=eye=>logmar(blur(resid(eye,0,true),true));
const vis=eye=>!E[eye].occ;
const visEyes=()=>['OD','OS'].filter(vis);
function curVA(){const v=visEyes();if(!v.length)return null;if(v.length===1)return eyeVA(v[0]);return Math.min(eyeVA('OD'),eyeVA('OS'))-0.04}
const ROWS=[1,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.1,0,-0.1];
const dec=l=>{const d=Math.pow(10,-l)*10;return (Math.round(d*10)/10).toString().replace('.',',')+'/10'};
const LET='CDEFHKNOPRSTUVZ';
const mkLet=()=>ROWS.map((l,i)=>Array.from({length:Math.min(6,2+i)},()=>LET[Math.floor(Math.random()*LET.length)]).join(' '));
let chartLetters=mkLet();

// ---------- disegno
function el(tag,at,par){const e=document.createElementNS(NS,tag);for(const k in at){const v=String(at[k]);if(v.indexOf('var(')===0?k!=='style':false)e.style.setProperty(k,v);else e.setAttribute(k,v)}if(par)par.appendChild(e);return e}
const svg=$('svg');
function txt(par,x,y,t,sz,col,w,anc,extra){const e=el('text',Object.assign({x,y,fill:col||'#333','font-size':sz||12,'font-weight':w||700,'text-anchor':anc||'middle','font-family':'Plus Jakarta Sans,Arial,sans-serif'},extra||{}),par);e.textContent=t;return e}
function knurl(par,cx,cy,r,n,fill){el('circle',{cx,cy,r,fill:fill||'url(#kn)',stroke:'#8e969d','stroke-width':1.5},par);for(let i=0;i<n;i++){const a=i*2*Math.PI/n;el('line',{x1:cx+Math.cos(a)*(r-7),y1:cy+Math.sin(a)*(r-7),x2:cx+Math.cos(a)*r,y2:cy+Math.sin(a)*r,stroke:'#9aa2a8','stroke-width':1.6},par)}}
function build(){
 svg.innerHTML='<defs>'+
 '<linearGradient id="bg2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef6f8"/><stop offset="1" stop-color="#d6e5ea"/></linearGradient>'+
 '<radialGradient id="sk" cx="50%" cy="40%" r="62%"><stop offset="0" style="stop-color:var(--sk1,#f0c9ab)"/><stop offset=".75" style="stop-color:var(--sk2,#e0ab8a)"/><stop offset="1" style="stop-color:var(--sk3,#c98e6e)"/></radialGradient>'+
 '<linearGradient id="bd2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfbfa"/><stop offset=".55" stop-color="#eceeee"/><stop offset="1" stop-color="#cfd4d7"/></linearGradient>'+
 '<linearGradient id="kn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#d3d8db"/><stop offset="1" stop-color="#a7afb4"/></linearGradient>'+
 '<linearGradient id="cr2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".35" stop-color="#aeb6bb"/><stop offset=".6" stop-color="#f2f4f5"/><stop offset="1" stop-color="#7d868c"/></linearGradient>'+
 '<radialGradient id="gl2" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#ffffff" stop-opacity=".28"/><stop offset=".5" stop-color="#9cc3d6" stop-opacity=".08"/><stop offset="1" stop-color="#1d3a48" stop-opacity=".35"/></radialGradient>'+
 '<radialGradient id="oc2" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#3b4248"/><stop offset="1" stop-color="#111416"/></radialGradient>'+
 '<filter id="sh2" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#1d2a33" flood-opacity=".35"/></filter>'+
 '<clipPath id="apOD"><circle cx="380" cy="330" r="56"/></clipPath><clipPath id="apOS"><circle cx="620" cy="330" r="56"/></clipPath>'+
 '</defs>';
 el('rect',{x:0,y:0,width:1000,height:700,fill:'url(#bg2)'},svg);
 // ---- paziente (illustrazione realistica)
 const D=svg.querySelector('defs');
 D.insertAdjacentHTML('beforeend','<filter id="b4" filterUnits="userSpaceOnUse" x="0" y="0" width="1000" height="700"><feGaussianBlur stdDeviation="4"/></filter><filter id="b10" filterUnits="userSpaceOnUse" x="0" y="0" width="1000" height="700"><feGaussianBlur stdDeviation="10"/></filter><filter id="b20" filterUnits="userSpaceOnUse" x="0" y="0" width="1000" height="700"><feGaussianBlur stdDeviation="20"/></filter><filter id="b2" filterUnits="userSpaceOnUse" x="0" y="0" width="1000" height="700"><feGaussianBlur stdDeviation="1.6"/></filter>'+
 '<filter id="skt" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.28  0 0 0 0 0.2  0 0 0 .09 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>'+
 '<radialGradient id="shd" cx="50%" cy="45%" r="55%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#3a1d10" stop-opacity=".45"/></radialGradient>'+
 '<radialGradient id="irs" cx="50%" cy="50%" r="50%"><stop offset="0" style="stop-color:var(--ir2,#c08a4a)"/><stop offset=".45" style="stop-color:var(--ir,#6b4426)"/><stop offset=".85" style="stop-color:var(--ir,#6b4426)"/><stop offset="1" stop-color="#1a120c"/></radialGradient>'+
 '<radialGradient id="scl" cx="50%" cy="45%" r="60%"><stop offset=".55" stop-color="#fbf7f2"/><stop offset="1" stop-color="#d9b8ac"/></radialGradient>'+
 '<linearGradient id="lip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a65d55"/><stop offset=".45" stop-color="#8e4a44"/><stop offset=".55" stop-color="#b8706a"/><stop offset="1" stop-color="#c98580"/></linearGradient>'+
 '<linearGradient id="hg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--h2,#5a3d28)"/><stop offset="1" style="stop-color:var(--h,#3a2618)"/></linearGradient>'+
 '<clipPath id="fc"><ellipse cx="500" cy="392" rx="246" ry="300"/></clipPath>');
 const f=el('g',{id:'f-face'},svg);
 el('path',{class:'hair',fill:'url(#hg)',d:'M168 430 Q140 110 500 62 Q860 110 832 430 Q850 610 780 700 L220 700 Q150 610 168 430Z'},f);
 el('path',{d:'M302 700 Q312 606 420 596 L580 596 Q688 606 698 700Z',fill:'var(--sk3,#c98e6e)'},f);
 el('path',{d:'M410 600 Q500 660 590 600 L590 640 Q500 690 410 640Z',fill:'#2a140a',opacity:.28,filter:'url(#b10)'},f);
 el('path',{class:'cloth',d:'M110 700 Q150 636 300 628 Q400 688 500 688 Q600 688 700 628 Q850 636 890 700Z'},f);
 el('path',{d:'M300 628 Q400 688 500 688 Q600 688 700 628',stroke:'#000',opacity:.18,'stroke-width':6,fill:'none',filter:'url(#b4)'},f);
 [[252,-1],[748,1]].forEach(([x,sd])=>{el('ellipse',{cx:x,cy:385,rx:31,ry:60,fill:'var(--sk2,#e0ab8a)'},f);el('path',{d:`M${x+sd*4} 350 Q${x+sd*16} 385 ${x+sd*2} 420`,stroke:'#7a4532','stroke-width':5,fill:'none',opacity:.35,filter:'url(#b2)'},f)});
 el('ellipse',{cx:500,cy:392,rx:246,ry:300,fill:'url(#sk)'},f);
 const fs=el('g',{'clip-path':'url(#fc)'},f);
 el('ellipse',{cx:500,cy:392,rx:246,ry:300,fill:'url(#shd)'},fs);
 el('ellipse',{cx:500,cy:392,rx:246,ry:300,fill:'#fff',filter:'url(#skt)'},fs);
 // zigomi, tempie, mandibola
 [[372,455],[628,455]].forEach(([x,y])=>el('ellipse',{cx:x,cy:y,rx:62,ry:34,fill:'#d9785f',opacity:.18,filter:'url(#b20)'},fs));
 [[330,420],[670,420]].forEach(([x,y])=>el('ellipse',{cx:x,cy:y,rx:40,ry:16,fill:'#fff',opacity:.18,filter:'url(#b10)'},fs));
 el('path',{d:'M270 520 Q320 650 500 690 Q680 650 730 520',stroke:'#5a2d1c','stroke-width':40,fill:'none',opacity:.18,filter:'url(#b20)'},fs);
 el('ellipse',{cx:500,cy:250,rx:150,ry:40,fill:'#fff',opacity:.14,filter:'url(#b20)'},fs);
 // orbite
 ['OD','OS'].forEach(k=>{const cx=UX[k].cx;el('ellipse',{cx,cy:CY-6,rx:78,ry:46,fill:'#6a3522',opacity:.22,filter:'url(#b10)'},fs)});
 // naso
 el('path',{d:'M486 330 Q476 420 452 478',stroke:'#6b3a26','stroke-width':16,fill:'none',opacity:.22,filter:'url(#b10)'},fs);
 el('path',{d:'M514 330 Q524 420 548 478',stroke:'#6b3a26','stroke-width':16,fill:'none',opacity:.14,filter:'url(#b10)'},fs);
 el('path',{d:'M500 340 L500 470',stroke:'#fff','stroke-width':12,opacity:.2,filter:'url(#b4)'},fs);
 el('path',{d:'M450 492 Q446 470 466 466 Q482 478 500 476 Q518 478 534 466 Q554 470 550 492 Q540 514 500 516 Q460 514 450 492Z',fill:'var(--sk2,#e0ab8a)'},fs);
 el('path',{d:'M454 494 Q462 506 478 505 M546 494 Q538 506 522 505',stroke:'#5a2a1a','stroke-width':3,fill:'none',opacity:.45,filter:'url(#b2)'},fs);
 el('ellipse',{cx:479,cy:503,rx:11,ry:5.5,fill:'#3a160c',opacity:.6,filter:'url(#b2)',transform:'rotate(12 479 503)'},fs);
 el('ellipse',{cx:521,cy:503,rx:11,ry:5.5,fill:'#3a160c',opacity:.6,filter:'url(#b2)',transform:'rotate(-12 521 503)'},fs);
 el('ellipse',{cx:500,cy:484,rx:17,ry:11,fill:'#fff',opacity:.28,filter:'url(#b4)'},fs);
 el('path',{d:'M462 522 Q500 534 538 522',stroke:'#5a2a1a','stroke-width':10,fill:'none',opacity:.18,filter:'url(#b4)'},fs);
 // pieghe naso-labiali e filtro
 el('path',{d:'M446 500 Q418 540 432 584 M554 500 Q582 540 568 584',stroke:'#6b3524','stroke-width':6,fill:'none',opacity:.2,filter:'url(#b4)'},fs);
 el('path',{class:'wr',d:'M440 506 Q412 548 428 592 M560 506 Q588 548 572 592',stroke:'#6b3524','stroke-width':2.5,fill:'none',opacity:0,filter:'url(#b2)'},fs);
 el('path',{d:'M492 522 L490 556 M508 522 L510 556',stroke:'#6b3524','stroke-width':4,opacity:.14,filter:'url(#b2)'},fs);
 // bocca
 el('path',{d:'M438 578 Q462 560 488 564 Q500 568 512 564 Q538 560 562 578 Q536 584 500 584 Q464 584 438 578Z',fill:'url(#lip)'},fs);
 el('path',{d:'M440 580 Q470 586 500 585 Q530 586 560 580 Q540 610 500 612 Q460 610 440 580Z',fill:'url(#lip)'},fs);
 el('path',{d:'M438 579 Q470 588 500 586 Q530 588 562 579',stroke:'#5a2520','stroke-width':3,fill:'none',opacity:.8},fs);
 el('ellipse',{cx:500,cy:597,rx:24,ry:5,fill:'#fff',opacity:.28,filter:'url(#b2)'},fs);
 el('path',{d:'M470 624 Q500 634 530 624',stroke:'#5a2a1a','stroke-width':12,fill:'none',opacity:.16,filter:'url(#b4)'},fs);
 [[436,578],[564,578]].forEach(([x,y])=>el('circle',{cx:x,cy:y,r:5,fill:'#5a2520',opacity:.35,filter:'url(#b2)'},fs));
 el('ellipse',{cx:500,cy:655,rx:46,ry:20,fill:'#fff',opacity:.12,filter:'url(#b10)'},fs);
 // frangia
 el('path',{class:'hair',fill:'url(#hg)',d:'M250 310 Q246 118 500 92 Q756 118 750 310 Q706 170 560 160 Q520 190 470 165 Q330 168 250 310Z'},f);
 const st=el('g',{opacity:.35},f);for(let i=0;i<26;i++){const x0=260+i*19,c=Math.sin(i*1.7)*30;el('path',{d:`M${x0} ${120+Math.abs(c)} Q${x0+c} ${200} ${x0+(i<13?-18:18)} ${250+Math.abs(c)*1.5}`,stroke:i%3?'#000':'#fff','stroke-width':1.5,fill:'none',opacity:i%3?.5:.35},st)}
 // occhi
 ['OD','OS'].forEach(k=>{const cx=UX[k].cx,g=el('g',{},f),sd=UX[k].side;
  el('path',{d:`M${cx-50} ${CY+2} Q${cx-10} ${CY-36} ${cx+50} ${CY-2} Q${cx+8} ${CY+30} ${cx-50} ${CY+2}Z`,fill:'url(#scl)'},g);
  el('ellipse',{cx:cx-sd*-44,cy:CY+1,rx:7,ry:5,fill:'#d98c86',opacity:.8},g);
  el('circle',{cx,cy:CY,r:20,fill:'url(#irs)'},g);
  const fib=el('g',{opacity:.35},g);for(let i=0;i<28;i++){const a=i*Math.PI/14;el('line',{x1:cx+Math.cos(a)*8,y1:CY+Math.sin(a)*8,x2:cx+Math.cos(a)*18,y2:CY+Math.sin(a)*18,stroke:i%2?'#000':'#fff','stroke-width':.8},fib)}
  el('circle',{cx,cy:CY,r:8,fill:'#070707'},g);
  el('path',{d:`M${cx-50} ${CY+2} Q${cx-10} ${CY-36} ${cx+50} ${CY-2} L${cx+50} ${CY-12} Q${cx-10} ${CY-46} ${cx-50} ${CY-6}Z`,fill:'#3b1d12',opacity:.35,filter:'url(#b2)'},g);
  el('circle',{cx:cx-7,cy:CY-8,r:4,fill:'#fff',opacity:.95},g);el('circle',{cx:cx+8,cy:CY+6,r:1.8,fill:'#fff',opacity:.7},g);
  el('path',{d:`M${cx-52} ${CY+2} Q${cx-10} ${CY-38} ${cx+52} ${CY-2}`,stroke:'#1d0f08','stroke-width':4.5,fill:'none','stroke-linecap':'round'},g);
  const lash=el('g',{},g);for(let i=0;i<11;i++){const t=.12+i*.08,x=cx-50+t*102,y=CY+2-Math.sin(t*Math.PI)*34+t*-4,dx=(t-.45)*14,L=6+Math.sin(t*Math.PI)*4;el('path',{d:`M${x} ${y} q${dx*.3} ${-L*.7} ${dx} ${-L}`,stroke:'#1d0f08','stroke-width':1.3,fill:'none','stroke-linecap':'round',opacity:.85},lash)}
  el('path',{d:`M${cx-48} ${CY+4} Q${cx+6} ${CY+32} ${cx+50} ${CY}`,stroke:'#7a3e2c','stroke-width':2,fill:'none',opacity:.55},g);
  el('path',{d:`M${cx-56} ${CY-22} Q${cx-6} ${CY-62} ${cx+58} ${CY-24}`,stroke:'#6b3524','stroke-width':3,fill:'none',opacity:.45,filter:'url(#b2)'},g);
  el('path',{d:`M${cx-44} ${CY+20} Q${cx} ${CY+38} ${cx+44} ${CY+18}`,stroke:'#6b3524','stroke-width':5,fill:'none',opacity:.15,filter:'url(#b4)'},g);
  el('path',{class:'lid rot',d:`M${cx-56} ${CY} Q${cx-10} ${CY-44} ${cx+56} ${CY-2} Q${cx} ${CY+36} ${cx-56} ${CY}Z`,fill:'var(--sk2,#e0ab8a)',style:`transform-origin:${cx}px ${CY-30}px;transform:scaleY(0);transition:transform .09s`},g);
  el('path',{d:`M${cx-66} ${CY-64} Q${cx-10} ${CY-92} ${cx+66} ${CY-70}`,class:'brow',stroke:'#3b2418','stroke-width':10,fill:'none','stroke-linecap':'round',opacity:.85,filter:'url(#b2)'},g);
 });
 // ---- forottero
 const ph=el('g',{filter:'url(#sh2)'},svg);
 ['OD','OS'].forEach(k=>{const {cx,side}=UX[k];
  const w=el('g',{id:'f-sw-'+k,class:'rot',style:`transform-origin:${cx+side*150}px ${CY}px`},ph);knurl(w,cx+side*150,CY,95,48);
  for(let i=0;i<12;i++){const a=i*Math.PI/6;el('circle',{cx:cx+side*150+Math.cos(a)*74,cy:CY+Math.sin(a)*74,r:3,fill:'#8e969d'},w)}
 });
 const body=el('g',{},ph);
 el('rect',{x:270,y:112,width:460,height:62,rx:24,fill:'url(#bd2)'},body);
 el('rect',{x:466,y:150,width:68,height:300,rx:22,fill:'url(#bd2)'},body);
 ['OD','OS'].forEach(k=>{const {cx,side}=UX[k];
  el('circle',{cx,cy:CY,r:132,fill:'url(#bd2)'},body);
  el('rect',{x:Math.min(cx,500),y:CY-95,width:Math.abs(500-cx),height:190,fill:'url(#bd2)'},body);
  el('circle',{cx,cy:CY+168,r:64,fill:'url(#bd2)'},body);
  el('circle',{cx:cx+side*112,cy:CY-150,r:58,fill:'url(#bd2)'},body);
  el('rect',{x:Math.min(cx,cx+side*112),y:CY-150,width:112,height:80,fill:'url(#bd2)'},body);
 });
 // dettagli centrali
 el('rect',{x:470,y:126,width:60,height:32,rx:5,fill:'#fff',stroke:'#9aa2a8'},ph);txt(ph,500,149,'64',18,'#111',800);txt(ph,500,121,'PD',10,'#7b858c',800);
 el('rect',{x:590,y:134,width:62,height:18,rx:9,fill:'#cfe9d2',stroke:'#7aa982'},ph);el('circle',{cx:621,cy:143,r:6,fill:'#5fbf6e'},ph);
 [282,718].forEach(x=>{el('rect',{x:x-14,y:122,width:28,height:42,rx:8,fill:'url(#kn)',stroke:'#9aa2a8'},ph)});
 el('circle',{cx:500,cy:300,r:27,fill:'url(#cr2)',stroke:'#7d868c'},ph);el('circle',{cx:500,cy:395,r:18,fill:'url(#kn)',stroke:'#9aa2a8'},ph);
 ['OD','OS'].forEach(k=>{const {cx,side}=UX[k],u=el('g',{},ph);
  // ruota sfera: finestrella
  el('rect',{x:cx+side*178-36,y:CY-19,width:72,height:38,rx:6,fill:'#fff',stroke:'#7d868c','stroke-width':1.5},u);
  txt(u,cx+side*178,CY+8,'0.00',19,'#111',800,'middle',{id:'f-sv-'+k});txt(u,cx+side*178,CY-25,'SFERA',9,'#7b858c',800);
  // anello dell'asse
  el('circle',{cx,cy:CY,r:100,fill:'#fff',stroke:'#b8bfc4','stroke-width':1.5},u);
  for(let d=0;d<360;d+=5){const a=rad(d),c=Math.cos(a),s=Math.sin(a),big=d%15===0,r1=big?88:92;el('line',{x1:cx+c*r1,y1:CY-s*r1,x2:cx+c*98,y2:CY-s*98,stroke:'#4a535a','stroke-width':big?1.4:.7},u)}
  for(let d=15;d<=360;d+=15){const a=rad(d),v=d>180?d-180:d;if(v%30!==0?(v!==15?v!==165:false):false)continue;txt(u,cx+Math.cos(a)*76,CY-Math.sin(a)*76+3.5,String(v),9,'#333',700)}
  el('circle',{id:'f-sel-'+k,cx,cy:CY,r:104,fill:'none',stroke:'#1a9ad6','stroke-width':5,class:'fade',opacity:0},u);
  el('circle',{cx,cy:CY,r:64,fill:'url(#cr2)',stroke:'#6d767c'},u);
  const ap=el('g',{'clip-path':`url(#ap${k})`},u);el('use',{href:'#f-face'},ap);el('circle',{cx,cy:CY,r:56,fill:'url(#gl2)'},ap);
  el('ellipse',{cx:cx-18,cy:CY-22,rx:20,ry:9,fill:'#fff',opacity:.35,transform:`rotate(-30 ${cx-18} ${CY-22})`},ap);
  const ax=el('g',{id:'f-ax-'+k,class:'rot fade',style:`transform-origin:${cx}px ${CY}px`},u);
  el('line',{x1:cx-62,y1:CY,x2:cx+62,y2:CY,stroke:'#ff8a2a','stroke-width':2,'stroke-dasharray':'5 4',opacity:.85},ax);
  el('polygon',{points:`${cx+66},${CY} ${cx+80},${CY-6} ${cx+80},${CY+6}`,fill:'#ff8a2a'},ax);el('polygon',{points:`${cx-66},${CY} ${cx-80},${CY-6} ${cx-80},${CY+6}`,fill:'#ff8a2a'},ax);
  const oc=el('g',{id:'f-oc-'+k,class:'fade',opacity:0},u);el('circle',{cx,cy:CY,r:57,fill:'url(#oc2)'},oc);txt(oc,cx,CY+6,'OCCLUSO',13,'#aab4bb',800);
  const jo=el('g',{id:'f-jo-'+k,class:'fade',opacity:0},u);const jr=el('g',{id:'f-jr-'+k,class:'rot',style:`transform-origin:${cx}px ${CY}px`},jo);
  el('circle',{cx,cy:CY,r:50,fill:'none',stroke:'#16191c','stroke-width':16},jr);el('rect',{x:cx-4,y:CY-104,width:8,height:46,rx:4,fill:'#16191c'},jr);
  [0,180].forEach(d=>{const a=rad(d);el('circle',{cx:cx+Math.cos(a)*50,cy:CY-Math.sin(a)*50,r:5.5,fill:'#e5484d'},jr)});
  [90,270].forEach(d=>{const a=rad(d);el('circle',{cx:cx+Math.cos(a)*50,cy:CY-Math.sin(a)*50,r:5.5,fill:'#fff'},jr)});
  txt(jo,cx,CY+44,'',11,'#fff',800,'middle',{id:'f-jt-'+k});
  // ruota del cilindro
  const cw=el('g',{id:'f-cw-'+k,class:'rot',style:`transform-origin:${cx}px ${CY+168}px`},u);knurl(cw,cx,CY+168,50,40);
  el('circle',{cx,cy:CY+168,r:34,fill:'#fff',stroke:'#9aa2a8'},u);txt(u,cx,CY+174,'0.00',17,'#111',800,'middle',{id:'f-cv-'+k});txt(u,cx,CY+156,'CIL',9,'#7b858c',800);
  // manopola dell'asse
  const axk=el('g',{id:'f-ak-'+k,class:'rot',style:`transform-origin:${cx-side*92}px ${CY+128}px`},u);knurl(axk,cx-side*92,CY+128,24,18);el('line',{x1:cx-side*92,y1:CY+110,x2:cx-side*92,y2:CY+120,stroke:'#1a9ad6','stroke-width':3,'stroke-linecap':'round'},axk);
  el('rect',{x:cx-27,y:CY-128,width:54,height:22,rx:11,fill:'#16191c'},u);txt(u,cx,CY-112,'180°',13,'#fff',800,'middle',{id:'f-av-'+k});
  // quadrante accessori
  const ac=el('g',{},u),ax2=cx+side*112,ay=CY-150;
  el('circle',{cx:ax2,cy:ay,r:46,fill:'#fff',stroke:'#9aa2a8'},ac);
  [['O',90],['OC',50],['R',130],['PH',170],['RL',10],['GL',210],['+.12',330],['P',260]].forEach(([t,d])=>{const a=rad(d);txt(ac,ax2+Math.cos(a)*35,ay-Math.sin(a)*35+3.5,t,9,'#333',800)});
  el('circle',{cx:ax2,cy:ay,r:20,fill:'url(#cr2)',stroke:'#7d868c'},ac);txt(ac,ax2,ay+5,'O',13,'#111',800,'middle',{id:'f-acv-'+k});
  // etichetta occhio
  el('rect',{x:cx+side*170-26,y:CY+196,width:52,height:24,rx:12,fill:'#16191c',id:'f-lb-'+k},u);txt(u,cx+side*170,CY+213,k,13,'#fff',800);
  // zone cliccabili
  const hot=(at,fn,title)=>{const h=el('g',{class:'hot'},svg);at(h);const t=el('title',{},h);t.textContent=title;h.addEventListener('click',e=>{e.stopPropagation();fn(e)});return h};
  const hs=cx+side*150;
  hot(h=>{el('path',{d:`M${hs-95} ${CY} A95 95 0 0 1 ${hs+95} ${CY}Z`,fill:'transparent'},h);txt(h,hs+side*64,CY-50,'+',22,'#1a9ad6',900)},()=>chg(k,'s',0.25),'Sfera +0,25');
  hot(h=>{el('path',{d:`M${hs-95} ${CY} A95 95 0 0 0 ${hs+95} ${CY}Z`,fill:'transparent'},h);txt(h,hs+side*64,CY+66,'−',24,'#1a9ad6',900)},()=>chg(k,'s',-0.25),'Sfera −0,25');
  hot(h=>{el('path',{d:`M${cx} ${CY+118} A50 50 0 0 0 ${cx} ${CY+218}Z`,fill:'transparent'},h);txt(h,cx-42,CY+174,'−',20,'#1a9ad6',900)},()=>chg(k,'c',-0.25),'Cilindro −0,25');
  hot(h=>{el('path',{d:`M${cx} ${CY+118} A50 50 0 0 1 ${cx} ${CY+218}Z`,fill:'transparent'},h);txt(h,cx+42,CY+174,'+',20,'#1a9ad6',900)},()=>chg(k,'c',0.25),'Cilindro +0,25');
  hot(h=>{el('circle',{cx:cx-side*92,cy:CY+128,r:26,fill:'transparent'},h)},e=>{const r=svg.getBoundingClientRect(),x=(e.clientX-r.left)*1000/r.width;chg(k,'a',x<cx-side*92?5:-5)},'Asse ±5° (sinistra +, destra −)');
  hot(h=>{el('circle',{cx:ax2,cy:ay,r:46,fill:'transparent'},h)},()=>{act=k;E[k].occ=!E[k].occ;syncOpen();say('sys',k+(E[k].occ?' occluso':' aperto'));refresh()},'Occlusore');
  hot(h=>{el('circle',{cx,cy:CY,r:60,fill:'transparent'},h)},()=>{act=k;refresh()},'Seleziona '+k);
 });
}
function setRot(id,deg){const e=$(id);if(e)e.style.transform='rotate('+deg+'deg)'}
function setT(id,t){const e=$(id);if(e)e.textContent=t}
function updPh(){
 ['OD','OS'].forEach(k=>{const l=E[k],{side}=UX[k],cyl=Math.abs(l.c)>=0.125;
  setRot('sw-'+k,-side*l.s*24);setT('sv-'+k,fmt(l.s));
  setRot('cw-'+k,l.c*60);setT('cv-'+k,cyl?fmt(l.c):'0.00');
  setRot('ax-'+k,-(l.a%180));$('ax-'+k).setAttribute('opacity',cyl?1:0);setT('av-'+k,nx(l.a)+'°');setRot('ak-'+k,-l.a*2);
  $('oc-'+k).setAttribute('opacity',l.occ?1:0);setT('acv-'+k,l.occ?'OC':'O');
  $('jo-'+k).setAttribute('opacity',(l.jcc?!l.occ:false)?1:0);setRot('jr-'+k,-(jccBase(k)%360)-(jccPos===2?90:0));setT('jt-'+k,l.jcc?'pos. '+jccPos:'');
  $('sel-'+k).setAttribute('opacity',act===k?1:0);$('lb-'+k).setAttribute('fill',act===k?'#1a9ad6':'#16191c');
 });
}
// ---------- vista del paziente
function bpx(b){return Math.min(7,b*2.4).toFixed(2)}
function renderView(){
 const v=$('view'),ve=visEyes();
 $('cap').textContent=ve.length===2?'OO':(ve.length?ve[0]:'nessun occhio aperto');
 if(!ve.length){v.innerHTML='<div style="color:#5b6670;font-weight:700;font-size:13px">Buio: entrambi gli occhi occlusi</div>';return}
 const bOf=k=>blur(resid(k,0,true),true),b=Math.min(...ve.map(bOf));
 const sizes=[30,22,16,12.5,10,8,6.6],idx=[0,2,4,6,8,9,10];
 if(tab==='av'||tab==='jcc'){v.innerHTML='<div class="cv-scr">'+idx.map((r,i)=>'<div class="ln" style="font-size:'+sizes[i]+'px;filter:blur('+bpx(b)+'px)">'+chartLetters[r].slice(0,Math.min(chartLetters[r].length,i<2?5:11))+'</div>').join('')+((tab==='jcc'?E[act].jcc:false)?'<div style="position:absolute;right:8px;top:6px;font:800 11px sans-serif;color:#1a9ad6">POS. '+jccPos+'</div>':'')+'</div>'}
 else if(tab==='duo'){const r=ve.length===1?resid(ve[0],0,false):{M:0,J0:0,J45:0},br=Math.abs(r.M+0.25)+Math.hypot(r.J0,r.J45),bg=Math.abs(r.M-0.25)+Math.hypot(r.J0,r.J45);
  const col=(c,bb)=>'<div style="background:'+c+'"><span style="filter:blur('+bpx(bb)+'px)">E C O</span><span style="filter:blur('+bpx(bb)+'px);font-size:15px">Z H N T</span></div>';
  v.innerHTML='<div class="cv-scr" style="padding:0"><div class="cv-duo">'+col('#d8382c',br)+col('#2f9e4a',bg)+'</div></div>'}
 else if(tab==='cl'){const k=ve[0],r=resid(k,0,false),C=2*Math.hypot(r.J0,r.J45),ax=nx(0.5*Math.atan2(r.J45,r.J0)*180/Math.PI),dk=90-ax;
  let s='<svg viewBox="-100 -100 200 200" style="height:92%">';for(let h=1;h<=6;h++){const ang=90-30*h,d=Math.abs(Math.cos(rad(2*(ang-dk)))),w=C<0.2?2.4:1.4+Math.min(3.5,C*2)*d*d,op=C<0.2?.9:.35+.6*d*d;
   for(let i=-1;i<=1;i++){const off=i*5,dx=-Math.sin(rad(ang))*off,dy=-Math.cos(rad(ang))*off;s+='<line x1="'+(Math.cos(rad(ang))*28+dx)+'" y1="'+(-Math.sin(rad(ang))*28+dy)+'" x2="'+(Math.cos(rad(ang))*80+dx)+'" y2="'+(-Math.sin(rad(ang))*80+dy)+'" stroke="#111" stroke-width="'+w.toFixed(2)+'" opacity="'+op.toFixed(2)+'"/><line x1="'+(-Math.cos(rad(ang))*28+dx)+'" y1="'+(Math.sin(rad(ang))*28+dy)+'" x2="'+(-Math.cos(rad(ang))*80+dx)+'" y2="'+(Math.sin(rad(ang))*80+dy)+'" stroke="#111" stroke-width="'+w.toFixed(2)+'" opacity="'+op.toFixed(2)+'"/>'}}
  for(let h=1;h<=12;h++){const a=rad(90-30*h);s+='<text x="'+(Math.cos(a)*92)+'" y="'+(-Math.sin(a)*92+4)+'" font-size="11" font-weight="700" text-anchor="middle" fill="#333">'+h+'</text>'}
  v.innerHTML='<div class="cv-scr">'+s+'</svg></div>'}
 else if(tab==='bal'){const b1=blur(resid('OD',0.75,false),false),b2=blur(resid('OS',0.75,false),false);
  const row=(bb,lab)=>'<div style="display:flex;align-items:center;gap:8px"><small style="font:700 9px sans-serif;color:#7b858c">'+lab+'</small><div class="ln" style="font-size:20px;filter:blur('+bpx(bb)+'px)">'+(chartLetters[5]||'E F P').slice(0,9)+'</div></div>';
  v.innerHTML='<div class="cv-scr">'+(ve.length===2?row(b1,'OD')+'<div style="height:12px"></div>'+row(b2,'OS'):row(bOf(ve[0]),ve[0]))+'</div>'}
}
// ---------- chat
const msgs=$('msgs');
function say(who,html){const d=document.createElement('div');d.className='m '+who;d.innerHTML=html;msgs.appendChild(d);msgs.scrollTop=msgs.scrollHeight;return d}
function ask(q,fn){if(busy)return;busy=true;say('me',q);const t=say('pt typing','…');setTimeout(()=>{t.remove();let r=fn();r=r.replace(/^([^A-Za-zÀ-ú<]*)([a-zà-ú])/,(m,a,b)=>a+b.toUpperCase());say('pt',r);busy=false},650+Math.random()*450)}
const eq=()=>pick(['Mi sembrano uguali.','Sono uguali, non vedo differenze.','Mah… uguali, direi.']);
const pre=()=>pick(['','Mmm… ','Allora… ','Direi ']);
const Q={
 av:[['Fino a che riga riesce a leggere?',()=>{const va=curVA();if(va===null)return 'Non vedo niente: ho tutti e due gli occhi coperti.';const best=ROWS.filter(l=>l>=va-0.001);const line=best.length?best[best.length-1]:null;return line===null?'Non riesco a leggere neanche la prima riga, è tutto sfocato.':pre()+'leggo fino alla riga dei <b>'+dec(line)+'</b>'+(va<line-0.05?', e qualche lettera della riga sotto.':'.')}],
  ['Va meglio adesso o prima?',()=>{const va=curVA();if(va===null)return 'Non vedo niente.';if(prevVA===null)return 'Non so… non ha ancora cambiato lente.';const d=prevVA-va;return Math.abs(d)<0.03?eq():(d>0?pre()+'adesso va <b>meglio</b>.':pre()+'andava <b>meglio prima</b>.')}]],
 duo:[['Le lettere sono più nitide sul rosso o sul verde?',()=>{const v=visEyes();if(v.length!==1)return v.length?'Vedo con tutti e due gli occhi… ne deve coprire uno.':'Non vedo niente.';const r=resid(v[0],0,false);return Math.abs(r.M)<0.13?eq():(r.M<0?pre()+'più nitide sul <b>rosso</b>.':pre()+'più nitide sul <b>verde</b>.')}]],
 cl:[['Ci sono linee più nere delle altre?',()=>{const v=visEyes();if(v.length!==1)return 'Con due occhi è difficile, ne copra uno.';const r=resid(v[0],0,false),C=2*Math.hypot(r.J0,r.J45);if(C<0.3)return pick(['No, mi sembrano tutte uguali.','Sono tutte uguali.']);const ax=nx(0.5*Math.atan2(r.J45,r.J0)*180/Math.PI);let h=Math.round(ax/30)%6;if(h===0)h=6;return pre()+'le più nere sono quelle tra le <b>'+h+' e le '+(h+6)+'</b>.'+(r.M>0.25?' <span style="color:#7b858c">(il paziente non è annebbiato: risposta poco affidabile)</span>':'')}]],
 jcc:[['Meglio la 1 o la 2?',()=>{const l=E[act];if(!l.jcc)return 'Non vedo nessuna differenza… ha messo il cilindro crociato?';const base=jccBase(act),r=resid(act,0,false);const b1=Math.hypot(r.J0-jv(base).J0,r.J45-jv(base).J45),b2=Math.hypot(r.J0-jv(base+90).J0,r.J45-jv(base+90).J45),d=b1-b2;
   return Math.abs(d)<0.06?eq():pre()+'meglio la <b>'+(d<0?'1':'2')+'</b>.'+(jccMode==='asse'?' <span style="color:#7b858c;font-size:12.5px">(asse negativo della pos. '+(d<0?'1':'2')+' a '+nx(d<0?base:base+90)+'°)</span>':'')},true]],
 bal:[['È più nitida la riga sopra (OD) o quella sotto (OS)?',()=>{if(visEyes().length!==2)return 'Vedo una riga sola: deve aprire tutti e due gli occhi.';const d=blur(resid('OD',0.75),false)-blur(resid('OS',0.75),false);return Math.abs(d)<0.1?eq():pre()+'è più nitida quella '+(d<0?'<b>sopra</b>.':'<b>sotto</b>.')}]]
};
function renderQs(){
 const q=$('qs');let h='<div class="lb">Chiedi al paziente</div>';
 (Q[tab]||[]).forEach((x,i)=>h+='<button type="button" data-q="'+i+'">'+x[0]+'</button>');
 h+='<div class="lb">Azioni</div>';
 if(tab==='jcc'){h+='<button class="act" type="button" data-a="jcc">'+(E[act].jcc?'Togli':'Inserisci')+' il cilindro crociato su '+act+'</button>';
  h+='<button class="act" type="button" data-a="flip">Gira il cilindro crociato (pos. '+(jccPos===1?2:1)+')</button>';
  h+='<button class="act" type="button" data-a="mode">Verifica: '+(jccMode==='asse'?'asse → passa al potere':'potere → passa all\'asse')+'</button>'}
 if(tab==='duo'||tab==='cl'||tab==='av')h+='<button class="act" type="button" data-a="occ">'+(visEyes().length===2?'Occludi '+(act==='OD'?'OS':'OD')+' (lavora su '+act+')':'Apri entrambi gli occhi')+'</button>';
 if(tab==='cl'||tab==='av')h+='<button class="act" type="button" data-a="fog">Annebbia '+act+' di +1,00</button>';
 if(tab==='bal')h+='<button class="act" type="button" data-a="open">Apri entrambi gli occhi</button>';
 q.innerHTML=h;
}
$('qs').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.dataset.q!=null){const x=Q[tab][+b.dataset.q];
  if(x[2]?(E[act].jcc?!busy:false):false){busy=true;say('me','Posizione 1…');jccPos=1;refresh();setTimeout(()=>{say('me','…o posizione 2?');jccPos=2;refresh();setTimeout(()=>{busy=false;ask('Quale delle due va meglio?',x[1])},700)},900)}
  else ask(x[0],x[1]);return}
 const a=b.dataset.a;
 if(a==='jcc'){const k=act;E[k].jcc=!E[k].jcc;if(E[k].jcc){E[k==='OD'?'OS':'OD'].jcc=false;jccPos=1}say('sys','Cilindro crociato '+(E[k].jcc?'inserito su ':'tolto da ')+k)}
 if(a==='flip'){if(!E[act].jcc){say('sys','Prima inserisci il cilindro crociato su '+act);return}jccPos=jccPos===1?2:1;say('sys','Cilindro crociato in posizione '+jccPos)}
 if(a==='mode'){jccMode=jccMode==='asse'?'potere':'asse';say('sys','Cilindro crociato: verifica del '+jccMode)}
 if(a==='occ'){if(visEyes().length===2){const o=act==='OD'?'OS':'OD';E[o].occ=true;E[act].occ=false;say('sys',o+' occluso')}else{E.OD.occ=E.OS.occ=false;say('sys','Entrambi gli occhi aperti')}syncOpen()}
 if(a==='fog'){chg(act,'s',1,true);say('sys',act+' annebbiato: sfera '+fmt(E[act].s));return}
 if(a==='open'){E.OD.occ=E.OS.occ=false;syncOpen();say('sys','Entrambi gli occhi aperti')}
 refresh();
});
document.querySelectorAll('#ogfr .cv-tabs button').forEach(b=>b.addEventListener('click',()=>{tab=b.dataset.t;document.querySelectorAll('#ogfr .cv-tabs button').forEach(x=>x.setAttribute('aria-pressed',x===b));
 const names={av:'Ottotipo',duo:'Rosso-verde',cl:'Quadrante astigmatico',jcc:'Ottotipo con cilindro crociato',bal:'Bilanciamento (prismi dissocianti, +0,75 OO)'};say('sys','Proietti: '+names[tab]);refresh()}));
// ---------- comandi
function chg(k,f,v,silent){act=k;const before=curVA(),l=E[k];
 if(f==='s')l.s=Math.max(-20,Math.min(20,Math.round((l.s+v)*4)/4));
 if(f==='c')l.c=Math.max(-6,Math.min(0,Math.round((l.c+v)*4)/4));
 if(f==='a')l.a=nx(l.a+v);
 prevVA=before;refresh()}
function ctlHtml(k){const l=E[k];return '<div class="cc'+(act===k?' on':'')+'" data-eye="'+k+'"><h3>'+k+' <span>'+rxTxt(l)+'</span></h3>'+
 '<div class="dl"><span>Sfera</span><div><button class="kk" data-e="'+k+'" data-f="s" data-v="-1">−1</button><button class="kk" data-e="'+k+'" data-f="s" data-v="-0.25">−</button><button class="kk" data-e="'+k+'" data-f="s" data-v="0.25">+</button><button class="kk" data-e="'+k+'" data-f="s" data-v="1">+1</button></div></div>'+
 '<div class="dl"><span>Cilindro</span><div><button class="kk" data-e="'+k+'" data-f="c" data-v="-0.25">−</button><button class="kk" data-e="'+k+'" data-f="c" data-v="0.25">+</button></div></div>'+
 '<div class="dl"><span>Asse</span><div><button class="kk" data-e="'+k+'" data-f="a" data-v="-5">−5°</button><button class="kk" data-e="'+k+'" data-f="a" data-v="-1">−1°</button><button class="kk" data-e="'+k+'" data-f="a" data-v="1">+1°</button><button class="kk" data-e="'+k+'" data-f="a" data-v="5">+5°</button></div></div>'+
 '<div class="dl"><span>Accessori</span><div><button class="kk" data-occ="'+k+'" aria-pressed="'+l.occ+'">Occlusore</button><button class="kk" data-jcc="'+k+'" aria-pressed="'+l.jcc+'">Cil. crociato</button></div></div></div>'}
$('eyes').addEventListener('click',e=>{const b=e.target.closest('button');if(!b){const c=e.target.closest('.cc');if(c){act=c.dataset.eye;refresh()}return}
 if(b.dataset.occ){const k=b.dataset.occ;act=k;E[k].occ=!E[k].occ;syncOpen();refresh();return}
 if(b.dataset.jcc){const k=b.dataset.jcc;act=k;E[k].jcc=!E[k].jcc;if(E[k].jcc){E[k==='OD'?'OS':'OD'].jcc=false;jccPos=1}refresh();return}
 if(b.dataset.e)chg(b.dataset.e,b.dataset.f,parseFloat(b.dataset.v))});
function syncOpen(){const o=E.OD.occ===E.OS.occ?(E.OD.occ?'':'OO'):(E.OD.occ?'OS':'OD');document.querySelectorAll('#ogfr [data-open]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.open===o))}
document.querySelectorAll('#ogfr [data-open]').forEach(b=>b.addEventListener('click',()=>{const o=b.dataset.open;E.OD.occ=o==='OS';E.OS.occ=o==='OD';if(o!=='OO')act=o;syncOpen();refresh()}));
function refresh(){updPh();renderView();renderQs();$('eyes').innerHTML=ctlHtml('OD')+ctlHtml('OS')}
// ---------- paziente
const LOOK=[{h:'#2e1d12',h2:'#5a3d28',sk:['#f3d3ba','#e2b092','#c89072'],ir:'#5a3820',ir2:'#b07a3e'},{h:'#141010',h2:'#3a2c24',sk:['#e8bf9c','#d29c78','#b07656'],ir:'#3a2416',ir2:'#8a5a2c'},{h:'#8a5a2c',h2:'#c08a4e',sk:['#f7dcc8','#eabda0','#d49e80'],ir:'#3f6a90',ir2:'#9cc0d8'},{h:'#0e0c0c',h2:'#2c2420',sk:['#a9775a','#8a5b42','#6a4430'],ir:'#2a180e',ir2:'#6e4626'},{h:'#4f3520',h2:'#7e5a3a',sk:['#f2cfb3','#dfab8c','#c48c6c'],ir:'#4d6b3e',ir2:'#a8b870'}];
function look(){const L=pick(LOOK),old=P.age>=50;svg.style.setProperty('--sk1',L.sk[0]);svg.style.setProperty('--sk2',L.sk[1]);svg.style.setProperty('--sk3',L.sk[2]);
 const hc=old?pick(['#9d9a95','#b9b6b1','#7f7b76']):L.h;svg.style.setProperty('--h',hc);svg.style.setProperty('--h2',old?'#d8d5d0':L.h2);svg.querySelectorAll('.brow').forEach(e=>e.setAttribute('stroke',old?'#7d7873':L.h));
 svg.style.setProperty('--ir',L.ir);svg.style.setProperty('--ir2',L.ir2);svg.querySelectorAll('.cloth').forEach(e=>e.setAttribute('fill',pick(['#2f4b62','#6b7f8e','#8b3e3e','#3f5e4a','#d9d4cc'])));
 svg.querySelectorAll('.wr').forEach(e=>e.setAttribute('opacity',old?.5:0))}
function rx(lvl){let s=rnd(-4.5,3,0.25),c=0,a=180;if(lvl!=='sph'){c=-rnd(0.25,2.5,0.25);a=lvl==='hard'?nx(rnd(15,165,5)):nx((Math.random()<0.5?180:90)+rnd(-15,15,5))}return {s,c,a}}
function resetPh(){['OD','OS'].forEach(k=>{E[k]={s:0,c:0,a:180,occ:false,jcc:false}});act='OD';jccPos=1;prevVA=null;syncOpen()}
function newPatient(){
 const lvl=$('lvl').value;
 if($('mode').value==='man'){const g=k=>num($(k).value);if(g('m1s')===null){$('info').textContent='Inserisci almeno la sfera di OD e OS.';return}
  P.OD=toMinus(g('m1s'),g('m1c')||0,g('m1a')??180);P.OS=toMinus(g('m2s')??0,g('m2c')||0,g('m2a')??180);P.age=g('age')??30}
 else{P.OD=rx(lvl);P.age=rnd(14,60,1);if(lvl==='hard'){P.OS=rx(lvl)}else{const o=P.OD;P.OS={s:o.s+rnd(-0.75,0.75,0.25),c:o.c===0?0:Math.min(0,o.c+rnd(-0.5,0.5,0.25)),a:o.c===0?180:nx(180-o.a+rnd(-10,10,5))}}}
 resetPh();chartLetters=mkLet();look();
 $('info').textContent='Paziente di '+P.age+' anni. Accomodazione disponibile da lontano stimata circa '+accAvail().toFixed(1)+' D.';
 ['y1s','y1c','y1a','y2s','y2c','y2a'].forEach(k=>$(k).value='');$('out').innerHTML='';
 msgs.innerHTML='';say('sys','Nuovo paziente · '+P.age+' anni · refrazione nascosta');say('pt',pick(['Buongiorno! Sono pronto.','Buongiorno, ultimamente da lontano non vedo benissimo.','Salve! Mi dica lei cosa devo guardare.']));
 tab='av';document.querySelectorAll('#ogfr .cv-tabs button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.t==='av'));refresh();
}
$('new').addEventListener('click',newPatient);
$('reset').addEventListener('click',()=>{resetPh();say('sys','Forottero azzerato');refresh()});
$('mode').addEventListener('change',()=>{$('man').hidden=$('mode').value!=='man'});
// ---------- verifica
$('fill').addEventListener('click',()=>{[['OD',1],['OS',2]].forEach(([k,i])=>{$('y'+i+'s').value=E[k].s.toFixed(2);$('y'+i+'c').value=E[k].c.toFixed(2);$('y'+i+'a').value=nx(E[k].a)})});
$('chk').addEventListener('click',()=>{let h='',allOk=true;
 for(const [k,i] of [['OD',1],['OS',2]]){const s=num($('y'+i+'s').value);if(s===null){$('out').innerHTML='Scrivi almeno la sfera di OD e OS.';return}
  const y=toMinus(s,num($('y'+i+'c').value)||0,num($('y'+i+'a').value)??180),p=P[k];const se=(y.s+y.c/2)-(p.s+p.c/2),ec=Math.abs(y.c-p.c);
  let ea=0;const cyl=Math.abs(p.c)>=0.125;if(cyl){if(Math.abs(y.c)>=0.125){ea=Math.abs(y.a-p.a);ea=Math.min(ea,180-ea)}else ea=90}
  const okS=Math.abs(se)<=0.25,okC=ec<=0.25,okA=cyl?ea<=(Math.abs(p.c)<1?15:10):true,ok=okS?(okC?okA:false):false;if(!ok)allOk=false;
  const tip=[];if(!okS)tip.push(se<0?'troppo negativo (ipercorrezione negativa)':'troppo positivo');if(!okC)tip.push('cilindro '+(Math.abs(y.c)>Math.abs(p.c)?'troppo alto':'troppo basso'));if(!okA)tip.push('asse da rivedere');
  h+='<div><b>'+k+'</b> '+rxTxt(y)+' · <span class="'+(ok?'ok':'ko')+'">'+(ok?'corretto':'da rivedere: '+tip.join(', '))+'</span></div>'}
 $('out').innerHTML=h+(allOk?'<p class="ok" style="margin:8px 0 0">Refrazione corretta su entrambi gli occhi.</p>':'<p style="margin:8px 0 0">Correggi e verifica di nuovo, oppure mostra la soluzione.</p>')});
$('sol').addEventListener('click',()=>{$('out').innerHTML='<div>Refrazione reale</div><div class="big">OD '+rxTxt(P.OD)+'</div><div class="big">OS '+rxTxt(P.OS)+'</div><p style="margin:6px 0 0">Età '+P.age+' anni.</p>'});
// ---------- ammiccamento
function blink(){svg.querySelectorAll('.lid').forEach(l=>l.style.transform='scaleY(1)');setTimeout(()=>svg.querySelectorAll('.lid').forEach(l=>l.style.transform='scaleY(0)'),140);setTimeout(blink,3500+Math.random()*4000)}
build();newPatient();setTimeout(blink,2500);
}
