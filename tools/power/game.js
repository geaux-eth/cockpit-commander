/* ===== THE BIG POWER-UPS (GEAUX, Dec 30: "really intense powerups... larger bullets; different spray patterns; a huge laser blast"). Six weapons that take over the guns for a few seconds.
   They come down the screen by themselves, one at a time and never two of the same in a row. Source: tools/power/game.js */
const WPN = { ray: 4.5, zap: 7, ball: 7, spin: 7, horn: 7, fire: 6.6 }, WPK = Object.keys(WPN);
let wballs = [], wwaves = [], wflame = [], wsnd = null;
const wpBase = p => 25 * [1, 1.6, 2, 2.5][upOf(p).guns] * (1 + gearOf(p).fire);   // what this pilot's own guns do in a second, so upgrades still count
const noseY = () => { const B = BODY[cur().p.type], im = SPR[B.set].clean, k = B.len ? B.len / B.fh : B.span / B.fw; return F.y - (sprOk(im) ? im.naturalHeight * k / 2 : 26) };
function wpPlay(k) { wpHush(); if (!ac || muted || sfxVol <= 0 || !sfxBufs[k]) return; const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = sfxBufs[k]; g.gain.value = fxOut ? .62 : .62 * sfxVol; s.connect(g); g.connect(fxOut || ac.destination); s.start(); sfxCount[k] = (sfxCount[k] || 0) + 1; wsnd = { s, g } }
function wpHush() { if (!wsnd) return; try { wsnd.g.gain.setTargetAtTime(0, ac.currentTime, .06); wsnd.s.stop(ac.currentTime + .4) } catch (e) {} wsnd = null }
function wpReset() { wballs = []; wwaves = []; wflame = []; wpHush() }
const wpNext = () => { if (!F.wbag || !F.wbag.length) { F.wbag = [...WPK].sort(() => Math.random() - .5); if (F.wbag[0] === F.wlast) F.wbag.push(F.wbag.shift()) } return F.wlast = F.wbag.shift() };
function wpTake(k) { F.wp = { k, t: 0, tick: 0, a: 0, path: [], seed: 0 }; F.wpT = 36; flash = Math.max(flash, .22); shake = Math.max(shake, .35); haptic([40, 30, 90]); for (const c of [0, .09]) parts.push({ x: F.x, y: F.y, vx: 0, vy: 0, life: .45 + c * 2, t: 0, r: 70 + c * 300, c: 'ring' }); if (k === 'ray' || k === 'fire') wpPlay(k) }
// one touch of a big weapon at a point: bosses take it on the part that's there, like a shell
function wpHit(e, x, y, d) { if (e.dead || e.hid) return false; if (isShip(e)) { if (!shipHit(e, { x, y })) return false } else if (e.q) { if (!e.q.set || !fortHit(e, { x, y })) return false } hurt(e, d * (isBig(e) ? .5 : 1), cur().p.type); return true }
function wpSpark(x, y, z, n) { fx.push({ frames: ['shHit1', 'shHit2'], x: x + rnd(-6, 6), y: y + rnd(-6, 6), t: 0, life: .16, size: z }); if (n) burst(x, y, n, '#fff3b0', 170) }
const eatFire = f => { for (const b of ebullets) if (!b.gone && f(b)) { b.gone = true; b.kind ? popShot(b) : burst(b.x, b.y, 2, '#ffe08a', 70) } };
const alive1 = () => enemies.filter(e => !e.dead && !e.hid && e.y > -14 && e.y < H + 10 && !(isBig(e) && e.t < 3));

function stepWeapons(dt) {
  // when the next one comes down: the first after about 24 s, then one every 36 s or so
  if (!F.job && !F.gc && !F.warm && !F.school && !F.ended) {
    const wait = F.wp || cardUp() || F.air || items.some(i => i.k[0] === 'W'); if (!wait) F.wpT = (F.wpT ?? (F.wpTest ? 1.2 : 24)) - dt;
    if (F.wpT <= 0 && !wait) { const k = F.wpTest && F.wpTest !== 'all' ? F.wpTest : wpNext(); F.wpT = 36; items.push({ k: 'W' + k, x: F.wpTest ? clamp(F.x, 60, W - 60) : rnd(70, W - 70), y: -26, vx: 0, vy: 58, t: 0 }) }
  }
  stepBalls(dt); stepWaves(dt); stepFlame(dt);
  const w = F.wp; if (!w) return; const p = cur().p, base = wpBase(p), y0 = noseY();
  if (!(cardUp() || F.air) || w.k === 'ray') w.t += dt; w.tick -= dt;
  if (w.t > WPN[w.k] || F.ended) { F.wp = null; F.fireT = .12; if (F.wpTest) F.wpT = 1.4; if (w.k === 'fire' || w.k === 'ray') wpHush(); return }
  if (w.k === 'ray') {
    if (w.t < .5) { if (Math.random() < dt * 60) { const a = rnd(0, 6.28), d = rnd(40, 80); parts.push({ x: F.x + Math.cos(a) * d, y: y0 + Math.sin(a) * d, vx: -Math.cos(a) * d * 3.4, vy: -Math.sin(a) * d * 3.4, life: .28, t: 0, r: 2.6, c: '#9af3f0' }) } return }
    if (!w.on) { w.on = 1; shake = Math.max(shake, .8); flash = Math.max(flash, .5); haptic([120]) } shake = Math.max(shake, .22);
    const R = rayR(w); eatFire(b => b.y < y0 && Math.abs(b.x - F.x) < R + 5);
    if (w.tick <= 0) { w.tick = .07; for (const e of alive1()) { if (e.y > y0 + 10) continue; if (isBig(e)) { for (let y = y0 - 10; y > -10; y -= 12) if (wpHit(e, F.x, y, base * 5.4 * .07) || wpHit(e, F.x - R * .7, y, base * 5.4 * .07) || wpHit(e, F.x + R * .7, y, base * 5.4 * .07)) { wpSpark(F.x + rnd(-R, R), y, 52, 1); break } } else if (Math.abs(e.x - F.x) < R + (e.hw || e.r) * .8) { hurt(e, base * 5.4 * .07, p.type); wpSpark(clamp(e.x, F.x - R, F.x + R), e.y + rnd(-.5, .5) * e.r, 34) } } }
  } else if (w.k === 'zap') {
    if (w.tick > 0) return; w.tick = .1; w.seed = Math.random() * 999; w.path = []; let x = F.x, y = y0; const L = [];
    for (const e of alive1()) if (isBig(e)) lockPts(e).slice(0, 5).forEach(([dx, dy]) => L.push({ e, x: e.x + dx, y: e.y + dy })); else L.push({ e, x: e.x, y: e.y });
    for (let i = 0; i < 7; i++) { let b = null, bd = i ? 190 : 520; for (const q of L) { if (q.used || (!i && q.y > F.y)) continue; const d = Math.hypot(q.x - x, q.y - y); if (d < bd) { bd = d; b = q } } if (!b) break; b.used = 1; w.path.push({ x0: x, y0: y, x: b.x, y: b.y }); x = b.x; y = b.y }
    if (w.path.length) { sp(['zap1', 'zap2', 'zap3'], .5, .16); shake = Math.max(shake, .1); const bosses = w.path.length; for (const q of w.path) { const o = L.find(l => l.x === q.x && l.y === q.y), e = o.e; if (e.dead) continue; if (e.q) { if (!e.q.set) continue; if (!fortHit(e, { x: q.x, y: q.y })) e.part = 'k'; hurt(e, base * .13, p.type) } else if (isBig(e)) { if (isShip(e)) shipHit(e, { x: q.x, y: q.y }); hurt(e, base * .13, p.type) } else hurt(e, Math.min(base * .34, e.maxhp * .3), p.type); if (Math.random() < .5) wpSpark(q.x, q.y, 30, 1) } }
    else for (let i = 0; i < 3; i++) { const a = (i - 1) * .42 + rnd(-.16, .16), d = rnd(120, 210); w.path.push({ x0: F.x, y0, x: F.x + Math.sin(a) * d, y: y0 - Math.cos(a) * d, idle: 1 }) }
  } else if (w.k === 'ball') {
    if (w.tick > 0) return; w.tick = .52; w.a++; F.kick = .16; shake = Math.max(shake, .3); if (!sp('batt', .85, 0, .8)) sfx.boom(); wballs.push({ x: F.x, y: y0 - 18, vx: w.a % 3 === 0 ? 0 : w.a % 2 ? 95 : -95, vy: -470, r: 25, t: 0, hit: new Set(), d: base * 1.5, src: p.type }); fx.push({ k: 'boomS', n: 7, x: F.x, y: y0 - 4, t: 0, life: .24, size: 62 });
  } else if (w.k === 'spin') {
    if (w.tick > 0) return; w.tick = .07; w.a += .2; shake = Math.max(shake, .08); if (!sp({ cock: 'gunF1', bear: 'gunB1', rac: 'gunH1' }[p.type], .3, .06)) sfx.shot(p); for (let i = 0; i < 8; i++) { const cc = i > 3, a = (cc ? -w.a * .8 : w.a) + i * Math.PI / 2, v = cc ? 360 : 440; bullets.push({ x: F.x + Math.sin(a) * 26, y: F.y - Math.cos(a) * 26, vx: Math.sin(a) * v, vy: -Math.cos(a) * v, dmg: base * .085, src: p.type, r: 9, orb: cc ? 2 : 1 }) }
  } else if (w.k === 'horn') {
    if (w.tick > 0) return; w.tick = .5; F.kick = .12; shake = Math.max(shake, .24); sp('horn', .75); wwaves.push({ x: F.x, y: F.y + 4, R: 34, hit: new Set(), d: base * 1.15, src: p.type });
  } else if (w.k === 'fire') {
    const n = Math.max(1, Math.round(dt * 95)); for (let i = 0; i < n; i++) { const a = rnd(-.2, .2) + (F.bank || 0) * .1; wflame.push({ x: F.x + rnd(-3, 3), y: y0 + rnd(-6, 2), vx: Math.sin(a) * 470, vy: -Math.cos(a) * rnd(430, 520), t: rnd(0, .03), L: rnd(.5, .66), z: rnd(.8, 1.25) }) }
    eatFire(b => { const up = y0 - b.y; return up > -4 && up < 250 && Math.abs(b.x - F.x) < 12 + up * .24 });
    if (w.tick <= 0) { w.tick = .08; shake = Math.max(shake, .08); for (const e of alive1()) { if (isBig(e)) { for (let u = 10; u < 262; u += 16) { const q = rnd(-.2, .2) * u; if (wpHit(e, F.x + q, y0 - u, base * 4.4 * .08)) { wpSpark(F.x + q, y0 - u, 40); break } } } else { const up = y0 - e.y; if (up > -e.r && up < 262 + e.r && Math.abs(e.x - F.x) < 14 + Math.max(0, up) * .25 + (e.hw || e.r) * .8) { hurt(e, base * 3.6 * .08, p.type); if (Math.random() < .3) fx.push({ k: 'boomS', n: 7, x: e.x + rnd(-1, 1) * e.r, y: e.y + rnd(-1, 1) * e.r, t: 0, life: .24, size: 30 }) } } } }
  }
}
const rayR = w => { const g = Math.min(1, (w.t - .5) / .09), out = Math.min(1, (WPN.ray - w.t) / .22); return 27 * Math.max(0, g) * Math.max(0, out) * (1 + .06 * Math.sin(T * 38)) };
// the wrecking balls: roll straight through anything small, slam into a boss and fall away
function stepBalls(dt) {
  for (const b of wballs) {
    b.t += dt; b.x += b.vx * dt; b.y += b.vy * dt; if (b.x < b.r || b.x > W - b.r) { b.x = clamp(b.x, b.r, W - b.r); b.vx *= -1; if (!b.off) sp('hitBig', .35, .1) } if (b.off) { b.vy += 620 * dt; b.off += dt; continue }
    for (const e of alive1()) { if (b.hit.has(e)) continue; if (isBig(e)) { let h = false; for (const dx of [0, -14, 14]) if (wpHit(e, b.x + dx, b.y - 12, b.d * 3.4)) { h = true; break } if (h) { b.hit.add(e); b.off = .001; b.vx = (b.x < e.x ? -1 : 1) * rnd(80, 170); b.vy = rnd(-60, 20); explode(b.x, b.y - 16, true, 74); shake = Math.max(shake, .35); break } } else if (Math.hypot(e.x - b.x, e.y - b.y) < b.r + (e.hw || e.r) * .85) { b.hit.add(e); hurt(e, b.d * 2.6, b.src); sp('hitBig', .5, .06); wpSpark(e.x, e.y, 46, 3); shake = Math.max(shake, .16) } }
    eatFire(q => Math.hypot(q.x - b.x, q.y - b.y) < b.r + 6);
  }
  wballs = wballs.filter(b => b.y > -60 && b.y < H + 60 && !(b.off > 1.1));
}
function stepWaves(dt) {
  for (const v of wwaves) { v.R += 470 * dt; for (const e of alive1()) { if (v.hit.has(e)) continue; const dx = e.x - v.x, dy = v.y - e.y, d = Math.hypot(dx, dy), big = isBig(e); if (dy > 0 && Math.abs(Math.atan2(dx, dy)) < WAVE_A + e.r / Math.max(60, d) && Math.abs(d - v.R) < 16 + (big ? 60 : e.r * .7)) { if (big) { let n = 0; for (const a of [-.45, -.22, 0, .22, .45]) if (wpHit(e, v.x + Math.sin(a) * v.R, v.y - Math.cos(a) * v.R, v.d * .8)) { n++; wpSpark(v.x + Math.sin(a) * v.R, v.y - Math.cos(a) * v.R, 40) } if (n) v.hit.add(e) } else { v.hit.add(e); hurt(e, v.d * 1.5, v.src); wpSpark(e.x, e.y, 38, 2) } } }
    eatFire(b => { const dx = b.x - v.x, dy = v.y - b.y; return dy > 0 && Math.abs(Math.hypot(dx, dy) - v.R) < 15 && Math.abs(Math.atan2(dx, dy)) < WAVE_A }) }
  wwaves = wwaves.filter(v => v.y - v.R > -90);
}
const WAVE_A = .62;
function stepFlame(dt) { for (const q of wflame) { q.t += dt; q.x += q.vx * dt; q.y += q.vy * dt; const s = 1 - 1.25 * dt; q.vx *= s; q.vy *= s } wflame = wflame.filter(q => q.t < q.L) }

/* ----- how they look: flat colors and one ink line, like everything else that's Nibbles; nothing blurred ----- */
function drawWpDim() { const w = F.wp; if (!w || (w.k !== 'ray' && w.k !== 'zap')) return; const a = Math.min(1, w.t / .3, (WPN[w.k] - w.t) / .3) * (w.k === 'ray' ? .42 : .3); cx.fillStyle = `rgba(18,20,46,${Math.max(0, a)})`; cx.fillRect(-20, -20, W + 40, H + 40) }
function starPoly(x, y, n, R, r, a) { cx.beginPath(); for (let i = 0; i < n * 2; i++) { const q = a + i * Math.PI / n, d = i % 2 ? r : R * (.8 + .4 * Math.abs(Math.sin(i * 7.3 + Math.floor(T * 24)))); cx.lineTo(x + Math.cos(q) * d, y + Math.sin(q) * d) } cx.closePath() }
function drawRay(w) {
  const x = F.x, y0 = noseY();
  if (w.t < .5) { const k = w.t / .5, r = 4 + 15 * k; cx.fillStyle = 'rgba(56,198,207,.35)'; cx.beginPath(); cx.arc(x, y0, r * 1.7, 0, 7); cx.fill(); starPoly(x, y0, 7, r * 1.6, r * .8, T * 5); cx.fillStyle = '#38c6cf'; cx.fill(); cx.lineWidth = 2.4; cx.strokeStyle = '#12303a'; cx.stroke(); cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(x, y0, r * .55, 0, 7); cx.fill(); return }
  const R = rayR(w); if (R < .5) return; const edge = (k, j) => { cx.beginPath(); const N = 26; for (let s = -1; s < 2; s += 2) for (let i = 0; i <= N; i++) { const u = s < 0 ? i / N : 1 - i / N, y = y0 + 6 - u * (y0 + 34), wv = Math.sin(y * .055 + T * 46 + s) * .5 + Math.sin(y * .13 + T * 71 - s * 2) * .5, q = Math.min(1, .45 + u * 7) * (R * k + wv * j); cx.lineTo(x + s * q, y) } cx.closePath() };
  cx.fillStyle = 'rgba(56,198,207,.22)'; edge(1.75, 5); cx.fill(); edge(1, 3); cx.fillStyle = '#22a5b4'; cx.fill(); cx.lineWidth = 3; cx.lineJoin = 'round'; cx.strokeStyle = '#12303a'; cx.stroke(); edge(.76, 3.4); cx.fillStyle = '#7fe9e8'; cx.fill(); edge(.42, 2.6); cx.fillStyle = '#ffffff'; cx.fill();
  cx.save(); edge(1, 3); cx.clip(); cx.lineWidth = 4.5; cx.strokeStyle = 'rgba(214,255,253,.85)'; for (let i = 0; i < 9; i++) { const y = y0 - ((T * 900 + i * 82) % (y0 + 60)); cx.beginPath(); cx.moveTo(x - R * 1.1, y + 15); cx.quadraticCurveTo(x, y - 15, x + R * 1.1, y + 15); cx.stroke() } cx.restore();
  starPoly(x, y0 + 2, 9, R * 1.55, R * .85, T * 7); cx.fillStyle = '#7fe9e8'; cx.fill(); cx.lineWidth = 2.6; cx.strokeStyle = '#12303a'; cx.stroke(); cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(x, y0 + 2, R * .62, 0, 7); cx.fill();
}
function boltPts(x0, y0, x1, y1, seed, j) { const d = Math.hypot(x1 - x0, y1 - y0), n = Math.max(3, Math.round(d / 17)), nx = -(y1 - y0) / (d || 1), ny = (x1 - x0) / (d || 1), P = [[x0, y0]]; for (let i = 1; i < n; i++) { const v = Math.sin((seed + i) * 127.1) * 43758.5, o = (v - Math.floor(v) - .5) * 2 * j * Math.sin(i / n * Math.PI) ** .5; P.push([x0 + (x1 - x0) * i / n + nx * o, y0 + (y1 - y0) * i / n + ny * o]) } P.push([x1, y1]); return P }
function drawBolt(P, z) { for (const [w, c] of [[z * 2.9, 'rgba(143,107,255,.28)'], [z * 1.5, '#2a1c55'], [z * .95, '#a88cff'], [z * .42, '#ffffff']]) { cx.lineWidth = w; cx.strokeStyle = c; cx.lineJoin = 'miter'; cx.lineCap = 'round'; cx.beginPath(); P.forEach(([x, y], i) => i ? cx.lineTo(x, y) : cx.moveTo(x, y)); cx.stroke() } cx.lineCap = 'butt' }
function drawZap(w) {
  const sd = Math.floor(T * 26) + (w.seed | 0); w.path.forEach((q, i) => { if (i === 0 && !q.idle) q.x0 = F.x, q.y0 = noseY(); drawBolt(boltPts(q.x0, q.y0, q.x, q.y, sd + i * 31, q.idle ? 13 : 15), q.idle ? 4.4 : 7.5 - Math.min(3, i * .6)); if (!q.idle) { drawBolt(boltPts(q.x0, q.y0, q.x, q.y, sd + i * 57 + 9, 26), 2.6); for (let k = 0; k < 2; k++) { const v = Math.sin((sd + i * 13 + k * 5) * 91.3) * 9999, a = (v - Math.floor(v)) * 6.28; drawBolt(boltPts(q.x, q.y, q.x + Math.cos(a) * 27, q.y + Math.sin(a) * 27, sd + k * 7, 7), 2.6) } } });
  const y0 = noseY(); starPoly(F.x, y0, 6, 17, 7, T * 9); cx.fillStyle = '#e4d9ff'; cx.fill(); cx.lineWidth = 2.2; cx.strokeStyle = '#2a1c55'; cx.stroke();
}
function drawBalls() { const im = SPR.fx.wball; if (!sprOk(im)) return; const n = im.naturalHeight; for (const b of wballs) { const z = b.r * 2.9 * (b.off ? Math.max(.35, 1 - b.off * .6) : 1), f = Math.floor(b.t * 20) % 12; if (!b.off) for (let i = 3; i > 0; i--) { cx.globalAlpha = .17 * (4 - i); cx.fillStyle = '#ffb13b'; cx.beginPath(); cx.arc(b.x - b.vx * .02 * i, b.y - b.vy * .02 * i, b.r * (1 - i * .16), 0, 7); cx.fill() } cx.globalAlpha = b.off ? Math.max(0, Math.min(1, (1.1 - b.off) * 4)) : 1; cx.drawImage(im, f * n, 0, n, n, b.x - z / 2, b.y - z / 2, z, z); cx.globalAlpha = 1 } }
function drawWaves() { for (const v of wwaves) { const near = Math.min(1, v.R / 120), th = 15 * near + 4, out = Math.min(1, Math.max(0, (v.y - v.R + 90) / 60)); cx.globalAlpha = out; const arc = (t, c) => { cx.beginPath(); cx.arc(v.x, v.y, v.R, -Math.PI / 2 - WAVE_A, -Math.PI / 2 + WAVE_A); cx.arc(v.x, v.y + t * .95, v.R - t * .1, -Math.PI / 2 + WAVE_A * .985, -Math.PI / 2 - WAVE_A * .985, true); cx.closePath(); cx.fillStyle = c; cx.fill() };
  cx.save(); cx.globalAlpha = out * .2; cx.lineWidth = 26 * near; cx.strokeStyle = '#fff1c9'; cx.beginPath(); cx.arc(v.x, v.y, Math.max(1, v.R - 16), -Math.PI / 2 - WAVE_A * .9, -Math.PI / 2 + WAVE_A * .9); cx.stroke(); cx.restore();
  arc(th, '#f6bd22'); cx.lineWidth = 2.8; cx.lineJoin = 'round'; cx.strokeStyle = '#2b1a10'; cx.stroke(); arc(th * .52, '#fffbe9'); if (v.R > 74) { cx.globalAlpha = out * .75; cx.lineWidth = 3; cx.strokeStyle = '#fffbe9'; cx.beginPath(); cx.arc(v.x, v.y, v.R - 27, -Math.PI / 2 - WAVE_A * .72, -Math.PI / 2 + WAVE_A * .72); cx.stroke() } cx.globalAlpha = 1 } }
// every puff is one circle; drawn in passes (ink, orange, yellow, white) they melt into one flame with one outline
function drawFlame() { if (!wflame.length) return; const z = q => { const u = q.t / q.L; return (5 + 27 * Math.pow(u, .75)) * q.z * (u > .72 ? Math.max(0, 1 - (u - .72) / .28) ** .6 : 1) }; for (const [k, add, c, cut] of [[1, 2.6, '#3a1206', 1], [1, 0, '#e8641c', 1], [.72, 0, '#ffb52e', .86], [.42, 0, '#fff4c2', .6]]) { cx.fillStyle = c; cx.beginPath(); for (const q of wflame) { if (q.t / q.L > cut) continue; const r = z(q) * k + add; if (r < .6) continue; cx.moveTo(q.x + r, q.y); cx.arc(q.x, q.y, r, 0, 7) } cx.fill() } }
const orbIm = {}; function orbPic(k) { if (orbIm[k]) return orbIm[k]; const c = document.createElement('canvas'); c.width = c.height = 80; const g = c.getContext('2d'); for (const [r, q, o] of [[36, '#2b1a10', 0], [31, k > 1 ? '#22a5b4' : '#f39a1e', 0], [22, k > 1 ? '#7fe9e8' : '#ffd84a', -4], [10, '#fffdf0', -8]]) { g.fillStyle = q; g.beginPath(); g.arc(40 + o, 40 + o, r, 0, 7); g.fill() } return orbIm[k] = c }
function drawOrbs() { for (const b of bullets) if (b.orb) cx.drawImage(orbPic(b.orb), b.x - 11, b.y - 11, 22, 22) }
function drawWeapons() { drawOrbs(); drawWaves(); drawFlame(); drawBalls(); const w = F.wp; if (w && state !== 'dead') { if (w.k === 'ray') drawRay(w); if (w.k === 'zap') drawZap(w) } }
// the one you're flying with, top right: the object itself and how much of it is left
function wpHud() { const w = F.wp; if (!w) return; const im = SPR.fx['puW' + w.k], x = W - 27, y = 74, u = clamp(1 - w.t / WPN[w.k], 0, 1); if (sprOk(im)) { const n = im.naturalHeight; cx.drawImage(im, (Math.floor(T * 11) % 24) * n, 0, n, n, x - 21, y - 21, 42, 42) } cx.save(); cx.beginPath(); cx.roundRect(x - 19, y + 23, 38, 9, 4); cx.fillStyle = '#3a2a1e'; cx.fill(); cx.save(); cx.clip(); cx.fillStyle = u < .25 && (T * 8 | 0) % 2 ? '#fff3c4' : '#f6bd22'; cx.fillRect(x - 19, y + 23, 38 * u, 9); cx.restore(); cx.lineWidth = 2.2; cx.strokeStyle = '#2b1a10'; cx.stroke(); cx.restore() }
