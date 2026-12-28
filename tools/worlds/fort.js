import {WORLDS} from './worlds.js'; import * as E from './engine.js'; import * as P from './props.js'; const {V,world,mesh,mat,path}=E;
// the flying fortress alone on flat magenta, for the campaign map
WORLDS.fort=()=>{const S=world({D:1,light:[-.45,.8,.55],fog:'#ff00ff',fog2:'#ff00ff',fd:0,shade:'#8a7a6c',top:'#ff00ff',hor:'#ff00ff',sunC:'#ff00ff',lit:'#ffffff'});
 const FT=P.fortress(),ca=mesh(FT.k,mat({id:8}));ca.rotation.y=.32;ca.scale.setScalar(.085);S.scene.add(ca);for(const q of FT.rot){const m=mesh(q.k,mat({id:15}));m.position.set(...q.at);if(q.tilt)m.rotation.x=q.tilt;ca.add(m)}
 S.path=()=>[V(0,1.4,10.2),V(0,.13,0),+(new URLSearchParams(location.search).get('fov')||20),0]; S.vig=0; S.line=.95; S.shadow=()=>[0,0,0,2.6]; return S};
