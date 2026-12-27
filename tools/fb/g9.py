# GEAUX, Dec 27 (4:55 pm): fighter line, music per level, Patrol. Plus the last metal plates in flight
import g_lib as G, base64; from g_lib import rep,cut
rep("They're our fastest aircraft, and the best we have against anything in the air.","They're our fastest aircraft, built to chase down other planes.")
# ---------- each level its own music. m1 plays until a level's own track is in; Crying Sun Canyon has its march
mp3=base64.b64encode(open('/home/claude/cockpit-commander/audio/mission4.mp3','rb').read()).decode()
rep('const MUS_SRC = {"engF"','const MUS_SRC = {"m4": "data:audio/mpeg;base64,'+mp3+'", "engF"')
rep("  m1: { a: 1.161, b: 69.335, g: .95 },","  m1: { a: 1.161, b: 69.335, g: .95 }, m4: { a: 44.327, b: 152.996, g: .75, lvl: 1 },")
rep("  for (const k in MUS) musLoad(k); sfxLoadAll();\n  const want = state === 'play' || state === 'paused' || state === 'dead' ? 'm1'","  for (const k in MUS) if (!MUS[k].lvl) musLoad(k); sfxLoadAll(); if (missionMus() !== 'm1') musLoad(missionMus());\n  const want = state === 'play' || state === 'paused' || state === 'dead' ? (musBufs[missionMus()] ? missionMus() : 'm1')")
rep("for (const k in MUS) musLoad(k); sfxLoadAll(); return }","for (const k in MUS) if (!MUS[k].lvl) musLoad(k); sfxLoadAll(); return }")
rep("function musTick() {","const missionMus = () => { const k = 'm' + ((F ? F.si : DEP ? DEP.si : 0) + 1); return MUS[k] ? k : 'm1' };\nfunction musTick() {")
rep("if (want === 'm1' && stingUntil","if (want[0] === 'm' && stingUntil")
rep("if (!ac || !musPlay.m1) return; const n = musPlay.m1, g = MUS.m1.g; musFade(n, 0, .35); later.push({ t: sec, f: () => { if (musPlay.m1 === n)","const mk = missionMus(); if (!ac || !musPlay[mk]) return; const n = musPlay[mk], g = MUS[mk].g; musFade(n, 0, .35); later.push({ t: sec, f: () => { if (musPlay[mk] === n)")
# ---------- PATROL: any place you've won. No boss, no end: it climbs until the squadron is down or you head home
rep("function makeScript(si, school) {","""// waves for a patrol: gentle first, then more of everything; a repair and the formation come round now and then
function patrolWaves() { const p = F.patrol; while (spawnQ.length < 3) { const m = p.at / 60, d = 1 + m * .12, S0 = ['vee', 'pincer', 'snake', 'stairs', 'divers', 'wall'], M0 = ['hunters', 'fighter', 'gun', 'divers', 'hunters', 'gunwing'], n = ++p.n; let k;
    if (n % 16 === 0) k = 'formation'; else if (n % 11 === 0) k = 'repair'; else if (m > .8 && n % 13 === 0) k = 'convoy'; else if (m > 2 && n % 17 === 0) k = 'guns2'; else k = Math.random() < Math.min(.55, .06 + m * .14) ? M0[(Math.random() * M0.length) | 0] : S0[(Math.random() * S0.length) | 0];
    if (k === p.last && k !== 'divers') k = S0[(S0.indexOf(k) + 1 + S0.length) % S0.length]; p.last = k; spawnQ.push({ t: p.at, k, d }); p.at += (k === 'convoy' || k === 'guns2' ? 6.5 : k === 'repair' ? .6 : 4) / (1 + Math.min(1.1, m * .22)) + rnd(-.3, .5) } }
function makeScript(si, school) {""")
rep("function launch(si, school) {","function launch(si, school, patrol) {"); rep("setTimeout(() => launch(si, school), 400)","setTimeout(() => launch(si, school, patrol), 400)")
rep("  buildBg(st.bg); spawnQ = makeScript(si, school);","  buildBg(st.bg); if (patrol) { F.patrol = { at: 2, n: 0, last: '' }; spawnQ = []; patrolWaves() } else spawnQ = makeScript(si, school);")
rep("if (F.warm) warmTick(dt); else while","if (F.patrol) patrolWaves(); if (F.warm) warmTick(dt); else while")
rep("function missionStart() { const { si, st, school } = F;","function missionStart() { const { si, st, school } = F; if (F.patrol) { banner = { t: 2.4, a: 'PATROL', b: st.n }; return }")
rep("+ F.loop * .6) * (F.school && s.hp > 20 ? .5 : 1);","+ F.loop * .6 + (F.patrol ? Math.min(1.5, F.t / 60 * .1) : 0)) * (F.school && s.hp > 20 ? .5 : 1);")
rep("function depart(si) { if (DEP) return; if (!ART_READY) { launch(si); return }","function depart(si, patrol) { if (DEP) return; if (!ART_READY) { launch(si, false, patrol); return }")
rep("DEP = { si, t: 0 };","DEP = { si, patrol, t: 0 };"); rep("const si = DEP.si; DEP = null; launch(si); F.fog = 1","const { si, patrol } = DEP; DEP = null; launch(si, false, patrol); F.fog = 1")
rep("else if (a === 'takeoff') depart(pickM);","else if (a === 'takeoff') depart(pickM, pickM !== S.stage && !!S.cleared[pickM]);")
rep("${done && i !== S.stage ? 'Fly it again' : 'Take off'}</button>","${done && i !== S.stage ? 'Patrol' : 'Take off'}</button>")
rep("page(`Mission ${i + 1}: ${esc(st.n)}`, open ?","page(done && i !== S.stage ? `Patrol: ${esc(st.n)}` : `Mission ${i + 1}: ${esc(st.n)}`, done && i !== S.stage ? `You won this one. Patrol it as long as you can last: no boss, and it keeps getting harder.${(S.pat || {})[i] ? `<br>Your best: ${S.pat[i].toLocaleString()} points.` : ''}` : open ?")
# leaving a patrol is going home, so its XP is kept
rep("  if (how === 'quit') { for (const [id","  if (how === 'quit' && !F.patrol) { for (const [id")
rep("else if (how === 'clear') musSting('win'); else if (how === 'fail') musSting('fail');","else if (how === 'clear') musSting('win'); else if (how === 'fail' && !F.patrol) musSting('fail');")
rep("const si = F.si, clear = how === 'clear', medal","const si = F.si, pat = F.patrol, clear = how === 'clear', medal")
rep("const pts = Math.round(F.score), nextOk","const pts = Math.round(F.score), nextOk",0)
rep("  const title = clear ? (victory ? 'The Mage is beaten' : 'Mission clear') : 'Squad grounded', st","  const pb = pat && Math.round(F.score) > ((S.pat || {})[si] || 0); if (pb) { (S.pat = S.pat || {})[si] = Math.round(F.score); save() } const secs = Math.floor(F.t);\n  const title = pat ? 'Patrol over' : clear ? (victory ? 'The Mage is beaten' : 'Mission clear') : 'Squad grounded', st")
rep(": 'Everybody bailed out safe. Patch up in the Hangar and try again.';",": pat ? `${Math.floor(secs / 60)} minute${secs >= 60 && secs < 120 ? '' : 's'} and ${secs % 60} seconds over ${st.n}.` : 'Everybody bailed out safe. Patch up in the Hangar and try again.';")
rep("stampT = clear && !victory ? 'clear' : how === 'fail' ? 'grounded' : '';","stampT = pat ? '' : clear && !victory ? 'clear' : how === 'fail' ? 'grounded' : '';")
rep("Mission ${si + 1}<br>","${pat ? 'Patrol' : `Mission ${si + 1}`}<br>")
rep(": 'The XP you earned is yours to keep.'}</div>",": pat ? (pb ? '<span class=\"red\">Your best patrol here yet.</span>' : `Your best here: ${S.pat[si].toLocaleString()}`) : 'The XP you earned is yours to keep.'}</div>")
rep("${nextOk ? 'Hangar' : 'Back to the Hangar'}</button>${nextOk ?","${nextOk ? 'Hangar' : 'Back to the Hangar'}</button>${nextOk ?")
rep("""<p class="sm">Leave now and you lose the XP from this mission.</p>""","""<p class="sm">${F && F.patrol ? 'Head home any time. You keep your XP.' : 'Leave now and you lose the XP from this mission.'}</p>""")
rep("""data-act="quit">Leave</button>""","""data-act="quit">${F && F.patrol ? 'Head home' : 'Leave'}</button>""")
# ---------- in flight: plain keys and slots instead of plates with rivets
rep("function drawWarm() {","function keyBox(x, y, w, h, t, go) { cx.save(); cx.lineWidth = 2.6; cx.strokeStyle = '#2b1a10'; cx.fillStyle = go ? '#f2b83c' : '#f7e7c1'; cx.beginPath(); cx.roundRect(x, y, w, h, 9); cx.fill(); cx.save(); cx.clip(); cx.fillStyle = go ? '#cd8d1f' : '#dfc792'; cx.fillRect(x, y + h - 5, w, 5); cx.restore(); cx.stroke(); cx.restore(); stencil(t, x + w / 2 + .5, y + h / 2 - 1, 13, '#2b1a10', 'center') }\nfunction drawWarm() {")
rep("nine(UI.n_btnC, 66, 44, 21, 14, b.x, b.y, b.w, b.h); stencil('SKIP', b.x + b.w / 2 + .5, b.y + b.h / 2, 13, '#2b1a10', 'center') }","keyBox(b.x, b.y, b.w, b.h, 'SKIP') }")
i=G.s.index("  if (boss && !boss.dead && boss.t > 1) { const bx0 = 116"); j=G.s.index("\n",i)
G.s=G.s[:i]+"  if (boss && !boss.dead && boss.t > 1) { const x = 118, w = W - 118 - 52, y = 14, h = 15, f = Math.max(0, boss.hp / boss.maxhp); cx.save(); cx.beginPath(); cx.roundRect(x, y, w, h, 6); cx.fillStyle = '#5a4331'; cx.fill(); cx.save(); cx.clip(); cx.fillStyle = '#d9402e'; cx.fillRect(x, y, w * f, h); cx.fillStyle = 'rgba(255,255,255,.28)'; cx.fillRect(x, y + 1, w * f, 4); cx.restore(); cx.lineWidth = 2.6; cx.strokeStyle = '#2b1a10'; cx.stroke(); cx.restore() }"+G.s[j:]
rep("nine(UI.n_plate, 46, 46, 14, 14, 60, H - 78, PW - 52, 70);","cx.beginPath(); cx.roundRect(60, H - 78, PW - 52, 70, 10); cx.fillStyle = '#3d3a52'; cx.fill(); cx.lineWidth = 2.6; cx.strokeStyle = '#2b1a10'; cx.stroke();")
rep("[70, 410, 2], [300, 470, 5], [100, 550, 0], [280, 610, 3], [80, 690, 1], [300, 740, 6], [170, 800, 4]];","[340, 250, 2], [70, 410, 2], [340, 420, 1], [300, 500, 5], [100, 550, 0], [340, 580, 2], [280, 640, 3], [80, 690, 1], [330, 740, 6], [170, 800, 4]];")
# ---------- Orpington's box keeps one size while you choose, down to the bottom of the screen
rep("<div class=\"dlgw\"><div class=\"dlg${B && B.step","<div class=\"dlgw\"><div ${B && B.hs && B.step !== 'type' && B.step !== 'intro' ? `style=\"min-height:calc(${640 - B.hs - 13}*var(--u))\"` : ''} class=\"dlg${B && B.step")
i=G.s.index("  B.hs = B.step === 'type' ? 350"); j=G.s.index("\n",i); ln=G.s[i:j]; G.s=G.s[:i]+G.s[j+1:]
rep("  let strip = '';\n","  let strip = '';\n"+ln+"\n")
rep(".dlg.who .dft{display:none}\n",".dlg.who .dft{display:none}\n.dlg{display:flex;flex-direction:column}.dlg .dft{margin-top:auto}.dlg .menu{margin-top:auto}\n")
rep("launch, step: update,","launch, patrol: si => launch(si, false, true), openMap: () => { sel = 0; opsGo = 'map'; hangar(); enterOps(); officeT = 1; zoomT = 1 }, turn: v => { zoomK = ''; zoomT = 0; ow = v; owv = v; officeUI() }, set owv(v) { owv = v }, step: update,")
G.save()
