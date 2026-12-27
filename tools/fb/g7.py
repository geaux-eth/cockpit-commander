# Ops Room, the map as the place you pick missions, the flight there, and the page after a mission (GEAUX, Dec 27, 4:32 pm)
import g_lib as G; from g_lib import rep,cut
# ---------- walking in and out
cut("function enterOffice() {","const WALLS = [","""// the Hangar and the Ops Room are one building: "Choose a mission" walks you there and straight up to the map
function opsWalk(to) { if (view !== 'hangar' || opsGo) return; mcSel = Math.max(0, sel); opsGo = to; sel = -1; sfx.swap(); hangar() }
function enterOps() { const map = opsGo === 'map'; officeT = 0; officeDir = 1; ow = owv = map ? 1 : 0; owV = 0; pickM = S.stage; zoomK = ''; zoomT = 0; zoomDir = 0; if (map) { zoomTo('map', ID_R, ZR.map.slice(1)); zoomT = 0 } opsGo = ''; officeUI() }
let pickM = 0;
const wallOf = () => ((Math.round(ow) % 3) + 3) % 3;
""")
rep("const WALLS = [\"Mission board and hat rack\", 'The map', 'Wall of Fame'];\n","")
rep("sel = clamp(sel, -1, roster().length - 1);","sel = opsGo ? -1 : clamp(sel, 0, roster().length - 1);")
cut("  state = 'ui'; const ret = S.pilots.filter(p => p.away);","  view = 'office'; ui.classList.add('clear'); bindSwipe();\n}\nfunction turnWall","""  state = 'ui'; const ret = S.pilots.filter(p => p.away), w = wallOf(), up = zoomK && zoomDir >= 0;
  const page = (h, p, back, fw) => `<div class="stage" id="stage">${up ? '' : '<button class="btn nav ch l" data-act="owPrev" aria-label="Turn left">‹</button><button class="btn nav ch r" data-act="owNext" aria-label="Turn right">›</button>'}</div><div class="of4"><div class="sh"></div><div class="t4" style="left:calc(24*var(--u));top:calc(15*var(--u));font-size:calc(17*var(--u))">${h}</div><p style="top:calc(41*var(--u))">${p}</p>${up && zoomK !== 'map' ? '<button class="b3 bk" data-act="zoomOut">Back</button>' : '<button class="b3 bk" data-act="leaveOffice">Hangar</button>'}${fw || ''}</div>`;
  const go = '<button class="b3 go fw s" data-act="toMap">Choose a mission</button>';
  if (w === 1) { const i = pickM, st = STAGES[i], done = S.cleared[i], open = i === S.stage || done, short = i === 7 && roster().length < 3;
    showUI(page(`Mission ${i + 1}: ${esc(st.n)}`, open ? (short ? 'This one takes all three: a fighter, a bomber and a helicopter.' : esc(st.brief)) : `Held by the ${st.foe.replace(/^The /, '')}. Win ${esc(STAGES[i - 1].n)} first.`, 0, `<button class="b3 go fw" data-act="takeoff" ${open && !short ? '' : 'disabled'}>${done && i !== S.stage ? 'Fly it again' : 'Take off'}</button>`), keep) }
  else if (w === 0) { const hats = STAGES.slice(0, 6).map((s, i) => S.hats[i] ? `${S.hats[i]} from the ${s.foe}` : '').filter(Boolean).join(', ');
    showUI(zoomK === 'pegs' ? page('Hat rack', hats ? `Caps you knocked off in battle: ${hats}.` : 'Caps you knock off the Gnomes in battle hang here. Nothing yet.', 0, go)
      : zoomK === 'cork' ? page('Squadron record', `Next up: Mission ${S.stage + 1}, ${esc(STAGES[S.stage].n)}. Every mission you win gets pinned here with its score.`, 0, go)
      : page('Ops Room', 'Tap the board for your record, or the hat rack for what you brought home. Turn to see the map and the Wall of Fame.', 0, go), keep) }
  else { const q = zoomK === 'frame' && ret[zFrame];
    showUI(page(q ? esc(q.name) : 'Wall of Fame', q ? `${TYPES[q.type].kind} pilot, level ${q.lvl}. ${q.missions || 0} missions, ${q.downed || 0} shot down. Retired. If he comes back to your wallet, he flies again.` : ret.length ? 'Pilots who left the squadron. Tap the wall, then a frame.' : 'Pilots who leave your squadron are remembered here. If one comes back to your wallet, he flies again at his old level.', 0, go), keep) }
""")
rep("function turnWall(d) { if (zoomK) { zoomDir = -1; return } const w = clamp(ow + d, 0, 2); if (w === ow) return; ow = w; sfx.paper(); officeUI(true) }","function turnWall(d) { if (zoomK || Math.abs(ow - owv) > .6) return; ow += d; RC = {}; officeUI(true) }")
rep("zFrame = fr === undefined ? -1 : fr; zoomT = 0; zoomDir = 1; sfx.paper() }","zFrame = fr === undefined ? -1 : fr; zoomT = 0; zoomDir = 1 }")
rep("  if (zoomK) { zoomDir = -1; sfx.paper(); return }\n  if (Math.abs(owv - ow) > .05) return;","""  if (zoomK === 'map') { const v = zoomView(), R = ZR.map, mx = ((px - v.tx) / v.sc - R[1]) / R[3] * 1200, my = ((py - v.ty) / v.sc - R[2]) / R[4] * 800; let b = -1, bd = 120; PLACES.forEach(([x, y], i) => { const d = Math.hypot(x - mx, y - my); if (d < bd) { bd = d; b = i } }); if (b >= 0 && b !== pickM) { pickM = b; sfx.swap(); officeUI(true) } return }
  if (zoomK) { zoomDir = -1; officeUI(true); return }
  if (Math.abs(owv - ow) > .05) return;""")
rep("if (w === ow && px >= x && px <= x + rw && py >= y && py <= y + rh) { zoomTo(k, ID_R, [x, y, rw, rh]); return } }","if (w === wallOf() && px >= x && px <= x + rw && py >= y && py <= y + rh) { zoomTo(k, ID_R, [x, y, rw, rh]); officeUI(true); return } }")
rep("{ zoomTo('frame', ZR.fame.slice(1), FRAME_CROP[k], k); return }","{ zoomTo('frame', ZR.fame.slice(1), FRAME_CROP[k], k); officeUI(true); return }")
# close-ups: hard edges, the room behind goes dark. It used to fade its edges into the enlarged room, and the two never lined up
cut("  const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; const g = c.getContext('2d'); g.drawImage(im, 0, 0);\n  if (k !== 'map')","  return CLOSE_C[k] = c;","  const c = im;\n")
rep("get(k)","get(k)",0)
# ---------- the map's own marks: where you are, what's won, what's next. px in the close-up, 1200 x 800
rep("const CLOSE_C = {};","""const PLACES = [[626, 392], [580, 290], [942, 214], [420, 470], [530, 152], [190, 560], [186, 316], [160, 138]], HOME_P = [812, 560];
function drawMapMarks() {   // in the close-up's own pixels
  PLACES.forEach(([x, y], i) => { const done = S.cleared[i], next = i === S.stage, on = i === pickM;
    if (on) { const q = (Math.sin(T * 4.5) + 1) / 2, r = 74 + q * 6; cx.lineWidth = 15; cx.strokeStyle = '#2b1a10'; cx.beginPath(); cx.ellipse(x, y + 6, r, r * .74, 0, 0, 7); cx.stroke(); cx.lineWidth = 8; cx.strokeStyle = done || next ? '#f2b83c' : '#cdbb95'; cx.stroke() }
    if (done) { cx.lineCap = 'round'; cx.lineJoin = 'round'; for (const [c, l] of [['#2b1a10', 24], ['#6fa53c', 13]]) { cx.strokeStyle = c; cx.lineWidth = l; cx.beginPath(); cx.moveTo(x + 40, y - 46); cx.lineTo(x + 56, y - 28); cx.lineTo(x + 90, y - 72); cx.stroke() } }
    else if (next) { const h = Math.abs(Math.sin(T * 2.6)) * 12, yy = y - 66 - h; cx.fillStyle = '#c2382a'; cx.strokeStyle = '#2b1a10'; cx.lineWidth = 7; cx.lineJoin = 'round'; cx.beginPath(); cx.moveTo(x, yy + 40); cx.lineTo(x - 26, yy - 4); cx.arc(x, yy - 14, 28, Math.PI * .87, Math.PI * .13); cx.closePath(); cx.fill(); cx.stroke(); cx.fillStyle = '#f7e7c1'; cx.beginPath(); cx.arc(x, yy - 14, 11, 0, 7); cx.fill(); cx.stroke() } }) }
// the squadron's record, pinned on the cork: next orders on the left, then every mission won. Drawn in the close-up's pixels
function drawBoard() {
  const note = (x, y, w, h, a, pin, L) => { cx.save(); cx.translate(x + w / 2, y); cx.rotate(a); cx.fillStyle = 'rgba(43,26,16,.28)'; cx.fillRect(-w / 2 + 6, 8, w, h); cx.fillStyle = '#f7ebcb'; cx.strokeStyle = '#2b1a10'; cx.lineWidth = 3; cx.fillRect(-w / 2, 0, w, h); cx.strokeRect(-w / 2, 0, w, h);
    cx.textAlign = 'center'; cx.textBaseline = 'middle'; for (const [t, yy, f, c] of L) { let z = f; cx.font = z + 'px ' + TYPED; while (cx.measureText(t).width > w - 24 && z > 12) { z -= 1; cx.font = z + 'px ' + TYPED } cx.fillStyle = c || '#2b1a10'; cx.fillText(t, 0, yy) }
    cx.fillStyle = pin; cx.lineWidth = 3; cx.beginPath(); cx.arc(0, 8, 10, 0, 7); cx.fill(); cx.stroke(); cx.restore() };
  const won = STAGES.map((s, i) => i).filter(i => S.cleared[i]), st = STAGES[S.stage];
  note(372, 204, 270, 172, -.025, '#c2382a', [['Next up', 38, 25, '#a32a1e'], ['Mission ' + (S.stage + 1), 78, 26], [st.n, 118, 34]]);
  note(372, 404, 270, 150, .02, '#5f7fa5', [['Squadron total', 38, 24, '#a32a1e'], [Math.round(S.points).toLocaleString(), 76, 36], ['Best ' + Math.round(S.best || 0).toLocaleString(), 116, 23]]);
  won.slice(-4).forEach((i, k) => { const sc = (S.bests || {})[i] || 0; note(664 + (k % 2) * 6, 212 + k * 88, 122, 78, k % 2 ? .03 : -.03, '#6f8f4a', [[STAGES[i].n, 34, 21], [sc ? sc.toLocaleString() : 'Won', 60, 20, '#5c7a34']]) });
}
const CLOSE_C = {};""")
rep("const cl = closeArt(zoomK);\n    if (cl) { const a = clamp((zoomT - .72) / .28, 0, 1); if (a > 0) { cx.globalAlpha = a;","const cl = closeArt(zoomK);\n    if (cl) { const a = clamp((zoomT - .6) / .4, 0, 1); if (a > 0) { cx.globalAlpha = a; cx.fillStyle = '#231812'; cx.fillRect(-500, -500, 1500, 1500);")
rep("else cx.drawImage(cl, rx, ry, rw, rw * cl.height / cl.width); cx.globalAlpha = 1;","else { cx.drawImage(cl, rx, ry, rw, rw * cl.height / cl.width); cx.save(); cx.translate(rx, ry); cx.scale(rw / 1200, rw / 1200); if (zoomK === 'map') drawMapMarks(); if (zoomK === 'cork') drawBoard(); cx.restore(); cx.lineWidth = 1.2; cx.strokeStyle = '#120b07'; cx.strokeRect(rx, ry, rw, rw * cl.height / cl.width) } cx.globalAlpha = 1;")
rep("if (wi === 0) drawWallArt(0, 'close');","if (zoomK === 'pegs') drawWallArt(0, 'close');")
# ---------- the room turns: you stand in the middle and look round. Things near the edge of your view stretch, as they do when you turn your head
cut("  // turning: the wall you're leaving folds away","function bindSwipe","""  const wr = i => ((i % 3) + 3) % 3, fr = owv - Math.floor(owv), c = Math.sin(Math.PI * fr);
  if (c < .004) { drawWallArt(wr(Math.round(owv))); return }
  const TH = .74, tn = Math.tan(TH), ST = 1.5, EY = 262;
  for (let x = 0; x < W; x += ST) { const xn = (x + ST / 2 - W / 2) / (W / 2), ph = Math.atan(xn * tn), pc = xn * (1 - c) + ph / TH * c, v = 1 + (1 / Math.cos(ph) - 1) * c, u = owv + .5 + pc / 2, n = Math.floor(u), f = u - n, R = roomWall(wr(n)), sw = ST * 2 * ((1 - c) + c * tn / TH / (1 + xn * xn * tn * tn));
    cx.drawImage(R, clamp(f * W * 2 - sw / 2, 0, W * 2 - sw), 0, sw, R.height, x, EY - EY * v, ST + .6, R.height / 2 * v);
    const e = Math.min(f, 1 - f), sh = Math.max(0, 1 - e / .07) * .5; if (sh > .02) { cx.fillStyle = `rgba(20,12,6,${sh})`; cx.fillRect(x, 0, ST + .6, H) } }
}
let RC = {};
function roomWall(i) { if (RC[i]) return RC[i]; const im = wallImg(i), h = sprOk(im) ? W * im.naturalHeight / im.naturalWidth : 480, c = document.createElement('canvas'); c.width = W * 2; c.height = Math.ceil(h * 2); const g = c.getContext('2d'), old = cx; g.scale(2, 2); cx = g; try { drawWallArt(i) } finally { cx = old } return RC[i] = c }
""")
rep("const cv = document.getElementById('c'), cx = cv.getContext('2d'), ui","let cx; const cv = document.getElementById('c'), ui"); rep("ui = document.getElementById('ui');","ui = document.getElementById('ui'); cx = cv.getContext('2d');")
# ---------- buttons
rep("else if (a === 'brief') brief();","else if (a === 'ops') opsWalk('map');\n  else if (a === 'toMap') { zoomK = ''; zoomT = 0; zoomDir = 0; const d = 1 - wallOf(); if (d) { ow += d; RC = {}; mapAfter = true } else zoomTo('map', ID_R, ZR.map.slice(1)); officeUI() }\n  else if (a === 'zoomOut') { if (zoomDir >= 0) zoomDir = -1; officeUI(true) }\n  else if (a === 'takeoff') depart(pickM);")
rep("  else if (a === 'mc') { mcSel = Math.max(0, sel); autoOrders = true; goSel(-1); setTimeout(() => { if (view === 'hangar' && sel === -1) enterOffice() }, 620) }\n  else if (a === 'office') enterOffice();\n","")
rep("  else if (a === 'backHangar') { sel = mcSel; hv = sel; officeT = 0; officeDir = 0; hangar() }\n","")
rep("else if (a === 'leaveOffice') { autoOrders = false; if (zoomK)","else if (a === 'leaveOffice') { if (zoomK)"); rep("zFrom = zTo = ID_R; zFrame = -1 } ow = owv = 0; owV = 0; officeDir = -1; sfx.swap() }","zFrom = zTo = ID_R; zFrame = -1 } owv = ow; owV = 0; officeDir = -1; sfx.swap(); showUI(''); view = 'office'; ui.classList.add('clear') }")
rep("  else if (a === 'leadb') { S.lead = id; brief() }\n",""); i=G.s.index("  else if (a === 'leadd')"); j=G.s.index("\n",i); G.s=G.s[:i]+G.s[j+1:]
rep("else if (a === 'launch' || a === 'next') launch(S.stage);","else if (a === 'next') { sel = 0; opsGo = 'map'; hangar(); mcSel = Math.max(0, roster().findIndex(q => q.id === S.leader)); enterOps(); officeT = 1; zoomT = 1; hv = -1; hvV = 0 }")
cut("function brief() {","function endMission(how) {","")
# ---------- loop
rep("    hz = clamp(hz + dt / .55 * (view === 'hangar' && sel >= 0 && hzWant && !autoOrders ? 1 : -1), 0, 1);\n    if (autoOrders && view === 'office' && officeT >= 1) { autoOrders = false; brief() }\n","    if (opsGo && view === 'hangar' && Math.abs(hv + 1) < .04) enterOps();\n    if (mapAfter && view === 'office' && Math.abs(owv - ow) < .02 && !zoomK) { mapAfter = false; owv = ow; owV = 0; zoomTo('map', ID_R, ZR.map.slice(1)); officeUI(true) }\n")
rep("let pickM = 0;","let pickM = 0, mapAfter = false;")
rep("if (officeDir < 0 && officeT === 0) { officeDir = 0; hangar(true) }","if (officeDir < 0 && officeT === 0) { officeDir = 0; sel = mcSel; hangar() }")
rep("if (zoomK === 'frame') officeUI(true) } if (officeDir < 0","officeUI(true) } if (officeDir < 0")
# ---------- the flight there: over the map from Eastway to the place, down through the clouds, and the mission is on
rep("function launch(si, school) {","""let DEP = null;
function depart(si) { if (DEP) return; if (!ART_READY) { launch(si); return } audio(); sfx.swap(); if (musNow !== 'hangar') {} DEP = { si, t: 0 }; hideUI(); view = 'depart'; state = 'ui'; sp('whoosh', .3) || 0 }
const DEP_T = 2.9;
function stepDepart(dt) { DEP.t += dt; if (DEP.t >= DEP_T) { const si = DEP.si; DEP = null; launch(si); F.fog = 1 } }
function drawDepart() { const t = DEP.t, u = clamp((t - .25) / (DEP_T - .75), 0, 1), e = u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2, [x0, y0] = HOME_P, [x1, y1] = PLACES[DEP.si], im = UI.mapClose, p = pilot(S.lead);
  const bx = (x0 + x1) / 2 + (y1 - y0) * .22, by = (y0 + y1) / 2 - (x1 - x0) * .22, q = v => [(1 - v) * (1 - v) * x0 + 2 * v * (1 - v) * bx + v * v * x1, (1 - v) * (1 - v) * y0 + 2 * v * (1 - v) * by + v * v * y1], [x, y] = q(e), [nx, ny] = q(Math.min(1, e + .02)), [ox, oy] = q(Math.max(0, e - .02)), a = Math.atan2(ny - oy, nx - ox) + Math.PI / 2;
  const z = .98 + .9 * Math.pow(u, 2.2), k = Math.max(z, H / 800), cxx = clamp(x, W / 2 / k, 1200 - W / 2 / k), cy = clamp(y - 20, H / 2 / k, 800 - H / 2 / k);
  cx.fillStyle = '#231812'; cx.fillRect(0, 0, W, H); cx.save(); cx.translate(W / 2, H / 2); cx.scale(k, k); cx.translate(-cxx, -cy); if (sprOk(im)) cx.drawImage(im, 0, 0, 1200, 800);
  const bd = BODY[p.type], sh = bd && SPR[bd.set].shadow, s = 1.55 / k * (1 + .5 * Math.sin(Math.PI * Math.min(1, u * 1.15))); if (sprOk(sh)) { cx.save(); cx.translate(x + 20 * s, y + 34 * s); cx.rotate(a); cx.globalAlpha = .55; const w = sh.naturalWidth * (bd.len ? bd.len / bd.fh : bd.span / bd.fw) * s * .8; cx.drawImage(sh, -w / 2, -w / 2 * sh.naturalHeight / sh.naturalWidth, w, w * sh.naturalHeight / sh.naturalWidth); cx.restore(); cx.globalAlpha = 1 }
  cx.save(); cx.translate(x, y); cx.rotate(a); cx.scale(s, s); drawCraft(p, 0, 0, T, { spin: true, hp: 1, max: 1 }); cx.restore(); cx.restore();
  fogDraw(clamp((t - DEP_T + .75) / .7, 0, 1)) }
// painted clouds close over the screen (k 0 to 1); the mission opens as they part
function fogDraw(k) { if (k <= 0) return; const L = [[-60, 120, 9], [250, 40, 5], [120, 330, 12], [-40, 520, 6], [280, 470, 8], [130, 190, 3], [60, 610, 4], [330, 250, 10], [-20, 300, 1], [200, 560, 0]]; cx.save();
  L.forEach(([x, y, c], i) => { const im = TI['k' + (c % 14)]; if (!sprOk(im)) return; const o = 1 - Math.pow(1 - clamp(k * 1.35 - (i % 4) * .08, 0, 1), 2), w = 430, h = w * im.naturalHeight / im.naturalWidth, sd = i % 2 ? 1 : -1; cx.globalAlpha = Math.min(1, o * 1.5); cx.drawImage(im, x - w / 2 + 60 + sd * (1 - o) * 380, y - h / 2, w, h) });
  cx.globalAlpha = clamp((k - .55) / .4, 0, 1); cx.fillStyle = '#f2f6f1'; cx.fillRect(0, 0, W, H); cx.restore() }

function launch(si, school) {""")
rep("  if (state === 'ui' && view === 'brief' && B) { drawBrief(); return }","  if (view === 'depart' && DEP) { drawDepart(); return }\n  if (state === 'ui' && view === 'brief' && B) { drawBrief(); return }")
rep("  if (state === 'play' || state === 'dead') update(dt);\n  else {","  if (state === 'play' || state === 'dead') { if (F.fog > 0) F.fog = Math.max(0, F.fog - dt / .9); update(dt) }\n  else if (view === 'depart' && DEP) { T += dt; stepDepart(dt) }\n  else {")
rep("  if (F.air) drawAir();\n","  if (F.air) drawAir();\n  if (F.fog > 0) fogDraw(F.fog);\n")
# ---------- leaving early
rep("""<button class="b3 red big" data-act="resume">Resume</button><button class="b3" data-act="quit">Return to the Hangar</button>${muteKey()}<p class="sm">Leaving now ends the mission.<br>XP earned so far is kept.</p></div>`""","""${muteKey()}<p class="sm">Leave now and you lose the XP from this mission.</p><div class="mrow" style="margin-top:calc(12*var(--u))"><button class="b3" style="margin:0;flex:1;height:calc(50*var(--u))" data-act="quit">Leave</button><button class="b3 go" style="margin:0;flex:1.5;height:calc(50*var(--u));font-size:calc(16*var(--u))" data-act="resume">Resume</button></div></div>`""")
# ---------- after a mission: everything on one page, nothing to scroll
rep("if (F.score > S.best) S.best = Math.round(F.score);","if (F.score > S.best) S.best = Math.round(F.score); if (clear) { S.bests = S.bests || {}; S.bests[si] = Math.max(S.bests[si] || 0, Math.round(F.score)) }")
cut("  const title = clear ? (victory","function pause(fromMachine) {","""  const title = clear ? (victory ? 'The Mage is beaten' : 'Mission clear') : 'Squad grounded', st = STAGES[si], u1 = n => `calc(${n}*var(--u))`;
  const say1 = clear ? (victory ? "Franky's apples are safe, pilots. But the Gnomes never quit. Your next tour starts harder." : `Fine flying. ${F.downed} Gnomes sent home by parachute.`) : 'Everybody bailed out safe. Patch up in the Hangar and try again.';
  const at = (x, y, w, s) => `style="left:${u1(x)};top:${u1(y)}${w ? `;width:${u1(w)}` : ''}${s ? ';' + s : ''}"`, pts = Math.round(F.score), nextOk = clear && !victory, stampT = clear && !victory ? 'clear' : how === 'fail' ? 'grounded' : '';
  const rows = F.crew.map((c, i) => { const p = c.p, y = 278 + i * 84, up = p.lvl - c.lv0, full = p.xp / need(p.lvl) * 100;
    return `<img ${at(28, y, 54, `height:${u1(54)};border:${u1(2)} solid #2b1a10;border-radius:${u1(8)};box-sizing:border-box`)} src="${PFP_URL(p.token)}" alt=""><div class="t" ${at(94, y, 0, `font-size:${u1(14)}`)}>${esc(p.name)}</div><div class="t" style="right:${u1(28)};top:${u1(y)};font-size:${u1(14)}">+${c.xp} XP</div><span class="tb4 xp" ${at(94, y + 20, 238)}><i><b class="fill" style="--b:${full}%;--a:${up ? 0 : Math.max(0, full - c.xp / need(p.lvl) * 100)}%;width:${full}%"></b></i></span><div class="t" ${at(94, y + 41, 0, `font-size:${u1(11)};color:#6b4a2c`)}>Level ${p.lvl}</div>${up ? `<div class="t red" style="right:${u1(28)};top:${u1(y + 41)};font-size:${u1(11)}">${up} new point${up === 1 ? '' : 's'} to spend</div>` : ''}` }).join('');
  const down = F.downed, of = F.spawned; F = null; state = 'ui';
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div>
    ${stampT ? `<img class="stp" ${at(28, 26, 196)} src="${STAMP[stampT]}" alt="${title}">` : `<div class="t" ${at(28, 34, 0, `font-size:${u1(22)}`)}>${title}</div>`}<div class="t" style="right:${u1(28)};top:${u1(30)};text-align:right;font-size:${u1(12)};color:#6b4a2c">Mission ${si + 1}<br><span style="font-size:${u1(st.n.length > 14 ? 10 : 13)};color:#2b1a10">${esc(st.n)}</span></div>
    <div class="t red" ${at(28, 84, 0, `font-size:${u1(12)}`)}>Commander Orpington</div><div class="t" ${at(28, 101, 304, `font-size:${u1(13)};white-space:normal`)}>${esc(say1)}</div>
    <div class="t" ${at(28, 156, 0, `font-size:${u1(12)};color:#6b4a2c`)}>Points</div><div class="t" ${at(28, 172, 0, `font-size:${u1(27)}`)}>${pts.toLocaleString()}</div>
    <div class="t" ${at(186, 156, 0, `font-size:${u1(12)};color:#6b4a2c`)}>Shot down</div><div class="t" ${at(186, 172, 0, `font-size:${u1(27)}`)}>${down} <span style="font-size:${u1(14)}">of ${of}</span></div>
    <div class="t" ${at(28, 214, 304, `font-size:${u1(12)};white-space:normal`)}>${clear ? (medal ? `<img class="wax" style="height:${u1(26)};width:auto;margin:0 ${u1(6)} 0 0" src="${STAMP.wax}" alt="">Medal earned: 7 of every 10 shot down.` : 'Shoot down 7 of every 10 to earn the medal.') : 'The XP you earned is yours to keep.'}</div>
    <div class="t" ${at(28, 252, 0, `font-size:${u1(15)}`)}>Your pilots</div>${rows}
    <button class="b3 ${nextOk ? '' : 'go'}" ${nextOk ? at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`) : at(8, 582, 344, `height:${u1(47)};font-size:${u1(17)}`)} data-act="hangar">${nextOk ? 'Hangar' : 'Back to the Hangar'}</button>${nextOk ? `<button class="b3 go" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act="next">Next mission</button>` : ''}</div>`);
}
""")
rep(".dlg.who .dft{display:none}\n","""@keyframes fillup{from{width:var(--a)}}.tb4 i b.fill{animation:fillup 1.1s .5s cubic-bezier(.2,.7,.2,1) backwards}
.stp{animation:slam2 .45s .3s both cubic-bezier(.2,1.5,.4,1)}
""",2) if G.s.count(".dlg.who .dft{display:none}\n")==2 else rep(".dlg.who .dft{display:none}\n","@keyframes fillup{from{width:var(--a)}}.tb4 i b.fill{animation:fillup 1.1s .5s cubic-bezier(.2,.7,.2,1) backwards}\n.stp{animation:slam2 .45s .3s both cubic-bezier(.2,1.5,.4,1)}\n.dlg.who .dft{display:none}\n")
# ---------- visitors and Flight School: forward key on the right
rep("""<button class="b3 red" style="left:calc(25*var(--u))" data-act="school">Fly Flight School</button><a class="b3" style="right:calc(25*var(--u))" href="${OPENSEA}" target="_blank" rel="noopener">Get a pilot</a></div>""","""<a class="b3" style="left:calc(25*var(--u))" href="${OPENSEA}" target="_blank" rel="noopener">Get a pilot</a><button class="b3 go" style="right:calc(25*var(--u))" data-act="school">Flight School</button></div>""")
rep("""<button class="btn" data-act="toBrief">Back to the Briefing Room</button><button class="btn alt" data-act="school">Fly again</button>""","""<button class="btn alt" data-act="school">Fly again</button><button class="btn" data-act="toBrief">Briefing Room</button>""")
rep("""<a class="btn red" href="${OPENSEA}" target="_blank" rel="noopener">Get a pilot helmet</a><button class="btn" data-act="school">Fly again</button><button class="btn alt" data-act="visitor">See the Hangar</button>""","""<button class="btn alt" data-act="visitor">Hangar</button><button class="btn alt" data-act="school">Fly again</button><a class="btn" href="${OPENSEA}" target="_blank" rel="noopener">Get a pilot</a>""")
rep("get rev","get rev",0)
G.save()
