# CRYING SUN CANYON goes into the game (Dec 30). Art from tools/canyon/pack.py and tools/grounds; code from tools/canyon/game.js
import base64,subprocess
R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
b64=lambda f,m='image/webp':f'data:{m};base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
A={**{f'd_twC_g{k}':f'art/grounds/cs{k}.webp' for k in range(4)},**{'d_twC_'+k:f'art/canyon/{k}.webp' for k in 'roll g1 tower g2 wq w3 w2 loco car w_tail w_gun w_big w_bar w_eng w_fuel mound trestle line jet'.split()}}
i=s.index('UIK.d_g1 = '); s=s[:i]+''.join(f"UIK.{k} = '{b64(f)}';\n" for k,f in A.items())+s[i:]
i=s.index('"puS": "'); s=s[:i]+''.join(f'"puB{k}": "{b64(f"art/canyon/pu_B{k}.webp")}", ' for k in ('big','rack','fire'))+s[i:]
rep('const SFX_SRC = {','const SFX_SRC = {'+''.join(f'"{k}": "{b64(f"audio/sfx/canyon/{k}.mp3","audio/mpeg")}", ' for k in ('hiss','valve','toot')))
rep("/*<DAGGERS*/\n","/*<DAGGERS*/\n/*CANYON>*/\n/*<CANYON*/\n")
rep("if (si === 2 && !school) return M3_SCRIPT.map(([t, k]) => ({ t, k, d }));","if (si === 2 && !school) return M3_SCRIPT.map(([t, k]) => ({ t, k, d })); if (si === 3 && !school) return M4_SCRIPT.map(([t, k]) => ({ t, k, d }));")
rep("weak: 'cock', boss: 'zeppelin', c: ['#5c5c5c', '#c9a26b'], brief: \"The Steam Clan is puffing through the canyon on trains and bombers. Fighters outrun the smoke.\", bw: \"Steam zeppelin coming in hot!\"","weak: 'bear', boss: 'wartrain', c: ['#5c5c5c', '#c9a26b'], brief: \"The Steam Clan is puffing through the canyon on trains and bombers. A bomber's bombs stop those trains.\", bw: \"That's their war train. Wreck it!\"")
rep("cliff: { hp: 34, r: 25, pts: 700, xp: 0, g: 1 },","cliff: { hp: 34, r: 25, pts: 700, xp: 0, g: 1 }, roller: { hp: 44, r: 26, pts: 900, xp: 0, g: 1 }, boil: { hp: 40, r: 32, pts: 1000, xp: 0, g: 1 }, loco: { hp: 34, r: 34, pts: 1200, xp: 0, g: 1 }, gcar: { hp: 20, r: 26, pts: 600, xp: 0, g: 1 },")
rep("if (dgOn() && dgWave(w.k)) return;","if (dgOn() && dgWave(w.k)) return; if (cnOn() && cnWave(w.k)) return;")
rep("    if (bt === 'fort' && twOn()) {","""    if (bt === 'wartrain' && cnOn()) { if (!w.arrived) { F.air = { t: 0, name: 'WARPATH', s: 'INCOMING ENEMY WAR TRAIN' }; F.cs.fast = 1; sfx.airship(); duckMusic(6.9); later.push({ t: 3.3, f: () => spawnWave({ k: 'boss', arrived: 1 }) }); return }
      const q = F.cs.train = wrNew(); q.r0 = H + F.cs.D + 150; boss = addE('boss', q.x, q.y, { kind: 'wr', g: true, cs: 1, hw: 60, hh: 220, q }); const m = boss.hp = boss.maxhp = Math.round(boss.maxhp * WRHP); for (const c of q.c) for (const o of c.p) o.hp = o.max = m * o.f; if (cnBear()) F.cs.how = 6; later.push({ t: 4.6, f: () => boss && !boss.dead && say(st.bw, 3.5) }); return }
    if (bt === 'fort' && twOn()) {""")
rep("get 2() { return this[0] },","get 2() { return this[0] }, get 3() { return this[0] },")
rep("if (F.tw || F.dg) explode(","if (F.tw || F.dg || F.cs) explode(")
rep("if (F && F.dg) return dgLand(x, y);","if (F && F.dg) return dgLand(x, y); if (F && F.cs) return cnLand(x, y);")
rep("if (src === 'cock' && e.g) dmg *= e.tw || e.dg ? .8 : .5;","if (src === 'cock' && e.g) dmg *= e.tw || e.dg || e.cs ? .8 : .5;")
rep("  if (e.q && e.q.dk) { dkHurt(","  if (e.q && e.q.wr) { wrHurt(e, dmg); return }\n  if (e.q && e.q.dk) { dkHurt(")
rep("else if (e.dg) dgDown(e); else if (e.g) land","else if (e.dg) dgDown(e); else if (e.cs) cnDown(e); else if (e.g) land")
rep("  if (e.type === 'shield') drop(","  if (e.type === 'roller') drop(pickItem(), e.x, e.y, .12); if (e.type === 'boil') drop(Math.random() < .5 ? 'P' : pickItem(), e.x, e.y, .3); if (e.type === 'loco') drop(Math.random() < .5 ? 'P' : pickItem(), e.x, e.y, .4);\n  if (e.type === 'shield') drop(")
rep(" if (F.dg) dgStep(dt);\n"," if (F.dg) dgStep(dt); if (F.cs) cnStep(dt);\n")
rep("else if (e.dg && e.type !== 'boss') updateDg(e, dt);","else if (e.dg && e.type !== 'boss') updateDg(e, dt); else if (e.cs && e.type !== 'boss') updateCn(e, dt);")
rep("    else if (e.q) e.q.dk ? updateDk(e, dt) : updateFort(e, dt);","    else if (e.q) e.q.wr ? updateWar(e, dt) : e.q.dk ? updateDk(e, dt) : updateFort(e, dt);")
rep("  if (e.dg) { drawDg(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return }" if "  if (e.dg) { drawDg(e" in s else " if (e.dg) { drawDg(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return }"," if (e.dg) { drawDg(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return } if (e.cs) { drawCn(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return }")
rep("{ dgGround(); dgDecals() }","{ dgGround(); dgDecals() }\n  else if (F && F.cs && state !== 'ui') { cnGround(); cnDecals() }")
s=s.replace("if (F && (F.tw || F.dg)) break;","if (F && (F.tw || F.dg || F.cs)) break;")
rep("dkShadows() } drawShadows(); for (const e of enemies) if (e.g && !F.tw && !F.dg) drawEnemy(e);","dkShadows() } if (F.cs) { if (!F.patrol) drawWar(); for (const e of enemies.filter(e => e.cs).sort((a, b) => a.y - b.y)) drawEnemy(e); cnJets() } drawShadows(); for (const e of enemies) if (e.g && !F.tw && !F.dg && !F.cs) drawEnemy(e);")
rep("if (F.dg) drSky();","if (F.dg) drSky(); if (F.cs) cnSky();")
rep("if (k === p.last && k !== 'divers') k = S0","if (F.si === 3 && n > 2 && n % 16 && n % 11 && n % 13 && Math.random() < .38) k = ['roll', 'roll2', 'roll2', 'boil', 'boil', 'gtrain', m > 1.2 ? 'roll3' : 'roll', m > 2 ? 'boil2' : 'gtrain'][Math.random() * 8 | 0]; if (k === p.last && k !== 'divers') k = S0")
i=s.index("if (si === 2 && !job && !school) { F.dg = {"); s=s[:i]+"if (si === 3 && !job && !school) { F.cs = { D: 0, L: [], C: {}, R: [], train: null }; for (const k of ['roll', 'g1', 'tower', 'g2', 'loco', 'car', 'wq', 'w2', 'w3', 'w_bar', 'w_fuel', 'w_eng']) whiteOf('d_twC_' + k); for (const k of ['roll', 'tower', 'loco', 'car', 'w_tail', 'w_gun', 'w_big', 'w_eng', 'w_fuel']) sootOf('d_twC_' + k) } "+s[i:]
# the bomber's bombs: a tap drops one, the strike is on the shell counter while they're in use
rep("  const now = performance.now(); if (now - lastTap < 280) bomb(); lastTap = now;","  if (cnBombs()) { if (Math.hypot(p.x - 34, p.y - 50) < 30) { bomb(); return } cnTap(); if (!drag) { drag = p; dragId = e.pointerId } return }   // here a tap is a bomb; the strike is on the shell counter\n  const now = performance.now(); if (now - lastTap < 280) bomb(); lastTap = now;")
rep("  if (code === 'Space' || code === 'KeyX' || code === 'Enter' || code === ' ') bomb();","  if (code === 'Space' || code === 'KeyX' || code === 'Enter' || code === ' ') cnBombs() && code !== 'KeyX' ? cnTap() : bomb();")
rep("  if (p.type === 'bear' && !F.job) { F.bombT","  if (p.type === 'bear' && !F.job && !cnBombs()) { F.bombT")
rep("F.job.A.dead))));","F.job.A.dead)))) || cnBombs();")
rep("b.gone = true; if (F.job && jobBomb(b)) continue;","b.gone = true; if (F.job && jobBomb(b)) continue; if (b.wr) { cnBomb(b); continue }")
rep("const wait = F.wp || cardUp()","const wait = F.wp || cnBombs() || cardUp()")
rep("  if (it.k[0] === 'W') {","  if (it.k[0] === 'B' && it.k.length > 1) { sp('wpget', .8); grabs.push({ x: it.x, y: it.y, t: T }); bkTake(it.k.slice(1)); return }\n  if (it.k[0] === 'W') {")
rep("else if (it.k[0] === 'W') { it.vy = 58;","else if (it.k.length > 1) { it.vy = 58;")
rep("z = it.k[0] === 'W' ? 62","z = it.k.length > 1 ? 62")
rep("loadHud(); wpHud() }","loadHud(); wpHud(); if (F.cs) bkHud() }")
rep("crew: 'GROUND CREW' }, BYPLACE","crew: 'GROUND CREW', warpath: 'WARPATH' }, BYPLACE")
rep("convoy: [t + ' to drop bombs.', 'Destroy every","warpath: [t + ' to drop bombs.'], convoy: [t + ' to drop bombs.', 'Destroy every")
rep("frozendaggers|","frozendaggers|cryingsuncanyon|cryingsun|",1)
rep("  else if (JOBQ === 'frozendaggers') {","  else if (/^cryingsun/.test(JOBQ || '')) { S.sup = 160; S.cleared = { 0: true, 1: true, 2: true }; S.pilots.forEach(p => { p.kit = 1; p.up = { armor: 1, engine: 1, guns: 1 } }); (function w() { ART_READY ? loadPage(3) : setTimeout(w, 150) })() }\n  else if (JOBQ === 'frozendaggers') {")
rep("if (e.q.dk) return dkParts(e);","if (e.q.wr) return wrParts(e); if (e.q.dk) return dkParts(e);"); rep("if (e.q.dk) return dkHit(e, b);","if (e.q.wr) return wrHit(e, b); if (e.q.dk) return dkHit(e, b);")
# the bombsight, on the train
rep("    for (const b of bullets) if (b.bomb) { const im = fxImg('bomb'","    if (cnBombs() && boss.q.set) bombsight(F.y - 134);\n    for (const b of bullets) if (b.bomb) { const im = fxImg('bomb'")
open(P,'w').write(s)
p=R+'tools/timber/game.js'; s=open(p).read(); rep("if (e.q.dk) return dkParts(e);","if (e.q.wr) return wrParts(e); if (e.q.dk) return dkParts(e);"); rep("if (e.q.dk) return dkHit(e, b);","if (e.q.wr) return wrHit(e, b); if (e.q.dk) return dkHit(e, b);"); open(p,'w').write(s)
subprocess.run(['python3',R+'tools/canyon/into.py'],check=True)
