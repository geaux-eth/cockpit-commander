# GEAUX, Dec 28 (7:46 am), part 1: wide medal cabinet, bomb and rotor medals, Gloomwater wings C, board cards that can't overflow
import re,base64,json,cv2
R='/home/claude/cockpit-commander/'; p=R+'master.html'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
b64=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def art(k,f,after=None):
    global s; m=re.search(r"UIK\."+k+r" = 'data:[^']+'",s); v=f"UIK.{k} = '{b64(f)}'"
    if m: s=s[:m.start()]+v+s[m.end():]
    else: m=re.search(r"UIK\."+after+r" = 'data:[^']+';?\n",s); s=s[:m.end()]+v+';\n'+s[m.end():]
D=R+'art/duel/'
cv2.imwrite('/home/claude/r4/wall2.webp',cv2.imread('/home/claude/r4/wall2.png'),[cv2.IMWRITE_WEBP_QUALITY,92]); art('wallMap','/home/claude/r4/wall2.webp')
for k in('cabRoom','cabClose','wings5'): art('d_'+k,D+k+'.webp')
for i in range(6): art(f'd_bomb{i}',D+f'bomb{i}.webp','d_wings5'); art(f'd_rotor{i}',D+f'rotor{i}.webp','d_wings5')

# --- a picture always goes in a box, and everything on a card is checked against the card (tests/sizes.js reads these)
r("function drawMapMarks() {","""// every card, plate and case on the canvas is drawn through onCard, and every picture on one through fitIn, so nothing can be bigger than what it sits on. The tests listen in (window.__card) and report anything that sticks out
const onCard = (name, x, y, w, h, fn) => { const q = window.__card; if (q) q(name, x, y, w, h, cx); fn(); if (q) q(null) };
function fitIn(im, x, y, w, h, up) { if (!im || !sprOk(im)) return; const iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height, k = Math.min(w / iw, h / ih); cx.drawImage(im, x + (w - iw * k) / 2, y + (up ? 0 : (h - ih * k) / 2), iw * k, ih * k) }
// words in a box: one line, or two if that lets them be bigger. Never wider or taller than the box
function wordsIn(t, x, y, w, h, z, ff, c) { const a = t.split(' '), wide = (L, q) => { cx.font = q + 'px ' + ff; return Math.max(...L.map(l => cx.measureText(l).width)) }, size = L => { let q = Math.min(z, h / L.length / 1.16); while (wide(L, q) > w && q > 7) q -= .5; return q }; let best = [t], bz = size(best); for (let i = 1; i < a.length; i++) { const L = [a.slice(0, i).join(' '), a.slice(i).join(' ')], q = size(L); if (q > bz + .9) { best = L; bz = q } } cx.font = bz + 'px ' + ff; cx.fillStyle = c; cx.textAlign = 'center'; cx.textBaseline = 'middle'; best.forEach((l, i) => cx.fillText(l, x + w / 2, y + h / 2 + (i - (best.length - 1) / 2) * bz * 1.16 + bz * .04)) }
function drawMapMarks() {""")

# --- the board: two columns of cards
a=s.index("  const note = (x, y, w, h, a, pin, L) =>"); b=s.index("const JOB_NOTE = {"); c=s.index("TILT = { rescue: -.025, convoy: .02, duel: -.012 };")+len("TILT = { rescue: -.025, convoy: .02, duel: -.012 };")
s=s[:a]+"""  const card = (q, a, pin, name, fn) => { const [x, y, w, h] = q; cx.save(); cx.translate(x + w / 2, y); cx.rotate(a); cx.fillStyle = 'rgba(43,26,16,.28)'; cx.fillRect(-w / 2 + 6, 8, w, h); cx.fillStyle = '#f7ebcb'; cx.strokeStyle = '#2b1a10'; cx.lineWidth = 3; cx.fillRect(-w / 2, 0, w, h); cx.strokeRect(-w / 2, 0, w, h); cx.translate(-w / 2, 0); onCard(name, 0, 0, w, h, () => fn(w, h)); cx.fillStyle = pin; cx.strokeStyle = '#2b1a10'; cx.lineWidth = 3; cx.beginPath(); cx.arc(w / 2, 8, 10, 0, 7); cx.fill(); cx.stroke(); cx.restore() };
  const head = (t, w) => wordsIn(t, 14, 22, w - 28, 30, 26, TYPED, '#a32a1e'), won = STAGES.map((s, i) => i).filter(i => S.cleared[i]), J = jobsOn(), PIN = { rescue: '#c2382a', convoy: '#5f7fa5', duel: '#6f8f4a', raid: '#d9a441', theft: '#8a6aa8' };
  for (const k of J) { const q = JOB_NOTE[k], [x, y, w, h] = q; if (pickJob === k) { cx.save(); cx.translate(x + w / 2, y); cx.rotate(TILT[k]); cx.fillStyle = '#f2b83c'; cx.strokeStyle = '#2b1a10'; cx.lineWidth = 3; cx.fillRect(-w / 2 - 9, -9, w + 18, h + 18); cx.strokeRect(-w / 2 - 9, -9, w + 18, h + 18); cx.restore() }
    card(q, TILT[k], PIN[k], 'board ' + k, (w, h) => { head(JOB_C[k], w);
      if (k === 'rescue') { const L = stranded().slice(0, 2); wordsIn('Down at sea:', 14, 54, w - 28, 20, 17, BODYF, '#2b1a10'); L.forEach((p, i) => wordsIn(p.name, 14, 75 + i * 22, w - 28, 21, 19, BODYF, '#2b1a10')) }
      else if (k === 'convoy') { wordsIn('On the long bridge', 14, 56, w - 28, 26, 20, BODYF, '#2b1a10'); wordsIn((S.jobs || {}).convoy ? 'Stopped ' + S.jobs.convoy : 'Bomber job', 14, 84, w - 28, 24, 18, BODYF, '#2b1a10') }
      else { const a = nextOf(k); fitIn(UI[{ duel: 'd_ace', raid: 'd_bomber', theft: 'd_heli' }[k] + a], 12, 54, 104, h - 64); wordsIn(PLACE(a), 124, 54, w - 138, h - 64, 22, BODYF, '#2b1a10') } }) }
  if (!J.includes('rescue')) card(JOB_NOTE.rescue, -.025, '#c2382a', 'board next', (w, h) => { head('Next up', w); wordsIn(PLACE(S.stage), 14, 56, w - 28, h - 66, 30, BODYF, '#2b1a10') });
  if (!J.includes('convoy')) card(JOB_NOTE.convoy, .02, '#5f7fa5', 'board total', (w, h) => { head('Squadron total', w); wordsIn(Math.round(S.points).toLocaleString(), 14, 52, w - 28, 36, 30, BODYF, '#2b1a10'); wordsIn('Best ' + Math.round(S.best || 0).toLocaleString(), 14, 90, w - 28, 22, 19, BODYF, '#2b1a10') });
  if (won.length) card([590, 472, 262, 124], .014, '#6f8f4a', 'board won', (w, h) => { head('Places won', w); const L = won.slice(-3); L.forEach((i, k) => { const y = 54 + k * 21; cx.textBaseline = 'middle'; cx.fillStyle = '#2b1a10'; let z = 17; const sc = (S.bests || {})[i], t = sc ? sc.toLocaleString() : ''; cx.font = z + 'px ' + BODYF; const tw = t ? cx.measureText(t).width + 12 : 0; while (cx.measureText(PLACE(i)).width > w - 32 - tw) { z -= .5; cx.font = z + 'px ' + BODYF } cx.textAlign = 'left'; cx.fillText(PLACE(i), 16, y + 10); if (t) { cx.font = '17px ' + BODYF; cx.fillStyle = '#5c7a34'; cx.textAlign = 'right'; cx.fillText(t, w - 16, y + 10) } }) });
}
const JOB_NOTE = { rescue: [300, 200, 262, 124], convoy: [300, 336, 262, 124], duel: [300, 472, 262, 124], raid: [590, 200, 262, 124], theft: [590, 336, 262, 124] }, JOB_C = { rescue: 'Pilot Rescue', convoy: 'Enemy Convoy', duel: 'Dogfight', raid: 'Raid', theft: 'Theft' }, TILT = { rescue: -.025, convoy: .02, duel: -.012, raid: .018, theft: -.02 };"""+s[c:]
r("function nextAce() {","const nextOf = k => k === 'duel' ? nextAce() : -1;\nfunction nextAce() {")

# --- the cabinet: four doors, two shelves, a glass box for every place
r("gold: [1, 196, 288, 41, 43], cab: [1, 173, 327, 87, 110.5]","gold: [1, 227, 288, 56, 47], cab: [1, 172, 334, 166, 109.4]")
r("cab: { s: .3145, x: 572.5 } }","cab: { s: .185, x: 950 }, box: { s: .8 } }, CAB_Y = 206, CAB_K = 1900 * .185 / 166")
r("cab: UI.d_cabClose }[k]","cab: UI.d_cabClose, box: UI.d_cabClose }[k]")
a=s.index("cx.drawImage(UI.d_cabRoom, x, y, w, h); cx.translate(x, y);"); b=s.index("goldAt(ZR.gold[1] + ZR.gold[3] / 2, 332, 42) }",a)
s=s[:a]+"cx.drawImage(UI.d_cabRoom, x, y, w, h); cx.translate(x, y); cx.scale(w / 760, w / 760); drawMedals(CABB.room); cx.restore(); goldAt(255, 339, 48) }"+s[b+len("goldAt(ZR.gold[1] + ZR.gold[3] / 2, 332, 42) }"):]
a=s.index("function drawMedals(cw, Y) {"); b=s.index("// a retired pilot's black-and-white photo")
s=s[:a]+"""// the eight glass boxes, measured off the two pictures of the cabinet: the middle of each door, the top and height of each shelf, and how big a box is drawn (in close-up pixels a box is 360 wide and 448 high)
const CABB = { close: { X: [280, 727, 1174, 1621], R: [[144, 448], [640, 450]], k: 1 }, room: { X: [114.5, 291.5, 468.5, 645.5], R: [[63, 177], [260, 157]], k: .397 } };
const boxRect = i => { const [, x, y, w] = ZR.cab, q = w / 760, [t, h] = CABB.room.R[i >> 2]; return [x + (CABB.room.X[i % 4] - 86) * q, y + (t - 10) * q, 172 * q, (h + 20) * q] };
function drawMedals(G) { STAGES.forEach((_, i) => { const [y, h] = G.R[i >> 2]; cx.save(); cx.translate(G.X[i % 4], y); cx.scale(G.k, h / 448); medalBox(i); cx.restore() }) }
// one box: the star on its ribbon, the Bear's bomb and the Raccoon's rotor either side of it, the wings below, and the name of the place. What isn't won yet is only its shape on the felt
function medalBox(i) { onCard('cabinet ' + PLACE(i), -180, 0, 360, 448, () => { const put = (k, on, x, y, w, h) => { const src = UI[k]; if (!sprOk(src)) return; const sh = shapeOf(k); if (on) { cx.globalAlpha = .8; fitIn(sh, x + 6, y + 7, w, h); cx.globalAlpha = 1 } fitIn(on ? src : sh, x, y, w, h) }, T6 = i < 6;
    put('d_medal' + i, (S.acc || {})[i], T6 ? -58 : i === 6 ? -150 : -58, 8, 116, 236);
    if (T6) { put('d_bomb' + i, (S.raids || {})[i], -164, 42, 92, 168); put('d_rotor' + i, (S.thefts || {})[i], 66, 62, 104, 104); put('d_wings' + i, (S.aces || {})[i], -108, 254, 216, 62) } else if (i === 6) put('d_blaze', pinWon(), -22, 66, 172, 134);   // the Blazing Wings pin sits with Prodesta, which has no ace
    cx.fillStyle = '#efdcb4'; cx.strokeStyle = '#2b1a10'; cx.lineWidth = 4; cx.beginPath(); cx.roundRect(-150, 340, 300, 86, 5); cx.fill(); cx.stroke(); onCard('label ' + PLACE(i), -150, 340, 300, 86, () => wordsIn(PLACE(i), -138, 346, 276, 74, 38, TYPED, '#2b1a10'));
    cx.save(); cx.beginPath(); cx.rect(-180, 0, 360, 448); cx.clip(); cx.fillStyle = 'rgba(255,250,232,.09)'; for (const [x, w] of [[-60, 78], [40, 28]]) { cx.beginPath(); cx.moveTo(x + 90, 0); cx.lineTo(x + 90 + w, 0); cx.lineTo(x - 90 + w, 448); cx.lineTo(x - 90, 448); cx.closePath(); cx.fill() } cx.restore() }) }
"""+s[b:]
r("const c = UI.d_cabClose, k = .42; if (sprOk(c)) { cx.fillStyle = 'rgba(38,22,12,.28)'; cx.fillRect(W / 2 - 572 * k, 372, 1145 * k + 14, 100); cx.drawImage(c, W / 2 - 572 * k, 364, 1145 * k, 1500 * k) }","const c = UI.d_cabClose, k = .42; if (sprOk(c)) cx.drawImage(c, W / 2 - 950 * k, 364, 1900 * k, 1278 * k)")
r("wi = zoomK === 'frame' ? 2 : ZR[zoomK][0], [rx, ry, rw] = zoomK === 'frame' ? FRAME_CROP[zFrame] : ZR[zoomK].slice(1);","wi = zoomK === 'frame' ? 2 : zoomK === 'box' ? 1 : ZR[zoomK][0], [rx, ry, rw] = zoomK === 'frame' ? FRAME_CROP[zFrame] : zoomK === 'box' ? boxRect(zFrame) : ZR[zoomK].slice(1);")
r("if (cl && a > 0 && zoomK === 'gold') drawGold(cl, a); else if","if (cl && a > 0 && zoomK === 'gold') drawGold(cl, a); else if (cl && a > 0 && zoomK === 'cab') drawCab(cl, a); else if")
r("X = zoomK === 'map' ? mapX : C.x, yb = 459;","X = zoomK === 'map' ? mapX : zoomK === 'box' ? CABB.close.X[zFrame % 4] : C.x, yb = 459;")
r("const top = C.fit ? yb - ch * s1 : 229 - ch * s1 / 2;","const top = C.fit ? yb - ch * s1 : zoomK === 'box' ? 229 - (CABB.close.R[zFrame >> 2][0] + 224) * s1 : 229 - ch * s1 / 2;")
r("if (zoomK === 'cab') { const w = UI.wallMap; if (sprOk(w)) cx.drawImage(w, 445, 800, 180, 230, -80, -80, cw + 160, ch + 160) } cx.drawImage(cl, 0, 0, cw, ch); if (zoomK === 'cab') drawMedals(cw, p => p);","cx.drawImage(cl, 0, 0, cw, ch); if (zoomK === 'box') drawMedals(CABB.close);")
r("function drawMedals(G) {","""// the cabinet up close: the whole of it, with the trophy on top, in front of the same wall
function drawCab(cl, a) { const u = .8 + .2 * easeIO(a), k = CAB_K, x0 = W / 2 - 83 * k, w = UI.wallMap; cx.save(); cx.globalAlpha = a; cx.fillStyle = '#231812'; cx.fillRect(0, 0, W, H); cx.beginPath(); cx.rect(0, 0, W, 459); cx.clip(); cx.translate(W / 2, 229); cx.scale(u, u); cx.translate(-W / 2, -229); cx.save(); cx.translate(x0 - 172 * k, CAB_Y - 334 * k); cx.scale(k, k); if (sprOk(w)) cx.drawImage(w, 0, 0, W, W * w.naturalHeight / w.naturalWidth); cx.fillStyle = 'rgba(38,22,12,.34)'; cx.beginPath(); cx.ellipse(258, 442, 86, 5, 0, 0, 7); cx.fill(); cx.restore(); cx.save(); cx.translate(x0, CAB_Y); cx.scale(.185, .185); cx.drawImage(cl, 0, 0); drawMedals(CABB.close); cx.restore(); goldAt(W / 2, CAB_Y + 5, 124); cx.restore() }
function drawMedals(G) {""")
r("  if (zoomK) { zoomDir = -1; pickJob = ''; officeUI(true); return }\n","""  if (zoomK === 'cab' && zoomT === 1) { const bx = (px - W / 2) / .185 + 950, by = (py - CAB_Y) / .185; if (by < 0 && by > -680 && Math.abs(px - W / 2) < 62) { zoomTo('gold', ID_R, ZR.gold.slice(1)); officeUI(true); return } const r = CABB.close.R.findIndex(([y, h]) => by > y - 24 && by < y + h + 24), c = CABB.close.X.findIndex(x => Math.abs(bx - x) < 223); if (r >= 0 && c >= 0) { const i = r * 4 + c; zoomTo('box', ZR.cab.slice(1), boxRect(i), i); officeUI(true); return } }
  if (zoomK) { zoomDir = -1; pickJob = ''; officeUI(true); return }
""")
r("if (zoomK === 'frame') { zoomK = 'fame'; zFrom = ID_R; zTo = ZR.fame.slice(1); zoomT = 1; zFrame = -1 }","if (zoomK === 'frame' || zoomK === 'box') { zoomK = zoomK === 'box' ? 'cab' : 'fame'; zFrom = ID_R; zTo = ZR[zoomK].slice(1); zoomT = 1; zFrame = -1 }")
r("page('Medal cabinet', 'Shoot down 90% in a mission to earn its Medal of Accuracy. Earn all eight to win the Golden Gunner. Win every dogfight to win the Blazing Wings.', 0, go), keep);","page('Medal cabinet', 'Tap a place to see what you can win there. Earn all eight stars to win the Golden Gunner. Win every dogfight to win the Blazing Wings.', 0, go), keep);\n  else if (zoomK === 'box') showUI(page(PLACE(zFrame), boxText(zFrame), 0, go), keep);")
r("function turnWall(d) {","""// what each thing in a glass box is for
const boxText = i => { const on = k => (S[k] || {})[i]; return [on('acc') ? 'Star: you shot down 90%.' : 'Star: shoot down 90% in the mission.', ...(i < 6 ? [on('aces') ? 'Wings: you beat the ace.' : 'Wings: beat the ace in a dogfight.', on('raids') ? 'Bomb: you captured the bomber.' : 'Bomb: capture the bomber in a raid.', on('thefts') ? 'Rotor: you stole the helicopter.' : 'Rotor: steal the helicopter.'] : i === 6 ? [pinWon() ? 'Blazing Wings: you won every dogfight.' : 'Blazing Wings: win every dogfight.'] : [])].join(' ') };
function turnWall(d) {""")
open(p,'w').write(s)
