// Prodesta as a place you fly through, for the other ways to fight the Robot Gnome (GEAUX, Dec 31: "the angle sucks"). World unit = his own (.78 m). Ground = the mission's painted ground without its buildings, buildings = the same ones standing up
import {THREE,V,srand,R,rr,vn,fbm,sst,mat,Kit,M,bump,ball,lathe,mesh,inst,cloud,puff,specks,path,world,texs} from './engine.js';
import * as P from './props.js';import {WORLDS} from './worlds.js';import {jet,warrior,siege,cannon,WK} from './works.js';const {mixc}=P;
const PX=1/3.76/.78,GWU=400*PX,GHU=1120*PX,WS=2.66/.78;   // game pixels on the ground, and the works' own unit, in his units
const PUT=await (await fetch('pr_put.json')).json();
const spout=(S,x,z,s,c='#b9a6c9')=>{const st=new Kit(),pr=[];for(let j=0;j<=40;j++){const u=j/40;pr.push([3.4+15*Math.pow(1-u,7)+34*Math.pow(u,4)+1.2*Math.sin(u*9),u*66])}st.add(bump(lathe(pr,60),v=>{const u=v.y/66;v.x+=Math.sin(u*4.2)*4.5*(1-u);v.z+=Math.cos(u*3.1)*2;return v}),null,c,0);const m=mesh(st,mat({id:50,ink:.9,rough:.2,tex:6,glow:.35}),{nosh:1});m.position.set(x,-4,z);m.scale.setScalar(s);S.scene.add(m);
  const g=new Kit().add(bump(ball(3),P.lump(.09,1.7)),null,'#ffffff',0),L=[];for(let i=0;i<420;i++){const arm=i%4,u=Math.pow((i>>2)/105,.8),a=arm*1.5708+u*6.6+rr(-.13,.13),r=(16+u*120)*s;L.push([M(x+Math.cos(a)*r,66*s-26*s*Math.exp(-r/(16*s))+rr(-3,3)*s,z+Math.sin(a)*r*.86,0,a,0,(3.4+r/s*.085)*s*1.3,(2.6+r/s*.045)*s,(3.4+r/s*.075)*s),mixc('#7a6a8c','#4a3f5e',u+rr(-.15,.15))])}S.scene.add(inst(g,mat({id:51,rough:.14,mot:.05,ink:.7,glow:.1}),L,{nosh:1}))};
export function works(o={}){srand(7);const S=world({D:3,light:o.light||[-.5,.62,.42],sun:[.15,.16,-1],lit:'#fff1da',shade:'#6a5a68',fog:'#b98c72',fog2:'#ffcb92',fd:o.fd||.0017,jit:.0012,top:'#6b6273',hor:'#e2a878',sunC:'#fff0cc',sunR:.045,sunG:9,exp0:1,inkFar:o.ink||[230,620],vig:.3,far:2600});S.line=.95;S.shadow=()=>o.sh||[0,10,30,130];
  const GR=S.land=new THREE.Group();S.scene.add(GR);const tx=texs['pr_bare.png'];tx.wrapS=tx.wrapT=THREE.MirroredRepeatWrapping;tx.repeat.set(1,1);tx.anisotropy=8;
  const NX=7,NZ=5,g=new THREE.PlaneGeometry(GWU*NX,GHU*NZ);g.rotateX(-Math.PI/2);const uv=g.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*NX-(NX-1)/2,uv.getY(i)*NZ);const n=g.attributes.position.count;g.setAttribute('color',new THREE.Float32BufferAttribute(new Array(n*3).fill(1),3));g.setAttribute('aId',new THREE.Float32BufferAttribute(new Array(n).fill(0),1));
  const z0=o.z0??0,gm=new THREE.Mesh(g,mat({id:30,map:tx,rough:.05,mot:.03}));gm.position.set(0,0,z0);gm.frustumCulled=false;GR.add(gm);
  // the works, each kind of building once, set down everywhere the painted ground has it
  const by={};for(const [n,x,y,a] of PUT){const k=n.split('_')[0];(by[k]||(by[k]=[])).push([x,y,a||0])}
  let id=31;for(const k in by){if(k==='rub')continue;const q=new Kit();srand(1);WK[k](q,0);const L=[];for(let ix=-3;ix<=3;ix++)for(let iz=-2;iz<=2;iz++)for(const [x,y,a] of by[k]){const fx=Math.abs(ix)%2===1,X=(fx?400-x:x)-200+ix*400,Z=y-560+iz*1120,wx=X*PX,wz=z0+Z*PX;if((o.clear||[]).some(c=>Math.hypot(wx-c[0],(wz-c[1])*(c[3]||1))<c[2]))continue;if(Math.abs(ix)>1&&k==='ore')continue;if(o.corr&&(k==='crane'&&ix===0||Math.abs(wx)<(k==='stk'||k==='stk2'?36:k==='ore'||k==='loco'?24:15)))continue;L.push([M(wx,0,wz,0,-a*Math.PI/180*(fx?-1:1),0,WS)])}GR.add(inst(q,mat({id:id++,rough:.03,mot:.06}),L))}
  cloud(S,4,-330,60,-1300,900,'#f1cf9f','#9b7b7c',.95);cloud(S,9,360,90,-1320,860,'#f1cf9f','#9b7b7c',.95,1);cloud(S,2,20,250,-1380,1100,'#d9b196','#85707c',.8);
  if(o.spout)spout(S,...o.spout);
  // smoke off the stacks, lying down the wind
  for(let i=0;i<22;i++)puff(S,'dot',rr(-260,260),rr(40,95),rr(-620,-60),rr(60,110),rr(24,40),i%2?'#6d5c66':'#a58578',.34,{soft:20,order:300});specks(S,150,[[-60,0,-60],[120,90,160]],'#ffd48a',.16,.7,[2,5,1],{add:1});
  return S}
export function bot(S,f,x,y,z,ry=0,sc=1,o={}){const k=new Kit(),g=new Kit();srand(1);f(k,g,o);const G=new THREE.Group();G.add(mesh(k,mat({id:1,rough:.02,mot:.05})),mesh(g,mat({id:2,glow:1,ink:.5})));G.position.set(x,y+36*sc,z);G.rotation.y=ry;G.scale.setScalar(sc);S.scene.add(G);return G}
const cam=(S,p,l,f)=>{S.path=()=>[V(...p),V(...l),f,0];return S};
WORLDS.pvA=()=>{const S=works({z0:-40,clear:[[0,0,36,1],[0,110,30,.3]],spout:[150,-900,3.0]});bot(S,warrior,0,0,0);return cam(S,[6,52,176],[0,40,0],44)};
WORLDS.pvB=()=>{const S=works({z0:-40,clear:[[0,0,36,1]],spout:[150,-900,3.0]});bot(S,warrior,0,0,-20);return cam(S,[0,150,172],[0,20,6],44)};
WORLDS.pvC=()=>{const S=works({z0:-40,clear:[[0,0,48,1],[0,110,30,.3]],spout:[150,-900,3.0]});bot(S,(k,g)=>siege(k,g,{pitch:-.2,yaw:.0}),0,0,-6);return cam(S,[6,40,176],[0,30,0],44)};
WORLDS.pvJ=()=>{const S=works({z0:-40,spout:[150,-900,3.0]});const G=bot(S,jet,0,26,-10);G.rotation.set(.12,0,-.16);return cam(S,[6,74,170],[0,58,0],44)};
// the movie: the land first, with the storm behind it; then him, from the ground
WORLDS.mvA=()=>{const S=works({z0:-40,spout:[30,-760,3.8,'#8d78a6'],fd:.0015});return cam(S,[-20,64,330],[6,66,-200],50)};
WORLDS.mvB=()=>{const S=works({z0:-40,clear:[[0,0,40,1]],light:[-.2,.35,-.8],sh:[0,20,0,90]});bot(S,warrior,0,0,0);return cam(S,[-16,7,74],[0,44,0],62)};

// our own fighter, the same model the takeoffs use, turned into this world's ink
import * as KT from './m3/kit.js';import {MODELS,build} from './m3/models.js';
export function plane(id,span){const g=build(MODELS.find(m=>m.id===id)),k=new Kit(),maps=[],sp=new Kit(),G=new THREE.Group();g.traverse(o=>{if(o.name==='gear')o.visible=false});g.updateMatrixWorld(true);const spin=new Set();g.userData.spin.forEach(s=>s.traverse(o=>spin.add(o)));const B=new THREE.Box3(),v=V(0,0,0);let n=0;
  g.traverse(o=>{if(!o.isMesh||spin.has(o))return;for(let q=o;q;q=q.parent)if(!q.visible)return;const u=o.material.uniforms,ge=new THREE.BufferGeometry(),A=o.geometry.attributes;ge.setAttribute('position',new THREE.BufferAttribute(new Float32Array(A.position.array),3));ge.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(A.normal.array),3));if(A.uv)ge.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(A.uv.array),2));if(o.geometry.index)ge.setIndex(Array.from(o.geometry.index.array));const m=new THREE.Matrix4().fromArray(o.matrixWorld.elements);for(let i=0;i<A.position.count;i++){v.fromBufferAttribute(ge.attributes.position,i).applyMatrix4(m);B.expandByPoint(v)}
    const c=u.c.value,C=new THREE.Color(c.r,c.g,c.b);if(u.hasMap.value&&u.map.value){const t=new THREE.CanvasTexture(u.map.value.image);t.colorSpace=THREE.NoColorSpace;t.flipY=u.map.value.flipY;const q=new Kit();q.add(ge,m,new THREE.Color(1,1,1),200+maps.length);maps.push(mesh(q,mat({id:61+maps.length,map:t,rough:.02,mot:0,ink:0,glow:.35})))}else k.add(ge,m,C,(n++*7)%251)});
  const s=span/(B.max.x-B.min.x);const I=new THREE.Group();I.add(mesh(k,mat({id:60,rough:.02,mot:.03})),...maps);I.scale.setScalar(s);I.rotation.y=Math.PI;G.add(I);const hub=g.userData.spin[0];const hp=new THREE.Vector3();{const w=hub.getWorldPosition(new hub.position.constructor());hp.set(w.x,w.y,w.z)}
  // the propeller, its own blades
  const PR=new THREE.Group(),pk=new Kit(),inv=new THREE.Matrix4().fromArray(hub.matrixWorld.elements).invert();let pn=0;hub.traverse(o=>{if(!o.isMesh)return;const u=o.material.uniforms,A=o.geometry.attributes,ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.BufferAttribute(new Float32Array(A.position.array),3));ge.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(A.normal.array),3));if(o.geometry.index)ge.setIndex(Array.from(o.geometry.index.array));pk.add(ge,inv.clone().multiply(new THREE.Matrix4().fromArray(o.matrixWorld.elements)),new THREE.Color(u.c.value.r,u.c.value.g,u.c.value.b),pn++)});const pm=mesh(pk,mat({id:59,rough:.02,mot:.03}));PR.add(pm);new THREE.Matrix4().fromArray(hub.matrixWorld.elements).decompose(PR.position,PR.quaternion,PR.scale);I.add(PR);G.userData={prop:pm};return G}
const dot=(S,w,c,a,o={})=>puff(S,'dot',0,-999,0,w,w,c,a,{add:1,soft:2,order:-60,...o});
const ease=(a,b,t)=>sst(a,b,t),mixn=(a,b,u)=>a+(b-a)*u;
WORLDS.pvClip=(ZP=122,YP=35)=>{const S=works({z0:0,corr:1,spout:[170,-900,3.4,'#8d78a6']});S.land.children.forEach(c=>c.frustumCulled=false);
  const J=bot(S,jet,0,0,0),Wr=bot(S,warrior,0,0,0),Sg=bot(S,(k,g)=>siege(k,g,{nogun:1}),0,0,0),Cn=new THREE.Group();{const k=new Kit(),g=new Kit();cannon(k,g,M());Cn.add(mesh(k,mat({id:3,rough:.02,mot:.05})),mesh(g,mat({id:4,glow:1,ink:.5})));Cn.position.set(0,15,-6);Sg.add(Cn)}
  const F=plane('fighter',14);S.scene.add(F);
  // flat smoke: balls of it, thrown out and shrinking, never fading circles
  const sm=new Kit().add(bump(ball(3),P.lump(.16,1.9)),null,'#ffffff',0),NS=300,SI=inst(sm,mat({id:70,rough:.05,mot:.03}),Array.from({length:NS},()=>[M(0,-999,0),'#c9b49a']),{nosh:1});S.scene.add(SI);
  const red=new Kit().add(bump(ball(2),v=>V(v.x*.8,v.y*.8,v.z*1.7)),null,'#ff5a2a',0),NR=70,RI=inst(red,mat({id:71,glow:1,ink:1}),Array.from({length:NR},()=>[M(0,-999,0)]),{nosh:1});S.scene.add(RI);const RG=Array.from({length:NR},()=>dot(S,9,'#ff2a18',.75));
  const ye=new Kit().add(bump(ball(2),v=>V(v.x*.24,v.y*.24,v.z*3.2)),null,'#ffd95a',0),NT=60,TI=inst(ye,mat({id:72,glow:1,ink:.7}),Array.from({length:NT},()=>[M(0,-999,0)]),{nosh:1});S.scene.add(TI);
  const fk=[['#ff7a22',3.0,13],['#ffd066',1.9,8]].map(([c,a,h])=>{const q=new Kit();q.add(bump(new THREE.ConeGeometry(a,h,12,5),v=>V(v.x*(1+.25*Math.sin(v.y*1.9)),v.y,v.z*(1+.25*Math.sin(v.y*1.9+1)))).rotateX(-Math.PI/2).translate(0,0,-h/2),null,c,0);return [-1,1].map(s=>{const m=mesh(q,mat({id:80,glow:1,ink:.6}),{nosh:1});m.position.set(s*5,.4,-28.6);J.add(m);return m})});const mz=[dot(S,16,'#ffd27a',1),dot(S,16,'#ffd27a',1),dot(S,60,'#ffb04a',1),dot(S,150,'#fff0c8',1)],jf=[dot(S,15,'#ffa23a',.95),dot(S,15,'#ffa23a',.95)],pg=[dot(S,4,'#ffe08a',1),dot(S,4,'#ffe08a',1)];
  // ---- when things happen
  const T0={up:2.3,land:4.35,form:9.0,aim:10.5,fire:12.0},H0=80;
  const ppos=t=>{const c=ease(3.15,4.5,t);return V(Math.sin(t*1.25+.4)*mixn(20,23,c),mixn(H0,YP+Math.sin(t*1.7)*8,c),mixn(56,ZP,c))};
  const wpos=t=>{const f=t-T0.land,y=f<0?-f*f*0+(-f)*150:0,rec=f>0?Math.exp(-f*5)*-5:0;return V(f>0?Math.sin((t-T0.land)*.75)*7*ease(0,1.2,f):0,y+rec+(f>.5?1.2+Math.sin(t*2.3)*.8:0),0)};
  const shots=[],tr=[],sk=[];const A=(t,p,v)=>shots.push([t,p,v]);
  const aimv=(t,p,sp)=>{let q=ppos(t),d=q.clone().sub(p),L=d.length();q=ppos(t+L/sp*.9);d=q.sub(p).normalize();return d.multiplyScalar(sp)};
  for(let t=.35;t<2.1;t+=.55)for(const s of [-1,1])for(let j=0;j<2;j++){const p=V(s*10+jx(t),H0,-52+22);A(t+j*.1,p,V(s*j*3,0,95))}
  function jx(t){return Math.sin(t*1.6)*13}
  for(const [t,n] of [[5.3,3],[6.4,3],[7.4,4]])for(let i=0;i<n;i++)for(const s of [-1,1]){const q=t+i*.13,w=wpos(q),p=V(w.x+s*18,w.y+36+15,20);const v=aimv(q,p,88);v.x+=(i-(n-1)/2)*s*5;A(q,p,v)}
  for(let i=0;i<8;i++){const q=8.0+i*.08,w=wpos(q),p=V(w.x-24,w.y+36+2,24),v=aimv(q,p,92);v.x+=(i-3.5)*4.5;A(q,p,v)}
  for(let i=0;i<4;i++)for(const s of [-1,1])for(const x of [-2.2,2.2]){const q=9.75+i*.2,p=V(s*18+x,38+(i%2?2:-2),22),v=aimv(q,p,92);v.x+=s*(6+i*4);A(q,p,v)}
  for(let t=.2;t<11.9;t+=.11){if(t>2.3&&t<4.9||t>8.95&&t<9.6)continue;tr.push(t)}
  // smoke: [start, life, from, velocity, size, color]
  const puffs=(t,n,p,sp,sz,c,up=8,l=1.1)=>{for(let i=0;i<n;i++){const a=i*2.4,q=rr(.5,1);sk.push([t+rr(0,.12),l*rr(.7,1.2),p.clone().add(V(rr(-3,3),rr(0,3),rr(-3,3))),V(Math.cos(a)*sp*q,up*rr(.3,1.2),Math.sin(a)*sp*q*.8),sz*rr(.6,1.2),c[i%c.length]])}};
  const DU=['#cdb393','#b99c7d','#e0caa8'],SMK=['#5c5158','#766a70','#4a4148'],FI=['#ff9a3c','#ffcf6a','#e8581f'];
  puffs(T0.land,46,V(0,1,4),52,9,DU,16,1.3);puffs(T0.form,44,V(0,26,0),26,11,SMK,20,1.25);puffs(T0.form,20,V(0,30,4),22,8,FI,16,.5);puffs(T0.form+.25,30,V(0,1,4),60,8,DU,12,1.2);
  for(let t=4.7;t<9;t+=.07)for(const s of [-1,1]){const w=wpos(t);sk.push([t,.7,V(w.x+s*11,1.5,6),V(s*rr(4,14),rr(3,8),55),rr(2,3.6),DU[Math.floor(rr(0,3))]])}
  S.update=t=>{const sp=78;S.land.position.z=(t*sp)%GHU-60;const c=ease(2.45,4.35,t),th=mixn(66,8,c)*Math.PI/180;S._th=th;
    const p=ppos(t),p2=ppos(t+.05),vx=(p2.x-p.x)/.05,vy=(p2.y-p.y)/.05;F.position.copy(p);F.userData.prop.rotation.z=t*47;fk.forEach((q,a)=>q.forEach((m,b)=>m.scale.set(1,1,1+.28*Math.sin(t*61+a*2+b)+.2*Math.sin(t*37+b*3))));F.rotation.set(vy*.008,-vx*.006,-vx*.024,'YXZ');
    const pv=ppos(t-.3);J.visible=t<3.5;{const u=Math.max(0,t-T0.up);const e=Math.min(1,t/.9);J.position.set(jx(t)*(1-ease(0,1,u)),H0+u*u*95,mixn(-190,-52,1-Math.pow(1-e,3))+u*u*20);J.rotation.set(-Math.min(1.2,u*1.3),0,-Math.cos(t*1.6)*.30,'YXZ')}
    const w=wpos(t);Wr.visible=t>3.5&&t<T0.form+.06;Wr.position.set(w.x,w.y+36,w.z);const k0=[5.3,6.4,7.4,8.0].reduce((a,q)=>a+(t>q?Math.exp(-(t-q)*6):0),0);Wr.rotation.set(-.05-.05*k0,Math.atan2(p.x-w.x,90)*.55,-Math.cos((t-T0.land)*.75)*.05,'YXZ');
    const f=t-T0.form;Sg.visible=f>.06;Sg.position.set(0,36-Math.exp(-Math.max(0,f)*6)*9+Math.sin(t*6)*.35,0);Sg.rotation.y=Math.atan2(p.x,120)*.35;Cn.rotation.x=mixn(-1.25,mixn(-.02,-.02,1),ease(T0.aim-.5,T0.aim+.55,t));Cn.scale.setScalar(mixn(.02,1,ease(.25,.7,f)));
    let i=0;for(const q of sk){const u=(t-q[0])/q[1];if(u<0||u>1)continue;if(i>=NS)break;const a=t-q[0],dr=1-Math.exp(-a*3);const z=q[4]*Math.sin(Math.min(1,u*1.25+.15)*Math.PI*.86+.25)*1.0;SI.setMatrixAt(i,M(q[2].x+q[3].x*dr*.5,Math.max(.5,q[2].y+q[3].y*a),q[2].z+(q[3].z>50?q[3].z*a:q[3].z*dr*.5),i,i*2,0,Math.max(.01,z*(1-u*u*u))));SI.setColorAt(i,new THREE.Color(q[5]));i++}for(;i<NS;i++)SI.setMatrixAt(i,M(0,-999,0));SI.instanceMatrix.needsUpdate=true;SI.instanceColor.needsUpdate=true;
    i=0;const m4=new THREE.Matrix4(),q4=new THREE.Quaternion();for(const [q,o,v] of shots){const a=t-q;if(a<0||a>2.6||i>=NR||(q<2.4&&t>2.95))continue;const P0=o.clone().addScaledVector(v,a);if(P0.z>240)continue;q4.setFromUnitVectors(V(0,0,1),v.clone().normalize());RI.setMatrixAt(i,m4.compose(P0,q4,V(1.0,1.0,1.15)).clone());RG[i].position.copy(P0);RG[i].rotation.x=-th;i++}for(;i<NR;i++){RI.setMatrixAt(i,M(0,-999,0));RG[i].position.y=-999}RI.instanceMatrix.needsUpdate=true;
    i=0;for(const q of tr){const a=t-q,o=ppos(q),tz=q<3?-46:10,ty=q<3?H0:mixn(44,40,0),L=(o.z-tz)/260;if(a<0||a>L)continue;const tx=q<3?jx(q)*.8+o.x*.2:wpos(q).x*.9+Math.sin(q*9)*4;for(const s of [-1,1]){if(i>=NT)break;const u=a/L;TI.setMatrixAt(i++,M(mixn(o.x+s*3.3,tx+s*2,u),mixn(o.y,ty,u),mixn(o.z-5,tz,u),0,0,0,1))}}for(;i<NT;i++)TI.setMatrixAt(i,M(0,-999,0));TI.instanceMatrix.needsUpdate=true;
    const on=(d,P0,a)=>{d.position.copy(a>.02?P0:V(0,-999,0));d.rotation.x=-th;d.material.uniforms.al.value=a};const lastT=tr.filter(q=>q<=t).pop()??-9,ga=Math.max(0,1-(t-lastT)/.06);[-1,1].forEach((s,j)=>{on(pg[j],V(p.x+s*3.3,p.y,p.z-5),ga);const jp=V(s*5,.4,-30).applyEuler(J.rotation).add(J.position);on(jf[j],jp,J.visible?.9+.1*Math.sin(t*50+j):0)});
    const mt=[5.3,5.43,5.56,6.4,6.53,6.66,7.4,7.53,7.66,7.79].reduce((a,q)=>t>=q?Math.max(a,1-(t-q)/.12):a,0);[-1,1].forEach((s,j)=>on(mz[j],V(w.x+s*18,w.y+51,21),mt));
    const ch=ease(T0.aim+.5,T0.fire,t),mu=V(0,0,34).applyEuler(Cn.rotation).add(V(0,15,-6)).applyEuler(Sg.rotation).add(Sg.position);on(mz[2],mu,f>0?ch*(.75+.25*Math.sin(t*40))*(t<T0.fire?1:0):0);on(mz[3],mu,0);const fl=t>=T0.fire?1:0;S.exp=1.12+(t>=T0.land&&t<T0.land+.12?.25:0)+(f>=0&&f<.16?.9*(1-f/.16):0)+fl*Math.min(9,(t-T0.fire)*60);
    const sh=(t>T0.land?Math.exp(-(t-T0.land)*4.5)*2.6:0)+(f>0?Math.exp(-f*5)*1.8:0)+(t>T0.aim+.5&&t<T0.fire?ch*.5:0);S._sh=V(Math.sin(t*71)*sh,Math.cos(t*83)*sh,0)};
  S.shadow=()=>[0,10,10,150];
  S.path=t=>{const c=ease(2.45,4.35,t),th=mixn(66,8,c)*Math.PI/180,d=mixn(178,212,c),p=ppos(t-.12),tg=V(p.x*mixn(.10,.34,c),mixn(H0,44+(p.y-35)*.25,c),0);if(S._sh)tg.add(S._sh);return [tg.clone().add(V(p.x*.10*c,Math.sin(th)*d,Math.cos(th)*d)),tg,44,-Math.cos(t*1.25+.4)*.03*c]};
  S.D=12.15;return S};

// the same moment with the camera only half way down
WORLDS.pvHalf=()=>{const S=WORLDS.pvClip(74,40);S.path=t=>{const th=44*Math.PI/180,d=205,tg=V(0,34,14);return [tg.clone().add(V(0,Math.sin(th)*d,Math.cos(th)*d)),tg,44,0]};return S};
