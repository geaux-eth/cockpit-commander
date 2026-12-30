# TIMBERWATCH goes into the game (Dec 30). Art from tools/timber/pack.py and tools/grounds; code from tools/timber/game.js
import base64
R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
b64=lambda f:'data:image/webp;base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
A={**{'d_tw'+k:f'art/grounds/timber{k}.webp' for k in 'ABC'},**{'d_tw'+k:f'art/timber/{k}.webp' for k in 'gun big tankB tankT fall pit tower stump keep0 keep1 keep2 keep3 bridges capL capR glade'.split()}}
i=s.index('UIK.d_g1 = '); s=s[:i]+''.join(f"UIK.{k} = '{b64(f)}';\n" for k,f in A.items())+s[i:]
j=s.index("UIK.d_g1 = '")+len("UIK.d_g1 = '"); e=s.index("'",j); s=s[:j]+b64('art/grounds/timberA.webp')+s[e:]   # the dogfight over Timberwatch flies over the same forest
rep("/* ================= update ================= */","/*TIMBER>*/\n/*<TIMBER*/\n/* ================= update ================= */")
rep("  if (si === 0 && !school) return M1_SCRIPT.map(([t, k]) => ({ t, k, d }));","  if (si === 0 && !school) return M1_SCRIPT.map(([t, k]) => ({ t, k, d }));\n  if (si === 1) return M2_SCRIPT.map(([t, k]) => ({ t, k, d }));")
rep("tank: { hp: 7, r: 15, pts: 300, xp: 30, g: 1 },","tank: { hp: 16, r: 16, pts: 400, xp: 30, g: 1 }, truck: { hp: 9, r: 15, pts: 200, xp: 0, g: 1 }, pit: { hp: 15, r: 17, pts: 500, xp: 0, g: 1 }, twr: { hp: 48, r: 30, pts: 1200, xp: 0, g: 1 },")
rep("  if (w.k === 'vee') { const c0","  if (twOn() && twWave(w.k)) return;\n  if (w.k === 'vee') { const c0")
rep("    if (bt === 'robot') boss = addE('robot'","    if (bt === 'fort' && twOn()) { const q = F.tw.fort; boss = addE('boss', W / 2, -300, { kind: 'fort', g: true, tw: 1, hw: 170, hh: 170, q }); const m = boss.hp = boss.maxhp = Math.round(boss.maxhp * .56); for (const t of q.tw) t.hp = t.max = m * .125; q.hp = q.max = m * .5; sfx.warn(); banner = { t: 2.2, a: 'WARNING', b: 'Timberwatch' }; later.push({ t: 2.3, f: () => boss && !boss.dead && say(st.bw, 3.5) }); return }\n    if (bt === 'robot') boss = addE('robot'")
rep("const AMMO = { 0: {","const AMMO = { get 1() { return this[0] }, 0: {")
rep("function lockPts(e) { ","function lockPts(e) { if (e.q) { const L = fortParts(e).map(o => [o.x - e.x, o.y - e.y]); return L.length > 1 ? L : [[-24, 0], [24, 0], [0, -26]] } ")
rep("const onScreen = e => !e.dead &&","const onScreen = e => !e.dead && !e.hid &&")
rep("for (const e of enemies) { if (e.dead || e.y < 0) continue; const d = Math.hypot(e.x - x, e.y - y) * (e.r > 40 ? .5 : 1);","for (const e of enemies) { if (e.dead || e.y < 0 || e.hid) continue; if (e.q) { if (e.q.set) for (const o of fortParts(e)) { const d = Math.hypot(o.x - x, o.y - y); if (d < bd) { bd = d; tg = o } } continue } const d = Math.hypot(e.x - x, e.y - y - (e.up ? -e.up * 0 : 0)) * (e.r > 40 ? .5 : 1);")
rep("function drawFleet(e, hit) {\n","function drawFleet(e, hit) {\n  if (F.si && !F.gc) return drawFoe(e, hit);\n")
rep("function shadeE(e, x, y, u) { if (F.gc && F.si) {","function shadeE(e, x, y, u) { if (F.si) {")
rep("function overLand(x, y) { if (F && F.gc) return true;","function overLand(x, y) { if (F && F.gc) return true; if (F && F.tw) return Math.abs(x - rivX(y)) > 17 || y < F.tw.fort.y + 220 && !F.patrol;")
rep("  if (src === 'cock' && e.g) dmg *= .5;","  if (src === 'cock' && e.g) dmg *= e.tw ? .8 : .5;\n  if (e.q) { fortHurt(e, dmg); return }")
rep("if (e.g) land(e.x, e.y, 30, true); else wreck(e) }","if (e.tw) twDown(e); else if (e.g) land(e.x, e.y, 30, true); else wreck(e) }")
rep("  if (e.type === 'gun') drop(","  if (e.type === 'twr') drop(Math.random() < .5 ? 'P' : pickItem(), e.x, e.y, .5); if (e.type === 'truck') drop(pickItem(), e.x, e.y, .16);\n  if (e.type === 'gun') drop(")
rep("  stepRadio(dt); stepHush(dt);\n","  stepRadio(dt); stepHush(dt); if (F.tw) twStep(dt);\n")
rep("(F.job && jobBomb(b)) continue;","(F.job && jobBomb(b)) continue;",0) if 0 else None
rep("        for (const e of enemies) if (!e.dead && (e.g || e.type","        for (const e of enemies) if (e.q) { for (const o of fortParts(e)) if (!e.dead && Math.hypot(o.x - b.x, o.y - b.y) < (o.k ? 66 : 46)) { e.part = o.k ? 'k' : o.t; hurt(e, b.dmg, 'bear') } } else if (!e.dead && (e.g || e.type")
rep("Math.hypot(e.x - b.x, e.y - b.y) < 36 + e.r * .6) hurt(e, b.dmg, 'bear');","Math.hypot(e.x - b.x, e.y - b.y) < 36 + e.r * .6) { if (e.hid) e.wait = Math.min(e.wait, 0); hurt(e, b.dmg, 'bear') }")
rep("      if (e.dead || e.y < -10) continue;\n      if (Math.abs(b.x - e.x) < (e.hw || e.r) && Math.abs(b.y - e.y) < (e.hh || e.r)) { if (isShip(e) && !shipHit(e, b)) continue;","      if (e.dead || e.y < -10 || e.hid) continue;\n      if (Math.abs(b.x - e.x) < (e.hw || e.r) && (e.up ? b.y > e.y - e.up - 32 && b.y < e.y + 16 : Math.abs(b.y - e.y) < (e.hh || e.r))) { if (isShip(e) && !shipHit(e, b)) continue; if (e.q && (!e.q.set || !fortHit(e, b))) continue;")
rep("    if (e.leave) { e.lv","    if (e.tw && e.type !== 'boss') updateTw(e, dt);\n    else if (e.leave) { e.lv")
rep("    else if (e.type === 'boss') updateBoss(e, dt);","    else if (e.q) updateFort(e, dt);\n    else if (e.type === 'boss') updateBoss(e, dt);")
rep("    if (b.kind === 'mine') { b.t = (b.t || 0) + dt;","    if (b.fuse) { b.t += dt; if (b.t > b.fuse) { b.gone = true; explode(b.x, b.y, false, 46); mineBurst(b, toAdd); continue } }\n    if (b.kind === 'mine') { b.t = (b.t || 0) + dt;")
rep("  if (F.job && F.job.T) { drawChaser(e); return }\n  const hit = e.hitT > 0 && (T * 30 | 0) % 3 === 0,","  if (F.job && F.job.T) { drawChaser(e); return }\n  if (e.tw) { drawTw(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return }\n  const hit = e.hitT > 0 && (T * 30 | 0) % 3 === 0,")
rep("  else { cx.drawImage(tiles[0], 0, bgY - 720); cx.drawImage(tiles[1], 0, bgY) }","  else if (F && F.tw && state !== 'ui') { twGround(); twDecals() }\n  else { cx.drawImage(tiles[0], 0, bgY - 720); cx.drawImage(tiles[1], 0, bgY) }")
rep("for (const c of clouds) { if (BG[bgi].paint && paintCloud(c, true)) continue;","for (const [i, c] of clouds.entries()) { if (F && F.tw && i > 2) break; if ((BG[bgi].paint || F && F.tw) && paintCloud(c, true)) continue;")
rep("for (const c of clouds) { if (BG[bgi].paint && paintCloud(c, false)) continue;","for (const [i, c] of clouds.entries()) { if (F && F.tw && (i > 2 || F.tw.fort.set)) break; if ((BG[bgi].paint || F && F.tw) && paintCloud(c, false)) continue;")
rep("drawShadows(); for (const e of enemies) if (e.g) drawEnemy(e);","if (F.tw) { drawFalls(); if (!F.patrol) drawFort(); for (const e of enemies.filter(e => e.g).sort((a, b) => (a.type === 'pit' ? -1e4 : 0) + a.y - (b.type === 'pit' ? -1e4 : 0) - b.y)) drawEnemy(e) } drawShadows(); for (const e of enemies) if (e.g && !F.tw) drawEnemy(e);")
rep("F.job = job || null; F.again","F.job = job || null; if (si === 1 && !job && !school) { F.tw = { D: 0, L: [] }; F.tw.fort = fortNew() } F.again")
# a patrol over Timberwatch gets its ground targets too
rep("if (k === p.last && k !== 'divers') k = S0","if (F.si === 1 && n > 2 && n % 16 && n % 11 && n % 13 && Math.random() < .36) k = ['pit2', 'pit2', 'trucks', 'tanks', 'column', 'tower', m > 1.2 ? 'pitline' : 'pit', m > 2 ? 'tower2' : 'tower'][Math.random() * 8 | 0]; if (k === p.last && k !== 'divers') k = S0")
rep("|desk|loadup)\\b/)","|desk|loadup|timberwatch)\\b/)")
rep("  else if (JOBQ === 'loadup')","  else if (JOBQ === 'timberwatch') { S.sup = 160; S.pilots.forEach(p => { p.kit = 1; p.up = { armor: 1, engine: 0, guns: 1 } }); (function w() { ART_READY ? loadPage(1) : setTimeout(w, 150) })() }\n  else if (JOBQ === 'loadup')")
open(P,'w').write(s)
