# The paperwork-and-cockpit look (GEAUX, Dec 24-25): cuts his two sheets and builds the new Hangar and flight screen. Usage: ui3_apply.py in.html out.html
import sys, io, base64, cv2, numpy as np
sys.path.insert(0,'tools'); from cut_sheet3 import pieces
from PIL import Image
P=[a for _,a in pieces('art/uikit3/cockpit_sheet.png',250,0)]; D=[a for _,a in pieces('art/uikit3/docs_sheet.png',250,1)]
def b64(a,k=1.0):
    im=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA))
    if k!=1: im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    o=io.BytesIO(); im.save(o,'WEBP',quality=90,method=6); return 'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
def lens(a):    # the glass and its dark collar, without the metal: the little health lamps
    h,w=a.shape[:2]; yy,xx=np.mgrid[:h,:w]; r=np.hypot(xx-w/2+.5,yy-h/2+.5); c=a.copy(); c[...,3]=(np.clip(60-r,0,1)*255).astype(np.uint8); q=62; return c[h//2-q:h//2+q,w//2-q:w//2+q]
def tab(a): return a[0:64,20:252]
A=dict(btnR=P[2],btnRp=P[3],btnC=P[4],btnCp=P[5],sq=P[0],sqp=P[1],togD=P[6],togU=P[7],lampG=P[8],lampR=P[9],lampK=P[10],ringL=P[11],radio0=P[12],radio1=P[13],ringS=P[14],plate=P[15],tube=P[16],fill=P[17],
  lensG=lens(P[8]),lensR=lens(P[9]),lensK=lens(P[10]),file=D[0],orders=D[1],form=D[2],log=D[3],label=D[4],tabF=tab(D[5]),tabB=tab(D[6]),clip=D[7],pclip=D[8],circ=D[9],tick=D[10],cross=D[11],pin=D[12],line=D[13])
def icon(x0,y0,x1,y1):   # lift an icon off its cream dial: everything the cream outside can reach goes
    g=cv2.imread('art/upg/gauges_sheet.png')[y0:y1,x0:x1].copy(); h,w=g.shape[:2]; m=np.zeros((h+2,w+2),np.uint8)
    for sx,sy in ((1,1),(w-2,1),(1,h-2),(w-2,h-2)): cv2.floodFill(g.copy(),m,(sx,sy),0,(38,)*3,(60,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE)
    a=255-m[1:-1,1:-1]; n,l,st,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8)); a=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8); return np.dstack([g,cv2.GaussianBlur(a,(3,3),0)])
A.update(iArmor=icon(192,212,408,362),iEngine=icon(700,186,832,390),iGuns=icon(1178,186,1296,386),std1358=cv2.resize(cv2.imread('art/brief/orp_full/pose1.png',cv2.IMREAD_UNCHANGED),None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA))
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
font=lambda n:base64.b64encode(open(f'/home/claude/uinew/f/{n}','rb').read()).decode()
FE=font('fontsource-special-elite-5.3.1/package/files/special-elite-latin-400-normal.woff2'); FS=font('fontsource-saira-stencil-one-5.3.1/package/files/saira-stencil-one-latin-400-normal.woff2')
r("const UI = {}; for (const k in UIK)","\n".join(f"UIK.n_{k} = '{b64(a)}';" for k,a in A.items())+"\nconst UI = {}; for (const k in UIK)")
U=lambda k:'${UIK.n_'+k+'}'
css=f"""
@font-face{{font-family:Typed;src:url(data:font/woff2;base64,{FE}) format('woff2')}}@font-face{{font-family:Panel;src:url(data:font/woff2;base64,{FS}) format('woff2')}}
.hg3,.pf,.of4{{--u:calc(1px*var(--s,1));color:#2b1a10}}
.hg3{{position:relative;height:calc(118*var(--u));margin-top:calc(58*var(--u))}}.hg3>*,.pf>*,.of4>*{{position:absolute;box-sizing:border-box;margin:0}}
.hg3 .file{{left:calc(5*var(--u));top:0;width:calc(226*var(--u));height:calc(109*var(--u));padding:0;border:0;background:url({U('file')}) center/100% 100% no-repeat;font-family:Typed,monospace;color:#2b1a10;text-align:left;cursor:pointer}}
.hg3 .file>*{{position:absolute;white-space:nowrap}}.hg3 .no{{left:calc(18*var(--u));width:calc(49*var(--u));top:calc(7*var(--u));text-align:center;font-size:calc(9.5*var(--u));line-height:1}}
.hg3 .ph{{left:calc(37.4*var(--u));top:calc(38.6*var(--u));width:calc(52*var(--u));height:calc(51.7*var(--u));clip-path:polygon(17% 0,83% 0,100% 17%,100% 83%,83% 100%,17% 100%,0 83%,0 17%);filter:sepia(.28) saturate(.85)}}
.hg3 .ln{{left:calc(99.5*var(--u));width:calc(91*var(--u));overflow:hidden;font-size:calc(9.6*var(--u));line-height:1.25}}.hg3 .ln.nm3{{font-size:calc(12*var(--u))}}
.hg3 .r3{{right:calc(5*var(--u));width:calc(120*var(--u))}}
.pf{{position:absolute;inset:0;font-family:Typed,monospace}}.pf .sh{{left:calc(7*var(--u));top:calc(12*var(--u));width:calc(346*var(--u));height:calc(622*var(--u));border-style:solid;border-width:calc(20*var(--u));border-image:url({U('orders')}) 60 fill / calc(22*var(--u)) stretch}}
.pf .cl{{left:calc(130*var(--u));top:calc(1*var(--u));width:calc(100*var(--u));height:calc(54*var(--u));background:url({U('clip')}) center/contain no-repeat}}
.pf .nm4{{left:calc(27*var(--u));top:calc(56*var(--u));width:calc(212*var(--u));height:calc(27*var(--u));border:0;background:none;padding:0;font:calc(21*var(--u))/1.2 Typed,monospace;color:#2b1a10;border-radius:0;min-height:0;box-shadow:none}}.pf .nm4:focus{{outline:none;background:rgba(163,42,30,.12)}}
.pf .t4{{font-size:calc(12*var(--u));line-height:1.2;white-space:nowrap}}.pf .rt{{right:calc(27*var(--u));text-align:right}}.pf .lt{{left:calc(27*var(--u))}}
.pf .tick{{color:#a32a1e}}
.tb4{{border-style:solid;border-width:calc(4*var(--u)) calc(11*var(--u));border-image:url({U('tube')}) 27 46 fill / calc(4.6*var(--u)) calc(8*var(--u)) stretch;display:block}}.tb4 i{{display:block;height:100%;margin:0 calc(-3*var(--u));}}.tb4 i{{display:flex}}.tb4 i b.gr{{background:#e8b23a;box-shadow:inset 0 calc(2*var(--u)) 0 #f6d479;border-radius:0}}.tb4 i b{{display:block;height:100%;background:#6fa53c;box-shadow:inset 0 calc(2*var(--u)) 0 #93c25c;border-radius:calc(1.5*var(--u))}}.tb4.xp i b{{background:#d79a24;box-shadow:inset 0 calc(2*var(--u)) 0 #efc25a}}
.pf .bx{{border:calc(1.4*var(--u)) solid #5f7a87;background:rgba(95,122,135,.1)}}
.pf .bod{{left:calc(27*var(--u));top:calc(150*var(--u));width:calc(136*var(--u));height:calc(252*var(--u))}}.pf .bod img{{position:absolute;left:0;right:0;margin:auto;bottom:calc(5*var(--u));height:calc(240*var(--u));max-width:none}}.pf .bod img.pic{{height:auto;width:calc(126*var(--u));bottom:calc(60*var(--u))}}
.pf .sr{{left:calc(173*var(--u));width:calc(160*var(--u));height:calc(76*var(--u))}}.pf .sr>*{{position:absolute}}.pf .sr img{{left:0;top:calc(3*var(--u));width:calc(34*var(--u));height:calc(34*var(--u));object-fit:contain}}.pf .sr .k{{left:calc(42*var(--u));top:calc(4*var(--u));font-size:calc(14*var(--u));line-height:1.1}}.pf .sr .v{{left:calc(42*var(--u));top:calc(21*var(--u));font-size:calc(11*var(--u));color:#5b4632;white-space:nowrap}}.pf .sr .tb4{{left:0;right:0;top:calc(41*var(--u));height:calc(21*var(--u));box-sizing:border-box}}
.pf .gs{{top:calc(426*var(--u));width:calc(95.5*var(--u));height:calc(60*var(--u))}}.pf .gs span{{position:absolute;left:0;right:0;text-align:center;font-size:calc(8.8*var(--u));line-height:1.1;white-space:nowrap;letter-spacing:-.02em}}.pf .g1{{bottom:calc(18*var(--u));color:#2b1a10}}.pf .g2{{bottom:calc(5*var(--u));color:#8a5a00}}
.pf .gk{{display:inline-block;width:calc(10*var(--u));height:calc(8*var(--u));margin-left:calc(8*var(--u));background:#e8b23a;border:calc(1.2*var(--u)) solid #2b1a10;vertical-align:baseline}}
.pf .pk{{left:calc(27*var(--u));right:calc(27*var(--u));padding:calc(9*var(--u)) calc(10*var(--u));border:0;background:url({U('log')}) center/100% 100% no-repeat;font:calc(14*var(--u))/1.2 Typed,monospace;color:#2b1a10;text-align:left;height:calc(44*var(--u));cursor:pointer}}
.of4{{position:relative;height:calc(176*var(--u))}}.of4 .sh{{left:calc(7*var(--u));top:0;width:calc(346*var(--u));height:calc(112*var(--u));border-style:solid;border-width:calc(14*var(--u));border-image:url({U('orders')}) 60 fill / calc(20*var(--u)) stretch}}.of4 .t4{{font-family:Typed,monospace;line-height:1.2;white-space:nowrap}}
.b3{{background:none;border-style:solid;border-width:calc(9*var(--u)) calc(14*var(--u));border-image:url({U('btnC')}) 44 66 44 66 fill / calc(14*var(--u)) calc(21*var(--u)) stretch;border-radius:0;color:#2b1a10;font:calc(11*var(--u))/1 Panel,sans-serif;letter-spacing:.05em;text-transform:uppercase;padding:0;cursor:pointer;white-space:nowrap}}
.b3:active{{border-image-source:url({U('btnCp')});padding-top:calc(3*var(--u))}}.b3.red{{border-image-source:url({U('btnR')});color:#fff3d6;text-shadow:0 calc(1.2*var(--u)) 0 #5c150d}}.b3.red:active{{border-image-source:url({U('btnRp')})}}.b3:disabled{{border-image-source:url({U('btnCp')});color:#6d5638;text-shadow:none;cursor:default}}
.b3.big{{font-size:calc(14*var(--u))}}.b3.sml{{font-size:calc(9.5*var(--u));border-width:calc(5*var(--u)) calc(9*var(--u));border-image-width:calc(8.5*var(--u)) calc(12.5*var(--u))}}.b3.two{{white-space:normal;line-height:1.05}}
.tst{{margin:6px 8px;color:#fff}}
"""
r(".pan{isolation:isolate}\n",css+".pan{isolation:isolate}\n")
# ---- the Hangar: one pilot's service file, one switch, one mission button
i=s.index("""    <div class="pan" style="margin-top:0">\n    <div class="tabs"><button class="btn sm ${sel === -1"""); j=s.index("</div>`, keep);\n  view = 'hangar'",i)
s=s[:i]+r'''    ${sel === -1 ? `<div class="hg3"><button class="b3 red big" style="left:calc(70*var(--u));top:calc(56*var(--u));width:calc(220*var(--u));height:calc(50*var(--u))" data-act="office">Go inside</button></div>` : (() => { const p = roster()[sel];
      return `<div class="hg3"><button class="file" data-act="fileOpen" aria-label="Open ${esc(p.name)}'s file"><span class="no">No. ${p.token}</span><img class="ph" src="${PFP_URL(p.token)}" alt="">
        <span class="ln nm3" style="top:calc(36*var(--u))">${esc(p.name)}</span><span class="ln" style="top:calc(50.5*var(--u))">${TYPES[p.type].kind} pilot</span><span class="ln" style="top:calc(62.5*var(--u))">Level ${p.lvl}</span><span class="ln" style="top:calc(74.5*var(--u));color:#a32a1e">${S.leader === p.id ? 'Squad Leader' : ''}</span></button>
      <button class="b3 r3" style="top:calc(4*var(--u));height:calc(44*var(--u))" data-act="fileOpen">${upProg(p) === 1 ? 'Upgrade' : 'Open file'}</button><button class="b3 red r3 two" style="top:calc(52*var(--u));height:calc(55*var(--u))" data-act="mc">Mission<br>control</button></div>` })()}
    ${TESTING ? '<div class="tst"><button class="btn sm alt" data-act="testPts">Test: +5 upgrade points each</button> <button class="btn sm alt" data-act="wipe">Reset save</button> <button class="btn sm alt" data-act="visitor">Visitor view</button></div>' : ''}'''.rstrip()+s[j+len("</div>"):]
# one bay per kind of aircraft; the pilot sitting in it is the one who flies
r("const roster = () => view === 'visitor' ? DEMO : S ? S.pilots.filter(p => !p.away) : [];",'''const squad = () => S ? S.pilots.filter(p => !p.away) : [];
// THE BAYS (GEAUX, Dec 25): "Each bay is reserved for a type of aircraft. Each aircraft automatically comes with only that type of pilot." One bay per kind you hold; its pilot flies the mission, so there is nothing to deploy.
function bayPilot(t) { const l = squad().filter(p => p.type === t); return l.find(p => S.bay && S.bay[t] === p.id) || l.find(p => p.id === S.leader) || l.slice().sort((a, b) => b.lvl - a.lvl)[0] }
const roster = () => view === 'visitor' ? DEMO : S ? ['cock', 'bear', 'rac'].map(bayPilot).filter(Boolean) : [];''')
r("function seatList(t) { return roster().filter(p => p.type === t) }","function seatList(t) { return squad().filter(p => p.type === t) }")
r("roster().forEach(q => q.pts += 5)","squad().forEach(q => q.pts += 5)")
r("function hangar(keep) {","function hangar(keep) {\n  if (S.leader) { S.deployed = roster().map(p => p.id); if (!S.deployed.includes(S.lead)) S.lead = S.deployed.includes(S.leader) ? S.leader : S.deployed[0] }")
# the pilot's file: who he is, what he carries, how good he and his aircraft are
# gear adds to bonuses (GEAUX, Dec 25): Head = firepower, Body = hits, Belt = each kind's own; stronger from level 5
r("const maxHp = p => TYPES[p.type].hp + upOf(p).armor;",'''const GEAR_LVL = 5, GEAR = { cock: ['Flying helmet', 'Parachute', 'Compass belt'], bear: ['Flying helmet', 'Sheepskin jacket', "Bomb-aimer's case"], rac: ['Flying helmet', 'Life vest', 'Tool belt'] };
const gearOf = p => { const v = (p.lvl || 1) >= GEAR_LVL ? 1 : 0; return { fire: [.05, .15][v], hits: 1 + v, spd: p.type === 'cock' ? [.05, .15][v] : 0, bombs: p.type === 'bear' ? 1 + v : 0, fix: p.type === 'rac' ? 1 + v : 0 } };
const maxHp = p => TYPES[p.type].hp + upOf(p).armor + gearOf(p).hits;''')
r("const spdOf = p => TYPES[p.type].spd * (1 + .12 * upOf(p).engine);","const spdOf = p => TYPES[p.type].spd * (1 + .12 * upOf(p).engine) * (1 + gearOf(p).spd);")
r("pow: 1, bombs: 3,","pow: 1, bombs: 3 + Math.max(0, ...crew.map(c => c.locked ? 0 : gearOf(c.p).bombs)),")
r("F.bombs = Math.min(5, F.bombs + 1)","F.bombs = Math.max(F.bombs, Math.min(5, F.bombs + 1))")
r("c.hp = Math.min(c.max, c.hp + 2); coach() && pop(","c.hp = Math.min(c.max, c.hp + 2 + gearOf(c.p).fix); coach() && pop(")
r("vy: -Math.cos(a) * s, dmg: d, src: type, r, shell","vy: -Math.cos(a) * s, dmg: d * (1 + gearOf(p).fire), src: type, r, shell")
r("function enterOffice() {",r'''const FIRE = { cock: [45, 70, 100], bear: [34, 54, 81], rac: [29, 43, 54] };   // measured: Mission 1 boss kill times at power 1 (balance pass 2)
const STAND = { 1358: UIK.n_std1358 };
let picking = false;
function fileUI(keep) {
  const p = roster()[sel], t = TYPES[p.type], u = upOf(p), nx = need(p.lvl), all = squad().filter(q => q.type === p.type), ge = gearOf(p), hp = maxHp(p), v5 = (p.lvl || 1) >= GEAR_LVL, sp = Math.round(spdOf(p) / 457 * 100), sp0 = Math.round(spdOf(p) / (1 + ge.spd) / 457 * 100), fr0 = Math.round(FIRE[p.type][u.guns] / 1.15), fr = Math.round(FIRE[p.type][u.guns] * (1 + ge.fire) / 1.15), gb = [`+${ge.fire * 100}% firepower`, `+${ge.hits} hit${ge.hits > 1 ? 's' : ''}`, p.type === 'cock' ? `+${ge.spd * 100}% speed` : p.type === 'bear' ? `+${ge.bombs} bomb${ge.bombs > 1 ? 's' : ''}` : `Repairs heal +${ge.fix}`];
  const bar = (v, c, g) => `<span class="tb4 ${c || ''}"><i><b style="width:${Math.max(2, Math.min(100, v))}%"></b>${g > 0 ? `<b class="gr" style="width:${g}%"></b>` : ''}</i></span>`, u1 = n => `calc(${n}*var(--u))`;
  const row = (y, ic, k, v, pc, g) => `<div class="sr" style="top:${u1(y)}"><img src="${ic}" alt=""><span class="k">${k}</span><span class="v">${v}</span>${bar(pc, '', g)}</div>`;
  showUI(`<div class="pf"><div class="sh"></div><div class="cl"></div>` + (picking ? `<div class="t4 lt" style="top:${u1(62)};font-size:${u1(19)}">${t.kind} pilots</div><div class="t4 lt" style="top:${u1(88)}">Who flies the ${t.kind.toLowerCase()}?</div>${all.map((q, i) => `<button class="pk" style="top:${u1(116 + i * 50)}" data-act="setBay" data-id="${q.id}">${esc(q.name)}, level ${q.lvl}${q.id === p.id ? ' <span class="tick">(flying now)</span>' : ''}</button>`).join('')}<button class="b3" style="left:${u1(27)};right:${u1(27)};top:${u1(566)};height:${u1(44)}" data-act="pickBack">Back</button></div>`
  : `<input class="nm4" data-ed="pname" data-id="${p.id}" maxlength="18" value="${esc(p.name)}" aria-label="Pilot's name"><button class="b3 sml" style="right:${u1(25)};top:${u1(55)};width:${u1(78)};height:${u1(29)}" data-act="rename">Rename</button>
    <div class="t4 lt" style="top:${u1(86)}">${t.kind} pilot${S.leader === p.id ? ', <span class="tick">Squad Leader</span>' : ''}</div>
    <div class="t4 lt" style="top:${u1(108)}">Level ${p.lvl}</div><div class="t4 rt" style="top:${u1(108)}">${Math.round(p.xp)} of ${nx} XP to level ${p.lvl + 1}</div><div class="lt rt" style="top:${u1(123)};height:${u1(20)}">${bar(p.xp / nx * 100, 'xp').replace('class="tb4 xp"', `class="tb4 xp" style="height:${u1(20)};box-sizing:border-box"`)}</div>
    <div class="bx bod"><img ${STAND[p.token] ? '' : 'class="pic"'} src="${STAND[p.token] || PFP_URL(p.token)}" alt="${esc(p.name)}"></div>
    ${row(152, UIK.n_iArmor, 'Armor', `Survives ${hp - 1} hits`, (hp - ge.hits) / 11 * 100, ge.hits / 11 * 100)}${row(236, UIK.n_iEngine, 'Speed', `${sp} of 100`, sp0, sp - sp0)}${row(320, UIK.n_iGuns, 'Firepower', `${fr} of 100`, fr0, fr - fr0)}
    <div class="t4 lt" style="top:${u1(408)}">Flight kit <span class="gk"></span> gear bonus</div>${v5 ? '' : `<div class="t4 rt" style="top:${u1(408)}">Better at level ${GEAR_LVL}</div>`}${GEAR[p.type].map((g, i) => `<div class="bx gs" style="left:${u1(27 + i * 105)}"><span class="g1">${g}</span><span class="g2">${gb[i]}</span></div>`).join('')}
    <div class="t4 lt" style="top:${u1(492)}">Missions: ${p.missions || 0}</div><div class="t4 rt" style="top:${u1(492)}">Gnomes downed: ${p.downed || 0}</div>
    <button class="b3 red big" style="left:${u1(25)};right:${u1(25)};top:${u1(511)};height:${u1(48)}" data-act="workshop" data-id="${p.id}">Upgrade ${t.kind.toLowerCase()}${p.pts ? ` (${p.pts} point${p.pts === 1 ? '' : 's'})` : ''}</button>
    ${all.length > 1 ? `<button class="b3" style="left:${u1(25)};width:${u1(153)};top:${u1(564)};height:${u1(44)}" data-act="pickOpen">Change pilot</button>` : ''}<button class="b3" style="right:${u1(25)};width:${u1(all.length > 1 ? 153 : 310)};top:${u1(564)};height:${u1(44)}" data-act="fileClose">Close file</button></div>`), keep);
  view = 'hangar'; ui.classList.add('clear');
}
function enterOffice() {''')
r("  else if (a === 'office') enterOffice();",r'''  else if (a === 'fileOpen') { picking = false; sfx.paper(); fileUI() }
  else if (a === 'fileClose') { sfx.paper(); hangar() }
  else if (a === 'rename') { const f = document.querySelector('.nm4, .sq4'); f.focus(); f.select() }
  else if (a === 'pickOpen') { picking = true; sfx.paper(); fileUI() }
  else if (a === 'pickBack') { picking = false; sfx.paper(); fileUI() }
  else if (a === 'setBay') { (S.bay = S.bay || {})[p.type] = id; picking = false; voice(p.type, 'pick'); S.deployed = roster().map(q => q.id); save(); fileUI() }
  else if (a === 'mc') { goSel(-1); setTimeout(() => { if (view === 'hangar' && sel === -1) enterOffice() }, 620) }
  else if (a === 'office') enterOffice();''')
# the Office's first wall is where missions start
r("  showUI(`<div class=\"stage\" id=\"stage\"><button class=\"btn nav ch l\" data-act=\"owPrev\"",r'''  if (ow === 0) { const nx = S.stage, dep = roster(), gate = nx === 7 && dep.length < 3;
    showUI(`<div class="stage" id="stage"><button class="btn nav ch l" data-act="owPrev" aria-label="Turn left" disabled>‹</button><button class="btn nav ch r" data-act="owNext" aria-label="Turn right">›</button></div><div class="of4"><div class="sh"></div>
      <div class="t4" style="left:calc(26*var(--u));top:calc(18*var(--u));font-size:calc(19*var(--u))">Mission ${nx + 1}: ${esc(STAGES[nx].n)}</div><div class="t4" style="left:calc(26*var(--u));top:calc(50*var(--u));font-size:calc(12*var(--u))">Squadron: ${esc(S.squadron)}</div>
      <div class="t4" style="left:calc(26*var(--u));top:calc(69*var(--u));font-size:calc(12*var(--u))">${gate ? 'You need a fighter, a bomber and a helicopter.' : 'Flying: ' + dep.map(q => TYPES[q.type].kind.toLowerCase()).join(', ')}</div>
      <button class="b3" style="left:calc(7*var(--u));top:calc(120*var(--u));width:calc(108*var(--u));height:calc(50*var(--u))" data-act="leaveOffice">Hangar</button><button class="b3 red big" style="right:calc(7*var(--u));top:calc(120*var(--u));width:calc(232*var(--u));height:calc(50*var(--u))" data-act="brief" ${gate ? 'disabled' : ''}>See the orders</button></div>`, keep);
    view = 'office'; ui.classList.add('clear'); bindSwipe(); return }
  showUI(`<div class="stage" id="stage"><button class="btn nav ch l" data-act="owPrev"''')
r(".stage .nav.nm{top:calc(420px * var(--s,1));",".stage .nav.nm{top:calc(440px * var(--s,1));")
r("  txt('THE HANGAR', W / 2, 16, 15, '#ffd166');","  if (view === 'visitor') txt('THE HANGAR', W / 2, 16, 15, '#ffd166');")
r("  txt(p.name, x, 442, 17, '#fff');","  if (view !== 'visitor') return;\n  txt(p.name, x, 442, 17, '#fff');")
r("const HUDC = {","""const TYPED = 'Typed,"Courier New",monospace';
function paperLabel(t, x, y, size) { cx.font = size + 'px ' + TYPED; const w = Math.max(90, cx.measureText(t).width + 34), h = size * 2.05; nine(UI.n_label, 34, 34, 11, 11, x - w / 2, y - h / 2, w, h); cx.fillStyle = '#2b1a10'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(t, x, y + 1.5) }
if (document.fonts) { document.fonts.load('12px Typed'); document.fonts.load('12px Panel') }
const HUDC = {""")
# ---- lettering on the flight screen
r("""cx.font = '900 ' + size + 'px "Arial Narrow",system-ui,sans-serif'; cx.fillStyle = col; cx.textAlign = al || 'left'""","""cx.font = size + 'px Panel,"Arial Narrow",sans-serif'; cx.fillStyle = col; cx.textAlign = al || 'left'""")
# ---- health: little lamps around an instrument ring
i=s.index("function lamp(q, x, y, r, w)"); j=s.index("function bombCount(x, y)")
s=s[:i]+r'''// his health: a solid gauge round his face that drains as he is hit, green, then yellow, then red and flashing
function dial(q, x, y, R) {
  const im = UI.n_ringL, k = R / 166; if (sprOk(im)) cx.drawImage(im, x - im.naturalWidth * k / 2, y - im.naturalHeight * k / 2, im.naturalWidth * k, im.naturalHeight * k);
  const hp = q.locked || q.down ? 0 : q.hp, f = clamp(hp / q.max, 0, 1), rr = R * .735, a0 = -Math.PI / 2, col = hp <= 1 ? '#e0402f' : f <= .5 ? '#f0b42a' : '#7cbf3f', on = hp > 1 || T * 3 % 1 < .6;
  cx.save(); cx.lineCap = 'butt'; cx.strokeStyle = '#2b1410'; cx.lineWidth = R * .25; cx.beginPath(); cx.arc(x, y, rr, 0, 7); cx.stroke();
  if (f > 0 && on) { cx.strokeStyle = col; cx.lineWidth = R * .175; cx.beginPath(); cx.arc(x, y, rr, a0, a0 + Math.PI * 2 * f); cx.stroke(); cx.strokeStyle = 'rgba(255,255,255,.35)'; cx.lineWidth = R * .04; cx.beginPath(); cx.arc(x, y, rr + R * .045, a0, a0 + Math.PI * 2 * f); cx.stroke() }
  cx.restore();
}
function coin(c) {
  const { x, y, r } = c.slot, f = Math.cos(radK * Math.PI), R = r / .6;
  cx.save(); cx.translate(x, y); cx.save(); cx.scale(Math.max(.04, Math.abs(f)), 1);
  if (f >= 0) drawPfp(c.p.token, 0, 0, r + 1, TYPES[c.p.type].kind[0]);
  else { cx.fillStyle = '#e9d6ac'; cx.beginPath(); cx.arc(0, 0, r + 1, 0, 7); cx.fill(); cx.clip(); const im = radio.length && (T * 4 % 1) < .55 ? UI.n_radio1 : UI.n_radio0; if (sprOk(im)) { const h = r * 2.9, w = h * im.naturalWidth / im.naturalHeight; cx.drawImage(im, -w / 2, -r * .98, w, h) } }
  cx.restore(); dial(c, 0, 0, R); cx.restore();
  if (F.form > 0 && f >= 0) { cx.strokeStyle = HUDC.gold; cx.lineWidth = 2.5; cx.beginPath(); cx.arc(x, y, R + 3, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * F.form / 10); cx.stroke() }
}
'''+s[j:]
r("""cx.font = '900 17px "Arial Narrow",system-ui,sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.strokeStyle = 'rgba(34,13,1,.85)'""","""cx.font = '18px Panel,sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.strokeStyle = 'rgba(34,13,1,.85)'""")
r("{ x: 37, y: H - 37, r: 21 }","{ x: 41, y: H - 41, r: 21.5 }")
r("if (ee < .02) { const k = radK * radK * (3 - 2 * radK); bombCount(c.slot.x + c.slot.r + 18 - k * 54, c.slot.y + 1 - k * 49) }","bombCount(14, 77);")
r("    bombCount(86, H - 31);\n","")
# boss: a long level gauge
a=s.index("hslice(UI.trough, 704, bx0, 13"); b=s.index("33 * bs) }",a)+len("33 * bs) }")
s=s[:a]+"const gh = 27, k2 = gh / 107; hslice(UI.n_tube, 473, bx0, 8, bw, gh, [[0, 50, 0], [50, 423, 1], [423, 473, 0]]); const fx0 = bx0 + 47 * k2, fw = (bw - 94 * k2) * Math.max(0, boss.hp / boss.maxhp); if (fw > 1) { cx.save(); cx.beginPath(); cx.rect(fx0, 0, fw, 60); cx.clip(); hslice(UI.n_fill, 327, fx0 - 1, 8 + 28 * k2, bw - 94 * k2 + 2, 52 * k2, [[0, 20, 0], [20, 307, 1], [307, 327, 0]]); cx.restore() } }"+s[b:]
# the swap tray: an instrument panel
r("drawPanel(8, H - 78, PW, 64, nW ? TRAY_DIV : 0);","nine(UI.n_plate, 46, 46, 14, 14, 30, H - 78, PW - 22, 66);")
r("lamp(q.down ? { max: q.max, hp: 0 } : q, x, y, r, 3.5); drawPfp(q.p.token, x, y, r - .5, TYPES[q.p.type].kind[0]); rim(x, y, r);","drawPfp(q.p.token, x, y, r + .5, TYPES[q.p.type].kind[0]); dial(q, x, y, r / .6);")
r("k * 40, y: H - 46, r: 12 }","k * 47, y: H - 45, r: 12.5 }"); r("(nW - 1) * 40 + ringRO(12) + 10 - 8","(nW - 1) * 47 + 30")
# Orpington: a radio message form
r("nine(BOXI.panelBig, 122, 122, 28, 28, bx, top, bw, hh);","nine(UI.n_form, 40, 54, 14, 18, bx, top, bw, hh);")
r("nine(BOXI.nameplate, 70, 40, 13, 7, tx - 4, top + 11, 168, 18); stencil('COMMANDER ORPINGTON', tx + 80, top + 20.5, 9, '#fff8e1', 'center');","stencil('COMMANDER ORPINGTON', tx, top + 11.7, 9.5, '#fdf0d3');")
r("cx.fillStyle = '#220d01'; cx.font = '700 12.5px system-ui,sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; lines.forEach((l, i) => cx.fillText(l, tx, top + 40 + (3 - per) * 7 + i * 15.5));","cx.fillStyle = '#2b1a10'; cx.font = '13px ' + TYPED; cx.textAlign = 'left'; cx.textBaseline = 'middle'; lines.forEach((l, i) => cx.fillText(l, tx, top + 38 + (3 - per) * 8.5 + i * 17));")
r("tx = bx + 74, hh = 98, top = H - 5 - hh; cx.font = '700 12.5px system-ui,sans-serif';","tx = bx + 74, hh = 92, top = H - 6 - hh; cx.font = '13px ' + TYPED;"); r("wrap(m.text, bx + bw - tx - 25)","wrap(m.text, bx + bw - tx - 10)")
r("const bx = c.slot.x + c.slot.r + 13,","const bx = c.slot.x + c.slot.r + 17,")
# who's taking the lead: a line from the flight log
a=s.index("hslice(UI.barB, 678, x, 64, 200, 44,"); b=s.index("'#220d01') }",a)+len("'#220d01') }")
s=s[:a]+"nine(UI.n_log, 30, 30, 10, 10, x, 62, 196, 42); stencil(F.callout.kind.toUpperCase() + ' TAKES THE LEAD', x + 14, 74, 8.5, '#a32a1e'); cx.font = '15px ' + TYPED; cx.fillStyle = '#2b1a10'; cx.textAlign = 'left'; cx.fillText(F.callout.name, x + 14, 90) }"+s[b:]
r("    if (sprOk(nd)) { const nl = s * .32","    if (!big) { const g2 = s * 1.17; spr(UI.n_ringS, gx - g2 / 2, y - g2 / 2, g2, g2) }\n    if (sprOk(nd)) { const nl = s * .32")
r("gx = x + (i - 1) * (s + 6); if (!sprOk(im)) return;\n    cx","gx = x + (i - 1) * (s + (big ? 6 : 9)); if (!sprOk(im)) return;\n    cx")
# the floor runs on under the paperwork: the last of the drawn floor is stretched toward us instead of stopping in a flat strip
r("cx.drawImage(i === -1 ? UI.office : i % 2 ? UI.bayB : UI.bayA, off * W - 14 * k, 0, 783 * k, 1152 * k);","{ const im = i === -1 ? UI.office : i % 2 ? UI.bayB : UI.bayA, iw = im.naturalWidth, ih = im.naturalHeight, c = view === 'hangar' ? .87 : 1, bx = off * W - 14 * k; if (!sprOk(im)) continue; cx.drawImage(im, 0, 0, iw, ih * c, bx, 0, 783 * k, 1152 * k * c); if (c < 1) cx.drawImage(im, 0, ih * c, iw, ih * (1 - c), bx, 1152 * k * c - .3, 783 * k, H - 1152 * k * c + .5) }")
r("if (straight) { const ox = (-1 - hv) * W + W / 2; if (Math.abs(-1 - hv) < 1.2) {","if (straight) { const ox = (-1 - hv) * W + W / 2; if (view !== 'hangar' && Math.abs(-1 - hv) < 1.2) {")
# score and hats: a dark edge, so clouds never swallow them
r("function drawHud() {","function edged(t, x, y, size) { cx.font = size + 'px Panel,sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.lineJoin = 'round'; if (cx.letterSpacing !== undefined) cx.letterSpacing = '1px'; cx.strokeStyle = 'rgba(34,13,1,.8)'; cx.lineWidth = 4; cx.strokeText(t, x, y); if (cx.letterSpacing !== undefined) cx.letterSpacing = '0px'; stencil(t, x, y, size, '#fff8e1') }\nfunction drawHud() {")
r("stencil(Math.round(F.score).toLocaleString(), 12, 22, 20, '#fff');","edged(Math.round(F.score).toLocaleString(), 12, 22, 21);")
r("stencil('× ' + F.hats, 36, hy, 16, '#fff')","edged('×' + F.hats, 37, hy + 1, 17)")
open(sys.argv[2],'w').write(s); print('ok',len(s)//1024,'KB')
