# THE FROZEN DAGGERS goes into the game (Dec 30). Art from tools/daggers/pack.py and tools/grounds; code from tools/daggers/game.js
import base64
R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
b64=lambda f:'data:image/webp;base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
A={**{f'd_twG_g{k}':f'art/grounds/dg{k}.webp' for k in (0,1,2,3,5,6)},**{'d_twG_'+k:f'art/daggers/{k}.webp' for k in 'gun tur cg raid shl hullA hullB hullC pit sail tub ring ship rock foamK foamR foamT bombU bombD'.split()}}
i=s.index('UIK.d_g1 = '); s=s[:i]+''.join(f"UIK.{k} = '{b64(f)}';\n" for k,f in A.items())+s[i:]
rep("/*<TIMBER*/\n","/*<TIMBER*/\n/*DAGGERS>*/\n/*<DAGGERS*/\n")
rep("  if (si === 1) return M2_SCRIPT.map(([t, k]) => ({ t, k, d }));","  if (si === 1) return M2_SCRIPT.map(([t, k]) => ({ t, k, d })); if (si === 2 && !school) return M3_SCRIPT.map(([t, k]) => ({ t, k, d }));")
rep("truck: { hp: 9, r: 15, pts: 200, xp: 0, g: 1 },","truck: { hp: 9, r: 15, pts: 200, xp: 0, g: 1 }, raider: { hp: 13, r: 17, pts: 300, xp: 0, g: 1 }, shield: { hp: 56, r: 27, pts: 1500, xp: 0, g: 1 }, cliff: { hp: 34, r: 25, pts: 700, xp: 0, g: 1 },")
rep("  if (twOn() && twWave(w.k)) return;","  if (twOn() && twWave(w.k)) return; if (dgOn() && dgWave(w.k)) return;")
rep("    if (bt === 'fort' && twOn()) {","""    if (bt === 'longship' && dgOn()) { if (!w.arrived) { F.air = { t: 0, name: 'DRAKKEN', s: 'INCOMING ENEMY WARSHIP' }; sfx.airship(); duckMusic(6.9); later.push({ t: 3.3, f: () => spawnWave({ k: 'boss', arrived: 1 }) }); return }
      const q = F.dg.ship = dkNew(); boss = addE('boss', q.x, q.y, { kind: 'dk', g: true, dg: 1, hw: 100, hh: 290, q }); const m = boss.hp = boss.maxhp = Math.round(boss.maxhp * DKHP); for (const t of q.p) t.hp = t.max = m * (t.k === 'tub' ? .085 : .17); q.hp = q.max = m * .32; later.push({ t: 4.6, f: () => boss && !boss.dead && say(st.bw, 3.5) }); return }
    if (bt === 'fort' && twOn()) {""")
rep("const AMMO = { get 1() { return this[0] },","const AMMO = { get 1() { return this[0] }, get 2() { return this[0] },")
rep("  const am = AMMO[F.si]; if (F.tw) explode(","  const am = AMMO[F.si]; if (F.tw || F.dg) explode(")
rep("if (F && F.tw) return Math.abs(x - rivX(y)) > 17","if (F && F.dg) return dgLand(x, y); if (F && F.tw) return Math.abs(x - rivX(y)) > 17")
rep("if (src === 'cock' && e.g) dmg *= e.tw ? .8 : .5;","if (src === 'cock' && e.g) dmg *= e.tw || e.dg ? .8 : .5;\n  if (e.type === 'shield' && e.op < .5 && src) { if (Math.random() < .3) { sfx.clink(); burst(e.x + rnd(-18, 18), e.y + rnd(10, 50), 3, '#ffe9a8', 120) } return }   // rounds bounce off the shield ship's roof")
rep("  if (e.q) { fortHurt(e, dmg * (src","  if (e.q && e.q.dk) { dkHurt(e, dmg); return }\n  if (e.q) { fortHurt(e, dmg * (src")
rep("if (e.tw) twDown(e); else if (e.g) land","if (e.tw) twDown(e); else if (e.dg) dgDown(e); else if (e.g) land")
rep("  if (e.type === 'twr') drop(","  if (e.type === 'shield') drop(Math.random() < .5 ? 'P' : pickItem(), e.x, e.y, .6); if (e.type === 'cliff') drop(pickItem(), e.x, e.y, .22); if (e.type === 'raider') drop(pickItem(), e.x, e.y, .05);\n  if (e.type === 'twr') drop(")
rep(" if (F.tw) twStep(dt);\n"," if (F.tw) twStep(dt); if (F.dg) dgStep(dt);\n")
rep("    if (e.tw && e.type !== 'boss') updateTw(e, dt);","    if (e.tw && e.type !== 'boss') updateTw(e, dt); else if (e.dg && e.type !== 'boss') updateDg(e, dt);")
rep("    else if (e.q) updateFort(e, dt);","    else if (e.q) e.q.dk ? updateDk(e, dt) : updateFort(e, dt);")
rep("  if (e.tw) { drawTw(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return }","  if (e.tw) { drawTw(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return } if (e.dg) { drawDg(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return }")
rep("  else if (F && F.tw && state !== 'ui') { twGround(); twDecals() }","  else if (F && F.tw && state !== 'ui') { twGround(); twDecals() }\n  else if (F && F.dg && state !== 'ui') { dgGround(); dgDecals() }")
s=s.replace("if (F && F.tw) break;","if (F && (F.tw || F.dg)) break;"); assert s.count("if (F && (F.tw || F.dg)) break;")>=1
rep("- b.y)) drawEnemy(e) } drawShadows(); for (const e of enemies) if (e.g && !F.tw) drawEnemy(e);","- b.y)) drawEnemy(e) } if (F.dg) { if (!F.patrol) drawDk(); for (const e of enemies.filter(e => e.dg).sort((a, b) => a.y - b.y)) drawEnemy(e); dkShadows() } drawShadows(); for (const e of enemies) if (e.g && !F.tw && !F.dg) drawEnemy(e);")
rep("    drawPieces(); if (F.job) jobSky(); drawFx(false);","    drawPieces(); if (F.job) jobSky(); drawFx(false); if (F.dg) drSky();")
rep("s = 'INCOMING ENEMY AIRSHIP',","s = F.air.s || 'INCOMING ENEMY AIRSHIP',")
rep("cx.strokeText('DREADNOUGHT', 0, 0);","cx.strokeText(F.air.name || 'DREADNOUGHT', 0, 0);"); rep("cx.fillText('DREADNOUGHT', 0, 0);","cx.fillText(F.air.name || 'DREADNOUGHT', 0, 0);")
rep("if (k === p.last && k !== 'divers') k = S0","if (F.si === 2 && n > 2 && n % 16 && n % 11 && n % 13 && Math.random() < .42) k = ['raid3', 'raid3', 'raid4', 'shield', 'cliff', 'cliff2', m > 1.2 ? 'fleet' : 'raid3', m > 2 ? 'shield2' : 'shield'][Math.random() * 8 | 0]; if (k === p.last && k !== 'divers') k = S0")
i=s.index("if (si === 1 && !job && !school) { F.tw = { D: 0, L: [] };"); s=s[:i]+"if (si === 2 && !job && !school) { F.dg = { D: 0, L: [], C: {}, ship: null }; for (const k of ['raid', 'cg', 'ship', 'gun', 'shl', 'tur', 'pit', 'tub']) whiteOf('d_twG_' + k); for (const k of ['raid', 'cg', 'ship']) sootOf('d_twG_' + k) } "+s[i:]
rep("|loadup|timberwatch|","|loadup|timberwatch|frozendaggers|")
rep("  else if (JOBQ === 'timberwatch') {","  else if (JOBQ === 'frozendaggers') { S.sup = 160; S.cleared = { 0: true, 1: true }; S.pilots.forEach(p => { p.kit = 1; p.up = { armor: 1, engine: 1, guns: 1 } }); (function w() { ART_READY ? loadPage(2) : setTimeout(w, 150) })() }\n  else if (JOBQ === 'timberwatch') {")
rep("const fortParts = e => {","const fortParts = e => { if (e.q.dk) return dkParts(e);"); rep("function fortHit(e, b) {","function fortHit(e, b) { if (e.q.dk) return dkHit(e, b);")
open(P,'w').write(s)
p=R+'tools/timber/game.js'; s=open(p).read(); rep("const fortParts = e => {","const fortParts = e => { if (e.q.dk) return dkParts(e);"); rep("function fortHit(e, b) {","function fortHit(e, b) { if (e.q.dk) return dkHit(e, b);"); open(p,'w').write(s)
