# Dec 29, 8:56 am: the cork board holds real things, one for each thing you can do; the Warden's Star in the clans' own colors and signs; the Squad Leader's own strike and home bounties
import base64,re
P='master.html'; s=open(P).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
def cut(a,b,new=''):
    global s
    assert s.count(a)==1,(s.count(a),a); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
im=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
for i in range(8): s,n=re.subn(r"UIK\.warden%d = 'data:image/webp;base64,[^']*'"%i,"UIK.warden%d = '%s'"%(i,im(f'art/warden/warden{i}.webp')),s); assert n==1
R("UIK.coin = '",''.join("UIK.%s = '%s';\n"%(k,im(f'art/warden/{k}.webp')) for k in('b_map','b_want','b_tin','b_star'))+"UIK.coin = '")
# ---- THE BOARD
cut("function drawBoard() {","const JOB_NOTE = {","""const bountiesOn = () => jobsOn().filter(k => k !== 'crew' && k !== 'rescue');
// one real thing for each thing there is to do, hung from a pin; it goes up once there's something behind it (GEAUX, Dec 29: "not just more rectangular cards that are covering up the art of the board")
const BOARD = { missions: ['b_map', 412, 203, 212, 'Missions', -.02], bounties: ['b_want', 655, 200, 222, 'Bounties', 0], crew: ['b_tin', 492, 476, 142, 'Ground Crew', .02], patrol: ['b_star', 702, 478, 146, 'Patrol', -.03], rescue: ['j_ring', 880, 408, 104, 'Rescue', .1] };
const boardOn = () => { const j = jobsOn(); return ['missions', ...(bountiesOn().length ? ['bounties'] : []), ...(j.includes('crew') ? ['crew'] : []), ...(placesWon().length ? ['patrol'] : []), ...(j.includes('rescue') ? ['rescue'] : [])] };
const boardAt = (x, y) => boardOn().find(k => { const [im, cxx, t, h] = BOARD[k], i = UI[im], w = h * i.naturalWidth / i.naturalHeight; return x > cxx - w / 2 - 14 && x < cxx + w / 2 + 14 && y > t - 10 && y < t + h + 46 });
// drawn in the close-up's own pixels, and at its size in the room too
function drawBoard(far) { for (const k of boardOn()) { const [im, x, t, h, n, r] = BOARD[k], i = UI[im]; if (!sprOk(i)) continue; const w = h * i.naturalWidth / i.naturalHeight; cx.save(); cx.translate(x, t + 10); cx.rotate(r); cx.shadowColor = 'rgba(43,26,16,.5)'; cx.shadowBlur = (far ? 2 : 5) * dpr; cx.shadowOffsetX = cx.shadowOffsetY = (far ? 1.4 : 5) * dpr; cx.drawImage(i, -w / 2, -10, w, h); cx.restore();
    if (far) continue; cx.save(); cx.font = '29px Panel,sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillStyle = '#2b1a10'; cx.fillText(n.toUpperCase(), x, t + h + 24); cx.restore() } }
""")
cut("const JOB_NOTE = {","JOB_C = {","const ")
s,n=re.subn(r"(JOB_C = \{[^}]*\}), TILT = \{[^}]*\};",r"\1;",s); assert n==1
R("  if (i === 1 && sprOk(UI.d_cabRoom)) {","  if (i === 0 && overOnly !== 'close') { const [, x, y, w] = ZR.cork; cx.save(); cx.translate(x, y); cx.scale(w / 1200, w / 1200); drawBoard(true); cx.restore() }\n  if (i === 1 && sprOk(UI.d_cabRoom)) {")
cut("h = jobsOn().find(k => { const n = JOB_NOTE[k];","\n","h = boardAt(bx, by); if (h) { sp('tele', .7, .3); boardGo(h); return } }")
cut("      : zoomK === 'cork' && pickJob ? page(","      : page('Ops Room',","""      : zoomK === 'cork' ? page('The board', stranded().length ? 'A pilot is down at sea. Tap the life ring.' : boardOn().length > 1 ? 'Tap one to open it.' : 'Tap the map to choose a mission. Win a place and more goes up here.')
""")
cut("      : page('Ops Room',","go), keep) }","      : page('Ops Room', 'Tap the board to choose what to do. Tap the hat rack to see your hats. Tap the desk to make a picture for your profile.', 0, ")
R("pickJob = opsGo === 'job' ? jobsOn()[0] || '' : '';","const to = opsGo;")
R("else if (opsGo === 'job') { zoomTo('cork', ID_R, ZR.cork.slice(1)); zoomT = 0; setTimeout(() => zoomK === 'cork' && sp('tele', .7, .3), 420) }","else if (opsGo) { zoomTo('cork', ID_R, ZR.cork.slice(1)); zoomT = 0; if (to !== 'board') setTimeout(() => view === 'office' && zoomK === 'cork' && boardGo(to), 950) }")
s,n=re.subn(r"if \(k === 'cork'\) \{ pickJob = jobsOn\(\)\[0\] \|\| ''; if \(pickJob\) setTimeout\(\(\) => zoomK === 'cork' && sp\('tele', \.7, \.3\), \d+\) \}","",s); print('old cork zoom removed',n)
s=s.replace("zoomDir = -1; pickJob = ''; officeUI(true)","zoomDir = -1; officeUI(true)")
R("  else if (a === 'jobGo') pickJob === 'crew' ? (hideUI(), crewPage(crewNext())) : goJob(pickJob);\n","  else if (a === 'bountyGo') goJob(b.dataset.k);\n")
R("  else if (a === 'toJob') opsWalk('job');","  else if (a === 'toJob') opsWalk('bounties');\n  else if (a === 'toSea') opsWalk('rescue');")
R("pickJob = ''; hangar(); opsWalk('job') }","if (S.leader) { opsGo = ''; view = 'office'; hangar(); opsGo = 'board'; enterOps(); officeT = 1; zoomT = 1; hv = -1; hvV = 0 } }")
R("a === 'toMap') { pickJob = '';","a === 'toMap') {")
R("opsGo = a === 'next' ? 'map' : 'job';","opsGo = a === 'next' ? 'map' : 'rescue';")
R("on = J || (pickJob === 'duel' && zoomK === 'cork');","on = J || dogNext;")
R("let pickJob = ''; const bountyAt","let dogNext = false; const bountyAt")
R("const p = pickJob && zoomK === 'cork' ? flier(JOB_KIND[pickJob]) : S.demo","const p = S.demo")
s,n=re.subn(r", bountyTag = k => paidFor\(k, bountyAt\(k\)\) \? '' : `[^`]*`(?:[^`]*`)*?;",";",s) if False else (s,0)
i=s.index(", bountyTag = k =>"); j=s.index("\n",i); print(s[i:j][-160:]); s=s[:i]+";"+s[j:]
s=s.replace("""data-act="${p.mia.k === 'rescue' ? 'toJob' : ''}\"""","""data-act="${p.mia.k === 'rescue' ? 'toSea' : ''}\""""); R("""'<button class="hc a" data-act="toJob"><span class="h1">Rescue pilot</span>""","""'<button class="hc a" data-act="toSea"><span class="h1">Rescue pilot</span>""")
R("${!p.mia && jobsOn().length ?","${!p.mia && bountiesOn().length ?"); R("${jobsOn().length > 1 ? 'Bounties' : 'Bounty'}","${bountiesOn().length > 1 ? 'Bounties' : 'Bounty'}")
R("else if (view === 'hangar' && sel >= 0) {","else if (view === 'hangar' && sel >= 0) {")
print('job walks left:',[s[m.start()-60:m.end()+20] for m in re.finditer(r"opsWalk\('jo",s)])
s=s.replace("opsWalk('job')","opsWalk('rescue')")
# ---- the pages behind the board
R("/* ================= LOADING UP:","""function boardGo(k) { if (k === 'missions') { zoomK = ''; zoomT = 0; zoomDir = 0; ow += 1; RC = {}; mapAfter = true; officeUI() } else if (k === 'crew') { hideUI(); crewPage(crewNext()) } else if (k === 'patrol') wardenPage(); else if (k === 'rescue') rescuePage(); else bountyPage() }
function bountyPage() { const [u1, at] = sheetAt(), L = bountiesOn(), h = Math.min(120, 470 / Math.max(1, L.length)); view = ''; state = 'ui'; dogNext = L.includes('duel');
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${at(28, 26, 200, `font-size:${u1(24)};font-family:Typed,monospace`)}>Bounties</div><div class="t" style="right:${u1(28)};top:${u1(27)};font-size:${u1(17)}">${ptTag(S.points, u1, 17)}</div><div class="t" ${at(28, 58, 304, `font-size:${u1(13.5)}`)}>Each one pays once.</div>
    ${L.map((k, i) => { const a = bountyAt(k), y = 86 + i * (h + 4), paid = paidFor(k, a), home = homeK(k), img = k === 'convoy' ? UI.j_truck : UI[{ duel: 'd_ace', raid: 'd_bomber', theft: 'd_heli' }[k] + a], m = (h - 78) / 2; return `<div style="position:absolute;left:${u1(28)};top:${u1(y)};width:${u1(304)};height:${u1(h - 4)};background:#f7ebcb;border:${u1(2)} solid #2b1a10;border-radius:${u1(6)};box-sizing:border-box"></div><img ${at(36, y + (h - 4 - 78) / 2, 90, `height:${u1(78)};object-fit:contain`)} src="${img.src}" alt=""><div class="t" ${at(136, y + m, 120, `font-size:${u1(16.5)}`)}>${JOB_C[k]}</div><div class="t" ${at(136, y + m + 22, 190, `font-size:${u1(12.5)};color:#6b4a2c`)}>${k === 'convoy' ? 'On the long bridge' : esc(STAGES[a].n)}</div><div class="t" ${at(136, y + m + 42, 130, `font-size:${u1(15)}`)}>${paid ? '<span style="color:#5c7a34">Collected</span>' : ptTag(BOUNTY(k, a), u1, 15)}</div>${home && !paid ? `<div class="t" ${at(136, y + m + 63, 190, `font-size:${u1(11.5)};color:#a32a1e`)}>Squad Leader bonus</div>` : ''}<button class="b3 ${paid ? '' : 'go'}" aria-label="Fly ${JOB_C[k]}" ${at(258, y + m + 32, 66, `height:${u1(42)};font-size:${u1(15)};padding:0`)} data-act="bountyGo" data-k="${k}">Fly</button>` }).join('')}
    <button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="craftBack">Back</button></div>`) }
function rescuePage() { const [u1, at] = sheetAt(), M = stranded().slice(0, 3), z = M.length > 1 ? 92 : 150; if (!M.length) return; view = ''; state = 'ui';
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${at(28, 26, 304, `font-size:${u1(24)};font-family:Typed,monospace`)}>Pilot Rescue</div><div class="t" ${at(28, 58, 304, `font-size:${u1(14)}`)}>${M.length > 1 ? 'Your pilots are down at sea.' : 'Your pilot is down at sea.'}</div>
    ${M.map((p, i) => { const x = 180 - (M.length * (z + 12) - 12) / 2 + i * (z + 12); return `<img ${at(x, 104, z, `height:${u1(z)};border:${u1(2)} solid #2b1a10;border-radius:${u1(9)};box-sizing:border-box`)} src="${PFP_URL(p.token)}" alt=""><div class="t" ${at(x - 5, 112 + z, z + 10, `font-size:${u1(M.length > 1 ? 11 : 15)};text-align:center;overflow:hidden;text-overflow:ellipsis`)}>${esc(p.name)}</div>` }).join('')}
    <img ${at(110, 300, 140, `height:${u1(140)};object-fit:contain`)} src="${UI.j_ring.src}" alt="A life ring"><div class="t" ${at(28, 466, 304, 'white-space:normal')}>${howHTML('rescue', 15)}</div>
    <button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="craftBack">Back</button><button class="b3 go" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(17)}`)} data-act="bountyGo" data-k="rescue">Take off</button></div>`) }
/* ================= LOADING UP:""")
# ---- patrols start from the Wardens page too
cut("function wardenPage() {","/* ================= LOADING UP:" if False else "function boardGo(k)","""function wardenPage() { const [u1, at] = sheetAt(); view = ''; state = 'ui'; let top = null; STAGES.forEach((_, i) => { const w = wardAt(i); if (w && (!top || w.since < top[1].since)) top = [i, w] }); const won = i => S.loop > 0 || S.stage > i || !!S.cleared[i];
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${at(28, 26, 304, `font-size:${u1(24)};font-family:Typed,monospace`)}>Patrol</div><div class="t" ${at(28, 58, 304, `font-size:${u1(13)};white-space:normal`)}>The best patrol over a place makes you its Warden. Beat it and the title is yours.</div>
    ${STAGES.map((st, i) => { const w = wardAt(i), y = 100 + i * 53, ok = won(i) && !(i === 7 && S.deployed.length < 3); return `<img ${at(26, y, 44, `height:${u1(48)};object-fit:contain${won(i) ? '' : ';filter:grayscale(1) brightness(1.1);opacity:.45'}`)} src="${UI['warden' + i].src}" alt=""><div class="t" ${at(80, y + 6, 0, `font-size:${u1(14.5)}`)}>${esc(st.n)}</div><div class="t" ${at(80, y + 26, 0, `font-size:${u1(12.5)};color:${w ? '#a32a1e' : '#6b4a2c'}`)}>${w ? `${esc(w.name)}, ${heldFor(w)}` : won(i) ? 'No Warden yet' : 'Win it first'}</div>${w ? `<div class="t" style="right:${u1(ok ? 106 : 28)};top:${u1(y + 25)};font-size:${u1(13)}">${num(w.score)}</div>` : ''}${ok ? `<button class="b3 ${w && w.you ? '' : 'go'}" aria-label="Patrol ${esc(st.n)}" style="right:${u1(28)};top:${u1(y + 6)};width:${u1(70)};height:${u1(38)};font-size:${u1(13)};padding:0" data-act="patrolAt" data-i="${i}">Fly</button>` : ''}` }).join('')}
    <div class="t" ${at(28, 532, 304, `font-size:${u1(13)};text-align:center`)}>${top ? `Held the longest: ${esc(top[1].name)}, ${esc(STAGES[top[0]].n)}` : 'Every title is open.'}</div>
    <button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="craftBack">Back</button></div>`) }
""")
R("  else if (a === 'patrol') canPick","  else if (a === 'patrolAt') { pickM = +b.dataset.i; canPick(true).length ? pickCraft(pickM, true) : depart(pickM, true) }\n  else if (a === 'patrol') canPick")
# ---- THE SQUAD LEADER'S OWN STRIKE, and home bounties that pay half again more
R("BOUNTY = (k, a) => k === 'convoy' ? 15000 : BYPLACE[k] ? 15000 + 3000 * (a || 0) : 0,","homeK = k => !!(BYPLACE[k] && !VISIT && S && S.leader && (pilot(S.leader) || {}).type === JOB_KIND[k]), BOUNTY = (k, a) => k === 'convoy' ? 15000 : BYPLACE[k] ? (15000 + 3000 * (a || 0)) * (homeK(k) ? 1.5 : 1) : 0,")
R("const LEAD2 = {","""// their own ground crew strike (GEAUX, Dec 29: "I like ideas 1 and 2"): Cock = everyone's guns fire faster for 6 s after it, Bear = it hits twice, Raccoon = it repairs the pilot flying
const STRIKE = { cock: 'Ground crew strikes make your guns fire faster.', bear: 'Ground crew strikes hit twice.', rac: 'Ground crew strikes repair you.' }, HOMEB = { cock: 'Dogfight', bear: 'Base Strike', rac: 'Night Raid' };
const strikeOf = () => F && !F.school && !VISIT && S && S.leader ? (pilot(S.leader) || {}).type : '', rush = () => F.rush > 0 ? .6 : 1;
const LEAD2 = {""")
R("    q.fired = true; const L = q.lk.filter(l => !l.hit);","    q.fired = true; if (!q.second) { const k = strikeOf(); if (k === 'cock') F.rush = 6; if (k === 'rac') { const c = cur(); if (c.hp < c.max) { c.hp = Math.min(c.max, c.hp + 3); F.kitT = 1.1; sp('ratchet', .6) } } } const L = q.lk.filter(l => !l.hit);")
R("hurt(e, e.maxhp * .02, null) }","hurt(e, e.maxhp * (q.second ? .01 : .02), null) }")
R("if ((q.fired || q.t > 1.8) && !q.rk.length && !q.lk.length || q.t > 5) F.raid = null;","if ((q.fired || q.t > 1.8) && !q.rk.length && !q.lk.length || q.t > 5) { F.raid = null; if (!q.second && q.fired && strikeOf() === 'bear' && enemies.some(onScreen)) { F.raid = { t: 0, lk: [], rk: [], seen: new Map(), n: 0, fired: false, gun: 0, second: 1 }; F.inv = Math.max(F.inv, 1.6) } }")
R("F.fireT -= dt; if (F.fireT <= 0 && !jobQuiet()) { F.fireT = rateOf(p);","F.rush = Math.max(0, (F.rush || 0) - dt); F.fireT -= dt; if (F.fireT <= 0 && !jobQuiet()) { F.fireT = rateOf(p) * rush();")
R("q.fireT = rateOf(q.p) * 1.3;","q.fireT = rateOf(q.p) * 1.3 * rush();")
R("""<p class="sbon">Squad bonus: ${LEADS[p.type][0]}. Free flight kit.</p>`)""","`)")
R("""Make this pilot your Squad Leader? This can't be undone.`, null, `<div class="mrow">""","""Make this pilot your Squad Leader? This can't be undone.`, null, `<p class="sbon l">Everyone gets ${LEADS[p.type][0]}.</p><p class="sbon l">${STRIKE[p.type]}</p><p class="sbon l">${HOMEB[p.type]} bounties pay 50% more.</p><p class="sbon l">A free flight kit.</p><div class="mrow" style="margin-top:calc(8*var(--u))">""")
R("B.step === 'confirm' ? 436 : 396;","B.step === 'confirm' ? 350 : 396;")
R(".btn small{",".sbon.l{text-align:left;line-height:1.42}.btn small{")
R("G = [`Everyone gets ${LEADS[l.type][0]}.`,","G = [`Everyone gets ${LEADS[l.type][0]}. ${STRIKE[l.type]}`,")
open(P,'w').write(s)
