# GEAUX, Dec 28 (2:58 pm): Ground Crew aims left and right only (the gun rides a railway in front of the base and fires straight up), faster enemies, and the other five places
import base64
p='master.html'; s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
im=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
i=s.index('UIK.gc_pit = '); s=s[:i]+''.join(f"UIK.gc_{k} = '{im(f'art/crew/{k}.webp')}';\n" for k in ('track','car','ammo'))+''.join(f"UIK.gc_hold{k} = '{im(f'art/grounds/hold{k}.webp')}';\n" for k in range(1,6))+s[i:]
r("You work the anti-aircraft gun: drag the gunsight, the gun fires by itself, and every shell bursts where the sight was. The bursts also stop their bombs and shells, because you can't dodge.","You work the anti-aircraft gun on its rail car: slide left and right, and it fires straight up by itself (GEAUX, 2:58 pm: aiming near and far as well was too hard). A shell stops whatever it meets first, their bombs and shells included.")
r("const CREW_AT = [0], GU = 14, GSC = {","const CREW_AT = [0, 1, 2, 3, 4, 5], GU = 14, GY = 411, GSC = { track: [800, 28.571], car: [200, 4.6], ammo: [260, 6.2],")
r("['fuel', 256, 594, 25, 6], ['gun', 180, 524, 36, 12]]","['fuel', 256, 594, 25, 6], ['ammo', 180, 524, 34, 12]]")
r("gc: { a, B, max, tx: 180, ty: 250, ang: 0,","gc: { a, B, max, tx: 180, gx: 180, up: [], ang: 0,")
r("hard: 1 + Math.min(1.2, again * .16)","hard: 1 + a * .05 + Math.min(1.2, again * .16)")
# the waves: quicker, closer together
a=s.index("// about a minute and three quarters: gliders"); b=s.index("const GHP = {",a)
s=s[:a]+"""// about a minute and a half: gliders, then divers, fighters, a gunship, and two bombers. They come in fast, because all you do is slide
const HOLD = [[2, 'fly', 3], [6, 'fly', 4], [10, 'dive', 2], [13.5, 'fly', 5], [17, 'dive', 3], [21, 'fighter', 1], [24, 'fly', 5], [28, 'dive', 3], [31, 'gun', 1], [36, 'fly', 5], [39, 'dive', 3], [43, 'fighter', 2], [48, 'fly', 5], [52, 'bomber', 1], [57, 'dive', 3], [61, 'fly', 5], [65, 'gun', 1], [68, 'fighter', 1], [72, 'fly', 6], [75, 'dive', 4], [79, 'bomber', 1], [83, 'dive', 3], [86, 'fly', 6]], HOLD_T = 90;
"""+s[b:]
r("const GHP = { fly: 3, dive: 7, fighter: 15, gun: 46, bomber: 92 }","const GHP = { fly: 3, dive: 6, fighter: 15, gun: 48, bomber: 96 }")
# aiming
r("const kx = (keys.ArrowRight || keys.KeyD ? 1 : 0) - (keys.ArrowLeft || keys.KeyA ? 1 : 0), ky = (keys.ArrowDown || keys.KeyS ? 1 : 0) - (keys.ArrowUp || keys.KeyW ? 1 : 0); if (kx || ky) { G.tx += kx * 330 * dt; G.ty += ky * 330 * dt } G.tx = clamp(G.tx, 10, W - 10); G.ty = clamp(G.ty, 30, 448);","const kx = (keys.ArrowRight || keys.KeyD ? 1 : 0) - (keys.ArrowLeft || keys.KeyA ? 1 : 0); if (kx) G.tx = G.gx + kx * 400 * dt; G.tx = clamp(G.tx, 16, W - 16); { const m = 640 * dt, d = clamp(G.tx - G.gx, -m, m); G.gx += d; G.mv = (G.mv || 0) + (d / Math.max(dt, .001) - (G.mv || 0)) * Math.min(1, dt * 12) }")
a=s.index("  const g = G.B[4], want = Math.atan2(G.tx - g.x"); b=s.index("  if (G.g2 && !G.over)",a)
s=s[:a]+"""  // the big gun: left barrel, right barrel, straight up
  G.fireT -= dt; if (G.fireT <= 0 && !G.over) { G.fireT = .15; G.side = 1 - G.side; G.kick[G.side] = 1; const x = G.gx + (G.side ? 5 : -5), y = GY - 44; G.up.push({ x, y }); fx.push({ frames: ['bigMuz1', 'bigMuz2', 'bigMuz3', 'bigMuz4'], x, y: y - 8, rot: 0, t: 0, life: .08, size: 24 }); sp('canS', .16, .05); if (G.side) fx.push({ frames: ['bigCas1', 'bigCas2', 'bigCas3', 'bigCas4'], x: G.gx + rnd(-6, 6), y: GY + 12, vx: rnd(-50, 50), vy: rnd(24, 60), rot: rnd(0, 7), vr: rnd(-9, 9), t: 0, life: .5, size: 11, under: 1 }) }
  for (const s of G.up) { const y0 = s.y; s.y -= 980 * dt; let hit = null, hy = -1e9; for (const e of G.en) if (!e.dead && e.t > 0 && Math.abs(e.x - s.x) < e.r * .86 + 5 && e.y + e.r * .5 >= s.y && e.y - e.r * .5 <= y0 && e.y > hy) { hit = e; hy = e.y } for (const b of G.bo) if (!b.gone && Math.abs(b.x - s.x) < 12 && b.y + 7 >= s.y && b.y - 7 <= y0 && b.y > hy) { hit = b; hy = b.y } if (hit) { s.gone = 1; crewBurst(G, s.x, clamp(hy, s.y - 4, y0 + 8), 4, 15) } else if (s.y < -20) s.gone = 1 } G.up = G.up.filter(s => !s.gone);
"""+s[b:]
# quicker enemies
r("e.y += 66 * h * dt; e.x = e.x0 + Math.sin(e.t * 1.8 + e.ph) * 22; if (e.y > 318 && !e.did)","e.y += 118 * h * dt; e.x = clamp(e.x0 + Math.sin(e.t * 2.2 + e.ph) * 24, 14, W - 14); if (e.y > 300 && !e.did)")
r("if (e.y > 352) e.out = 1 }","if (e.y > 340) e.out = 1 }")
r("if (e.y < 60) e.y += 90 * dt; else","if (e.y < 60) e.y += 170 * dt; else")
r("const v = 150 * Math.min(1.25, h);","const v = 235 * Math.min(1.3, h);")
r("e.tg, 260, 'pellet', 1) } if (d < 105) { crewShot(G, e.x, e.y + 8, e.tg, 230, 'mine', 2)","e.tg, 300, 'pellet', 1) } if (d < 120 || e.y > 345) { crewShot(G, e.x, e.y + 8, e.tg, 230, 'mine', 2)")
r("* Math.min(1, dt * 1.4); const tx = clamp(e.tg.x + Math.sin(e.t * 1.15 + e.ph) * 120, 34, W - 34); e.x += clamp((tx - e.x) * 1.6, -105, 105) * dt;","* Math.min(1, dt * 2.2); const tx = clamp(e.tg.x + Math.sin(e.t * 1.3 + e.ph) * 130, 34, W - 34); e.x += clamp((tx - e.x) * 2, -150, 150) * dt;")
r("e.fire = 2.1 / h; e.tg = aimB(G) } } if (e.t > 13) e.out = 1 }","e.fire = 1.7 / h; e.tg = aimB(G) } } if (e.t > 12) e.out = 1 }")
r("* Math.min(1, dt * 1.2); e.x = clamp(e.x0 + Math.sin(e.t * .45) * 70, 44, W - 44);","* Math.min(1, dt * 1.8); e.x = clamp(e.x0 + Math.sin(e.t * .75) * 95, 44, W - 44);")
r("aimB(G), 122, 'heavy', 2) } if (e.t > 24) e.out = 1 }","aimB(G), 150, 'heavy', 2) } if (e.t > 18) e.out = 1 }")
r("e.x = e.x0 + Math.sin(e.t * .4) * 40; e.fire -= dt; if (e.fire <= 0 && e.y > 40) { e.fire = 3 / h;","e.x = e.x0 + Math.sin(e.t * .6) * 62; e.fire -= dt; if (e.fire <= 0 && e.y > 40) { e.fire = 2.6 / h;")
r("aimB(G), 112, 'mine', 2) }) } if (e.t > 26)","aimB(G), 135, 'mine', 2) }) } if (e.t > 20)")
r("t: -i * (k === 'fly' ? .5 : .75)","t: -i * (k === 'fly' ? .34 : .62)")
r("return L.length ? L[Math.random() * L.length | 0] : G.B[4] }","return L.length ? L[Math.random() * L.length | 0] : G.B[4] }") if s.count("return L.length ? L[Math.random() * L.length | 0] : G.B[4] }") else None
# input: slide a finger anywhere, or just move the mouse
r("  if (!drag || state !== 'play') return;\n  if (e.pointerId !== dragId) return;\n  if (F.gc) { const q = lp(e), G = F.gc; G.tx = clamp(G.tx + (q.x - drag.x) * 1.55, 10, W - 10); G.ty = clamp(G.ty + (q.y - drag.y) * 1.55, 30, 448); drag = q; return }","  if (F && F.gc && state === 'play' && e.pointerType === 'mouse') { F.gc.tx = clamp(lp(e).x, 16, W - 16); return }\n  if (!drag || state !== 'play') return;\n  if (e.pointerId !== dragId) return;\n  if (F.gc) { const q = lp(e), G = F.gc; G.tx = clamp(G.tx + (q.x - drag.x) * 1.5, 16, W - 16); drag = q; return }")
r("return { crew: [FINGER ? 'Drag to aim. The gun fires by itself.' : 'Use the arrow keys to aim. The gun fires by itself.',","return { crew: [FINGER ? 'Slide left and right. The gun fires by itself.' : 'Move the mouse left and right. The gun fires by itself.',")
# drawing
r("  const g = G.B[4]; crewPic('pit', g.x, g.y, undefined, 16); if (g.dead) { const im = charred('gc_top'), z = gk('top', 16); if (im) { cx.save(); cx.translate(g.x, g.y); cx.rotate(G.ang + .4); cx.drawImage(im, -im.width * z / 2, -im.height * z / 2, im.width * z, im.height * z); cx.restore() } }\n","  crewPic('track', 180, GY + 3, 0); crewPic('car', G.gx, GY + 3);\n")
r("for (const q of G.B) { if (q.k === 'gun') continue; const jx","for (const q of G.B) { const jx")
r("for (const e of G.en) if (e.t > 0) shadeE(e, e.x, e.y); for (const w of wrecks) shadeE(w.e, w.x, w.y, Math.min(1, w.t / w.life));\n  drawFx(true); drawWrecks(); drawChutes();\n  if (!g.dead) { const k = Math.max(...G.kick) * 2.2; crewPic('top', g.x - Math.sin(G.ang) * k, g.y + Math.cos(G.ang) * k, G.ang, 16) }","for (const e of G.en) if (e.t > 0) shadeE(e, e.x, e.y); for (const w of wrecks) shadeE(w.e, w.x, w.y, Math.min(1, w.t / w.life));\n  drawFx(true); drawWrecks(); drawChutes();\n  crewPic('top', G.gx, GY + Math.max(...G.kick) * 2.2, clamp((G.mv || 0) / 640, -1, 1) * .07, 15)")
r("for (const [x, y, a] of [[62, 424, 0], [312, 424, 0], [104, 470, 1.57]])","for (const [x, y, a] of [[62, 437, 0], [312, 428, 0], [104, 480, 1.57]])")
r("  for (const e of G.en) if (e.t > 0) drawFleet(e, e.hitT > 0);\n  for (const s of G.sh)","  for (const e of G.en) if (e.t > 0) drawFleet(e, e.hitT > 0);\n  for (const s of G.up) { const im = SPR.fx['shell' + (1 + (Math.floor(T * 20) % 2))]; if (sprOk(im)) { const w = 9.5, h = w * im.naturalHeight / im.naturalWidth; cx.drawImage(im, s.x - w / 2, s.y - h * .22, w, h) } }\n  for (const s of G.sh)")
a=s.index("  if (!G.over && !g.dead) { const z = 54, k = Math.max(...G.kick);"); b=s.index("\n",a)+1; s=s[:a]+"  if (G.a === 5) crewNight(G);\n"+s[b:]
r("function crewHud() {","""// Gloomwater is held at night: your gun's own light goes straight up with it, and two searchlights sweep by themselves
let NITE = null; function crewNight(G) { if (!NITE) { NITE = document.createElement('canvas'); NITE.width = W; NITE.height = H } const g = NITE.getContext('2d'); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, W, H); g.fillStyle = 'rgba(12,12,34,.6)'; g.fillRect(0, 0, W, H); const L = [[G.gx, GY - 20, 0, 52]]; for (const [x, y, p, v] of [[30, 430, .9, .75], [330, 430, 4, .62]]) L.push([x, y, Math.sin(G.t * v + p) * .5 + (x < 180 ? .32 : -.32), 40]);
  for (const o of ['destination-out', 'source-over']) { g.globalCompositeOperation = o; for (const [x, y, a, w] of L) { g.save(); g.translate(x, y); g.rotate(a); const q = g.createLinearGradient(0, 0, 0, -520); if (o === 'source-over') { q.addColorStop(0, 'rgba(255,240,180,.26)'); q.addColorStop(1, 'rgba(255,240,180,.05)') } else { q.addColorStop(0, 'rgba(0,0,0,1)'); q.addColorStop(1, 'rgba(0,0,0,.8)') } g.fillStyle = q; g.beginPath(); g.moveTo(-7, 0); g.lineTo(-w, -520); g.lineTo(w, -520); g.lineTo(7, 0); g.fill(); g.restore() } }
  g.globalCompositeOperation = 'destination-out'; const f = g.createLinearGradient(0, GY - 20, 0, GY + 30); f.addColorStop(0, 'rgba(0,0,0,0)'); f.addColorStop(1, 'rgba(0,0,0,.45)'); g.fillStyle = f; g.fillRect(0, GY - 20, W, H); cx.drawImage(NITE, 0, 0, W, H) }
function crewHud() {""")
# each clan's own aircraft at its own place
r("function shadeE(e, x, y, u) { const fl","""// at the other places the clan's own finished aircraft fly in, drawn the way they're drawn everywhere else (GEAUX, Dec 28)
const FOEK = { fly: ['cock', .66], dive: ['cock', .74], fighter: ['cock', .92], gun: ['rac', 1.35], bomber: ['bear', 1.42] }, foePic = (k, i) => 'd_' + (k === 'cock' ? 'top' : k === 'bear' ? 'bo_' : 'he_') + i, whites = {};
function whiteOf(k) { if (whites[k]) return whites[k]; const im = UI[k]; if (!sprOk(im)) return null; const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; const g = c.getContext('2d'); g.drawImage(im, 0, 0); g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(255,250,235,.8)'; g.fillRect(0, 0, c.width, c.height); return whites[k] = c }
const foeW = (k, i) => { const im = UI[foePic(k, i)]; return k === 'cock' ? 56 : k === 'bear' ? BO_F[i] : 34 };
function drawFoe(e, hit) { const d = FOEK[e.type]; if (!d || !F || F.si > 5) return false; const [k, z] = d, i = F.si, im = UI[foePic(k, i)]; if (!sprOk(im)) return false; const l = clamp((e.lx || 0) / 150, -1, 1); cx.save(); cx.translate(e.x, e.y); cx.rotate(Math.PI - l * .16); cx.scale(z, z); if (hit) { const w = foeW(k, i) * (k === 'rac' ? 1.05 : 1), q = whiteOf(foePic(k, i)); if (k === 'rac') drawWon({ type: k, wi: i }, T + e.ph, { roll: 0 }); else cx.drawImage(q, -w / 2, -w * im.naturalHeight / im.naturalWidth / 2, w, w * im.naturalHeight / im.naturalWidth) } else drawWon({ type: k, wi: i }, T + (e.ph || 0), { roll: -l * 34 }); cx.restore(); return true }
function shadeE(e, x, y, u) { if (F.gc && F.si) { const d = FOEK[e.type]; if (!d) return; const q = shapeOf(foePic(d[0], F.si)); if (q) { const w = foeW(d[0], F.si) * d[1], h = w * q.height / q.width, v = 1 - (u || 0); cx.globalAlpha = .5; cx.drawImage(q, x + SHD.dx * v - w * SHD.k / 2, y + SHD.dy * v - h * SHD.k / 2, w * SHD.k, h * SHD.k); cx.globalAlpha = 1 } return } const fl""")
r("function drawFleet(e, hit) {\n","function drawFleet(e, hit) {\n  if (F.gc && F.si) return drawFoe(e, hit);\n")
open(p,'w',encoding='utf-8').write(s)
