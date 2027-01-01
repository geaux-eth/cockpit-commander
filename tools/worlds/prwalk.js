// THE ROBOT GNOME ON HIS FEET (GEAUX, Dec 31, 8:47 pm: "He's stationary when standing and in final form, making him look like his skidding backwards"; "there's houses too close" to the storm).
// The ground holds still. He stands in his own yard, you circle him, and he has to step to keep you in front of him. Every foot is planted in the world until it is picked up. The works end at a shore; the storm is far out to sea
import {THREE,V,srand,R,rr,fbm,sst,mat,Kit,M,bump,ball,lathe,mesh,inst,cloud,puff,specks,world,texs} from './engine.js';
import * as P from './props.js';import {WORLDS} from './worlds.js';import {jet,warrior,siege,cannon,WK,thigh,shin,foot,LT,LS,sleg1,sleg2,spad,L1,L2} from './works.js';import {plane} from './prview.js';const {mixc}=P;
const PX=1/3.76/.78,GWU=400*PX,GHU=1120*PX,WS=2.66/.78,YX=228,YZ=560;   // his yard's middle in the painted tile = the middle of the world
import PUT from './pr_put.json' with {type:'json'};import PUTY from './pr_puty.json' with {type:'json'};
const ease=(a,b,t)=>sst(a,b,t),mixn=(a,b,u)=>a+(b-a)*u,clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
const SHORE=x=>-455+46*(fbm(x*.007+3,1.7,3)-.45)*2;   // where the land stops
export function land(o={}){srand(7);const S=world({D:3,light:o.light||[-.5,.62,.42],sun:[.02,.16,-1],lit:'#fff1da',shade:'#6a5a68',fog:'#b98c72',fog2:'#ffcb92',fd:.0016,jit:.0012,top:'#6b6273',hor:'#e2a878',sunC:'#fff0cc',sunR:.0006,sunG:60000,inkFar:[230,620],vig:.3,far:5200});S.line=.95;S.near=3;
  const GR=S.land=new THREE.Group();S.scene.add(GR);const quad=(tx,nx,nz,cx,cz,y,id)=>{const g=new THREE.PlaneGeometry(GWU*nx,GHU*nz);g.rotateX(-Math.PI/2);const uv=g.attributes.uv,n=uv.count;for(let i=0;i<n;i++)uv.setXY(i,uv.getX(i)*nx-(nx-1)/2,uv.getY(i)*nz);g.setAttribute('color',new THREE.Float32BufferAttribute(new Array(n*3).fill(1),3));g.setAttribute('aId',new THREE.Float32BufferAttribute(new Array(n).fill(0),1));tx.wrapS=tx.wrapT=THREE.MirroredRepeatWrapping;tx.anisotropy=8;const m=new THREE.Mesh(g,mat({id,map:tx,rough:.05,mot:.03}));m.position.set(cx,y,cz);m.frustumCulled=false;GR.add(m)};
  const ox=(200-YX)*PX;quad(texs['pr_bare.png'],13,5,ox,GHU,0,30);quad(texs['pr_yard.png'],1,1,ox,0,.3,30);
  const by={};for(let ix=-6;ix<=6;ix++)for(let iz=-1;iz<=3;iz++){const yard=ix===0&&iz===0,fx=Math.abs(ix)%2===1,fz=Math.abs(iz)%2===1;for(const [n,x,y,a] of yard?PUTY:PUT){const k=n.split('_')[0];if(k==='rub'||Math.abs(ix)>1&&k==='ore')continue;const X=((fx?400-x:x)-YX+ix*400)*PX,Z=((fz?1120-y:y)-YZ+iz*1120)*PX,r=Math.hypot(X,Z);if(Z<SHORE(X)+48||r<62||(k==='stk'||k==='stk2'||k==='furn'||k==='crane'||k==='cog')&&r<175&&Z>-120||Math.abs(X)<20&&Z>0&&Z<330&&(k==='crane'||k==='stk'||k==='stk2'))continue;(by[k]||(by[k]=[])).push([M(X,0,Z,0,-(a||0)*Math.PI/180*(fx!==fz?-1:1)+(fz&&k==='loco'?Math.PI:0),0,WS)])}}
  let id=31;if(o.live)S.by=by;for(const k in by){const q=new Kit();srand(1);WK[k](q,0);const m=mat({id:id++,rough:.03,mot:.06});if(o.live)o.live(k,q,m,by[k],GR);else GR.add(inst(q,m,by[k]))}
  // the shore, and the open sea the storm stands in: flat painted water, a strip of sand, torn surf
  const flat=(P2,y,c,i,gl=0)=>{const s=new THREE.Shape();P2.forEach(([x,z],j)=>j?s.lineTo(x,-z):s.moveTo(x,-z));s.closePath();const q=new Kit().add(new THREE.ShapeGeometry(s).rotateX(-Math.PI/2),null,c,0);const m=mesh(q,mat({id:i,rough:.02,mot:.04,ink:.5,glow:gl}),{nosh:1});m.position.y=y;GR.add(m)};
  const edge=(d,w,f=.03)=>{const L=[];for(let x=-1900;x<=1900;x+=8)L.push([x,SHORE(x)+d+w*(fbm(x*f+d,4.2,3)-.45)*2]);return L.concat([[1900,-4200],[-1900,-4200]])};
  flat(edge(14,10),.25,'#b79f80',90);flat(edge(0,5),.5,'#c9bda9',91);flat(edge(-5,7,.05),.7,'#54727e',92,.85);srand(31);
  for(let i=0;i<46;i++){const z=-500-Math.pow(R(),1.5)*1900,x=rr(-1,1)*(300-z*.42),w=rr(26,90)*(1-z/900),h=w*rr(.05,.10);const Q=[];for(let j=0;j<18;j++){const a=j/18*6.283;Q.push([x+Math.cos(a)*w*rr(.8,1.15),z+Math.sin(a)*h*rr(.8,1.15)*3])}if(Q.some(q=>q[1]>SHORE(q[0])-16))continue;flat(Q,.8+i*.01,i%3?'#6b8a92':'#466370',93,.85)}
  cloud(S,4,-700,130,-2900,2000,'#f1cf9f','#9b7b7c',.95);cloud(S,9,800,200,-2950,1900,'#f1cf9f','#9b7b7c',.95,1);cloud(S,11,-60,760,-3050,2600,'#d3aa92','#85707c',.75);
  // round the other sides of the sky
  for(let i=1;i<8;i++){const a=i/8*6.283,c=cloud(S,[4,9,4,11,9,9,4][i-1],-Math.sin(a)*2900,140,-Math.cos(a)*2900,2200,'#e6bd93','#927480',.9,i%2);c.rotation.y=a}
  {const [x,z,s]=[o.sx??210,-1950,7.4],st=new Kit(),pr=[];for(let j=0;j<=40;j++){const u=j/40;pr.push([3.4+15*Math.pow(1-u,7)+34*Math.pow(u,4)+1.2*Math.sin(u*9),u*66])}st.add(bump(lathe(pr,60),v=>{const u=v.y/66;v.x+=Math.sin(u*4.2)*4.5*(1-u);v.z+=Math.cos(u*3.1)*2;return v}),null,'#7f6c98',0);const m=mesh(st,mat({id:50,ink:1,rough:.2,tex:6,glow:.8}),{nosh:1});m.position.set(x,-4,z);m.scale.setScalar(s);S.scene.add(m);
   const sp=new Kit().add(bump(ball(2),P.lump(.16,1.9)),null,'#ffffff',0),L=[];for(let i=0;i<46;i++){const a=i*2.4,q=(12+rr(-3,8))*s;L.push([M(x+Math.cos(a)*q,rr(-4,10),z+Math.sin(a)*q,0,0,0,rr(1.4,3)*s,rr(.8,1.9)*s,rr(1.4,3)*s),mixc('#a695b8','#d8cbe0',R())])}S.scene.add(inst(sp,mat({id:52,rough:.1,glow:.7}),L,{nosh:1}));
   const g=new Kit().add(bump(ball(3),P.lump(.09,1.7)),null,'#ffffff',0),C=[];for(let i=0;i<300;i++){const arm=i%4,u=Math.pow((i>>2)/75,.8),a=arm*1.5708+u*5.2+rr(-.13,.13),r=(16+u*80)*s;C.push([M(x+Math.cos(a)*r,70*s-22*s*Math.exp(-r/(16*s))+rr(-3,3)*s,z+Math.sin(a)*r*.8,0,a,0,(4.4+r/s*.11)*s,(2.2+r/s*.04)*s,(4.4+r/s*.10)*s),mixc('#6f5f84','#56496c',u+rr(-.15,.15))])}S.scene.add(inst(g,mat({id:51,rough:.14,mot:.05,ink:.7,glow:.55}),C,{nosh:1}))}
  for(let i=0;i<10;i++)puff(S,'dot',rr(-260,260),rr(50,95),rr(-330,-120),rr(60,100),rr(20,32),i%2?'#6d5c66':'#a58578',.30,{soft:20,order:300});specks(S,150,[[-90,0,-90],[180,90,180]],'#ffd48a',.16,.7,[2,5,1],{add:1});
  return S}
// ---- the walk, worked out once, 60 steps a second. n feet; home(i) = where a foot wants to be round him; groups take turns
const rotY=(x,z,a)=>[x*Math.cos(a)+z*Math.sin(a),z*Math.cos(a)-x*Math.sin(a)];
function gait(o){const {t0,t1,homes,groups,dur,lift,tol,body,face,turn}=o,dt=1/60,N=Math.ceil((t1-t0)/dt)+2,F=[],ev=[];let h=face(t0),b=body(t0),f=homes.map(([x,z])=>{const [X,Z]=rotY(x,z,h);return {x:b[0]+X,z:b[1]+Z,y:0,u:-1}}),last=-1,rest=0,bh=0,bv=0;
  for(let n=0;n<N;n++){const t=t0+n*dt,hw=face(t),dh=clamp(Math.atan2(Math.sin(hw-h),Math.cos(hw-h))*3.2,-turn,turn),b1=body(t+dt),vx=(b1[0]-b[0])/dt,vz=(b1[1]-b[1])/dt;h+=dh*dt;b=b1;rest-=dt;
    const want=(i,l)=>{const [X,Z]=rotY(...homes[i],h+dh*l);return [b[0]+X+vx*l,b[1]+Z+vz*l]},moving=f.some(q=>q.u>=0);
    if(!moving&&rest<=0){let g=-1,best=tol;groups.forEach((G,k)=>{const e=Math.max(...G.map(i=>{const [X,Z]=want(i,.12);return Math.hypot(X-f[i].x,Z-f[i].z)}))*(k===last?.72:1);if(e>best){best=e;g=k}});if(g>=0){last=g;for(const i of groups[g])Object.assign(f[i],{u:0,ox:f[i].x,oz:f[i].z})}}
    for(let i=0;i<f.length;i++){const q=f[i];if(q.u<0)continue;q.u+=dt/dur;const [X,Z]=want(i,dur*.55),e=sst(.12,.82,q.u);q.x=mixn(q.ox,X,e);q.z=mixn(q.oz,Z,e);q.y=lift*Math.sin(Math.PI*Math.min(1,Math.pow(Math.min(1,q.u),.8)));if(q.u>=1){q.u=-1;q.y=0;ev.push([t,q.x,q.z]);rest=o.rest||.05;bv-=o.thud||9}}
    bv+=(-bh*90-bv*9)*dt;bh+=bv*dt;F.push({h,b:[...b],f:f.map(q=>[q.x,q.y,q.z]),bh})}
  return {ev,at:t=>{const x=clamp((t-t0)/dt,0,N-2),i=Math.floor(x),u=x-i,A=F[i],B=F[i+1];return {h:mixn(A.h,B.h,u),b:A.b.map((q,j)=>mixn(q,B.b[j],u)),bh:mixn(A.bh,B.bh,u),f:A.f.map((q,k)=>q.map((w,j)=>mixn(w,B.f[k][j],u)))}}}}
// a bone hanging from P to Q, its front turned toward fw
const bone=(m,p,q,fw)=>{const y=p.clone().sub(q).normalize(),z=fw.clone().addScaledVector(y,-fw.dot(y)).normalize(),x=y.clone().cross(z);m.position.copy(p);m.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,z))};
const knee=(H,A,a,b,dir)=>{const d=A.clone().sub(H),L=Math.min(d.length(),a+b-.05),n=d.clone().normalize(),c=(a*a-b*b+L*L)/(2*L),h=Math.sqrt(Math.max(0,a*a-c*c)),s=dir.clone().addScaledVector(n,-dir.dot(n)).normalize();return H.clone().addScaledVector(n,c).addScaledVector(s,h)};
const part=(f,id,glow)=>{const k=new Kit(),g=new Kit();srand(1);f(k,g);const G=new THREE.Group();G.add(mesh(k,mat({id,rough:.02,mot:.05})));if(g.p.length)G.add(mesh(g,mat({id:id+1,glow:1,ink:.5})));return G};
WORLDS.walk=()=>{const S=land();const T0={up:2.3,land:4.35,form:10.6,aim:14.0,fire:15.7},H0=80,END=16.0;S.T0=T0;S.D=END;
  // where you are round him: nothing until he lands, then a wide sweep one way and back the other
  const psi=t=>t<5?0:-1.02*Math.sin(Math.PI*clamp((t-5)/5.5,0,1))*(t<10.5?1:0)+(t>10.5?.86*Math.sin(Math.PI*clamp((t-10.5)/5.3,0,1)):0);
  const sway=t=>Math.sin(t*1.25+.4)*mixn(20,8,ease(3.15,4.5,t)),RP=122;
  const ppos=t=>{const c=ease(3.15,4.5,t),a=psi(t),lx=sway(t),y=mixn(H0,35+Math.sin(t*1.7)*8,c),z=mixn(56,RP,c);return V(lx*Math.cos(a)+z*Math.sin(a),y,z*Math.cos(a)-lx*Math.sin(a))};
  const cang=t=>{let s=0;for(let i=0;i<8;i++)s+=psi(t-i*.045);return s/8};
  const pang=t=>{const p=ppos(t);return Math.atan2(p.x,p.z)};
  // he comes at you when he can, and gives ground when he can't
  const wb=t=>{const u=ease(5.2,10.2,t),a=pang(t-.6),r=16*Math.sin(Math.PI*u);return [Math.sin(a)*r,Math.cos(a)*r]};
  const W=gait({t0:T0.land,t1:T0.form+.3,homes:[[-11.5,1],[11.5,1]],groups:[[0],[1]],dur:.44,lift:8.5,tol:3.4,rest:.07,body:wb,face:pang,turn:.75,thud:10});
  const hx=[0,1,2,3,4,5].map(i=>{const a=(i+.5)/6*6.2832;return [Math.sin(a)*40,-2+Math.cos(a)*34]});
  const sb=t=>{const a=pang(t-.5),r=10*Math.sin(Math.PI*ease(11.2,15.4,t));return [Math.sin(a)*r,Math.cos(a)*r]};
  const G6=gait({t0:T0.form,t1:END+.2,homes:hx,groups:[[0,2,4],[1,3,5]],dur:.30,lift:7,tol:4.6,rest:.05,body:sb,face:pang,turn:.6,thud:5});
  const J=new THREE.Group();J.add(part(jet,1));S.scene.add(J);
  const Wr=new THREE.Group(),Wb=new THREE.Group();Wb.add(part((k,g)=>warrior(k,g,{only:'body'}),1));const arms=['armL','armR'].map((n,i)=>{const s=i?1:-1,p=part((k,g)=>warrior(k,g,{only:n}),5+i*2),G=new THREE.Group();p.position.set(-s*16.5,-5,0);G.position.set(s*16.5,5,0);G.add(p);Wb.add(G);return G});Wr.add(Wb);
  const lg=[0,1].map(i=>{const a=part(thigh,10+i*3),b=part(shin,11+i*3),c=part(foot,12+i*3);Wr.add(a,b,c);return [a,b,c]});S.scene.add(Wr);
  const Sg=new THREE.Group(),Sb=part((k,g)=>siege(k,g,{nogun:1,noleg:1}),20),Cn=part((k,g)=>cannon(k,g,M()),22);Cn.position.set(0,15,-6);Sb.add(Cn);Sg.add(Sb);const sl=hx.map((_,i)=>{const a=part(sleg1,24+i*3),b=part(sleg2,25+i*3),c=part(spad,26+i*3);Sg.add(a,b,c);return [a,b,c]});S.scene.add(Sg);
  const Fp=plane('fighter',14);S.scene.add(Fp);
  const smk=new Kit().add(bump(ball(3),P.lump(.16,1.9)),null,'#ffffff',0),NS=420,SI=inst(smk,mat({id:70,rough:.05,mot:.03}),Array.from({length:NS},()=>[M(0,-999,0),'#c9b49a']),{nosh:1});S.scene.add(SI);
  const red=new Kit().add(bump(ball(2),v=>V(v.x*.8,v.y*.8,v.z*1.7)),null,'#ff5a2a',0),NR=70,RI=inst(red,mat({id:71,glow:1}),Array.from({length:NR},()=>[M(0,-999,0)]),{nosh:1});S.scene.add(RI);const dot=(w,c,a)=>puff(S,'dot',0,-999,0,w,w,c,a,{add:1,soft:2,order:-60}),RG=Array.from({length:NR},()=>dot(9,'#ff2a18',.75));
  const ye=new Kit().add(bump(ball(2),v=>V(v.x*.24,v.y*.24,v.z*3.2)),null,'#ffd95a',0),NT=60,TI=inst(ye,mat({id:72,glow:1,ink:.7}),Array.from({length:NT},()=>[M(0,-999,0)]),{nosh:1});S.scene.add(TI);
  const fk=[['#ff7a22',3.0,13],['#ffd066',1.9,8]].map(([c,a,h])=>{const q=new Kit();q.add(bump(new THREE.ConeGeometry(a,h,12,5),v=>V(v.x*(1+.25*Math.sin(v.y*1.9)),v.y,v.z*(1+.25*Math.sin(v.y*1.9+1)))).rotateX(-Math.PI/2).translate(0,0,-h/2),null,c,0);return [-1,1].map(s=>{const m=mesh(q,mat({id:80,glow:1,ink:.6}),{nosh:1});m.position.set(s*5,.4,-28.6);J.add(m);return m})});
  const mz=[dot(16,'#ffd27a',1),dot(16,'#ffd27a',1),dot(60,'#ffb04a',1)],jf=[dot(15,'#ffa23a',.95),dot(15,'#ffa23a',.95)],pg=[dot(4,'#ffe08a',1),dot(4,'#ffe08a',1)];
  const jx=t=>Math.sin(t*1.6)*13,loc=(x,y,z,g)=>{const [X,Z]=rotY(x,z,g.h);return V(g.b[0]+X,36+y+g.bh,g.b[1]+Z)},shots=[],tr=[],sk=[],A=(t,p,v)=>shots.push([t,p,v]);
  const aimv=(t,p,sp,off=0)=>{let q=ppos(t),d=q.clone().sub(p),L=d.length();q=ppos(t+L/sp*.9);d=q.sub(p).normalize().multiplyScalar(sp);const s=V(d.z,0,-d.x).normalize();return d.addScaledVector(s,off)};
  for(let t=.35;t<2.1;t+=.55)for(const s of [-1,1])for(let j=0;j<2;j++)A(t+j*.1,V(s*10+jx(t),H0,-30),V(s*j*3,0,95));
  const vol=[5.9,7.5,9.0];for(const t of vol)for(let i=0;i<3;i++)for(const s of [-1,1]){const q=t+i*.13,p=loc(s*15.5,14.2,17,W.at(q));A(q,p,aimv(q,p,88,(i-1)*6))}
  const arm0=8.0;for(let i=0;i<7;i++){const q=arm0+.25+i*.08,p=loc(-22,2,24,W.at(q));A(q,p,aimv(q,p,92,(i-3)*4.5))}
  for(const t of [11.5,12.9])for(let i=0;i<4;i++)for(const s of [-1,1])for(const x of [-2.2,2.2]){const q=t+i*.17,p=loc(s*17.5+x,(i%2?2:-2),17,G6.at(q));A(q,p,aimv(q,p,92,s*(5+i*4)))}
  for(let t=.2;t<15.6;t+=.11)if(!(t>2.3&&t<4.9||t>10.5&&t<11.2))tr.push(t);
  const puffs=(t,n,p,sp,sz,c,up=8,l=1.1)=>{for(let i=0;i<n;i++){const a=i*2.4,q=rr(.5,1);sk.push([t+rr(0,.12),l*rr(.7,1.2),p.clone().add(V(rr(-3,3),rr(0,3),rr(-3,3))),V(Math.cos(a)*sp*q,up*rr(.3,1.2),Math.sin(a)*sp*q*.8),sz*rr(.6,1.2),c[i%c.length]])}};
  const DU=['#a79d90','#8f867b','#bdb3a4'],SMK=['#5c5158','#766a70','#4a4148'],FI=['#ff9a3c','#ffcf6a','#e8581f'];
  puffs(T0.land,46,V(0,1,4),52,9,DU,16,1.3);{const g=W.at(T0.form),c=V(g.b[0],26,g.b[1]);puffs(T0.form,44,c,26,11,SMK,20,1.25);puffs(T0.form,20,c,22,8,FI,16,.5);puffs(T0.form+.25,30,V(g.b[0],1,g.b[1]),60,8,DU,12,1.2)}
  const ev=[...W.ev.filter(e=>e[0]<T0.form-.1).map(e=>[...e,1]),...G6.ev.map(e=>[...e,.55])];for(const [t,x,z,k] of ev)puffs(t-.03,k===1?12:5,V(x,.6,z),k===1?24:15,k===1?4.6:3.2,DU,k===1?7:5,.75);S.steps=ev;
  S.update=t=>{const c=ease(2.45,4.35,t),th=mixn(66,8,c)*Math.PI/180,ca=cang(t),cq=new THREE.Quaternion().setFromEuler(new THREE.Euler(-th,ca,0,'YXZ'));
    // the works roll by underneath you until you reach his yard; then they hold still
    const te=t0=>{let d=0;for(let q=t0;q<4.35;q+=.05)d+=78*(1-ease(2.9,4.35,q))*Math.min(.05,4.35-q);return d};S.land.position.z=-te(t);
    const p=ppos(t),p2=ppos(t+.05),a=psi(t),v=p2.clone().sub(p).multiplyScalar(20),side=v.x*Math.cos(a)-v.z*Math.sin(a);Fp.position.copy(p);Fp.rotation.set(v.y*.008,a-clamp(side*.0075,-.42,.42),clamp(-side*.020,-.85,.85),'YXZ');Fp.userData.prop.rotation.z=t*47;
    J.visible=t<3.5;{const u=Math.max(0,t-T0.up),e=Math.min(1,t/.9);J.position.set(jx(t)*(1-ease(0,1,u)),H0+u*u*95,mixn(-190,-52,1-Math.pow(1-e,3))+u*u*20);J.rotation.set(-Math.min(1.2,u*1.3),0,-Math.cos(t*1.6)*.30,'YXZ')}fk.forEach((q,x)=>q.forEach((m,b)=>m.scale.set(1,1,1+.28*Math.sin(t*61+x*2+b)+.2*Math.sin(t*37+b*3))));
    // ---- the warrior
    Wr.visible=t>3.5&&t<T0.form+.06;if(Wr.visible){const fall=Math.max(0,T0.land-t)*150,g=W.at(t),f=t-T0.land,hit=f>0?Math.exp(-f*4.2)*-7.5*Math.cos(f*5):0,sq=-1.2,hy=36+sq+fall+hit+g.bh;
      const up0=g.f[0][1],up1=g.f[1][1],rl=(up0-up1)*.0085,k0=vol.flatMap(q=>[q,q+.13,q+.26]).reduce((s,q)=>s+(t>q?Math.exp(-(t-q)*9):0),0);const mx=(g.f[0][0]+g.f[1][0])/2,mz_=(g.f[0][2]+g.f[1][2])/2,bx=mixn(g.b[0],mx,.45),bz=mixn(g.b[1],mz_,.45);
      Wb.position.set(bx,hy,bz);Wb.rotation.set(.03-.05*k0+Math.max(up0,up1)*.006,g.h+(up0-up1)*.012,rl,'YXZ');Wb.updateMatrixWorld(true);
      // arms: they swing against the legs; the left one comes up to fire
      const ra=ease(arm0-.35,arm0+.1,t)*(1-ease(arm0+1.0,arm0+1.5,t)),sw=(up0-up1)*.03;arms[0].rotation.set(sw*(1-ra)+ra*-.55+.30*(1-ra),ra*.18,-.10*(1-ra));arms[1].rotation.set(-sw-.05+fall*.002,0,.10+Math.min(.5,fall*.01));
      const fw=V(Math.sin(g.h),0,Math.cos(g.h));[0,1].forEach(i=>{const s=i?1:-1,H=V(s*5.4,-10.5,0).applyMatrix4(Wb.matrixWorld),q=g.f[i],lf=q[1],An=V(q[0],3.4+q[1]+fall,q[2]).addScaledVector(fw,-1.2),K=knee(H,An,LT,LS,fw.clone().addScaledVector(V(Math.cos(g.h),0,-Math.sin(g.h)),s*.28));bone(lg[i][0],H,K,fw);bone(lg[i][1],K,An,fw);lg[i][2].position.set(An.x,An.y-.4,An.z);lg[i][2].rotation.set(lf*.028+(fall?.35:0),g.h+s*.10,0,'YXZ')});
      J.userData.w=g}
    // ---- the siege gun
    const f=t-T0.form;Sg.visible=f>.06;if(Sg.visible){const g=G6.at(t),un=ease(0,.45,f),sink=(1-un)*13,rec=t>T0.fire?Math.exp(-(t-T0.fire)*5)*-3:0;const t1=(g.f[0][1]+g.f[2][1]+g.f[4][1]-g.f[1][1]-g.f[3][1]-g.f[5][1])/3;Sb.position.set(g.b[0],36-sink+g.bh,g.b[1]);Sb.rotation.set(0,g.h,t1*.004,'YXZ');Sb.updateMatrixWorld(true);
      Cn.rotation.x=mixn(-1.25,-.02,ease(T0.aim-.2,T0.aim+.9,t));Cn.scale.setScalar(mixn(.02,1,ease(.35,.8,f)));
      hx.forEach((h,i)=>{const a=(i+.5)/6*6.2832,H=V(Math.sin(a)*15,-16,-2+Math.cos(a)*13).applyMatrix4(Sb.matrixWorld),q=g.f[i],An=V(mixn(H.x,q[0],.25+.75*un),3.2+q[1],mixn(H.z,q[2],.25+.75*un)),out=An.clone().sub(H).setY(0).normalize(),K=knee(H,An,L1,L2,out.clone().multiplyScalar(.45).add(V(0,1,0)));bone(sl[i][0],H,K,out);bone(sl[i][1],K,An,out);sl[i][2].position.copy(An)})}
    let i=0;for(const q of sk){const u=(t-q[0])/q[1];if(u<0||u>1)continue;if(i>=NS)break;const a2=t-q[0],dr=1-Math.exp(-a2*3),z=q[4]*Math.sin(Math.min(1,u*1.25+.15)*Math.PI*.86+.25);SI.setMatrixAt(i,M(q[2].x+q[3].x*dr*.5,Math.max(.5,q[2].y+q[3].y*a2),q[2].z+q[3].z*dr*.5,i,i*2,0,Math.max(.01,z*(1-u*u*u))));SI.setColorAt(i,new THREE.Color(q[5]));i++}for(;i<NS;i++)SI.setMatrixAt(i,M(0,-999,0));SI.instanceMatrix.needsUpdate=true;SI.instanceColor.needsUpdate=true;
    i=0;const m4=new THREE.Matrix4(),q4=new THREE.Quaternion();for(const [q,o,v2] of shots){const a2=t-q;if(a2<0||a2>2.0||i>=NR||(q<2.4&&t>2.95))continue;const P0=o.clone().addScaledVector(v2,a2);if(Math.hypot(P0.x,P0.z)>185)continue;q4.setFromUnitVectors(V(0,0,1),v2.clone().normalize());RI.setMatrixAt(i,m4.compose(P0,q4,V(1,1,1.15)).clone());RG[i].position.copy(P0);RG[i].quaternion.copy(cq);i++}for(;i<NR;i++){RI.setMatrixAt(i,M(0,-999,0));RG[i].position.y=-999}RI.instanceMatrix.needsUpdate=true;
    i=0;for(const q of tr){const a2=t-q,o=ppos(q),b=q<3?[jx(q)*.8+o.x*.2,-46]:(q<T0.form?W.at(q):G6.at(q)).b,to=V(b[0],q<3?H0:41+Math.sin(q*9)*4,b[1]),d=to.clone().sub(o),L=d.length()/260;if(a2<0||a2>L-.03)continue;const n=d.clone().normalize(),sd=V(n.z,0,-n.x);q4.setFromUnitVectors(V(0,0,1),n);for(const s of [-1,1]){if(i>=NT)break;const u=a2/L;TI.setMatrixAt(i++,m4.compose(o.clone().addScaledVector(d,u).addScaledVector(sd,s*mixn(3.3,2,u)).addScaledVector(n,5*(1-u)),q4,V(1,1,1)).clone())}}for(;i<NT;i++)TI.setMatrixAt(i,M(0,-999,0));TI.instanceMatrix.needsUpdate=true;
    const on=(d,P0,al)=>{d.position.copy(al>.02?P0:V(0,-999,0));d.quaternion.copy(cq);d.material.uniforms.al.value=al},last=tr.filter(q=>q<=t).pop()??-9,ga=Math.max(0,1-(t-last)/.06);[-1,1].forEach((s,j)=>{on(pg[j],V(s*3.3,0,-5).applyEuler(Fp.rotation).add(p),ga);on(jf[j],V(s*5,.4,-30).applyEuler(J.rotation).add(J.position),J.visible?.95:0)});
    const mt=vol.flatMap(q=>[q,q+.13,q+.26]).reduce((s,q)=>t>=q?Math.max(s,1-(t-q)/.12):s,0);[-1,1].forEach((s,j)=>on(mz[j],t>T0.land&&t<T0.form?loc(s*15.5,14.2,18,W.at(t)):V(0,-999,0),mt));
    const ch=ease(T0.aim+.9,T0.fire,t),mu=V(0,0,34).applyEuler(Cn.rotation).add(Cn.position).applyMatrix4(Sb.matrixWorld);on(mz[2],mu,f>0&&t<T0.fire?ch*(.75+.25*Math.sin(t*40)):0);S.exp=1.12+(t>=T0.land&&t<T0.land+.12?.25:0)+(f>=0&&f<.16?.9*(1-f/.16):0)+(t>=T0.fire?Math.min(9,(t-T0.fire)*60):0);
    let sh=(t>T0.land?Math.exp(-(t-T0.land)*4.5)*2.6:0)+(f>0?Math.exp(-f*5)*1.8:0)+(t>T0.aim+.9&&t<T0.fire?ch*.5:0);for(const e of ev)if(t>=e[0]&&t<e[0]+.5)sh+=Math.exp(-(t-e[0])*9)*.9*e[3];S._sh=V(Math.sin(t*71)*sh,Math.cos(t*83)*sh,0)};
  S.shadow=()=>[0,10,0,165];
  S.path=t=>{const c=ease(2.45,4.35,t),th=mixn(66,8,c)*Math.PI/180,d=mixn(178,212,c),p=ppos(t-.12),a=cang(t),b=t<T0.land?[0,0]:(t<T0.form?W.at(t):G6.at(t)).b,la=(p.x*Math.cos(a)-p.z*Math.sin(a))*.45,tg=V(mixn(p.x*.10,b[0]*.35+la*Math.cos(a),c),mixn(H0,44+(p.y-35)*.25,c),mixn(0,b[1]*.35-la*Math.sin(a),c));if(S._sh)tg.add(S._sh);return [tg.clone().add(V(Math.sin(a)*Math.cos(th)*d,Math.sin(th)*d,Math.cos(a)*Math.cos(th)*d)),tg,44,-clamp((psi(t+.05)-psi(t-.05))*.55,-.06,.06)]};
  return S};
export {rotY,bone,knee,part,PX,GWU,GHU,YX,YZ,SHORE,mixn,clamp};
