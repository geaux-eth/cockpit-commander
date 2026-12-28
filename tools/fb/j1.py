# GEAUX, Dec 28 (7:06 am): the wings he picked, the ring-of-fire pin turning clockwise, and the Golden Gunner's two perks (gold squadron with full guns, golden cannons). Run once.
import base64,re
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
s=open('master.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
def uri(k,f):
    global s
    m=re.search(r"UIK\.%s = (['\"])data:image/webp;base64,[^'\"]+\1"%k,s); assert m,k; s=s[:m.start()]+f"UIK.{k} = 'data:image/webp;base64,{b64(f)}'"+s[m.end():]
for i in range(1,5): uri(f'd_wings{i}',f'art/duel/wings{i}.webp')
uri('d_blaze','art/duel/blaze.webp')
m=re.search(r'const PINBURN = "[^"]+"',s); s=s[:m.start()]+'const PINBURN = "data:image/webp;anim=1;base64,'+b64('art/duel/blazeBurn.webp')+'"'+s[m.end():]
r("put('d_blaze', pinWon(), 833, 1038, 190);","put('d_blaze', pinWon(), 833, 1024, 152);")
r("\"A pilot's gold wings on fire\"","'A gold fighter flying through a ring of fire, between gold wings'")
r("UIK.d_gunner = ",''.join(f"UIK.{k} = 'data:image/webp;base64,{b64(f'art/gold/{k}.webp')}';\n" for k in('cG4','cBG4','turR4','parkB1g4','parkB2g4','parkB3g4'))+"UIK.d_gunner = ")
# ---- THE GOLDEN GUNNER'S PERKS
r("const upOf = p =>","""// GOLD SQUADRON: every aircraft can wear gold (on unless he switches it off), and the guns start every mission at full power. GOLDEN CANNONS: a fourth level of guns only a Golden Gunner can buy (GEAUX, Dec 28)
const gildOf = p => !!p && p.gilt !== false && !F?.school && typeof goldWon === 'function' && goldWon();
const topUp = k => k === 'guns' && goldWon() ? 3 : 2;
const startPow = () => goldWon() ? 4 : 1;
// gold on the bodywork only: glass, tires, propeller blades, ink and the N stay as they are (the same sums as tools/gold/gilt.py)
const GILT = new WeakMap(), GRAMP = [[0, 107, 67, 12], [.22, 150, 98, 20], [.42, 200, 140, 34], [.62, 233, 180, 60], [.84, 255, 219, 122], [1.01, 255, 240, 190]];
function gilt(im) { if (!im || !(im.naturalWidth || im.width)) return im; let c = GILT.get(im); if (c) return c; const w = im.naturalWidth || im.width, h = im.naturalHeight || im.height; c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0, w, h);
  try { const D = g.getImageData(0, 0, w, h), d = D.data, n = w * h, K = new Float32Array(n), Lm = new Float32Array(n), S1 = (a, b, x) => { const t = x <= a ? 0 : x >= b ? 1 : (x - a) / (b - a); return t * t * (3 - 2 * t) }, H1 = new Uint32Array(256); let N1 = 0;
    for (let i = 0, j = 0; i < n; i++, j += 4) { if (!d[j + 3]) continue; const r = d[j] / 255, gg = d[j + 1] / 255, b = d[j + 2] / 255, l = .3 * r + .59 * gg + .11 * b, mx = Math.max(r, gg, b), sat = mx ? (mx - Math.min(r, gg, b)) / mx : 0, nv = S1(.015, .06, b - r); const k = S1(.13 - .08 * nv, .24 - .12 * nv, l) * (1 - nv * S1(.46, .56, l)) * (1 - (1 - nv) * (1 - S1(.3, .4, sat)) * (1 - S1(.3, .4, l))); K[i] = k; Lm[i] = l; if (k > .8 && d[j + 3] > 128) { H1[l * 255 | 0]++; N1++ } }
    let q = 0, med = 127; for (let i = 0; i < 256; i++) { q += H1[i]; if (q * 2 >= N1) { med = i; break } } const p = Math.log(.58) / Math.log(Math.min(.85, Math.max(.2, med / 255))), T3 = new Uint8ClampedArray(768); for (let i = 0; i < 256; i++) { const v = Math.pow(Math.max(i, .3) / 255, p); let a = 0; while (a < GRAMP.length - 2 && v > GRAMP[a + 1][0]) a++; const u = Math.min(1, (v - GRAMP[a][0]) / (GRAMP[a + 1][0] - GRAMP[a][0])); for (let c1 = 0; c1 < 3; c1++) T3[i * 3 + c1] = GRAMP[a][c1 + 1] + (GRAMP[a + 1][c1 + 1] - GRAMP[a][c1 + 1]) * u }
    for (let i = 0, j = 0; i < n; i++, j += 4) { const k = K[i]; if (!k) continue; const t = (Lm[i] * 255 | 0) * 3; d[j] += (T3[t] - d[j]) * k; d[j + 1] += (T3[t + 1] - d[j + 1]) * k; d[j + 2] += (T3[t + 2] - d[j + 2]) * k } g.putImageData(D, 0, 0) } catch (e) { return im }
  c.naturalWidth = w; c.naturalHeight = h; c.complete = true; GILT.set(im, c); return c }
const upOf = p =>""")
r("UPCOST = [0, 2, 3], ROMAN = ['I', 'II', 'III'];","UPCOST = [0, 2, 3, 4], ROMAN = ['I', 'II', 'III', 'IV'];")
r("upOf(p).guns === 2","upOf(p).guns > 1",s.count("upOf(p).guns === 2")); r("upOf(cur().p).guns === 2","upOf(cur().p).guns > 1")
# the guns: golden cannons hit a quarter harder than cannons, and splash wider
r("sm = [.55, .75, 1.2][g];","sm = [.55, .75, 1.2, 1.5][g], Au = g > 2 ? 1.25 : 1;")
r("shell: sh ? 1 : 0 });","shell: sh ? (g > 2 ? 2 : 1) : 0 });")
r("if (g === 2) { add(-9, 0, 3.4, 640, 5, 1); add(9, 0, 3.4, 640, 5, 1) }","if (g > 1) { add(-9, 0, 3.4 * Au, 640, 5, 1); add(9, 0, 3.4 * Au, 640, 5, 1) }")
r("if (g === 2) for (let i = 0; i < 3; i++) add(0, (i - 1) * .25, 4.6, 440, 6, 1);","if (g > 1) for (let i = 0; i < 3; i++) add(0, (i - 1) * .25, 4.6 * Au, 440, 6, 1);")
r("if (g === 2) { add(-5, a0 - .05, 2.1, 580, 5, 1); add(5, a0 + .05, 2.1, 580, 5, 1) }","if (g > 1) { add(-5, a0 - .05, 2.1 * Au, 580, 5, 1); add(5, a0 + .05, 2.1 * Au, 580, 5, 1) }")
r("Math.hypot(o.x - b.x, o.y - b.y) < 30 + (o.r || 0) * .5) hurt(o, b.dmg * .4, b.src)","Math.hypot(o.x - b.x, o.y - b.y) < (b.shell > 1 ? 44 : 30) + (o.r || 0) * .5) hurt(o, b.dmg * (b.shell > 1 ? .5 : .4), b.src)")
r("if (!sprOk(im)) continue; const w = b.src === 'bear' ? 11 : 9, h = w * im.naturalHeight / im.naturalWidth; cx.save(); cx.translate(b.x, b.y); cx.rotate(Math.atan2(b.vx, -b.vy)); cx.drawImage(im,","if (!sprOk(im)) continue; const au = b.shell > 1, w = (b.src === 'bear' ? 11 : 9) * (au ? 1.25 : 1), h = w * im.naturalHeight / im.naturalWidth; cx.save(); cx.translate(b.x, b.y); cx.rotate(Math.atan2(b.vx, -b.vy)); if (au) { cx.fillStyle = 'rgba(255,214,92,.38)'; cx.beginPath(); cx.ellipse(0, h * .16, w * .95, h * .62, 0, 0, 7); cx.fill() } cx.drawImage(au ? gilt(im) : im,")
i=s.index("const FIRE = {"); j=s.index("\n",i); s=s[:i]+"const FIRE = { cock: [40, 62, 88, 110], bear: [30, 48, 71, 89], rac: [18, 27, 33, 42] };   // measured: Mission 1 boss kill times at power 1 (balance pass 2), on a scale with room for golden cannons"+s[j:]
r("pow: 1, bombs:","pow: school || job ? 1 : startPow(), bombs:"); r("F.pow = 1; F.bombs = w.b0;","F.pow = startPow(); F.bombs = w.b0;")
r("UPK.filter(k => u[k] < 2)","UPK.filter(k => u[k] < topUp(k))")
# gold paint on every picture of his aircraft
r("base = SPR[B.set]; let im = set[f];\n  if (!sprOk(im)) return false;","base = SPR[B.set]; let im = set[f];\n  if (!sprOk(im)) return false; if (gildOf(p)) im = gilt(im);")
r("function parkArt(p, tierOverride, gunsOverride) {","function parkArt(p, t, g) { const im = parkArt0(p, t, g); return gildOf(p) && sprOk(im) ? gilt(im) : im }\nfunction parkArt0(p, tierOverride, gunsOverride) {")
r("if (p.type === 'bear' && g === 2 && sprOk(UI[k + t + 'g3'])) return UI[k + t + 'g3'];","if (p.type === 'bear' && g > 1 && sprOk(UI[k + t + 'g' + (g + 1)])) return UI[k + t + 'g' + (g + 1)];")
r("if (sprOk(t)) cx.drawImage(t, x, y, w, h) } }\n// the bomber's top turret","if (sprOk(t)) cx.drawImage(gildOf(p) ? gilt(t) : t, x, y, w, h) } }\n// the bomber's top turret")
r("return sprOk(im) ? { im, real: true } : sprOk(UI[k + 1]) ? { im: UI[k + 1], real: false } : null }","const G = q => gildOf(p) ? gilt(q) : q; return sprOk(im) ? { im: G(im), real: true } : sprOk(UI[k + 1]) ? { im: G(UI[k + 1]), real: false } : null }")
r("const flKey = p => { const u = upOf(p); return p.type + (u.armor || 0) + (u.engine || 0) + (u.guns || 0) };","const flUp = p => { const u = upOf(p); return { armor: u.armor || 0, engine: u.engine || 0, guns: Math.min(2, u.guns || 0), gold: gildOf(p) ? 1 : 0 } }, flKey = p => { const u = flUp(p); return p.type + u.armor + u.engine + u.guns + u.gold };")
r("up: { armor: u.armor || 0, engine: u.engine || 0, guns: u.guns || 0 }, to,","up: flUp(p), to,")
r("Fly3D.sheet(p.type, { armor: u.armor || 0, engine: u.engine || 0, guns: u.guns || 0 })","Fly3D.sheet(p.type, flUp(p))")
# the upgrade page
r("tiers: ['Twin<br>guns', 'Four<br>guns', 'Cannons'], fit: ['', 'four guns', 'cannons'], say: ['', '', 'Heavy shells that splash onto nearby enemies.'] }","tiers: ['Twin<br>guns', 'Four<br>guns', 'Cannons', 'Golden<br>cannons'], fit: ['', 'four guns', 'cannons', 'golden cannons'], say: ['', '', 'Heavy shells that splash onto nearby enemies.', 'The hardest hits in the squadron.'] }")
r("can = nx < 3 && p.pts >= UPCOST[nx];","can = nx <= topUp(k) && p.pts >= UPCOST[nx];")
r("${nx > 2 ? 'Fully upgraded' :","${nx > topUp(k) ? 'Fully upgraded' :")
r("data-act=\"fileClose\">Back</button>`;\n  else {","data-act=\"fileClose\">Back</button>${goldWon() ? `<button class=\"b3 ${gildOf(p) ? '' : 'red'}\" style=\"left:${u1(145)};right:${u1(25)};top:${u1(324)};height:${u1(46)};font-size:${u1(14)}\" data-act=\"gilt\">${gildOf(p) ? 'Factory paint' : 'Wear gold'}</button>` : ''}`;\n  else {")
r("${[0, 1, 2].map(n => `<button class=\"b3 two ${n === wsTier ? 'dn' : ''}\" style=\"left:${u1(25 + n * 105)};width:${u1(100)};top:${u1(50)};height:${u1(44)}\"","${I.tiers.map((_, n) => `<button class=\"b3 two ${n === wsTier ? 'dn' : ''}\" style=\"left:${u1(25 + n * st)};width:${u1(st - 5)};top:${u1(50)};height:${u1(44)}${st < 100 ? `;font-size:${u1(10.6)}` : ''}\"")
r("style=\"left:${u1(25 + n * 105)};top:${u1(95)}\">${n === own ? 'Installed' : n < own ? 'Replaced' : n === own + 1 ? 'Next' : 'Later'}</div>`).join('')}","style=\"left:${u1(25 + n * st)};top:${u1(95)}${st < 100 ? `;width:${u1(st - 5)}` : ''}\">${n === own ? 'Installed' : n < own ? 'Replaced' : n > topUp(wsK) ? 'Locked' : n === own + 1 ? 'Next' : 'Later'}</div>`).join('')}")
r("[b, fb] = wsStat(p, wsK, Math.max(own, wsTier)), y = 230;","[b, fb] = wsStat(p, wsK, Math.max(own, wsTier)), y = 230, st = I.tiers.length > 3 ? 78.6 : 105, shut = wsTier > topUp(wsK);")
r("data-act=\"wsInstall\" ${wsTier === own + 1 && p.pts >= cost ? '' : 'disabled'}>${wsTier > own + 1 ?","data-act=\"wsInstall\" ${!shut && wsTier === own + 1 && p.pts >= cost ? '' : 'disabled'}>${shut ? 'Locked' : wsTier > own + 1 ?")
r("const line = wsTier > own ?","const line = shut ? 'Win the Golden Gunner to unlock these.' : wsTier > own ?")
r("if (wsK && wsTier === u[wsK] + 1 && q.pts >= c)","if (wsK && wsTier === u[wsK] + 1 && wsTier <= topUp(wsK) && q.pts >= c)")
r("  else if (a === 'wsTier') {","  else if (a === 'gilt') { const q = pilot(wsP); q.gilt = !gildOf(q); save(); if (!sp('ratchet', .5)) sfx.swap(); haptic([20, 30, 40]); workshopUI(true) }\n  else if (a === 'wsTier') {")
# its own page tells what it gives
i=s.index("  showUI(`<div class=\"sheet4\"><div class=\"sh\"",s.index("function prizePage(k, next)"))
s=s[:i]+"""  if (k === 'gold') { const A = ['bear', 'cock', 'rac'].map(t => { const p = { type: t, up: { armor: 0, engine: 0, guns: 2 } }, im = gilt(parkArt0(p)); if (!sprOk(im)) return ''; const q = document.createElement('canvas'); q.width = 400; q.height = Math.round(400 * im.height / im.width); const g = q.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(im, 0, 0, q.width, q.height); if (t === 'rac' && sprOk(UI.turR3)) g.drawImage(gilt(UI.turR3), 0, 0, q.width, q.height); return q.toDataURL() });
    showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${c(30, 31, 1)}>${P[0]}</div><div class="t" ${c(74, 14.5)}>${P[1]}</div><img style="left:${u1(75)};top:${u1(98)};width:${u1(210)};height:${u1(250)};object-fit:contain" src="${P[2]}" alt="${P[3]}">
      <div class="t" ${c(358, 14.5)}>Your squadron flies in gold. Your guns start every mission at full power. Golden cannons are unlocked.</div>${A.map((u, i) => u ? `<img style="left:${u1([24, 128, 236][i])};top:${u1(442)};width:${u1([112, 104, 100][i])};height:${u1(92)};object-fit:contain;object-position:bottom" src="${u}" alt="">` : '').join('')}
      <button class="b3 go" style="left:${u1(8)};top:${u1(582)};width:${u1(344)};height:${u1(47)};font-size:${u1(17)}" data-act="${next}">Continue</button></div>`); return }
"""+s[i:]
open('master.html','w').write(s)
p='tools/fly3d/fly3d.js'; f=open(p).read()
def q(a,b):
    global f
    assert f.count(a)==1,(f.count(a),a[:80]); f=f.replace(a,b)
q("const key = kind + (up.armor || 0) + (up.engine || 0) + (up.guns || 0);","const key = kind + (up.armor || 0) + (up.engine || 0) + (up.guns || 0) + (up.gold ? 'g' : '');")
q("m.make({ ...up, far: 1 });","m.make({ ...up, far: 1 }); if (up.gold) GILD(g);")
q("MODELS.find(q => q.id === KIND[who][0]).make({ ...up });","{ MODELS.find(q => q.id === KIND[who][0]).make({ ...up }); if (up && up.gold) GILD(g) }")
import re as _r
m=_r.search(r"import \{([^}]*)\} from '\./models\.js'",f); assert m; f=f.replace(m[0],"import {"+m[1].rstrip()+", GILD } from './models.js'"); open(p,'w').write(f)
p='tools/models3d/site/models.js'; g=open(p).read(); a="const gunner = () => {"; assert g.count(a)==1
g=g.replace(a,"""// a whole aircraft in gold for the 3D takeoffs and dogfights: glass, tires, blades and the N stay
const gild = o => o.traverse(q => { const u = q.isMesh && q.material.uniforms; if (!u || !u.c || (u.hasMap && u.hasMap.value)) return; const c = u.c.value, l = c.r * .3 + c.g * .59 + c.b * .11, mx = Math.max(c.r, c.g, c.b), sat = mx ? (mx - Math.min(c.r, c.g, c.b)) / mx : 0; if (l < .16 || (c.b > c.r + .03 && l > .5) || (sat < .3 && l < .38 && c.b <= c.r + .03)) return; const k = Math.pow(l, .62); u.c.value = goldTone({ r: k, g: k, b: k }) });
"""+a); g=g.replace("GUNNER = gunner,","GUNNER = gunner, GILD = gild,"); open(p,'w').write(g)
