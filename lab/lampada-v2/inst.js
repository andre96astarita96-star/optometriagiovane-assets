function updInst(){
 const sv=document.getElementById('sl-svg');if(!sv)return;
 const a=S.a,rad=a*Math.PI/180,P=[200,330];
 const rot=(x,y)=>{const dx=x-P[0],dy=y-P[1];return [P[0]+dx*Math.cos(-rad)-dy*Math.sin(-rad),P[1]+dx*Math.sin(-rad)+dy*Math.cos(-rad)]};
 document.getElementById('sl-illum').style.transform='rotate('+(-a)+'deg)';
 const tip=rot(200,162);const ex=200+Math.max(-14,Math.min(14,S.bx*1.6)),ey=100+Math.max(-6,Math.min(6,S.by*1.4));
 const col=S.f==='cob'?'#3d63ff':(S.f==='g'?'#3ddc6a':'#fff7d6');
 const wT=S.dif?26:Math.min(16,2+S.w*2.2),wE=S.dif?34:Math.min(14,1.2+S.w*1.9);
 const dx=ex-tip[0],dy=ey-tip[1],L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;
 const pts=[[tip[0]+nx*wT/2,tip[1]+ny*wT/2],[ex+nx*wE/2,ey+ny*wE/2],[ex-nx*wE/2,ey-ny*wE/2],[tip[0]-nx*wT/2,tip[1]-ny*wT/2]].map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' ');
 const op=(0.25+0.6*S.I);
 const b=document.getElementById('sl-beam'),bs=document.getElementById('sl-beam-soft');
 b.setAttribute('points',pts);b.setAttribute('fill',col);b.setAttribute('opacity',(S.dif?op*0.35:op).toFixed(2));
 bs.setAttribute('points',pts);bs.setAttribute('fill',col);bs.setAttribute('opacity',(op*0.6).toFixed(2));
 const sp=document.getElementById('sl-spot');sp.setAttribute('cx',ex);sp.setAttribute('cy',ey);sp.setAttribute('rx',S.dif?16:Math.max(1.6,Math.min(9,S.w*2)));sp.setAttribute('ry',S.dif?9:Math.max(2.5,Math.min(9,S.h*0.75)));sp.setAttribute('fill',col);sp.setAttribute('opacity',(0.4+0.6*S.I).toFixed(2));
 // arco
 const r=62,a0=[P[0],P[1]-r],a1=rot(200,330-r);
 document.getElementById('sl-arc').setAttribute('d',a<1?'':'M'+a0[0]+' '+a0[1]+' A'+r+' '+r+' 0 0 0 '+a1[0].toFixed(1)+' '+a1[1].toFixed(1));
 const mid=rot(200,330-r-18);const t=document.getElementById('sl-arct');
 const midA=(a/2)*Math.PI/180;t.setAttribute('x',(P[0]-Math.sin(midA)*(r+20)).toFixed(1));t.setAttribute('y',(P[1]-Math.cos(midA)*(r+20)+5).toFixed(1));t.textContent=a+'°';
 document.getElementById('sl-magt').textContent=S.m===1?'10x':(S.m===1.6?'16x':'25x');
 document.getElementById('sl-filt').setAttribute('fill',col);
 document.getElementById('sl-dif-i').setAttribute('opacity',S.dif?'.95':'0');
 const j=document.getElementById('sl-joy');j.setAttribute('cx',(300+Math.max(-7,Math.min(7,S.bx))).toFixed(1));j.setAttribute('cy',(430+Math.max(-7,Math.min(7,S.by*1.6))).toFixed(1));
 const si=document.getElementById('sl-slitic');si.setAttribute('width',Math.max(1.5,Math.min(30,S.w*3.5)).toFixed(1));si.setAttribute('height',Math.max(3,Math.min(12,S.h)).toFixed(1));si.setAttribute('y',(450-Math.max(3,Math.min(12,S.h))).toFixed(1));si.setAttribute('fill',col);
}
