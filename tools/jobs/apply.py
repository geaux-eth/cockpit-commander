# puts tools/jobs/jobs.js and art/jobs into master.html (applied once, Dec 27; master.html is the source from then on)
import base64,re
p='master.html'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("UIK.wallFame = "); e=s.index('\n',i)+1
art=''.join(f"UIK.j_{k} = 'data:image/webp;base64,{base64.b64encode(open(f'art/jobs/{k}.webp','rb').read()).decode()}';\n" for k in ('bridge','truck','gun','gunTop','ringB','ringF','ring','rope3','rope2','rope1','hook','water','shore'))
s=s[:e]+art+s[e:]
m="/* ================= loop ================= */"; assert s.count(m)==1; s=s.replace(m,open('tools/jobs/jobs.js').read()+'\n'+m)
r('NT = "https://www.nibblethis.wtf", SCR = 70;','NT = "https://www.nibblethis.wtf"; let SCR = 70;   // how fast the ground goes by (a rescue stops it)')
# who flies: a missing pilot's place goes to another of his kind, if you hold one
r("function bayPilot(t) { const l = squad().filter(p => p.type === t);","function bayPilot(t) { let l = squad().filter(p => p.type === t); if (l.some(p => !p.mia)) l = l.filter(p => !p.mia);")
r("if (S.leader) { S.deployed = roster().map(p => p.id);","if (S.leader) { S.deployed = roster().filter(p => !p.mia).map(p => p.id);")
r("sfx.swap(); S.deployed = roster().map(q => q.id); save(); fileUI() }","sfx.swap(); S.deployed = roster().filter(q => !q.mia).map(q => q.id); save(); fileUI() }")
r("function save() {\n","function save() {\n  if (S.demo) return;   // a straight-to-a-job test flight leaves your save alone\n")
# launch
r("function launch(si, school, patrol) {","function launch(si, school, patrol, job) {"); r("setTimeout(() => launch(si, school, patrol), 400)","setTimeout(() => launch(si, school, patrol, job), 400)")
r("const list = school ? [CADET()] : S.deployed.map(pilot);","SCR = 70; const list = school ? [CADET()] : job ? [job.p] : S.deployed.map(pilot);")
r("cur: school ? 0 : Math.max(0, S.deployed.indexOf(S.leader))","cur: school || job ? 0 : Math.max(0, S.deployed.indexOf(S.leader))")
r("spawnQ = []; patrolWaves() } else spawnQ = makeScript(si, school);","spawnQ = []; patrolWaves() } else spawnQ = job ? [] : makeScript(si, school); F.job = job || null;")
r("if (school || (si === 0 && !S.basics)) warmStart(); else missionStart();","if (job) jobStart(); else if (school || (si === 0 && !S.basics)) warmStart(); else missionStart();")
r("function depart(si, patrol) { if (DEP) return; if (!ART_READY) { launch(si, false, patrol); return } audio(); sfx.swap(); DEP = { si, patrol, t: 0 };","function depart(si, patrol, job) { if (DEP) return; if (!ART_READY) { launch(si, false, patrol, job); return } audio(); sfx.swap(); DEP = { si, patrol, job, t: 0 };")
r("const { si, patrol } = DEP; DEP = null; launch(si, false, patrol); F.fog = 1","const { si, patrol, job } = DEP; DEP = null; launch(si, false, patrol, job); if (F) F.fog = 1")
r("[x1, y1] = PLACES[DEP.si], im = UI.mapClose, p = pilot(S.lead);","[x1, y1] = DEP.job ? JOB_AT[DEP.job.k] : PLACES[DEP.si], im = UI.mapClose, p = DEP.job ? DEP.job.p : pilot(S.lead);")
# input: in a job one tap is the whole control
r("  const now = performance.now(); if (now - lastTap < 280) bomb(); lastTap = now;\n  drag = p;","  if (F.job) { if (F.job.k === 'convoy' || drag) jobTap(); else F.job.tapAt = { t: performance.now(), x: p.x, y: p.y }; if (!drag) { drag = p; dragId = e.pointerId } return }   // a second finger can tap while the first one flies\n  const now = performance.now(); if (now - lastTap < 280) bomb(); lastTap = now;\n  drag = p; dragId = e.pointerId;")
r("let drag = null, lastTap = 0;","let drag = null, lastTap = 0, dragId = null;")
r("  const p = lp(e), t = F.to || (F.to = { x: F.x, y: F.y }); t.x += (p.x - drag.x) * 1.4; t.y += (p.y - drag.y) * 1.4; drag = p; leash();","  if (e.pointerId !== dragId) return;\n  const p = lp(e), t = F.to || (F.to = { x: F.x, y: F.y }), z = F.job && F.job.z || 1; t.x += (p.x - drag.x) * 1.4 / z; t.y += (p.y - drag.y) * 1.4 / z; drag = p; leash();")
r("const up = () => drag = null;","const up = e => { if (e.pointerId !== dragId && drag) return; if (e.type === 'pointerup' && F && F.job && F.job.tapAt && state === 'play') { const a = F.job.tapAt, p = lp(e); if (performance.now() - a.t < 260 && Math.hypot(p.x - a.x, p.y - a.y) < 12) jobTap() } if (F && F.job) F.job.tapAt = null; drag = null };")
r("s = spdOf(cur().p) * TOUCH_K * dt; if (d <= s)","s = spdOf(cur().p) * TOUCH_K * jobSlow() * dt; if (d <= s)")
r("const l = Math.hypot(mx, my), s = spdOf(p); F.x","const l = Math.hypot(mx, my), s = spdOf(p) * jobSlow(); F.x")
r("function bomb() {\n","function bomb() {\n  if (F && F.job) { if (state === 'play') jobTap(); return }\n")
# flying
r("F.fireT -= dt; if (F.fireT <= 0) { F.fireT = rateOf(p); fireStyle(p, F.x","F.fireT -= dt; if (F.fireT <= 0 && !jobQuiet()) { F.fireT = rateOf(p); fireStyle(p, F.x")
r("  if (p.type === 'bear') { F.bombT -= dt;","  if (p.type === 'bear' && !F.job) { F.bombT -= dt;")
r("  if (F.patrol) patrolWaves(); if (F.warm)","  if (F.job) { stepJob(dt); if (!F) return }\n  if (F.patrol) patrolWaves(); if (F.warm)")
r("        b.gone = true; overLand(b.x, b.y)","        b.gone = true; if (F.job && jobBomb(b)) continue; overLand(b.x, b.y)")
r("function drop(k, x, y, chance) {","function drop(k, x, y, chance) { if (F.job) return;")
r("function overLand(x, y) {","function overLand(x, y) { if (F && F.job) return F.job.k === 'convoy' && y < F.job.edge;")
r("  if (c.hp <= 0) grounded();\n}","  if (F.job && c.hp > 0) jobHit();\n  if (c.hp <= 0) grounded();\n}")
# drawing
r("  if (!tiles.length) buildBg(0);\n","  if (F && F.job && state !== 'ui') jobCam();\n  if (!tiles.length) buildBg(0);\n")
r("cx.drawImage(TI.sea, (W - S) / 2, y, S, S + .5)","cx.drawImage(F && F.job && state !== 'ui' && sprOk(UI.j_water) ? UI.j_water : TI.sea, (W - S) / 2, y, S, S + .5)")
r("  if (!BG[bgi].vortex) for (const c of clouds) {","  if (!BG[bgi].vortex && !(F && F.job)) for (const c of clouds) {",2)
r("function drawClouds() {","function drawClouds() { if (F && F.job) return;")
r("    drawShadows(); for (const e of enemies) if (e.g) drawEnemy(e);","    if (F.job) jobGround(); drawShadows(); for (const e of enemies) if (e.g) drawEnemy(e);")
r("const ww = 16, hh = ww","const ww = b.w || 16, hh = ww")
r("    for (const e of enemies) if (!e.g) drawEnemy(e);\n","    for (const e of enemies) if (!e.g) drawEnemy(e);\n    if (F.job) jobMid();\n")
r("    drawPieces(); drawFx(false); if (F.raid) drawRaid();","    drawPieces(); if (F.job) jobSky(); drawFx(false); if (F.raid) drawRaid();")
r("  if (!F.school) { const hy = 47;","  if (F.job) jobHud(); else if (!F.school) { const hy = 47;")
r("pilotBust(c, true); bombCount(14, 77);","pilotBust(c, true); if (!F.job) bombCount(14, 77);")
r("const c = cur(); c.down = true; explode(F.x, F.y, true); chute(F.x, F.y, '#ffffff', false, true);","const c = cur(); c.down = true; if (F.job) { F.job.rope = null; F.job.done = F.job.done || -1e9 } explode(F.x, F.y, true); chute(F.x, F.y, '#ffffff', false, true);")
# after a mission
r("  F.crew.forEach(c => { c.p.missions = (c.p.missions || 0) + 1 });\n","  if (F.job) { jobEnd(how); return }\n  const lost = roll(F.crew, how === 'clear' && !F.patrol);\n  F.crew.forEach(c => { c.p.missions = (c.p.missions || 0) + 1 });\n")
r("S.hats = F.hats0; F = null; state = 'ui'; save(); hangar(); return }","S.hats = F.hats0; SCR = 70; F = null; state = 'ui'; save(); if (S.demo) { demoOut(); return } hangar(); return }")
r("""color:#6b4a2c`)}>Level ${p.lvl}</div>${up ? `<div class="t red" style="right:${u1(28)};top:${u1(y + 41)};font-size:${u1(11)}">${up} new point${up === 1 ? '' : 's'} to spend</div>` : ''}` }).join('');""","""color:#6b4a2c`)}>${p.mia ? (p.mia.k === 'rescue' ? '<span class="red">Down at sea. Go and rescue him.</span>' : '<span class="red">Down at sea. He\\'ll miss one mission.</span>') : `Level ${p.lvl}`}</div>${up && !p.mia ? `<div class="t red" style="right:${u1(28)};top:${u1(y + 41)};font-size:${u1(11)}">${up} new point${up === 1 ? '' : 's'} to spend</div>` : ''}` }).join('');""")
r("${F && F.patrol ? 'Head home any time. You keep your XP.' : 'Leave now and you lose the XP from this mission.'}","${F && F.patrol ? 'Head home any time. You keep your XP.' : F && F.job ? 'Leave now and the job stays on the board.' : 'Leave now and you lose the XP from this mission.'}")
# the Hangar: his bay is empty until he's back
r("  const im = pilotPic(p), px = 124, py = 451;\n  if (im) {","  const im = pilotPic(p), px = 124, py = 451;\n  if (p.mia) { /* nobody home */ }\n  else if (im) {")
r("  if (sprOk(pk)) { const w = PARK_W[p.type] * 1.04,","  if (sprOk(pk) && !p.mia) { const w = PARK_W[p.type] * 1.04,")
r("""<div class="hb"><button class="hc p" data-act="fileOpen"><img src="${PFP_URL(p.token)}" alt=""><span class="h1">${esc(p.name)}</span><span class="h2">${S.leader === p.id ? 'Squad Leader' : `Level ${p.lvl}`}</span></button>
    <button class="hc a" data-act="workshop" data-id="${p.id}"><span class="h1">${t.kind}</span><span class="h2">Upgrades</span>${pc}</button>""","""<div class="hb">${p.mia ? `<button class="hc p" data-act="${p.mia.k === 'rescue' ? 'toJob' : ''}"><img src="${PFP_URL(p.token)}" alt="" style="filter:grayscale(1) brightness(.8)"><span class="h1">${esc(p.name)}</span><span class="h2 red">Down at sea</span></button>
    ${p.mia.k === 'rescue' ? '<button class="hc a" data-act="toJob"><span class="h1">Rescue him</span><span class="h2">On the board</span></button>' : '<div class="hc a" style="cursor:default"><span class="h1">On his way</span><span class="h2">Back in 1 mission</span></div>'}` : `<button class="hc p" data-act="fileOpen"><img src="${PFP_URL(p.token)}" alt=""><span class="h1">${esc(p.name)}</span><span class="h2">${S.leader === p.id ? 'Squad Leader' : `Level ${p.lvl}`}</span></button>
    <button class="hc a" data-act="workshop" data-id="${p.id}"><span class="h1">${t.kind}</span><span class="h2">Upgrades</span>${pc}</button>`}""")
r("if (y < 200) return; if (x < 112 && y > 370)","if (y < 200) return; if (roster()[sel].mia) { if (roster()[sel].mia.k === 'rescue') opsWalk('job') } else if (x < 112 && y > 370)")
# the Ops Room: jobs are pinned on the cork board
r("ow = owv = map ? 1 : 0; owV = 0; pickM = S.stage; zoomK = ''; zoomT = 0; zoomDir = 0; if (map) { zoomTo('map', ID_R, ZR.map.slice(1)); zoomT = 0 } opsGo = '';","ow = owv = map ? 1 : 0; owV = 0; pickM = S.stage; pickJob = opsGo === 'job' ? 'rescue' : ''; zoomK = ''; zoomT = 0; zoomDir = 0; if (map) { zoomTo('map', ID_R, ZR.map.slice(1)); zoomT = 0 } else if (opsGo === 'job') { zoomTo('cork', ID_R, ZR.cork.slice(1)); zoomT = 0 } opsGo = '';")
r("short = i === 7 && roster().length < 3;","short = i === 7 && S.deployed.length < 3;")
r("      : zoomK === 'cork' ? page('Squadron record',","      : zoomK === 'cork' && pickJob ? page(JOB_N[pickJob], pickJob === 'rescue' ? `${esc(stranded().map(p => p.name).join(' and '))} went down at sea. ${esc(flier('rac').name)} flies out alone to bring ${stranded().length > 1 ? 'them' : 'him'} home.` : `A Gnome convoy is crossing the long bridge. ${esc(flier('bear').name)} flies alone. Destroy every truck before they get across.`, 0, '<button class=\"b3 go fw\" data-act=\"jobGo\">Take off</button>')\n      : zoomK === 'cork' ? page(jobsOn().length ? 'The board' : 'Squadron record', jobsOn().length ? 'Jobs are pinned on the left. Tap one to read it.' :")
r("Every mission you win gets pinned here with its score.`, 0, go)","Every mission you win gets pinned here with its score.`, 0, go)")
r("page('Ops Room', 'Tap the board for your record, or the hat rack for what you brought home.","page('Ops Room', jobsOn().length ? 'There is a job on the board. Tap it to look closer. Turn to see the map and the Wall of Fame.' : 'Tap the board for your record, or the hat rack for what you brought home.")
r("  if (zoomK) { zoomDir = -1; officeUI(true); return }\n","  if (zoomK === 'cork' && zoomT === 1) { const C = CLOSE_V.cork, ch = UI.corkClose.naturalHeight, bx = (px - (W / 2 - C.x * C.s)) / C.s, by = (py - (459 - ch * C.s)) / C.s, h = jobsOn().find(k => { const n = JOB_NOTE[k]; return bx > n[0] - 14 && bx < n[0] + n[2] + 14 && by > n[1] - 14 && by < n[1] + n[3] + 14 }); if (h) { pickJob = h; sfx.swap(); officeUI(true); return } }\n  if (zoomK) { zoomDir = -1; pickJob = ''; officeUI(true); return }\n")
a=s.index("  const won = STAGES.map((s, i) => i).filter(i => S.cleared[i]), st = STAGES[S.stage];\n"); e=s.index("  won.slice(-4)",a)
s=s[:a]+"""  const won = STAGES.map((s, i) => i).filter(i => S.cleared[i]), st = STAGES[S.stage], J = jobsOn();
  for (const k of J) { const [x, y, w, h] = JOB_NOTE[k], on = pickJob === k; if (on) { cx.save(); cx.translate(x + w / 2, y); cx.rotate(k === 'rescue' ? -.025 : .02); cx.fillStyle = '#f2b83c'; cx.strokeStyle = '#2b1a10'; cx.lineWidth = 3; cx.fillRect(-w / 2 - 11, -11, w + 22, h + 22); cx.strokeRect(-w / 2 - 11, -11, w + 22, h + 22); cx.restore() }
    if (k === 'rescue') { const L = stranded(); note(x, y, w, h, -.025, '#c2382a', [['Rescue', 40, 32, '#a32a1e'], ['Down at sea:', 78, 20], ...L.slice(0, 2).map((p, i) => [p.name, 112 + i * 30, 23])]) } else note(x, y, w, h, .02, '#5f7fa5', [['Convoy', 40, 32, '#a32a1e'], ['Stop every truck', 82, 21], [((S.jobs || {}).convoy ? 'Stopped ' + S.jobs.convoy : 'Bomber job'), 114, 20]]) }
  if (!J.includes('rescue')) note(372, 204, 270, 172, -.025, '#c2382a', [['Next up', 38, 25, '#a32a1e'], ['Mission ' + (S.stage + 1), 78, 26], [st.n, 118, 34]]);
  if (!J.includes('convoy')) note(372, 404, 270, 150, .02, '#5f7fa5', [['Squadron total', 38, 24, '#a32a1e'], [Math.round(S.points).toLocaleString(), 76, 36], ['Best ' + Math.round(S.best || 0).toLocaleString(), 116, 23]]);
"""+s[e:]
r("const CLOSE_C = {}, CLOSE_V","const JOB_NOTE = { rescue: [372, 204, 270, 172], convoy: [372, 404, 270, 150] };\nconst CLOSE_C = {}, CLOSE_V")
r("  else if (a === 'toMap') {","  else if (a === 'toJob') opsWalk('job');\n  else if (a === 'jobGo') goJob(pickJob);\n  else if (a === 'jobAgain') { if (S.demo) goJob(b.dataset.k); else { hangar(); goJob(b.dataset.k) } }\n  else if (a === 'demoOut') demoOut();\n  else if (a === 'toMap') { pickJob = '';")
r("showTitle();\nrequestAnimationFrame(frame);","""// straight to a job, for trying it out: .../test/index.html?job=rescue or ?job=convoy. Nothing from it is saved.
const JOBQ = TESTCOPY && (location.search.match(/[?&]job=(rescue|convoy)\\b/) || [])[1];
function demoOut() { location.href = location.pathname }
if (JOBQ) { S = freshSave(); S.demo = 1; S.leader = 'n1358'; S.squadron = 'Eastway'; S.stage = 1; S.cleared = { 0: true }; S.basics = true; S.deployed = ['n1358', 'n1189', 'n1654']; S.lead = 'n1358'; const go = () => ART_READY ? goJob(JOBQ) : setTimeout(go, 150);
  showUI(`<div class="ord" style="margin-top:calc(200*var(--u))"><div class="cl"></div><div class="or2">${JOB_N[JOBQ]}</div><p class="sm">A test flight. Nothing here touches your save.</p><div class="mrow" style="margin-top:calc(12*var(--u))"><button class="b3 go" style="margin:0;flex:1;height:calc(50*var(--u));font-size:calc(16*var(--u))" data-act="jobTest">Take off</button></div></div>`); window.__jobGo = go }
else showTitle();
requestAnimationFrame(frame);""")
r("  else if (a === 'demoOut') demoOut();","  else if (a === 'demoOut') demoOut();\n  else if (a === 'jobTest') window.__jobGo();")
r("launch, patrol: si => launch(si, false, true),","launch, patrol: si => launch(si, false, true), goJob, jobTap: () => jobTap(), job: (k, men) => launch(0, false, false, jobMake(k, men)), pilot, ")
open(p,'w').write(s)
d=open('tools/deploy_split.py').read(); a="park\\w+|turR\\d)$"; assert d.count(a)==1; open('tools/deploy_split.py','w').write(d.replace(a,"park\\w+|turR\\d|j_\\w+)$"))
