// The deployment of The Secret Weapon (GEAUX, Jan 1: "there needs to be more suspense", "What if there's a roof that opens"). One clock T for the whole thing, five shots of it: dsA the lights go out, dsB the latches, dsC the roof, dsD in the dark, dsE away
import {THREE,V,srand,R,rr,sst,mat,Kit,M,bump,ball,lathe,mesh,inst,puff,U} from './engine.js';
import * as P from './props.js';import {WORLDS} from './worlds.js';import {land,clamp} from './prwalk.js';import {jet} from './works.js';import {gearG} from './mapscene.js';
const bx=(w,h,d)=>new THREE.BoxGeometry(w,h,d),up=(w,h,d)=>bx(w,h,d).translate(0,h/2,0),cyl=(a,b,h,n=20)=>new THREE.CylinderGeometry(a,b,h,n).translate(0,h/2,0),P2=Math.PI/2;
const Z=-46,HW=37,HL=92,WH=26,RI=7,A=Math.hypot(HW,RI),AL=Math.atan2(RI,HW),F=Z+HL/2,PITCH=.66;
const LT=[3.05,3.65,4.15,4.55,4.85],LZ=[-34,-17,0,17,34];
export const DT={cut:[0,2.7,5.75,9.6,13.5,17],win:[.55,.13],rum:1.55,latch:LT,crack:5.2,open:[5.3,7.0,7.45,9.35],lift:[9.3,11.5],gem:12.15,eyes:12.6,fire:13.75,go:14.5,tape:15.5};
// how far the roof is open: a crack, a heave, it catches, then all the way
const open=T=>{const [a,b,c,d]=DT.open;return .035*sst(DT.crack,DT.crack+.12,T)+.62*sst(a,b,T)+.03*Math.sin(clamp((T-b)/.4,0,1)*Math.PI*3)*(1-clamp((T-b)/.4,0,1))+1.13*sst(c,d,T)+.035*Math.sin(clamp((T-d)/.5,0,1)*Math.PI*3)*(1-clamp((T-d)/.5,0,1))};
function hall(S){const G=new THREE.Group();G.position.set(0,0,Z);S.scene.add(G);srand(5);const k=new Kit(),BR='#8d5f4c',BR2='#a3705a',BR3='#7a4f40',IR='#4c423d',IR2='#665b53',DK='#2a2430';
  const f=HL/2;for(const s of [-1,1]){k.add(up(2.6,WH,HL),M(s*(HW-1.3),0,0),BR,1);k.add(up(.3,WH-1,HL-3),M(s*(HW-2.8),0,0),DK,2);for(let i=-3;i<=3;i++)k.add(up(1.8,WH,2.6),M(s*(HW-3.3),0,i*13),IR,3+i+3);for(let i=-4;i<=4;i++)k.add(up(1.2,WH-1,3),M(s*(HW+.5),0,i*11),BR3,12+i+4)}
  k.add(up(2*HW,WH,2.6),M(0,0,f-1.3),BR,22);k.add(up(2*HW,WH,2.6),M(0,0,1.3-f),BR,23);k.add(up(2*HW-5,WH-1,.3),M(0,0,f-2.8),DK,24);k.add(up(2*HW-5,WH-1,.3),M(0,0,2.8-f),DK,25);k.add(up(2*HW-4,.8,HL-4),M(0,0,0),'#2b2630',26);
  k.add(up(2*HW+2,2.2,HL+2),M(0,0,0),'#6f6054',27);k.add(up(2*HW-5.4,2.9,HL-5.4),M(0,0,0),'#2b2630',28);
  for(const s of [-1,1]){k.add(bx(3.2,1.6,HL+1.6),M(s*(HW-.9),WH+.2,0),IR,29);k.add(bx(2*HW+1,1.6,3.2),M(0,WH+.2,s*(f-.9)),IR,30)}
  for(const x of [-HW+1.6,-14.5,14.5,HW-1.6]){k.add(up(4,WH-.4,1.4),M(x,0,f+.6),BR3,31);k.add(up(5,1.2,2),M(x,WH-2.4,f+.7),IR,32)}
  for(let i=0;i<170;i++){const x=rr(-HW+1,HW-1);if(Math.abs(x)<13.5)continue;k.add(bx(rr(1.4,2.6),.7,.12),M(x,Math.round(rr(3,WH-3)),f+.05),R()<.5?BR2:BR3,33)}
  // the big iron door the rails run into
  k.add(up(25,20.5,1.2),M(0,0,f+.3),IR,34);for(const s of [-1,1]){k.add(up(11.3,18.6,1),M(s*5.8,.4,f+.9),'#5f6a6c',35+s);for(const y of [3,8.5,14,18])k.add(bx(11,.8,.5),M(s*5.8,y,f+1.6),'#4b5557',38);for(const x of [1.4,5.8,10.2])k.add(up(.7,18.4,.4),M(s*x,.4,f+1.5),'#4b5557',39);for(let i=0;i<5;i++)for(const y of [3,8.5,14,18])k.add(ball(1),M(s*(1.4+i*2.2),y,f+1.9,0,0,0,.24),'#2f2927',40)}
  for(const s of [-1,1])k.add(up(.5,1.1,40),M(s*2.2,0,f+18),'#4a4039',41);
  S_mesh(G,k,140);
  // windows: lit until it takes the power
  const win=[];for(let i=0;i<3;i++)for(const s of [-1,1]){const x=s*(18.6+i*6.1);const fr=new Kit();fr.add(up(5,9.4,.8),M(x,9,f+.2),'#54463c',1);S_mesh(G,fr,141);const mk=(c,gl)=>{const q=new Kit();q.add(up(4,8.2,.5),M(x,9.6,f+.6),c,1);const m=mesh(q,mat({id:142,glow:gl,ink:.6,mot:.03}));G.add(m);return m};const on=mk('#f0bd5c',1),off=mk('#37323c',0);const b=new Kit();for(const u of [0,1])b.add(bx(4,.4,.3),M(x,12.3+u*2.8,f+1),'#3b2f28',1);b.add(up(.4,8.2,.3),M(x,9.6,f+1),'#3b2f28',2);S_mesh(G,b,143);win.push([on,off,2-i])}
  // the two halves of the roof, hinged along the walls
  const leaf=[-1,1].map(s=>{const g=new THREE.Group();g.position.set(s*HW,WH+1,0);G.add(g);const q=new Kit(),X=u=>-s*u;const L=HL+1.4;q.add(bx(A-.3,.9,L),M(X(A/2+.05),.2,0),'#657173',1);
    for(let i=0;i<10;i++){const z=-L/2+L*(i+.5)/10;q.add(bx(A-1.2,.5,L/10-.35),M(X(A/2),.75,z),['#6a7677','#5f6a6c','#717c7b'][i*7%3],2+i);q.add(bx(A-.4,1.5,.9),M(X(A/2),.8,z-L/20),'#4b5557',14+i);for(let j=0;j<9;j++)q.add(ball(1),M(X(2+j*3.9),1.6,z-L/20,0,0,0,.3),'#2f2927',26)}
    for(const u of [1.4,A*.5])q.add(bx(1.6,1.7,L),M(X(u),.85,0),'#4b5557',27);
    // worn stripes down the split: this opens
    q.add(bx(3.4,2.1,L),M(X(A-1.8),.7,0),'#2e2826',28);for(let i=0;i<26;i++){const z=-L/2+L*(i+.5)/26,h=new THREE.Shape();h.moveTo(-1.6,-.9);h.lineTo(1.6,.1);h.lineTo(1.6,1.7);h.lineTo(-1.6,.7);h.closePath();const sg=new THREE.ShapeGeometry(h).rotateX(-P2);q.add(sg,M(X(A-1.8),1.80,z),i%7===3?'#b98d45':'#cf9c43',29)}
    // the underside: iron ribs, only seen once it's up
    q.add(bx(A-2,.3,L-2),M(X(A/2),-.45,0),'#3c3540',30);for(let i=0;i<8;i++){const z=-L/2+L*(i+.5)/8;q.add(bx(A-2,1.8,1.1),M(X(A/2),-1.3,z),'#5a4f4a',31+i);q.add(bx(A-2,.5,2.2),M(X(A/2),-2.3,z),'#4c423d',40+i)}for(const u of [9,19,29])q.add(bx(1,1.2,L-2),M(X(u),-1.1,0),'#4c423d',50);
    // the low gable at each end goes with it
    for(const e of [-1,1]){const h=new THREE.Shape();h.moveTo(0,-.3);h.lineTo(X(A-.2),-.3);h.lineTo(X(HW*Math.cos(AL)),-HW*Math.sin(AL)-.2);h.closePath();q.add(new THREE.ExtrudeGeometry(h,{depth:1.6,bevelEnabled:false}),M(0,0,e*(L/2-1.1)-.8),'#7a4f40',52);q.add(gearG(5.4,1.5,14,.2),M(0,0,e*(L/2+1)-.7),'#6b5d52',53);q.add(new THREE.CylinderGeometry(1.5,1.5,2.4,16).rotateX(P2),M(0,0,e*(L/2+1)+.3),'#b98a3c',54)}
    g.add(mesh(q,mat({id:144+s,rough:.03,mot:.07})));return g});
  const pin=[-1,1].map(s=>{const q=new Kit();q.add(gearG(3.1,1.5,9,.24),M(0,0,-.7),'#8a7a6a',1);q.add(new THREE.CylinderGeometry(1,1,2.2,14).rotateX(P2),M(0,0,.4),'#3f3733',2);const m=mesh(q,mat({id:147,rough:.03}));m.position.set(s*(HW-.2),WH-6.7,f+2.2);G.add(m);return m});
  // five iron latches over the split, swinging on the right half
  const lat=LZ.map((z,i)=>{const q=new Kit();q.add(bx(10.6,1.5,2.5),M(-5.3,0,0),'#5a4f4a',1);q.add(bx(8.6,.5,1.1),M(-5.1,.9,0),'#857668',2);q.add(new THREE.CylinderGeometry(1.7,1.7,3.6,16).rotateX(P2),M(0,0,0),'#3f3733',3);q.add(new THREE.CylinderGeometry(.8,.8,4,14).rotateX(P2),M(0,0,0),'#b98a3c',4);q.add(bx(2.1,3.2,3.2),M(-10.4,-.5,0),'#3f3733',5);const m=mesh(q,mat({id:148,rough:.03}));m.position.set(-(A-5.4),2.9,z);leaf[1].add(m);
    for(const [g,x] of [[leaf[1],-(A-5.4)],[leaf[0],A-5.2]]){const b=new Kit();for(const e of [-1,1])b.add(up(2.6,3,.9),M(x,1.2,z+e*2.5),'#4c423d',1);b.add(bx(4.4,.7,7),M(x,1.5,z),'#3f3733',2);S_mesh(g,b,149)}return m});
  // what's in there: the cradle it lies in and the rams that push it up
  const C=new THREE.Group(),CP=new THREE.Group();G.add(C);C.add(CP);CP.position.y=-7.4;const c=new Kit(),q=(...a)=>M(...a);c.add(bx(24,1.6,54),q(0,0,-2),'#4c423d',1);for(const s of [-1,1]){c.add(bx(2,2.8,56),q(s*11.5,.4,-2),'#665b53',2);c.add(bx(1.4,1,54),q(s*5,1.2,-2),'#857668',3);for(let i=-4;i<=4;i++)c.add(bx(2.4,.5,2),q(s*11.5,2,i*6-2),'#cf9c43',4)}
  S_mesh(CP,c,150);const ram=[14,-16].map(z=>{const w=new Kit();for(const x of [-9,9]){w.add(cyl(1.5,1.5,60).translate(0,-60,0),M(x,0,z*.9),'#a89a8a',5);w.add(cyl(2.4,2.4,36).translate(0,-52,0),M(x,0,z*.9),'#4c423d',6)}return [S_mesh(C,w,151),z]});
  const J=new THREE.Group(),K={k:new Kit(),e:new Kit(),g:new Kit()};srand(1);jet(K.k,{add:(g,m,co,id)=>(co==='#ffdf57'?K.e:K.g).add(g,m,co,id),get p(){return [1]}});J.add(mesh(K.k,mat({id:1,rough:.02,mot:.05})));
  const two=(kk,dark,i)=>{const on=mesh(kk,mat({id:i,glow:1,ink:.5})),d=new Kit();Object.assign(d,{p:kk.p,n:kk.n,i:kk.i,u:kk.u,c:kk.c.map((_,j)=>dark[j%3])});const off=mesh(d,mat({id:i,rough:.02}));J.add(on,off);return b=>{on.visible=b;off.visible=!b}},eyes=two(K.e,[.13,.10,.13],2),gem=two(K.g,[.24,.17,.33],3);S.scene.add(J);
  const fk=[['#ff7a22',3.0,15],['#ffd066',1.9,9]].map(([co,a,h])=>{const w=new Kit();w.add(bump(new THREE.ConeGeometry(a,h,12,5),v=>V(v.x*(1+.25*Math.sin(v.y*1.9)),v.y,v.z*(1+.25*Math.sin(v.y*1.9+1)))).rotateX(-P2).translate(0,0,-h/2),null,co,0);return [-1,1].map(s=>{const m=mesh(w,mat({id:80,glow:1,ink:.6}),{nosh:1});m.position.set(s*5,.4,-28.6);J.add(m);return m})});
  // steam and smoke, thrown up out of it
  srand(8);const smk=new Kit();for(const [x,y,z,q,f] of [[0,0,0,.72,3],[.75,.12,.1,.5,5],[-.7,-.05,.15,.55,7],[.2,.62,0,.5,2],[-.35,.5,-.2,.42,9],[1.25,-.15,0,.3,4],[-1.2,.2,0,.28,6],[.5,-.4,.2,.42,8]])smk.add(bump(ball(3),P.lump(.34,2.6,f)),M(x,y,z,0,0,0,q*1.15,q*.8,q),'#ffffff',0);const Q=[],ST=['#cfc4b6','#b9ada2','#ddd2c2'],SM=['#5c5158','#766a70','#4a4148'],DU=['#a79d90','#8f867b'],FI=['#ff9a3c','#ffcf6a','#e8581f'];
  const em=(t,d,n,p,v,sz,co,l)=>{for(let i=0;i<n;i++)Q.push([t+rr(0,d),l*rr(.7,1.25),V(...p()),V(...v(i)),sz*rr(.5,1.2),co[i%co.length],i])};
  for(const [i,t] of LT.entries())em(t+.1,.06,5,()=>[rr(2,8),WH+RI+2,Z+LZ[i]+rr(-2,2)],()=>[rr(-7,9),rr(3,9),rr(-7,7)],1.5,DU,.55);
  em(DT.crack,.9,90,()=>[rr(-.5,.5),WH+RI+1,Z+rr(-44,44)],i=>[(i%2?1:-1)*rr(1,6),rr(8,22),rr(-3,3)],1.15,ST,.8);
  for(const s of [-1,1])em(5.6,3.6,60,()=>[s*(HW-2),WH+rr(-1,3),Z+rr(-44,46)],()=>[s*rr(6,16),rr(4,11),rr(-5,8)],2.3,ST,1.2);em(5.9,3.4,80,()=>[rr(-28,28),rr(10,22),Z+rr(-40,40)],()=>[rr(-5,5),rr(9,22),rr(-4,4)],4.2,ST,1.7);
  for(const s of [-1,1])em(11.45,.2,9,()=>[s*rr(13,20),22,Z+rr(-10,24)],()=>[s*rr(5,12),rr(3,10),rr(-3,8)],2.8,ST,.9);
  const g0=DT.fire;em(g0,1.2,46,()=>[rr(-16,16),rr(8,20),Z+rr(-36,-18)],i=>[(i%2?1:-1)*rr(12,40),rr(14,40),rr(-26,10)],8,SM,1.5);em(DT.go-.05,.35,46,()=>[rr(-14,14),rr(18,30),Z+rr(-30,10)],()=>[rr(-46,46),rr(8,34),rr(-20,40)],10,[...SM,...ST],2.8);em(DT.go-.05,.2,20,()=>[rr(-9,9),rr(16,26),Z+rr(-26,0)],()=>[rr(-24,24),rr(8,26),rr(-10,20)],7,FI,.55);
  const SI=inst(smk,mat({id:70,rough:.16,mot:.05,ink:.55,glow:.22}),Q.map(()=>[M(0,-999,0),'#c9b49a']),{nosh:1});S.scene.add(SI);
  // grit shaken off the roof before it goes
  const DB=[];for(let i=0;i<46;i++)DB.push({t:DT.rum+rr(0,1.6)+(i>26?rr(3.6,6):0),p:V(rr(-HW,HW),WH+1.5,F+1.5),v:V(rr(-3,3),rr(1,5),rr(2,9)),s:rr(.25,.8),r:rr(-7,7)});const DI=inst(new Kit().add(bx(1.4,.5,1),null,'#ffffff',0),mat({id:75,rough:.03}),DB.map((d,i)=>[M(0,-999,0),i%2?'#5f6a6c':'#8d5f4c']));S.scene.add(DI);
  // light out of the pit
  const LP=[];for(let i=0;i<5;i++)LP.push(puff(S,'dot',(i%2?-1:1)*9,WH-10+i*3,Z-34+i*17,120,64,i%2?'#ff9d45':'#ffc06a',0,{add:1,soft:16,order:20}));const ey=[-1,1].map(s=>puff(S,'dot',0,0,0,12,9,'#ffd65a',0,{add:1,soft:7,order:5})),gp=puff(S,'dot',0,0,0,13,13,'#9a6cff',0,{add:1,soft:7,order:5});
  const v=V(0,0,0);return T=>{const o=open(T);win.forEach(([on,off,n])=>{const t=DT.win[0]+n*DT.win[1]*2,b=T<t||(T>t+.06&&T<t+.10);on.visible=b;off.visible=!b});
    leaf.forEach((g,i)=>{const s=i?1:-1;g.rotation.z=-s*(AL+o)});pin.forEach((m,i)=>m.rotation.z=(i?1:-1)*(AL+o)*1.74+.2);
    lat.forEach((m,i)=>{const u=T-LT[i],e=u<0?0:u<.16?Math.pow(u/.16,2):1,b=u>.16?Math.abs(Math.sin((u-.16)*15))*Math.exp(-(u-.16)*9)*.35:0;m.rotation.z=-(2.95*e-b)+(u<0&&u>-.25?.05*Math.sin(u*90):0)});
    const lf=sst(DT.lift[0]-.6,DT.lift[1],T),ly=6+18*lf+.5*Math.sin(clamp((T-DT.lift[1])/.35,0,1)*Math.PI*3)*(1-clamp((T-DT.lift[1])/.35,0,1));C.position.y=ly;const pt=.12+(PITCH-.12)*sst(DT.cut[4]-.1,DT.cut[4]+.65,T);CP.rotation.x=-pt;ram.forEach(([m,z])=>m.position.y=-7.4+z*Math.sin(pt));
    const u=Math.max(0,T-DT.go),e=u/1.75,sh=T>DT.fire&&u===0?.28:0;J.rotation.set(-pt-.1*sst(0,.4,u)+.34*sst(.5,1.5,u),0,.42*Math.sin(u*2.2)*sst(0,.5,u),'YXZ');J.position.set(Math.sin(T*83)*sh-8*e*e,ly+Math.cos(T*71)*sh+78*Math.pow(e,1.05)-16*e*e,Z+168*Math.pow(e,1.75));
    const E=T>DT.eyes&&!(T>DT.eyes+.07&&T<DT.eyes+.15);eyes(E);gem(T>DT.gem);const fl=T<DT.fire?0:T<DT.go?.25+.5*sst(DT.fire,DT.go,T)+.1*Math.sin(T*70):1.5+.28*Math.sin(T*61);fk.forEach((w,x)=>w.forEach((m,b)=>{m.visible=fl>0;const z=fl*(1+.08*Math.sin(T*77+x*2+b));m.scale.set(.6+.4*Math.min(1,fl),.6+.4*Math.min(1,fl),Math.max(.01,z))}));
    J.visible=C.visible=T>DT.cut[3]-.01;J.updateMatrixWorld(true);ey.forEach((m,i)=>{v.set((i?1:-1)*3.1,8.6,7.6).applyMatrix4(J.matrixWorld);m.position.copy(v);m.rotation.x=-.5;m.material.uniforms.al.value=E&&u===0?.34+.5*Math.exp(-(T-DT.eyes)*5):0});v.set(0,8.6,13).applyMatrix4(J.matrixWorld);gp.position.copy(v);gp.rotation.x=-.5;gp.material.uniforms.al.value=T>DT.gem&&u===0?.3+.45*Math.exp(-(T-DT.gem)*5):0;
    const pl=sst(DT.crack,7.6,T)*.24*(1-sst(8.3,9.3,T)*.93)+(T>DT.fire?.5*sst(DT.fire,DT.go,T)+(u>0?.4*Math.exp(-u*3):0):0);LP.forEach((m,i)=>m.material.uniforms.al.value=pl*(.8+.2*Math.sin(T*9+i*2)));
    Q.forEach((w,i)=>{const a=T-w[0],r=a/w[1];if(r<0||r>1){SI.setMatrixAt(i,M(0,-999,0));return}const dr=1-Math.exp(-a*2.4),z=w[4]*Math.sin(Math.min(1,r*1.25+.15)*Math.PI*.86+.25)*(1-r*r*r);SI.setMatrixAt(i,M(w[2].x+w[3].x*dr*.6,Math.max(.5,w[2].y+w[3].y*dr*.8+1.5*a),w[2].z+w[3].z*dr*.6,0,Math.sin(w[6]*7)*.5,Math.sin(w[6]*3.3)*.5+a*.15*(w[6]%2?1:-1),Math.max(.01,z*.95)));SI.setColorAt(i,new THREE.Color(w[5]))});SI.instanceMatrix.needsUpdate=true;SI.instanceColor.needsUpdate=true;
    DB.forEach((d,i)=>{const a=T-d.t,y=d.p.y+d.v.y*a-26*a*a;DI.setMatrixAt(i,a>0&&y>0?M(d.p.x+d.v.x*a,y,d.p.z+d.v.z*a,d.r*a,d.r*a*.7,0,d.s):M(0,-999,0))});DI.instanceMatrix.needsUpdate=true}}
const S_mesh=(G,k,id)=>{const m=mesh(k,mat({id,rough:.03,mot:.06}));G.add(m);return m};
// how hard the ground is shaking
const shake=T=>{let s=.22*sst(DT.rum,DT.rum+.5,T)*(1-sst(9.2,9.8,T));for(const t of LT)if(T>t+.14)s+=.9*Math.exp(-(T-t-.14)*11);for(const [t,a] of [[DT.crack,1.1],[DT.open[1],1.3],[DT.open[3],1.6],[DT.lift[1],1.0],[DT.go,3.2]])if(T>t)s+=a*Math.exp(-(T-t)*5);if(T>DT.fire)s+=.35*sst(DT.fire,DT.go,T)*(T>DT.go?Math.exp(-(T-DT.go)*1.5):1);return s};
const shot=(i,o)=>()=>{const S=land({sx:o.sx||360}),h=hall(S),t0=DT.cut[i];S.near=o.near||3;if(o.near)S.fx.traverse(q=>{if(q.isPoints)q.visible=false});if(o.dark){const a=S.apply;S.apply=()=>{a();const [A,B]=o.dark(S.T||t0);U.uLit.value.copy(A);U.uSh.value.copy(B);U.uFD.value=.0006}}
  S.update=t=>{const T=S.T=t0+t;h(T);const d=sst(DT.win[0],1.5,T)*(1-sst(DT.fire,DT.go,T));S.exp=(o.exp||1.12)*(1-.17*d)+(T>DT.go&&T<DT.go+.16?.6*(1-(T-DT.go)/.16):0)};S.shadow=()=>o.sh||[0,10,Z,120];
  S.path=t=>{const T=t0+t,s=shake(T)*(o.sk||1),[p,l,f]=o.cam(t,T),q=V(Math.sin(T*71)*s,Math.cos(T*83)*s,0).multiplyScalar(.5);return [V(...p).add(q),V(...l).add(q),f,0]};return S};
const mx=(a,b,u)=>a.map((x,i)=>x+(b[i]-x)*u),I=i=>DT.cut[i+1]-DT.cut[i];
WORLDS.dsA=shot(0,{cam:t=>[mx([0,58,148],[0,53,128],t/I(0)),[0,30,0],50]});
WORLDS.dsB=shot(1,{near:1,sk:.45,sh:[0,26,Z,62],cam:(t,T)=>[mx([10,50,15],[7,47.5,11],t/I(1)),[-.5,31,-30],46]});
WORLDS.dsC=shot(2,{cam:t=>{const u=sst(0,3.4,t);return [mx([0,92,118],[0,126,138],u),mx([0,26,-34],[0,27,-34],u),48]}});
WORLDS.dsD=shot(3,{near:1,sk:.5,exp:1.12,dark:T=>{const a=Math.max(sst(DT.gem,DT.gem+.2,T)*.25,T>DT.eyes?.25+.75*sst(DT.eyes,DT.eyes+.3,T):0);return [new THREE.Color('#352c3b').lerp(new THREE.Color('#94808c'),a),new THREE.Color('#110e16').lerp(new THREE.Color('#33293c'),a)]},sh:[0,26,Z,62],cam:t=>{const u=sst(0,I(3),t);return [mx([0,122,4],[0,100,-4],u),mx([0,14,-49],[0,24,-44],u),44]}});
WORLDS.dsE=shot(4,{cam:(t,T)=>[[0,72,138],[0,55+12*sst(DT.go,DT.go+1.4,T),0],50]});
