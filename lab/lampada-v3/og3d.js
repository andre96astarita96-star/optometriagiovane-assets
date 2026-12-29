window.og3dInit=function(THREE,host){
const cvs=host.querySelector('canvas');
const R=new THREE.WebGLRenderer({canvas:cvs,antialias:true,alpha:false,powerPreference:'high-performance'});
R.setPixelRatio(Math.min(2,window.devicePixelRatio||1));
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.05;
R.outputColorSpace=THREE.SRGBColorSpace;
const sc=new THREE.Scene();
const BG=new THREE.Color('#c6cfdb');sc.background=BG;sc.fog=new THREE.Fog(BG,180,420);
const cam=new THREE.PerspectiveCamera(30,1,1,1000);
// ambiente per riflessi
const pm=new THREE.PMREMGenerator(R);const room=new THREE.Scene();
room.add(new THREE.Mesh(new THREE.BoxGeometry(100,60,100),new THREE.MeshBasicMaterial({color:'#5d6673',side:THREE.BackSide})));
[[0,29,0,70,1,40,'#ffffff'],[-49,10,0,1,30,60,'#dfe6ef'],[49,14,10,1,20,40,'#aeb8c6'],[0,10,-49,60,20,1,'#c9d2de']].forEach(p=>{const m=new THREE.Mesh(new THREE.BoxGeometry(p[3],p[4],p[5]),new THREE.MeshBasicMaterial({color:p[6]}));m.position.set(p[0],p[1],p[2]);room.add(m)});
sc.environment=pm.fromScene(room,0.04).texture;
// luci
sc.add(new THREE.HemisphereLight('#ffffff','#7d8796',0.55));
const sun=new THREE.DirectionalLight('#ffffff',1.6);sun.position.set(-45,95,60);sun.castShadow=true;
sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-60,right:60,top:60,bottom:-60,near:10,far:260});sun.shadow.bias=-0.0004;sun.shadow.radius=4;sc.add(sun);
const fill=new THREE.DirectionalLight('#dbe6ff',0.45);fill.position.set(60,40,-30);sc.add(fill);
// materiali
const M={
 blk:new THREE.MeshStandardMaterial({color:'#121418',roughness:.32,metalness:.15,envMapIntensity:1.1}),
 mblk:new THREE.MeshStandardMaterial({color:'#1b1e23',roughness:.55,metalness:.1}),
 dmet:new THREE.MeshStandardMaterial({color:'#2c3138',roughness:.28,metalness:.75}),
 chr:new THREE.MeshStandardMaterial({color:'#e7ebef',roughness:.12,metalness:1}),
 wht:new THREE.MeshStandardMaterial({color:'#f1f1ee',roughness:.45,metalness:0}),
 tab:new THREE.MeshStandardMaterial({color:'#2f3746',roughness:.55,metalness:.15}),
 tab2:new THREE.MeshStandardMaterial({color:'#262d39',roughness:.4,metalness:.2}),
 flo:new THREE.MeshStandardMaterial({color:'#c3ccd8',roughness:1}),
 skin:new THREE.MeshStandardMaterial({color:'#c9b6a6',roughness:.7}),
 scl:new THREE.MeshStandardMaterial({color:'#f4f4f2',roughness:.25}),
 iri:new THREE.MeshStandardMaterial({color:'#4e6f8f',roughness:.4}),
 pup:new THREE.MeshStandardMaterial({color:'#050608',roughness:.2}),
 lens:new THREE.MeshStandardMaterial({color:'#0d2a3d',roughness:.05,metalness:.6,emissive:'#06121c'})
};
const sh=o=>{o.traverse(c=>{if(c.isMesh){c.castShadow=true;c.receiveShadow=true}});return o};
function rbox(w,h,d,r,mat){r=Math.min(r,w/2-.01,h/2-.01,d/2-.01);const s=new THREE.Shape(),x=-w/2+r,y=-h/2+r,W=w-2*r,H=h-2*r;
 s.moveTo(x,-h/2);s.lineTo(x+W,-h/2);s.quadraticCurveTo(w/2,-h/2,w/2,y);s.lineTo(w/2,y+H);s.quadraticCurveTo(w/2,h/2,x+W,h/2);s.lineTo(x,h/2);s.quadraticCurveTo(-w/2,h/2,-w/2,y+H);s.lineTo(-w/2,y);s.quadraticCurveTo(-w/2,-h/2,x,-h/2);
 const g=new THREE.ExtrudeGeometry(s,{depth:Math.max(.01,d-2*r),bevelEnabled:true,bevelThickness:r,bevelSize:r*.999,bevelSegments:4,curveSegments:6});g.translate(0,0,-(d-2*r)/2);g.computeVertexNormals();return new THREE.Mesh(g,mat)}
function cyl(r1,r2,h,mat,seg){return new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,seg||40),mat)}
const at=(o,x,y,z)=>{o.position.set(x,y,z);return o};
// pavimento e tavolo
const fl=new THREE.Mesh(new THREE.PlaneGeometry(900,900),M.flo);fl.rotation.x=-Math.PI/2;fl.position.y=-44;fl.receiveShadow=true;sc.add(fl);
const tbl=sh(new THREE.Group());sc.add(tbl);
tbl.add(at(rbox(84,2.6,48,.9,M.tab),0,-1.3,3));
tbl.add(at(cyl(4.5,4.5,40,M.tab2),0,-23,6));tbl.add(at(cyl(16,16,2,M.tab2),0,-43,6));
// binari
[22.5,20.2].forEach(z=>{const r=cyl(.42,.42,66,M.chr,20);r.rotation.z=Math.PI/2;tbl.add(at(r,0,.55,z))});
// mentoniera
const cr=sh(new THREE.Group());sc.add(cr);
[-16,16].forEach(x=>{cr.add(at(cyl(1.05,1.05,52,M.blk),x,26,-10.5));cr.add(at(rbox(4,1.6,4,.4,M.blk),x,.8,-10.5))});
cr.add(at(rbox(34,2,2,.6,M.blk),0,52,-10.5));
cr.add(at(rbox(30,2.4,1.6,.7,M.wht),0,39.5,-10.4));
cr.add(at(cyl(.7,.7,19,M.dmet),0,9.5,-15));cr.add(at(rbox(8.5,1.6,6,.7,M.wht),0,19.6,-14.5));
// testa (manichino)
const hd=sh(new THREE.Group());sc.add(hd);
const sk=new THREE.Mesh(new THREE.SphereGeometry(1,48,32),M.skin);sk.scale.set(7.6,10.6,9);hd.add(at(sk,0,31.5,-17));
const nose=new THREE.Mesh(new THREE.ConeGeometry(.9,2.6,24),M.skin);nose.rotation.x=Math.PI/2.6;hd.add(at(nose,0,27.8,-8.4));
const eyeL=[];[-3.2,3.2].forEach(x=>{const e=new THREE.Group();e.add(new THREE.Mesh(new THREE.SphereGeometry(1.25,32,24),M.scl));
 const ir=new THREE.Mesh(new THREE.CircleGeometry(.6,32),M.iri);ir.position.z=1.2;e.add(ir);const pp=new THREE.Mesh(new THREE.CircleGeometry(.24,24),M.pup);pp.position.z=1.215;e.add(pp);hd.add(at(e,x,30,-9.45));eyeL.push(e)});
// lampada: base mobile
const F0=new THREE.Vector3(-3.2,30,-8.25);
const base=sh(new THREE.Group());sc.add(base);
base.add(at(rbox(34,1.1,30,.4,M.dmet),0,.55,9));
base.add(at(rbox(25,7.2,21,1.8,M.blk),0,4.7,9.5));
base.add(at(rbox(7,3,9,1,M.blk),0,7.6,-3.8));
base.add(at(cyl(3.4,3.6,5.5,M.dmet),0,10.6,F0.z-0));
const joy=new THREE.Group();joy.position.set(8.5,8.3,15.5);base.add(joy);
joy.add(at(cyl(2.3,2.6,1.2,M.dmet),0,0,0));const stem=cyl(.75,.75,7,M.chr,20);stem.position.y=3.6;joy.add(stem);
const knob=new THREE.Mesh(new THREE.SphereGeometry(2.25,32,24),M.blk);knob.position.y=7.6;joy.add(knob);
const sclJ=new THREE.Group();joy.add(sclJ);
// microscopio (ruota attorno all'asse del fuoco)
const mic=sh(new THREE.Group());base.add(mic);
mic.add(at(rbox(4.2,3,17,.8,M.blk),0,14.4,8.5));
mic.add(at(rbox(4,14,4,.8,M.blk),0,21,15));
const obj=cyl(2.8,2.8,6.5,M.dmet);obj.rotation.x=Math.PI/2;mic.add(at(obj,0,30,12.25));
const ring=cyl(2.95,2.95,1,M.blk);ring.rotation.x=Math.PI/2;mic.add(at(ring,0,30,9.3));
const lensF=new THREE.Mesh(new THREE.CircleGeometry(2.1,32),M.lens);lensF.rotation.y=Math.PI;mic.add(at(lensF,0,30,8.78));
mic.add(at(rbox(9,9.5,9,1.6,M.blk),0,30,19.5));
const drum=cyl(4.4,4.4,12,M.dmet);drum.rotation.z=Math.PI/2;mic.add(at(drum,0,29.5,19.5));
[-6.3,6.3].forEach(x=>{const k=cyl(3,3,1.4,M.blk);k.rotation.z=Math.PI/2;mic.add(at(k,x,29.5,19.5))});
const bino=new THREE.Group();bino.position.set(0,35.6,24.5);bino.rotation.x=-.28;mic.add(bino);
bino.add(rbox(12.5,5.2,7,1.6,M.blk));
[-3.3,3.3].forEach(x=>{const t=cyl(1.75,1.75,8,M.blk);t.rotation.x=Math.PI/2;t.position.set(x,.6,6.5);bino.add(t);
 const c=cyl(2.15,2.15,2.4,M.mblk);c.rotation.x=Math.PI/2;c.position.set(x,.6,11.4);bino.add(c);
 const rr=cyl(1.9,1.9,.6,M.chr);rr.rotation.x=Math.PI/2;rr.position.set(x,.6,9.9);bino.add(rr)});
// braccio di illuminazione
const ill=sh(new THREE.Group());base.add(ill);
ill.add(at(rbox(3.4,2.6,15,.8,M.blk),0,17.3,7));
ill.add(at(rbox(9,2.6,3.4,.8,M.blk),-3.3,17.3,14));
ill.add(at(rbox(2.8,23,2.8,.8,M.blk),-7.2,28,14));
ill.add(at(rbox(9.6,2.8,2.8,.8,M.blk),-3.6,39.2,14));
ill.add(at(rbox(3.8,18,3.8,1,M.blk),0,48.5,14));
ill.add(at(cyl(3.6,3.6,9,M.blk),0,61.5,14));ill.add(at(cyl(3.75,3.75,1,M.dmet),0,57.2,14));
ill.add(at(cyl(2.4,3.6,1.6,M.blk),0,66.8,14));
for(let i=0;i<4;i++)ill.add(at(cyl(3.68,3.68,.35,M.dmet),0,59.2+i*1.6,14));
const hgt=cyl(2.7,2.7,1.6,M.dmet);ill.add(at(hgt,0,44,14));
const kn=cyl(1.6,1.6,1.4,M.dmet);kn.rotation.z=Math.PI/2;ill.add(at(kn,2.6,51,14));
const filt=cyl(1.1,1.1,1.2,new THREE.MeshStandardMaterial({color:'#fff6d8',roughness:.3,emissive:'#000000'}));filt.rotation.z=Math.PI/2;ill.add(at(filt,-2.5,46.5,14));
const head=rbox(4.6,3.4,4.2,1,M.blk);ill.add(at(head,0,37,13.6));
const exitL=new THREE.Mesh(new THREE.CircleGeometry(1,24),new THREE.MeshBasicMaterial({color:'#fff6d8'}));exitL.rotation.y=Math.PI;ill.add(at(exitL,0,36.6,11.45));
const difH=new THREE.Group();difH.position.set(0,38.8,11.2);ill.add(difH);
const difP=new THREE.Mesh(new THREE.PlaneGeometry(4.2,3.4),new THREE.MeshStandardMaterial({color:'#ffffff',roughness:.9,transparent:true,opacity:.85,side:THREE.DoubleSide}));difP.position.y=-1.7;difH.add(difP);
// fascio di luce
const bMat=new THREE.MeshBasicMaterial({color:'#fff6d8',transparent:true,opacity:.4,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide});
const gMat=bMat.clone();
const bGeo=new THREE.BufferGeometry(),gGeo=new THREE.BufferGeometry();
const IDX=[0,1,2,0,2,3,4,6,5,4,7,6,0,4,5,0,5,1,1,5,6,1,6,2,2,6,7,2,7,3,3,7,4,3,4,0];
[bGeo,gGeo].forEach(g=>{g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(24),3));g.setIndex(IDX)});
const beam=new THREE.Mesh(bGeo,bMat),glow=new THREE.Mesh(gGeo,gMat);beam.frustumCulled=glow.frustumCulled=false;sc.add(beam,glow);
const tc=document.createElement('canvas');tc.width=tc.height=128;const tx=tc.getContext('2d');const gr=tx.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.25,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');tx.fillStyle=gr;tx.fillRect(0,0,128,128);
const spot=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(tc),blending:THREE.AdditiveBlending,depthWrite:false,transparent:true}));sc.add(spot);
const pl=new THREE.PointLight('#fff6d8',30,16,2);sc.add(pl);
// stato
const T={a:45,w:.1,h:8,bx:0,by:0,I:.8,dif:0,m:1.6,f:'w'},C=Object.assign({},T);let need=2;
const COL={w:'#fff3d2',cob:'#3c67ff',g:'#46f07a'};
const v=new THREE.Vector3(),P=new THREE.Vector3(),Fp=new THREE.Vector3(),side=new THREE.Vector3(),up=new THREE.Vector3(0,1,0);
function setBox(g,a,b,w0,h0,w1,h1){const dir=v.copy(b).sub(a).normalize();side.crossVectors(dir,up).normalize();const p=g.attributes.position.array;
 const put=(i,o,w,h,s1,s2)=>{p[i*3]=o.x+side.x*w*s1;p[i*3+1]=o.y+h*s2;p[i*3+2]=o.z+side.z*w*s1};
 put(0,a,w0/2,h0/2,-1,-1);put(1,a,w0/2,h0/2,1,-1);put(2,a,w0/2,h0/2,1,1);put(3,a,w0/2,h0/2,-1,1);
 put(4,b,w1/2,h1/2,-1,-1);put(5,b,w1/2,h1/2,1,-1);put(6,b,w1/2,h1/2,1,1);put(7,b,w1/2,h1/2,-1,1);g.attributes.position.needsUpdate=true}
function apply(){
 const ox=Math.max(-8,Math.min(8,C.bx))*.22,oy=-Math.max(-4,Math.min(4,C.by))*.22;
 base.position.set(F0.x+ox,0,0);mic.position.set(0,0,0);
 // fuoco
 Fp.set(F0.x+ox,F0.y+oy,F0.z);
 mic.position.z=0;ill.position.set(0,oy,F0.z);ill.rotation.y=-C.a*Math.PI/180;
 // micro: geometria definita con fuoco a z=F0.z -> sposto il gruppo
 mic.position.set(0,oy,F0.z);
 joy.rotation.set(Math.max(-4,Math.min(4,C.by))*.05,0,-Math.max(-8,Math.min(8,C.bx))*.03);
 difH.rotation.x=C.dif?0:-Math.PI/2+.05;
 const col=new THREE.Color(COL[C.f]||COL.w);filt.material.color.copy(col);filt.material.emissive.copy(col).multiplyScalar(.35);exitL.material.color.copy(col);
 ill.updateMatrixWorld(true);P.set(0,36.6,11.3);ill.localToWorld(P);
 const wE=C.dif?3.2:Math.min(1.8,.07+C.w*.16),hE=C.dif?3.6:Math.max(.25,C.h*.19);
 setBox(bGeo,P,Fp,Math.min(.9,wE*.6),Math.min(1.6,hE*.55),wE,hE);
 setBox(gGeo,P,Fp,Math.min(1.6,wE*1.2)+.4,hE*.7+.4,wE*2.4+.6,hE*1.4+.5);
 const I=Math.max(.2,Math.min(1,C.I));
 bMat.color.copy(col);gMat.color.copy(col);bMat.opacity=(C.dif?.12:.32)*(.45+.7*I);gMat.opacity=.07*(.45+.7*I);
 spot.material.color.copy(col);spot.position.copy(Fp).add(v.set(0,0,.25));const ss=C.dif?7:Math.max(1.6,Math.min(5,1.2+wE*2+hE*.25));spot.scale.set(ss,ss*(C.dif?1:Math.max(.8,hE/wE*.25)),1);
 spot.material.opacity=.55+.45*I;
 pl.color.copy(col);pl.intensity=(C.dif?40:22)*I;pl.position.copy(Fp).lerp(P,.12);
}
// camera orbitale
const tgt=new THREE.Vector3(5,30,-11);const O={az:1.0,el:.3,d:175},O0=Object.assign({},O);
function placeCam(){cam.position.set(tgt.x+O.d*Math.sin(O.az)*Math.cos(O.el),tgt.y+O.d*Math.sin(O.el),tgt.z+O.d*Math.cos(O.az)*Math.cos(O.el));cam.lookAt(tgt)}
let drag=null;
cvs.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,az:O.az,el:O.el};cvs.setPointerCapture(e.pointerId);host.classList.add('grab')});
cvs.addEventListener('pointermove',e=>{if(!drag)return;O.az=drag.az-(e.clientX-drag.x)*.008;O.el=Math.max(.02,Math.min(1.2,drag.el+(e.clientY-drag.y)*.006));need=2});
const end=()=>{drag=null;host.classList.remove('grab')};cvs.addEventListener('pointerup',end);cvs.addEventListener('pointercancel',end);
cvs.addEventListener('dblclick',()=>{Object.assign(O,O0);need=2});
function size(){const w=host.clientWidth,h=host.clientHeight;if(!w||!h)return;R.setSize(w,h,false);cam.aspect=w/h;cam.fov=w/h<1.05?40:30;O.d=w/h<1.05?215:O0.d;cam.updateProjectionMatrix();need=2}
new ResizeObserver(size).observe(host);size();
let vis=true;try{new IntersectionObserver(es=>{vis=es[0].isIntersecting;need=2}).observe(host)}catch(e){}
function loop(){requestAnimationFrame(loop);if(!vis)return;let ch=false;
 for(const k of ['a','w','h','bx','by','I','m']){const d=T[k]-C[k];if(Math.abs(d)>1e-3){C[k]+=d*.16;ch=true}else C[k]=T[k]}
 if(C.dif!==T.dif||C.f!==T.f){C.dif=T.dif;C.f=T.f;ch=true}
 if(ch||need>0){apply();placeCam();R.render(sc,cam);if(!ch)need--}}
apply();placeCam();loop();
return {update(S){if(!S)return;T.a=+S.a||0;T.w=+S.w||0;T.h=+S.h||1;T.bx=+S.bx||0;T.by=+S.by||0;T.I=S.I==null?.8:+S.I;T.dif=S.dif?1:0;T.m=+S.m||1;T.f=S.f||'w';need=2},reset(){Object.assign(O,O0);need=2}};
};
