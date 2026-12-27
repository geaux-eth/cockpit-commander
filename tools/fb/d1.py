# Dec 27, fourth round: ground crew strike, the Dreadnought that comes apart, the three-part warning, and the new pilot corner, into master.html (run once)
import base64,json,glob,cv2,numpy as np,re
R='/home/claude/cockpit-commander/'; R3='/home/claude/r3/boss/'; s=open(R+'master.html').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
b64=lambda p,m:'data:'+m+';base64,'+base64.b64encode(open(p,'rb').read()).decode()
def small(n,w,h):
    a=cv2.imread(R3+n+'.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); a[...,:3]*=255/np.maximum(a[...,3:],1); return np.clip(a,0,255).astype(np.uint8)
def enc(a,q=90): return 'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',a,[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes()).decode()
art={}
for k in('sightO','sightI','lockO','lockI'): art[k]=enc(small(k,200,200))
info=json.load(open(R3+'parts/info.json'))
for f in sorted(glob.glob(R3+'parts/*.webp')):
    a=cv2.imread(f,-1); art['B_'+f.split('/')[-1][:-5]]=enc(a,90)
for t in('cock','bear','rac'): art['bar_'+t]=b64(R+f'art/hud/bar_{t}.webp','image/webp')
shell=enc(cv2.hconcat([small(f'ri{n}',112,112) for n in range(24)]),86)
i=s.index('const ART_Q'); s=s[:i]+'Object.assign(SPR_SRC, {"r3": '+json.dumps(art)+'});\nSPR_SRC.fx.puB = "'+shell+'";   // the ground crew\'s artillery shell\n'+s[i:]
# --- code from the preview, without its switches
js=open('/home/claude/r3/new.js').read()
js=js.replace("const R3 = {}, r3ok = k => R3A[k] && R3A[k].complete && R3A[k].naturalWidth > 0;\n","").replace("window.__NEWBOSS","isShip(e)").replace("let l_n = 0;\n","").replace("let hitCv = null;\n","")
js='const R3A = SPR.r3, R3INFO = '+json.dumps(info,separators=(',',':'))+';\nconst isShip = e => e.type === \'boss\' && !!bossSprite(e);   // the Mushroom Dreadnought\n'+js
a=s.index('// DOUBLE TAP = AIR RAID'); b=s.index('const aliveCount'); s=s[:a]+js+s[b:]
r("  if (F.raid) for (const q of raidPlanes()) shadeP(RAIDER, q.x, q.y);\n",""); r("    if (F.raid) drawRaid();\n","")
r("    drawFx(false);\n    for (const q of parts) {","    drawPieces(); drawFx(false); if (F.raid) drawRaid();\n    for (const q of parts) {")
r("  stepFx(dt); stepWrecks(dt);","  stepFx(dt); stepWrecks(dt); stepPieces(dt);")
r("function drawBossSprite(e, fl, hit) {","function drawBossSprite(e, fl, hit) {\n  if (isShip(e)) return drawShip(e, fl, hit);")
r("{ hurt(e, b.dmg, b.src); b.gone = true; sfx.hitE(b.shell);","{ if (isShip(e) && !shipHit(e, b)) continue; hurt(e, b.dmg, b.src); b.gone = true; sfx.hitE(b.shell);")
r("  if (e.type === 'boss' && e.hp > 0) { const q = ph0(e);","  if (isShip(e)) shipHurt(e);\n  else if (e.type === 'boss' && e.hp > 0) { const q = ph0(e);")
r("function updateBoss(e, dt) {","function updateBoss(e, dt) {\n  if (isShip(e)) return updateShip(e, dt);")
r("  if (e.hp <= 0) kill(e);\n}","  if (e.hp <= 0) { if (isShip(e)) sinkShip(e); else kill(e) }\n}")
r("    for (let i = 0; i < 6; i++) later.push({ t: i * .18, f: () => explode(e.x + rnd(-50, 50), e.y + rnd(-30, 30), true, 130) });","    if (!isShip(e)) for (let i = 0; i < 6; i++) later.push({ t: i * .18, f: () => explode(e.x + rnd(-50, 50), e.y + rnd(-30, 30), true, 130) });")
r("  if (isBoss) sfx.bossDie();","  if (isBoss && !isShip(e)) sfx.bossDie();")
r("wrecks = []; downed = [];","wrecks = []; pieces = []; downed = [];")
# her shadow: small, off to one side, only the hull
# --- sounds
i=s.index('"siren": "data:audio'); j=s.index('"raidFly": "'); k=s.index('", ',j)+3; s=s[:i]+''.join(f'"{n}": "{b64(R+p,"audio/mpeg")}", ' for n,p in (('lock','art/sfx_new/lock.mp3'),('batt','art/sfx_new/batt.mp3'),('ripp','art/sfx_new/ripp.mp3'),('bossAlarm','audio/boss_alarm/B-back-and-forth.mp3')))+s[k:]
# --- words that name it
r("'an air raid.'","'the ground crew.'",2); r("'AIR RAID +1'","'SHELL +1'")
# --- WARNING, INCOMING ENEMY AIRSHIP, DREADNOUGHT (GEAUX, Dec 27): three messages on the beats of his two alarms, then she is there
r("    const bt = st.boss;\n","    const bt = st.boss;\n    if (bt === 'blimp' && !w.arrived) { F.air = { t: 0 }; sfx.airship(); duckMusic(6.9); later.push({ t: 3.3, f: () => spawnWave({ k: 'boss', arrived: 1 }) }); return }\n")
r("    if (st.boss === 'robot' || st.boss === 'mage') sfx.warn(); banner = { t: 2.2, a: 'WARNING', b: bt === 'robot' ? 'The Robot Gnome' : bt === 'mage' ? 'The Mage' : 'Big one incoming' }; say(st.bw, 3.5);",
  "    if (bt === 'blimp') { later.push({ t: 4.6, f: () => boss && !boss.dead && say(st.bw, 3.5) }); return }\n    if (bt === 'robot' || bt === 'mage') sfx.warn(); banner = { t: 2.2, a: 'WARNING', b: bt === 'robot' ? 'The Robot Gnome' : bt === 'mage' ? 'The Mage' : '' }; say(st.bw, 3.5);")
r("  if (banner) { banner.t -= dt; if (banner.t <= 0) banner = null }","  if (banner) { banner.t -= dt; if (banner.t <= 0) banner = null }\n  if (F.air) { F.air.t += dt; if (!F.air.hit && F.air.t >= BEAT * 5) { F.air.hit = 1; shake = Math.max(shake, .6); haptic([60]) } if (F.air.t > 8.2) F.air = null }")
r("  if (banner) { cx.globalAlpha","  if (F.air) drawAir();\n  if (banner) { cx.globalAlpha")
air='''// the music steps back for a moment and returns by itself
function duckMusic(sec) { if (!ac || !musPlay.m1) return; const n = musPlay.m1, g = MUS.m1.g; musFade(n, 0, .35); later.push({ t: sec, f: () => { if (musPlay.m1 === n) musFade(n, g, .9) } }) }
const BEAT = 1.089;   // the klaxon's own beat; the messages change on it
function drawAir() {
  const t = F.air.t, y = 352, cl = v => Math.max(0, Math.min(1, v)), ease = v => 1 - Math.pow(1 - cl(v), 3);
  if (t < BEAT * 2) {   // 1: hazard band, pulsing with the klaxon
    const o = ease(t / .14) * ease((BEAT * 2 - t) / .12), bt = t % BEAT, p = Math.exp(-bt * 7), h = 33 * o;
    cx.save(); cx.translate(0, y); cx.fillStyle = 'rgba(34,13,1,.9)'; cx.fillRect(0, -h, W, h * 2);
    for (const sy of [-h - 5, h - 6]) { cx.save(); cx.beginPath(); cx.rect(0, sy, W, 11 * o); cx.clip(); cx.fillStyle = '#f0b42a'; cx.fillRect(0, sy, W, 11); cx.fillStyle = '#220d01'; const off = (t * 46) % 26; for (let x = -40 + off * (sy < 0 ? 1 : -1); x < W + 40; x += 26) { cx.beginPath(); cx.moveTo(x, sy + 11); cx.lineTo(x + 12, sy); cx.lineTo(x + 25, sy); cx.lineTo(x + 13, sy + 11); cx.closePath(); cx.fill() } cx.restore() }
    cx.translate(W / 2, 0); cx.scale((1 + .09 * p) * Math.max(.01, o), (1 + .09 * p) * Math.max(.01, o)); cx.font = '46px Panel,sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; if (cx.letterSpacing !== undefined) cx.letterSpacing = '7px'; cx.globalAlpha = bt < .68 ? 1 : .55; cx.fillStyle = bt < .68 ? '#f3e2b4' : '#c9883a'; cx.fillText('WARNING', 3, 2); if (cx.letterSpacing !== undefined) cx.letterSpacing = '0px'; cx.restore();
  } else if (t < BEAT * 5) {   // 2: a teletype strip, typed out
    const u = t - BEAT * 2, L = BEAT * 3, s = 'INCOMING ENEMY AIRSHIP', x = -W * (1 - ease(u / .2)) + W * 1.1 * Math.pow(cl((u - L + .16) / .16), 2), n = Math.floor(cl((u - .16) / 1.15) * s.length);
    cx.save(); cx.translate(x, y); cx.rotate(-.014); cx.fillStyle = 'rgba(34,13,1,.9)'; cx.fillRect(-20, -25, W + 40, 50); cx.fillStyle = '#ecdcb4'; cx.fillRect(-20, -22, W + 40, 44); cx.fillStyle = '#c9b387'; for (let q = -12; q < W + 20; q += 15) for (const yy of [-16.5, 16.5]) { cx.beginPath(); cx.arc(q, yy, 2.1, 0, 7); cx.fill() }
    cx.font = '23px ' + TYPED; const w = cx.measureText(s).width; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.fillStyle = '#2b1a10'; cx.fillText(s.slice(0, n), (W - w) / 2, 1.5); if (n < s.length || t * 3 % 1 < .5) cx.fillRect((W - w) / 2 + cx.measureText(s.slice(0, n)).width + 2, -9, 9, 19); cx.restore();
  } else {   // 3: her name
    const u = t - BEAT * 5, k = u < .13 ? 2.1 - 1.1 * (u / .13) : 1 + .05 * Math.exp(-(u - .13) * 9) * Math.sin(u * 40), a = cl(u / .06) * cl((2.5 - u) / .35); if (a <= 0) return;
    cx.save(); cx.globalAlpha = a; cx.translate(W / 2, 398); cx.scale(k, k); cx.font = '41px Panel,sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.lineJoin = 'round'; if (cx.letterSpacing !== undefined) cx.letterSpacing = '1.5px'; cx.strokeStyle = 'rgba(34,13,1,.95)'; cx.lineWidth = 10; cx.strokeText('DREADNOUGHT', 0, 0); cx.fillStyle = '#fff3d6'; cx.fillText('DREADNOUGHT', 0, 0); if (cx.letterSpacing !== undefined) cx.letterSpacing = '0px'; cx.restore();
  }
}
'''
r("const PAUSE = { x: W - 26","XXAIRXX\nconst PAUSE = { x: W - 26"); s=s.replace("XXAIRXX\n",air)
# --- the pilot corner: his whole picture, cut out, standing behind a bar of his own aircraft's metal (GEAUX, Dec 27: B's bust with C's bar)
card='''const cutC = {};
// a pilot's picture without its flat backdrop: flood in from the edges, soften the line. Works on any Nibble's own picture
function cutPfp(id) {
  if (id == null) return null; if (cutC[id]) return cutC[id]; const im = pfp(id); if (!im.complete || !im.naturalWidth) return null;
  const N = 400, c = document.createElement('canvas'); c.width = c.height = N; const g = c.getContext('2d', { willReadFrequently: true }); g.imageSmoothingQuality = 'high'; g.drawImage(im, 0, 0, N, N);
  try {
    const D = g.getImageData(0, 0, N, N), d = D.data, b = [d[4 * (N * 3 + 3)], d[4 * (N * 3 + 3) + 1], d[4 * (N * 3 + 3) + 2]], bl = Math.hypot(...b), m = new Uint8Array(N * N), q = [], df = i => Math.hypot(d[4 * i] - b[0], d[4 * i + 1] - b[1], d[4 * i + 2] - b[2]);
    const put = i => { if (!m[i] && df(i) < 34) { m[i] = 1; q.push(i) } }; for (let i = 0; i < N; i++) { put(i); put(i * N); put(i * N + N - 1) }
    while (q.length) { const i = q.pop(), x = i % N; if (x > 0) put(i - 1); if (x < N - 1) put(i + 1); if (i >= N) put(i - N); if (i < N * (N - 1)) put(i + N) }
    for (let i = 0; i < N * N; i++) { if (m[i]) { d[4 * i + 3] = 0; continue } const x = i % N; if ((x > 0 && m[i - 1]) || (x < N - 1 && m[i + 1]) || (i >= N && m[i - N]) || (i < N * (N - 1) && m[i + N])) { const a = Math.min(1, df(i) / bl); d[4 * i + 3] = 255 * a; for (let k = 0; k < 3; k++) d[4 * i + k] = Math.max(0, (d[4 * i + k] - b[k] * (1 - a)) / Math.max(a, .05)) } }
    g.putImageData(D, 0, 0);
  } catch (e) { g.globalCompositeOperation = 'destination-in'; g.beginPath(); g.roundRect(0, 0, N, N, 60); g.fill() }
  return cutC[id] = c;
}
const cardW = r => r * 2.4;
function pilotBust(q, main) {
  const { x, y, r } = q.slot, w = cardW(r), yb = y + w * .395, bw = w * 1.09, bar = SPR.r3['bar_' + q.p.type], bh = bw * (sprOk(bar) ? bar.naturalHeight / bar.naturalWidth : .24), by = yb + bh * .36, k = main ? radK : 0, sh = main && F.hurtT > 0 ? Math.sin(T * 70) * 2.2 * (F.hurtT / .3) : 0;
  cx.save(); cx.beginPath(); cx.rect(x - w * .75, y - w * 1.2, w * 1.5, yb - (y - w * 1.2)); cx.clip();
  if (k < 1) { const im = cutPfp(q.p.token), dy = (k < .5 ? 2 * k * k : 1 - 2 * (1 - k) * (1 - k)) * w * 1.05; if (q.down || q.locked) cx.filter = 'grayscale(1) brightness(.6)'; if (im) cx.drawImage(im, x - w / 2 + sh, yb - w + dy, w, w); else drawPfp(q.p.token, x, y - w * .05 + dy, w * .4, TYPES[q.p.type].kind[0]); cx.filter = 'none' }
  if (k > .02) { const im = radio.length && (T * 4 % 1) < .55 ? UI.n_radio1 : UI.n_radio0; if (sprOk(im)) { const h = w * 1.02, ww = h * im.naturalWidth / im.naturalHeight, u = Math.max(0, (k - .35) / .65), e = 1 - Math.pow(1 - u, 3); cx.drawImage(im, x - ww / 2, yb - h * e * .92, ww, h) } }
  cx.restore();
  if (sprOk(bar)) cx.drawImage(bar, x - bw / 2, by - bh / 2, bw, bh);
  // health: one solid tube, green, then yellow, then red and flashing
  const hp = q.locked || q.down ? 0 : q.hp, f = clamp(hp / q.max, 0, 1), tw = bw * .705, th = bh * .27, tx = x - tw / 2, on = hp > 1 || T * 3 % 1 < .6, col = hp <= 1 ? '#e0402f' : f <= .5 ? '#f0b42a' : '#7cbf3f'; q.bar = q.bar === undefined ? f : q.bar + (f - q.bar) * .18;
  if (q.bar > f + .01) { cx.fillStyle = '#f3e2b4'; cx.beginPath(); cx.roundRect(tx, by - th / 2, Math.max(th, tw * q.bar), th, th / 2); cx.fill() }
  if (f > 0 && on) { cx.fillStyle = col; cx.beginPath(); cx.roundRect(tx, by - th / 2, Math.max(th, tw * f), th, th / 2); cx.fill(); cx.fillStyle = 'rgba(255,255,255,.36)'; cx.fillRect(tx + th * .5, by - th * .34, Math.max(0, tw * f - th), th * .24) }
  if (q.locked || q.down) { cx.strokeStyle = HUDC.red; cx.lineWidth = Math.max(2, w * .06); cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(x - w * .22, y - w * .3); cx.lineTo(x + w * .22, y + w * .16); cx.moveTo(x + w * .22, y - w * .3); cx.lineTo(x - w * .22, y + w * .16); cx.stroke() }
  if (main && F.form > 0) { cx.fillStyle = HUDC.gold; cx.beginPath(); cx.roundRect(x - bw * .44, by + bh / 2 + 1, bw * .88 * F.form / 10, 3, 1.5); cx.fill() }
}
'''
i=s.index('function coin(c) {'); j=s.index('// the air raids he has earned'); s=s[:i]+card+s[j:]
r("// the air raids he has earned: the same spinning bomb as the power-up, and a count","// the ground crew's shells: the same turning shell as the power-up, and a count")
r("return { x: 41, y: H - 41, r: 21.5 };","return { x: 50, y: H - 58, r: 36 };"); r("return { x: TRAY_DIV + 26 + k * 47, y: H - 45, r: 12.5 }","return { x: TRAY_DIV + 26 + k * 50, y: H - 48, r: 17 }"); r("const TRAY_DIV = 165;","const TRAY_DIV = 182;")
r("(nW - 1) * 47 + 30","(nW - 1) * 50 + 32")
r("cx.beginPath(); cx.rect(8, H - 84, 70 + (PW - 70) * ee, 80); cx.clip();","cx.beginPath(); cx.rect(8, H - 92, 70 + (PW - 70) * ee, 90); cx.clip();")
r("nine(UI.n_plate, 46, 46, 14, 14, 30, H - 78, PW - 22, 66);","nine(UI.n_plate, 46, 46, 14, 14, 60, H - 78, PW - 52, 70);")
r("stencil(c.p.name.toUpperCase(), 86, H - 60, 11, '#fff8e1');","stencil(c.p.name.toUpperCase(), 104, H - 50, 11, '#fff8e1');"); r("stencil(TYPES[c.p.type].kind.toUpperCase(), 86, H - 49, 8, '#fdd031');","stencil(TYPES[c.p.type].kind.toUpperCase(), 104, H - 38, 8, '#fdd031');")
i=s.index("    F.crew.forEach((q, i) => { if (i === F.cur) return; const { x, y, r } = q.slot;\n"); j=s.index("    cx.restore();\n  }\n",i)
s=s[:i]+"    F.crew.forEach((q, i) => { if (i !== F.cur) pilotBust(q) });\n"+s[j:]
r("  coin(c); bombCount(14, 77);","  pilotBust(c, true); bombCount(14, 77);"); r("const bx = c.slot.x + c.slot.r + 17,","const bx = 101,"); 
r("? { x: 41, y: H - 41, r: 40 }","? { x: 50, y: H - 56, r: 50 }")
r("This ring is your health","This bar is your health")
s=re.sub(r'(const PFP = \{"1358": ")[^"]*"',lambda m:m.group(1)+b64(R+'art/hud/pfp1358.webp','image/webp')+'"',s,1)
open(R+'master.html','w').write(s)
m=max(re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S),key=len); open('/tmp/d.js','w').write(m)

# afterwards, by hand: the shell picture replaced "puB" where the other power-ups live
