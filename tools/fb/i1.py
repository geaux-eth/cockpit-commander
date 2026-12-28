# GEAUX, Dec 27 (11:47 pm): Medal of Accuracy at 90%, the Golden Gunner, DOGFIGHT, DEFEATED!, every sentence on its own line. Run once.
import base64
D='art/duel/'; b64=lambda f:base64.b64encode(open(D+f,'rb').read()).decode()
s=open('master.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# ---- pictures
r("UIK.d_cabRoom = ","UIK.d_gunner = 'data:image/webp;base64,"+b64('gunner.webp')+"';\nUIK.d_cabRoom = ")
r("const turnTag = t =>","// each ace in the air, his propeller turning, and the Golden Gunner turning on its stand (tools/duel/flyart.py)\nconst ACEFLY = ["+', '.join('"data:image/webp;anim=1;base64,'+b64(f'fly{i}.webp')+'"' for i in range(6))+"], GOLDTURN = \"data:image/webp;anim=1;base64,"+b64('gunnerTurn.webp')+"\";\nconst turnTag = t =>")
# ---- every sentence starts on its own line and no line is left with a stray word or two (GEAUX, Dec 27)
r("function hideUI() {","""const BREAK = /([.!?]["'”’)]?)\\s+(?=["'“‘(]?[A-Z0-9])/;
function tidyText() { for (const el of ui.querySelectorAll('*:not([data-ln])')) { if (![...el.childNodes].some(n => n.nodeType === 3 && n.data.trim()) || el.closest('.dlg,svg,style,script,button')) continue; el.dataset.ln = 1; if (getComputedStyle(el).whiteSpace === 'nowrap') continue; el.classList.add('bal');
    const L = [[]]; let br = 0; for (const n of [...el.childNodes]) { if (n.nodeName === 'BR') { L.push([]); br = 1; continue } if (n.nodeType !== 3) { L[L.length - 1].push(n); continue }
      let t = n.data, m; while ((m = t.match(BREAK)) && !/\\bNo\\.$/.test(t.slice(0, m.index + 1))) { const k = m.index + m[1].length; L[L.length - 1].push(document.createTextNode(t.slice(0, k))); L.push([]); t = t.slice(k).trimStart() } if (t) L[L.length - 1].push(document.createTextNode(t)) }
    const G = L.filter(q => q.some(n => n.nodeType !== 3 || n.data.trim())); if (G.length > 1) el.replaceChildren(...G.map(q => { const c = document.createElement('span'); c.className = 'sn'; c.dataset.ln = 1; c.append(...q); return c })) } }
new MutationObserver(tidyText).observe(ui, { childList: true, subtree: true });
function hideUI() {""")
i=s.index(".sheet4{position:absolute"); s=s[:i]+".bal,.sn{text-wrap:balance}.sn{display:block}\n"+s[i:]
r("function wrap(s, maxW) { const words = s.split(' '), out = []; let line = ''; for (const w of words) { const tl = line ? line + ' ' + w : w; if (cx.measureText(tl).width > maxW) { out.push(line); line = w } else line = tl } if (line) out.push(line); return out }",
"""function wrap1(s, maxW) { const words = s.split(' '), out = []; let line = ''; for (const w of words) { const tl = line ? line + ' ' + w : w; if (line && cx.measureText(tl).width > maxW) { out.push(line); line = w } else line = tl } if (line) out.push(line); return out }
// one list of lines for each sentence, evened out so none ends in a stray word
function sentences(s, maxW) { return s.split(/(?<=[.!?]["']?)\\s+(?=["']?[A-Z0-9])/).map(q => { let L = wrap1(q, maxW); if (L.length > 1) for (let w = maxW - 4; w > maxW * .5; w -= 4) { const M = wrap1(q, w); if (M.length > L.length) break; L = M } return L }) }
// pages of up to n lines; a sentence isn't split over two pages if it fits on one
function paged(s, maxW, n) { const P = [[]]; for (const L of sentences(s, maxW)) { if (P[P.length - 1].length && P[P.length - 1].length + L.length > n) P.push([]); for (const l of L) { if (P[P.length - 1].length >= n) P.push([]); P[P.length - 1].push(l) } } return P }""")
r("const all = wrap(m.text, bx + bw - tx - 10), np = Math.max(1, Math.ceil(all.length / 3)), per = Math.ceil(all.length / np), pg = Math.min(np - 1, Math.floor(m.age / (m.age + Math.max(m.t, .001)) * np)), lines = all.slice(pg * per, pg * per + per),","const all = m.pg || (m.pg = paged(m.text, bx + bw - tx - 10, 3)), np = all.length, pg = Math.min(np - 1, Math.floor(m.age / (m.age + Math.max(m.t, .001)) * np)), lines = all[pg], per = lines.length,")
i=s.index("for (const l of JOB_HOW()[J.k]) { let c = ''"); j=s.index("rows.push([c, 1]) }",i)+len("rows.push([c, 1]) }")
s=s[:i]+"for (const l of JOB_HOW()[J.k]) for (const L of sentences(l, mw)) L.forEach((t, i) => rows.push(i === L.length - 1 ? [t, 1] : [t]));"+s[j:]
# ---- the Medal of Accuracy: 9 of 10 (kept apart from the old medals, which were given for 7 of 10)
r("medal = clear && F.downed >= F.spawned * .7;","up = enemies.filter(e => !e.dead && !e.nc && !['boss', 'robot', 'mage'].includes(e.type)).length, seen = Math.max(F.downed, F.spawned - (clear ? up : 0)), pct = seen ? Math.floor(F.downed / seen * 100) : 0, medal = clear && F.downed >= seen * .9;   // whoever is still up when the boss goes down doesn't count against you")
r("if (medal) S.medals[si] = true;","if (medal) { (S.acc = S.acc || {})[si] = true; if (goldWon() && !S.gold) goldDue = true }")
r("of = F.spawned,","of = seen,")
r("if (F.bossW > 4) for (const e of L) e.leave = 1; break","if (F.bossW > 4) for (const e of L) if (!e.leave) { e.leave = 1; e.nc = 1; F.spawned-- } break")   # sent home by the Dreadnought: not a miss
r("if (!isBoss) { F.downed++;","if (!isBoss) { F.downed++; if (e.nc) { e.nc = 0; F.spawned++ }")
i=s.index("""<div class="t" ${at(clear ? 68 : 28, 263, 0, `font-size:${u1(13)}`)}>${clear ? (medal ?"""); j=s.index("</div>",i)
s=s[:i]+"""${clear ? `<div class="t" ${at(68, 252, 0, `font-size:${u1(16)};font-family:Typed,monospace`)}>Medal of Accuracy</div><div class="t" ${at(68, 274, 0, `font-size:${u1(13)}`)}>${medal ? `You shot down ${pct}%.` : `You shot down ${pct}%. You need 90%.`}</div>` : `<div class="t" ${at(28, 263, 0, `font-size:${u1(13)}`)}>${pat ? (pb ? '<span class="red">Your best patrol here yet.</span>' : `Your best here: ${S.pat[si].toLocaleString()}`) : 'The XP you earned is yours to keep.'}</div>`}"""+s[j+6:]
# ---- the Golden Gunner
r("const shapes = {}; function shapeOf(k) {","""// THE GOLDEN GUNNER: win all eight Medals of Accuracy and a golden fighter goes on top of the cabinet
const goldWon = () => STAGES.every((_, i) => (S.acc || {})[i]); let goldDue = false;
function goldPage(next) { const u1 = n => `calc(${n}*var(--u))`, c = (y, z, f) => `style="left:${u1(20)};width:${u1(320)};top:${u1(y)};font-size:${u1(z)};text-align:center;white-space:normal${f ? ';font-family:Typed,monospace' : ''}"`; musSting('win'); haptic([60, 40, 60]);
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${c(34, 31, 1)}>GOLDEN GUNNER</div><div class="t" ${c(80, 14.5)}>You earned every Medal of Accuracy.</div><img style="left:${u1(45)};top:${u1(120)};width:${u1(270)};height:${u1(340)};object-fit:contain" src="${GOLDTURN}" alt="A golden fighter plane on a wooden stand"><div class="t" ${c(490, 14.5)}>It stands on your medal cabinet in the Ops Room.</div>
    <button class="b3 go" style="left:${u1(8)};top:${u1(582)};width:${u1(344)};height:${u1(47)};font-size:${u1(17)}" data-act="${next}">Continue</button></div>`) }
const shapes = {}; function shapeOf(k) {""")
r("cab: [1, 173, 327, 87, 110.5],","gold: [1, 196, 288, 41, 43], cab: [1, 173, 327, 87, 110.5],")
r("v => (.2 + (2.35 - (2.35 - v / 306)) * .985) / 5.03 * h / (w / 1145)); cx.restore() }","v => (.2 + (2.35 - (2.35 - v / 306)) * .985) / 5.03 * h / (w / 1145)); cx.restore(); goldAt(ZR.gold[1] + ZR.gold[3] / 2, 332, 42) }")
r("function drawMedals(cw, Y) {","""function goldAt(x, yb, h) { const src = UI.d_gunner, on = goldWon(); if (!sprOk(src)) return; const w = h * src.naturalWidth / src.naturalHeight; if (on) { cx.fillStyle = 'rgba(38,22,12,.34)'; cx.beginPath(); cx.ellipse(x + w * .06, yb - h * .03, w * .3, h * .04, 0, 0, 7); cx.fill() } cx.drawImage(on ? src : shapeOf('d_gunner'), x - w / 2, yb - h, w, h) }
// up close: the top of the cabinet, and the trophy turning on it (the turning picture sits in the page, over this)
function drawGold(cl, a) { cx.save(); cx.globalAlpha = a; cx.fillStyle = '#231812'; cx.fillRect(0, 0, W, H); cx.drawImage(cl, 0, 0, cl.naturalWidth, 6, -40, 0, 440, 459); const c = UI.d_cabClose, k = .42; if (sprOk(c)) { cx.fillStyle = 'rgba(38,22,12,.28)'; cx.fillRect(W / 2 - 572 * k, 372, 1145 * k + 14, 100); cx.drawImage(c, W / 2 - 572 * k, 364, 1145 * k, 1500 * k) }
  const el = document.getElementById('trt'), live = el && el.complete && el.naturalWidth && zoomT === 1 && zoomDir >= 0 && a >= 1; if (el) el.style.opacity = live ? 1 : 0; if (!live) goldAt(W / 2, 384, 330); else { cx.fillStyle = 'rgba(38,22,12,.34)'; cx.beginPath(); cx.ellipse(W / 2 + 16, 374, 84, 13, 0, 0, 7); cx.fill() } cx.restore() }
function drawMedals(cw, Y) {""")
r("cork: UI.corkClose, pegs: UI.pegsClose,","cork: UI.corkClose, gold: UI.corkClose, pegs: UI.pegsClose,")
r("if (cl && a > 0) { const C = CLOSE_V[zoomK],","if (cl && a > 0 && zoomK === 'gold') drawGold(cl, a); else if (cl && a > 0) { const C = CLOSE_V[zoomK],")
r("put('d_medal' + i, S.medals[i],","put('d_medal' + i, (S.acc || {})[i],")
r("else if (zoomK === 'cab') showUI(page('Medals', 'Shoot down 7 of every 10 in a mission to earn its medal. Beat a place\\'s ace in a duel to earn his wings.', 0, go), keep);",
"""else if (zoomK === 'cab') showUI(page('Medals of Accuracy', 'Shoot down 90% in a mission to earn its medal. Earn all eight to win the Golden Gunner. Win a dogfight to earn that ace\\'s wings.', 0, go), keep);
  else if (zoomK === 'gold') { const n = STAGES.filter((_, i) => (S.acc || {})[i]).length; showUI(page('Golden Gunner', goldWon() ? 'You earned every Medal of Accuracy.' : `Earn all eight Medals of Accuracy to win it. You have ${n} so far.`, 0, go).replace('id="stage">', 'id="stage">' + (goldWon() && up ? `<img id="trt" src="${GOLDTURN}" alt="The Golden Gunner" style="position:absolute;opacity:0;pointer-events:none;left:50%;transform:translateX(-50%);top:calc(54px*var(--s,1));height:calc(330px*var(--s,1))">` : '')), keep) }""")
r("const a = b.dataset.act, id = b.dataset.id,","if (goldDue && ['hangar', 'next', 'toRescue'].includes(b.dataset.act)) { goldDue = false; S.gold = 1; save(); goldPage(b.dataset.act); return }\n  const a = b.dataset.act, id = b.dataset.id,")
# ---- fly a won mission again for its medal
r("page = (h, p, back, fw) =>","page = (h, p, back, fw, bw) =>")
r("""'<button class="b3 bk" data-act="leaveOffice">Hangar</button>'}""","""`<button class="b3 bk"${bw ? ` style="width:calc(${bw}*var(--u));font-size:calc(12.5*var(--u))"` : ''} data-act="leaveOffice">Hangar</button>`}""")
i=s.index("showUI(page(PLACE(i), done && i !== S.stage ?"); j=s.index("keep) }",i)
s=s[:i]+"""const again = done && i !== S.stage, best = (S.pat || {})[i];
    showUI(again ? page(PLACE(i), `${(S.acc || {})[i] ? 'You earned its Medal of Accuracy.' : 'Fly it again and shoot down 90% to earn its Medal of Accuracy.'} Patrol it to see how long you can last.${best ? ` Your best patrol: ${best.toLocaleString()} points.` : ''}`, 0, `<button class="b3" style="left:calc(98*var(--u));width:calc(108*var(--u));font-size:calc(12.5*var(--u))" data-act="patrol" ${short ? 'disabled' : ''}>Patrol</button><button class="b3 go" style="right:calc(8*var(--u));width:calc(140*var(--u));font-size:calc(14*var(--u))" data-act="takeoff" ${short ? 'disabled' : ''}>Fly again</button>`, 84)
      : page(PLACE(i), open ? (short ? 'This one takes all three: a fighter, a bomber and a helicopter.' : esc(st.brief)) : `Held by the ${st.foe.replace(/^The /, '')}. Win ${esc(STAGES[i - 1].n)} first.`, 0, `<button class="b3 go fw" data-act="takeoff" ${open && !short ? '' : 'disabled'}>Take off</button>`), """+s[j:]
r("else if (a === 'takeoff') depart(pickM, pickM !== S.stage && !!S.cleared[pickM]);","else if (a === 'takeoff') depart(pickM, false);\n  else if (a === 'patrol') depart(pickM, true);")
r("if (F.patrol) xp = Math.max(1, Math.round(xp * .5));","if (F.patrol || F.again) xp = Math.max(1, Math.round(xp * .5));")
r("F.job = job || null;","F.job = job || null; F.again = !patrol && !school && !job && si !== S.stage && !!S.cleared[si];   // flying a won mission again, for its medal\n ")
# ---- DOGFIGHT (GEAUX's name)
r("duel: 'DUEL' }","duel: 'DOGFIGHT' }"); r("[['Duel', 38, 27, '#a32a1e']]","[['Dogfight', 38, 27, '#a32a1e']]"); r('<div class="or2">DUEL</div>','<div class="or2">DOGFIGHT</div>')
i=s.index("duel: ['Get behind him"); j=s.index("]",i); s=s[:i]+"duel: ['Defeat your opponent.', 'Earn his wings.']"[:-1]+s[j:]
r("[?&]job=(rescue|convoy|duel)\\b/) || [])[1];","[?&]job=(rescue|convoy|duel|dogfight|gold)\\b/) || [])[1]?.replace('dogfight', 'duel');")
# ---- his page
r("function jobEnd(how) { const J = F.job,","""// the end of a dogfight, in GEAUX's words and order (Dec 27): DEFEATED! / You took down the ace of / PLACE, the ace still flying, then his wings
function dogEnd(J, ok, c, u1, at) { const mid = (y, z, f, x) => `style="left:${u1(20)};width:${u1(320)};top:${u1(y)};font-size:${u1(z)};text-align:center;white-space:normal${f ? ';font-family:Typed,monospace' : ''}${x || ''}"`;
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${mid(28, 37, 1, ok ? '' : ';color:#a32a1e')}>${ok ? 'DEFEATED!' : 'SHOT DOWN'}</div><div class="t" ${mid(78, 14.5)}>${ok ? 'You took down the ace of' : 'You were taken down by the ace of'}</div><div class="t" ${mid(97, 24, 1)}>${PLACE(J.a)}</div>
    <img ${at(35, 134, 290, `height:${u1(200)};object-fit:contain`)} src="${ACEFLY[J.a]}" alt="The ace of ${esc(STAGES[J.a].n)}, flying"><div class="t" ${mid(ok ? 342 : 356, 14.5)}>${ok ? 'His wings go in your cabinet.' : 'Dodge him until your loop is ready. Then go over the top.'}</div>${ok ? `<img ${at(85, 370, 190, `height:${u1(76)};object-fit:contain`)} src="${UI['d_wings' + J.a].src}" alt="His wings">` : ''}
    ${xpRow(at, u1, c, 470)}
    <button class="b3 ${ok ? 'go' : ''}" ${ok ? at(8, 582, 344, `height:${u1(47)};font-size:${u1(17)}`) : at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="${S.demo ? 'demoOut' : 'hangar'}">${ok ? 'Back to the Hangar' : 'Hangar'}</button>${ok ? '' : `<button class="b3 go" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act="jobAgain" data-k="duel" data-a="${J.a}">Try again</button>`}</div>`) }
function jobEnd(how) { const J = F.job,""")
r("du = k === 'duel'; F = null; state = 'ui'; view = '';","du = k === 'duel'; F = null; state = 'ui'; view = ''; if (du) { dogEnd(J, ok, c, u1, at); return }")
r("title = du ? (ok ? 'You beat him' : 'He got you') : res ?","title = res ?")
r("text = du ? (ok ? `The ace of ${esc(STAGES[J.a].n)} is down. His wings go in your cabinet.` : 'Dodge him until your loop is ready, then go over the top.') : res ?","text = res ?")
r(" : du ? `<img ${at(50, 150, 260, `height:${u1(190)};object-fit:contain${ok ? ';filter:grayscale(.75) brightness(.72)' : ''}`)} src=\"${UI['d_ace' + J.a].src}\" alt=\"\">${ok ? `<img ${at(90, 356, 180)} src=\"${UI['d_wings' + J.a].src}\" alt=\"His wings\">` : ''}` : J.trucks"," : J.trucks")
r("${JOB_N[k]}${du ? ', ' + PLACE(J.a) : ''}</div>","${JOB_N[k]}</div>")
# look at the Golden Gunner without earning it: test copy only, nothing saved
r("  if (JOBQ === 'duel') showUI(","  if (JOBQ === 'gold') { S.acc = Object.fromEntries(STAGES.map((_, i) => [i, true])); S.aces = { 0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1 }; S.stage = 7; S.cleared = Object.fromEntries(STAGES.slice(0, 7).map((_, i) => [i, true])); (function w() { if (ART_READY) goldPage('goldDemo'); else setTimeout(w, 150) })() }\n  else if (JOBQ === 'duel') showUI(")
r("  else if (a === 'patrol') depart(pickM, true);","  else if (a === 'patrol') depart(pickM, true);\n  else if (a === 'goldDemo') { hangar(); opsGo = 'map'; enterOps(); officeT = 1; zoomK = ''; zoomT = 0; zoomDir = 0; hv = -1; hvV = 0; officeUI() }")
open('master.html','w').write(s)
