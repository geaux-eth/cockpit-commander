# Puts the 3D models into the game's art places (GEAUX, Dec 25: "I want to mix the styles"). Run after ui3_apply.py. Usage: models_apply.py in.html out.html
import sys,base64,json,cv2,numpy as np
s=open(sys.argv[1]).read(); A='art/models/'
def b64(f): return 'data:image/webp;base64,'+base64.b64encode(open(A+f,'rb').read()).decode()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
R=json.load(open(A+'relief.json')); CAP=dict(fighter=.17,bomber=.13,heli=.34,m1=.2); out={}
for k,d in R.items():
    h=np.frombuffer(base64.b64decode(d['b']),np.uint8).reshape(64,64)/255*(d['hi']-d['lo'])+d['lo']; h=np.clip(np.minimum(h,h[:,::-1]),0,CAP[k])
    if k=='m1': h=h[::-1]      # the Gnome's picture points down the screen
    h=cv2.GaussianBlur(h.astype(np.float32),(0,0),sigmaX=1.0,sigmaY=3.2)   # long and even from nose to tail, so the body never wobbles
    out[k]=[CAP[k],base64.b64encode(np.round(h/CAP[k]*255).astype(np.uint8)[::2,::2].tobytes()).decode()]
# ---- art
r("const SPR = {}; for (const k in SPR_SRC)","Object.assign(SPR_SRC.fx, "+json.dumps({f'pu{k}':b64(f'pu_{k}.webp') for k in 'PSBHF'})+");   // power-ups: 12 frames each, turned in 3D\nconst SPR = {}; for (const k in SPR_SRC)")
# ---- the drawn planes roll: each drawing is laid over its 3D model's heights and turned about its own length
r("function drawBody(p, t, fx) {","""const RELIEF = """+json.dumps(out)+""", RSTEP = 3, rolled = new WeakMap();
for (const k in RELIEF) RELIEF[k][1] = Uint8Array.from(atob(RELIEF[k][1]), c => c.charCodeAt(0));
function rollIm(im, key, deg) {
  const q = Math.round(deg / RSTEP) * RSTEP; if (!q || !RELIEF[key] || !sprOk(im)) return im;
  let m = rolled.get(im); if (!m) rolled.set(im, m = {}); if (m[q]) return m[q]; if (m.no) return im;
  try {
    const W = im.naturalWidth, H = im.naturalHeight, c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0);
    const a = x.getImageData(0, 0, W, H), al = a.data, o = x.createImageData(W, H), [cap, hm] = RELIEF[key];
    let x0 = W, x1 = 0, y0 = H, y1 = 0; for (let y = 0; y < H; y++) for (let i = 0; i < W; i++) if (al[(y * W + i) * 4 + 3] > 40) { if (i < x0) x0 = i; if (i > x1) x1 = i; if (y < y0) y0 = y; if (y > y1) y1 = y }
    const bw = x1 - x0 + 1, bh = y1 - y0 + 1, mid = (x0 + x1) / 2, cs = Math.cos(q * Math.PI / 180), sn = Math.sin(q * Math.PI / 180), far = bw * 3.2;
    const hgt = (i, y) => { const u = clamp((i - x0) / bw * 32 - .5, 0, 31), v = clamp((y - y0) / bh * 32 - .5, 0, 31), a0 = u | 0, b0 = v | 0, a1 = Math.min(31, a0 + 1), b1 = Math.min(31, b0 + 1), f = u - a0, g = v - b0; return ((hm[b0 * 32 + a0] * (1 - f) + hm[b0 * 32 + a1] * f) * (1 - g) + (hm[b1 * 32 + a0] * (1 - f) + hm[b1 * 32 + a1] * f) * g) / 255 * cap * bw };
    // each row slides sideways by its height and is poured back into whole pixels; the drawing never folds over itself, so its own black outlines stay clean
    const X = new Float32Array(W + 2), acc = new Float32Array((W + 2) * 4), least = .3;
    for (let y = y0; y <= y1; y++) { for (let i = x0; i <= x1 + 1; i++) { const h = hgt(i, y), dx = i - .5 - mid; X[i] = mid + .5 + (dx * cs + h * sn) * (1 + (h * cs - dx * sn) / far) }
      if (sn > 0) for (let i = x0 + 1; i <= x1 + 1; i++) X[i] = Math.max(X[i], X[i - 1] + least); else for (let i = x1; i >= x0; i--) X[i] = Math.min(X[i], X[i + 1] - least);
      acc.fill(0); for (let i = x0; i <= x1; i++) { const n = (y * W + i) * 4, av = al[n + 3] / 255; if (!av) continue; const l = X[i], r = X[i + 1];
        for (let j = Math.max(0, Math.floor(l)); j < Math.min(W, Math.ceil(r)); j++) { const cov = (Math.min(j + 1, r) - Math.max(j, l)) * av, m = j * 4; acc[m] += al[n] * cov; acc[m + 1] += al[n + 1] * cov; acc[m + 2] += al[n + 2] * cov; acc[m + 3] += cov } }
      for (let j = 0; j < W; j++) { const m = j * 4, v = acc[m + 3], n = (y * W + j) * 4; if (v > .01) { o.data[n] = acc[m] / v; o.data[n + 1] = acc[m + 1] / v; o.data[n + 2] = acc[m + 2] / v; o.data[n + 3] = Math.min(1, v) * 255 } } }
    x.putImageData(o, 0, 0); c.naturalWidth = W; c.naturalHeight = H; c.complete = true; return m[q] = c
  } catch (e) { m.no = 1; return im }
}
function drawBody(p, t, fx) {""")
r("k = B.len ? B.len / B.fh : B.span / B.fw, w = im.naturalWidth * k, h = im.naturalHeight * k;\n  if (sprOk(base.shadow)) cx.drawImage(base.shadow, -w / 2 + 10, -h / 2 + 20, w * .92, h * .92);",
  "k = B.len ? B.len / B.fh : B.span / B.fw, w = im.naturalWidth * k, h = im.naturalHeight * k, rl = fx && fx.roll || 0, rc = Math.cos(rl * Math.PI / 180), rs = Math.sin(rl * Math.PI / 180); if (rl) im = rollIm(im, B.set, rl);\n  if (sprOk(base.shadow)) cx.drawImage(base.shadow, -w / 2 * rc + 10, -h / 2 + 20, w * .92 * rc, h * .92);")
r("f = fx ? dmgStage(fx.hp, fx.max) : 'clean', im = set[f], base = SPR[B.set];\n  if (!sprOk(im)) return false;","f = fx ? dmgStage(fx.hp, fx.max) : 'clean', base = SPR[B.set]; let im = set[f];\n  if (!sprOk(im)) return false;")
r("const px = -w / 2 + mx * k, py = -h / 2 + my * k; drawProp(pf, px, py, B.prop) }","const px = (-w / 2 + mx * k) * rc, py = -h / 2 + my * k; if (rl) { cx.save(); cx.translate(px, 0); cx.scale(rc, 1); drawProp(pf, 0, py, B.prop); cx.restore() } else drawProp(pf, px, py, B.prop) }")
r("if (sprOk(rf)) cx.drawImage(rf, -w / 2 + B.rotor[0] * k - s2 / 2, -h / 2 + B.rotor[1] * k - s2 / 2, s2, s2) }\n  return true;","if (sprOk(rf)) { cx.save(); cx.translate(-w / 2 + B.rotor[0] * k + rs * 9, -h / 2 + B.rotor[1] * k); cx.scale(rc, 1); cx.drawImage(rf, -s2 / 2, -s2 / 2, s2, s2); cx.restore() } }\n  return true;")
r("drawCraft(cur().p, 0, 0, T, { spin: true, hp: cur().hp, max: cur().max, coat:","drawCraft(cur().p, 0, 0, T, { spin: true, roll: (F.bank || 0) * ROLL[cur().p.type], hp: cur().hp, max: cur().max, coat:")
r("drawCraft(q.p, w.x, w.y, T, { spin: true, hp: q.hp, max: q.max })","drawCraft(q.p, w.x, w.y, T, { spin: true, roll: (F.bank || 0) * ROLL[q.p.type], hp: q.hp, max: q.max })")
r("function drawFleet(e, hit) {","const ROLL = { cock: 34, bear: 24, rac: 24 };   // how far each aircraft leans at full speed sideways: the fighter most\nfunction drawFleet(e, hit) {")
# Mushroom fighters weave from side to side, so they lean too
r("cx.drawImage(im, e.x - w / 2, e.y - h / 2, w, h);\n  const pf = propF((T + e.x));","const lean = e.type === 'fighter' && !hit ? Math.cos(e.t * 1.7 + e.ph) * 30 * Math.min(1, (e.sw ?? 80) / 60) : 0;\n  cx.drawImage(lean ? rollIm(im, 'm1', lean) : im, e.x - w / 2, e.y - h / 2, w, h);\n  const pf = propF((T + e.x));")
# ---- power-ups are real things now, never badges
r("  const [c, l] = IC[it.k], b = 1 +","  { const im = SPR.fx['pu' + it.k]; if (sprOk(im)) { const n = im.naturalHeight, fr = Math.round((Math.sin(it.t * 2.6) + 1) / 2 * 11), z = it.k === 'F' ? 50 : 40, by = Math.sin(it.t * 4) * 1.5; cx.drawImage(im, fr * n, 0, n, n, it.x - z / 2, it.y - z / 2 + by, z, z); return } }\n  const [c, l] = IC[it.k], b = 1 +")
# ---- picking one up: a quick drawn burst, no ring
r("  if (it.k === 'P') { if (F.pow < 4)","  grabs.push({ x: it.x, y: it.y, t: T });\n  if (it.k === 'P') { if (F.pow < 4)")
r("function drawItem(it) {","""const grabs = [];
function drawGrabs() {
  for (let i = grabs.length; i--;) { const g = grabs[i], u = (T - g.t) / .34; if (u >= 1 || u < 0) { grabs.splice(i, 1); continue }
    const e = 1 - (1 - u) ** 3; cx.save(); cx.translate(g.x, g.y); cx.lineJoin = 'round'; cx.strokeStyle = '#2b1a10';
    const star = (n, R, q, col, lw) => { cx.beginPath(); for (let k = 0; k < n * 2; k++) { const a = k * Math.PI / n + .2, z = k % 2 ? q : R * (k % 4 ? .8 : 1); cx.lineTo(Math.cos(a) * z, Math.sin(a) * z) } cx.closePath(); if (lw) { cx.lineWidth = lw; cx.stroke() } cx.fillStyle = col; cx.fill() };
    if (u < .62) { const R = 12 + 24 * e; star(8, R, R * .46, '#e9a92c', 3.4); star(8, R * .72, R * .34, '#fff3cf'); }
    for (let k = 0; k < 7; k++) { const a = k / 7 * 6.283 + .5, r0 = 16 + 30 * e, l = 9 * (1 - u), w = 2.6 * (1 - u); cx.save(); cx.rotate(a); cx.beginPath(); cx.moveTo(r0 - l, 0); cx.lineTo(r0, -w); cx.lineTo(r0 + l * .7, 0); cx.lineTo(r0, w); cx.closePath(); cx.lineWidth = 2; cx.stroke(); cx.fillStyle = '#fff3cf'; cx.fill(); cx.restore() }
    cx.restore() }
}
function drawItem(it) {""")
r("    for (const it of items) drawItem(it);","    for (const it of items) drawItem(it); drawGrabs();")
# ---- the pilots' gear, pictured in the file
GEARS=dict(armor='armor',helmet='helmet',parachute='parachute',compass='compass',jacket='jacket',case='case',vest='vest',toolbelt='toolbelt')
r("const GEAR_LVL = 5, GEAR = {","const GEAR_IM = "+json.dumps({k:b64(f'gear_{v}.webp') for k,v in GEARS.items()})+", GEAR_PIC = { cock: ['helmet', 'parachute', 'compass'], bear: ['helmet', 'jacket', 'case'], rac: ['helmet', 'vest', 'toolbelt'] };\nconst GEAR_LVL = 5, GEAR = {")
r("""<span class="g1">${g}</span>""","""<img class="gp" src="${GEAR_IM[GEAR_PIC[p.type][i]]}" alt=""><span class="g1">${g}</span>""")
r(".pf .g1{bottom:",".pf .gp{position:absolute;left:0;right:0;top:calc(3*var(--u));height:calc(37*var(--u));width:100%;object-fit:contain}.pf .g1{bottom:")
r(".pf .gs{top:calc(426*var(--u));width:calc(95.5*var(--u));height:calc(60*var(--u))}",".pf .gs{top:calc(424*var(--u));width:calc(95.5*var(--u));height:calc(66*var(--u))}")
r(".pf .g1{bottom:calc(18*var(--u))",".pf .g1{bottom:calc(14.5*var(--u))"); r(".pf .g2{bottom:calc(5*var(--u))",".pf .g2{bottom:calc(3.5*var(--u))"); r('top:${u1(492)}','top:${u1(495)}',2)
r("row(152, UIK.n_iArmor,","row(152, GEAR_IM.armor,")
open(sys.argv[2],'w').write(s); print('models in',len(s)//1024,'KB')
