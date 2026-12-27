const R3 = {}, r3ok = k => R3A[k] && R3A[k].complete && R3A[k].naturalWidth > 0;
/* ===== GROUND CREW STRIKE: Orpington gives the order, a gunsight closes on every enemy, then a rocket from the ground for each lock ===== */
const isBig = e => e.type === 'boss' || e.type === 'robot' || e.type === 'mage';
const onScreen = e => !e.dead && e.y > -12 && e.y < H - 60 && e.x > -10 && e.x < W + 10;
function lockPts(e) { if (e.type === 'boss' && window.__NEWBOSS) return shipTargets(e, 7); if (isBig(e)) return [[0, 0]]; return [[0, 0]] }
function bomb() {
  if (!F || F.bombs <= 0 || F.raid || state !== 'play') return;
  F.bombs--; F.inv = Math.max(F.inv, 3.1); if (F.warm) F.warm.bombed = 1;
  F.raid = { t: 0, lk: [], rk: [], seen: new Map(), n: 0, fired: false, gun: 0 }; radio = []; radK = 0; say('Ground crew, fire!', 1.15); haptic([60, 40, 120]);
}
function addLocks() {
  const q = F.raid; for (const e of enemies) if (onScreen(e) && !q.seen.has(e) && !(isBig(e) && e.t < 3)) { q.seen.set(e, 1); for (const [dx, dy] of lockPts(e)) { const a = rnd(0, 6.28), d = rnd(120, 230); q.lk.push({ e, dx, dy, ox: Math.cos(a) * d, oy: Math.sin(a) * d, t: -q.n * .055, r: isBig(e) ? 19 : e.type === 'bomber' ? 46 : e.type === 'gun' ? 35 : Math.max(19, e.r * 1.25), rot: rnd(-2.4, 2.4), on: 0, shots: e.type === 'bomber' ? 4 : e.type === 'gun' ? 2 : 1 }); q.n++ } }
}
const LK_IN = .42;   // how long one sight takes to close
function lkPos(l) { const k = Math.min(1, Math.max(0, l.t / LK_IN)), e = 1 - Math.pow(1 - k, 3); if (!l.e.dead) { l.px = l.e.x + l.dx; l.py = l.e.y + l.dy } return [l.px + l.ox * (1 - e), l.py + l.oy * (1 - e), e] }
function stepRaid(dt) {
  const q = F.raid; q.t += dt; if (q.t > .3 && !q.fired) addLocks();
  for (const l of q.lk) { l.t += dt; if (l.on) l.on += dt; else if (l.t >= LK_IN) { l.on = .001; sp('lock', .5, .03, 1 + .03 * (q.n % 5)) } if (l.e.dead && !l.hit) l.hit = .001; if (l.hit) l.hit += dt }
  const all = q.lk.every(l => l.on || l.hit);
  if (!q.fired && q.t > .75 && (all || q.t > 1.7)) { q.fired = true; let i = 0; const L = q.lk.filter(l => !l.hit).sort((a, b) => b.e.y - a.e.y); for (let s = 0; s < 4; s++) for (const l of L) if (s < l.shots) { q.rk.push({ l, t: -.12 - i * .062, dur: .78 + rnd(-.05, .08), x0: clamp(W / 2 + ((i * 67) % 300) - 150 + rnd(-14, 14), 16, W - 16), sx: rnd(-90, 90), jx: s ? rnd(-26, 26) : 0, jy: s ? rnd(-14, 14) : 0, ro: rnd(0, 8), sm: 0 }); i++ } l_n = i }
  for (const k of q.rk) {
    const t0 = k.t; k.t += dt; if (k.t < 0) continue;
    if (t0 < 0) { sp('launch', .5, .05, rnd(.9, 1.15)); sp('batt', .55, .11, rnd(.92, 1.08)); shake = Math.max(shake, .12); fx.push({ k: 'boomS', n: 7, x: k.x0, y: H - 2, t: 0, life: .3, size: 46 }); for (let j = 0; j < 3; j++) fx.push({ k: 'smokeL', n: 6, x: k.x0 + rnd(-14, 14), y: H - 4, vx: rnd(-26, 26), vy: rnd(-26, -8), t: 0, life: rnd(.7, 1), size: rnd(40, 58) }) }
    const u = Math.min(1, k.t / k.dur), v = .35 * u + .65 * Math.pow(u, 1.9), [tx, ty] = lkPos(k.l), X = tx + k.jx, Y = ty + k.jy, cX = k.x0 + k.sx, cY = Math.min(H * .62, Y + 260), B0 = [k.x0, H + 34];
    const x = (1 - v) * (1 - v) * B0[0] + 2 * v * (1 - v) * cX + v * v * X, y = (1 - v) * (1 - v) * B0[1] + 2 * v * (1 - v) * cY + v * v * Y; const px = k.x ?? x, py = k.y ?? y + 1; if (Math.hypot(x - px, y - py) > .3) k.a = Math.atan2(y - py, x - px); k.x = x; k.y = y;
    k.sm -= Math.hypot(x - px, y - py); while (k.sm <= 0) { k.sm += 7.5; const b = 24 + k.sm; fx.push({ k: 'smokeL', n: 6, x: x - Math.cos(k.a) * b + rnd(-2, 2), y: y - Math.sin(k.a) * b + rnd(-2, 2), vx: rnd(-7, 7), vy: SCR * .5, t: .2, life: rnd(.72, .95), size: rnd(19, 25), under: 0 }) }
    for (const b of ebullets) if (Math.hypot(b.x - x, b.y - y) < 34) { b.gone = true; if (b.kind) popShot(b); else burst(b.x, b.y, 2, '#ffe08a', 60) }
    if (u >= 1) { k.gone = true; k.l.hit = k.l.hit || .001; const e = k.l.e, bs = isBig(e), sz = bs ? 74 : e.type === 'bomber' ? 90 : e.type === 'gun' ? 76 : 58; explode(X, Y, true, sz); shake = Math.max(shake, .3); fx.push({ frames: ['shHit1', 'shHit2'], x: X, y: Y, t: 0, life: .16, size: sz * .9 }); for (const b of ebullets) if (Math.hypot(b.x - X, b.y - Y) < 90) { b.gone = true; popShot(b) }
      if (!e.dead) { if (bs) { e.lx = X; e.ly = Y; hurt(e, e.maxhp * .035, null) } else hurt(e, e.type === 'bomber' ? Math.max(e.maxhp * .3, 1) : e.type === 'gun' ? e.maxhp * .55 : 999, null) } }
  }
  ebullets = ebullets.filter(b => !b.gone); q.rk = q.rk.filter(k => !k.gone); q.lk = q.lk.filter(l => !(l.hit > .22));
  if (q.fired && !q.rk.length && !q.lk.length || q.t > 6) F.raid = null; else if (q.t > 1.8 && !q.lk.length && !q.rk.length) F.raid = null;
}
let l_n = 0;
function drawRaid() {
  const q = F.raid;
  for (const l of q.lk) { if (l.t < 0) continue; const [x, y, e] = lkPos(l), on = l.on > 0, blink = on && l.on < .16, pop = on ? 1 + .34 * Math.max(0, 1 - l.on / .16) : 1, sc = (1 + 2.1 * (1 - e)) * pop, out = l.hit ? Math.max(0, 1 - l.hit / .2) : 1, R = l.r * (l.hit ? 1 + l.hit * 3 : 1);
    cx.save(); cx.globalAlpha = Math.min(1, l.t / .1) * out; cx.translate(x, y);
    const O = R3A[on && !blink ? 'lockO' : 'sightO'], I = R3A[on && !blink ? 'lockI' : 'sightI'], zo = R * 2 * 100 / 69 * sc, zi = R * 2 * 100 / 69 * (on ? .82 : 1.5 - .5 * e) * pop;
    cx.save(); cx.rotate(l.rot * (1 - e) + (on ? 0 : 0)); cx.drawImage(O, -zo / 2, -zo / 2, zo, zo); cx.restore();
    cx.save(); cx.rotate(on ? Math.PI / 4 * Math.max(0, 1 - l.on / .14) : -l.rot * (1 - e) + Math.PI / 4); cx.drawImage(I, -zi / 2, -zi / 2, zi, zi); cx.restore(); cx.restore() }
  for (const k of q.rk) { if (k.t < 0 || k.a === undefined) continue; const u = Math.min(1, k.t / k.dur), im = R3A['rk' + (Math.floor(T * 22 + k.ro) % 8)], z = (.78 + .3 * u) * 52, w = z * 72 / 198; cx.save(); cx.translate(k.x, k.y); cx.rotate(k.a - Math.PI / 2); const f = fxImg('fire', 1 + (Math.floor(T * 20 + k.ro) % 6)); if (sprOk(f)) cx.drawImage(f, -w * .72, -z * .5 - w * 1.02, w * 1.44, w * 1.7); cx.drawImage(im, -w / 2, -z / 2, w, z); cx.restore() }
}
/* ===== THE DREADNOUGHT COMES APART ===== */
const SK = 300 / 887 * 1.0, S0 = [295.5, 443.5];   // his drawing's pixels -> game units, and its centre
const sPt = (e, x, y) => { const c = Math.cos(e.tilt || 0), s = Math.sin(e.tilt || 0), X = (x - S0[0]) * SK, Y = (y - S0[1]) * SK; return { x: e.x + X * c - Y * s, y: e.y + X * s + Y * c } };
const SPOT = { fl: [120, 95], fr: [463, 95], tl: [228, 78], tr: [355, 78], tc: [292, 255], bl: [195, 690], br: [388, 690], e0: [70, 300], e1: [76, 418], e2: [90, 538], e3: [513, 300], e4: [507, 418], e5: [493, 538], a1: [292, 120], a2: [292, 245], a3: [292, 360], a4: [292, 470], h: [292, 461] };
const STG = [['bl', 'br', 'e0', 'e1', 'e2', 'e3', 'e4', 'e5'], ['fl', 'fr', 'tl', 'tr', 'tc', 'a3', 'a1', 'a2'], ['h', 'a4']], AFTER = { a2: 'tc', a4: 'h' };
const ORDR = ['e0', 'e1', 'e2', 'e3', 'e4', 'e5', 'a1', 'a2', 'a3', 'a4', 'h', 'tl', 'tr', 'tc', 'bl', 'br', 'fl', 'fr'];
let pieces = [];
function ship(e) { if (!e.off) { e.off = {}; e.gone = 0; e.lost = [0, 0]; e.tilt = 0; e.kick = 0; e.hw = 62; e.hh = 128; const n = 18; e.steps = Array.from({ length: n }, (_, i) => 1 - (i + 1) * (.8 / n)) } return e }
const sStage = e => { ship(e); for (let i = 0; i < 3; i++) if (STG[i].some(k => !e.off[k])) return i; return 3 };
const canGo = e => { const st = sStage(e); return st > 2 ? [] : STG[st].filter(k => !e.off[k] && !(AFTER[k] && !e.off[AFTER[k]])) };
function shipTargets(e, n) { ship(e); const L = ORDR.filter(k => !e.off[k] && k !== 'a4' && k !== 'a2' && k !== 'fl' && k !== 'fr'), st = sStage(e); let o = [...canGo(e).filter(k => L.includes(k) || k === 'a4' || k === 'a2'), ...L]; o = [...new Set(o)].slice(0, n); if (!o.length) o = ['h', 'a3', 'a2']; return o.map(k => { const q = sPt(e, ...SPOT[k]); return [q.x - e.x, q.y - e.y] }) }
// a round only counts where the ship really is; it remembers where it struck
function shipHit(e, b) { ship(e); const x = (b.x - e.x) / SK + S0[0], y = (b.y - e.y) / SK + S0[1]; const hw = y < 640 ? 175 : 175 * Math.max(.05, 1 - (y - 640) / 240); let on = Math.abs(x - 292) < hw - 30 && y < 700; if (!on) for (const k in SPOT) if (!e.off[k] && Math.hypot(x - SPOT[k][0], y - SPOT[k][1]) < 42) on = true; if (!on) return false; e.lx = b.x; e.ly = b.y; if (sStage(e) === 3 && Math.abs(x - 292) < 60) { b.dmg *= 2; e.core = .12 } return true }
function shipHurt(e) { ship(e); if (e.hp <= 0) return; while (e.steps.length && e.hp / e.maxhp < e.steps[0]) { e.steps.shift(); const c = canGo(e); if (!c.length) break; let b = c[0], bd = 1e9; for (const k of c) { const q = sPt(e, ...SPOT[k]), d = Math.hypot(q.x - (e.lx ?? e.x), (q.y - (e.ly ?? e.y)) * .7); if (d < bd) { bd = d; b = k } } offPart(e, b) } }
function offPart(e, k) {
  const st0 = sStage(e); e.off[k] = T; e.gone++; const q = sPt(e, ...SPOT[k]), i = R3INFO[k + '_dam'], c = sPt(e, i[0] + i[2] / 2, i[1] + i[3] / 2), side = SPOT[k][0] < 280 ? -1 : SPOT[k][0] > 304 ? 1 : 0, cap = k[0] === 'a' || k === 'h';
  if (k[0] === 'e') e.lost[side < 0 ? 0 : 1]++; e.kick = side * .05 || (Math.random() < .5 ? -.035 : .035);
  pieces.push({ k, x: c.x, y: c.y, w: i[2] * SK, h: i[3] * SK, rot: e.tilt, vr: rnd(1.2, 2.6) * (side || (Math.random() < .5 ? -1 : 1)) * (cap ? .7 : 1), vx: side * rnd(34, 62) || rnd(30, 60) * (Math.random() < .5 ? -1 : 1), vy: rnd(-26, 14), t: 0, life: cap ? 1.7 : 1.45, sm: 0, spin: k[0] === 'e', roll: rnd(0, 6) });
  explode(q.x, q.y, true, cap ? 92 : 66); shake = Math.max(shake, cap ? .5 : .3); for (let j = 1; j < (cap ? 4 : 2); j++) later.push({ t: j * .09, f: () => explode(q.x + rnd(-24, 24), q.y + rnd(-18, 18), j % 2 === 0, 48) }); sp(k[0] === 'e' ? 'engDie' : 'crashS', .6, .12); sp('ripp', .5, .15);
  burst(q.x, q.y, 9, cap ? '#c9343a' : '#e0ab6c', 170);
  if (sStage(e) !== st0) { shake = .9; for (let j = 0; j < 5; j++) later.push({ t: .15 + j * .12, f: () => { if (!e.dead) explode(e.x + rnd(-46, 46), e.y + rnd(-80, 60), true, 70) } }); addItem(sStage(e) === 1 ? 'P' : 'H', e.x, e.y + 60) }
}
function stepPieces(dt) { for (const w of pieces) { w.t += dt; const u = Math.min(1, w.t / w.life); w.vy += (SCR - w.vy) * Math.min(1, dt * 1.6); w.x += w.vx * dt; w.y += w.vy * dt; w.rot += w.vr * dt; w.sm -= dt; if (w.sm <= 0 && u < .92) { w.sm = .06; fx.push({ k: 'smokeD', n: 6, x: w.x, y: w.y, vx: rnd(-6, 6), vy: SCR * .6, t: 0, life: .5, size: Math.max(14, Math.min(40, w.w * .8)) * fallK(u) + 4, under: 1 }) } if (u >= 1) { w.gone = true; land(w.x, w.y, Math.max(26, w.w * .62), w.w > 30) } } pieces = pieces.filter(w => !w.gone) }
function drawPieces(under) { for (const w of pieces) { const u = w.t / w.life, k = fallK(u), im = R3A['B_' + w.k + '_dam'] || R3A[w.k]; cx.save(); cx.translate(w.x, w.y); cx.rotate(w.rot); cx.scale(k * (w.half ? 1 : (.55 + .45 * Math.abs(Math.cos(w.t * 3.1)))), k); if (w.half) { shipHalf(w) } else { cx.drawImage(im, -w.w / 2, -w.h / 2, w.w, w.h) } cx.restore(); if (u < .8 && !w.half) { const f = fxImg('fire', 1 + (Math.floor(T * 14 + w.roll) % 6)); if (sprOk(f)) cx.drawImage(f, w.x - 9 * k, w.y - 14 * k, 18 * k, 18 * k) } } }
// everything still bolted on, over the open hull. cx is already at her centre
function shipBody(e, hit, look) {
  const st = sStage(e), D = (im, x, y, w, h) => cx.drawImage(im, (x - S0[0]) * SK, (y - S0[1]) * SK, w * SK, h * SK), part = (k, v) => { const i = R3INFO[k + '_' + v]; D(R3A['B_' + k + '_' + v], ...i) };
  D(R3A['B_hull_' + (e.bail ? 'empty' : st === 0 ? 'clean' : st === 1 ? 'dam' : 'crit')], 0, 0, 592, 887);
  for (let i = 0; i < 6; i++) if (e.off['e' + i]) part('s' + i, 'clean');
  const lit = e.off.h ? .5 + .5 * Math.sin(T * 9) : 0;
  if (e.off.a4) for (const [x, d] of [[230, 1], [354, -1]]) { cx.save(); cx.translate((x - S0[0]) * SK, (462 - S0[1]) * SK); cx.rotate(T * 3.4 * d); const z = 34 * SK; cx.drawImage(R3A.B_gear, -z / 2, -z / 2, z, z); cx.restore() }
  const inSt = STG[Math.min(st, 2)], left = inSt.filter(k => !e.off[k]).length, worn = st > 2 || left <= inSt.length * .62;
  for (const k of ORDR) if (!e.off[k]) part(k, (st > 0 && !STG[2].includes(k)) || STG[st > 2 ? 2 : st].includes(k) && worn ? 'dam' : 'clean');
  if (e.off.h) { const x = (292 - S0[0]) * SK, y = (461 - S0[1]) * SK; cx.save(); cx.globalCompositeOperation = 'lighter'; for (const [r, a] of [[14, .13], [22, .08], [31, .05]]) { cx.globalAlpha = a * (.55 + .45 * lit) * (e.core > 0 ? 2.2 : 1); cx.fillStyle = '#ff9a24'; cx.beginPath(); cx.arc(x, y, r, 0, 7); cx.fill() } cx.restore() }
}
let hitCv = null;
function drawShip(e, fl, hit) {
  ship(e); if (e.sunk) return; cx.save(); cx.translate(e.x + (e.sink ? rnd(-2, 2) : 0), e.y); cx.rotate(e.tilt); shipBody(e, hit); cx.restore();
  if (hit && !e.sink) { const q = { x: e.lx ?? e.x, y: e.ly ?? e.y }; cx.save(); cx.globalAlpha = .55; cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(q.x, q.y - 6, 9, 0, 7); cx.fill(); cx.restore() }   // the flash is where the round struck
  const pf = propF(T); [[70, 300], [76, 418], [90, 538], [513, 300], [507, 418], [493, 538]].forEach((en, i) => { const q = sPt(e, ...en); if (!e.off['e' + i]) { if (sprOk(pf)) drawProp(pf, q.x, q.y, 30) } else { const s = sPt(e, i < 3 ? en[0] + 44 : en[0] - 44, en[1]), fi = fxImg('fire', 1 + (Math.floor(T * 14 + i * 2) % 6)); if (sprOk(fi) && (i * 7 + e.gone) % 3) cx.drawImage(fi, s.x - 10, s.y - 14, 20, 20) } });
  for (const k of ['a1', 'a2', 'tl', 'tr', 'bl', 'br']) if (e.off[k] && T - e.off[k] < 3.2) { const s = sPt(e, ...SPOT[k]), fi = fxImg('fire', 1 + (Math.floor(T * 14 + k.charCodeAt(1)) % 6)); if (sprOk(fi)) cx.drawImage(fi, s.x - 12, s.y - 16, 24, 24) }
}
function updateShip(e, dt) {
  ship(e); e.core = Math.max(0, (e.core || 0) - dt); const st = sStage(e); e.kick *= Math.pow(.02, dt);
  const list = (e.lost[1] - e.lost[0]) * .028; e.list = (e.list || 0) + (list - (e.list || 0)) * Math.min(1, dt * 1.6); e.tilt = e.list + e.kick + (st > 1 ? Math.sin(e.t * 2.1) * .012 : 0);
  if (e.t < 3) { e.y += (176 - e.y) * dt * 1.4; return }
  if (e.sunk) { e.wait = (e.wait || 0) + dt; if (e.wait > 2.3) { e.y = 120; e.x = W / 2; kill(e) } return }
  if (e.sink) { e.sink += dt; e.y += 6 * dt; e.boomT = (e.boomT || 0) - dt; if (e.boomT <= 0) { e.boomT = .13; explode(e.x + rnd(-48, 48), e.y + rnd(-110, 90), true, rnd(60, 100)); shake = Math.max(shake, .4) } if (e.sink > 1.9) { e.sunk = true; breakUp(e); e.y = -9e3; e.gone2 = 1 } return }
  const slow = 1 - .09 * (e.lost[0] + e.lost[1]) / 1.4; e.ph1 = (e.ph1 || 0) + dt * .5 * slow; e.x = W / 2 + Math.sin(e.ph1) * 62 + (e.list || 0) * 160; e.y = 176 + Math.sin(e.t * .9) * 9;
  e.smk = (e.smk || 0) - dt; if (e.smk <= 0) { const L = ORDR.filter(k => e.off[k]); e.smk = L.length ? Math.max(.045, .2 - L.length * .012) : .3; if (L.length) { const k = L[Math.random() * L.length | 0], s = sPt(e, ...(k[0] === 'e' ? [SPOT[k][0] + (SPOT[k][0] < 292 ? 44 : -44), SPOT[k][1]] : SPOT[k])); fx.push({ k: st > 1 || k[0] !== 'e' ? 'smokeD' : 'smokeL', n: 6, x: s.x, y: s.y - 4, vx: rnd(-10, 10), vy: -SCR * .7, t: 0, life: .8, size: rnd(24, 36) }) } }
  // she can only fire what she still has
  const gun = (x, y) => { const q = sPt(e, x, y); fx.push({ frames: ['muzzle1', 'muzzle2', 'muzzle3'], x: q.x, y: q.y + 8, rot: Math.PI, t: 0, life: .12, size: 26 }); return { ...e, x: q.x, y: q.y } };
  e.fire -= dt; if (e.fire <= 0) { e.side = 1 - (e.side || 0); const A = ['bl', 'br'].filter(k => !e.off[k]);
    if (A.length) { e.fire = A.length === 2 ? 1.25 : 1.7; const k = A[e.side % A.length]; forceKind = 'heavy'; fan(gun(k === 'bl' ? 160 : 424, 735), 5, .9, 185); forceKind = null; if ((e.t | 0) % 3 === 0 && !e.off.tc) ring(gun(292, 200), 14, 110, e.t, '#ff9f1c') }
    else if (!e.off.tc) { e.fire = 1.5; ring(gun(292, 205), 14, 118, e.t, '#ff9f1c') }
    else if (st < 3) { e.fire = 1.5; fan(gun(292, 660), 3, .5, 160) }
    else { e.fire = 1.35; const q = sPt(e, 292, 461); for (let i = 0; i < 5; i++) shoot({ ...e, x: q.x, y: q.y }, Math.PI / 2 + rnd(-.9, .9), rnd(90, 140)) } }
}
function sinkShip(e) { if (e.sink) return; e.hp = 1; e.sink = .001; ebullets = []; for (const k of canGo(e)) offPart(e, k); sp('bossDie', .8); later.push({ t: .7, f: () => { const q = sPt(e, 292, 640); e.bail = 1; chute(q.x, q.y, F.st.c[0], false) } }) }
// broken in two: each half swings away and goes down on its own
const JAG = [[-10, 402], [96, 402], [118, 416], [140, 398], [166, 420], [190, 404], [214, 424], [240, 402], [262, 420], [290, 400], [312, 424], [340, 404], [366, 422], [392, 400], [418, 418], [446, 402], [470, 414], [602, 402]];
function shipHalf(w) { cx.beginPath(); JAG.forEach(([x, y], i) => { const X = (x - S0[0]) * SK, Y = (y - S0[1]) * SK - w.oy; i ? cx.lineTo(X, Y) : cx.moveTo(X, Y) }); const far = w.half < 0 ? -200 : 200; cx.lineTo(120, far); cx.lineTo(-120, far); cx.closePath(); cx.save(); cx.clip(); cx.translate(0, -w.oy); shipBody(w.e); cx.restore() }
function breakUp(e) { for (const h of [-1, 1]) { const oy = h * 62, c = { x: e.x - Math.sin(e.tilt) * oy, y: e.y + Math.cos(e.tilt) * oy }; pieces.push({ half: h, e, oy, x: c.x, y: c.y, w: 70, h: 120, rot: e.tilt, vr: h * -.42, vx: h * 16, vy: h * 30, t: 0, life: 3.1, sm: 0, roll: 1 }) } for (let i = 0; i < 9; i++) later.push({ t: i * .16, f: () => { const w = pieces.find(p => p.half === (i % 2 ? 1 : -1)); if (w) explode(w.x + rnd(-26, 26), w.y + rnd(-34, 34), i % 3 === 0, rnd(44, 76)) } }) }
