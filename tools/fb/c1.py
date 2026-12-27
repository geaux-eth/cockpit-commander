# GEAUX's second round of notes (Dec 27): Mission 1 harder and more varied, shadows, parachutes, pause key, air raid, spinning power-ups, helmet instead of the bell
import base64
p='/home/claude/cockpit-commander/master.html'; s=open(p).read(); R='/home/claude/cockpit-commander/'
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
def line(start,new,inc=False):   # replace one whole line that starts with this
    global s; L=s.split('\n'); i=[k for k,l in enumerate(L) if l.startswith(start)]; assert len(i)==1,(len(i),start); L[i[0]]=new; s='\n'.join(L)
def span(a,b,new):   # replace from the line starting a up to (not including) the line starting b
    global s; L=s.split('\n'); i=[k for k,l in enumerate(L) if l.startswith(a)]; assert len(i)==1,(len(i),a); j=[k for k,l in enumerate(L) if l.startswith(b) and k>i[0]][0]; L[i[0]:j]=new.strip('\n').split('\n'); s='\n'.join(L)
b64=lambda f,m:f'data:{m};base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
import re
# ---------- art and sound ----------
for k in 'PSBHF':
    s,n=re.subn(r'("pu%s": ")[^"]+"'%k,lambda m:m.group(1)+b64(f'art/models/pu_{k}.webp','image/webp')+'"',s); assert n==1,(k,n)
r("UIK.n_btnC = '","UIK.n_pause = '"+b64('art/models/pausekey.webp','image/webp')+"';\nUIK.capM = '"+b64('art/office/trophies/cap_mushroom_room.webp','image/webp')+"';\nUIK.n_btnC = '")
r('const SFX_SRC = {','const SFX_SRC = {"siren": "'+b64('art/sfx_new/siren.mp3','audio/mpeg')+'", "raidFly": "'+b64('art/sfx_new/raidFly.mp3','audio/mpeg')+'", ')
# ---------- power-ups spin all the way round ----------
r("fr = Math.round((Math.sin(it.t * 2.6) + 1) / 2 * 11), z = it.k === 'F' ? 50 : 40","fr = Math.floor(it.t * 11) % 24, z = it.k === 'F' ? 50 : 42")
line("function bombCount(x, y)","""// the air raids he has earned: the same spinning bomb as the power-up, and a count
function bombCount(x, y) { const im = SPR.fx.puB, z = 34; if (sprOk(im)) { const n = im.naturalHeight; cx.globalAlpha = F.bombs && !F.raid ? 1 : .4; cx.drawImage(im, (Math.floor(T * 9) % 24) * n, 0, n, n, x - 4, y - z / 2, z, z); cx.globalAlpha = 1 } cx.lineJoin = 'round'; cx.font = '18px Panel,sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.strokeStyle = 'rgba(34,13,1,.85)'; cx.lineWidth = 4; cx.strokeText('×' + F.bombs, x + 27, y + 1); cx.fillStyle = '#fff8e1'; cx.fillText('×' + F.bombs, x + 27, y + 1) }""")
r("capIcon(0, 0, 17, F.st.c[0], 1.25); cx.restore(); edged('×' + F.hats, 37, hy + 1, 17)","capIcon(0, 0, 17, F.st.c[0], 1.25); cx.restore(); edged('×' + F.hats, 41, hy + 1, 17)")
# ---------- pause key ----------
r("const PAUSE = { x: W - 25, y: 25, r: 17 };","const PAUSE = { x: W - 26, y: 26, r: 18 };")
line("function drawPause()","function drawPause() { const { x, y, r } = PAUSE, im = UI.n_pause; if (sprOk(im)) cx.drawImage(im, x - r, y - r, r * 2, r * 2) }")
# ---------- shadows: far below, small and soft, so the height matches how far a shot-down craft falls ----------
r("function drawFleet(e, hit) {","""// everything that flies is high up: its shadow lies on the ground far below, small and off to one side (GEAUX, Dec 27)
const SHD = { k: .3, dx: 27, dy: 56 };
function shade(im, x, y, w, h, u) { if (!sprOk(im)) return; const v = 1 - (u || 0), k = SHD.k * (.75 + .25 * v); cx.globalAlpha = .72; cx.drawImage(im, x + SHD.dx * v - w * k / 2, y + SHD.dy * v - h * k / 2, w * k, h * k); cx.globalAlpha = 1 }
function shadeE(e, x, y, u) { const fl = FLEET[F.si], d = fl && fl[e.type]; if (!d) return; const im = SPR[fl.set][d.n]; if (sprOk(im)) shade(SPR[fl.set][d.n + '-shadow'], x, y, d.w, d.w * im.naturalHeight / im.naturalWidth, u) }
function shadeP(p, x, y) { const B = BODY[p.type], im = B && SPR[B.set].clean; if (!sprOk(im)) return; const k = B.len ? B.len / B.fh : B.span / B.fw; shade(SPR[B.set].shadow, x, y, im.naturalWidth * k, im.naturalHeight * k) }
function drawShadows() {
  for (const e of enemies) { if (e.g || e.dead) continue; const fl = bossSprite(e); if (fl) { const im = SPR[fl.set]['boss-clean'], h = fl.boss.h; shade(SPR[fl.set]['boss-shadow'], e.x, e.y, h * im.naturalWidth / im.naturalHeight, h) } else shadeE(e, e.x, e.y) }
  for (const w of wrecks) shadeE(w.e, w.x, w.y, Math.min(1, w.t / w.life));
  if (state !== 'dead') { shadeP(cur().p, F.x, F.y); if (F.form > 0) F.crew.forEach((q, i) => { if (i !== F.cur && !q.down) { const w = wingPos(i); shadeP(q.p, w.x, w.y) } }) }
  if (F.raid) for (const q of raidPlanes()) shadeP(RAIDER, q.x, q.y);
}
function drawFleet(e, hit) {""")
r("  if (sprOk(set['boss-shadow'])) cx.drawImage(set['boss-shadow'], e.x - w / 2 + 14, e.y - h / 2 + 26, w * .92, h * .92);\n","")
r("  if (sprOk(sh) && !e.noSh) cx.drawImage(sh, e.x - w / 2 + 8, e.y - h / 2 + 16, w * .9, h * .9);\n","")
r(", sh = set[d.n + '-shadow'];",";")
r("  if (sprOk(base.shadow)) cx.drawImage","  if (!(fx && fx.spin) && sprOk(base.shadow)) cx.drawImage")
r("    for (const e of enemies) if (e.g) drawEnemy(e);\n","    drawShadows(); for (const e of enemies) if (e.g) drawEnemy(e);\n")
# leaning follows how he is really moving; hurt big ones burn
r("const lean = e.type === 'fighter' && !hit ? Math.cos(e.t * 1.7 + e.ph) * 30 * Math.min(1, (e.sw ?? 80) / 60) : 0;","const lean = e.type === 'fighter' && !hit ? clamp((e.lx || 0) / 95, -1, 1) * 32 : 0;")
r("drawProp(pf, e.x - w / 2 + hx * k, e.y - h / 2 + hy * k, sz)\n  return true;","drawProp(pf, e.x - w / 2 + hx * k, e.y - h / 2 + hy * k, sz)\n  if (e.st === 2 && !e.noSh) { const H = d.hubs, fi = fxImg('fire', 1 + (Math.floor(T * 14) % 6)), z = e.type === 'bomber' ? 30 : 22; if (sprOk(fi)) cx.drawImage(fi, e.x - w / 2 + H[0][0] * k - z / 2, e.y - h / 2 + H[0][1] * k - z * .3, z, z) }\n  return true;")
r("gun: { n: 'gunship', w: 60,","gun: { n: 'gunship', w: 80,")
# ---------- parachutes float down and land ----------
r("  parts = parts.filter(q => q.t < q.life);\n","  for (const q of parts) if (q.c === 'chute' && q.t >= q.life) chuteDown(q);\n  for (const c of downed) { c.t += dt; c.y += SCR * dt } downed = downed.filter(c => c.t < c.life && c.y < H + 30);\n  parts = parts.filter(q => q.t < q.life);\n")
r("function drawChutes() { for (const q of parts) { if (q.c !== 'chute') continue; const u = q.t / q.life, z = (.13 + .87 * Math.pow(1 - u, 2.1)) * Math.min(1, .5 + q.t / .16); cx.save(); cx.translate(q.x, q.y); cx.scale(z, z); if (u > .93) cx.globalAlpha = (1 - u) / .07;",
"""// a parachute reaches the ground, makes a small splash or puff, and the canopy settles flat; on water it sinks, on land it lies there (GEAUX, Dec 27)
let downed = [];
function chuteDown(q) { const L = overLand(q.x, q.y); sp(L ? 'crashS' : 'splashS', .1, .12); fx.push({ ripple: 1, frames: L ? ['dust1', 'dust2', 'dust3'] : ['splash1', 'splash2', 'splash3'], x: q.x, y: q.y + 3, t: 0, life: .55, size: L ? 13 : 16, vy: SCR, under: 1 }); downed.push({ x: q.x, y: q.y, t: 0, life: L ? 6 : 1.9, L, ph: q.ph }) }
const CHZ = .3;
function drawDowned() { const im = SPR.fx.chuteA2; if (!sprOk(im)) return; for (const c of downed) { const o = Math.min(1, c.t / .45), e = 1 - (1 - o) * (1 - o), w = 32 * CHZ * im.naturalWidth / im.naturalHeight * (1 + .55 * e), h = 32 * CHZ * .56 * (1 - .42 * e); cx.globalAlpha = c.L ? Math.min(1, (c.life - c.t) / .8) : Math.pow(clamp((c.life - c.t) / 1.3, 0, 1), .8); cx.save(); cx.translate(c.x, c.y); cx.rotate((c.ph - .5) * 1.2 * e); cx.drawImage(im, 0, 0, im.naturalWidth, im.naturalHeight * .56, -w / 2, -h / 2, w, h); cx.restore() } cx.globalAlpha = 1 }
function drawChutes() { drawDowned(); for (const q of parts) { if (q.c !== 'chute') continue; const u = q.t / q.life, z = (CHZ + (1 - CHZ) * Math.pow(1 - u, 1.7)) * Math.min(1, .5 + q.t / .16); cx.save(); cx.translate(q.x, q.y); cx.scale(z, z);""")
r("life: ours ? 3 : 2.1, t: 0, r: 0, c: 'chute'","life: ours ? 3.2 : rnd(2.9, 3.5), t: 0, r: 0, c: 'chute'")
r("wrecks = []; texts = []; later = [];","wrecks = []; downed = []; texts = []; later = [];")
# ---------- the air raid ----------
span("function bomb() {","const aliveCount","""
// DOUBLE TAP = AIR RAID (GEAUX, Dec 27): the siren goes, five Eastway bombers sweep up the screen dropping bombs, and what they pass over goes down
const RAIDER = { type: 'bear', up: { armor: 0, engine: 0, guns: 0 }, paint: 0, lvl: 1 }, RV = 370, RAIDF = [[0, 0], [-66, 58], [66, 58], [-132, 116], [132, 116]];
const raidPlanes = () => { const y = H + 60 - Math.max(0, F.raid.t - .3) * RV; return RAIDF.map(([dx, dy]) => ({ x: W / 2 + dx, y: y + dy })) };
function bomb() {
  if (!F || F.bombs <= 0 || F.raid || state !== 'play') return;
  F.bombs--; F.inv = Math.max(F.inv, 1.9); F.raid = { t: 0, hit: new Set(), b: [], bt: 0, boom: 0 }; if (F.warm) F.warm.bombed = 1; if (!sp('siren', .6)) sfx.warn(); sp('raidFly', .75); haptic([60, 40, 120]);
}
function stepRaid(dt) {
  const q = F.raid; q.t += dt; const P = raidPlanes(), front = P[0].y - 70; q.bt -= dt; q.boom -= dt;
  if (P[4].y < -70) { if (!q.b.length) { F.raid = null; return } }
  else if (P[0].y < H + 20 && q.bt <= 0) { q.bt = .055; const w = P[(Math.random() * 5) | 0]; if (w.y > -30 && w.y < H) q.b.push({ x: w.x + rnd(-24, 24), y: w.y - 14, t: 0 }) }
  for (const b of q.b) { b.t += dt; b.y -= 90 * dt; if (b.t > .4) { b.gone = true; fx.push({ k: 'boomB', n: 7, x: b.x, y: b.y, t: 0, life: .5, size: rnd(44, 66), vy: SCR * .6 }); if (!overLand(b.x, b.y)) fx.push({ ripple: 1, frames: ['splash1', 'splash2', 'splash3'], x: b.x, y: b.y, t: 0, life: .6, size: 34, vy: SCR, under: 1 }); if (q.boom <= 0) { q.boom = .2; sfx.boom(); shake = Math.max(shake, .16) } } } q.b = q.b.filter(b => !b.gone);
  for (const b of ebullets) if (b.y > front) { b.gone = true; if (b.kind) popShot(b); else burst(b.x, b.y, 2, '#ffe08a', 60) } ebullets = ebullets.filter(b => !b.gone);
  for (const e of enemies) if (!e.dead && e.y > front && e.y > -20 && !q.hit.has(e)) { q.hit.add(e); const bs = e.type === 'boss' || e.type === 'robot' || e.type === 'mage'; if (bs) for (let i = 0; i < 5; i++) later.push({ t: i * .09, f: () => explode(e.x + rnd(-50, 50), e.y + rnd(-70, 70), true, 70) }); hurt(e, bs ? e.maxhp * .1 : e.type === 'bomber' ? e.maxhp * .5 : 999, null) }
}
function drawRaid() { const q = F.raid; for (const b of q.b) { const im = fxImg('bomb', Math.min(4, 1 + Math.floor(b.t / .4 * 4))); if (sprOk(im)) { const w = 16; cx.drawImage(im, b.x - w / 2, b.y - 9, w, w * im.naturalHeight / im.naturalWidth) } }
  const tr = SPR.fx.tracerB; for (const w of raidPlanes()) { if (w.y < -80 || w.y > H + 80) continue; if (sprOk(tr)) for (let i = 0; i < 3; i++) { const o = ((T * 560 + i * 62) % 186); for (const dx of [-5, 5]) cx.drawImage(tr, w.x + dx - 15, w.y - 52 - o, 30, 30) } drawCraft(RAIDER, w.x, w.y, T, { spin: true, hp: 1, max: 1 }) } }
""")
r("  for (const b of bullets) {\n    if (b.bomb) {","  if (F.raid) stepRaid(dt);\n  for (const b of bullets) {\n    if (b.bomb) {")
r("    if (state !== 'dead') {\n      if (F.form > 0)","    if (F.raid) drawRaid();\n    if (state !== 'dead') {\n      if (F.form > 0)")
r("pop(it.x, it.y, 'BOMB +1')","pop(it.x, it.y, 'AIR RAID +1')")
r("bomb: [FINGER ? 'Double-tap to drop a bomb.' : 'Press Space to drop a bomb.', 'It clears the sky.']","bomb: FINGER ? ['Double-tap to call in', 'an air raid.'] : ['Press Space to call in', 'an air raid.']")
# ---------- the enemies ----------
r("  fly: { hp: 2, r: 13, pts: 100, xp: 10 }, dive: { hp: 3, r: 13, pts: 150, xp: 12 }, fighter: { hp: 5, r: 15, pts: 250, xp: 18 }, gun: { hp: 16, r: 22, pts: 600, xp: 40 },","""  // small ones go down in a burst; a fighter is a short duel; a gunship and a bomber are real fights (GEAUX, Dec 27: "there really isn't a difference between the basic enemies and the bigger ones")
  fly: { hp: 3, r: 13, pts: 100, xp: 8 }, dive: { hp: 6, r: 13, pts: 150, xp: 12 }, fighter: { hp: 26, r: 16, pts: 400, xp: 36 }, gun: { hp: 105, r: 29, pts: 1000, xp: 80 },""")
r("bomber: { hp: 55, r: 34, pts: 2000, xp: 120 },\n  boss: { hp: 520,","bomber: { hp: 300, r: 36, pts: 2500, xp: 160 },\n  boss: { hp: 2600,")
span("const M1_SCRIPT = [","// Difficulty (v0.43)","""
const M1_SCRIPT = [   // rebuilt Dec 27 (GEAUX: too easy, kinda boring): fewer throwaway waves, each new kind gets its own moment, and the pressure rises and falls
  [1.5, 'vee'], [4.5, 'pincer'], [8, 'snake'], [10.5, 'stairs'], [14, 'wall'],   // gliders, coming from every side
  [18, 'divers'], [21, 'vee'], [23, 'divers'], [25.5, 'pincer'], [29, 'fighter'],   // divers, then the first fighter alone
  [35, 'snake'], [37, 'divers'], [40, 'hunters'], [46, 'wall'], [49, 'stairs'], [51.5, 'divers'],
  [55, 'gunwing'], [62, 'vee'], [66, 'pincer'],   // the first gunship, with divers beside it
  [70, 'hunters'], [74, 'divers'], [77, 'wall'], [80, 'formation'], [81, 'snake'], [83, 'stairs'], [85, 'gun'], [87, 'vee'],
  [94, 'convoy'], [101, 'divers'], [106, 'snake'],   // the first bomber, with fighters guarding it
  [111, 'pincer'], [113, 'wall'], [116, 'hunters'], [119, 'divers'], [122, 'guns2'], [128, 'stairs'],
  [134, 'convoy'], [139, 'divers'], [142, 'pincer'], [145, 'hunters'], [149, 'vee'], [150.5, 'vee'], [152, 'snake'],   // everything at once
  [159, 'boss']];
""")
r("  else if (w.k === 'fighters') {","""  else if (w.k === 'pincer') { for (const sd of [0, 1]) for (let i = 0; i < 4; i++) addE('fly', sd ? W + 20 + i * 36 : -20 - i * 36, (sd ? 84 : 158) + i * 4, { vx: (sd ? -140 : 140) * DIFF.move, vy: 16 }) }
  else if (w.k === 'stairs') { const s = Math.random() < .5 ? 1 : -1; for (let i = 0; i < 7; i++) addE('fly', W / 2 + s * (i - 3) * 48, -24 - i * 30, { vy: 128 * sp }) }
  else if (w.k === 'wall') { const gap = (Math.random() * 6) | 0; for (let i = 0; i < 8; i++) if (i !== gap && i !== gap + 1) addE('fly', 28 + i * 43.5, -26, { vy: 78 * sp, vol: 1.35, fire: 9 }) }   // a line with one gap in it: they all fire together
  else if (w.k === 'fighter') addE('fighter', rnd(90, W - 90), -40, {});
  else if (w.k === 'hunters') { for (const d of [-1, 1]) addE('fighter', W / 2 + d * rnd(70, 110), -40 - (d > 0 ? 40 : 0), { ox: d * 46, hy: d > 0 ? 190 : 125 }) }
  else if (w.k === 'gunwing') { addE('gun', W / 2, -50, {}); later.push({ t: 2.2, f: () => { addE('dive', 46, -30, {}); addE('dive', W - 46, -30, {}) } }) }
  else if (w.k === 'guns2') { addE('gun', 95, -50, { hy: 105, ox: -80 }); addE('gun', W - 95, -110, { hy: 150, ox: 80 }) }
  else if (w.k === 'convoy') { addE('bomber', W / 2, -80, {}); for (const d of [-1, 1]) later.push({ t: d > 0 ? 3.5 : 1.8, f: () => addE('fighter', W / 2 + d * 120, -40, { ox: d * 60, hy: 205 }) }) }
  else if (w.k === 'fighters') {""")
L=s.split('\n')
def el(start,new):
    global s; L=s.split('\n'); i=[k for k,l in enumerate(L) if l.startswith(start)]; assert len(i)==1,(len(i),start); L[i[0]]=new; s='\n'.join(L)
r("    if (e.type === 'fly') { e.y += e.vy * dt;","    if (e.vol && e.t > e.vol && e.y > 0) { e.vol = 0; shoot(e, Math.PI / 2, 165 * DIFF.shot) }\n    if (e.type === 'fly') { e.y += e.vy * dt;")
el("    else if (e.type === 'fighter')","""    else if (e.type === 'fighter') {   // comes in, lines up on you and fires bursts, then dives past
      e.hy = e.hy || rnd(120, 190); const px = e.x; e.fire -= dt;
      if (e.t < 7.5 + (e.ph % 1)) { const tx = clamp(F.x + (e.ox || 0) * Math.cos(e.t * .9) + Math.sin(e.t * 1.7) * 26, 34, W - 34); e.y += (e.hy + Math.sin(e.t * 1.3) * 16 - e.y) * Math.min(1, dt * 1.6); e.x += clamp((tx - e.x) * 1.9, -122, 122) * dt;
        if (e.fire <= 0 && e.y > 50) { e.br = (e.br ?? 4) - 1; if (e.br > 0) e.fire = .1; else { e.br = 4; e.fire = 1.25 / (1 + F.si * .1 + F.loop * .3) } if (e.br < 4) for (const dx of [-7, 7]) shoot({ type: 'fighter', x: e.x + dx, y: e.y + 12 }, Math.PI / 2 + clamp((F.x - e.x) / 420, -.28, .28), 235 * DIFF.shot) } }
      else { e.vy = Math.min(330, (e.vy > 0 ? e.vy : 60) + 420 * dt); e.y += e.vy * dt }
      e.lx = (e.lx || 0) + ((e.x - px) / Math.max(dt, .001) - (e.lx || 0)) * Math.min(1, dt * 7) }""")
el("    else if (e.type === 'gun')","""    else if (e.type === 'gun') {   // armoured: hangs in front of you, two aimed fans, then a wide spread of heavy shells
      e.hy = e.hy || rnd(105, 140); if (e.t < 15) { e.y += (e.hy + Math.sin(e.t * 1.1) * 8 - e.y) * Math.min(1, dt * 1.3); e.x = clamp(e.x + clamp(F.x + (e.ox || 0) - e.x, -44, 44) * dt, 44, W - 44) } else e.y += 80 * dt; e.fire -= dt;
      if (e.fire <= 0 && e.y > 40) { e.n = (e.n || 0) + 1; if (e.n % 3) { e.fire = .85 / (1 + F.si * .1); fan(e, 3 + (F.si > 2 ? 2 : 0), .55, 175 * DIFF.shot) } else { e.fire = 1.7 / (1 + F.si * .1); if (AMMO[F.si]) forceKind = 'heavy'; fan(e, 7, 1.7, 118 * DIFF.shot, Math.PI / 2); forceKind = null } } }""")
el("    else if (e.type === 'bomber')","""    else if (e.type === 'bomber') {   // the big one: holds the top of the sky, rings of flak, drifting mines and a heavy pair from the wings
      if (e.t < 24) e.y += (112 - e.y) * Math.min(1, dt * .75); else e.y += 46 * dt; e.x = e.x0 + (e.t < 3 ? 0 : Math.sin((e.t - 3) * .55) * Math.min(64, W / 2 - 70)); e.fire -= dt; e.mn = (e.mn ?? 4.5) - dt; e.hv = (e.hv ?? 3) - dt;
      if (e.fire <= 0 && e.y > 30) { e.fire = 1.7 / (1 + F.si * .1); ring(e, 12 + F.si, 112 * DIFF.shot, e.t, '#ff9f1c') }
      if (AMMO[F.si] && e.mn <= 0 && e.y > 40) { e.mn = 4.2; ebullets.push({ x: e.x, y: e.y + 34, vx: 0, vy: 60, r: AMMO[F.si].mine.r, c: '#ff9f1c', kind: 'mine', ph: Math.random() * 6, t: 0 }) }
      if (e.hv <= 0 && e.y > 60) { e.hv = 2.4; if (AMMO[F.si]) forceKind = 'heavy'; for (const dx of [-38, 38]) { const o = { type: 'bomber', x: e.x + dx, y: e.y + 16 }; shoot(o, ang(o.x, o.y, F.x, F.y), 190 * DIFF.shot) } forceKind = null } }""")
r("    if (!e.dead && !e.g && Math.hypot(e.x - F.x, e.y - F.y) < e.r * .7 + 6) { playerHit(true); if (e.r < 30) hurt(e, 999, null) }",
"""    if (e.st && !e.dead && !e.g) { e.smk = (e.smk || 0) - dt; if (e.smk <= 0) { e.smk = e.st === 2 ? .07 : .13; fx.push({ k: e.st === 2 ? 'smokeD' : 'smokeL', n: 6, x: e.x + rnd(-.5, .5) * e.r, y: e.y - e.r * .3, vx: rnd(-8, 8), vy: -SCR * .5, t: 0, life: .7, size: e.type === 'bomber' ? 34 : 26, under: 1 }) } }
    if (!e.dead && !e.g && Math.hypot(e.x - F.x, e.y - F.y) < e.r * .7 + 6) { const fresh = F.inv <= 0; playerHit(true); if (e.r < 20) hurt(e, 999, null); else if (fresh) hurt(e, 20, null) }""")
# a big one shows its damage in stages and goes down in a chain of explosions
r("  if (e.hp <= 0) kill(e);\n}","  if ((e.type === 'gun' || e.type === 'bomber') && e.hp > 0) { const q = e.hp / e.maxhp, st = q < .33 ? 2 : q < .66 ? 1 : 0; if (st > (e.st || 0)) { e.st = st; explode(e.x + rnd(-.6, .6) * e.r, e.y + rnd(-.3, .3) * e.r, st === 2, 46) } }\n  if (e.type === 'boss' && e.hp > 0) { const q = ph0(e); if (q > (e.st || 0)) { e.st = q; shake = Math.max(shake, .5); for (let i = 0; i < 4; i++) later.push({ t: i * .12, f: () => explode(e.x + rnd(-50, 50), e.y + rnd(-60, 60), true, 80) }); addItem(q === 1 ? 'H' : 'P', e.x, e.y + 60); if (AMMO[F.si]) later.push({ t: 2, f: () => boss && !boss.dead && spawnWave({ k: q === 1 ? 'divers' : 'hunters' }) }) } }\n  if (e.hp <= 0) kill(e);\n}")
r("  const big = e.r > 20; explode(e.x, e.y, big); if (big) pop","  const big = e.r > 20; explode(e.x, e.y, big, e.type === 'bomber' ? 110 : e.type === 'gun' ? 78 : 0); if (e.type === 'bomber' || e.type === 'gun') { shake = Math.max(shake, .25); for (let i = 1; i < (e.type === 'bomber' ? 5 : 3); i++) later.push({ t: i * .11, f: () => explode(e.x + rnd(-1, 1) * e.r, e.y + i * 7 + rnd(-.5, .5) * e.r, i % 2 === 1, 52) }) } if (big) pop")
r("life: big ? 1.25 : .85, spin:","life: e.type === 'bomber' ? 1.9 : big ? 1.45 : .85, spin:")
r("if ((e.type === 'fly' || e.type === 'dive' || e.type === 'fighter') && Math.random() < .04) addItem(pickItem(), e.x, e.y);","if ((e.type === 'fly' || e.type === 'dive') && Math.random() < .02) addItem(pickItem(), e.x, e.y); if (e.type === 'fighter' && Math.random() < .3) addItem(pickItem(), e.x, e.y);")
# ---------- guns: extra streams are lighter; the helicopter's guns swing onto a target instead of snapping to it ----------
r("sm = [1, 1.35, 2.15][g];","sm = [.55, .75, 1.2][g];")
span("    const tg = nearest(x, y, 330)","    if (g === 2) { add(-5, a0","""
    // the turret only covers the sky ahead, only so far, and takes a moment to swing onto the next Gnome (GEAUX, Dec 27: "almost unfair it's so easy")
    const own = F.crew.find(q => q.p === p) || p, tg = nearest(x, y, 255), want = tg ? clamp(ang(x, y, tg.x, tg.y) + Math.PI / 2, -1.15, 1.15) : 0, step = 2.1 * rateOf(p); own.aim = (own.aim || 0) + clamp(want - (own.aim || 0), -step, step); const a0 = own.aim;
""")
r("if (g === 2) { add(-5, a0 - .05, 3, 580, 5, 1); add(5, a0 + .05, 3, 580, 5, 1) }","if (g === 2) { add(-5, a0 - .05, 2.1, 580, 5, 1); add(5, a0 + .05, 2.1, 580, 5, 1) }")
r("const n = g ? 3 : 2, d = g ? 1.28 : 1.2;","const n = g ? 3 : 2, d = g ? .9 : .85;")
r("rac: [29, 43, 54] };","rac: [21, 31, 38] };")
# ---------- upgrades come slower ----------
r("const need = l => 80 + 40 * l;","const need = l => 700 + 150 * l;   // about two upgrade points a mission (GEAUX, Dec 27: eight after Mission 1 bought everything at once)")
# ---------- the Ops Room no longer opens behind the Hangar's buttons ----------
r("sel = clamp(sel, -1, roster().length - 1); if (officeDir >= 0) officeT = 0;","sel = clamp(sel, -1, roster().length - 1); if (officeDir >= 0) { officeT = 0; officeDir = 0 }")
open(p,'w').write(s); print('ok')
