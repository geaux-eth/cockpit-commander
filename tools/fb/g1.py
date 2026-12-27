# GEAUX, Dec 27 (4:32 pm): flight. Harder banks, no dot, the whole aircraft can be hit, the Dreadnought comes in alone, quitting costs the XP, gear is bought
import g_lib as G; from g_lib import rep,cut
# --- banking
rep("const ROLL2 = { cock: 36, bear: 24, rac: 28 }","const ROLL2 = { cock: 26, bear: 20, rac: 22 }")
rep("const ROLL = { cock: 34, bear: 24, rac: 24 };","const ROLL = { cock: 44, bear: 38, rac: 36 }, YAW = { cock: [.1, .14], bear: [.13, .13], rac: [.15, .15] };")
rep("F.bank = (F.bank || 0) + (clamp(vx / 220, -1, 1) - (F.bank || 0))","F.bank = (F.bank || 0) + (clamp(vx / (spdOf(p) * .72), -1, 1) - (F.bank || 0))")
rep("const mv = spdOf(p) * TOUCH_K, hard = clamp((Math.abs(vx) - 240) / (mv * .8 - 240), 0, 1)","const mv = spdOf(p) * TOUCH_K, hard = clamp((Math.abs(vx) - mv * .4) / (mv * .34), 0, 1)")
rep("cx.rotate((F.bank2 || 0) * .16); drawCraft(cur().p,","cx.rotate((F.bank || 0) * YAW[cur().p.type][0] + (F.bank2 || 0) * YAW[cur().p.type][1]); drawCraft(cur().p,")
# the wing that drops goes darker, the wing that lifts catches the light: a bank reads at a glance even on a flat, wide aircraft
rep("o.data[n] = acc[m] / v; o.data[n + 1] = acc[m + 1] / v; o.data[n + 2] = acc[m + 2] / v;","const lt = 1 + clamp((j - mid) / (bw * .5 * cs), -1, 1) * -sn * .34; o.data[n] = Math.min(255, acc[m] / v * lt); o.data[n + 1] = Math.min(255, acc[m + 1] / v * lt); o.data[n + 2] = Math.min(255, acc[m + 2] / v * lt);")
# --- the dot is gone; what counts is the aircraft's own outline
rep("""      cx.fillStyle = '#fff'; cx.strokeStyle = '#e63946'; cx.lineWidth = 2; cx.beginPath(); cx.arc(F.x, F.y, 4, 0, 7); cx.fill(); cx.stroke();
""","")
rep("function playerHit(big) {","""// WHAT CAN BE HIT (GEAUX, Dec 27): the aircraft you see, wings and tail included, not a dot in its middle. Its own drawing is the shape; the outer pixel and a half is forgiven.
const HITM = {};
function hitMask(type) { if (HITM[type]) return HITM[type]; const B = BODY[type], im = B && SPR[B.set].clean; if (!sprOk(im)) return null; const k = B.len ? B.len / B.fh : B.span / B.fw, w = Math.ceil(im.naturalWidth * k), h = Math.ceil(im.naturalHeight * k), c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0, w, h);
  try { const d = g.getImageData(0, 0, w, h).data, m = new Uint8Array(w * h); for (let i = 0; i < w * h; i++) m[i] = d[i * 4 + 3] > 140 ? 1 : 0; return HITM[type] = { w, h, m } } catch (e) { return null } }
function touches(x, y, r) { const M = hitMask(cur().p.type), q = Math.max(0, r - 1.5); if (!M) return Math.hypot(x - F.x, y - F.y) < 15 + q; const c = Math.max(.5, Math.cos(rollOf(cur().p.type) * Math.PI / 180)), dx = x - F.x, dy = y - F.y; if (Math.abs(dx) > M.w / 2 + q + 1 || Math.abs(dy) > M.h / 2 + q + 1) return false;
  for (let i = 0; i < 9; i++) { const a = i * Math.PI / 4, R = i === 8 ? 0 : q, u = Math.round((dx + Math.cos(a) * R) / c + M.w / 2), v = Math.round(dy + Math.sin(a) * R + M.h / 2); if (u >= 0 && v >= 0 && u < M.w && v < M.h && M.m[v * M.w + u]) return true } return false }
function playerHit(big) {""")
rep("if (Math.hypot(b.x - F.x, b.y - F.y) < b.r + (F.shield > 0 ? 18 : 4)) {","if (touches(b.x, b.y, b.r + (F.shield > 0 ? 5 : 0))) {")
rep("if (!e.dead && !e.g && Math.hypot(e.x - F.x, e.y - F.y) < e.r * .7 + 6) {","if (!e.dead && !e.g && !e.leave && touches(e.x, e.y, e.r * .72)) {")
# --- the Dreadnought comes in alone: no new waves, whoever is left gets four seconds, then peels away
rep("if (F.warm) warmTick(dt); else while (spawnQ.length && spawnQ[0].t <= F.t && !(boss && !boss.dead)) spawnWave(spawnQ.shift());",
"""if (F.warm) warmTick(dt); else while (spawnQ.length && spawnQ[0].t <= F.t && !(boss && !boss.dead)) { if (spawnQ[0].k === 'boss') { const L = enemies.filter(e => !e.dead); if (L.length) { F.bossW = (F.bossW || 0) + dt; if (F.bossW > 4) for (const e of L) e.leave = 1; break } } spawnWave(spawnQ.shift()) }""")
rep("    if (e.type === 'fly') { e.y += e.vy * dt;","""    if (e.leave) { e.lv = Math.min(420, (e.lv || 40) + 360 * dt); e.x += (e.x < W / 2 ? -1 : 1) * e.lv * dt; e.y += (e.g ? SCR : -e.lv * .5) * dt; if (e.x < -70 || e.x > W + 70 || e.y < -90) e.dead = true }   // breaks off and flies home
    else if (e.type === 'fly') { e.y += e.vy * dt;""")
# --- one way of going down, always
rep("if (wrecks.length > 9) wrecks.shift();","if (wrecks.length > 30) wrecks.shift();")
rep("for (const o of enemies) if (!o.dead && o !== e) { o.dead = true; explode(o.x, o.y, false) }","for (const o of enemies) if (!o.dead && o !== e) { o.dead = true; explode(o.x, o.y, false); o.g ? land(o.x, o.y, 30, true) : wreck(o) }")
# --- leave a mission early and its XP is lost
rep("  const crew = list.map(p => ({ p,","  const snap = school ? null : S.pilots.map(p => [p.id, p.lvl, p.xp, p.pts]), hats0 = school ? null : { ...S.hats };\n  const crew = list.map(p => ({ p,")
rep("loop: school ? 0 : S.loop, leaderXp: 0,","loop: school ? 0 : S.loop, leaderXp: 0, snap, hats0,")
rep("  F.crew.forEach(c => { c.p.missions = (c.p.missions || 0) + 1 });","  if (how === 'quit') { for (const [id, l, x, n] of F.snap) { const p = pilot(id); if (p) { p.lvl = l; p.xp = x; p.pts = n } } S.hats = F.hats0; F = null; state = 'ui'; save(); hangar(); return }   // no XP for a mission you don't finish (GEAUX, Dec 27)\n  F.crew.forEach(c => { c.p.missions = (c.p.missions || 0) + 1 });")
# --- the Squad Leader always leads and always goes up first
rep("cur: school ? 0 : Math.max(0, S.deployed.indexOf(S.lead))","cur: school ? 0 : Math.max(0, S.deployed.indexOf(S.leader))")
rep("return l.find(p => S.bay && S.bay[t] === p.id) || l.find(p => p.id === S.leader) ||","return l.find(p => p.id === S.leader) || l.find(p => S.bay && S.bay[t] === p.id) ||")
# --- flight kit: every pilot starts with his helmet; the rest is bought with his points
rep("const GEAR_LVL = 5, GEAR =","const KIT_COST = 2, GEAR_LVL = 5, GEAR =")
rep("return { fire: [.05, .15][v], hits: 1 + v, spd: p.type === 'cock' ? [.05, .15][v] : 0, bombs: p.type === 'bear' ? 1 + v : 0, fix: p.type === 'rac' ? 1 + v : 0 } };","const k = p.kit ? 1 : 0; return { fire: [.05, .15][v], hits: k * (1 + v), spd: p.type === 'cock' ? k * [.05, .15][v] : 0, bombs: p.type === 'bear' ? k * (1 + v) : 0, fix: p.type === 'rac' ? k * (1 + v) : 0 } };")
rep("c = UPK.filter(k => u[k] < 2).map(k => UPCOST[u[k] + 1]); return c.length","c = UPK.filter(k => u[k] < 2).map(k => UPCOST[u[k] + 1]).concat(p.kit ? [] : [KIT_COST]); return c.length")
rep("Fighter', 'Ace Fighter'], hp: 4,","Fighter', 'Ace Fighter'], hp: 5,"); rep("'Sky Fortress'], hp: 7,","'Sky Fortress'], hp: 8,"); rep("'Heavy Gunship'], hp: 5,","'Heavy Gunship'], hp: 6,")
G.save()
