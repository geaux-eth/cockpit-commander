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
function wpTake(k) { F.wp = { k, t: 0, tick: 0, a: 0, path: [], seed: 0 }; F.wpT = 36; flash = Math.max(flash, .22); shake = Math.max(shake, .35); haptic([40, 30, 90]); if (k === 'ray' || k === 'fire') wpPlay(k); if (k === 'zap') wpPlay('zhum') }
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
  if (w.t > WPN[w.k] || F.ended) { F.wp = null; F.fireT = .12; if (F.wpTest) F.wpT = 1.4; if (w.k === 'fire' || w.k === 'ray' || w.k === 'zap') wpHush(); return }
  if (w.k === 'fire') { const h = w.hx || (w.hx = Array(24).fill(F.x)); w.ht = (w.ht || 0) + dt; while (w.ht > .024) { w.ht -= .024; h.pop(); h.unshift(F.x) } h[0] = F.x }   // where the nozzle has been: the fire bends after it
  if (w.k === 'ray') {
    if (w.t < .5) { if (Math.random() < dt * 60) { const a = rnd(0, 6.28), d = rnd(40, 80); parts.push({ x: F.x + Math.cos(a) * d, y: y0 + Math.sin(a) * d, vx: -Math.cos(a) * d * 3.4, vy: -Math.sin(a) * d * 3.4, life: .28, t: 0, r: 2.6, c: '#9af3f0' }) } return }
    if (!w.on) { w.on = 1; shake = Math.max(shake, .8); flash = Math.max(flash, .5); haptic([120]) } shake = Math.max(shake, .22); F.kick = .1 + .05 * Math.sin(T * 60);
    const R = rayR(w); eatFire(b => b.y < y0 && Math.abs(b.x - F.x) < R + 5);
    if (w.tick <= 0) { w.tick = .07; for (const e of alive1()) { if (e.y > y0 + 10) continue; if (isBig(e)) { for (let y = y0 - 10; y > -10; y -= 12) if (wpHit(e, F.x, y, base * 5.4 * .07) || wpHit(e, F.x - R * .7, y, base * 5.4 * .07) || wpHit(e, F.x + R * .7, y, base * 5.4 * .07)) { wpSpark(F.x + rnd(-R, R), y, 52, 1); break } } else if (Math.abs(e.x - F.x) < R + (e.hw || e.r) * .8) { hurt(e, base * 5.4 * .07, p.type); wpSpark(clamp(e.x, F.x - R, F.x + R), e.y + rnd(-.5, .5) * e.r, 34) } } }
  } else if (w.k === 'zap') {
    if (w.tick > 0) return; w.tick = .1; w.seed = Math.random() * 999; w.path = []; let x = F.x, y = y0; const L = [];
    for (const e of alive1()) if (isBig(e)) lockPts(e).slice(0, 5).forEach(([dx, dy]) => L.push({ e, x: e.x + dx, y: e.y + dy })); else L.push({ e, x: e.x, y: e.y });
    for (let i = 0; i < 7; i++) { let b = null, bd = i ? 190 : 520; for (const q of L) { if (q.used || (!i && q.y > F.y)) continue; const d = Math.hypot(q.x - x, q.y - y); if (d < bd) { bd = d; b = q } } if (!b) break; b.used = 1; w.path.push({ x0: x, y0: y, x: b.x, y: b.y }); x = b.x; y = b.y }
    if (w.path.length) { sp(['zap1', 'zap2', 'zap3'], .5, .16); shake = Math.max(shake, .1); const bosses = w.path.length; for (const q of w.path) { const o = L.find(l => l.x === q.x && l.y === q.y), e = o.e; if (e.dead) continue; if (e.q) { if (!e.q.set) continue; if (!fortHit(e, { x: q.x, y: q.y })) e.part = 'k'; hurt(e, base * .13, p.type) } else if (isBig(e)) { if (isShip(e)) shipHit(e, { x: q.x, y: q.y }); hurt(e, base * .13, p.type) } else hurt(e, Math.min(base * .34, e.maxhp * .3), p.type); if (Math.random() < .5) wpSpark(q.x, q.y, 30, 1) } }
  } else if (w.k === 'ball') {
    if (w.tick > 0) return; w.tick = .56; F.kick = .3; shake = Math.max(shake, .42); haptic([50]); if (!sp('bigshell', .85, 0)) sfx.boom(); wballs.push({ x: F.x, y: y0 - 20, vy: -330, t: 0, sm: 0, sd: rnd(0, 9), hit: new Set(), d: base * 1.5, src: p.type }); fx.push({ k: 'boomS', n: 7, x: F.x, y: y0 - 12, t: 0, life: .3, size: 96 }); for (const q of [-1, 1]) fx.push({ k: 'smokeL', n: 6, x: F.x + q * 24, y: y0 + 2, t: 0, life: .5, size: 34 });
  } else if (w.k === 'spin') {
    if (w.tick > 0) return; w.tick = .075; w.a += .2; shake = Math.max(shake, .08); if (!sp('saw', .34, .15)) sfx.shot(p); for (let i = 0; i < 8; i++) { const cc = i > 3, a = (cc ? -w.a * .8 : w.a) + i * Math.PI / 2, v = cc ? 360 : 440; bullets.push({ x: F.x + Math.sin(a) * 26, y: F.y - Math.cos(a) * 26, vx: Math.sin(a) * v, vy: -Math.cos(a) * v, dmg: base * .09, src: p.type, r: 11, orb: cc ? 2 : 1, a: rnd(0, 6) }) }
  } else if (w.k === 'horn') {
    if (w.tick > 0) return; w.tick = .5; F.kick = .12; shake = Math.max(shake, .24); sp('horn', .75); wwaves.push({ x: F.x, y: F.y + 4, sd: rnd(0, 99), R: 34, hit: new Set(), d: base * 1.15, src: p.type });
  } else if (w.k === 'fire') {
    const n = Math.max(1, Math.round(dt * 95)); for (let i = 0; i < n; i++) { const a = rnd(-.2, .2) + (F.bank || 0) * .1; wflame.push({ x: F.x + rnd(-3, 3), y: y0 + rnd(-6, 2), vx: Math.sin(a) * 470, vy: -Math.cos(a) * rnd(430, 520), t: rnd(0, .03), L: rnd(.5, .66), z: rnd(.8, 1.25) }) }
    eatFire(b => { const up = y0 - b.y; return up > -4 && up < 330 && Math.abs(b.x - fireX(w, up)) < fireW(up) });
    if (w.tick <= 0) { w.tick = .08; shake = Math.max(shake, .08); for (const e of alive1()) { if (isBig(e)) { for (let u = 10; u < 335; u += 16) { const q = fireX(w, u) + rnd(-.7, .7) * fireW(u); if (wpHit(e, q, y0 - u, base * 4.2 * .08)) { wpSpark(q, y0 - u, 40); break } } } else { const up = y0 - e.y; if (up > -e.r && up < 335 + e.r && Math.abs(e.x - fireX(w, up)) < fireW(up) + (e.hw || e.r) * .7) { hurt(e, base * 3.4 * .08, p.type); if (Math.random() < .3) fx.push({ k: 'boomS', n: 7, x: e.x + rnd(-1, 1) * e.r, y: e.y + rnd(-1, 1) * e.r, t: 0, life: .24, size: 30 }) } } } }
  }
}
const fireW = up => 8 + 74 * Math.pow(clamp(up / 340, 0, 1), .75), fireX = (w, up) => { const u = clamp(up / 340, 0, 1) * 23, i = Math.min(22, u | 0), h = w.hx || [F.x, F.x]; return h[i] + ((h[i + 1] ?? h[i]) - h[i]) * (u - i) };
const rayR = w => { const g = Math.min(1, (w.t - .5) / .09), out = Math.min(1, (WPN.ray - w.t) / .22); return 27 * Math.max(0, g) * Math.max(0, out) * (1 + .06 * Math.sin(T * 38)) };
// the giant shells: punch straight through anything small and go off against a boss
function stepBalls(dt) {
  for (const b of wballs) {
    b.t += dt; b.vy = Math.max(-820, b.vy - 1100 * dt); b.y += b.vy * dt; b.sm -= dt; if (b.sm <= 0) { b.sm = .035; fx.push({ k: 'smokeL', n: 6, x: b.x + rnd(-5, 5), y: b.y + 62, t: 0, life: .42, size: rnd(20, 30) }) }
    for (const e of alive1()) { if (b.hit.has(e)) continue; if (isBig(e)) { let h = false; for (const dy of [-34, -14]) for (const dx of [0, -14, 14]) if (!h && wpHit(e, b.x + dx, b.y + dy, b.d * 5)) h = true; if (h) { b.gone = true; sp('boomB', .8, .1); explode(b.x, b.y - 24, true, 128); for (let i = 0; i < 3; i++) explode(b.x + rnd(-34, 34), b.y - 24 + rnd(-30, 30), false, 60); shake = Math.max(shake, .6); break } } else if (Math.abs(e.x - b.x) < 19 + (e.hw || e.r) * .85 && Math.abs(e.y - b.y) < 40 + e.r * .8) { b.hit.add(e); hurt(e, b.d * 2.8, b.src); sp('hitBig', .5, .06); explode(e.x, e.y, false, 62); shake = Math.max(shake, .2) } }
    eatFire(q => Math.abs(q.x - b.x) < 24 && Math.abs(q.y - b.y) < 46);
  }
  wballs = wballs.filter(b => !b.gone && b.y > -90);
}
function stepWaves(dt) {
  for (const v of wwaves) { v.R += 470 * dt; for (const e of alive1()) { if (v.hit.has(e)) continue; const dx = e.x - v.x, dy = v.y - e.y, d = Math.hypot(dx, dy), big = isBig(e); if (dy > 0 && Math.abs(Math.atan2(dx, dy)) < WAVE_A + e.r / Math.max(60, d) && Math.abs(d - v.R) < 16 + (big ? 60 : e.r * .7)) { if (big) { let n = 0; for (const a of [-.45, -.22, 0, .22, .45]) if (wpHit(e, v.x + Math.sin(a) * v.R, v.y - Math.cos(a) * v.R, v.d * .8)) { n++; wpSpark(v.x + Math.sin(a) * v.R, v.y - Math.cos(a) * v.R, 40) } if (n) v.hit.add(e) } else { v.hit.add(e); hurt(e, v.d * 1.5, v.src); wpSpark(e.x, e.y, 38, 2) } } }
    eatFire(b => { const dx = b.x - v.x, dy = v.y - b.y; return dy > 0 && Math.abs(Math.hypot(dx, dy) - v.R) < 15 && Math.abs(Math.atan2(dx, dy)) < WAVE_A }) }
  wwaves = wwaves.filter(v => v.y - v.R > -90);
}
const WAVE_A = .78;
function stepFlame(dt) { for (const q of wflame) { q.t += dt; q.x += q.vx * dt; q.y += q.vy * dt; const s = 1 - 1.25 * dt; q.vx *= s; q.vy *= s } wflame = wflame.filter(q => q.t < q.L) }

/* ----- how they look ----- */
function drawWpDim() { const w = F.wp; if (!w || (w.k !== 'ray' && w.k !== 'zap')) return; const a = Math.min(1, w.t / .3, (WPN[w.k] - w.t) / .3) * (w.k === 'ray' ? .42 : .3); cx.fillStyle = `rgba(18,20,46,${Math.max(0, a)})`; cx.fillRect(-20, -20, W + 40, H + 40) }
/* The fire, the ray's muzzle, the shock blast and the shells' tails are drawn on the graphics chip: noise torn by the way it moves, then cut into flat bands of color with one ink line, so it's drawn like the rest of the game */
const FXS = `#version 300 es
precision highp float; uniform sampler2D N; uniform vec2 R, P; uniform float T, K, G, Q, H[24]; uniform int M; uniform vec4 A[6]; in vec2 uv; out vec4 o;
float n(vec2 p) { return texture(N, p / 256.).r; }
float n2(vec2 p) { return texture(N, p / 256. + .37).g; }
vec4 cut(float v, float w, float ln, vec3 k, vec3 a, vec3 b, vec3 c, vec3 d, vec3 t) { float l = ln * Q * w, s = w * .75; vec3 q = k; q = mix(q, a, smoothstep(-s, s, v)); q = mix(q, b, smoothstep(t.x - s, t.x + s, v)); q = mix(q, c, smoothstep(t.y - s, t.y + s, v)); q = mix(q, d, smoothstep(t.z - s, t.z + s, v)); return vec4(q, 1.) * smoothstep(-l - s, -l + s, v); }
float hist(float u) { float f = clamp(u, 0., 1.) * 22.99; int i = int(f); return mix(H[i], H[i + 1], fract(f)); }
void main() {
  vec2 p = vec2(uv.x, 1. - uv.y) * R; o = vec4(0.);
  if (M == 0) {   // fire: a jet that stays tight at the nozzle, then rolls, tears and breaks off in tongues
    float h = P.y - p.y; if (h < -9. || h > 372.) discard; float u = max(h, 0.) / 340., w = 7. + 80. * pow(u, .72), dx = p.x - hist(u), ax = abs(dx);
    dx += (n(vec2(dx * .55, h * .5 - T * 210.)) - .5) * w * 1.15 + (n2(vec2(dx * 1.3, h * 1.1 - T * 330.)) - .5) * w * .5;
    float a = n(vec2(dx * .8 + 40., h * .62 - T * 300.)), b = n2(vec2(dx * 1.7, h * 1.25 - T * 420.)), r = 1. - abs(2. * a - 1.), f = a * .5 + b * .28 + r * .22;
    float v = 1.08 - abs(dx) / w - .1 + (f - .5) * (.35 + 2.1 * u) - smoothstep(.42, 1.06, u) * 1.12 - smoothstep(.93, 1.08, u) * 2. - smoothstep(1.05, 1.7, ax / w) * 1.6; v = min(v, (h + 7.) * .16); v = min(v, (K - h) * .022 + (f - .5) * .8);
    float g = min(fwidth(v), .09) + 1e-4; o = cut(v, g, mix(2.4, 1.1, smoothstep(.3, .9, u)), vec3(.2, .06, .03), vec3(.80, .21, .07), vec3(.95, .46, .1), vec3(1., .73, .2), vec3(1., .96, .78), vec3(.2, .47, .86));
  } else if (M == 1) {   // the ray's mouth: plasma peeling off the nose and blown back past the wings, like water off a hose
    vec2 q = p - P; float x = abs(q.x), sd = q.x < 0. ? 37. : 0.; if (x > 120. || q.y > 120. || q.y < -90.) discard;
    float a = n(vec2(x * 1.15 - T * 400., q.y * 1.5 + sd)), b = n2(vec2(x * 2.4 - T * 620., q.y * 2.6 + sd * 2.)), f = a * .62 + b * .38;
    float y = x * x / 58. - 3., d = q.y - y + (a - .5) * 26. * smoothstep(4., 60., x), w = 15. * (1. - x / 125.) + 1.5;
    float v = (1. - abs(d) / w) * 1.05 + (f - .5) * (.7 + x * .022) - smoothstep(34., 104., x) * 1.05;
    float c = 1.25 - length(vec2(q.x * .92, (q.y + 9.) * .62)) / (21. + 5. * sin(T * 47.)) + (f - .5) * .55; v = max(v, c); v = v * G - (1. - G) * .6;
    float g = min(fwidth(v), .1) + 1e-4; o = cut(v, g, 2. * smoothstep(-26., -8., q.y), vec3(.05, .16, .22), vec3(.09, .5, .6), vec3(.2, .77, .83), vec3(.66, .97, .95), vec3(1.), vec3(.2, .45, .72)); o *= smoothstep(-40., -16., q.y);
  } else if (M == 2) {   // the shock horn: a wall of pressure with torn air dragging behind it
    for (int i = 0; i < 6; i++) { vec4 W = A[i]; if (W.w <= 0.) continue; vec2 q = p - W.xy; float d = length(q), a = atan(q.x, -q.y), s = fract(W.w) * 97.; if (abs(a) > 1.25) continue;
      // one hard white edge that leads, then dust and air ripped straight back from it in streaks
      float e = 1. - smoothstep(.62, .98, abs(a) + (n(vec2(d * .4, s * 9.)) - .5) * .22), al = min(1., floor(W.w) / 100.), L = 40. + W.z * .34;
      float k = n(vec2(a * 900. + s, d * .1 - W.z * .16)), k2 = n2(vec2(a * 2100. + s, d * .16 - W.z * .3)), kk = k * .55 + k2 * .45, r = W.z + (n2(vec2(a * 620. + s, T * 40.)) - .5) * 7., t = (r - d) / L; if (t < -.1 || t > 1.) continue;
      float v = 1. - t * 1.5 + (kk - .5) * 3.1 * smoothstep(.02, .3, t) - (1. - e) * 1.8; v = min(v, (r - d) * .22);
      float g = min(fwidth(v), .2) + 1e-4; vec4 c = cut(v, g, t < .1 ? 2.6 : 0., vec3(.2, .15, .13), vec3(.80, .66, .45), vec3(.93, .83, .63), vec3(1., .96, .86), vec3(1.), vec3(.3, .62, .88)); c *= mix(1., .35, smoothstep(.1, .8, t)) * al; o = c + o * (1. - c.a);
      float r2 = W.z + 13. + W.z * .03, v2 = 1.6 - abs(d - r2) * .9 - (1. - e) * 3.; c = vec4(1.) * clamp(v2, 0., 1.) * .5 * al; o = c + o * (1. - c.a); }
  } else {   // a giant shell's tail
    for (int i = 0; i < 6; i++) { vec4 W = A[i]; if (W.z <= 0.) continue; vec2 q = p - W.xy; float h = q.y, u = h / W.z; if (u < -.05 || u > 1.1 || abs(q.x) > 40.) continue;
      float a = n(vec2(q.x * 1.3 + W.w * 20., h * .7 - T * 520.)), b = n2(vec2(q.x * 2.6, h * 1.4 - T * 700.)), f = a * .6 + b * .4, w = 16. * pow(1. - clamp(u, 0., 1.), .6) + 2., v = 1. - abs(q.x + (a - .5) * 16. * u) / w + (f - .5) * (.4 + 1.8 * u) - smoothstep(.4, 1., u) * .9; v = min(v, (h + 3.) * .2);
      float g = min(fwidth(v), .1) + 1e-4; vec4 c = cut(v, g, 2., vec3(.2, .06, .03), vec3(.80, .21, .07), vec3(.95, .46, .1), vec3(1., .73, .2), vec3(1., .96, .78), vec3(.2, .45, .72)); o = c + o * (1. - c.a); }
  }
}`;
let GF; function fxGL() {
  if (GF !== undefined) return GF; GF = null;
  try {
    const c = document.createElement('canvas'), g = c.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: false, depth: false }); if (!g) return GF;
    const sh = (t, q) => { const o = g.createShader(t); g.shaderSource(o, q); g.compileShader(o); if (!g.getShaderParameter(o, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(o)); return o };
    const pr = g.createProgram(); g.attachShader(pr, sh(g.VERTEX_SHADER, `#version 300 es
in vec2 a; out vec2 uv; void main() { uv = a * .5 + .5; gl_Position = vec4(a, 0., 1.); }`)); g.attachShader(pr, sh(g.FRAGMENT_SHADER, FXS)); g.linkProgram(pr); if (!g.getProgramParameter(pr, g.LINK_STATUS)) throw new Error(g.getProgramInfoLog(pr)); g.useProgram(pr);
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); const al = g.getAttribLocation(pr, 'a'); g.enableVertexAttribArray(al); g.vertexAttribPointer(al, 2, g.FLOAT, false, 0, 0);
    // cloud noise that repeats without a seam, stretched so it uses its whole range
    const Z = 256, px = new Uint8Array(Z * Z * 4); let sd = 7; const rn = () => (sd = (sd * 16807) % 2147483647) / 2147483647; for (const ch of [0, 1]) { const f = new Float32Array(Z * Z); let am = 1; for (const q of [8, 16, 32, 64]) { const v = Float32Array.from({ length: q * q }, rn), sc = q / Z; for (let y = 0; y < Z; y++) for (let x = 0; x < Z; x++) { const X = x * sc, Y = y * sc, i = X | 0, j = Y | 0, s = t => t * t * (3 - 2 * t), u = s(X - i), w = s(Y - j), i1 = (i + 1) % q, j1 = (j + 1) % q; f[y * Z + x] += am * ((v[j * q + i] * (1 - u) + v[j * q + i1] * u) * (1 - w) + (v[j1 * q + i] * (1 - u) + v[j1 * q + i1] * u) * w) } am *= .52 } let a = 9, b = 0; for (const v of f) { a = Math.min(a, v); b = Math.max(b, v) } for (let i = 0; i < f.length; i++) px[i * 4 + ch] = 255 * clamp(((f[i] - a) / (b - a) - .5) * 1.5 + .5, 0, 1) }
    g.bindTexture(g.TEXTURE_2D, g.createTexture()); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, Z, Z, 0, g.RGBA, g.UNSIGNED_BYTE, px); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MIN_FILTER, g.LINEAR); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MAG_FILTER, g.LINEAR);
    g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); const U = {}; for (const k of ['R', 'P', 'T', 'K', 'G', 'Q', 'H', 'M', 'A']) U[k] = g.getUniformLocation(pr, k); c.addEventListener('webglcontextlost', () => { GF = undefined }); GF = { c, g, U }
  } catch (e) { console.warn('fx', e); GF = null } return GF
}
// passes: [[kind, {P, K, G, H, A}], ...] drawn together and laid over the game once
function fxDraw(L) {
  const f = fxGL(); if (!f) return false; const { c, g, U } = f, q = Math.min(1.6, Math.max(1, cx.getTransform().a || 1)), w = Math.round(W * q), h = Math.round(H * q); if (c.width !== w || c.height !== h) { c.width = w; c.height = h } g.viewport(0, 0, w, h); g.disable(g.SCISSOR_TEST); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT); g.uniform2f(U.R, W, H); g.uniform1f(U.T, T % 512); g.uniform1f(U.Q, q);
  // only the part of the screen each one touches gets worked out, so a phone keeps up
  const box = (x0, y0, x1, y1) => { const X = Math.max(0, Math.floor(x0 * q)), Y = Math.max(0, Math.floor((H - y1) * q)); g.enable(g.SCISSOR_TEST); g.scissor(X, Y, Math.max(1, Math.ceil(x1 * q) - X), Math.max(1, Math.ceil((H - y0) * q) - Y)) };
  for (const [m, o] of L) { if (m === 0) box(Math.min(...o.H) - 150, o.P[1] - 375, Math.max(...o.H) + 150, o.P[1] + 10); else if (m === 1) box(o.P[0] - 122, o.P[1] - 92, o.P[0] + 122, o.P[1] + 122); else g.disable(g.SCISSOR_TEST); g.uniform1i(U.M, m); if (o.P) g.uniform2f(U.P, o.P[0], o.P[1]); g.uniform1f(U.K, o.K || 0); g.uniform1f(U.G, o.G || 0); if (o.H) g.uniform1fv(U.H, o.H); if (o.A) { const a = new Float32Array(24); o.A.slice(0, 6).forEach((v, i) => a.set(v, i * 4)); g.uniform4fv(U.A, a) } g.drawArrays(g.TRIANGLES, 0, 3) }
  cx.drawImage(c, 0, 0, W, H); return true
}
// the plane itself glows while it holds the ray or the lightning: its own shape, never a ring round it
const wpCoat = () => { const w = F.wp; if (!w || state === 'dead') return null; const k = w.k === 'zap' ? 'zap' : w.k === 'ray' ? 'ray' : 0; return k ? { glow: k, age: w.t, left: 9, on: Math.min(1, w.t / .25, (WPN[w.k] - w.t) / .25) } : null };
function drawRay(w) {
  const x = F.x, y0 = noseY(), R = rayR(w);
  if (w.t < .5) { const k = w.t / .5; cx.strokeStyle = `rgba(159,243,240,${.25 + .5 * k})`; cx.lineWidth = 1 + 1.6 * k * Math.random(); cx.beginPath(); cx.moveTo(x, y0); cx.lineTo(x, -10); cx.stroke(); return }
  if (R < .5) return; const edge = (k, j) => { cx.beginPath(); const N = 30; for (let s = -1; s < 2; s += 2) for (let i = 0; i <= N; i++) { const u = s < 0 ? i / N : 1 - i / N, up = u * (y0 + 34), y = y0 + 6 - up, wv = Math.sin(y * .055 + T * 46 + s) * .5 + Math.sin(y * .13 + T * 71 - s * 2) * .5, m = Math.min(1, up / 58), q = (.3 + .7 * m * m * (3 - 2 * m)) * (R * k + wv * j); cx.lineTo(x + s * q, y) } cx.closePath() };
  cx.fillStyle = 'rgba(56,198,207,.22)'; edge(1.75, 5); cx.fill(); edge(1, 3); cx.fillStyle = '#22a5b4'; cx.fill(); cx.lineWidth = 3; cx.lineJoin = 'round'; cx.strokeStyle = '#12303a'; cx.stroke(); edge(.76, 3.4); cx.fillStyle = '#7fe9e8'; cx.fill(); edge(.42, 2.6); cx.fillStyle = '#ffffff'; cx.fill();
  cx.save(); edge(1, 3); cx.clip(); cx.lineWidth = 4.5; cx.strokeStyle = 'rgba(214,255,253,.85)'; for (let i = 0; i < 9; i++) { const y = y0 - ((T * 900 + i * 82) % (y0 + 60)); cx.beginPath(); cx.moveTo(x - R * 1.1, y + 15); cx.quadraticCurveTo(x, y - 15, x + R * 1.1, y + 15); cx.stroke() } cx.restore();
}
function boltPts(x0, y0, x1, y1, seed, j) { const d = Math.hypot(x1 - x0, y1 - y0), n = Math.max(3, Math.round(d / 17)), nx = -(y1 - y0) / (d || 1), ny = (x1 - x0) / (d || 1), P = [[x0, y0]]; for (let i = 1; i < n; i++) { const v = Math.sin((seed + i) * 127.1) * 43758.5, o = (v - Math.floor(v) - .5) * 2 * j * Math.sin(i / n * Math.PI) ** .5; P.push([x0 + (x1 - x0) * i / n + nx * o, y0 + (y1 - y0) * i / n + ny * o]) } P.push([x1, y1]); return P }
function drawBolt(P, z) { for (const [w, c] of [[z * 2.9, 'rgba(143,107,255,.28)'], [z * 1.5, '#2a1c55'], [z * .95, '#a88cff'], [z * .42, '#ffffff']]) { cx.lineWidth = w; cx.strokeStyle = c; cx.lineJoin = 'miter'; cx.lineCap = 'round'; cx.beginPath(); P.forEach(([x, y], i) => i ? cx.lineTo(x, y) : cx.moveTo(x, y)); cx.stroke() } cx.lineCap = 'butt' }
function drawZap(w) {
  const sd = Math.floor(T * 26) + (w.seed | 0); w.path.forEach((q, i) => { if (i === 0) q.x0 = F.x, q.y0 = noseY() + 14; drawBolt(boltPts(q.x0, q.y0, q.x, q.y, sd + i * 31, 15), 7.5 - Math.min(3, i * .6)); drawBolt(boltPts(q.x0, q.y0, q.x, q.y, sd + i * 57 + 9, 26), 2.6); for (let k = 0; k < 2; k++) { const v = Math.sin((sd + i * 13 + k * 5) * 91.3) * 9999, a = (v - Math.floor(v)) * 6.28; drawBolt(boltPts(q.x, q.y, q.x + Math.cos(a) * 27, q.y + Math.sin(a) * 27, sd + k * 7, 7), 2.6) } });
}
// 64 points round the edge of the aircraft you're flying, read off its own drawing once
const RIMS = {}; function rimOf(ty) { const B = BODY[ty], im = SPR[B.set].clean; if (RIMS[ty] || !sprOk(im)) return RIMS[ty]; try { const k = B.len ? B.len / B.fh : B.span / B.fw, w = im.naturalWidth, h = im.naturalHeight, c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, w, h).data, L = []; for (let i = 0; i < 64; i++) { const a = i / 64 * Math.PI * 2; let r = Math.hypot(w, h) / 2; for (; r > 4; r--) { const X = Math.round(w / 2 + Math.cos(a) * r), Y = Math.round(h / 2 + Math.sin(a) * r); if (X >= 0 && Y >= 0 && X < w && Y < h && d[(Y * w + X) * 4 + 3] > 120) break } L.push([Math.cos(a) * r * k, Math.sin(a) * r * k]) } RIMS[ty] = L } catch (e) { RIMS[ty] = null } return RIMS[ty] }
// lightning held back: little arcs crawl along the edges of the plane and sparks jump off it
function drawCharge() {
  const w = F.wp; if (!w || w.k !== 'zap' || state === 'dead') return; const L = rimOf(cur().p.type); if (!L) return; const on = Math.min(1, w.t / .3, (WPN.zap - w.t) / .3), fr = Math.floor(T * 17), rn = i => { const v = Math.sin((fr * 7.13 + i) * 78.233) * 43758.5; return v - Math.floor(v) };
  cx.save(); cx.translate(F.x, F.y + (F.kick || 0) * 46);
  for (let i = 0; i < 5 * on; i++) { const a = Math.floor(rn(i) * 64), n = 5 + Math.floor(rn(i + 9) * 7), P = []; for (let k = 0; k <= n; k += 1) { const [x, y] = L[(a + k) % 64], o = 1 + (k && k < n ? 2 + rn(i * 13 + k) * 7 : 0), r = Math.hypot(x, y) || 1; P.push([x * (1 + o / r), y * (1 + o / r)]) } drawBolt(P, 1.5 + rn(i + 3) * 1.1) }
  for (let i = 0; i < 9 * on; i++) { const [x, y] = L[Math.floor(rn(i + 40) * 64)], r = Math.hypot(x, y) || 1, d = 5 + rn(i + 60) * 17, l = 3 + rn(i + 80) * 6, nx = x / r, ny = y / r; cx.lineCap = 'round'; for (const [q, c] of [[3.6, '#2a1c55'], [2.2, '#c9b8ff'], [1, '#ffffff']]) { cx.lineWidth = q; cx.strokeStyle = c; cx.beginPath(); cx.moveTo(x + nx * d, y + ny * d); cx.lineTo(x + nx * (d + l), y + ny * (d + l)); cx.stroke() } }
  cx.lineCap = 'butt'; cx.restore();
}
function drawShells() { const im = SPR.fx.wshell; if (!sprOk(im)) return; const n = im.naturalWidth / 12, h = im.naturalHeight; for (const b of wballs) { const f = Math.floor(b.t * 26 + b.sd) % 12, H2 = 92, W2 = H2 * n / h; cx.drawImage(im, f * n, 0, n, h, b.x - W2 / 2, b.y - H2 / 2, W2, H2) } }
// the air itself bends where the blast passes: that slice of the picture is drawn again a little bigger
let bendC = null; function drawBend(v) { try { const m = cx.getTransform(), k = m.a, cv = cx.canvas, r1 = v.R + 6, r0 = Math.max(0, v.R - 40 - v.R * .12), x0 = Math.max(0, v.x - r1), x1 = Math.min(W, v.x + r1), y0 = Math.max(0, v.y - r1), y1 = Math.min(H, v.y - r0 * .55); if (x1 - x0 < 4 || y1 - y0 < 4) return; bendC = bendC || document.createElement('canvas'); const w = Math.ceil((x1 - x0) * k), h = Math.ceil((y1 - y0) * k); if (bendC.width < w) bendC.width = w; if (bendC.height < h) bendC.height = h; const b = bendC.getContext('2d'); b.globalCompositeOperation = 'copy'; b.drawImage(cv, x0 * k + m.e, y0 * k + m.f, w, h, 0, 0, w, h);
  for (const [z, q, u] of [[1.02, .96, 0], [1.045, .86, .18], [1.07, .74, .34]]) { const A = WAVE_A * q, ro = r1 - (r1 - r0) * u * .5, ri = r0 + (r1 - r0) * u * .5; cx.save(); cx.beginPath(); cx.arc(v.x, v.y, ro, -Math.PI / 2 - A, -Math.PI / 2 + A); cx.arc(v.x, v.y, ri, -Math.PI / 2 + A, -Math.PI / 2 - A, true); cx.closePath(); cx.clip(); cx.translate(v.x, v.y); cx.scale(z, z); cx.translate(-v.x, -v.y); cx.drawImage(bendC, 0, 0, w, h, x0, y0, x1 - x0, y1 - y0); cx.restore() } } catch (e) {} }
// saw blades: gold ones turn one way, cold steel ones the other, each dragging a streak
const sawS = {}; function sawPic(k) { if (sawS[k]) return sawS[k]; const c = document.createElement('canvas'); c.width = 60; c.height = 150; const g = c.getContext('2d'); for (const [w, l, q] of k > 1 ? [[24, 118, 'rgba(120,190,215,.34)'], [15, 92, 'rgba(188,232,245,.55)'], [6, 66, 'rgba(255,255,255,.8)']] : [[24, 118, 'rgba(226,92,24,.38)'], [15, 92, 'rgba(255,170,50,.6)'], [6, 66, 'rgba(255,242,190,.85)']]) { g.fillStyle = q; g.beginPath(); g.moveTo(30 - w, 28); g.quadraticCurveTo(30 - w * .8, l * .6 + 20, 30, 28 + l); g.quadraticCurveTo(30 + w * .8, l * .6 + 20, 30 + w, 28); g.arc(30, 28, w, 0, Math.PI, true); g.fill() } return sawS[k] = c }
function drawOrbs() { const im = SPR.fx.wsaw; if (!sprOk(im)) return; for (const b of bullets) if (b.orb) { cx.save(); cx.translate(b.x, b.y); const a = Math.atan2(b.vx, -b.vy); cx.rotate(a); cx.drawImage(sawPic(b.orb), -12, -11.2, 24, 60); cx.rotate(-a + (b.orb > 1 ? -1 : 1) * T * 26 + b.a); cx.drawImage(im, -14.5, -14.5, 29, 29); cx.restore() } }
function drawWeapons() {
  const w = F.wp, on = w && state !== 'dead', L = []; for (const v of wwaves) drawBend(v);
  if (on && w.k === 'zap') drawZap(w); if (on && w.k === 'ray') { drawRay(w); L.push([1, { P: [F.x, noseY()], G: w.t < .5 ? Math.pow(w.t / .5, 2) * .8 : clamp(rayR(w) / 27, 0, 1) }]) }
  if (on && w.k === 'fire') { const end = clamp((WPN.fire - w.t) / .35, 0, 1); L.push([0, { P: [F.x, noseY()], K: Math.min(400, w.t * 950) * end, H: Float32Array.from(w.hx || Array(24).fill(F.x)) }]) }
  if (wwaves.length) L.push([2, { A: wwaves.slice(-6).map(v => [v.x, v.y, v.R, Math.round(100 * clamp((v.y - v.R + 100) / 80, .02, 1)) + (v.sd % .97)]) }]);
  if (wballs.length) L.push([3, { A: wballs.slice(-6).map(b => [b.x, b.y + 42, Math.min(118, 30 + b.t * 320), b.sd]) }]);
  if (L.length && !fxDraw(L)) { drawFlame(); drawWaves() } drawOrbs(); drawShells()
}
// only for a phone whose graphics chip can't do the above
function drawWaves() { for (const v of wwaves) { cx.lineWidth = 12; cx.strokeStyle = 'rgba(240,250,255,.7)'; cx.beginPath(); cx.arc(v.x, v.y, v.R, -Math.PI / 2 - WAVE_A, -Math.PI / 2 + WAVE_A); cx.stroke() } }
function drawFlame() { if (!wflame.length) return; for (const [k, c, cut] of [[1, '#e8641c', 1], [.72, '#ffb52e', .86], [.42, '#fff4c2', .6]]) { cx.fillStyle = c; cx.beginPath(); for (const q of wflame) { const u = q.t / q.L; if (u > cut) continue; const r = (5 + 27 * Math.pow(u, .75)) * q.z * k * (u > .72 ? Math.max(0, 1 - (u - .72) / .28) : 1); cx.moveTo(q.x + r, q.y); cx.arc(q.x, q.y, r, 0, 7) } cx.fill() } }
// the one you're flying with, top right: the object itself and how much of it is left
function wpHud() { const w = F.wp; if (!w) return; const im = SPR.fx['puW' + w.k], x = W - 27, y = 74, u = clamp(1 - w.t / WPN[w.k], 0, 1); if (sprOk(im)) { const n = im.naturalHeight; cx.drawImage(im, (Math.floor(T * 11) % 24) * n, 0, n, n, x - 21, y - 21, 42, 42) } cx.save(); cx.beginPath(); cx.roundRect(x - 19, y + 23, 38, 9, 4); cx.fillStyle = '#3a2a1e'; cx.fill(); cx.save(); cx.clip(); cx.fillStyle = u < .25 && (T * 8 | 0) % 2 ? '#fff3c4' : '#f6bd22'; cx.fillRect(x - 19, y + 23, 38 * u, 9); cx.restore(); cx.lineWidth = 2.2; cx.strokeStyle = '#2b1a10'; cx.stroke(); cx.restore() }
