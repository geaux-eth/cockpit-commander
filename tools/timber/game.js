/* ================= TIMBERWATCH, mission 2 (Dec 30) =================
   The Piney Woods: a road and a river run through the forest. Guns hide under the treetops, tanks and trucks use the road, watchtowers stand over it, and the fortress itself is the boss: four towers come down one at a time, then the keep opens up, then its roof goes and the big gun is out.
   F.tw.D = how far the ground has gone by. Stretches A and B take turns; stretch TWC is the clearing. Art: tools/timber, tools/grounds (timberA..C). */
const TWC = 10, TWL = 1120, TWY = 215, ROADS = [[520, 80, 20, -10], [520, -30, 75, -10]], RIVS = [[150, 50, -18, 8], [150, -40, 30, 6]];
const wav = (a, u) => (a[0] + a[1] * Math.sin(u) + a[2] * Math.sin(2 * u) + a[3] * Math.sin(3 * u)) / 2 - 20;
const twAt = y => { const d = H + F.tw.D - y, n = Math.floor(d / TWL); return [n, (TWL - (d - n * TWL)) / TWL * Math.PI * 2] };
const roadX = y => { const [n, u] = twAt(y); return wav(ROADS[n & 1], u) }, rivX = y => { const [n, u] = twAt(y); return wav(RIVS[n & 1], u) };
const fortY = () => H + F.tw.D - TWL * (TWC + 1) + 450, PZ = .9135, UP = .4067;   // ground squash and lift at the camera's angle
const GZ = GNDZ, TWB = [[-124, -66], [124, -66], [-114, 84], [114, 84]].map(a => a.map(v => v * GZ)), DKY = 66 * UP * GZ, KDY = 63 * UP * GZ;   // everything on the ground at the one scale
const onG = (x, y, f) => { cx.save(); cx.translate(x, y); cx.scale(GZ, GZ); cx.translate(-x, -y); f(); cx.restore() };   // draw a ground thing at that scale, about its own foot
function twCell(k, i, cols, x, y, w, h, z = 1, fl, white) { const im = white ? whiteOf('d_tw' + k) : UI['d_tw' + k]; if (!im || !(white || sprOk(im))) return; const W3 = w * 3, H3 = h * 3; if (fl) { cx.save(); cx.translate(x, 0); cx.scale(-1, 1); x = 0 } const D = q => cx.drawImage(q, i % cols * W3, (i / cols | 0) * H3, W3, H3, x - w * z / 2, y - h * z / 2, w * z, h * z); if (white) { D(UI['d_tw' + k]); const a = cx.globalAlpha; cx.globalAlpha = a * .38; D(im); cx.globalAlpha = a } else D(im); if (fl) cx.restore() }
const face24 = (x, y) => { const a = Math.atan2(F.x - x, (F.y - y) / PZ); return ((Math.round(a / (Math.PI / 12)) % 24) + 24) % 24 };
const mouth = (x, y, i, L, up) => ({ x: x + Math.sin(i * Math.PI / 12) * L, y: y + Math.cos(i * Math.PI / 12) * L * PZ - up });
// a gun swings round at its own pace, so you can get past it
function swing(e, dt, rate = 7) { const w = face24(e.x, e.y - (e.up || 0)); e.ai = e.ai ?? w; let d = ((w - e.ai + 36) % 24) - 12; e.ai = (e.ai + clamp(d, -rate * dt, rate * dt) + 24) % 24; return Math.round(e.ai) % 24 }
function twShot(e, g, L, up, sp, n = 1, sprd = 0) { const m = mouth(e.x, e.y - (e.up || 0), g, L, up), a = Math.atan2(F.y - m.y, F.x - m.x); fx.push({ frames: ['muzzle1', 'muzzle2', 'muzzle3'], x: m.x, y: m.y, rot: a + Math.PI / 2, t: 0, life: .1, size: 22 }); for (let i = 0; i < n; i++) shoot({ type: e.type === 'tank' ? 'tank' : 'fighter', x: m.x, y: m.y }, a + (n > 1 ? (i / (n - 1) - .5) * sprd : 0), sp * DIFF.shot) }
function leaves(x, y, n, v = 90) { for (let i = 0; i < n; i++) { const a = rnd(0, 7), s = rnd(.4, 1) * v; parts.push({ x: x + rnd(-14, 14), y: y + rnd(-14, 14), vx: Math.cos(a) * s, vy: Math.sin(a) * s + SCR * .6, life: rnd(.5, .9), t: 0, r: rnd(2, 3.6), c: ['#557640', '#37522d', '#7f9a3e'][i % 3] }) } }
const spotL = y => (roadX(y) + rivX(y)) / 2 + rnd(-14, 14), spotR = y => { const x = roadX(y) + 40; return x > W - 24 ? null : rnd(x, Math.max(x, W - 26)) };
const YARDS = [[[150, 262], [181, 300], [145, 750], [318, 880], [332, 930]], [[145, 210], [139, 306], [172, 340], [326, 540], [336, 588], [152, 845]]], yard = (x, y) => { const [n, u] = twAt(y), ly = u / (Math.PI * 2) * TWL; return YARDS[n & 1].some(([a, b]) => Math.abs(a - x) < 36 && Math.abs(b - ly) < 40) };   // the cabins and log piles
function spots(y) { const L = [spotL(y)], r = spotR(y); if (r !== null) L.push(r); else { const l = rivX(y) - 42; if (l > 18) L.push(l) } const ok = L.filter(x => !yard(x, y)); return ok.length > 1 && Math.random() < .5 ? ok.reverse() : ok }
const clearAt = (y, need = 1) => { for (let i = 0; i < 12; i++, y -= 24) { const L = spots(y); if (L.length >= need) return [y, L] } return [y, [spotL(y)]] };
const addPit = (x, y, wait) => addE('pit', x, y, { hid: 1, tw: 1, wait, op: 0, n: 0, ph: rnd(0, 6) }), addTwr = (x, y) => addE('twr', x, y, { tw: 1, up: DKY, fire: 1.2, hw: 21, hh: 0 }), addCar = (k, y) => addE(k, roadX(y), y, { tw: 1, th: 0, fire: rnd(1, 3.4) });
const M2_SCRIPT = [
  [1.5, 'vee'], [4.5, 'pincer'], [8, 'pit'], [12, 'snake'], [14, 'pit2'], [17, 'trucks'], [21, 'divers'], [24, 'tower'], [28, 'stairs'], [31, 'tanks'], [35, 'hunters'],
  [40, 'pit2'], [43, 'wall'], [46, 'column'], [50, 'divers'], [52, 'tower2'], [57, 'gunwing'], [64, 'pitline'], [69, 'snake'], [71.5, 'repair'], [74, 'formation'], [76, 'tanks'], [78, 'pit2'],
  [82, 'tower'], [84, 'vee'], [89, 'convoy'], [97, 'column'], [101, 'pit2'], [104, 'hunters'], [110, 'tower2'], [113, 'repair'], [116, 'pitline'], [121, 'tanks'],
  [126, 'guns2'], [133, 'trucks'], [136, 'tower'], [139, 'pit2'], [142, 'vee'], [146, 'repair'], [149, 'boss']];
const twOn = () => F && F.si === 1 && !F.job && !F.gc && !F.school;
function twWave(k) {
  const y = -46;
  if (k === 'pit') { const [a, L] = clearAt(y); addPit(L[0], a, .9); const [b, M] = clearAt(a - 52); addPit(M[M.length - 1], b, 1.2) }
  else if (k === 'pit2') { const [a, L] = clearAt(y); addPit(L[0], a, .8); const [b, M] = clearAt(L[1] ? a - 26 : a - 80); addPit(M.find(x => Math.abs(x - L[0]) > 44) ?? M[0], b - (M.some(x => Math.abs(x - L[0]) > 44) ? 0 : 44), 1.3); const [c, N] = clearAt(b - 96); addPit(N[0], c, 1.1) }
  else if (k === 'pitline') { for (let i = 0; i < 6; i++) { const [yy, L] = clearAt(y - i * 46); addPit(L.length > 1 ? (i & 1 ? Math.max(...L) : Math.min(...L)) : L[0], yy, 1.1) } }   // a whole ambush: they open one after another
  else if (k === 'trucks') { for (let i = 0; i < 5; i++) addCar('truck', y - i * 50) }
  else if (k === 'tanks') { for (let i = 0; i < 3; i++) addCar('tank', y - i * 48) }
  else if (k === 'column') ['tank', 'truck', 'truck', 'tank', 'truck', 'tank'].forEach((c, i) => addCar(c, y - i * 49));
  else if (k === 'tower') { const [a, L] = clearAt(y - 10); addTwr(L[0], a); const [b, M] = clearAt(a - 58); addPit(M[M.length - 1], b, .8) }
  else if (k === 'tower2') { const [a, L] = clearAt(y - 10); addTwr(L[0], a); const [b, M] = clearAt(a - 70), x = M.find(v => Math.abs(v - L[0]) > 62); if (x !== undefined) addTwr(x, b); else { const [c, N] = clearAt(a - 130); addTwr(N[0], c) } }
  else return false; return true;
}
/* --- the ground itself --- */
function twGround() {
  const q = F.tw; for (let n = Math.max(0, Math.floor(q.D / TWL) - 1); n <= TWC; n++) { const bot = H + q.D - TWL * n, top = bot - TWL; if (top > H + 4) continue; if (bot < -4) break; const im = UI[n === TWC && !F.patrol ? 'd_twC' : n & 1 ? 'd_twB' : 'd_twA']; if (sprOk(im)) cx.drawImage(im, -20, top, 400, TWL + .6) }
  if (F.patrol) for (let n = TWC + 1, m = Math.floor((q.D + H) / TWL); n <= m; n++) { const im = UI[n & 1 ? 'd_twB' : 'd_twA'], top = H + q.D - TWL * (n + 1); if (sprOk(im) && top < H) cx.drawImage(im, -20, top, 400, TWL + .6) }
}
function twDecals() { for (const d of F.tw.L) onG(d.x, d.y, () => { if (d.k === 'pit') { twCell('pit', 0, 1, d.x, d.y, 90, 84, .62); burnt(d.x, d.y, 24, .55) } else if (d.k === 'stump') { glade(d.x, d.y); burnt(d.x, d.y, 30, .4); twCell('stump', 0, 1, d.x, d.y, 110, 100, .8) } else if (d.k === 'tank') { burnt(d.x, d.y, 22, .4); const c = charred('d_twtankB'); if (c) cx.drawImage(c, d.i % 5 * 216, (d.i / 5 | 0) * 216, 216, 216, d.x - 30, d.y - 30, 60, 60) } else if (d.k === 'truck') { burnt(d.x, d.y, 22, .4); const c = charred('j_truck1'); if (c) { cx.save(); cx.translate(d.x, d.y); cx.rotate(Math.PI - d.th); cx.drawImage(c, -10, -27, 20, 54); cx.restore() } } }) }
function burnt(x, y, r, a) { cx.save(); cx.globalAlpha *= a; cx.fillStyle = '#241a12'; cx.beginPath(); cx.ellipse(x, y, r, r * .82, 0, 0, 7); cx.fill(); cx.restore() }
const glade = (x, y) => { const im = UI.d_twglade; if (sprOk(im)) cx.drawImage(im, x - 52, y - 50, 104, 104) };
function twStep(dt) {
  const q = F.tw; q.D += dt * SCR; for (const d of q.L) { d.t += dt; d.y += SCR * dt; if (d.k === 'fall') { if (d.t > .85 && !d.hit) { d.hit = 1; d.k = 'stump'; const s = d.fl ? -1 : 1; for (let i = 0; i < 4; i++) fx.push({ ripple: 1, frames: ['dust1', 'dust2', 'dust3'], x: d.x + s * (9 + i * 9), y: d.y + rnd(-7, 5), t: 0, life: .7, size: 27, vy: SCR, under: 1 }); sp('crashB', .5, .1); shake = Math.max(shake, .35) } } else if (d.t < 6) { d.sm = (d.sm || 0) - dt; if (d.sm <= 0) { d.sm = .13; fx.push({ k: 'smokeD', n: 6, x: d.x + rnd(-6, 6), y: d.y - 4, vx: rnd(4, 16), vy: SCR * .5 - 14, t: 0, life: 1, size: rnd(14, 23), under: 1 }) } } }
  q.L = q.L.filter(d => d.y < H + 90);
  // the clearing comes in, and the ground stops under you
  if (!F.patrol) { const y = fortY(); if (y > -160) SCR = 70 * clamp((TWY - y) / 62, 0, 1); if (TWY - y < .6) SCR = 0 }
  if (q.fort) twFort(q.fort, dt);
}
function updateTw(e, dt) {
  if (e.type === 'pit') { e.y += SCR * dt; if (e.y > 34) e.wait -= dt; if (e.wait < .4 && e.wait > 0) { e.shk = 1; if (Math.random() < dt * 14) leaves(e.x, e.y, 1, 40) } else e.shk = 0;
    if (e.wait <= 0 && e.hid) { e.hid = 0; leaves(e.x, e.y, 12); sp('ripp', .25, .2); e.fire = .55 } if (!e.hid) { e.op = Math.min(1, e.op + dt / .32); const g = swing(e, dt); e.fire -= dt; if (e.fire <= 0 && e.y < H * .8) { e.n++; e.fire = e.n % 3 ? .15 : 2.4; twShot(e, g, 12, 5, 172) } } }
  else if (e.type === 'twr') { e.y += SCR * dt; const g = swing(e, dt, 6); e.fire -= dt; if (e.fire <= 0 && e.y > 34 && e.y < H * .86) { e.n = (e.n || 0) + 1; e.fire = e.n % 3 ? 1 : 3; e.n % 3 ? twShot(e, g, 15, 5, 172, 2, .16) : twShot(e, g, 15, 5, 140, 4, .9) } }
  else if (e.type === 'tank' || e.type === 'truck') { const [n] = twAt(e.y), v = e.type === 'truck' ? 30 : 16, a = 6; e.y += (SCR + v) * dt; if (n < TWC || F.patrol) { e.x = roadX(e.y); e.th = Math.atan2(roadX(e.y + a) - roadX(e.y - a), 2 * a) } if (e.type === 'tank') { const g = swing(e, dt, 5); e.fire -= dt; if (e.fire <= 0 && e.y > 30 && e.y < H * .8) { e.fire = rnd(3.2, 4.6); forceKind = 'heavy'; twShot(e, g, 17, 6, 150); forceKind = null } } }
}
const TK = .8;
function drawTw(e, hit) { if (e.type !== 'boss') onG(e.x, e.y, () => drawTw1(e, hit)) }
function drawTw1(e, hit) {
  if (e.type === 'pit') { const o = e.op, u = 1 - (1 - o) * (1 - o), j = e.shk ? rnd(-1.3, 1.3) : 0; if (o > 0) { twCell('pit', 0, 1, e.x, e.y, 90, 84, .62, 0, 0); twCell('gun', Math.round(e.ai || 0) % 24, 6, e.x, e.y - 3, 84, 84, .74, 0, hit) } for (const s of [-1, 1]) { const im = UI[s < 0 ? 'd_twcapL' : 'd_twcapR']; if (!sprOk(im)) continue; const z = 1 - .25 * u; cx.save(); cx.translate(e.x + s * u * 27 + j, e.y + u * 5 + (s < 0 ? j : -j)); cx.rotate(s * u * .5); cx.drawImage(im, -50 * z, -50 * z, 100 * z, 100 * z); cx.restore() } }
  else if (e.type === 'twr') { glade(e.x, e.y); const im = shapeOf('d_twtower'); if (im) { cx.save(); cx.globalAlpha *= .36; cx.translate(e.x + 26, e.y + 10); cx.rotate(-.9); cx.drawImage(im, -44, -76, 88, 88); cx.restore() } twCell('tower', 0, 1, e.x, e.y, 110, 150, 1, 0, hit); twCell('gun', Math.round(e.ai || 0) % 24, 6, e.x, e.y - DKY / GZ - 1, 84, 84, .8) }
  else if (e.type === 'tank') { const i = clamp(6 + Math.round(e.th * 18 / Math.PI), 0, 12), g = Math.round(e.ai || 0) % 24; cx.save(); cx.globalAlpha *= .34; cx.fillStyle = '#16200f'; cx.beginPath(); cx.ellipse(e.x + 5, e.y + 6, 17, 20, 0, 0, 7); cx.fill(); cx.restore(); twCell('tankB', i, 5, e.x, e.y, 72, 72, TK, 0, hit); twCell('tankT', g, 6, e.x, e.y, 90, 90, TK, 0, hit) }
  else if (e.type === 'truck') { const im = hit ? whiteOf('j_truck1') : UI.j_truck1; cx.save(); cx.globalAlpha *= .34; cx.fillStyle = '#16200f'; cx.translate(e.x + 5, e.y + 6); cx.rotate(-e.th); cx.fillRect(-10, -27, 20, 54); cx.restore(); if (im) { cx.save(); cx.translate(e.x, e.y); cx.rotate(Math.PI - e.th); cx.drawImage(im, -10, -27, 20, 54); cx.restore() } }
}
// what's left of a ground target stays on the ground and scrolls away with it
function twDown(e) { const L = F.tw.L; if (e.type === 'twr') { L.push({ k: 'fall', x: e.x, y: e.y, t: 0, fl: e.x > W / 2 }); for (let i = 0; i < 3; i++) later.push({ t: .1 + i * .12, f: () => explode(e.x + rnd(-12, 12), e.y - 13 + i * 8, i === 1, 38) }); sp('ripp', .5, .15) } else { L.push({ k: e.type, x: e.x, y: e.y, t: 0, th: e.th || 0, i: clamp(6 + Math.round((e.th || 0) * 18 / Math.PI), 0, 12) }); land(e.x, e.y, 26, true); if (e.type === 'pit') leaves(e.x, e.y, 10, 120) } }
function drawFalls() { for (const d of F.tw.L) if (d.k === 'fall') onG(d.x, d.y, () => { glade(d.x, d.y); twCell('fall', clamp(Math.floor(Math.pow(d.t / .85, 1.25) * 8), 0, 7), 4, d.x, d.y, 260, 180, 1, d.fl) }) }
/* --- the fortress --- */
function fortNew() { return { x: W / 2, y: fortY(), st: 0, tw: TWB.map(([dx, dz], i) => ({ i, dx, dy: dz * PZ, ai: 0, fire: 1 + i * .45, hitT: 0 })), g: [{ dx: -33.5 * GZ, ai: 0, fire: 1 }, { dx: 33.5 * GZ, ai: 0, fire: 1.5 }], big: { ai: 0, fire: 2.4, aim: 0 }, br: [1, 1, 1, 1], cook: 0, lid: 0 } }
function twFort(q, dt) { q.y = fortY(); for (const t of q.tw) { t.hitT = Math.max(0, t.hitT - dt); if (t.dead) t.dt = (t.dt || 0) + dt } q.hitT = Math.max(0, (q.hitT || 0) - dt); if (q.fl > 0) q.fl -= dt }
const towerXY = (q, t) => [q.x + t.dx, q.y + t.dy], KEEPY = q => q.y - KDY + 14 * GZ;
function drawFort() { const q = F.tw.fort; if (q && q.y > -330) onG(q.x, q.y, () => drawFort1(q)) }
function drawFort1(q) {
  const { x, y } = q, KY = y - KDY / GZ + 14;
  const sh = (k, X, Y, w, h, z) => { const im = shapeOf(k); if (im) { cx.save(); cx.globalAlpha *= .34; cx.drawImage(im, X - w * z / 2 + 15, Y - h * z / 2 + 20, w * z, h * z); cx.restore() } };
  const one = i => { const t = q.tw[i], tx = x + t.dx / GZ, ty = y + t.dy / GZ; if (t.dead) { if (t.dt < .85) twCell('fall', clamp(Math.floor(Math.pow(t.dt / .85, 1.25) * 8), 0, 7), 4, tx, ty, 260, 180, 1, t.dx < 0); else { burnt(tx, ty, 34, .35); twCell('stump', 0, 1, tx, ty, 110, 100, .92) } return } sh('d_twtower', tx, ty, 110, 150, 1); twCell('tower', 0, 1, tx, ty, 110, 150, 1, 0, t.hitT > 0 && (T * 30 | 0) % 2); twCell('gun', Math.round(t.ai) % 24, 6, tx, ty - DKY / GZ - 1, 84, 84, .8) };
  const bridge = i => { if (!q.br[i]) return; const im = UI.d_twbridges; if (!sprOk(im)) return; const l = i & 1, b = i > 1, sx = l ? 510 : 0, sy = b ? 420 - 78 : 0, ph = b ? 498 : 342; cx.drawImage(im, sx, sy, 510, ph, x - 170 + sx / 3, y - 140 + sy / 3, 170, ph / 3) };
  one(0); one(1); bridge(0); bridge(1);
  const ks = 'keep' + q.st; if (q.st < 3) sh('d_twkeep' + q.st, x, y - 18.3, 200, 240, 1); twCell(ks, 0, 1, x, y - 18.3, 200, 240, 1);
  if (q.st === 1) for (const g of q.g) twCell('gun', Math.round(g.ai) % 24, 6, x + g.dx / GZ, KY + 7 + 3 * (1 - q.up), 84, 84, .72 * (.4 + .6 * q.up));
  if (q.st === 2) twCell('big', Math.round(q.big.ai) % 24, 6, x, y - KDY / GZ - 2 - (q.kick || 0) * 3, 140, 140, 1);
  bridge(2); bridge(3); one(2); one(3);
  if (q.hitT > 0 && q.hx !== undefined) { cx.save(); cx.globalAlpha *= .5; cx.fillStyle = '#fff6df'; cx.beginPath(); cx.arc(x + (q.hx - x) / GZ, y + (q.hy - y) / GZ, 11, 0, 7); cx.fill(); cx.restore() }   // the flash is where the round struck
  for (const [fx0, fy0, r] of q.fires || []) { const im = fxImg('fire', 1 + (Math.floor(T * 14 + fx0) % 6)); if (sprOk(im)) cx.drawImage(im, x + fx0 - r / 2, y + fy0 - r * .7, r, r) }
}
const fortParts = e => { if (e.q.gt) return gtParts(e); if (e.q.tn) return tnParts(e); if (e.q.wr) return wrParts(e); if (e.q.dk) return dkParts(e); const q = e.q, L = q.tw.filter(t => !t.dead).map(t => { const [x, y] = towerXY(q, t); return { t, x, y: y - DKY } }); if (!L.length || q.st) L.push({ k: 1, x: q.x, y: KEEPY(q) - 5 }); return L };
function fortHit(e, b) { if (e.q.gt) return gtHit(e, b); if (e.q.tn) return tnHit(e, b); if (e.q.wr) return wrHit(e, b); if (e.q.dk) return dkHit(e, b); const q = e.q; for (const t of q.tw) { if (t.dead) continue; const [x, y] = towerXY(q, t); if (Math.abs(b.x - x) < 24 && b.y > y - DKY - 24 && b.y < y + 10) { e.part = t; e.lx = b.x; e.ly = b.y; return true } } if (Math.abs(b.x - q.x) < 50 && Math.abs(b.y - KEEPY(q)) < 42) { e.part = q.st ? 'k' : 0; if (!q.st) { if (b.y > KEEPY(q) + 20 && !b.pen) { b.pen = 1; return false } b.dmg = 0; if (Math.random() < .3) sfx.clink() } e.lx = b.x; e.ly = b.y; return true } return false }
function fortHurt(e, dmg) { const q = e.q; if (!dmg || e.sink || !q.set) return; let p = e.part; e.part = null; if (!p || p.dead) { let bd = 1e9; for (const o of fortParts(e)) { const d = Math.hypot(o.x - (e.lx ?? q.x), o.y - (e.ly ?? q.y)); if (d < bd) { bd = d; p = o.k ? 'k' : o.t } } } if (!p) return;
  if (p === 'k') { q.hitT = .06; q.hx = e.lx; q.hy = e.ly; q.hp -= dmg; const f = q.hp / q.max; if (q.st === 1 && f < .55) fortRoof(e); if (q.hp <= 0) fortEnd(e) }
  else { p.hitT = .06; p.hp -= dmg; if (p.hp <= 0) fortTower(e, p) } e.hp = Math.max(1, q.tw.reduce((a, t) => a + Math.max(0, t.hp), 0) + Math.max(0, q.hp)) }
function fortTower(e, t) { const q = e.q, [x, y] = towerXY(q, t); t.dead = 1; t.hp = 0; q.br[t.i] = 0; F.score += 1500; pop(x, y - 40, '+1500'); explode(x, y - DKY, true, 78); shake = Math.max(shake, .6); haptic([50]); sp('ripp', .7, .1); chute(x, y - 40, F.st.c[0], false);
  for (let i = 0; i < 4; i++) later.push({ t: .1 + i * .14, f: () => explode(x + rnd(-16, 16), y - 20 + rnd(-7, 23), i % 2 === 0, 46) }); later.push({ t: .85, f: () => { sp('crashB', .6, .1); shake = Math.max(shake, .5); const s = t.dx < 0 ? -1 : 1; for (let i = 0; i < 4; i++) fx.push({ ripple: 1, frames: ['dust1', 'dust2', 'dust3'], x: x + s * (10 + i * 9), y: y + rnd(-5, 5), t: 0, life: .8, size: 30, vy: 0, under: 1 }) } });
  // the bridge comes away with it: planks fall
  for (let i = 0; i < 8; i++) { const u = (i + .5) / 8; parts.push({ x: q.x + t.dx * (.42 + .42 * u), y: q.y + t.dy * (.4 + .5 * u) - 16, vx: rnd(-30, 30), vy: rnd(10, 60), life: rnd(.5, .9), t: 0, r: rnd(2.5, 4.5), c: i % 2 ? '#a87339' : '#6b4424' }) }
  const n = q.tw.filter(o => !o.dead).length; if (n === 2) addItem('H', x, y - 20); if (!n) later.push({ t: 1.1, f: () => { if (q.st) return; q.st = 1; q.up = 0; shake = Math.max(shake, .4); sp('equip', .7); for (const g of q.g) leaves(q.x + g.dx, KEEPY(q) + 8, 14, 110); addItem('P', q.x, q.y + 70) } }) }
function fortRoof(e) { const q = e.q; q.st = 2; q.big.fire = 1.6; shake = 1; haptic([60, 40, 90]); flash = .35; F.score += 3000; pop(q.x, q.y - 60, '+3000'); explode(q.x, q.y - 46, true, 116); sp('ripp', .8); for (let i = 0; i < 9; i++) later.push({ t: i * .09, f: () => explode(q.x + rnd(-34, 34), q.y - 40 + rnd(-23, 29), i % 2 === 0, rnd(44, 72)) }); for (let i = 0; i < 22; i++) { const a = rnd(0, 6.28), v = rnd(90, 260); parts.push({ x: q.x + rnd(-20, 20), y: q.y - 40, vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: rnd(.7, 1.3), t: 0, r: rnd(3, 7), c: ['#a5653a', '#6e3c20', '#c08a4c'][i % 3] }) } q.fires = [[-62, 6, 22], [58, -40, 20]]; ebullets = []; addItem('H', q.x, q.y + 70) }
function fortEnd(e) { if (e.sink) return; e.sink = .001; ebullets = []; sp('bossDie', .8); later.push({ t: .9, f: () => chute(e.q.x, e.q.y - 50, F.st.c[0], false) }) }
function updateFort(e, dt) {
  const q = e.q; e.x = q.x; e.y = KEEPY(q); if (!q.set) { if (SCR < 14) q.set = 1; else return }
  if (e.sink) { e.sink += dt; e.boomT = (e.boomT || 0) - dt; if (e.boomT <= 0) { e.boomT = .12; explode(q.x + rnd(-46, 46), q.y + rnd(-60, 20), true, rnd(50, 90)); shake = Math.max(shake, .45) } if (e.sink > 1.7 && q.st < 3) { q.st = 3; flash = .5; shake = 1.2; q.fires = [[-40, -10, 26], [22, 8, 30], [44, -30, 22]]; for (let i = 0; i < 26; i++) { const a = rnd(0, 6.28), v = rnd(80, 280); parts.push({ x: q.x, y: q.y - 20, vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: rnd(.8, 1.5), t: 0, r: rnd(3, 7), c: ['#8a5a2e', '#4a3222', '#c08a4c'][i % 3] }) } } if (e.sink > 2.4) kill(e); return }
  if (holdFire()) return; const live = q.tw.filter(t => !t.dead), k = 1 + (4 - live.length) * .22;
  for (const t of live) { const [x, y] = towerXY(q, t), o = { type: 'twr', x, y, up: DKY, ai: t.ai }, g = swing(o, dt, 6); t.ai = o.ai; t.fire -= dt; if (t.fire <= 0) { t.n = (t.n || 0) + 1; t.fire = (t.n % 3 ? 1 : 3) / k; t.n % 3 ? twShot(o, g, 15, 5, 175, 2, .18) : twShot(o, g, 15, 5, 132, 5, 1.2) } }
  if (q.st === 0) { q.dv = (q.dv ?? 7) - dt; if (q.dv <= 0) { q.dv = 13; if (enemies.length < 6) spawnWave({ k: live.length > 2 ? 'divers' : 'hunters' }) } }
  if (q.st === 1) { q.up = Math.min(1, q.up + dt * 1.6); if (q.up < 1) return; for (const [i, s] of q.g.entries()) { const o = { type: 'twr', x: q.x + s.dx, y: KEEPY(q) + 5, up: 0, ai: s.ai }, g = swing(o, dt, 8); s.ai = o.ai; s.fire -= dt; if (s.fire <= 0) { s.n = (s.n || 0) + 1; s.fire = s.n % 6 ? .12 : 1.6; twShot(o, g, 13, 5, 205) } } q.rg = (q.rg ?? 1.8) - dt; if (q.rg <= 0) { q.rg = 4.4; q.rn = (q.rn || 0) + 1; ring({ type: 'gun', x: q.x, y: KEEPY(q) - 13 }, 11, 100 * DIFF.shot, q.rn * .2, '#ff9f1c') } }
  if (q.st === 2) { const B = q.big, o = { type: 'twr', x: q.x, y: q.y - KDY, up: 0, ai: B.ai }; q.kick = Math.max(0, (q.kick || 0) - dt * 4); B.fire -= dt; if (B.fire > .45) swing(o, dt, 9); B.ai = o.ai; const g = Math.round(B.ai) % 24;
    if (B.fire < .45 && !B.glint) { B.glint = 1; const m = mouth(o.x, o.y, g, 44, 8); burst(m.x, m.y, 7, '#ffe08a', 60); sp('lock', .6) }   // it stops turning and glints before it fires
    if (B.fire <= 0) { B.fire = 2.1; B.glint = 0; q.kick = 1; const m = mouth(o.x, o.y, g, 45, 8), a = Math.atan2(m.y + 8 - o.y, m.x - o.x), d = Math.hypot(F.x - m.x, F.y - m.y); shake = Math.max(shake, .3); sp('batt', .7, .08); fx.push({ k: 'boomS', n: 7, x: m.x, y: m.y, t: 0, life: .26, size: 42 }); const v = 265; ebullets.push({ x: m.x, y: m.y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, r: 7, c: '#ff4d6d', kind: 'heavy', ph: 0, t: 0, fuse: clamp((d - 26) / v, .35, 1.7) }) }
    q.cook = (q.cook || 1) - dt; if (q.cook <= 0) { q.cook = .85; const s = Math.random() < .5 ? -1 : 1; fan({ type: 'fighter', x: q.x + s * 28, y: q.y - KDY + rnd(-16, 17) }, 2, .5, rnd(120, 175)) } }
  q.smk = (q.smk || 0) - dt; if (q.smk <= 0 && q.st) { q.smk = .1; const f = q.fires && q.fires[Math.random() * q.fires.length | 0]; if (f) fx.push({ k: 'smokeD', n: 6, x: q.x + f[0] * GZ, y: q.y + (f[1] - 12) * GZ, vx: rnd(6, 20), vy: -34, t: 0, life: 1, size: rnd(20, 30) }) }
}
