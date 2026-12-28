# GEAUX, Dec 28 (12:36 pm): Ground Crew at Agarica; Mission 1 goes from sea to mushroom land; Base Strike a little gentler at the first place, hard at the later ones.
import base64,sys
p='master.html'; s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
im=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
A=''.join(f"UIK.gc_{k} = '{im(f'art/crew/{k}.webp')}';\n" for k in ('pit','top','pit2','top2','tent','crates','radio','fuel','bags','bags2','balloon','flag','supply','gun2'))+f"UIK.gc_hold0 = '{im('art/grounds/hold0.webp')}';\nUIK.d_shore = '{im('art/grounds/shore.webp')}';\n"
i=s.index('UIK.j_truck = '); s=s[:i]+A+s[i:]
J=open('tools/crew/crew.js',encoding='utf-8').read(); r("/* ---- shared ---- */\n",J+"\n/* ---- shared ---- */\n")
# base strike
r("46 - 2 * J.a - 11 * pass","50 - 3 * J.a - 11 * pass")
# input
r("  if (F.warm && p.x > WSKIP.x - 4","  if (F.gc) { cv.setPointerCapture(e.pointerId); drag = p; dragId = e.pointerId; return }\n  if (F.warm && p.x > WSKIP.x - 4")
r("  const p = lp(e), t = F.to || (F.to = {","  if (F.gc) { const q = lp(e), G = F.gc; G.tx = clamp(G.tx + (q.x - drag.x) * 1.55, 10, W - 10); G.ty = clamp(G.ty + (q.y - drag.y) * 1.55, 30, 448); drag = q; return }\n  const p = lp(e), t = F.to || (F.to = {")
r("function bomb() {\n","function bomb() {\n  if (F && F.gc) return;\n")
r("function swapNext() { if (!F) return;","function swapNext() { if (!F || F.gc) return;")
# step and draw
r("  if (state === 'dead') { stepParts(dt); return }\n  const c = cur(), p = c.p;","  if (F.gc) { stepCrew(dt); return }\n  if (state === 'dead') { stepParts(dt); return }\n  const c = cur(), p = c.p;")
r("  if (F && F.job && state !== 'ui' && F.job.z) jobCam();\n","  if (F && F.gc && state !== 'ui') { drawCrew(); cx.restore(); for (const t of texts) { cx.globalAlpha = Math.max(0, 1 - t.t); txt(t.s, t.x, t.y, 13, '#ffe66d'); cx.globalAlpha = 1 } if (F.hurtT > 0) { const a = F.hurtT / .3 * .3, g = cx.createRadialGradient(W / 2, H / 2, W * .62, W / 2, H / 2, H * .62); g.addColorStop(0, 'rgba(200,30,20,0)'); g.addColorStop(1, `rgba(200,30,20,${a})`); cx.fillStyle = g; cx.fillRect(0, 0, W, H) } crewHud(); if (F.fog > 0) fogDraw(F.fog); return }\n  if (F && F.job && state !== 'ui' && F.job.z) jobCam();\n")
r("function overLand(x, y) { ","function overLand(x, y) { if (F && F.gc) return true; if (F && F.shore > 0) return y < F.shore - 150 + COAST(x); ")
# sea first, then land and mushrooms
r("function drawClouds() {","""// AGARICA'S GROUND (GEAUX, Dec 28): water and a little land first, then the coast comes down the screen and it's mushroom land to the end. F.shore = how far its first tile's bottom edge has come
const COAST = x => 30 * Math.sin(x / 52 + .4) + 17 * Math.sin(x / 21 + 1.3), SHORE_AT = () => F.patrol ? 40 : 74;
function drawShore() { const g = UI.d_g0, c = UI.d_shore, yb = F.shore; if (!sprOk(g) || !sprOk(c)) return; const k = g.naturalHeight / 1120; for (let y = yb - 1120; y > -1120; y -= 1120) { const first = y === yb - 1120; if (first) { if (y + 700 > -20) cx.drawImage(g, 0, 0, g.naturalWidth, 700 * k, -20, y, 400, 700.6) } else cx.drawImage(g, -20, y, 400, 1120.6) } if (yb - 420 < H + 20) cx.drawImage(c, -20, yb - 420, 400, 420) }
function drawClouds() {""")
r("  else { cx.drawImage(tiles[0], 0, bgY - 720);","  else { cx.drawImage(tiles[0], 0, bgY - 720);")
r("  if (!BG[bgi].vortex && !(F && F.job)) for (const c of clouds) { if (BG[bgi].paint && paintCloud(c, true)) continue;","  if (F && F.shore > 0 && state !== 'ui' && !F.job) drawShore();\n  if (!BG[bgi].vortex && !(F && F.job)) for (const c of clouds) { if (BG[bgi].paint && paintCloud(c, true)) continue;")
r("  bgY = (bgY + dt * SCR) % 720; paintY","  if (F.si === 0 && !F.school && !F.job && !F.gc && !F.warm && F.t > SHORE_AT()) F.shore = (F.shore || 0) + dt * SCR;\n  bgY = (bgY + dt * SCR) % 720; paintY")
# the board, the Ops Room, the end
r("  if (F.school) {\n    const clear = how === 'clear', pts","  if (F.gc) { crewEnd(how); return }\n  if (F.school) {\n    const clear = how === 'clear', pts")
r("function jobsOn() { if (!S || !S.leader) return []; const l = [];","function jobsOn() { if (!S || !S.leader) return []; const l = [], cw = crewNext(); if (cw >= 0) l.push('crew');")
r("theft: [592, 338, 302, 124] }, JOB_C = {","theft: [592, 338, 302, 124], crew: [592, 478, 302, 124] }, JOB_C = { crew: 'Ground Crew',")
r("theft: -.02 };\nconst CLOSE_C","theft: -.02, crew: .014 };\nconst CLOSE_C")
r("theft: 'NIGHT RAID' }, BYPLACE","theft: 'NIGHT RAID', crew: 'GROUND CREW' }, BYPLACE")
r("return { rescue: ['Hover over floating pilots.',","return { crew: [FINGER ? 'Drag to aim. The gun fires by itself.' : 'Use the arrow keys to aim. The gun fires by itself.', 'Shoot down their bombs too.'], rescue: ['Hover over floating pilots.',")
r("theft: '#8a6aa8' };\n","theft: '#8a6aa8', crew: '#f2b83c' };\n")
r("      else { const a = nextOf(k); fitIn(UI[{ duel:","      else if (k === 'crew') { const a = crewNext(); fitIn((S.held || {})[a] ? UI.gc_flag : UI.gc_gun2, 14, 56, 100, h - 64); wordsIn(PLACE(a), 120, 58, w - 132, 32, 26, BODYF, '#2b1a10'); wordsIn((S.held || {})[a] ? 'Yours for good' : 'They want it back', 120, 90, w - 132, 26, 20, BODYF, '#a32a1e') }\n      else { const a = nextOf(k); fitIn(UI[{ duel:")
r("  if (won.length) card([592, 478, 302, 124]","  if (won.length && !J.includes('crew')) card([592, 478, 302, 124]")
r("""howHTML(pickJob, 14), 0, '<button class="b3 go fw" data-act="jobGo">Take off</button>')""","""howHTML(pickJob, 14), 0, `<button class="b3 go fw" data-act="jobGo">${pickJob === 'crew' ? 'Get ready' : 'Take off'}</button>`)""")
r("  else if (a === 'jobGo') goJob(pickJob);","  else if (a === 'jobGo') pickJob === 'crew' ? (hideUI(), crewPage(crewNext())) : goJob(pickJob);\n  else if (a === 'crewWho') { const L = crewList(), i = L.findIndex(q => q.id === crewWho().id); S.gunner = L[(i + +b.dataset.d + L.length) % L.length].id; sfx.swap(); save(); crewPage(CREWP) }\n  else if (a === 'crewBuy') { const d = DEFS.find(q => q[0] === b.dataset.k); if (d && (S.sup || 0) >= d[3] && !(S.def || {})[d[0]]) { S.sup -= d[3]; (S.def = S.def || {})[d[0]] = 1; sp('ratchet', .6); later.push({ t: .25, f: () => sp('stamp', .6) }); haptic([30]); save(); crewPage(CREWP) } }\n  else if (a === 'crewGo') crewStart(CREWP);\n  else if (a === 'crewAgain') { sfx.swap(); crewPage(CREWP) }\n  else if (a === 'crewBack') { pickJob = ''; hangar(); opsWalk('job') }")
r("F && F.job ? 'Leave now and the job stays on the board.'","F && (F.job || F.gc) ? 'Leave now and the job stays on the board.'")
# a flag on the map over every place you hold
r("    else if (next) { const h = Math.abs(Math.sin(T * 2.6)) * 12,","    if ((S.held || {})[i] && sprOk(UI.gc_flag)) { const q = UI.gc_flag, h = 92, w = h * q.naturalWidth / q.naturalHeight; cx.drawImage(q, x - 84, y - 96, w, h) }\n    if (!done && next) { const h = Math.abs(Math.sin(T * 2.6)) * 12,")
# straight there from the test link
r("nightraid|patrol)\\b","nightraid|patrol|crew|groundcrew)\\b"); r(".replace('nightraid', 'theft');",".replace('nightraid', 'theft').replace('groundcrew', 'crew');")
r("  else if (JOBQ === 'patrol') { for","  else if (JOBQ === 'crew') { S.sup = 180; (function w() { ART_READY ? crewPage(0) : setTimeout(w, 150) })() }\n  else if (JOBQ === 'patrol') { for")
r("window.__game = { pickCraft:","window.__game = { crewStart: a => crewStart(a), crewPage: a => crewPage(a), pickCraft:")
open(p,'w',encoding='utf-8').write(s)
