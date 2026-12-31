# makes a scaled copy of the canyon's code and the shared sizes: everything on the ground is drawn GS times the size it would be beside your plane
import json; R='/home/claude/cockpit-commander/'
def canyon(GS,PX):
    g=open(R+'tools/canyon/game.js').read(); L=json.load(open(R+'tools/canyon/land.json')); q=g.index('/*CNL>*/'); w=g.index('/*<CNL*/'); g=g[:q+8]+', '.join(f"{k}: '{','.join(v)}'.split(',')" for k,v in L.items())+g[w:]
    m=PX*GS   # game pixels a metre, on the ground
    ZR,ZB,ZT,ZW=11*m/106,13*m/82,18*m/142,17.5*m/96
    def rep(a,b,n=1):
        nonlocal g; assert g.count(a)==n,(g.count(a),a[:100]); g=g.replace(a,b)
    rep("const CNSEQ =",f"const GS = {GS}, ZR = {ZR:.4f}, ZB = {ZB:.4f}, ZT = {ZT:.4f}, ZW = {ZW:.4f};\nconst CNSEQ =")
    # steamroller
    rep("r[0] + 32, Math.max(r[0] + 32, r[1] - 32)","r[0] + 8 + 32 * ZR, Math.max(r[0] + 8 + 32 * ZR, r[1] - 8 - 32 * ZR)",2)
    rep("{ cs: 1, hw: 24, hh: 46,","{ cs: 1, hw: Math.max(13, 24 * ZR), hh: Math.max(17, 46 * ZR),")
    rep("(L.length > 1 ? 74 : 132)","(24 + (L.length > 1 ? 74 : 132) * ZR)"); rep("o.y - e.y < 122 && Math.abs(o.x - e.x) < 56","o.y - e.y < 122 * ZR + 6 && Math.abs(o.x - e.x) < 56 * ZR")
    rep("puffAt(e.x + rnd(-2, 2), e.y - 66, rnd(-4, 8), -16, rnd(14, 21), .8)","puffAt(e.x + rnd(-1, 1), e.y - 66 * ZR, rnd(-4, 6), -10, rnd(18, 26) * ZR, .7)")
    rep("twShot({ type: 'tank', x: e.x, y: e.y - 40, up: 0 }, g, 34, 3,","twShot({ type: 'tank', x: e.x, y: e.y - 40 * ZR, up: 0 }, g, 34 * ZR, 3 * ZR,")
    rep("twCell('C_roll', Math.floor(e.ph) % 4, 4, e.x, e.y, 70, 150, 1, 0, hit)","twCell('C_roll', Math.floor(e.ph) % 4, 4, e.x, e.y, 70, 150, ZR, 0, hit)"); rep("k = 4 * (e.kick || 0); twCell('C_gn1'","k = 4 * ZR * (e.kick || 0); twCell('C_gn1'"); rep("e.y - 42 - Math.cos(a) * k, 100, 100, .92,","e.y - 42 * ZR - Math.cos(a) * k, 100, 100, .92 * ZR,")
    # boiler tower and its jet: the jet keeps its reach and gets thinner
    rep("e.y, 114, 104, 1, e.s < 0, hit)","e.y, 114, 104, ZB, e.s < 0, hit)"); rep("cnLand(s < 0 ? 44 : W - 44, y)","cnLand(s < 0 ? 10 + 44 * ZB : W - 10 - 44 * ZB, y)"); rep("s < 0 ? 42 : W - 42, y, { cs: 1, hw: 36, hh: 34,","s < 0 ? 10 + 42 * ZB : W - 10 - 42 * ZB, y, { cs: 1, hw: Math.max(15, 36 * ZB), hh: Math.max(15, 34 * ZB),")
    rep("jx = e.x + e.s * 42, jy = e.y - 3;","jx = e.x + e.s * 42 * ZB, jy = e.y - 3 * ZB;"); rep("drawJet(e.x + e.s * 42, e.y - 3, e.s > 0 ? 0 : Math.PI, .86,","drawJet(e.x + e.s * 42 * ZB, e.y - 3 * ZB, e.s > 0 ? 0 : Math.PI, .86,")
    rep("rnd(-6, 6), rnd(12, 20), .4)","rnd(-6, 6), rnd(16, 26) * ZB, .4)")
    rep("cx.scale(z, fl ? -z : z); cx.drawImage(im, i % 3 * 600","cx.scale(z, (fl ? -z : z) * JW); cx.drawImage(im, i % 3 * 600") if "fl ? -z : z" in g else rep("cx.scale(z, z); cx.drawImage(im, i % 3 * 600","cx.scale(z, z * JW); cx.drawImage(im, i % 3 * 600")
    rep("const jetF =",f"const JW = {min(1,.35+.6*GS):.3f}, jetF =")
    # gun train
    rep("[0, 124, 222]","[0, 124 * ZT, 222 * ZT]",2); rep("x: d > 0 ? -86 : W + 86","x: d > 0 ? -86 * ZT : W + 86 * ZT"); rep("y - 9, { cs: 1, tr, i","y - 9 * ZT, { cs: 1, tr, i"); rep("hw: i ? 46 : 68, hh: 26,","hw: (i ? 46 : 68) * ZT, hh: Math.max(13, 26 * ZT),"); rep("e.y = r.y - 9;","e.y = r.y - 9 * ZT;")
    rep("e.y, e.i ? 112 : 168, 90, 1, fl, hit)","e.y, e.i ? 112 : 168, 90, ZT, fl, hit)"); rep("e.y - 6, 100, 100, 1, 0, hit) } }","e.y - 6 * ZT, 100, 100, ZT * 1.1, 0, hit) } }"); rep("y: e.y - 6, up: 0 }, g, 25, 3,","y: e.y - 6 * ZT, up: 0 }, g, 25 * ZT, 3 * ZT,")
    rep("puffAt(r.x + r.d * 42, r.y - 34, -r.d * 26, -24, rnd(18, 28), .9)","puffAt(r.x + r.d * 42 * ZT, r.y - 34 * ZT, -r.d * 26, -16, rnd(24, 36) * ZT, .9)")
    a=g.index("for (const x of [-66, 426 - .5])"); b=g.index("}\n",g.index("for (const x of [-66]) cx.drawImage",a)); g=g[:a]+"const tw = 492 * ZT, th = 134 * ZT; for (let x = -20; x < W + 20; x += tw - .5) { if (sh) { cx.save(); cx.globalAlpha *= .3; cx.drawImage(sh, x + 8 * ZT, r.y - th / 2 + 14 * ZT, tw, th); cx.restore() } } for (let x = -20; x < W + 20; x += tw - .5) cx.drawImage(im, x, r.y - th / 2, tw, th) "+g[b:]
    # what's left on the ground
    rep("burnt(d.x, d.y - 8, 26, .45); sootCell('roll', 1, 4, d.x, d.y, 70, 150)","burnt(d.x, d.y - 8 * ZR, 26 * ZR, .45); sootCell('roll', 1, 4, d.x, d.y, 70, 150, 0, 0, ZR)")
    rep("burnt(d.x, d.y, 38, .5); sootCell('tower', 7, 4, d.x, d.y, 114, 104, d.fl)","burnt(d.x, d.y, 38 * ZB, .5); sootCell('tower', 7, 4, d.x, d.y, 114, 104, d.fl, 0, ZB)")
    rep("burnt(d.x, d.y, 24, .5); sootCell(d.i ? 'car' : 'loco', 0, 1, d.x, d.y, d.i ? 112 : 168, 90, d.fl, d.r)","burnt(d.x, d.y, 24 * ZT, .5); sootCell(d.i ? 'car' : 'loco', 0, 1, d.x, d.y, d.i ? 112 : 168, 90, d.fl, d.r, ZT)")
    rep("d.w, d.h, 0, d.r, .74)","d.w, d.h, 0, d.r, .82)"); rep("size: d.k === 'war' ? rnd(34, 54) : rnd(22, 34), under: 1 })","size: d.k === 'war' ? rnd(34, 54) * ZW : rnd(30, 44) * GS, under: 1 })"); rep("x: d.x + rnd(-12, 12), y: d.y + rnd(-16, 6), vx: rnd(4, 16)","x: d.x + rnd(-10, 10) * GS, y: d.y + rnd(-14, 4) * GS, vx: rnd(4, 14)")
    rep("land(x, y, 44, true); later.push({ t: .12, f: () => explode(x, y - 24, true, 62) })","land(x, y, 60 * GS, true); later.push({ t: .12, f: () => explode(x, y - 24 * ZR, true, 74 * GS) })"); rep("explode(x + 6, y - 8, true, 96)","explode(x + 3, y - 4, true, 110 * GS)"); rep("rnd(30, 48), .9) } later","rnd(38, 56) * GS, .9) } later"); rep("Math.cos(a) * rnd(60, 120), Math.sin(a) * rnd(50, 100)","Math.cos(a) * rnd(60, 120) * GS, Math.sin(a) * rnd(50, 100) * GS")
    rep("Math.cos(a) * 90, Math.sin(a) * 70, rnd(30, 44), .9)","Math.cos(a) * 90 * GS, Math.sin(a) * 70 * GS, rnd(38, 52) * GS, .9)")
    # WARPATH: every measurement of hers in one go
    a=g.index("const WRC = ["); b=g.index("];",a)+2; g=g[:a]+g[a:b].replace("const WRC = [","const WRC0 = [")+"\nconst WRC = WRC0.map((c, i) => ({ im: c.im, w: c.w, h: c.h, off: c.off * ZW, y: WRYS[i], b: c.b.map(v => v * ZW), p: c.p.map(([k, x, y, f, w, h]) => [k, x * ZW, y * ZW, f, Math.max(k === 'w' ? 12 : 17, w * ZW), Math.max(k === 'w' ? 12 : 17, h * ZW)]) }));"+g[b:]
    ys=[round(c+(1-ZW)*k) for c,k in ((222,190),(236,175),(222,160),(208,110),(178,40))]; rep("const WRC0 = [",f"const WRYS = {ys};\nconst WRC0 = [")
    rep("Math.abs(b.x - q.x) > 54","Math.abs(b.x - q.x) > 54 * ZW"); rep("Math.abs(X - q.x) > 50 + m","Math.abs(X - q.x) > 50 * ZW + m"); rep("m = big ? 40 : 10","m = big ? 34 : 12"); rep("Math.max(40, o.h * .8)","Math.max(26, o.h * .8)")
    for a,b in (("wrShot(x, y, g, 44, 4, 11,","wrShot(x, y, g, 44 * ZW, 4, 11 * ZW,"),("wrShot(x, y, o.ang, 44, 2, 14,","wrShot(x, y, o.ang, 44 * ZW, 2, 14 * ZW,"),("wrShot(x, y, g, 30, 2, 5,","wrShot(x, y, g, 30 * ZW, 2, 5 * ZW,"),("wrShot(x, y, g, 38, 3, 8,","wrShot(x, y, g, 38 * ZW, 3, 8 * ZW,"),("wrShot(q.x + o.vs * 40, Y + 84, clamp(Math.atan2(F.x - q.x - o.vs * 40, F.y - Y - 84), -1, 1), 10,","wrShot(q.x + o.vs * 40 * ZW, Y + 84 * ZW, clamp(Math.atan2(F.x - q.x, F.y - Y - 84 * ZW), -1, 1), 10 * ZW,"),
      ("YY = wrY(q, i) + 70","YY = wrY(q, i) + 70 * ZW"),("-19 : 19, yy = Y - 62 + (o.n % 3) * 26;","-19 * ZW : 19 * ZW, yy = Y + (-62 + (o.n % 3) * 26) * ZW;"),("[[-20, 132, Math.PI / 2 + .05, 1.45], [20, 132, Math.PI / 2 - .05, 1.45]]","[[-20 * ZW, 132 * ZW, Math.PI / 2 + .05, 1.45], [20 * ZW, 132 * ZW, Math.PI / 2 - .05, 1.45]]"),("[[-52, 60, Math.PI / 2 + .3, 1.72], [52, 60, Math.PI / 2 - .3, 1.72]]","[[-52 * ZW, 60 * ZW, Math.PI / 2 + .3, 1.6], [52 * ZW, 60 * ZW, Math.PI / 2 - .3, 1.6]]"),
      ("q.x + (n % 2 ? 19 : -19), y: wrY(q, 4) - 62 + (n >> 1) * 26 - 8, vx: rnd(-20, 20), vy: 70, t: 0, life: 1.1, size: rnd(24, 40)","q.x + (n % 2 ? 19 : -19) * ZW, y: wrY(q, 4) + (-62 + (n >> 1) * 26 - 8) * ZW, vx: rnd(-14, 14), vy: 60, t: 0, life: 1.1, size: rnd(26, 42) * ZW"),
      ("Math.abs(l.x - W / 2) > 100","Math.abs(l.x - W / 2) > 100 * ZW"),
      # drawing
      ("y0 - 196; y > -196; y -= 195.6","y0 - LH; y > -LH; y -= LH - .4"),("cx.drawImage(sh, q.x - 112 + 13, y + 16, 224, 196)","cx.drawImage(sh, q.x - LW / 2 + 13 * ZW, y + 16 * ZW, LW, LH)"),("cx.drawImage(im, q.x - 112, y, 224, 196)","cx.drawImage(im, q.x - LW / 2, y, LW, LH)"),("function drawLine4(q) {","const LW = 224 * ZW, LH = 196 * ZW;\nfunction drawLine4(q) {"),("q.x, y0 + 6, 264, 184)","q.x, y0 + 6 * ZW, 264, 184, ZW)"),
      ("twCell('C_' + k, 0, 1, x, y, w, h), wob","twCell('C_' + k, 0, 1, x, y, w, h, ZW), wob"),("sootCell(R.im, 0, 1, x, y, R.w, R.h) }","sootCell(R.im, 0, 1, x, y, R.w, R.h, 0, 0, ZW) }"),("kk = 5 * (o.kick || 0)","kk = 5 * ZW * (o.kick || 0)"),("burnt(X, Y, o.k === 'w' ? 14 : 27, .75)","burnt(X, Y, (o.k === 'w' ? 14 : 27) * ZW, .75)"),("const z = o.k === 'w' ? 22 : 34;","const z = (o.k === 'w' ? 22 : 34) * ZW;"),
      ("198, 158, 1, 0, bl(o))","198, 158, ZW, 0, bl(o))"),("92, 92, 1, 0, bl(o))","92, 92, ZW, 0, bl(o))"),("132, 118, 1, 0, bl(o))","132, 118, ZW, 0, bl(o))"),("x, y - 12 * Math.min(1, o.kick || 0), 80, 238, 1, 0, bl(o))","x, y - 12 * ZW * Math.min(1, o.kick || 0), 80, 238, ZW, 0, bl(o))"),("x - R.w / 2, y - R.h / 2, R.w, R.h); cx.restore() } }","x - R.w * ZW / 2, y - R.h * ZW / 2, R.w * ZW, R.h * ZW); cx.restore() } }"),
      ("z = 30 + (n * 13 % 19), fx0 = x + [-30, 26, -8, 34, -36, 12, -20][n], fy = y + (R.b[0] + R.b[1]) / 2 + (n / 6 - .5) * (R.b[1] - R.b[0] - 40)","z = (30 + (n * 13 % 19)) * ZW, fx0 = x + [-30, 26, -8, 34, -36, 12, -20][n] * ZW, fy = y + (R.b[0] + R.b[1]) / 2 + (n / 6 - .5) * (R.b[1] - R.b[0] - 40 * ZW)"),("q.r0 = ","q.r0 = ")): 
        if a in g: rep(a,b)
        else: assert a=="q.r0 = ",a
    import re
    for a,b in (('ZR','ZRO'),('ZB','ZBO'),('ZT','ZTR'),('ZW','ZWP'),('GS','GNDZ'),('LW','LWP'),('LH','LHP')): g=re.sub(r'\b'+a+r'\b',b,g)
    return g
def page(GS,PX=5.7,squad=1):
    s=open('/home/claude/deploytest/index.html').read(); a,b='/*CANYON>*/\n','/*<CANYON*/'; i=s.index(a)+len(a); j=s.index(b); s=s[:i]+canyon(GS,PX)+s[j:]
    s=s.replace('/*<CANYON*/','window.__ev = s => eval(s);\n/*<CANYON*/',1)
    off=(1-GS)/.7
    for a,b in (("CHZ = .36",f"CHZ = {GS}"),("SHD = { k: .3, dx: 27, dy: 56 }",f"SHD = {{ k: {GS}, dx: {27*off:.1f}, dy: {56*off:.1f} }}"),("fallK = u => .2 + .8",f"fallK = u => {GS} + {1-GS:.3f}"),("set: 'fighter', fw: 230, span: 56, mounts: [[114.3, 12.3]], prop: 32","set: 'fighter', fw: 230, span: 63, mounts: [[114.3, 12.3]], prop: 36"),("FOOT = { cock: 58","FOOT = { cock: 65"),
      ("roller: { hp: 44,",f"roller: {{ hp: {44 if GS>.99 else 22},"),("boil: { hp: 40,","boil: { hp: 34,")):
        assert s.count(a)==1,a; s=s.replace(a,b)
    return s
def now():   # as it is today
    s=open('/home/claude/deploytest/index.html').read(); return s.replace('/*<CANYON*/','window.__ev = s => eval(s);\n/*<CANYON*/',1)
if __name__=='__main__':
    import sys
    import os
    for n,g in (('N',0),('A',.85),('B',.66),('C',.5)): os.makedirs(f'/home/claude/scl/{n}',exist_ok=True); [os.path.lexists(f'/home/claude/scl/{n}/{x}') or os.symlink(f'/home/claude/deploytest/{x}',f'/home/claude/scl/{n}/{x}') for x in os.listdir('/home/claude/deploytest') if x!='index.html']; open(f'/home/claude/scl/{n}/index.html','w').write(page(g) if g else now()); print(n,'px a metre on the ground',round(5.7*g,2))
