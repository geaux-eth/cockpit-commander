# GEAUX's first full round of notes on the test copy (Dec 26), part 1: the title sea and everything in flight
import base64
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# ---- the title sea: rows are copied from ready-made sizes, never pattern-filled (iPhones placed each size of pattern a little differently, so a line showed where two sizes met)
i=s.index("function titlePatterns() {"); j=s.index("function drawTitle(noLogo) {"); s=s[:i]+"""function titlePatterns() {
  if (TPAT || !sprOk(TI.sea)) return TPAT;
  TPAT = []; let src = TI.sea, sz = 1024;
  for (let L = 0; L <= 10; L++) { const c = document.createElement('canvas'); c.width = c.height = sz; c.getContext('2d').drawImage(src, 0, 0, sz, sz); src = c;
    const w = document.createElement('canvas'), n = Math.ceil((sz + 760) / sz); w.width = n * sz; w.height = sz + 4; const g = w.getContext('2d'); for (let k = 0; k < n; k++) { g.drawImage(c, k * sz, 0); g.drawImage(c, k * sz, sz) } if (sz < 4) for (let y = sz; y < sz + 4; y += sz) for (let k = 0; k < n; k++) g.drawImage(c, k * sz, y);
    TPAT.push({ c: w, sz }); sz = Math.max(1, sz / 2) }
  return TPAT;
}
"""+s[j:]
i=s.index("    for (let yy = YH + 1; yy < H; yy += (yy < YH + 70 ? step : 1)) {"); j=s.index("  } else { cx.fillStyle = '#1aa3ad'; cx.fillRect(0, YH, W, H - YH) }",i)
s=s[:i]+"""    const st2 = .5, sea = (L, tpp, z, yy, al) => { const { c, sz } = P[L], q = tpp * sz / 1024, m = v => ((v % sz) + sz) % sz; cx.globalAlpha = al;
      cx.drawImage(c, m((1024 * .37 - W / 2 * tpp) * sz / 1024), m((z * FF * TT.KTEX + (((T - TT.t0) / TT.LOOP * TT.SEA) % 1) * 1024) * sz / 1024), W * q, Math.min(3, Math.max(1, st2 * q)), 0, yy, W, st2 + (al < 1 ? 0 : .5)) };
    for (let yy = YH + 1; yy < H; yy += st2) { const z = HSEA * U / (yy - YH), tpp = z * TT.KTEX / U, lf = Math.log2(Math.max(1, tpp)), L = Math.min(10, Math.floor(lf)), f = clamp((lf - L - .45) / .55, 0, 1);
      sea(L, tpp, z, yy, 1); if (f > .02 && L < 10) sea(L + 1, tpp, z, yy, f) }
    cx.globalAlpha = 1;
"""+s[j:]
# ---- what is under us: land or water (read off the painted sea picture)
r("function explode(x, y, big, size) {","""const LAND = Uint8Array.from(atob('"""+open('/home/claude/fb/land.txt').read()+"""'), c => c.charCodeAt(0));
function overLand(x, y) { const b = BG[bgi]; if (!b.paint) return !b.sea; const S = 560, u = Math.floor((x - (W - S) / 2) / S * 64), v = Math.floor((((y - paintY) / S % 1) + 1) % 1 * 64); return u >= 0 && u < 64 && (LAND[v * 8 + (u >> 3)] >> (7 - (u & 7)) & 1) === 1 }
// a shot-down craft tumbles away from us: it spins, trails smoke and gets smaller fast, then splashes on water or throws up dust on land, at the size it has shrunk to
let wrecks = [];
function wreck(e) { if (wrecks.length > 9) wrecks.shift(); const big = e.r > 20; wrecks.push({ e: Object.assign({}, e, { x: 0, y: 0, hitT: 0, noSh: 1, vis: 1 }), x: e.x, y: e.y, vx: clamp((e.vx || 0) * .4, -60, 60), vy: clamp(e.vy || 60, 30, 130), t: 0, life: big ? 1.25 : .85, spin: rnd(1.2, 2.6) * (Math.random() < .5 ? -1 : 1) * (big ? .4 : 1), sm: 0, big }) }
const fallK = u => .2 + .8 * Math.pow(1 - u, 1.5);
function land(x, y, sz, big) { const L = overLand(x, y); sp(L ? (big ? 'crashB' : 'crashS') : big ? 'splashB' : 'splashS', big ? .4 : .22, .12); fx.push({ ripple: 1, frames: L ? ['dust1', 'dust2', 'dust3'] : ['splash1', 'splash2', 'splash3'], x, y, t: 0, life: .6, size: sz, vy: SCR, under: 1 }) }
function stepWrecks(dt) {
  for (const w of wrecks) { w.t += dt; const u = Math.min(1, w.t / w.life), k = fallK(u); w.vy += (SCR - w.vy) * Math.min(1, dt * 3); w.x += w.vx * dt; w.y += w.vy * dt; w.sm -= dt;
    if (w.sm <= 0) { w.sm = .07; fx.push({ k: 'smokeD', n: 6, x: w.x, y: w.y, vx: rnd(-6, 6), vy: SCR * .7, t: 0, life: .4, size: (w.big ? 30 : 17) * k, under: 1 }) }
    if (u >= 1) { w.gone = true; land(w.x, w.y, w.big ? 34 : 18, w.big) } }
  wrecks = wrecks.filter(w => !w.gone && w.y < H + 60);
}
function drawWrecks() { for (const w of wrecks) { const k = fallK(w.t / w.life); cx.save(); cx.translate(w.x, w.y); cx.rotate(w.spin * w.t); cx.scale(k, k); drawEnemy(w.e); cx.restore() } }
function explode(x, y, big, size) {""")
r("x, y, t: 0, life: big ? .8 : .55, size: size || (big ? 96 : 50), vy: SCR * .6 });","x, y, t: 0, life: big ? .6 : .34, size: size || (big ? 60 : 30), vy: SCR * .6 });")
r("burst(x, y, big ? 9 : 5, '#ffb13b', big ? 190 : 120);","burst(x, y, big ? 5 : 2, '#ffb13b', big ? 150 : 90);")
r("if (sprOk(sh)) cx.drawImage(sh, e.x - w / 2 + 8,","if (sprOk(sh) && !e.noSh) cx.drawImage(sh, e.x - w / 2 + 8,")
i=s.index("  if (!isBoss && F.st.ter !== 'robot' && F.st.ter !== 'vortex') { const sea = BG[F.st.bg].sea"); j=s.index("  if (!isBoss) { F.downed++;",i)
s=s[:i]+"  if (!isBoss && F.st.ter !== 'robot' && F.st.ter !== 'vortex') { if (e.g) land(e.x, e.y, 30, true); else wreck(e) }\n"+s[j:]
r("chute(e.x, e.y, F.st.c[0], capOff); if (capOff)","if (big || Math.random() < .3) chute(e.x, e.y, F.st.c[0], capOff); if (capOff)")
# parachutes sink away from us: they get small very quickly and are gone, never fading out at full size
r("function chute(x, y, col, bald, ours) { sfx.chute(); parts.push({ x, y, vx: rnd(-20, 20), vy: 30, life: 2.2,","function chute(x, y, col, bald, ours) { if (!ours && parts.filter(q => q.c === 'chute').length >= 3) return; sfx.chute(); parts.push({ x, y, vx: rnd(-16, 16), vy: SCR, life: ours ? 3 : 2.1,")
i=s.index("      else if (q.c === 'chute' && !q.ours && sprOk(SPR.fx.chuteA1)) {"); j=s.index("      else { cx.globalAlpha = k; cx.fillStyle = q.c;",i); s=s[:i]+"      else if (q.c === 'chute') continue;\n"+s[j:]
r("function drawWrecks() {","""function drawChutes() { for (const q of parts) { if (q.c !== 'chute') continue; const u = q.t / q.life, z = (.13 + .87 * Math.pow(1 - u, 2.1)) * Math.min(1, .5 + q.t / .16); cx.save(); cx.translate(q.x, q.y); cx.scale(z, z); if (u > .93) cx.globalAlpha = (1 - u) / .07;
  if (!q.ours && sprOk(SPR.fx.chuteA1)) { const im = SPR.fx[(q.bald ? 'chuteB' : 'chuteA') + (q.t < .22 ? 1 : 2 + (Math.floor(q.t / .5 + q.ph * 2) % 2))], hh = 32, ww = hh * im.naturalWidth / im.naturalHeight; cx.drawImage(im, -ww / 2, -hh * .6, ww, hh) }
  else { cx.fillStyle = '#fff'; cx.strokeStyle = '#2b2118'; cx.lineWidth = 1.5; cx.beginPath(); cx.arc(0, -12, 10, Math.PI, 0); cx.closePath(); cx.fill(); cx.stroke(); cx.beginPath(); cx.moveTo(-9, -12); cx.lineTo(0, 0); cx.lineTo(9, -12); cx.stroke(); if (!q.ours) gnomeHat(0, 2, q.col, .7) }
  cx.restore() } }
function drawWrecks() {""")
r("    drawFx(true);\n","    drawFx(true); drawWrecks(); drawChutes();\n")
r("function stepParts(dt) {\n  stepFx(dt);","function stepParts(dt) {\n  stepFx(dt); stepWrecks(dt);")
r("parts = []; texts = []; later = []; radio = [];","parts = []; wrecks = []; texts = []; later = []; radio = [];")
# bombs from the bomber: a splash in water, a blast on land
r("fx.push({ frames: ['impact3', 'impact3', 'impact4', 'impact4'], x: b.x, y: b.y, t: 0, life: .7, size: 54, vy: SCR, under: 1 }); sfx.thud();","overLand(b.x, b.y) || enemies.some(e => !e.dead && e.g && Math.hypot(e.x - b.x, e.y - b.y) < 36 + e.r) ? fx.push({ frames: ['impact3', 'impact3', 'impact4', 'impact4'], x: b.x, y: b.y, t: 0, life: .5, size: 36, vy: SCR, under: 1 }) : fx.push({ ripple: 1, frames: ['splash1', 'splash2', 'splash3'], x: b.x, y: b.y, t: 0, life: .55, size: 26, vy: SCR, under: 1 }); sfx.thud();")
# ---- being hit: a knock, not an earthquake, and lighter in the lighter aircraft
r("c.hp--; F.inv = 1.4; shake = .5; flash = .35; sfx.hit(big); haptic([80, 40, 80]);","const kn = { cock: .6, rac: .75, bear: 1 }[c.p.type]; c.hp = F.warm ? Math.max(1, c.hp - 1) : c.hp - 1; if (F.warm) F.warm.heal = 1.6; F.inv = 1.4; shake = .16 * kn; F.hurtT = .3; sfx.hit(big); haptic([24]);")
r("burst(F.x, F.y, 20, '#ff8a5c', 170);","burst(F.x, F.y, 6, '#ff8a5c', 90 * kn);")
r("sp(big ? 'hitBig' : ['hitP1', 'hitP2', 'hitP3'], big ? .85 : .7)","sp(big ? 'hitBig' : ['hitP1', 'hitP2', 'hitP3'], big ? .42 : .36)")
r("F.bombs--; F.inv = Math.max(F.inv, 1.6); flash = 1; shake = .6;","F.bombs--; F.inv = Math.max(F.inv, 1.6); flash = .6; shake = .3; if (F.warm) F.warm.bombed = 1;")
r("  if (flash > 0) { cx.fillStyle = `rgba(255,250,230,${flash * .8})`;","  if (F && F.hurtT > 0 && state !== 'ui') { const a = F.hurtT / .3 * .38, g = cx.createRadialGradient(W / 2, H / 2, W * .62, W / 2, H / 2, H * .62); g.addColorStop(0, 'rgba(200,30,20,0)'); g.addColorStop(1, `rgba(200,30,20,${a})`); cx.fillStyle = g; cx.fillRect(0, 0, W, H) }\n  if (flash > 0) { cx.fillStyle = `rgba(255,250,230,${flash * .8})`;")
r("  F.inv = Math.max(0, F.inv - dt);","  F.hurtT = Math.max(0, (F.hurtT || 0) - dt); F.inv = Math.max(0, F.inv - dt);")
# ---- a small lean for a small pull, a hard roll for a big fast one (GEAUX, Dec 26)
r("const ROLL = { cock: 34, bear: 24, rac: 24 };","const ROLL2 = { cock: 36, bear: 24, rac: 28 }, rollOf = t => (F.bank || 0) * ROLL[t] + (F.bank2 || 0) * ROLL2[t];   // the extra roll of a hard, fast turn\nconst ROLL = { cock: 34, bear: 24, rac: 24 };")
r("F.bank = (F.bank || 0) + (clamp(vx / 220, -1, 1) - (F.bank || 0)) * Math.min(1, dt * 10) }","const mv = spdOf(p) * TOUCH_K, hard = clamp((Math.abs(vx) - 240) / (mv * .8 - 240), 0, 1) * Math.sign(vx); F.bank = (F.bank || 0) + (clamp(vx / 220, -1, 1) - (F.bank || 0)) * Math.min(1, dt * 10); F.bank2 = (F.bank2 || 0) + (hard - (F.bank2 || 0)) * Math.min(1, dt * (Math.abs(hard) > Math.abs(F.bank2 || 0) ? 13 : 6)) }")
r("roll: (F.bank || 0) * ROLL[q.p.type],","roll: rollOf(q.p.type),"); r("roll: (F.bank || 0) * ROLL[cur().p.type],","roll: rollOf(cur().p.type),")
r("cx.save(); cx.translate(F.x, F.y + oy); cx.scale(ss, ss); drawCraft(cur().p,","cx.save(); cx.translate(F.x, F.y + oy); cx.scale(ss, ss); cx.rotate((F.bank2 || 0) * .16); drawCraft(cur().p,")
# ---- everything fired at us is red; everything we fire stays gold
r("function drawBoss(e, a, b, hit) {","""const redShot = new WeakMap();
function red(im) { let c = redShot.get(im); if (c) return c; const w = im.naturalWidth, h = im.naturalHeight; c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
  try { g.drawImage(im, 0, 0); const d = g.getImageData(0, 0, w, h), a = d.data; for (let i = 0; i < a.length; i += 4) { if (!a[i + 3]) continue; const l = (a[i] * .3 + a[i + 1] * .5 + a[i + 2] * .2) / 255, k = l < .22 ? 0 : (l - .22) / .78; a[i] = l < .22 ? 60 * l / .22 : 190 + 65 * Math.min(1, k * 2); a[i + 1] = l < .22 ? 8 * l / .22 : k > .62 ? 60 + (k - .62) / .38 * 175 : 20 + 40 * k / .62; a[i + 2] = l < .22 ? 6 * l / .22 : k > .62 ? 40 + (k - .62) / .38 * 165 : 18 + 22 * k / .62 } g.putImageData(d, 0, 0) } catch (e) {} c.naturalWidth = w; c.naturalHeight = h; c.complete = true; redShot.set(im, c); return c }
let redHalo = null;
function halo(x, y, r0) { if (!redHalo) { redHalo = document.createElement('canvas'); redHalo.width = redHalo.height = 64; const g = redHalo.getContext('2d'), q = g.createRadialGradient(32, 32, 4, 32, 32, 31); q.addColorStop(0, 'rgba(255,60,30,.75)'); q.addColorStop(.55, 'rgba(235,30,20,.38)'); q.addColorStop(1, 'rgba(235,30,20,0)'); g.fillStyle = q; g.fillRect(0, 0, 64, 64) } cx.drawImage(redHalo, x - r0, y - r0, r0 * 2, r0 * 2) }
function drawBoss(e, a, b, hit) {""")
r("cx.save(); cx.translate(b.x, b.y); if (d.dir) cx.rotate(Math.atan2(b.vy, b.vx) - Math.PI / 2); cx.drawImage(im,","halo(b.x, b.y, d.sz * .62); cx.save(); cx.translate(b.x, b.y); if (d.dir) cx.rotate(Math.atan2(b.vy, b.vx) - Math.PI / 2); cx.drawImage(red(im),")
r("cx.rotate(magic ? T * 6 : Math.atan2(b.vx, -b.vy)); cx.drawImage(im,","cx.rotate(magic ? T * 6 : Math.atan2(b.vx, -b.vy)); cx.drawImage(red(im),")
# ---- pause: a cockpit button, top right, always there
r("function drawHud() {","const PAUSE = { x: W - 25, y: 25, r: 17 };\nfunction drawPause() { const { x, y, r } = PAUSE, im = UI.n_sq, d = r * 2; if (sprOk(im)) cx.drawImage(im, x - r, y - r, d, d * im.naturalHeight / im.naturalWidth); cx.fillStyle = '#2b1a10'; for (const dx of [-6, 2]) { cx.beginPath(); cx.roundRect(x + dx, y - 6.5, 4, 12, 1); cx.fill() } }\nfunction drawHud() {\n  if (!caps.includes('pause')) drawPause();")
r("const bx0 = 116, bw = W - bx0 - 10,","const bx0 = 116, bw = W - bx0 - 48,")
open(P,'w').write(s); print('ok')
