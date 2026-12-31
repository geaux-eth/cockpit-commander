# AETHERIS goes into the game (Dec 31). Art from tools/aether/pack.py and tools/grounds (ae0, ae1); code from tools/aether/game.js
import base64,subprocess,re
R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
b64=lambda f,m='image/webp':f'data:{m};base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
A={**{f'd_twE_g{k}':f'art/grounds/ae{k}.webp' for k in range(2)},**{'d_twE_'+k:f'art/aether/{k}.webp' for k in 'tow pl plF plB pg pb ms mr t th tg tb tc tq tr ta0 ta1 ta2 ta3 tk0 tk1 tk2 tk3 i0 i1 i2 i3 i4 i5 i6 beam'.split()}}
i=s.index('UIK.d_g1 = '); s=s[:i]+''.join(f"UIK.{k} = '{b64(f)}';\n" for k,f in A.items())+s[i:]
# the truck's name for its burnt picture had silently replaced the scorch marks under every wreck
s=s.replace('let truckBurnt = null; function burnt() {','let truckBurnt = null; function truckWreck() {'); s=re.sub(r'\bburnt\(\)','truckWreck()',s)
rep("/*<CANYON*/\n","/*<CANYON*/\n/*AETHER>*/\n/*<AETHER*/\n")
rep("if (si === 3 && !school) return M4_SCRIPT.map(([t, k]) => ({ t, k, d }));","if (si === 3 && !school) return M4_SCRIPT.map(([t, k]) => ({ t, k, d })); if (si === 4 && !school) return M5_SCRIPT.map(([t, k]) => ({ t, k, d }));")
rep("""boss: 'castle', c: ['#e0b100', '#fff3b0'], brief: "The Light Magic Clan zips around in sparkle craft. A helicopter's guns keep up with them.", bw: "A whole sky castle! Keep moving!\"""","""boss: 'skyfort', c: ['#e0b100', '#fff3b0'], brief: "Crystal towers stand on the islands, and gun platforms hang between them. A helicopter's guns can pick off their rotors.", bw: "That's their flying fortress. Knock out its rotors!\"""")
rep("loco: { hp: 84,","ctwr: { hp: 40, r: 25, pts: 1000, xp: 0, g: 1 }, plat: { hp: 22, r: 30, pts: 1000, xp: 0 }, mirr: { hp: 30, r: 25, pts: 900, xp: 0 }, loco: { hp: 84,")
rep("if (cnOn() && cnWave(w.k)) return;","if (cnOn() && cnWave(w.k)) return; if (aeOn() && aeWave(w.k)) return;")
rep("    if (bt === 'fort' && twOn()) {","""    if (bt === 'skyfort' && aeOn()) { if (!w.arrived) { F.air = { t: 0, name: 'TONITRUS', s: 'INCOMING ENEMY FORTRESS' }; F.ae.fast = 1; sfx.airship(); duckMusic(6.9); later.push({ t: 3.3, f: () => spawnWave({ k: 'boss', arrived: 1 }) }); return }
      const q = tnNew(); boss = addE('boss', q.x, q.y, { kind: 'tn', ae: 1, hw: 146, hh: 160, q }); const m = boss.hp = boss.maxhp = Math.round(boss.maxhp * TNHP); for (const o of q.r) o.hp = o.max = m / 4; later.push({ t: 4.6, f: () => boss && !boss.dead && say(st.bw, 3.5) }); return }
    if (bt === 'fort' && twOn()) {""")
rep("get 3() { return this[0] },","get 3() { return this[0] }, get 4() { return this[0] },")
rep("if (F.tw || F.dg || F.cs) explode(","if (F.tw || F.dg || F.cs || F.ae) explode(")
rep("if (F && F.cs) return cnOver(x, y);","if (F && F.cs) return cnOver(x, y); if (F && F.ae) return aeLand(x, y);")
rep("function land(x, y, sz, big) { const L = overLand(x, y);","function land(x, y, sz, big) { const L = overLand(x, y); if (F && F.ae && !L) { aePuff(x, y, sz * 1.7); return }")
rep("function chuteDown(q) { const L = overLand(q.x, q.y);","function chuteDown(q) { const L = overLand(q.x, q.y); if (F && F.ae && !L) { aePuff(q.x, q.y, 34); return }")
rep(": fx.push({ ripple: 1, frames: ['splash1', 'splash2', 'splash3'], x: b.x, y: b.y, t: 0, life: .55, size: 26, vy: SCR, under: 1 }); sfx.thud();",": F.ae ? aePuff(b.x, b.y, 34) : fx.push({ ripple: 1, frames: ['splash1', 'splash2', 'splash3'], x: b.x, y: b.y, t: 0, life: .55, size: 26, vy: SCR, under: 1 }); sfx.thud();")
rep("dmg *= e.tw ? 1.1 : e.dg || e.cs ? .8 : .5;","dmg *= e.tw ? 1.1 : e.dg || e.cs || e.ae ? .8 : .5;")
rep("  if (e.q && e.q.wr) { wrHurt(","  if (e.type === 'plat') { platHurt(e, dmg); return }\n  if (e.q && e.q.tn) { tnHurt(e, dmg); return }\n  if (e.q && e.q.wr) { wrHurt(")
rep("else if (e.cs) cnDown(e); else if (e.g) land","else if (e.cs) cnDown(e); else if (e.ae) aeDown(e); else if (e.g) land")
rep("  if (e.type === 'roller') drop(","  if (e.type === 'ctwr') drop(Math.random() < .5 ? 'P' : pickItem(), e.x, e.y, .35); if (e.type === 'mirr') drop(pickItem(), e.x, e.y, .35); if (e.type === 'plat') drop(pickItem(), e.x, e.y, .12);\n  if (e.type === 'roller') drop(")
rep("if (F.cs) cnStep(dt);\n","if (F.cs) cnStep(dt); if (F.ae) aeStep(dt);\n")
rep("else if (e.cs && e.type !== 'boss') updateCn(e, dt);","else if (e.cs && e.type !== 'boss') updateCn(e, dt); else if (e.ae && e.type !== 'boss' && (!e.leave || e.g)) updateAe(e, dt);")
rep("else if (e.q) e.q.wr ? updateWar(e, dt)","else if (e.q) e.q.tn ? updateTon(e, dt) : e.q.wr ? updateWar(e, dt)")
rep("if (e.cs) { drawCn(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return }","if (e.cs) { drawCn(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return } if (e.ae) { drawAe(e, e.hitT > 0 && (T * 30 | 0) % 3 === 0); return }")
rep("{ cnGround(); cnDecals() }","{ cnGround(); cnDecals() }\n  else if (F && F.ae && state !== 'ui') aeGround()")
rep("if (F && (F.tw || F.dg || F.cs)) break;","if (F && (F.tw || F.dg || F.cs || F.ae)) break;",2)
rep("cnJets() } drawShadows(); for (const e of enemies) if (e.g && !F.tw && !F.dg && !F.cs) drawEnemy(e);","cnJets() } if (F.ae) { for (const e of enemies.filter(e => e.ae && e.g).sort((a, b) => a.y - b.y)) drawEnemy(e); aeMid() } drawShadows(); for (const e of enemies) if (e.g && !F.tw && !F.dg && !F.cs && !F.ae) drawEnemy(e);")
rep("if (F.cs) cnSky(); if (F.raid)","if (F.cs) cnSky(); if (F.ae) aeSky(); if (F.raid)")
rep("if (k === p.last && k !== 'divers') k = S0","if (F.si === 4 && n > 2 && n % 16 && n % 11 && n % 13 && Math.random() < .5) k = ['arrow', 'arrow2', 'plat', 'plat2', 'tow', m > 1.2 ? 'plat3' : 'plat', 'mir', m > 2 ? 'tow2' : 'tow'][Math.random() * 8 | 0]; if (k === p.last && k !== 'divers') k = S0")
i=s.index("if (si === 3 && !job && !school) { F.cs = {"); s=s[:i]+"if (si === 4 && !job && !school) { F.ae = { D: 0, S: rnd(0, 900), I: [], F: [], B: [], want: [], gap: 60, side: 1, tn: 0 }; for (const k of ['tow', 'pl', 'pg', 'ms', 'mr', 'tr']) whiteOf('d_twE_' + k); for (const o of [['i6', 1, 330], ['i4', 0, 470], ['i2', -1, 90]]) { const q = aeIsle(o[0], o[1]); q.y = o[2] } F.ae.side = -1; F.ae.gap = 190 } "+s[i:]
rep("if (e.q && (!e.q.set || !fortHit(e, b))) continue; hurt(e, b.dmg, b.src);","if (e.q && (!e.q.set || !fortHit(e, b))) continue; if (e.ae && !e.q) aeHit(e, b); hurt(e, b.dmg, b.src);")
rep("frozendaggers|cryingsuncanyon|cryingsun|","frozendaggers|cryingsuncanyon|cryingsun|aetheris|")
rep("  else if (/^cryingsun/.test(JOBQ || '')) {","  else if (JOBQ === 'aetheris') { S.sup = 160; S.cleared = { 0: true, 1: true, 2: true, 3: true }; S.pilots.forEach(p => { p.kit = 1; p.up = { armor: 2, engine: 1, guns: 1 } }); (function w() { ART_READY ? loadPage(4) : setTimeout(w, 150) })() }\n  else if (/^cryingsun/.test(JOBQ || '')) {")
for a,b in (("if (e.q.wr) return wrParts(e);","if (e.q.tn) return tnParts(e); if (e.q.wr) return wrParts(e);"),("if (e.q.wr) return wrHit(e, b);","if (e.q.tn) return tnHit(e, b); if (e.q.wr) return wrHit(e, b);")): rep(a,b)
rep("window.__game = { cnTap:","window.__game = { aeP: e => aePath(e), tnR: () => { const q = boss && boss.q; return q && q.tn && q.bm ? [q.g[0], q.g[7]].filter(o => !o.dead).map(o => tnRay(q, o)) : [] }, tnP: () => boss && boss.q && boss.q.tn && boss.q.set && !boss.sink ? tnParts(boss) : [], cnTap:")
open(P,'w').write(s)
p=R+'tools/timber/game.js'; s=open(p).read()
for a,b in (("if (e.q.wr) return wrParts(e);","if (e.q.tn) return tnParts(e); if (e.q.wr) return wrParts(e);"),("if (e.q.wr) return wrHit(e, b);","if (e.q.tn) return tnHit(e, b); if (e.q.wr) return wrHit(e, b);")): rep(a,b)
open(p,'w').write(s); subprocess.run(['python3',R+'tools/aether/into.py'],check=True)
