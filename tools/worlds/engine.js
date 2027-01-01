import * as THREE from './three.module.min.js';
export { THREE };
export const V=(x,y,z)=>new THREE.Vector3(x,y,z);
export const CFG={live:0};   // 1 = drawn live in the game: lighter noise, a shadow map every phone can write
let seed=1; export const srand=s=>{seed=s}; export const R=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646}; export const rr=(a,b)=>a+(b-a)*R();
const hsh=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)};
export const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return (hsh(i,j)*(1-u)+hsh(i+1,j)*u)*(1-v)+(hsh(i,j+1)*(1-u)+hsh(i+1,j+1)*u)*v};
export const fbm=(x,y,o=4)=>{let a=.5,s=0;for(let k=0;k<o;k++){s+=a*vn(x,y);x=x*2.03+17;y=y*2.03+9;a*=.5}return s};
export const sst=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
export const col=h=>new THREE.Color(h).convertLinearToSRGB().convertSRGBToLinear();   // kept as plain display values
THREE.ColorManagement.enabled=false;
const NOI=`
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
#ifdef LIVE
float n3(vec3 p){return .17+.66*n2(p.xy+p.z*1.7);}
#else
float n3(vec3 p){return (n2(p.xy+p.z*1.7)+n2(p.yz+p.x*1.3+7.)+n2(p.zx+p.y*1.9+13.))/3.;}
#endif
`;
export const U={uT:{value:0},uL:{value:V(.4,.7,.3)},uFog:{value:new THREE.Color()},uFog2:{value:new THREE.Color()},uFD:{value:.01},uFH:{value:new THREE.Vector3(0,1,0)},uSh:{value:new THREE.Color()},uLit:{value:new THREE.Color(1,1,1)},uSM:{value:null},uSMat:{value:new THREE.Matrix4()},uInkFar:{value:new THREE.Vector2(30,90)},uClip:{value:-1e9},uRef:{value:null},uRes:{value:new THREE.Vector2()},uSun:{value:V(0,.2,-1)},uTop:{value:new THREE.Color()},uHor:{value:new THREE.Color()},uSunC:{value:new THREE.Color()},uSunR:{value:.05},uSunG:{value:42},uShOn:{value:1},uJit:{value:.0045}};
const FOG=`
uniform vec3 uFog,uFog2,uFH,uSun;uniform float uFD;
float fogA(float d,float y){float f=1.-exp(-pow(d*uFD,1.35));float g=uFH.x*exp(-max(y-uFH.y,0.)*uFH.z)*(1.-exp(-d*.045));return clamp(f+g*(1.-f),0.,1.);}
vec3 fogC(vec3 dir){return mix(uFog,uFog2,pow(max(dot(normalize(dir),normalize(uSun)),0.),3.));}`;
// ---- solid things: flat drawn colour, one soft shade, one painted light
export function mat(o={}){
  return new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,side:o.side??THREE.DoubleSide,uniforms:{...U,uSway:{value:o.sway||0},uTex:{value:o.tex||0},uInk:{value:o.ink??1},uMid:{value:o.id??0},uGlow:{value:o.glow||0},uRough:{value:o.rough??.35},uMot:{value:o.mot??.14},uMap:{value:o.map||null}},defines:{...(o.map?{MAPPED:1}:{}),...(CFG.live?{LIVE:1}:{})},
  vertexShader:`
  in vec3 color;in float aId;out vec3 vC,vN,vP;out float vI,vD;out vec2 vU;out vec3 vO;uniform float uT,uSway;uniform float uMid;
  void main(){vec4 p=vec4(position,1.);vec3 n=normal;float hid=0.;vC=color;vU=uv;vO=position;
  #ifdef USE_INSTANCING
   p=instanceMatrix*p;{mat3 im=mat3(instanceMatrix);n=im*(n/vec3(dot(im[0],im[0]),dot(im[1],im[1]),dot(im[2],im[2])));}hid=fract(dot(instanceMatrix[3].xyz,vec3(.317,.71,.533)));
   #ifdef USE_INSTANCING_COLOR
    vC*=instanceColor;
   #endif
  #endif
  vec4 w=modelMatrix*p;float s=uSway*max(position.y,0.);w.x+=sin(uT*1.9+w.x*.35+w.z*.27)*s;w.z+=cos(uT*1.5+w.x*.3)*s*.5;
  vP=w.xyz;vN=normalize(mat3(modelMatrix)*n);vI=fract(aId*.137+hid+uMid*.0911+.01);vec4 v=viewMatrix*w;vD=-v.z;gl_Position=projectionMatrix*v;}`,
  fragmentShader:`precision highp float;in vec3 vC,vN,vP;in float vI,vD;in vec2 vU;in vec3 vO;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;
  uniform vec3 uL,uSh,uLit;uniform sampler2D uSM;uniform mat4 uSMat;uniform float uTex,uInk,uGlow,uRough,uMot,uClip,uT,uShOn,uJit;uniform vec2 uInkFar;
  #ifdef MAPPED
  uniform sampler2D uMap;
  #endif
  ${NOI}${FOG}
  #ifdef LIVE
  #define SMZ(t) dot(t,vec4(1.,1./255.,1./65025.,0.))
  #else
  #define SMZ(t) (t).r
  #endif
  float shd(vec3 p){vec4 q=uSMat*vec4(p,1.);vec3 c=q.xyz*.5+.5;if(uShOn<.5||c.x<0.||c.x>1.||c.y<0.||c.y>1.||c.z>1.)return 1.;vec2 j=(vec2(n2(p.xz*3.1),n2(p.zx*3.7+9.))-.5)*uJit;float s=0.;for(int i=0;i<4;i++){vec2 o=(vec2(float(i&1),float(i>>1))-.5)*.0011+j;s+=step(c.z-.0022,SMZ(texture(uSM,c.xy+o)));}return s*.25;}
  void main(){ if(vP.y<uClip)discard; vec3 n=normalize(vN);if(!gl_FrontFacing)n=-n; vec3 b=vC;
  #ifdef MAPPED
   vec4 tx=texture(uMap,vU);if(tx.a<.5)discard;b*=tx.rgb;
  #endif
   float ink=0.;
   if(uTex>.5&&uTex<1.5){float a=atan(vO.x,vO.z)*5.5;float k=n2(vec2(a*2.2,vO.y*.55+n2(vec2(a,vO.y))*1.2));float l=smoothstep(.09,.03,abs(k-.5));ink=l*.75;b*=.9+.2*n2(vec2(a,vO.y*.3));}
   if(uTex>1.5&&uTex<2.5){float y=vP.y*.55+n2(vP.xz*.09)*1.6;float l=n2(vec2(y*2.3,1.));b*=.8+.42*l;float c=fract(y*.8+n2(vP.xz*.35+y)*.16);ink=smoothstep(.07,.02,abs(c-.5))*.5*smoothstep(.35,.55,n2(vP.xz*.22+floor(y*.8)*3.7))*step(abs(n.y),.6);}
   if(uTex>2.5&&uTex<3.5){float s=smoothstep(.56,.62,n.y*.8+(n3(vP*vec3(.35,.12,.35))-.5)*.8+(vO.y-.5)*1.25);b=mix(b,vec3(.97,.98,1.),s);}
   if(uTex>3.5&&uTex<4.5){float c=fract(vO.y*uGlow+.001);ink=smoothstep(.06,.02,min(c,1.-c))*.8;}
   if(uTex>4.5&&uTex<5.5){vec2 q=vP.xz*1.15;vec2 i=floor(q),f=fract(q)-.5;float hh=h2(i);vec2 d=f-(vec2(h2(i+5.),h2(i+9.))-.5)*.5;float a=min(min(abs(d.x+.06-d.y*.5),abs(d.x)),abs(d.x-.06+d.y*.5));ink=step(.62,hh)*smoothstep(.02,.008,a)*step(abs(d.y),.09)*.55;}
   if(uTex>5.5&&uTex<6.5){float a=atan(vO.x,vO.z);float w1=sin(a*3.+vO.y*.22+uT*5.+sin(vO.y*.13)*1.6),w2=sin(a*5.+vO.y*.34+uT*7.3+2.*sin(vO.y*.09+1.));float q=w1*.6+w2*.4+(n2(vec2(vO.y*.6,a*2.))-.5)*.5;b=mix(b*.42,min(b*1.5,1.),smoothstep(-.12,.12,q));ink=smoothstep(.09,.03,abs(q+.02))*.55;}
   b*=1.+(n3(vP*.21+3.)-.5)*uMot*2.+(n3(vP*1.3)-.5)*uMot*.6;
   float nd=dot(n,normalize(uL))+(n3(vP*1.1)-.5)*uRough;float lit=smoothstep(.02,.1,nd)*shd(vP+n*.05);
   vec3 c=b*mix(uSh,uLit,lit);c=mix(c,min(b*uLit*1.16+.03,1.),lit*smoothstep(.72,.8,nd)*.55);
   float gl=uTex>3.5&&uTex<4.5?0.:max(uGlow,step(.985,vC.r)*step(.86,vC.g)*step(vC.b,.7));c=mix(c,b,clamp(gl,0.,1.));
   float fi=1.-smoothstep(uInkFar.x,uInkFar.y,vD);c=mix(c,c*.18,ink*uInk*fi);
   float f=fogA(vD,vP.y)*(1.-clamp(gl,0.,1.)*.6);c=mix(c,fogC(vP-cameraPosition),f);
   o0=vec4(c,uInk*fi*(1.-f*.92));o1=vec4(n.xy*.5+.5,vI,1./max(vD,.05));}`});
}
// ---- water: painted bands, drawn glints, the world mirrored in it
export function water(o={}){
  return new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,uniforms:{...U,uA:{value:new THREE.Color(o.a)},uB:{value:new THREE.Color(o.b)},uG:{value:new THREE.Color(o.g||'#ffffff')},uRf:{value:o.ref??.5},uGl:{value:o.glint??1},uSc:{value:o.scale??1},uFl:{value:new THREE.Vector2(...(o.flow||[.3,.2]))},uSw:{value:o.swell||0}},
  vertexShader:`out vec3 vP;out float vD;uniform float uT,uSw;void main(){vec4 w=modelMatrix*vec4(position,1.);w.y+=uSw*(sin(w.x*.18+uT*1.1)+sin(w.z*.23+uT*1.4+w.x*.05));vP=w.xyz;vec4 v=viewMatrix*w;vD=-v.z;gl_Position=projectionMatrix*v;}`,
  fragmentShader:`precision highp float;in vec3 vP;in float vD;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;uniform vec3 uA,uB,uG;uniform float uT,uRf,uGl,uSc,uClip;uniform sampler2D uRef;uniform vec2 uRes,uFl;${NOI}${FOG}
  void main(){if(uClip>-1e8)discard;vec2 p=vP.xz*uSc;float a=n2(p*vec2(.22,.5)+uFl*uT*.6);float b=n2(p*vec2(.5,1.6)-uFl*uT+a*2.);float m=smoothstep(.42,.58,a*.6+b*.4);vec3 c=mix(uA,uB,m);
   vec2 s=gl_FragCoord.xy/uRes;float w=(n2(vec2(p.x*.6,p.y*2.6)+uT*.7)-.5);vec3 r=texture(uRef,vec2(1.-s.x,s.y)*vec2(-1.,1.)+vec2(1.,0.)+vec2(w*.035,w*.05)*clamp(12./vD,.2,1.)).rgb;c=mix(c,r,uRf);
   float g=n2(vec2(p.x*.9,p.y*4.2)+vec2(uT*.35,uT*.8));float gg=smoothstep(.77,.82,g*(.75+.35*n2(p*.18+3.)))*uGl*smoothstep(130.,20.,vD)*smoothstep(3.,11.,vD);c=mix(c,uG,gg);
   float f=fogA(vD,vP.y);c=mix(c,fogC(vP-cameraPosition),f);o0=vec4(c,.75*(1.-f));o1=vec4(.5,1.,.97,1./max(vD,.05));}`});
}
// ---- renderer
export class Stage{
  constructor(w,h,ss){this.w=Math.round(w*ss);this.h=Math.round(h*ss);this.ss=ss;const c=this.c=document.createElement('canvas');document.body.append(c);
    const r=this.r=new THREE.WebGLRenderer({canvas:c,antialias:false,preserveDrawingBuffer:true});r.setPixelRatio(1);r.setSize(this.w,this.h,false);r.autoClear=false;r.outputColorSpace=THREE.LinearSRGBColorSpace;r.toneMapping=THREE.NoToneMapping;
    const o={minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,type:THREE.HalfFloatType};this.g=new THREE.WebGLRenderTarget(this.w,this.h,{...o,count:2});
    this.rf=new THREE.WebGLRenderTarget(this.w>>1,this.h>>1,{type:THREE.HalfFloatType,count:2});this.sm=CFG.live?new THREE.WebGLRenderTarget(1536,1536,{...o,type:THREE.UnsignedByteType}):new THREE.WebGLRenderTarget(2048,2048,{...o,type:THREE.FloatType,format:THREE.RedFormat});
    U.uSM.value=this.sm.texture;U.uRef.value=this.rf.textures[0];U.uRes.value.set(this.w,this.h);
    this.dm=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,side:THREE.DoubleSide,uniforms:{},vertexShader:`out float z;void main(){vec4 p=vec4(position,1.);
      #ifdef USE_INSTANCING
      p=instanceMatrix*p;
      #endif
      gl_Position=projectionMatrix*modelViewMatrix*p;z=gl_Position.z*.5+.5;}`,fragmentShader:`precision highp float;in float z;out vec4 o;void main(){${CFG.live?'vec3 e=fract(min(z,.99999)*vec3(1.,255.,65025.));e.xy-=e.yz/255.;o=vec4(e,1.);':'o=vec4(z);'}}`});
    this.lc=new THREE.OrthographicCamera();this.q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),null);this.q.frustumCulled=false;this.qs=new THREE.Scene();this.qs.add(this.q);this.qc=new THREE.Camera();
    this.sky=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,depthTest:false,depthWrite:false,uniforms:{...U,uInv:{value:new THREE.Matrix4()},uStar:{value:0}},vertexShader:`out vec3 d;uniform mat4 uInv;void main(){vec4 p=uInv*vec4(position.xy,1.,1.);d=p.xyz/p.w-cameraPosition;gl_Position=vec4(position.xy,1.,1.);}`,
      fragmentShader:`precision highp float;in vec3 d;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;uniform vec3 uTop,uHor,uSunC,uFog;uniform float uSunR,uStar,uSunG;${NOI}uniform vec3 uSun;void main(){vec3 v=normalize(d);float w=(n2(v.xy*vec2(3.,9.))-.5)*.09;vec3 c=mix(uHor,uTop,smoothstep(-.02,.62,v.y+w));float s=dot(v,normalize(uSun));float a=acos(clamp(s,-1.,1.));
      c=mix(c,uSunC,exp(-a*a/(uSunR*uSunR*uSunG))*.6);c=mix(c,uSunC,smoothstep(uSunR*1.03,uSunR*.97,a));
      if(uStar>0.){vec2 g=vec2(atan(v.x,-v.z)*60.,v.y*60.);vec2 i=floor(g);float h=h2(i);vec2 f=fract(g)-.5-(vec2(h2(i+3.),h2(i+7.))-.5)*.7;c+=uStar*step(.86,h)*smoothstep(.10*h,.03,length(f))*smoothstep(.05,.3,v.y);}
      o0=vec4(c,0.);o1=vec4(.5,.5,0.,1e-5);}`});
    this.post=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,depthTest:false,depthWrite:false,uniforms:{a:{value:this.g.textures[0]},b:{value:this.g.textures[1]},px:{value:new THREE.Vector2(1/this.w,1/this.h)},k:{value:ss},uInkC:{value:new THREE.Color('#17110f')},uLine:{value:1},uLap:{value:1},uT:U.uT,uVig:{value:.25}},vertexShader:`out vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`,
      fragmentShader:`precision highp float;in vec2 u;out vec4 o;uniform sampler2D a,b;uniform vec2 px;uniform float k,uLine,uLap,uVig;uniform vec3 uInkC;${NOI}
      void main(){vec2 w=(vec2(n2(u*vec2(55.,98.)),n2(u*vec2(55.,98.)+31.))-.5)*px*k*2.2;vec2 p=u+w;vec4 c=texture(a,p),g=texture(b,p);float z=g.w;
       float far=smoothstep(1./14.,1./70.,z);vec2 pw=(vec2(n2(u*vec2(130.,231.)),n2(u*vec2(130.,231.)+77.))-.5)*px*k*5.*far;vec3 cc=texture(a,p+pw).rgb;
       float e=0.;for(int i=0;i<12;i++){int q=i%4;int ring=i/4;float r=(ring==0?.8:(ring==1?1.7:2.7))*k*uLine;vec2 dr=q==0?vec2(1,0):(q==1?vec2(0,1):(q==2?vec2(.707,.707):vec2(.707,-.707)));vec4 s=texture(b,p+dr*px*r),t=texture(b,p-dr*px*r);float zm=max(z,max(s.w,t.w));
         float al=2.9*k*uLine*clamp(pow(zm*7.,.5),.27,1.);if(r>al+.35*k&&ring>0)continue;
         float lap=abs(s.w+t.w-2.*z)/zm*uLap;float ed=smoothstep(.05,.10,lap);
         if(abs(s.z-t.z)>.004||abs(s.z-g.z)>.004)ed=max(ed,smoothstep(.004,.012,lap)*.9+.0);
         float cr=smoothstep(.30,.5,length(s.xy-t.xy))*step(abs(s.z-t.z),.004)*.55*step(float(ring),.5);
         float ik=c.a;if(s.w>z)ik=max(ik,texture(a,p+dr*px*r).a);if(t.w>z)ik=max(ik,texture(a,p-dr*px*r).a);e=max(e,max(ed,cr)*ik);}
       vec3 f=mix(cc,uInkC,clamp(e,0.,1.));o=vec4(f,1.);}`});
    this.out=new THREE.WebGLRenderTarget(this.w,this.h,{type:THREE.HalfFloatType,depthBuffer:false});
    this.fin=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,depthTest:false,depthWrite:false,uniforms:{a:{value:this.out.texture},uExp:{value:1},uVig:{value:.3}},vertexShader:`out vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`precision highp float;in vec2 u;out vec4 o;uniform sampler2D a;uniform float uExp,uVig;${NOI}void main(){vec3 c=texture(a,u).rgb*uExp;float g=n2(u*vec2(700.,1244.))*.5+n2(u*vec2(260.,460.))*.5;c*=1.+(g-.5)*.07;vec2 v=(u-.5)*vec2(1.,1.1);c*=1.-uVig*smoothstep(.12,.55,dot(v,v)*1.4);o=vec4(c,1.);}`});
  }
  full(m,t){this.q.material=m;this.r.setRenderTarget(t);this.r.render(this.qs,this.qc)}
  frame(S,t){const r=this.r,cam=S.cam;U.uT.value=t;S.update&&S.update(t);const [p,l,f,roll]=S.path(t);cam.fov=f||60;cam.aspect=this.w/this.h;cam.near=S.near||.08;cam.far=S.far||900;cam.updateProjectionMatrix();cam.position.copy(p);cam.up.set(Math.sin(roll||0),Math.cos(roll||0),0);cam.lookAt(l);cam.updateMatrixWorld();
    S.apply();this.sky.uniforms.uStar.value=S.stars||0;this.post.uniforms.uLine.value=S.line||1;this.post.uniforms.uLap.value=S.lap||1;this.fin.uniforms.uVig.value=S.vig??.3;this.fin.uniforms.uExp.value=S.exp||1;
    // shadows
    if(S.shadow){const [x,y,z,s]=S.shadow(p,l),L=U.uL.value.clone().normalize(),lc=this.lc;Object.assign(lc,{left:-s,right:s,top:s,bottom:-s,near:1,far:s*6});lc.position.set(x,y,z).addScaledVector(L,s*3);lc.up.set(0,1,.01);lc.lookAt(x,y,z);lc.updateMatrixWorld();lc.updateProjectionMatrix();U.uSMat.value.multiplyMatrices(lc.projectionMatrix,lc.matrixWorldInverse);
      const hid=[];S.scene.traverse(o=>{if(o.isMesh&&o.userData.nosh&&o.visible){o.visible=false;hid.push(o)}});S.scene.overrideMaterial=this.dm;r.setRenderTarget(this.sm);r.setClearColor(0xffffff,1);r.clear();r.render(S.scene,lc);S.scene.overrideMaterial=null;hid.forEach(o=>o.visible=true);U.uShOn.value=1}else U.uShOn.value=0;
    const inv=this.sky.uniforms.uInv.value;
    if(S.mirror!==undefined){const m=S.mc||(S.mc=new THREE.PerspectiveCamera());m.fov=cam.fov;m.aspect=cam.aspect;m.near=.1;m.far=cam.far;m.position.set(p.x,2*S.mirror-p.y,p.z);m.up.set(0,1,0);m.lookAt(l.x,2*S.mirror-l.y,l.z);m.updateProjectionMatrix();
      const pm=m.projectionMatrix.clone();m.projectionMatrix.premultiply(new THREE.Matrix4().makeScale(1,-1,1));m.projectionMatrixInverse.copy(m.projectionMatrix).invert();m.updateMatrixWorld();m.matrixWorldInverse.copy(m.matrixWorld).invert();
      U.uClip.value=S.mirror-.02;const wt=[];S.scene.traverse(o=>{if(o.isMesh&&o.material.uniforms&&o.material.uniforms.uRf&&o.visible){o.visible=false;wt.push(o)}});r.setRenderTarget(this.rf);r.clear();inv.multiplyMatrices(m.matrixWorld,m.projectionMatrixInverse);this.qc.position.copy(m.position);this.skyDraw(m,S);r.render(S.scene,m);U.uClip.value=-1e9;wt.forEach(o=>o.visible=true);m.projectionMatrix.copy(pm)}
    r.setRenderTarget(this.g);r.setClearColor(0,1);r.clear();inv.multiplyMatrices(cam.matrixWorld,cam.projectionMatrixInverse);this.skyDraw(cam,S);r.render(S.scene,cam);
    this.full(this.post,this.out);if(S.fx){S.fxU.uZ.value=this.g.textures[1];S.fxU.uRs.value.set(this.w,this.h);r.setRenderTarget(this.out);r.render(S.fx,cam)}this.full(this.fin,null)}
  skyDraw(c,S){const r=this.r;this.sky.uniforms.cameraPosition;const t=r.getRenderTarget();this.q.material=this.sky;this.qc.matrixWorld.setPosition(c.position);this.qc.matrixAutoUpdate=false;this.qc.matrixWorldAutoUpdate=false;r.render(this.qs,this.qc);this.qc.matrixWorld.identity();if(S.bg)r.render(S.bg,c);r.clearDepth()}
}
// ---- things to build with
export class Kit{
  constructor(){this.p=[];this.n=[];this.c=[];this.i=[];this.u=[]}
  add(g,m,c,id=0){g=g.index?g.toNonIndexed():g;const P=g.attributes.position,N=g.attributes.normal,UV=g.attributes.uv,nm=new THREE.Matrix3().getNormalMatrix(m||new THREE.Matrix4()),v=V(0,0,0);c=c instanceof THREE.Color?c:new THREE.Color(c||'#fff');
    for(let k=0;k<P.count;k++){v.fromBufferAttribute(P,k);if(m)v.applyMatrix4(m);this.p.push(v.x,v.y,v.z);v.fromBufferAttribute(N,k).applyMatrix3(nm).normalize();this.n.push(v.x,v.y,v.z);this.c.push(c.r,c.g,c.b);this.i.push(id);UV?this.u.push(UV.getX(k),UV.getY(k)):this.u.push(0,0)}return this}
  geo(){const g=new THREE.BufferGeometry(),f=(a,n)=>new THREE.Float32BufferAttribute(a,n);g.setAttribute('position',f(this.p,3));g.setAttribute('normal',f(this.n,3));g.setAttribute('color',f(this.c,3));g.setAttribute('aId',f(this.i,1));g.setAttribute('uv',f(this.u,2));g.computeBoundingSphere();return g}
}
const _q=new THREE.Quaternion(),_e=new THREE.Euler();
export const M=(x=0,y=0,z=0,rx=0,ry=0,rz=0,sx=1,sy,sz)=>new THREE.Matrix4().compose(V(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz)),V(sx,sy??sx,sz??sx));
export const smoothN=g=>{const h=g.clone();h.deleteAttribute('uv');h.deleteAttribute('normal');const P=h.attributes.position,map={},acc=[];const key=i=>[P.getX(i),P.getY(i),P.getZ(i)].map(v=>Math.round(v*1e3)).join();const a=V(0,0,0),b=V(0,0,0),c=V(0,0,0);for(let i=0;i<P.count;i+=3){a.fromBufferAttribute(P,i);b.fromBufferAttribute(P,i+1);c.fromBufferAttribute(P,i+2);b.sub(a);c.sub(a);b.cross(c);for(let k=0;k<3;k++){const q=key(i+k);(map[q]||(map[q]=V(0,0,0))).add(b)}}const N=new Float32Array(P.count*3);for(let i=0;i<P.count;i++){const v=map[key(i)].clone().normalize();N.set([v.x,v.y,v.z],i*3)}h.setAttribute('normal',new THREE.BufferAttribute(N,3));return h};
export const bump=(g,f,flat)=>{g=g.index?g.toNonIndexed():g.clone();const P=g.attributes.position,v=V(0,0,0);for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i);const q=f(v);P.setXYZ(i,q.x,q.y,q.z)}if(flat){g.computeVertexNormals();return g}return smoothN(g)};
export const ball=(d=3)=>new THREE.IcosahedronGeometry(1,d);
export const cyl=(a,b,h,s=14,hs=1,open=false)=>{const g=new THREE.CylinderGeometry(a,b,h,s,hs,open);g.translate(0,h/2,0);return g};
export const lathe=(pts,s=24)=>smoothN(new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(...p)),s).toNonIndexed());
export const tube=(pts,r0,r1,seg=14,rs=7)=>{const c=new THREE.CatmullRomCurve3(pts.map(p=>V(...p)));const g=new THREE.TubeGeometry(c,seg,1,rs,false);const P=g.attributes.position,N=g.attributes.normal;for(let i=0;i<=seg;i++){const u=i/seg,r=r0+(r1-r0)*u,o=c.getPointAt(u);for(let j=0;j<=rs;j++){const k=i*(rs+1)+j;P.setXYZ(k,o.x+N.getX(k)*r,o.y+N.getY(k)*r,o.z+N.getZ(k)*r)}}return g.toNonIndexed()};
export const mesh=(k,m,o={})=>{const x=new THREE.Mesh(k.geo?k.geo():k,m);x.frustumCulled=false;Object.assign(x.userData,o);return x};
export const inst=(k,m,list,o={})=>{const g=k.geo?k.geo():k,x=new THREE.InstancedMesh(g,m,list.length);list.forEach((q,i)=>{x.setMatrixAt(i,q[0]);x.setColorAt(i,q[1]?(q[1] instanceof THREE.Color?q[1]:new THREE.Color(q[1])):new THREE.Color(1,1,1))});x.frustumCulled=false;Object.assign(x.userData,o);return x};
export function ground(w,d,nx,nz,h,c,cx=0,cz=0,pw=1){const g=new THREE.PlaneGeometry(1,1,nx,nz);g.rotateX(-Math.PI/2);const P=g.attributes.position,C=[],I=[];const wx=u=>Math.sign(u)*Math.pow(Math.abs(u)*2,pw)*w/2;for(let i=0;i<P.count;i++){const x=cx+wx(P.getX(i)),z=cz+P.getZ(i)*d,y=h(x,z);P.setXYZ(i,x,y,z)}g.computeVertexNormals();const N=g.attributes.normal;for(let i=0;i<P.count;i++){const q=new THREE.Color(c(P.getX(i),P.getZ(i),P.getY(i),N.getY(i)));C.push(q.r,q.g,q.b);I.push(0)}g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));g.setAttribute('aId',new THREE.Float32BufferAttribute(I,1));return g}
const TL=new THREE.TextureLoader();export const texs={};export const loadTex=async n=>{const t=await TL.loadAsync(CFG.live?(CFG.at||'')+n.replace('.png','.webp'):n);t.colorSpace=THREE.NoColorSpace;t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;texs[n]=t;return t};
// painted cumulus from the game's own title sky, tinted to each world
export function cloud(S,n,x,y,z,w,tint='#ffffff',shade='#b9c4cc',a=1,flip){const t=texs[`sky/k${String(n).padStart(2,'0')}.png`],r=t.image.height/t.image.width;const m=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthTest:false,depthWrite:false,side:THREE.DoubleSide,uniforms:{...U,m:{value:t},A:{value:new THREE.Color(tint)},B:{value:new THREE.Color(shade)},al:{value:a}},vertexShader:`out vec2 u;out float y;void main(){u=uv;y=uv.y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`precision highp float;in vec2 u;in float y;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;uniform sampler2D m;uniform vec3 A,B,uHor;uniform float al;void main(){vec4 t=texture(m,u);float l=smoothstep(.45,1.,dot(t.rgb,vec3(.5,.35,.15)));vec3 c=mix(B,A,l);c=mix(uHor,c,smoothstep(0.,.5,y)*.75+.25);o0=vec4(c,0.);o0.a=t.a*al*smoothstep(0.,.1,y);o1=vec4(.5,.5,0.,o0.a);}`});
  // keep the depth buffer saying "sky": blend only the picture
  m.blending=THREE.CustomBlending;m.blendSrc=THREE.SrcAlphaFactor;m.blendDst=THREE.OneMinusSrcAlphaFactor;m.blendSrcAlpha=THREE.ZeroFactor;m.blendDstAlpha=THREE.OneFactor;
  const q=new THREE.Mesh(new THREE.PlaneGeometry(w,w*r),m);q.position.set(x,y+w*r/2,z);q.scale.x=flip?-1:1;q.frustumCulled=false;(S.bg||(S.bg=new THREE.Scene())).add(q);return q}
// soft things drawn over the ink: mist, light shafts, floating specks
export function fxInit(S){S.fx=new THREE.Scene();S.fxU={uZ:{value:null},uRs:{value:new THREE.Vector2()}}}
export function puff(S,kind,x,y,z,w,h,c,a,o={}){if(!S.fx)fxInit(S);const m=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthTest:false,depthWrite:false,side:THREE.DoubleSide,blending:o.add?THREE.AdditiveBlending:THREE.NormalBlending,uniforms:{...U,...S.fxU,C:{value:new THREE.Color(c)},al:{value:a},sp:{value:o.speed||.1},sd:{value:R()*50}},vertexShader:`out vec2 u;out float d;void main(){u=uv;vec4 v=modelViewMatrix*vec4(position,1.);d=-v.z;gl_Position=projectionMatrix*v;}`,
  fragmentShader:`precision highp float;in vec2 u;in float d;out vec4 o;uniform sampler2D uZ;uniform vec2 uRs;uniform vec3 C;uniform float al,uT,sp,sd;${NOI}void main(){float z=1./texture(uZ,gl_FragCoord.xy/uRs).w;float s=clamp((z-d)/${(o.soft||3).toFixed(1)},0.,1.)*smoothstep(.3,3.,d);float k;
   ${kind==='mist'?'vec2 q=vec2(u.x*3.+uT*sp+sd,u.y*1.4+sd);float n=n2(q*2.)*.6+n2(q*5.)*.4;k=smoothstep(.25,.7,n*(1.15-abs(u.y-.42)*2.1))*smoothstep(0.,.18,u.x)*smoothstep(1.,.82,u.x)*smoothstep(0.,.1,u.y)*smoothstep(1.,.8,u.y);':kind==='shaft'?'float n=n2(vec2(u.x*7.+sd,uT*.15));k=smoothstep(0.,.3,u.x)*smoothstep(1.,.7,u.x)*(.35+.65*n)*smoothstep(0.,.35,u.y)*smoothstep(1.05,.75,u.y);':'float r=length(u-.5)*2.;k=smoothstep(1.,.0,r);k*=k;'}
   o=vec4(C,al*k*s);}`});const q=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);q.position.set(x,y,z);if(o.rz)q.rotation.z=o.rz;if(o.ry)q.rotation.y=o.ry;if(o.rx)q.rotation.x=o.rx;q.frustumCulled=false;q.renderOrder=-Math.round(o.order??-z);S.fx.add(q);return q}
export function specks(S,n,box,c,size,a,vel,o={}){if(!S.fx)fxInit(S);const g=new THREE.BufferGeometry(),P=[];for(let i=0;i<n;i++)P.push(R(),R(),R());g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));const m=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthTest:false,depthWrite:false,blending:o.add?THREE.AdditiveBlending:THREE.NormalBlending,uniforms:{...U,...S.fxU,b0:{value:V(...box[0])},b1:{value:V(...box[1])},vv:{value:V(...vel)},C:{value:new THREE.Color(c)},sz:{value:size},al:{value:a}},vertexShader:`uniform vec3 b0,b1,vv;uniform float uT,sz;uniform vec2 uRs;out float d,s;void main(){vec3 q=fract(position+vv*uT/b1);q=b0+q*b1;q.x+=sin(uT*1.3+position.y*40.)*.25;q.y+=cos(uT*1.1+position.x*40.)*.15;vec4 v=viewMatrix*vec4(q,1.);d=-v.z;s=.5+position.x;gl_Position=projectionMatrix*v;gl_PointSize=clamp(sz*s*uRs.y/max(d,.4),1.,uRs.y*.05);}`,fragmentShader:`precision highp float;in float d,s;out vec4 o;uniform sampler2D uZ;uniform vec2 uRs;uniform vec3 C;uniform float al;void main(){float z=1./texture(uZ,gl_FragCoord.xy/uRs).w;if(z<d||d<.3)discard;float r=length(gl_PointCoord-.5)*2.;o=vec4(C,al*smoothstep(1.,${o.soft?'0.':'.6'},r)*smoothstep(.3,1.4,d));}`});const p=new THREE.Points(g,m);p.frustumCulled=false;p.renderOrder=999;S.fx.add(p);return p}
// a camera that never stops moving forward
export const path=(P,L,D,fov=60,o={})=>{const a=new THREE.CatmullRomCurve3(P.map(p=>V(...p)),false,'centripetal'),b=new THREE.CatmullRomCurve3(L.map(p=>V(...p)),false,'centripetal');return t=>{let u=Math.min(1,Math.max(0,t/D));u=o.ease?u+(u*u*(3-2*u)-u)*o.ease:u;const p=a.getPointAt(u),l=b.getPoint(u);p.y+=Math.sin(t*2.1)*(o.bob??.03);p.x+=Math.sin(t*1.3)*(o.bob??.03);return [p,l,Array.isArray(fov)?fov[0]+(fov[1]-fov[0])*u:fov,(o.roll||0)*Math.sin(u*Math.PI)]}};
export function world(o){const S={scene:new THREE.Scene(),cam:new THREE.PerspectiveCamera(),...o};S.apply=()=>{const c=(u,v)=>u.value.set(v);U.uJit.value=o.jit??.0045;U.uL.value.set(...o.light);c(U.uFog,o.fog);c(U.uFog2,o.fog2||o.fog);U.uFD.value=o.fd;U.uFH.value.set(...(o.fh||[0,0,1]));c(U.uSh,o.shade);c(U.uLit,o.lit||'#ffffff');U.uSun.value.set(...(o.sun||o.light));c(U.uTop,o.top);c(U.uHor,o.hor);c(U.uSunC,o.sunC||'#ffffff');U.uSunR.value=o.sunR||.001;U.uSunG.value=o.sunG||42;U.uInkFar.value.set(...(o.inkFar||[25,90]))};return S}
