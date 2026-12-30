# Dec 30: no clouds over Timberwatch, one line off the Warden card, the six big power-ups
import base64,json,re
R='/home/claude/cockpit-commander/'; P=R+'master.html'; s=open(P).read(); b=lambda f,m:f'data:{m};base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# clouds
rep("{ if (F && F.tw && (i > 2 || F.tw.fort.set)) break; if ((BG[bgi].paint || F && F.tw) && paintCloud(c, false)) continue;","{ if (F && F.tw) break; if (BG[bgi].paint && paintCloud(c, false)) continue;")
rep("{ if (F && F.tw && i > 2) break; if ((BG[bgi].paint || F && F.tw) && paintCloud(c, true)) continue;","{ if (F && F.tw) break; if (BG[bgi].paint && paintCloud(c, true)) continue;")
# warden card
rep("took ? ['Hold the title as long as you can.', 'Your days start counting now.']","took ? ['Hold the title as long as you can.', '']")
# art and sound
i=s.index('"puS": "'); s=s[:i]+''.join(f'"puW{k}": "{b(f"art/power/pu_W{k}.webp","image/webp")}", ' for k in ('ray','zap','ball','spin','horn','fire'))+f'"wball": "{b("art/power/ball.webp","image/webp")}", '+s[i:]
rep('const SFX_SRC = {','const SFX_SRC = {'+''.join(f'"{k}": "{b(f"audio/sfx/power/{k}.mp3","audio/mpeg")}", ' for k in ('ray','zap1','zap2','zap3','horn','fire','wpget')))
# code
rep("/*TIMBER>*/","/*POWER>*/\n/*<POWER*/\n/*TIMBER>*/")
rep("  F.fireT -= dt; if (F.fireT <= 0 && !jobQuiet()) {","  stepWeapons(dt); F.kick = Math.max(0, (F.kick || 0) - dt);\n  if (F.wp) F.fireT = .05; else F.fireT -= dt; if (F.fireT <= 0 && !jobQuiet()) {")
rep("bullets = []; ebullets = []; enemies = []; items = []; parts = []; wrecks = [];","wpReset(); bullets = []; ebullets = []; enemies = []; items = []; parts = []; wrecks = [];",2)
rep("  if (!sp({ P: 'equip',","  if (it.k[0] === 'W') { sp('wpget', .8); grabs.push({ x: it.x, y: it.y, t: T }); wpTake(it.k.slice(1)); return }\n  if (!sp({ P: 'equip',")
rep("    else if (it.k === 'F') { it.vy = 45;","    else if (it.k[0] === 'W') { it.vy = 58; it.vx = Math.sin(it.t * 1.6) * 34 }\n    else if (it.k === 'F') { it.vy = 45;")
rep("z = it.k === 'F' ? 50 : 42,","z = it.k[0] === 'W' ? 62 + 4 * Math.sin(it.t * 7) : it.k === 'F' ? 50 : 42,")
rep("    if (F.job) jobGround(); if (F.tw) { drawFalls();","    drawWpDim(); if (F.job) jobGround(); if (F.tw) { drawFalls();")
rep("for (const b of bullets) if (!b.bomb && !b.shell) { const im = SPR.fx[b.src === 'rac'","drawWeapons();\n    for (const b of bullets) if (!b.bomb && !b.shell && !b.orb) { const im = SPR.fx[b.src === 'rac'")
rep("cx.save(); cx.translate(F.x, F.y + oy); cx.scale(ss, ss);","cx.save(); cx.translate(F.x, F.y + oy + (F.kick || 0) * 46); cx.scale(ss, ss);")
rep("if (!F.job) { bombCount(14, 50); loadHud() }","if (!F.job) { bombCount(14, 50); loadHud(); wpHud() }")
rep("loadup|timberwatch)\\b/","loadup|timberwatch|powerups)\\b/")
rep("  else if (JOBQ === 'loadup') {","  else if (JOBQ === 'powerups') { S.pilots.forEach(p => { p.kit = 1; p.up = { armor: 2, engine: 1, guns: 1 } }); (function w() { ART_READY ? wpPage() : setTimeout(w, 150) })() }\n  else if (JOBQ === 'loadup') {")
rep("  else if (a === 'jobTest') {","  else if (a === 'wpTry') { hideUI(); launch(1, false, true); F.wpTest = b.dataset.k; F.tw && (F.pow = 2) }\n  else if (a === 'jobTest') {")
i=s.index("/* ================= WARDENS (GEAUX"); s=s[:i]+"""// the test page for the big power-ups (test/index.html?job=powerups)
function wpPage() { view = ''; state = 'ui'; showUI(`<div class="ord" style="margin-top:calc(54*var(--u))"><div class="or2">POWER-UPS</div><p style="text-align:left;margin:calc(6*var(--u)) 0">Pick one to fly with. It keeps coming back.</p><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:calc(8*var(--u))">${WPK.map(k => { const im = SPR.fx['puW' + k]; return `<button class="b3" style="margin:0;height:calc(104*var(--u));font-size:calc(11*var(--u));display:flex;flex-direction:column;align-items:center;justify-content:center;gap:calc(4*var(--u))" data-act="wpTry" data-k="${k}"><span style="width:calc(66*var(--u));height:calc(66*var(--u));background:url(${im.src}) 0 0/auto 100%"></span>${WPNAME[k]}</button>` }).join('')}</div><button class="b3 go" style="position:static;width:100%;height:calc(46*var(--u));margin-top:calc(9*var(--u))" data-act="wpTry" data-k="all">All six in turn</button><p class="sm" style="margin-top:calc(8*var(--u))">A test flight. Nothing here touches your save.</p></div>`) }
const WPNAME = { ray: 'Death ray', zap: 'Lightning', ball: 'Wrecking ball', spin: 'Pinwheel', horn: 'Shock horn', fire: 'Flamethrower' };
"""+s[i:]
i=s.index("window.__game = {")+len("window.__game = {"); s=s[:i]+" wp: k => wpTake(k), wpPage: () => wpPage(), wpTest: k => { F.wpTest = k },"+s[i:]
open(P,'w').write(s)
