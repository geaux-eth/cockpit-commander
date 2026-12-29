# second half of r1: end pages, Wardens, bounties, loading up
P='master.html'; s=open(P).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
def cut(a,b,new=''):
    global s
    assert s.count(a)==1,(s.count(a),a); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
cut("function pilotCard(p) {","function endMission(how) {")
cut("  else if (a === 'up') { const k = b.dataset.k;","  else if (a === 'paint')"); cut("  else if (a === 'paint')","\n"); 
R("flies again at the same level.","flies again with every upgrade.",2); R("${TYPES[p.type].craft[tier(p)]} · Lv ${p.lvl}<br>","${TYPES[p.type].kind} pilot<br>")
R("Pilots level up, upgrade their aircraft and fly all 8 missions.","With a pilot you earn points, upgrade your aircraft and fly all 8 missions.")
R("p.kit = 2; delete p.lvl; delete p.xp; delete p.pts }","p.kit = 2; delete p.lvl; delete p.xp; delete p.pts } s.patT = {}; for (const k in s.pat || {}) s.patT[k] = Date.now()")
# ---- the end of a mission
cut("  if (how === 'quit' && !F.patrol) { for (const [id, l, x, n] of F.snap)","  if (F.job) { jobEnd(how); return }","  if (how === 'quit' && !F.patrol) { SCR = 70; F = null; state = 'ui'; save(); if (S.demo) { demoOut(); return } hangar(); return }   // no points for a mission you don't finish (GEAUX, Dec 27 and 29)\n")
R("  S.points += Math.round(F.score); if (F.score > S.best) S.best = Math.round(F.score); if (clear) {","  const best0 = (S.bests || {})[si] || 0, pay = clear ? Math.max(0, Math.round(F.score) - best0) : 0; S.points += pay; if (clear) {")
cut("  nibbles({ type: 'score', score: Math.round(F.score) }, 'mission');\n  save();\n  const pb = pat","  const title = pat ?","""  save(); if (pat) { patrolEnd(); return }
""")
R("const title = pat ? 'Patrol over' : clear ?","const title = clear ?")
cut(" : pat ? `${Math.floor(secs / 60)} minute"," : 'Everybody bailed out safe.")
R("nextOk = clear && !victory, stampT = pat ? '' : clear","nextOk = clear && !victory, stampT = clear")
R("xpRow(at, u1, c, 336 + i * 74, c.p.mia ?","pilRow(at, u1, c, 402 + i * 54, c.p.mia ?")
R("`font-size:${u1(12)};color:#6b4a2c`)}>Points</div><div class=\"t\" ${at(28, 205, 0,","`font-size:${u1(12)};color:#6b4a2c`)}>Score</div><div class=\"t\" ${at(28, 205, 0,")
cut(" : `<div class=\"t\" ${at(28, 263, 0, `font-size:${u1(13)}`)}>${pat ?","\n    <div class=\"t\" ${at(28, 309, 0"," : ''}")
R("""    <div class="t" ${at(28, 309, 0, `font-size:${u1(15)}`)}>Your pilots</div>${rows}""","""    ${clear ? `<div class="t" ${at(28, 308, 0, `font-size:${u1(12)};color:#6b4a2c`)}>${best0 ? 'Points for beating your best' : 'Points earned'}</div><div class="t" ${at(27, 323, 0, `font-size:${u1(25)}`)}>${ptTag(pay, u1, 24, '+')}</div><div class="t" ${at(214, 308, 0, `font-size:${u1(12)};color:#6b4a2c`)}>${best0 ? 'Your best here' : 'Squadron points'}</div><div class="t" ${at(213, 327, 0, `font-size:${u1(17)}`)}>${best0 ? num(Math.max(best0, pts)) : ptTag(S.points, u1, 16)}</div>` : `<div class="t" ${at(28, 262, 0, `font-size:${u1(14.5)}`)}>No points this time.</div><div class="t" ${at(28, 283, 0, `font-size:${u1(13)};color:#6b4a2c`)}>Win the mission to earn them.</div>`}
    <div class="t" ${at(28, 372, 0, `font-size:${u1(15)}`)}>Your pilots</div>${rows}""")
R("function pause(fromMachine) {","""/* ================= WARDENS (GEAUX, Dec 29): the best patrol over a place holds its title. Beat it and the title is yours; the days it's held are counted ================= */
let WARD = null;   // who holds each place across every player: [{ name, token, score, since }], filled in by the server once there is one. Until then the only patrols this game knows are your own
const wardAt = i => { const o = (S.pat || {})[i], w = WARD && WARD[i]; return w && !(o > w.score) ? w : o ? { you: 1, name: 'You', score: o, since: (S.patT || {})[i] || Date.now() } : null };
const heldFor = w => { const d = Math.floor((Date.now() - w.since) / 864e5); return d < 1 ? 'since today' : d + ' day' + (d === 1 ? '' : 's') };
function patrolEnd() { const si = F.si, pts = Math.round(F.score), secs = Math.floor(F.t), down = F.downed, w0 = wardAt(si), took = !w0 || (!w0.you && pts > w0.score), pb = pts > ((S.pat || {})[si] || 0), [u1, at] = sheetAt();
  if (pb) { (S.pat = S.pat || {})[si] = pts; if (took) (S.patT = S.patT || {})[si] = Date.now() } S.best = Math.max(S.best || 0, pts); nibbles({ type: 'score', score: pts }, 'patrol'); if (pb) setTimeout(() => nibbles({ type: 'stat', id: 'patrol-' + (si + 1), value: pts, label: STAGES[si].n }, 'patrol'), 1300); save(); if (took) musSting('win');
  F = null; state = 'ui'; view = ''; pickM = si; const w = wardAt(si), mine = !!w.you, mid = (y, z, f, x) => `style="left:${u1(20)};width:${u1(320)};top:${u1(y)};font-size:${u1(z)};text-align:center;white-space:normal${f ? ';font-family:Typed,monospace' : ''}${x || ''}"`, tile = (x, big, sm) => `<div style="position:absolute;left:${u1(x)};top:${u1(408)};width:${u1(98)};height:${u1(70)};background:#f7ebcb;border:${u1(2)} solid #2b1a10;border-radius:${u1(6)};box-sizing:border-box"></div><div class="t" ${at(x, 419, 98, `font-size:${u1(20)};text-align:center`)}>${big}</div><div class="t" ${at(x, 452, 98, `font-size:${u1(12)};text-align:center;color:#6b4a2c`)}>${sm}</div>`;
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${mid(28, took ? 34 : 30, 1)}>${took ? 'NEW WARDEN!' : pb ? 'NEW BEST!' : 'PATROL OVER'}</div><div class="t" ${mid(76, 14.5)}>${took ? 'You are the Warden of' : mine ? 'You are still the Warden of' : 'You flew over'}</div><div class="t" ${mid(95, 24, 1)}>${PLACE(si)}</div>
    <img ${at(50, 134, 260, `height:${u1(258)};object-fit:contain${mine ? '' : ';filter:grayscale(1) brightness(.8);opacity:.6'}`)} src="${UI['warden' + si].src}" alt="The Warden's Star of ${esc(STAGES[si].n)}">
    ${tile(26, num(pts), 'Score')}${tile(131, down, 'Shot down')}${tile(236, Math.floor(secs / 60) + ':' + String(secs % 60).padStart(2, '0'), 'Time')}
    <div class="t" ${mid(496, 14)}>${took ? 'Hold the title as long as you can.' : mine ? `${pb ? 'You raised the score to beat.' : `Your best here: ${num(w.score)}`}` : `Warden: ${esc(w.name)}, ${num(w.score)}`}</div><div class="t" ${mid(518, 13, 0, ';color:#6b4a2c')}>${took ? 'Your days start counting now.' : `Held ${heldFor(w)}`.replace('Held since', 'Held since').replace(/Held (\\d)/, 'Held for $1')}</div>
    <button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="${S.demo ? 'demoOut' : 'hangar'}">Hangar</button><button class="b3 go" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act="patrol">Patrol again</button></div>`) }
function wardenPage() { const [u1, at] = sheetAt(); view = ''; let top = null; STAGES.forEach((_, i) => { const w = wardAt(i); if (w && (!top || w.since < top[1].since)) top = [i, w] });
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${at(28, 26, 304, `font-size:${u1(24)};font-family:Typed,monospace`)}>Wardens</div><div class="t" ${at(28, 58, 304, `font-size:${u1(13)};white-space:normal`)}>The best patrol over a place holds its title. Beat it and the title is yours.</div>
    ${STAGES.map((st, i) => { const w = wardAt(i), y = 100 + i * 53; return `<img ${at(26, y, 44, `height:${u1(48)};object-fit:contain${w ? '' : ';filter:grayscale(1) brightness(1.1);opacity:.45'}`)} src="${UI['warden' + i].src}" alt=""><div class="t" ${at(80, y + 6, 0, `font-size:${u1(14.5)}`)}>${esc(st.n)}</div><div class="t" ${at(80, y + 26, 0, `font-size:${u1(12.5)};color:${w ? '#a32a1e' : '#6b4a2c'}`)}>${w ? `${esc(w.name)}, ${heldFor(w)}` : 'No Warden yet'}</div>${w ? `<div class="t" style="right:${u1(28)};top:${u1(y + 14)};font-size:${u1(15)}">${num(w.score)}</div>` : ''}` }).join('')}
    <div class="t" ${at(28, 532, 304, `font-size:${u1(13)};text-align:center`)}>${top ? `Held the longest: ${esc(top[1].name)}, ${esc(STAGES[top[0]].n)}` : 'Win a place, then patrol it to take its title.'}</div>
    <button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="craftBack">Back</button></div>`) }
/* ================= LOADING UP: supplies buy up to two things for one mission ================= */
const LOADS = [['B', 'Artillery shell', 'One more strike from the ground crew.', 40, 'puB'], ['H', 'Repair kit', "Patches you up once, when you're nearly down.", 40, 'puH'], ['F', 'Squadron call', 'Tap it to bring in your other pilots.', 60, 'puF']];
let LOAD = {}, LOADED = null, LOADP = 0; const loadCost = () => LOADS.reduce((n, q) => n + (LOAD[q[0]] ? q[3] : 0), 0);
const goMission = si => { if ((S.sup || 0) >= 40) { LOAD = {}; loadPage(si) } else depart(si, false) };
function loadPage(si) { const [u1, at] = sheetAt(), left = (S.sup || 0) - loadCost(), n = LOADS.filter(q => LOAD[q[0]]).length, L = LOADS.filter(q => q[0] !== 'F' || S.deployed.length > 1); LOADP = si; state = 'ui'; view = '';
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${at(28, 26, 220, `font-size:${u1(24)};font-family:Typed,monospace`)}>Load up</div><div class="t" style="right:${u1(28)};top:${u1(28)};font-size:${u1(18)}">${supTag(left, u1, 18)}</div><div class="t" ${at(28, 58, 304, `font-size:${u1(15)}`)}>${PLACE(si)}</div><div class="t" ${at(28, 82, 304, `font-size:${u1(13.5)};white-space:normal;line-height:1.35`)}>Take up to two things with you. They only last for this mission.</div>
    ${L.map(([k, nm, tx, pr, im], i) => { const y = 134 + i * 142, on = LOAD[k], ok = on || (n < 2 && left >= pr); return `<div style="position:absolute;left:${u1(22)};top:${u1(y)};width:${u1(316)};height:${u1(130)};background:${on ? '#fbe3a0' : '#f7ebcb'};border:${u1(on ? 3 : 2)} solid #2b1a10;border-radius:${u1(6)};box-sizing:border-box"></div><img ${at(34, y + 20, 90, `height:${u1(90)};object-fit:cover;object-position:0 0`)} src="${SPR.fx[im].src}" alt=""><div class="t" ${at(136, y + 14, 190, `font-size:${u1(16)}`)}>${nm}</div><div class="t" ${at(136, y + 36, 190, `font-size:${u1(12.5)};white-space:normal;line-height:1.3`)}>${tx}</div><button class="b3 ${on ? '' : ok ? 'go' : ''}" ${at(136, y + 78, 186, `height:${u1(40)};font-size:${u1(14)};padding:0`)} data-act="loadPick" data-k="${k}" ${ok ? '' : 'disabled'} aria-pressed="${!!on}">${on ? 'Take it off' : supTag(pr, u1, 14)}</button>` }).join('')}
    <button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="${S.demo ? 'demoOut' : 'craftBack'}">Back</button><button class="b3 go" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act="loadGo">Take off</button></div>`) }
function pause(fromMachine) {""")
R("'Head home any time. You keep your XP.' : F && (F.job || F.gc) ? 'Leave now and the job stays on the board.' : 'Leave now and you lose the XP from this mission.'","'Head home any time. Your score still counts.' : F && F.gc ? 'Leave now and you can try again from the board.' : F && F.job ? (F.job.k === 'rescue' ? 'Leave now and you can try again from the board.' : 'Leave now and the bounty stays on the board.') : 'Leave now and you earn no points.'")
R("if (F && !F.ended) { nibbles({ type: 'score', score: Math.round(F.score) }, 'mission'); save() }","if (F && !F.ended && F.patrol) nibbles({ type: 'score', score: Math.round(F.score) }, 'patrol'); if (F) save()")
R("  else if (a === 'takeoff') canPick(false).length ? pickCraft(pickM, false) : depart(pickM, false);\n  else if (a === 'pickGo') depart(PK2.si, PK2.patrol);\n  else if (a === 'pickBack') officeUI(true);","""  else if (a === 'takeoff') canPick(false).length ? pickCraft(pickM, false) : goMission(pickM);
  else if (a === 'pickGo') PK2.patrol ? depart(PK2.si, true) : goMission(PK2.si);
  else if (a === 'craftBack') { sfx.swap(); officeUI(true) }
  else if (a === 'wardens') { sfx.swap(); wardenPage() }
  else if (a === 'loadPick') { const k = b.dataset.k; LOAD[k] = LOAD[k] ? 0 : 1; if (!sp(LOAD[k] ? 'ratchet' : 'equip', .5)) sfx.swap(); loadPage(LOADP) }
  else if (a === 'loadGo') { S.sup = (S.sup || 0) - loadCost(); LOADED = LOAD; save(); depart(LOADP, false) }""")
R("""data-act="pickBack">Back</button><button class="b3 go" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act="pickGo">""","""data-act="craftBack">Back</button><button class="b3 go" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act="pickGo">""")
# ---- the map page of a won place
R(" Patrol it to see how long you can last.${best ? ` Your best patrol: ${best.toLocaleString()} points.` : ''}`, 0,"," ${ward ? `Warden: ${esc(ward.name)}, ${heldFor(ward)}. Best patrol: ${num(ward.score)}.` : 'It has no Warden yet. Patrol it to take the title.'}`, 0,")
R("best = (S.pat || {})[i];\n","ward = wardAt(i);\n")
R("""data-act="takeoff" ${short ? 'disabled' : ''}>Fly again</button>`, 84)""","""data-act="takeoff" ${short ? 'disabled' : ''}>Fly again</button><button class="b3" style="left:auto;right:calc(22*var(--u));top:calc(13*var(--u));width:calc(88*var(--u));height:calc(28*var(--u));font-size:calc(11*var(--u))" data-act="wardens">Wardens</button>`, 84)""")
# ---- bounties
R("jobsOn().length ? 'Your jobs are pinned here. Tap one to read it.'","jobsOn().length ? 'Your bounties are pinned here. Tap one to read it.'")
R("'There is a job on the board. Tap it","'There is a bounty on the board. Tap it")
R("page(JOB_N[pickJob], howHTML(pickJob, 14),","page(JOB_N[pickJob] + bountyTag(pickJob), howHTML(pickJob, 14),")
R("let pickJob = '';","let pickJob = ''; const bountyAt = k => BYPLACE[k] ? nextOf(k) : 0, bountyTag = k => paidFor(k, bountyAt(k)) ? '' : `<span style=\"position:absolute;right:0;top:0\">${ptTag(BOUNTY(k, bountyAt(k)), n => `calc(${n}*var(--u))`, 16)}</span>`;")
R("font-size:calc(17*var(--u))\">${h}</div>","font-size:calc(17*var(--u));right:calc(24*var(--u))\">${h}</div>")
R("wordsIn((S.jobs || {}).convoy ? 'Stopped ' + S.jobs.convoy : 'Bomber job', 14, 90, w - 28, 28, 23, BODYF, '#2b1a10') }","payOn(k, 0, 14, 88, w - 28) }")
R("wordsIn(PLACE(a), 134, 58, w - 146, h - 68, 26, BODYF, '#2b1a10') } }) }","wordsIn(PLACE(a), 134, 58, w - 146, 30, 26, BODYF, '#2b1a10'); payOn(k, a, 134, 88, w - 146) } }) }")
R("won = STAGES.map((s, i) => i).filter(i => S.cleared[i]), J = jobsOn(),","payOn = (k, a, x, y, w) => paidFor(k, a) ? wordsIn('Collected', x, y, w, 26, 21, BODYF, '#5c7a34') : (fitIn(UI.coin, x, y, 26, 26), wordsIn(num(BOUNTY(k, a)), x + 32, y, w - 32, 28, 24, BODYF, '#a32a1e')), won = STAGES.map((s, i) => i).filter(i => S.cleared[i]), J = jobsOn(),")
R("head('Squadron total', w); wordsIn(Math.round(S.points).toLocaleString(), 14, 56, w - 28, 38, 34, BODYF, '#2b1a10'); wordsIn('Best ' + Math.round(S.best || 0).toLocaleString(), 14, 94, w - 28, 26, 23, BODYF, '#2b1a10')","head('Squadron points', w); fitIn(UI.coin, 14, 60, 44, 44); wordsIn(num(S.points), 66, 62, w - 80, 44, 36, BODYF, '#2b1a10')")
R("  const names = J.men ? J.men.map(m => pilot(m.id))","  const pay = ok && (S.demo || !paidFor(J.k, J.a)) ? BOUNTY(J.k, J.a) : 0, still = !ok && !paidFor(J.k, J.a) ? BOUNTY(J.k, J.a) : 0; if (pay && !S.demo) S.points += pay;\n  const names = J.men ? J.men.map(m => pilot(m.id))")
R("if (!S.demo) { S.points += pts; if (ok) (S.jobs = S.jobs || {})[J.k] = ((S.jobs || {})[J.k] || 0) + 1 } nibbles({ type: 'score', score: pts }, 'mission'); save();","if (!S.demo && ok) (S.jobs = S.jobs || {})[J.k] = ((S.jobs || {})[J.k] || 0) + 1; save();")
R(", up = p.lvl - c.lv0, full = p.xp / need(p.lvl) * 100, dead = J.trucks",", row = payRow(at, u1, 468, pay, still ? `The bounty is still up: ${num(still)} points` : ok && !res ? 'You already collected this bounty.' : ''), dead = J.trucks")
R("baseEnd(J, ok, c, u1, at); return }","baseEnd(J, ok, row, u1, at); return }"); R("dogEnd(J, ok, c, u1, at); return }","dogEnd(J, ok, row, u1, at); return }")
R("function baseEnd(J, ok, c, u1, at)","function baseEnd(J, ok, row, u1, at)"); R("function dogEnd(J, ok, c, u1, at)","function dogEnd(J, ok, row, u1, at)")
R("    ${xpRow(at, u1, c, 470)}","    ${row}",2); R("    ${xpRow(at, u1, c, y)}","    ${row}"); R("  const y = 470;\n","")
R("pts = Math.round(F.score) + (ok && J.k === 'rescue' ? 0 : 0), res =","res =")
R("if (!S.demo) S.points += pts; nibbles({ type: 'score', score: pts }, 'mission'); save();","save();")
R("${tile(131, pts.toLocaleString(), 'Points')}${tile(236, supTag","${tile(131, pts.toLocaleString(), 'Score')}${tile(236, supTag")
R("'Your supplies buy better defenses.'","'Spend supplies on defenses, or load up before a mission.'")
# ---- straight to the new pages, and the gold demo
R("S.pilots.forEach(p => { p.pts = 9; p.up","S.points = 400000; S.pilots.forEach(p => { p.up")
R("fx.push({ kitUp: 1, x: F.x, y: F.y, t: 0, life: 1 }) }","F.kitT = 1.1 }")
R("if (F.kitR) q('puH', 86, 34);","if (F.kitT > 0) { F.kitT -= dtLast; const im = SPR.fx.puH; if (sprOk(im)) { const n = im.naturalHeight; cx.globalAlpha = Math.min(1, F.kitT * 3); cx.drawImage(im, 0, 0, n, n, F.x - 21, F.y - 84 + F.kitT * 22, 42, 42); cx.globalAlpha = 1 } } if (F.kitR) q('puH', 86, 34);")
R("each fly differently, level up, evolve their aircraft and spend upgrade points in a hangar screen","each fly differently, and points earned on missions upgrade them in a hangar screen")
R("|crew|groundcrew|desk)\\b/","|crew|groundcrew|desk|loadup)\\b/")
R("  else if (JOBQ === 'crew') {","  else if (JOBQ === 'loadup') { S.sup = 160; (function w() { ART_READY ? loadPage(0) : setTimeout(w, 150) })() }\n  else if (JOBQ === 'crew') {")
open(P,'w').write(s)
