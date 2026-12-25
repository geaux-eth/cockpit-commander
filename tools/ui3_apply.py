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
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
font=lambda n:base64.b64encode(open(f'/home/claude/uinew/f/{n}','rb').read()).decode()
FE=font('fontsource-special-elite-5.3.1/package/files/special-elite-latin-400-normal.woff2'); FS=font('fontsource-saira-stencil-one-5.3.1/package/files/saira-stencil-one-latin-400-normal.woff2')
r("const UI = {}; for (const k in UIK)","\n".join(f"UIK.n_{k} = '{b64(a)}';" for k,a in A.items())+"\nconst UI = {}; for (const k in UIK)")
U=lambda k:'${UIK.n_'+k+'}'
css=f"""
@font-face{{font-family:Typed;src:url(data:font/woff2;base64,{FE}) format('woff2')}}@font-face{{font-family:Panel;src:url(data:font/woff2;base64,{FS}) format('woff2')}}
.hg3{{--u:calc(1px*var(--s,1));position:relative;height:calc(196*var(--u));margin-top:calc(-18*var(--u));color:#2b1a10}}.hg3>*{{position:absolute;box-sizing:border-box;margin:0}}
.hg3 .tabs3{{left:calc(6*var(--u));top:0;width:calc(250*var(--u));height:calc(46*var(--u));display:flex;gap:0;overflow-x:auto;overflow-y:hidden;scrollbar-width:none}}.hg3 .tabs3::-webkit-scrollbar{{display:none}}
.hg3 .tb{{flex:none;position:relative;width:calc(43*var(--u));height:calc(44*var(--u));margin-right:calc(-2*var(--u));padding:0;border:0;background:url({U('tabB')}) center top/100% calc(40*var(--u)) no-repeat;top:calc(5*var(--u));cursor:pointer}}
.hg3 .tb.on{{background-image:url({U('tabF')});top:0;z-index:2}}.hg3 .tb img{{position:absolute;left:50%;top:calc(4*var(--u));width:calc(20*var(--u));height:calc(20*var(--u));margin-left:calc(-10*var(--u));border-radius:50%;border:calc(1.4*var(--u)) solid #2b1a10;box-sizing:border-box}}
.hg3 .tb i{{position:absolute;right:calc(6*var(--u));top:calc(2*var(--u));width:calc(10*var(--u));height:calc(10*var(--u));background:url({U('lensG')}) center/contain no-repeat}}
.hg3 .file{{left:calc(4*var(--u));top:calc(22*var(--u));width:calc(250*var(--u));height:calc(120.7*var(--u));background:url({U('file')}) center/100% 100% no-repeat;font-family:Typed,monospace}}
.hg3 .file>*{{position:absolute;margin:0;white-space:nowrap}}
.hg3 .no{{left:calc(20*var(--u));width:calc(54*var(--u));top:calc(7*var(--u));text-align:center;font-size:calc(9.5*var(--u));line-height:1}}
.hg3 .ph{{left:calc(41.4*var(--u));top:calc(42.7*var(--u));width:calc(57.6*var(--u));height:calc(57.2*var(--u));clip-path:polygon(17% 0,83% 0,100% 17%,100% 83%,83% 100%,17% 100%,0 83%,0 17%);filter:sepia(.28) saturate(.85)}}
.hg3 .ln{{left:calc(110*var(--u));width:calc(100*var(--u));height:calc(12*var(--u));font-size:calc(9.6*var(--u));line-height:calc(13*var(--u));overflow:hidden}}
.hg3 input.ln{{border:0;background:none;padding:0;font-family:Typed,monospace;font-size:calc(12.5*var(--u));color:#2b1a10;border-radius:0;outline-offset:2px;min-height:0;height:calc(14*var(--u))}}
.hg3 .sl{{right:calc(24*var(--u));top:calc(17.5*var(--u));height:calc(16*var(--u));padding:0 calc(9*var(--u));background:url({U('label')}) center/100% 100% no-repeat;font-size:calc(8.4*var(--u));line-height:calc(17.5*var(--u));color:#a32a1e;transform:rotate(-1.5deg)}}
.hg3 .pl{{left:calc(258*var(--u));top:calc(34*var(--u));width:calc(98*var(--u));height:calc(108*var(--u));border-style:solid;border-width:calc(14*var(--u));border-image:url({U('plate')}) 46 fill / calc(15*var(--u)) stretch}}
.hg3 .pl>*{{position:absolute}}.hg3 .st{{left:calc(-10*var(--u));right:calc(-10*var(--u));top:calc(-6*var(--u));text-align:center;font:calc(10*var(--u))/1 Panel,sans-serif;letter-spacing:.06em;color:#f6e7c6}}
.hg3 .tog{{left:calc(-6*var(--u));top:calc(7*var(--u));width:calc(41*var(--u));height:calc(46.8*var(--u));padding:0;border:0;background:url({U('togD')}) center/100% 100% no-repeat;cursor:pointer}}.hg3 .tog.up{{background-image:url({U('togU')})}}.hg3 .tog:disabled{{opacity:.55}}
.hg3 .lp{{left:calc(42*var(--u));top:calc(15*var(--u));width:calc(31*var(--u));height:calc(30.5*var(--u));background:url({U('lampK')}) center/contain no-repeat}}.hg3 .lp.on{{background-image:url({U('lampG')})}}
.b3{{background:none;border-style:solid;border-width:calc(9*var(--u)) calc(14*var(--u));border-image:url({U('btnC')}) 44 66 44 66 fill / calc(14*var(--u)) calc(21*var(--u)) stretch;border-radius:0;color:#2b1a10;font:calc(11*var(--u))/1 Panel,sans-serif;letter-spacing:.05em;text-transform:uppercase;padding:0;cursor:pointer;white-space:nowrap}}
.b3:active{{border-image-source:url({U('btnCp')});padding-top:calc(3*var(--u))}}.b3.red{{border-image-source:url({U('btnR')});color:#fff3d6;text-shadow:0 calc(1.2*var(--u)) 0 #5c150d}}.b3.red:active{{border-image-source:url({U('btnRp')})}}.b3:disabled{{border-image-source:url({U('btnCp')});color:#6d5638;text-shadow:none;cursor:default}}
.hg3 .ws3{{left:calc(-10*var(--u));top:calc(57.5*var(--u));width:calc(90*var(--u));height:calc(27*var(--u));font-size:calc(9.6*var(--u));border-width:calc(6*var(--u)) calc(9*var(--u));border-image-width:calc(9.5*var(--u)) calc(14*var(--u))}}
.hg3 .of3{{left:calc(4*var(--u));top:calc(147*var(--u));width:calc(86*var(--u));height:calc(46*var(--u))}}.hg3 .go3{{left:calc(93*var(--u));top:calc(147*var(--u));width:calc(263*var(--u));height:calc(46*var(--u));font-size:calc(16*var(--u))}}.hg3 .go3.long{{font-size:calc(12*var(--u))}}
.tst{{margin:6px 8px;color:#fff}}
"""
r(".pan{isolation:isolate}\n",css+".pan{isolation:isolate}\n")
# ---- the Hangar: one pilot's service file, one switch, one mission button
i=s.index("""    <div class="pan" style="margin-top:0">\n    <div class="tabs"><button class="btn sm ${sel === -1"""); j=s.index("</div>`, keep);\n  view = 'hangar'",i)
s=s[:i]+r'''    ${sel === -1 ? `<div class="hg3"><div class="pl" style="left:calc(60*var(--u));width:calc(240*var(--u));top:calc(60*var(--u));height:calc(70*var(--u))"><div class="st" style="top:calc(6*var(--u));font-size:calc(17*var(--u))">MECHANIC'S OFFICE</div><div class="st" style="top:calc(30*var(--u));font:calc(10*var(--u))/1.2 Typed,monospace;letter-spacing:0">Missions, trophies, Wall of Fame</div></div><button class="b3 red go3" style="left:calc(60*var(--u));width:calc(240*var(--u))" data-act="office">Go inside</button></div>` : (() => { const p = roster()[sel], d = S.deployed.includes(p.id), t = TYPES[p.type], full = S.deployed.length >= 3, go = `Mission ${next + 1}: ${esc(STAGES[next].n)}`, msg = !dep.length ? 'Deploy a pilot first' : gate ? 'Deploy one of each' : go;
      return `<div class="hg3"><div class="tabs3">${roster().map((q, i) => `<button class="tb ${i === sel ? 'on' : ''}" data-act="sel" data-i="${i}" aria-label="${esc(q.name)}"><img src="${PFP_URL(q.token)}" alt="">${S.deployed.includes(q.id) ? '<i></i>' : ''}</button>`).join('')}</div>
      <div class="file"><span class="no">No. ${p.token}</span>${S.leader === p.id ? '<span class="sl">SQUAD LEADER</span>' : ''}<img class="ph" src="${PFP_URL(p.token)}" alt="${esc(p.name)}">
        <input class="ln" style="top:calc(39.5*var(--u))" data-ed="pname" data-id="${p.id}" maxlength="18" value="${esc(p.name)}" aria-label="Pilot's name">
        <span class="ln" style="top:calc(54.5*var(--u))">${t.kind}, level ${p.lvl}</span><span class="ln" style="top:calc(67.8*var(--u))">Missions flown: ${p.missions || 0}</span><span class="ln" style="top:calc(80.8*var(--u))">Gnomes downed: ${p.downed || 0}</span></div>
      <div class="pl"><span class="st">${d ? 'DEPLOYED' : full ? 'SQUAD FULL' : 'STAND BY'}</span><button class="tog ${d ? 'up' : ''}" data-act="${d ? 'undeploy' : 'deploy'}" data-id="${p.id}" aria-label="${d ? 'Stand down' : 'Deploy'}" ${!d && full ? 'disabled' : ''}></button><span class="lp ${d ? 'on' : ''}"></span><button class="b3 ws3" data-act="workshop" data-id="${p.id}">Workshop</button></div>
      <button class="b3 of3" data-act="sel" data-i="-1">Office</button><button class="b3 red go3 ${msg.length > 20 ? 'long' : ''}" data-act="brief" ${!dep.length || gate ? 'disabled' : ''}>${msg}</button></div>` })()}
    ${TESTING ? '<div class="tst"><button class="btn sm alt" data-act="testPts">Test: +5 upgrade points each</button> <button class="btn sm alt" data-act="wipe">Reset save</button> <button class="btn sm alt" data-act="visitor">Visitor view</button></div>' : ''}'''.rstrip()+s[j+len("</div>"):]
r(".stage .nav.nm{top:calc(420px * var(--s,1));",".stage .nav.nm{top:calc(386px * var(--s,1));")
# the room above it: the squadron's name on a label, the three dials on an instrument plate, nothing else
r("  txt('THE HANGAR', W / 2, 16, 15, '#ffd166');","  if (view === 'visitor') txt('THE HANGAR', W / 2, 16, 15, '#ffd166'); else if (S && S.squadron) paperLabel(S.squadron, W / 2, 21, 13);")
r("  txt(p.name, x, 442, 17, '#fff');","  if (view !== 'visitor') { nine(UI.n_plate, 46, 46, 13, 13, x - 74, 56, 148, 53); drawGauges(p, x, 82.5, 35); return }\n  txt(p.name, x, 442, 17, '#fff');")
r("const HUDC = {","""const TYPED = 'Typed,"Courier New",monospace';
function paperLabel(t, x, y, size) { cx.font = size + 'px ' + TYPED; const w = Math.max(90, cx.measureText(t).width + 34), h = size * 2.05; nine(UI.n_label, 34, 34, 11, 11, x - w / 2, y - h / 2, w, h); cx.fillStyle = '#2b1a10'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(t, x, y + 1.5) }
if (document.fonts) { document.fonts.load('12px Typed'); document.fonts.load('12px Panel') }
const HUDC = {""")
# ---- lettering on the flight screen
r("""cx.font = '900 ' + size + 'px "Arial Narrow",system-ui,sans-serif'; cx.fillStyle = col; cx.textAlign = al || 'left'""","""cx.font = size + 'px Panel,"Arial Narrow",sans-serif'; cx.fillStyle = col; cx.textAlign = al || 'left'""")
# ---- health: little lamps around an instrument ring
i=s.index("function lamp(q, x, y, r, w)"); j=s.index("function bombCount(x, y)")
s=s[:i]+r'''// an instrument ring with one lamp per hit he can take; they go out one by one, and the last one burns red
function dial(q, x, y, R) {
  const im = UI.n_ringL, k = R / 166; if (sprOk(im)) cx.drawImage(im, x - im.naturalWidth * k / 2, y - im.naturalHeight * k / 2, im.naturalWidth * k, im.naturalHeight * k);
  const n = q.max, hp = q.locked || q.down ? 0 : q.hp, lr = Math.min(R * .185, Math.PI * R * .8 / n * .92), last = hp <= 1;
  for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + (i + .5) * Math.PI * 2 / n, l = i < hp ? (last ? (T * 3 % 1 < .5 ? 'n_lensR' : 'n_lensK') : 'n_lensG') : 'n_lensK'; spr(UI[l], x + Math.cos(a) * R * .795 - lr, y + Math.sin(a) * R * .795 - lr, lr * 2, lr * 2) }
}
function coin(c) {
  const { x, y, r } = c.slot, f = Math.cos(radK * Math.PI), R = r / .6;
  cx.save(); cx.translate(x, y); cx.scale(Math.max(.04, Math.abs(f)), 1);
  if (f >= 0) { drawPfp(c.p.token, 0, 0, r + 1, TYPES[c.p.type].kind[0]); dial(c, 0, 0, R) }
  else { const im = radio.length && (T * 4 % 1) < .55 ? UI.n_radio1 : UI.n_radio0; if (sprOk(im)) { const h = R * 2.5, w = h * im.naturalWidth / im.naturalHeight; cx.drawImage(im, -w / 2, R - h + 2, w, h) } }
  cx.restore();
  if (F.form > 0 && f >= 0) { cx.strokeStyle = HUDC.gold; cx.lineWidth = 2.5; cx.beginPath(); cx.arc(x, y, R + 3, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * F.form / 10); cx.stroke() }
}
'''+s[j:]
r("""cx.font = '900 17px "Arial Narrow",system-ui,sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.strokeStyle = 'rgba(34,13,1,.85)'""","""cx.font = '18px Panel,sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.strokeStyle = 'rgba(34,13,1,.85)'""")
r("{ x: 37, y: H - 37, r: 21 }","{ x: 41, y: H - 41, r: 21.5 }")
r("bombCount(c.slot.x + c.slot.r + 18 - k * 54, c.slot.y + 1 - k * 49)","bombCount(c.slot.x + c.slot.r + 22 - k * 56, c.slot.y + 1 - k * 66)")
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
r("const bx = c.slot.x + c.slot.r + 13,","const bx = c.slot.x + c.slot.r + 8,")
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
