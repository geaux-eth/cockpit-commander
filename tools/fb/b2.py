# GEAUX's first full round of notes on the test copy (Dec 26), part 2: first-flight practice, pause, Briefing Room, Hangar, orders sheet
import base64
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
def cut(a,b,new):
    global s; assert s.count(a)==1,(s.count(a),a[:100]); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# ================= flight: practice first, pause button =================
r("""  banner = school ? { t: 2.6, a: 'FLIGHT SCHOOL', b: 'Training flight' } : { t: 2.6, a: si === 7 ? 'FINAL MISSION' : 'MISSION ' + (si + 1), b: st.n };
  say(school ? "Welcome aboard, cadet. You're flying one of our fighters. Show me what you've got against those Mushroom Gnomes!" : st.brief, 6);
""","""  banner = null; view = ''; if (sel < 0) { sel = 0; hv = 0 }
  if (school || (si === 0 && !S.basics)) warmStart(); else missionStart();
""")
r("""/* ================= wave script ================= */""","""function missionStart() { const { si, st, school } = F;
  banner = school ? { t: 2.6, a: 'FLIGHT SCHOOL', b: 'Training flight' } : { t: 2.6, a: si === 7 ? 'FINAL MISSION' : 'MISSION ' + (si + 1), b: st.n };
  say(school ? "Welcome aboard, cadet. You're flying one of our fighters. Show me what you've got against those Mushroom Gnomes!" : st.brief, 6) }
/* ================= the first flight: learn the controls before the mission starts ================= */
// One thing at a time, on a paper card at the top; a gold ring marks the part of the screen it's about. Nothing here costs health, bombs or score.
const FINGER = matchMedia('(pointer:coarse)').matches;
function warmStart() { F.warm = { i: 0, t: 0, ok: 0, k: 0, mv: 0, lx: F.x, ly: F.y, b0: F.bombs, steps: ['fly', 'guns', 'hurt', 'bomb', 'item', ...(aliveCount() > 1 ? ['swap'] : []), 'pause', 'go'] } }
const WTXT = { fly: [FINGER ? 'Drag anywhere to fly.' : 'Use the arrow keys to fly.'], guns: ['Your guns fire by themselves.', 'Shoot these three down.'], hurt: ['Red fire is theirs. Dodge it.', 'This ring is your health.'],
  bomb: [FINGER ? 'Double-tap to drop a bomb.' : 'Press Space to drop a bomb.', 'It clears the sky.'], item: ['Fly into power-ups', 'to pick them up.'], swap: FINGER ? ['Tap your pilot, then tap', 'another to switch aircraft.'] : ['Press Q to switch aircraft.'], pause: ['Pause any time, up here.'], go: ['Practice is over.', 'Here they come!'] };
function warmFoes(n, o) { for (let i = 0; i < n; i++) addE('fly', W / 2 + (i - (n - 1) / 2) * 86, -30 - i * 16, Object.assign({ vy: 0, sway: 24, ph: i * 2, ty: 205 + (i % 2) * 34, fire: 99 }, o)) }
function warmTick(dt) { const w = F.warm, k = w.steps[w.i], first = w.t === 0; w.t += dt; w.mv += Math.hypot(F.x - w.lx, F.y - w.ly); w.lx = F.x; w.ly = F.y;
  for (const e of enemies) if (e.ty) { e.vy = e.y < e.ty ? 150 : 0; if (k !== 'hurt') e.fire = 99 }
  if (w.heal > 0) { w.heal -= dt; if (w.heal <= 0) for (const c of F.crew) c.hp = c.max }
  if (first) { w.cur0 = F.cur; w.k = 0; w.mv = 0; w.bombed = 0; F.bombs = Math.max(F.bombs, w.b0);
    if (k === 'guns') warmFoes(3); if (k === 'hurt') warmFoes(2, { fire: 1.2 }); if (k === 'bomb') warmFoes(4); if (k === 'item') { addItem('P', W / 2, 60); w.it = items[items.length - 1]; w.it.vx = 0 } if (k === 'go') { ebullets = []; F.crew.forEach(c => c.hp = c.max) } }
  if (k === 'hurt') { if (enemies.filter(e => !e.dead).length < 1 && w.t < 7) warmFoes(2, { fire: .8 }) }
  if (k === 'item' && !w.it.gone && w.it.y > H + 8) { addItem('P', clamp(F.x, 60, W - 60), -10); w.it = items[items.length - 1]; w.it.vx = 0 }
  const done = k === 'fly' ? w.mv > 170 : k === 'guns' ? w.k >= 3 : k === 'hurt' ? w.t > 8.5 : k === 'bomb' ? w.bombed : k === 'item' ? w.it.gone : k === 'swap' ? F.cur !== w.cur0 : k === 'pause' ? w.t > 3.6 : w.t > 2.2;
  if (done || w.ok) w.ok += dt; if (w.ok > (k === 'go' || k === 'pause' || k === 'hurt' ? .01 : .75)) { if (k === 'hurt') for (const e of enemies) if (!e.dead) { e.dead = true; explode(e.x, e.y, false); wreck(e) } w.ok = 0; w.t = 0; w.i++; sfx.tick && sfx.tick(); if (w.i >= w.steps.length) warmEnd() } }
function warmEnd() { const w = F.warm; F.warm = null; F.t = 0; F.score = F.downed = F.spawned = F.hats = 0; F.pow = 1; F.bombs = w.b0; F.shield = 0; F.crew.forEach(c => c.hp = c.max); enemies = []; ebullets = []; items = []; if (!F.school) { S.basics = true; save() } missionStart() }
const WSKIP = { x: W - 118, y: H - 50, w: 108, h: 36 };
function drawWarm() { const w = F.warm, k = w.steps[w.i], L = WTXT[k], h = L.length > 1 ? 66 : 48, x = 46, y = 96, ww = W - 92, a = Math.min(1, w.t / .22);
  const hl = k === 'hurt' || k === 'swap' ? { x: 41, y: H - 41, r: 40 } : k === 'bomb' ? { x: 34, y: 77, r: 28 } : k === 'pause' ? { x: PAUSE.x, y: PAUSE.y, r: 25 } : k === 'item' && w.it && !w.it.gone ? { x: w.it.x, y: w.it.y, r: 26 } : null;
  if (hl) { const q = (Math.sin(T * 6) + 1) / 2; cx.lineWidth = 7; cx.strokeStyle = '#220d01'; cx.beginPath(); cx.arc(hl.x, hl.y, hl.r + q * 5, 0, 7); cx.stroke(); cx.lineWidth = 3.5; cx.strokeStyle = '#fdd031'; cx.stroke() }
  if (k === 'swap' && F.tray > .9) F.crew.forEach((c, i) => { if (i === F.cur) return; const q = portPos(i); cx.lineWidth = 3; cx.strokeStyle = '#fdd031'; cx.beginPath(); cx.arc(q.x, q.y, q.r + 8 + Math.sin(T * 6) * 2, 0, 7); cx.stroke() });
  cx.save(); cx.globalAlpha = a; cx.translate(0, (1 - a) * -10); nine(UI.n_orders, 60, 60, 17, 17, x, y, ww, h);
  cx.fillStyle = '#2b1a10'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.font = '15px Typed,monospace'; L.forEach((t, i) => cx.fillText(t, W / 2, y + h / 2 + 1 + (i - (L.length - 1) / 2) * 20));
  if (w.ok && k !== 'go' && k !== 'pause') { cx.strokeStyle = '#220d01'; cx.lineCap = 'round'; cx.lineJoin = 'round'; for (const [c, l] of [['#220d01', 9], ['#6fa53c', 5]]) { cx.strokeStyle = c; cx.lineWidth = l; cx.beginPath(); cx.moveTo(x + ww - 24, y + 4); cx.lineTo(x + ww - 14, y + 14); cx.lineTo(x + ww + 6, y - 10); cx.stroke() } }
  cx.restore();
  const b = WSKIP; nine(UI.n_btnC, 66, 44, 21, 14, b.x, b.y, b.w, b.h); stencil('SKIP PRACTICE', b.x + b.w / 2 + .5, b.y + b.h / 2, 9, '#2b1a10', 'center') }

/* ================= wave script ================= */""")
r("  while (spawnQ.length && spawnQ[0].t <= F.t &&","  if (F.warm) warmTick(dt); else while (spawnQ.length && spawnQ[0].t <= F.t &&")
r("  e.dead = true; F.score += e.pts; award(e.xp);\n","  if (F.warm) { e.dead = true; F.warm.k++; explode(e.x, e.y, false); wreck(e); return }\n  e.dead = true; F.score += e.pts; award(e.xp);\n")
r("  if (!caps.includes('pause')) drawPause();\n","  if (!caps.includes('pause')) drawPause(); if (F.warm) drawWarm();\n")
r("  const p = lp(e);\n  { const l = portPos(F.cur);","  const p = lp(e);\n  if (!caps.includes('pause') && Math.hypot(p.x - PAUSE.x, p.y - PAUSE.y) < 27) { pause(false); return }\n  if (F.warm && p.x > WSKIP.x - 4 && p.y > WSKIP.y - 4) { warmEnd(); return }\n  { const l = portPos(F.cur);")
cut("  ui.innerHTML = `<div class=\"pan\" style=\"margin-top:40%\"><h2>PAUSED</h2>","  ui.classList.add('on');","""  ui.innerHTML = `<div class="ord" style="margin-top:calc(170*var(--u))"><div class="cl"></div><div class="or2">Paused</div><button class="b3 red big" data-act="resume">Keep flying</button><button class="b3" data-act="quit">Leave the mission</button><p class="sm">Leaving ends the mission.<br>You keep the XP you've earned.</p></div>`;
""")
# ================= words =================
r("Nothing brings down a Gnome flier faster.","Nothing brings down enemy aircraft faster.")
r("find the nearest Gnome.|","find the nearest enemy.|")
r("aim themselves at the nearest Gnome.","aim themselves at the nearest enemy.")
s=s.replace("Gnomes downed: ${p.downed || 0}","Enemies downed: ${p.downed || 0}").replace("${p.downed || 0} Gnomes downed","${p.downed || 0} enemies downed").replace("${downed} Gnomes downed","${downed} enemies downed").replace("Medal earned: 70% of Gnomes downed.","Medal earned: 70% of enemies downed.").replace("No medal: down 70% of the Gnomes for one.","No medal: down 70% of the enemies for one.")
# ================= dialogue: one sentence to a line, Read again at the end of the section =================
cut("function pagesOf(t) {","function dlgSet(","""function pagesOf(t) { if (t.includes('|')) return t.split('|').flatMap(pagesOf); const N = 34, ss = (t.match(/[^.!?]+[.!?]+["']?\\s*|[^.!?]+$/g) || [t]).map(x => x.trim()).filter(Boolean), un = [];
  for (const x of ss) { const l = un[un.length - 1]; if (l && x.length < 13 && l.split(' ').length < 4 && (l + ' ' + x).length <= N) un[un.length - 1] = l + ' ' + x; else un.push(x) }   // "Fighters. Bombers. Helicopters." stays on one line
  const out = []; let cur = '', n = 0; for (const u of un) { const k = Math.ceil(u.length / N); if (cur && n + k > 3) { out.push(cur); cur = ''; n = 0 } cur += (cur ? '\\n' : '') + u; n += k } if (cur) out.push(cur); return out }
""")
cut("function dlgHTML() {","function briefPanel() {","""function dlgHTML() { return `<div class="dlgw"><div class="dlg" id="dlg" data-act="dlgTap"><b class="nm">Commander Orpington</b><div class="dt" id="dt"></div><div class="menu" id="dmenu">${DLG.menu}</div><div class="dft"><button class="rep" data-act="dlgRe">↻ Read again</button><i class="arw" aria-hidden="true">▼</i></div></div></div>` }
""")
# ================= Briefing Room: learn the three aircraft, pick one, then pick the pilot =================
tv={k:'data:video/mp4;base64,'+base64.b64encode(open(f'/home/claude/cockpit-commander/art/models/turn_{k}.mp4','rb').read()).decode() for k in ('cock','bear','rac')}
r("const flyUrl = {}; function flySrc(t) {","// each aircraft turning a full circle (tools/models3d/turntable.py): the left frame\nconst TURN = {"+', '.join(f'{k}: "{v}"' for k,v in tv.items())+"};\nconst turnTag = t => `<video src=\"${flySrc('T' + t)}\" muted autoplay loop playsinline onplaying=\"this.classList.add('on')\"></video>`;\nconst flyUrl = {}; function flySrc(t) {")
r("function flySrc(t) { const d = FLY[t];","function flySrc(t) { const d = FLY[t] || TURN[t.slice(1)];")
i=s.index("  else if (B.step === 'type') {\n    strip ="); j=s.index("  B.hs = B.step === 'type'",i)
s=s[:i]+"""  else if (B.step === 'type') {
    strip = `<div class="pvs"><div><div class="pv" id="pv1">${turnTag(t)}</div><span>${k.kind}</span></div><div><button class="pv" id="pv2" data-act="flyBig" aria-label="Watch the ${k.kind.toLowerCase()} fly, bigger">${flyTag(t)}</button><span>Tap to watch</span></div></div>`;
    dlgSet(KIND_TXT[t], () => B.ti < 2 ? brGo('type', B.ti + 1) : brGo('kind')) }
  else if (B.step === 'kind') dlgSet("Which will you choose?|Before we begin, you must choose your Squad Leader.|He will captain your squadron from the first mission to the last.|This decision is permanent and can't be undone, so choose wisely.", null, (roster().length ? `<div class="mrow">${KINDS.map(q => `<button class="btn sm" data-act="bKind" data-t="${q}">${TYPES[q].kind}</button>`).join('')}</div>` : '<button class="btn sm" data-act="school">Fly the demo</button>') + '<button class="btn sm alt" data-act="bBack">Review the briefing</button>');
  else if (B.step === 'who') { const p = seatPilot(t);
    if (!p) dlgSet(`No ${k.kind.toLowerCase()} pilot has answered the call. Want a ${k.label} to be your Squad Leader? Recruit one now.`, null, `<a class="btn sm" href="${shopFor(t)}" target="_blank" rel="noopener">Get a ${k.label} pilot</a><button class="btn sm alt" data-act="bOther">Choose another aircraft</button>`);
    else dlgSet('Who will it be?', null, `<div class="mrow who"><button class="btn sm alt" data-act="bPrev" aria-label="Previous pilot">‹</button><b id="whoN">${esc(p.name)}</b><button class="btn sm alt" data-act="bNxt" aria-label="Next pilot">›</button></div><button class="btn sm" data-act="bPick">Choose this pilot</button><button class="btn sm alt" data-act="bOther">Choose another aircraft</button>`) }
  else if (B.step === 'confirm') { const p = pilot(B.sel);
    dlgSet(`${p.name}, ${TYPES[p.type].kind.toLowerCase()} pilot.|Make him your Squad Leader? This can't be undone.`, null, `<div class="mrow"><button class="btn sm" data-act="pickLeader" data-id="${p.id}">I'm sure</button><button class="btn sm alt" data-act="bNot">Not yet</button></div>`) }
"""+s[j:]
r("B.hs = B.step === 'type' ? 262 : B.step === 'confirm' ? 330 : 360;","B.hs = B.step === 'type' ? 285 : B.step === 'intro' ? 420 : 372;")
i=s.index("    if (B.step === 'type') { const t = KINDS[B.ti]; if (Math.abs(d) > 30"); j=s.index("function brFaces()",i)
s=s[:i]+"""    if (B.step === 'type') { dlgTap(); return }
    if (B.step === 'who') { if (Math.abs(d) > 30) brCycle(KINDS[B.ti], d < 0 ? 1 : -1); else if (seatPilot(KINDS[B.ti])) brPick(); return }
    if (B.step !== 'kind') return;
    const last = DLG.pi === DLG.pages.length - 1 && DLG.n >= DLG.pages[DLG.pi].length; if (!last) { dlgTap(); return }
    brKind(rx < 467 ? 'cock' : rx < 805 ? 'bear' : 'rac') });
}
function brKind(t) { B.ti = KINDS.indexOf(t); sfx.swap(); if (seatList(t).length === 1) brPick(); else brGo('who') }
function brPick() { const p = seatPilot(KINDS[B.ti]); B.sel = p.id; B.ct = T; B.pt = T + (briefArt(p) ? .45 : 0); sfx.swap(); setTimeout(() => { if (B && B.sel === p.id && B.step === 'confirm') voice(p.type, 'pick') }, 600); brGo('confirm') }
const briefArt = p => p.token != null && (FRONT_ART[p.token] || PILOT_ART[p.token]);
function brCycle(t, d) { if (seatList(t).length < 2) return; B.idx[t] += d; sfx.swap(); const p = seatPilot(t), n = document.getElementById('whoN'); if (n) n.textContent = p.name; voice(p.type, 'pick'); B.pt = T }
"""+s[j:]
r("if (B.step === 'confirm' && B.sel) { const S2 = SEATS[pilot(B.sel).type]; return","if (B.step === 'who' || (B.step === 'confirm' && B.sel)) { const S2 = SEATS[KINDS[B.ti]]; return")
r("B.sel = id; B.ct = T; B.pt = T + .45; brGo('confirm'); DLG","B.sel = id; B.ti = KINDS.indexOf(p.type); B.ct = T; B.pt = T + .45; brGo('confirm'); DLG")
r("    if (!chosen) { drawEasel(p, SEATS[t].x, SEATS[t].y, 0); continue }","    // no full-body art yet: his picture stays on the easel and gives a small hop (GEAUX, Dec 26: it used to fall over and turn into an old stand-in easel)\n    if (chosen && !briefArt(p)) { const u = Math.min(1, ct / .5); drawEasel(p, SEATS[t].x, SEATS[t].y - Math.sin(u * Math.PI) * 34, 0); continue }\n    if (!chosen) { drawEasel(p, SEATS[t].x, SEATS[t].y, 0); continue }")
r("  const dt = T - B.pt, hop = picked && dt < 1 ?","  drawEasel(p, px, py, 0); return;\n  const dt = T - B.pt, hop = picked && dt < 1 ?")
r("  const pk = parkArt(d); if (pk && sprOk(pk)) { const k = Math.min(r1.w","  const pk = T - B.st > 3 && !document.querySelector('#pv1 video.on') && parkArt(d); if (pk && sprOk(pk)) { const k = Math.min(r1.w")
r("  else if (a === 'bNext') { if (B.step === 'intro') brGo('type', 0); else if (B.step === 'type' && B.ti < 2) brGo('type', B.ti + 1); else brGo('choose') }\n","  else if (a === 'bKind') brKind(b.dataset.t); else if (a === 'bOther') { B.sel = null; brGo('kind'); dlgEnd() } else if (a === 'bPrev') brCycle(KINDS[B.ti], -1); else if (a === 'bNxt') brCycle(KINDS[B.ti], 1); else if (a === 'bPick') brPick();\n")
r("  else if (a === 'bNot') { B.sel = null; brGo('choose') }","  else if (a === 'bNot') { B.sel = null; if (seatList(KINDS[B.ti]).length > 1) brGo('who'); else { brGo('kind'); dlgEnd() } }")
r("B.sel = null; B.step = 'choose'; B.st = T; briefing()","B.sel = null; B.step = 'kind'; B.st = T; briefing()")
r("function dlgReplay() {","function dlgEnd() { DLG.pi = DLG.pages.length - 1; DLG.n = 1e9; const el = document.getElementById('dt'); if (el) el.textContent = DLG.pages[DLG.pi] }\nfunction dlgReplay() {")
# ================= Hangar: the pilot up close with his aircraft behind him; back out for the whole aircraft =================
r("const re = rev.id === p.id && rev.t < 1.5 ? revEnv(rev.t) : 0; if (re > 0) cx.translate(rnd(-1, 1) * 1.6 * re, rnd(-1, 1) * 1.1 * re);","// the engine starts: propellers, smoke and sound; the aircraft itself stays still (GEAUX, Dec 26)")
r("PARK_W = { cock: 178, bear: 222, rac: 153 }, PARK_X = { cock: 52, bear: 42, rac: 52 };","PARK_W = { cock: 178, bear: 222, rac: 166 }, PARK_X = { cock: 52, bear: 42, rac: 50 };")
r("function drawShowroom() {","""// hz: 1 = up close with the pilot, his aircraft big behind him; 0 = the whole aircraft in its bay
let hz = 1, hzWant = 1, autoOrders = false, mcSel = 0;
const hzE = () => { const u = clamp(hz, 0, 1); return u * u * (3 - 2 * u) }, HZ = { x: 208, y: 379, k: .75 };
function hzFar(e) { const k = 1 + HZ.k * e; cx.translate(HZ.x, HZ.y); cx.scale(k, k); cx.translate(-HZ.x, -HZ.y) }
function hzTog() { hzWant = 1 - hzWant; sfx.swap(); const b = document.getElementById('hzB'); if (b) b.textContent = hzWant ? 'See aircraft' : 'See pilot' }
function drawShowroom() {""")
r("    for (const [off, i] of vis) { const im = i === -1 ? UI.office","    if (view === 'hangar') hzFar(hzE());\n    for (const [off, i] of vis) { const im = i === -1 ? UI.office")
r("  // spotlight\n","  const hE = view === 'hangar' ? hzE() : 0; cx.save(); if (hE) hzFar(hE);\n  // spotlight\n")
i=s.index("function drawBay(p, x, off) {"); a="  const px = x - 92, py = 404, hop = pulse"; assert s.count(a)==1
r(a,"  cx.restore(); if (hE > .02) { cx.fillStyle = `rgba(214,196,160,${.2 * hE})`; cx.fillRect(0, 0, W, H) }   // a little haze keeps the aircraft behind him\n  cx.save(); if (hE) { const k = 1 + 2.35 * hE; cx.translate(x - 92 + 12 * hE, 404 + 88 * hE); cx.scale(k, k); cx.translate(-(x - 92), -404) }\n"+a)
r("""  }
  // name plate
  if (view !== 'visitor') return;""","""  }
  cx.restore();
  // name plate
  if (view !== 'visitor') return;""")
r("  cx.save(); cx.translate(px, py - hop + bob * .5); cx.rotate(-tilt * .6);\n","  if (p.token != null && sprOk(BRI.easel)) { cx.save(); cx.translate(px, py - Math.max(0, hop)); const k = 88 / 470; cx.scale(k, k); drawEasel(p, 0, 0, 0); cx.restore() } else {\n  cx.save(); cx.translate(px, py - hop + bob * .5); cx.rotate(-tilt * .6);\n")
r("cx.fillText(p.token != null ? '#' + p.token : 'YOUR PILOT', 0, -45);\n  cx.restore();\n  }","cx.fillText(p.token != null ? '#' + p.token : 'YOUR PILOT', 0, -45);\n  cx.restore(); }\n  }")
r("    if (view === 'hangar' || view === 'office') { const d = sel - hv;","    hz = clamp(hz + dt / .55 * (view === 'hangar' && sel >= 0 && hzWant && !autoOrders ? 1 : -1), 0, 1);\n    if (autoOrders && view === 'office' && officeT >= 1) { autoOrders = false; brief() }\n    if (view === 'hangar' || view === 'office') { const d = sel - hv;")
r("goSel(sel + (d < 0 ? 1 : -1)); else if (view === 'hangar' && sel === -1) enterOffice() });","goSel(sel + (d < 0 ? 1 : -1)); else if (view === 'hangar' && sel === -1) enterOffice(); else if (view === 'hangar') hzTog() });")
i=s.index("    ${sel === -1 ? `<div class=\"hg3\">"); j=s.index("    ${TESTING ? '<div class=\"tst\">",i)
s=s[:i]+"""    ${sel === -1 ? `<div class="hg3"><button class="b3 red big" style="left:calc(60*var(--u));top:calc(56*var(--u));width:calc(240*var(--u));height:calc(50*var(--u))" data-act="office">Enter the Ops Room</button></div>` : (() => { const p = roster()[sel];
      return `<button class="b3 sml hzB" id="hzB" data-act="hzT">${hzWant ? 'See aircraft' : 'See pilot'}</button><div class="hg3"><button class="file" data-act="fileOpen" aria-label="Open ${esc(p.name)}'s file"><span class="no">No. ${p.token}</span><img class="ph" src="${PFP_URL(p.token)}" alt="">
        <span class="ln nm3" style="top:calc(36*var(--u))">${esc(p.name)}</span><span class="ln" style="top:calc(50.5*var(--u))">${TYPES[p.type].kind} pilot</span><span class="ln" style="top:calc(62.5*var(--u))">Level ${p.lvl}</span><span class="ln" style="top:calc(74.5*var(--u));color:#a32a1e">${S.leader === p.id ? 'Squad Leader' : ''}</span>${upProg(p) === 1 ? '<span class="upt">Upgrade ready</span>' : ''}</button>
      <button class="slip" data-act="mc"><span class="s1">Mission ${next + 1}</span><span class="s2">${esc(STAGES[next].n)}</span><span class="s3">Take flight</span></button></div>` })()}
"""+s[j:]
r("  else if (a === 'mc') { goSel(-1); setTimeout(","  else if (a === 'hzT') hzTog();\n  else if (a === 'backHangar') { sel = mcSel; hv = sel; officeT = 0; officeDir = 0; hangar() }\n  else if (a === 'mc') { mcSel = Math.max(0, sel); autoOrders = true; goSel(-1); setTimeout(")
r("  else if (a === 'leaveOffice') {","  else if (a === 'leaveOffice') { autoOrders = false;")
# ================= orders: one paper form =================
cut("function brief() {","function endMission(how) {","""function brief() {
  const st = STAGES[S.stage]; if (!S.deployed.includes(S.lead)) S.lead = S.deployed[0];
  showUI(`<div class="ord" style="margin-top:calc(78*var(--u))"><div class="cl"></div><div class="or1">Mission ${S.stage + 1}</div><div class="or2">${esc(st.n)}</div><p>${esc(st.brief)}</p>
    ${S.deployed.length > 1 ? '<div class="or3">Who leads?</div>' : ''}<div class="orp">${S.deployed.map(id => { const p = pilot(id); return `<button class="oc ${S.lead === id ? 'on' : ''}" data-act="leadb" data-id="${id}" aria-pressed="${S.lead === id}"><img src="${PFP_URL(p.token)}" alt=""><b>${esc(p.name)}</b><span>${TYPES[p.type].kind}</span></button>` }).join('')}</div>
    <button class="b3 red big" data-act="launch">Take off</button><button class="b3" data-act="backHangar">Back to the Hangar</button></div>`);
  view = 'office'; ui.classList.add('clear');
}
""")
# ================= one look for every page that is read: typed paper with cockpit keys =================
r("  <h3>Squadron name</h3>","  <h3>Name your squadron</h3>"); r("<h3>Squad Leader's name</h3>","<h3>Name your Squad Leader</h3>")
r(".pan{isolation:isolate}\n",""".pan{isolation:isolate}
#ui{--u:calc(1px*var(--s,1))}
.ord{position:relative;margin:calc(20*var(--u)) calc(14*var(--u)) 0;border-style:solid;border-width:calc(20*var(--u));border-image:url(${UIK.n_orders}) 60 fill / calc(22*var(--u)) stretch;font:calc(13.5*var(--u))/1.45 Typed,monospace;color:#2b1a10;text-align:center;padding:calc(16*var(--u)) calc(4*var(--u)) calc(4*var(--u));isolation:isolate}
.ord .cl{position:absolute;left:50%;top:calc(-44*var(--u));margin-left:calc(-48*var(--u));width:calc(96*var(--u));height:calc(53*var(--u));background:url(${UIK.n_clip}) center/contain no-repeat}
.ord p{margin:calc(10*var(--u)) 0 calc(14*var(--u));text-align:left}.ord p.sm{font-size:calc(11.5*var(--u));text-align:center;margin:calc(12*var(--u)) 0 0}
.ord .or1{color:#a32a1e;font-size:calc(14*var(--u))}.ord .or2{font-size:calc(25*var(--u));line-height:1.15}.ord .or3{font-size:calc(15*var(--u));margin:0 0 calc(7*var(--u))}
.ord .b3{display:block;width:100%;height:calc(44*var(--u));margin:calc(9*var(--u)) 0 0;font-size:calc(11.5*var(--u))}.ord .b3.big{height:calc(56*var(--u));font-size:calc(18*var(--u));margin-top:calc(14*var(--u))}
.orp{display:flex;justify-content:center;gap:calc(8*var(--u))}.oc{position:relative;width:calc(88*var(--u));padding:calc(6*var(--u)) calc(4*var(--u)) calc(5*var(--u));background:#fbf0d2;border:calc(2*var(--u)) solid #2b1a10;border-radius:0;font:calc(10.5*var(--u))/1.25 Typed,monospace;color:#2b1a10;cursor:pointer;opacity:.62}
.oc img{display:block;width:calc(68*var(--u));height:calc(68*var(--u));margin:0 auto calc(4*var(--u));filter:sepia(.28) saturate(.85)}.oc b,.oc span{display:block;font-weight:400;white-space:nowrap;overflow:hidden;text-overflow:clip}.oc span{color:#6b5236}
.oc.on{opacity:1;box-shadow:0 0 0 calc(3*var(--u)) #c2382a}.oc.on::after{content:'LEADS';position:absolute;right:calc(-5*var(--u));top:calc(52*var(--u));transform:rotate(-9deg);background:#fbf0d2;color:#c2382a;border:calc(1.8*var(--u)) solid #c2382a;padding:calc(2*var(--u)) calc(5*var(--u)) calc(1*var(--u));font-size:calc(10.5*var(--u));line-height:1}
.slip{right:calc(5*var(--u));top:calc(2*var(--u));width:calc(122*var(--u));height:calc(107*var(--u));border-style:solid;border-width:calc(10*var(--u));border-image:url(${UIK.n_orders}) 60 fill / calc(15*var(--u)) stretch;background:none;padding:0;font-family:Typed,monospace;color:#2b1a10;text-align:center;cursor:pointer}
.slip>*{position:absolute;left:0;right:0;white-space:nowrap}.slip .s1{top:calc(3*var(--u));font-size:calc(12*var(--u));color:#a32a1e}.slip .s2{top:calc(18*var(--u));font-size:calc(10.5*var(--u))}.slip .s3{top:calc(38*var(--u));height:calc(46*var(--u));left:calc(-2*var(--u));right:calc(-2*var(--u));background:#c2382a;border:calc(2.4*var(--u)) solid #2b1a10;border-radius:calc(5*var(--u));box-shadow:inset 0 calc(-3.5*var(--u)) 0 #8f2419;color:#fff3d6;font:calc(13*var(--u))/calc(39*var(--u)) Panel,sans-serif;letter-spacing:.03em;text-transform:uppercase}
.slip:active .s3{box-shadow:none;background:#a92f22}
.hg3 .upt{right:calc(24*var(--u));bottom:calc(13*var(--u));background:#c2382a;color:#fff3d6;font-size:calc(9*var(--u));line-height:1;padding:calc(3.5*var(--u)) calc(5*var(--u)) calc(2.5*var(--u));transform:rotate(-3deg)}
.hzB{position:absolute;right:calc(8*var(--u));top:calc(10*var(--u));width:calc(104*var(--u));height:calc(34*var(--u));z-index:4}
.pan,.dlg{border-style:solid;border-width:calc(18*var(--u));border-image:url(${UIK.n_orders}) 60 fill / calc(21*var(--u)) stretch;color:#2b1a10;font-family:Typed,monospace}
.pan h2,.pan h3{font-family:Typed,monospace;color:#2b1a10;font-weight:400;letter-spacing:0;text-shadow:none}
.dlg{min-height:0;padding:calc(1*var(--u)) calc(3*var(--u)) 0;margin:0}.dlg .nm,.say b{display:block;border:0;border-image:none;padding:0;margin:0 0 calc(5*var(--u));font:calc(12*var(--u))/1.2 Typed,monospace;color:#a32a1e;text-shadow:none;letter-spacing:0}
.dlg .dt{font-weight:400;font-size:calc(15*var(--u));line-height:1.42;min-height:4.3em}
.dlgw .menu{position:static;display:none;border:0;border-image:none;margin:calc(4*var(--u)) 0 0;padding:0;gap:calc(5*var(--u))}.dlgw .menu.on{display:flex}.mrow{display:flex;gap:calc(5*var(--u));align-items:center}.mrow>.btn{flex:1}.mrow.who>.btn{flex:0 0 calc(54*var(--u));font-size:calc(20*var(--u))}.mrow.who b{flex:1;text-align:center;font:calc(16*var(--u))/1.2 Typed,monospace}
.dft{display:flex;justify-content:space-between;align-items:center;height:calc(22*var(--u));margin-top:calc(2*var(--u))}.dlg .rep{display:block;visibility:hidden;position:static;width:auto;height:calc(22*var(--u));border:0;border-radius:0;background:none;color:#5f7a87;font:calc(12.5*var(--u))/1 Typed,monospace;padding:0 calc(10*var(--u)) 0 0;text-decoration:underline}.dlg.end .rep{visibility:visible}.dlg .arw{position:static;font-size:calc(17*var(--u));color:#a32a1e;padding-left:calc(30*var(--u))}
.btn,.btn.red{border-width:calc(9*var(--u)) calc(14*var(--u));border-image:url(${UIK.n_btnR}) 44 66 44 66 fill / calc(14*var(--u)) calc(21*var(--u)) stretch;color:#fff3d6;text-shadow:0 1px 0 #5c150d;font:calc(12*var(--u))/1.1 Panel,sans-serif;letter-spacing:.04em;text-transform:uppercase;padding:calc(6*var(--u)) calc(6*var(--u))}.btn:active,.btn.red:active{border-image-source:url(${UIK.n_btnRp})}
.btn.alt{border-image:url(${UIK.n_btnC}) 44 66 44 66 fill / calc(14*var(--u)) calc(21*var(--u)) stretch;color:#2b1a10;text-shadow:none}.btn.alt:active{border-image-source:url(${UIK.n_btnCp})}
.btn.sm{border-width:calc(8*var(--u)) calc(12*var(--u));border-image-width:calc(12*var(--u)) calc(18*var(--u));font-size:calc(11*var(--u));padding:calc(5*var(--u)) calc(2*var(--u));min-height:calc(40*var(--u));box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;text-decoration:none}.btn.big{font-size:calc(17*var(--u))}
.pv,.flyb{border-image:none;border:calc(3*var(--u)) solid #2b1a10;background:#cdb98f;outline:calc(4*var(--u)) solid #f5e3bd;outline-offset:calc(-1*var(--u))}button.pv{width:calc(100% - 6px)}.pv{height:calc(100*var(--u));margin-bottom:calc(8*var(--u));overflow:hidden}.pvs{margin:calc(9*var(--u)) calc(14*var(--u)) calc(5*var(--u));gap:calc(16*var(--u))}.pvs>div{font:calc(12*var(--u))/1 Panel,sans-serif;letter-spacing:.05em}#pv1 video{object-position:50% 50%}
""")
open(P,'w').write(s); print('ok')
import re,subprocess
js='\n'.join(m for m in re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)); open('/tmp/p.js','w').write(js); print(subprocess.run(['node','--check','/tmp/p.js'],capture_output=True,text=True).stderr[-700:] or 'parses')
