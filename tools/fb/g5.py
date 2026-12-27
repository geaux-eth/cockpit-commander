# Briefing Room (GEAUX, Dec 27, 4:32 pm): choose by character; easels fall when the tour is over and whoever you hold is sitting in his chair; no voice clips
import g_lib as G, base64
from g_lib import rep,cut
rep("if (!c || c.hp !== 1 || state","if (!c || c.hp > 2 || state")
# voices out
cut("// pilot voices (GEAUX, Dec 21)","const GUNS = {","")
rep(" sfx.swap(); setTimeout(() => { if (B && B.sel === p.id && B.step === 'confirm') voice(p.type, 'pick') }, 600); brGo('confirm') }"," sfx.swap(); brGo('confirm') }")
rep("if (n) n.textContent = p.name; voice(p.type, 'pick'); B.pt = T }","if (n) n.textContent = p.name; B.pt = T }")
rep("if (sel !== s0) { sfx.swap(); if (sel >= 0) voice(roster()[sel].type, 'pick') }","if (sel !== s0) sfx.swap();")
rep("voice(p.type, 'pick'); sfx.swap(); B.pt = T; brFaces()","sfx.swap(); B.pt = T; brFaces()")
rep("{ voice(pilot(id).type, 'ok'); nameFlow(id) }","{ sfx.swap(); nameFlow(id) }")
rep("{ S.deployed.push(id); voice(p.type, 'ok') }","S.deployed.push(id);")
rep("picking = false; voice(p.type, 'pick'); S.deployed","picking = false; sfx.swap(); S.deployed")
assert 'voice(' not in G.s, G.s[G.s.index('voice(')-80:][:160]
# the turning aircraft: a looping picture, not a video. A video stops for a blink every time it starts over; this never does
uri=lambda t:'data:image/webp;anim=1;base64,'+base64.b64encode(open(f'/home/claude/g/turn_{t}.webp','rb').read()).decode()
i=G.s.index('const TURN = {'); j=G.s.index('\n',i); G.s=G.s[:i]+'const TURN = {'+', '.join(f'{t}: "{uri(t)}"' for t in('cock','bear','rac'))+'};'+G.s[j:]
rep("""const turnTag = t => `<video src="${flySrc('T' + t)}" muted autoplay loop playsinline onplaying="this.classList.add('on')"></video>`;""","""const turnTag = t => `<img src="${TURN[t]}" alt="" onload="this.classList.add('on')">`;""")
rep("const d = FLY[t] || TURN[t.slice(1)];","const d = FLY[t];")
rep("!document.querySelector('#pv1 video.on')","!document.querySelector('#pv1 img.on')")
rep("#pv1 video{object-position:50% 50%}","#pv1 img{width:100%;height:100%;object-fit:cover;object-position:50% 50%;display:block;opacity:0}#pv1 img.on{opacity:1}")
# --- the choice
rep("""data-act="bKind" data-t="${q}">${TYPES[q].kind}</button>`""","""data-act="bKind" data-t="${q}">${TYPES[q].label}</button>`""")
rep("Review the briefing</button>","Watch the briefing again</button>")
rep("""`<a class="btn sm" href="${shopFor(t)}" target="_blank" rel="noopener">Get a ${k.label} pilot</a><button class="btn sm alt" data-act="bOther">Choose another aircraft</button>`""","""`<div class="mrow"><button class="btn sm alt" data-act="bOther">Back</button><a class="btn sm" href="${shopFor(t)}" target="_blank" rel="noopener">Get a ${k.label} pilot</a></div>`""")
rep("""<button class="btn sm" data-act="bPick">Choose this pilot</button><button class="btn sm alt" data-act="bOther">Choose another aircraft</button>`""","""<div class="mrow"><button class="btn sm alt" data-act="bOther">Back</button><button class="btn sm" data-act="bPick">Choose this pilot</button></div>`""")
rep("""<button class="btn sm" data-act="pickLeader" data-id="${p.id}">I'm sure</button><button class="btn sm alt" data-act="bNot">Not yet</button></div>`""","""<button class="btn sm alt" data-act="bNot">Not yet</button><button class="btn sm" data-act="pickLeader" data-id="${p.id}">I'm sure</button></div>`""")
rep("Your ${TYPES[KINDS[B.ti]].kind.toLowerCase()} pilots</b>","Your ${TYPES[KINDS[B.ti]].label} pilots</b>")
rep("B.st = T; B.lit = false; briefPanel();","B.st = T; B.lit = false; if (step === 'intro' || step === 'type') B.kt = null; else if (B.kt == null) B.kt = T; briefPanel();")
rep("B.pt = T + (briefArt(p) ? .45 : 0);","B.pt = T;")
rep("B.ct = T; B.pt = T + .45; brGo('confirm'); dlgEnd() }","B.ct = T; B.pt = T; B.kt = T - 9; brGo('confirm'); dlgEnd() }")
# --- the seats
cut("    if (!p) { drawEasel(null, SEATS[t].x","  if (B.step === 'type') { const S2","""    const {x: sx, y: sy} = SEATS[t], fell = B.kt == null ? 0 : clamp((T - B.kt - .5 - ix * .22) / .5, 0, 1);
    // a kind you don't hold: his easel stays, his picture greyed out
    if (!p) { drawEasel(B.kt == null ? { token: GHOST[t] } : { token: GHOST[t], ghost: fell }, sx, sy, 0); continue }
    // the tour is over: the easels tip away, one after another, and the pilots you hold are sitting in their chairs. The one you choose stands up
    if (!briefArt(p)) { const ct = T - B.ct, hop = B.step === 'confirm' && B.sel === p.id ? Math.sin(Math.min(1, ct / .5) * Math.PI) * 34 : 0; drawEasel(p, sx, sy - hop, 0); continue }   // no full-body drawing of him yet: his own picture
    if (fell < 1) drawEasel(p, sx, sy, fell);
    if (fell > .35) { cx.save(); cx.globalAlpha = Math.min(1, (fell - .35) / .5); if (B.step === 'confirm' && B.sel === p.id) drawBriefPilot(p, sx, sy, true); else drawSeated(p, sx, sy); cx.restore() } }
""")
rep("const EASEL_WIN = ","""const GHOST = { cock: 44, bear: 286, rac: 573 }, SEAT_F = { 1189: [['bf1'], [9]], 1358: [PILOT_ART[1358].nap, PILOT_ART[1358].napT], 1654: [PILOT_ART[1654].nap, PILOT_ART[1654].napT] };
function drawSeated(p, px, py) { const fa = FRONT_ART[p.token], z = 1 / BR_K, [fr, ft] = SEAT_F[p.token], im = BRI[pilotFrame({ nap: fr, napT: ft })] || BRI[fa.f[0]]; if (!sprOk(im)) return; const h = fa.fh * z, w = h * im.width / im.height;
  cx.fillStyle = 'rgba(30,24,18,.3)'; cx.beginPath(); cx.ellipse(px, py + 3, w * .4, 22, 0, 0, 7); cx.fill(); cx.drawImage(im, px - w * fa.ax, py - h * fa.foot, w, h) }
const greyC = {}; function greyPic(id) { if (greyC[id]) return greyC[id]; const im = pfp(id); if (!im.complete || !im.naturalWidth) return null; const c = document.createElement('canvas'); c.width = c.height = 300; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0, 300, 300); try { const D = g.getImageData(0, 0, 300, 300), d = D.data; for (let i = 0; i < d.length; i += 4) { const l = 95 + .42 * (d[i] * .3 + d[i + 1] * .59 + d[i + 2] * .11); d[i] = l + 6; d[i + 1] = l + 2; d[i + 2] = l - 6 } g.putImageData(D, 0, 0) } catch (e) { return null } return greyC[id] = c }
const EASEL_WIN = """)
rep("if (im.complete && im.naturalWidth) cx.drawImage(im, x0, y0, ww, hh) }\n    else {","if (im.complete && im.naturalWidth) cx.drawImage(im, x0, y0, ww, hh); if (p.ghost) { const gp = greyPic(p.token); if (gp) { cx.save(); cx.globalAlpha *= p.ghost; cx.drawImage(gp, x0, y0, ww, hh); cx.restore() } } }\n    else {")
# --- naming
rep("""showUI(`<div class="pan">${cmd(`${esc(TYPES[p.type].label)} #""","""showUI(`<div class="pan mid">${cmd(`${esc(TYPES[p.type].label)} #""")
rep("""<div class="row"><button class="btn" data-act="confirmNames" data-id="${id}">To the Hangar</button><button class="btn alt" data-act="restart">Back</button></div></div>`);""","""<div class="row"><button class="btn alt" data-act="restart">Back</button><button class="btn" data-act="confirmNames" data-id="${id}">Accept</button></div></div>`);""")
G.save()
# the build keeps the turning pictures as files and never re-saves them (re-saving would keep only the first frame)
p='/home/claude/cockpit-commander/tools/deploy_split.py'; d=open(p).read()
if 'anim=1' not in d:
    a="# everything else still inline: re-encode too"; assert d.count(a)==1
    d=d.replace(a,"""def ani(m):
    b=base64.b64decode(m.group(1)); name='a/'+hashlib.sha1(b).hexdigest()[:12]+'.webp'; files[name]=b; return '"'+name+'"'
src=re.sub(r'"data:image/webp;anim=1;base64,([A-Za-z0-9+/=]+)"',ani,src)
"""+a); open(p,'w').write(d)
