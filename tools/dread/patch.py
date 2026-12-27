# makes a SCRATCH copy of the game (never the real one) with the ground crew strike and the Dreadnought that comes apart, for filming only
import base64,json,glob,cv2,numpy as np,sys
s=open('/home/claude/cockpit-commander/master.html').read(); R3='/home/claude/r3/boss/'
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
b64=lambda p,m:'data:'+m+';base64,'+base64.b64encode(open(p,'rb').read()).decode()
def small(n,w,h):
    a=cv2.imread(R3+n+'.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); a[...,:3]*=255/np.maximum(a[...,3:],1); return np.clip(a,0,255).astype(np.uint8)
def enc(a): return 'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',a,[cv2.IMWRITE_WEBP_QUALITY,92])[1].tobytes()).decode()
art={f'rk{i}':enc(small(f'rk{i}',72,198)) for i in range(8)}
for k in('sightO','sightI','lockO','lockI'): art[k]=enc(small(k,200,200))
art['rspin']=enc(cv2.hconcat([small(f'ri{n}',112,112) for n in range(24)]))
info=json.load(open(R3+'parts/info.json')); 
for f in glob.glob(R3+'parts/*.webp'): art['B_'+f.split('/')[-1][:-5]]=b64(f,'image/webp')
js='const R3INFO='+json.dumps(info)+';const R3A={};for(const [k,v] of Object.entries('+json.dumps(art)+')){const i=new Image();i.src=v;R3A[k]=i}\n'+open('new.js').read()
r('window.__game = {',"""window.__r3 = { log: [], get T() { return T }, snd: () => JSON.stringify([SFX_SRC, Object.fromEntries(['m1','engF','dreadIn','dreadLoop'].map(k => [k, musSrc(k)]))]) };\nwindow.__game = {""")
i=s.index('function bomb() {'); j=s.index('const aliveCount'); s=s[:i]+js+s[j:]
r("  if (F.raid) for (const q of raidPlanes()) shadeP(RAIDER, q.x, q.y);\n","")
r("    if (F.raid) drawRaid();\n","")
r("    drawFx(false);\n    for (const q of parts) {","    drawPieces(); drawFx(false); if (F.raid) drawRaid();\n    for (const q of parts) {")
r("  stepFx(dt); stepWrecks(dt);","  stepFx(dt); stepWrecks(dt); stepPieces(dt);")
r("function drawBossSprite(e, fl, hit) {","function drawBossSprite(e, fl, hit) {\n  if (window.__NEWBOSS) return drawShip(e, fl, hit);")
r("if (hit = 0) {}","",0)
# where the last round landed, so the part that was hit is the part that goes
r("{ hurt(e, b.dmg, b.src); b.gone = true; sfx.hitE(b.shell);","{ if (e.type === 'boss' && window.__NEWBOSS) { const q = shipHit(e, b); if (!q) continue } hurt(e, b.dmg, b.src); b.gone = true; sfx.hitE(b.shell);")
r("  if (e.type === 'boss' && e.hp > 0) { const q = ph0(e);","  if (e.type === 'boss' && window.__NEWBOSS) shipHurt(e);\n  else if (e.type === 'boss' && e.hp > 0) { const q = ph0(e);")
r("function updateBoss(e, dt) {","function updateBoss(e, dt) {\n  if (window.__NEWBOSS) return updateShip(e, dt);")
r("  if (e.hp <= 0) kill(e);\n}","  if (e.hp <= 0) { if (e.type === 'boss' && window.__NEWBOSS) sinkShip(e); else kill(e) }\n}")
r("    for (let i = 0; i < 6; i++) later.push({ t: i * .18, f: () => explode(e.x + rnd(-50, 50), e.y + rnd(-30, 30), true, 130) });","    if (!window.__NEWBOSS) for (let i = 0; i < 6; i++) later.push({ t: i * .18, f: () => explode(e.x + rnd(-50, 50), e.y + rnd(-30, 30), true, 130) });")
# the count shows the rocket
r("const im = SPR.fx.puB, z = 34;","const im = window.__STRIKE ? R3A.rspin : SPR.fx.puB, z = 34;")
r("{ const im = SPR.fx['pu' + it.k]; if (sprOk(im))","{ const im = it.k === 'B' && window.__STRIKE ? R3A.rspin : SPR.fx['pu' + it.k]; if (sprOk(im))")
r('function coin(c) {','function coin(c) { if (window.__NOCOIN) return;')
r("banner = { t: 2.2, a: 'WARNING'","if (!window.__NOBAN) banner = { t: 2.2, a: 'WARNING'")
# write every sound down with its time, so the film gets the game's own sound
r("function sp(k, g, gap, rate) {","function sp(k, g, gap, rate) {\n  if (window.__REC) { const key = Array.isArray(k) ? k[0] : k, name = Array.isArray(k) ? k[Math.floor(Math.random() * k.length)] : k; if (!SFX_SRC[name] && !(window.__XS || {})[name]) return true; if (gap && sfxLast[key] !== undefined && T - sfxLast[key] < gap) return true; sfxLast[key] = T; __r3.log.push([T, name, g, (rate || 1) * (1 + (Math.random() - .5) * .06)]); return true }")
r("  radio: (dur) => {","  radio: (dur) => {\n    if (window.__REC) { sp(dur >= .2 ? 'radioOn' : 'radioOff', .5); return }")
open('/home/claude/r3/demo.html','w').write(s); print(len(s)//1e6,'MB')
json.dump({k:1 for k in art},open('/tmp/a.json','w'))
