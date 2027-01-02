# TONITRUS at its real size, 115 m across (GEAUX, Jan 1, 10:04 pm: "the fortress should be much bigger compared to the fighter"), and the storm is in the mission ("I like the dark fight tho. That's good")
import json,re,base64
R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read(); G=R+'tools/aether/game.js'; g=open(G).read(); A=json.load(open(R+'tools/aether/big_arms.json'))
def rep(a,b,n=1):
    global g; assert g.count(a)==n,(g.count(a),a[:100]); g=g.replace(a,b)
rep("const aeStorm = () => TESTCOPY && /[?&]dark\\b/.test(location.search), STORM","const STORM")
g=re.sub(r"const AEO = \{.*?\};","const AEO = "+json.dumps(A).replace('"','')+";\nconst TNZ = 2.3;   // how big TONITRUS is: its places are all given for 9 px a unit, and this makes it 115 m from rotor to rotor by the one scale. Too big for the screen: you fly along it and over it",g,count=1,flags=re.S)
rep("x: W / 2, y: -230, z: 1, zt: 1,","x: W / 2, y: -400, z: TNZ, zt: TNZ, side: 1, sw: 9,")
rep("    const BB","    const BB") if "    const BB" in g else None
# rounds find a rotor; over the decks they pass by
rep("< 46 * q.z) { e.part = o; e.lx = b.x; e.ly = b.y; return true } } const dx = (b.x - q.x) / q.z, dy = (b.y - q.y) / q.z; if (Math.abs(dx) < 74 && dy > -56 && dy < 104 - Math.abs(dx) * .6) { e.part = 0; e.lx = b.x; e.ly = b.y; b.dmg = 0; if (Math.random() < .2) sfx.clink(); return true } return false }","< 44 * q.z) { e.part = o; e.lx = b.x; e.ly = b.y; return true } } return false }")
rep("// rounds that strike the walls do nothing: it's the rotors that hold it up","// it's the rotors that hold it up: rounds go over the walls and the decks")
# which rotors it can be made to lose now: the front two, then it sinks and slides under you, and the back two come down the screen
rep("const tnLive = q => q.r.filter(o => !o.dead),","const tnLive = q => q.r.filter(o => !o.dead), tnFront = q => q.r.some(o => !o.dead && o.y > 0), tnNow = q => q.r.filter(o => !o.dead && (o.y > 0) === tnFront(q)),\n  tnEmit = q => { const E = [q.g[0], q.g[7]].filter(o => !o.dead); return E.length ? E : tnFront(q) ? [] : [q.top = q.top || { k: 's', x: 0, y: -50 }] },   // what can send a beam: the two crystals over the gate; once they're gone, the storm crystal itself\n ")
rep("const q = e.q, L = tnLive(q); return L.length ? L.map(","const q = e.q, L = tnNow(q); return L.length ? L.map(")
rep("x(p => p","x(p => p") if "x(p => p" in g else None
rep("explode(x + rnd(-14, 14), y + rnd(-10, 10), m < .5, 58)","explode(x + rnd(-40, 40), y + rnd(-30, 30), m < .5, 96)")
rep("for (let n = 0; n < 6; n++) later.push({ t: n * .08, f: () => explode(x + rnd(-26, 26), y + rnd(-20, 20), n % 2 === 0, rnd(60, 108)) }); F.ae.F.push({ k: 'tr', big: 1, x, y, vx: s * 96, vy: o.y > 0 ? 60 : -70,","for (let n = 0; n < 11; n++) later.push({ t: n * .075, f: () => explode(x + rnd(-64, 64), y + rnd(-48, 48), n % 2 === 0, rnd(70, 150)) }); F.ae.F.push({ k: 'tr', big: 1, z: q.z, x, y, vx: s * 96, vy: o.y > 0 ? 60 : -70,")
rep("planksC(bx0, by0, 12, 230);","planksC(bx0, by0, 20, 300);")
rep("explode(X, Y, true, 78); if (G.k === 'c') shards(X, Y, 12, 210)","explode(X, Y, true, 130); explode(X + rnd(-24, 24), Y + rnd(-20, 20), false, 80); if (G.k === 'c') shards(X, Y, 18, 260)")
rep("q.zt -= .07; q.rt = s * .1 *","q.zt -= .09; q.sw = 0; q.rt = s * .05 *")
# moving: it slides so that the next rotor comes across in front of you; with the front two gone it goes down and under you
rep("const n = tnLive(q).length, ty = 176 + (4 - n) * 9;","const n = tnLive(q).length, fr = tnFront(q), N = tnNow(q); q.sw = (q.sw ?? 9) - (q.bm ? 0 : dt); if (q.sw <= 0 || N.length && !N.some(o => o.x * q.side > 0)) { const h = N.filter(o => o.x * q.side < 0); if (h.length) q.side *= -1; q.sw = 8 } const gx = W / 2 - q.side * 96 * q.z * .6, ty = fr ? 2 : 322;")
rep("* .008 * (5 - n) - q.rot)","* .004 * (5 - n) - q.rot)")
rep("x: x + rnd(-6, 6), y: y + rnd(-6, 6), vx: rnd(-10, 10), vy: SCR * .6, t: 0, life: 1.1, size: rnd(26, 42)","x: x + rnd(-14, 14), y: y + rnd(-14, 14), vx: rnd(-12, 12), vy: SCR * .6, t: 0, life: 1.3, size: rnd(46, 84)")
rep("explode(q.x + rnd(-80, 80) * q.z, q.y + rnd(-50, 90) * q.z, Math.random() < .6, rnd(50, 104))","explode(q.x + rnd(-80, 80) * q.z, q.y + rnd(-50, 90) * q.z, Math.random() < .6, rnd(70, 160))")
rep("gather(x, y, dt, 90, 70); q.hot","gather(x, y, dt, 120, 130); q.hot")
rep("q.zt = .62; q.rot","q.zt = 1.5; q.rot"); rep("x: q.x + rnd(-60, 60) * q.z, y: q.y + 90 * q.z, vx: rnd(-14, 14), vy: 60, t: 0, life: 1.3, size: rnd(40, 72)","x: q.x + rnd(-70, 70) * q.z, y: q.y + 90 * q.z, vx: rnd(-14, 14), vy: 60, t: 0, life: 1.5, size: rnd(70, 130)")
rep("if (q.y < -260) kill(e); return }","if (q.y < -165 * q.z - 40) kill(e); return }")
rep("q.x = W / 2 + (q.set ? Math.sin((q.t - q.t0) * .42) * 26 : 0); if (!q.set) { q.y += Math.min((ty - q.y) * 1.1, 130) * dt;","{ const wx = (q.set ? gx : W / 2) + Math.sin(q.t * .5) * 16, v = clamp((wx - q.x) * .9, -62, 62) * (q.bm ? .15 : 1); q.vx = (q.vx || 0) + (v - (q.vx || 0)) * Math.min(1, dt * 1.6); q.x += q.vx * dt } if (!q.set) { q.y += Math.min((ty - q.y) * 1.1, 150) * dt;")
rep("} else q.y += (ty + Math.sin(q.t * .8) * 6 - q.y) * Math.min(1, dt * 1.4);","} else { const v = clamp((ty + Math.sin(q.t * .8) * 6 - q.y) * 1.2, -90, 90); q.vy = (q.vy || 0) + (v - (q.vy || 0)) * Math.min(1, dt * 1.5); q.y += q.vy * dt }")
# a gun fires only when you can see it, and never from right underneath you
rep("if (o.fire <= 0) { const g = Math.round(o.ai) % 24","if (o.fire <= 0 && (x < 6 || x > W - 6 || y < 24 || Math.hypot(F.x - x, F.y - y) < 130)) o.fire = .3; if (o.fire <= 0) { const g = Math.round(o.ai) % 24")
rep("q.gf -= dt * k; if (q.gf <= 0 && !beam) {","q.gf -= dt * k; if (q.gf <= 0 && !beam && q.y + q.gy * q.z < F.y - 130) {")
rep("big ? .3 : .05); forceKind = null; sp('batt', .35, .1, 1.1)","big ? .3 : .12); forceKind = null; sp('batt', .45, .1, .85)")
rep("const C = [q.g[0], q.g[7]].filter(o => !o.dead);","const C = tnEmit(q);")
rep("s: C.length > 1 && q.bn % 3 === 0 ? [side, side] : null","s: C.length > 1 && q.bn % 3 === 0 || C[0].k === 's' ? [side, side] : null")
rep("gather(x, y - 8, dt, 50, 36)","gather(x, y - 8 * q.z, dt, 80, 80)"); rep("raySparks(x, y - 8, dt); if (rayHits(tnRay(q, o), 6))","raySparks(x, y - 8 * q.z, dt); if (rayHits(tnRay(q, o), 9))")
rep("[x, y0] = tnAt(q, o), y = y0 - 8,","[x, y0] = tnAt(q, o), y = y0 - 8 * q.z,")
rep("for (const o of [q.g[0], q.g[7]]) { if (o.dead) continue; const r = tnRay(q, o);","for (const o of tnEmit(q)) { const r = tnRay(q, o);"); rep("beamRay(r, .66,","beamRay(r, 1.02,"); rep("halo(r[0], r[1], 30) } } }","halo(r[0], r[1], 54) } } }")
# the spire only joins in when its crystal isn't about to send the beam
rep("if (q.st <= 0 && !beam) {","if (q.st <= 0 && !q.bm) {")
# drawing: finer pictures, its own cell reader, and the storm's tint done on a screen-sized sheet
rep("let tonC = null; function drawTon() {","const tnCell = (k, i, cols, x, y, w, h) => { const im = UI['d_twE_' + k]; if (!sprOk(im)) return; const cw = im.naturalWidth / cols, ch = cw * h / w; cx.drawImage(im, i % cols * cw, (i / cols | 0) * ch, cw, ch, x - w / 2, y - h / 2, w, h) };\nlet tonC = null; function drawTon() {")
i=g.index("const B = 380,"); j=g.index("cx = g; try {",i)
g=g[:i]+"const k = Math.min(2, Math.hypot(cx.getTransform().a, cx.getTransform().b)); tonC = tonC || document.createElement('canvas'); const n = Math.ceil(W * k), m = Math.ceil(H * k); if (tonC.width !== n || tonC.height !== m) { tonC.width = n; tonC.height = m } const g = tonC.getContext('2d'), c0 = cx; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, n, m); g.setTransform(k, 0, 0, k, 0, 0); "+g[j:]
rep("g.fillRect(0, 0, n, n); if (lit","g.fillRect(0, 0, n, m); if (lit"); rep("g.fillRect(0, 0, n, n) } g.globalC","g.fillRect(0, 0, n, m) } g.globalC"); rep("cx.drawImage(tonC, x0, y0, B, B) }","cx.drawImage(tonC, 0, 0, W, H) }")
i=g.index("function drawTon0()"); t=g[i:]; t=t.replace("aeC(","tnCell("); t=t.replace("q.hot || q.bm && q.bm.t < 3 && q.bm.t > .5 && 0 ?","q.hot || q.bm && q.bm.t > .5 && tnEmit(q)[0].k === 's' ?"); g=g[:i]+t
rep("halo(x, y, 40 + rnd(0, 8))","halo(x, y, 84 + rnd(0, 14))")
# our own shadow falls on its decks
rep("if (e.type === 'boss') { drawTon(hit); return }","if (e.type === 'boss') { drawTon(hit); const q = e.q; if (q.tn && state !== 'dead' && Math.abs(F.x - q.x) < 92 * q.z && F.y > q.y - 70 * q.z && F.y < q.y + 125 * q.z) shadeP(cur().p, F.x, F.y); return }")
rep("n = o.k === 'pb' ? 40 : 144;","n = o.k === 'pb' ? 40 : 144 * (o.z || 1);")
open(G,'w').write(g)
def R2(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
R2("if (aeStorm()) { F.ae.storm = 1; F.ae.L = [] }","F.ae.storm = 1; F.ae.L = [];"); R2("&& F.ae.storm) F.ae.dk = 1;",") F.ae.dk = 1;")
R2("{ kind: 'tn', ae: 1, hw: 146, hh: 160, q }","{ kind: 'tn', ae: 1, hw: 360, hh: 380, q }")
R2("if (!e.dead && !e.g && !e.leave && touches(e.x, e.y, e.r * .72))","if (!e.dead && !e.g && !e.leave && !(e.q && e.q.tn) && touches(e.x, e.y, e.r * .72))")
i=s.index("tnR: () =>"); print(s[i:i+400])
for k in 't th tg tb tc tr tq ta0 ta1 ta2 ta3 tk0 tk1 tk2 tk3'.split():
    t=f"UIK.d_twE_{k} = '"; i=s.index(t)+len(t); j=s.index("'",i); s=s[:i]+'data:image/webp;base64,'+base64.b64encode(open(f'{R}art/aether/{k}.webp','rb').read()).decode()+s[j:]
open(P,'w').write(s)
