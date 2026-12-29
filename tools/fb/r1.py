# Dec 29 (GEAUX, 7:48 to 8:08 am): XP and levels are gone. POINTS (one squadron total) come from missions you finish and first-time bounties, and buy upgrades and kit for good.
# SUPPLIES come from Ground Crew and buy defenses, or up to two things loaded for one mission. PATROL pays nothing but the title: WARDEN of a place. Jobs are called BOUNTIES.
import base64
P='master.html'; s=open(P).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
im=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
# ---- pictures
a="UIK.d_medal0 = 'data:image/webp;base64,"; assert s.count(a)==1
s=s.replace(a,"UIK.coin = '%s';\n"%im('art/warden/coin.webp')+''.join("UIK.warden%d = '%s';\n"%(i,im(f'art/warden/warden{i}.webp')) for i in range(8))+a)
# ---- money
R("const need = l => 700 + 150 * l;","""// POINTS (GEAUX, Dec 29): one total for the whole squadron. Only a mission you finish pays; flying it again pays what you beat your own best by; each bounty pays once. Nothing else pays, so there is nothing to farm
const UPCOST = [0, 30000, 45000, 60000], KIT_PR = [30000, 45000], BOUNTY = (k, a) => k === 'convoy' ? 15000 : BYPLACE[k] ? 15000 + 3000 * (a || 0) : 0, num = n => Math.round(n).toLocaleString();
const paidFor = (k, a) => k === 'convoy' ? !!(S.jobs || {}).convoy : BYPLACE[k] ? !!(S[BYPLACE[k]] || {})[a] : true;
const upN = p => { const u = upOf(p); return u.armor + u.engine + u.guns + (p.kit || 0) }, canUp = p => UPK.some(k => { const n = upOf(p)[k] + 1; return n <= topUp(k) && S.points >= UPCOST[n] }), canKit = p => (p.kit || 0) < 2 && S.points >= KIT_PR[p.kit || 0];
const ptTag = (n, u1, z = 15, pre = '') => `<span class="ptt" style="gap:${u1(z * .32)}"><img src="${UIK.coin}" alt="Points" style="width:${u1(z * 1.45)};height:${u1(z * 1.5)}">${pre}${num(n)}</span>`;
const need0 = l => 700 + 150 * l;""")
R("const UPK = ['armor', 'engine', 'guns'], UPCOST = [0, 2, 3, 4], ROMAN","const UPK = ['armor', 'engine', 'guns'], ROMAN")
R("bought with upgrade points (1 per level)","bought with points")
R("const KIT_COST = 2, GEAR_LVL = 5, GEAR = {","const GEAR = {")
R("const v = (p.lvl || 1) >= GEAR_LVL ? 1 : 0; const k = p.kit ? 1 : 0;","const v = p.kit > 1 ? 1 : 0, k = p.kit ? 1 : 0;")
R("delete p.paint2 }\n  return s;","delete p.paint2 }\n  if (!s.eco) { s.eco = 2; s.points = s.pilots.reduce((n, p) => n + (p.pts || 0) * 15000 + (p.xp || 0) / need0(p.lvl || 1) * 15000, 0) | 0; for (const p of s.pilots) { if (p.kit && p.lvl >= 5) p.kit = 2; delete p.lvl; delete p.xp; delete p.pts } }\n  return s;")
R("name: TYPES[f.type].label + ' #' + f.token, lvl: 1, xp: 0, pts: 0, up:","name: TYPES[f.type].label + ' #' + f.token, up:")
R("Object.assign({ id, token: null, type, name, lvl: 1, xp: 0, pts: 0, up:","Object.assign({ id, token: null, type, name, up:")
R("v: 1, t: Date.now(), test: !real,","v: 1, eco: 2, t: Date.now(), test: !real,")
R("sort((a, b) => b.lvl - a.lvl)[0]","sort((a, b) => upN(b) - upN(a))[0]")
R("  const snap = school ? null : S.pilots.map(p => [p.id, p.lvl, p.xp, p.pts]);\n","")
R("fireT: 0, xp: 0, lv0: p.lvl, pr0: p.locked ? 0 : upProg(p) }))","fireT: 0, kills: 0 }))")
R("loop: school ? 0 : S.loop, leaderXp: 0, snap, school: !!school };","loop: school ? 0 : S.loop, school: !!school };\n  if (LOADED && !school && !job && !patrol) { if (LOADED.B) F.bombs++; F.kitR = LOADED.H ? 1 : 0; F.call = LOADED.F ? 1 : 0 } LOADED = null;")
i=s.index("/* ================= XP ================= */"); j=s.index("// Words during a fight (GEAUX, Dec 25)"); s=s[:i]+s[j:]
i=s.index("// how full the bar to his next upgrade is"); j=s.index("/* ================= damage ================= */"); s=s[:i]+s[j:]
R("F.score += e.pts; award(e.xp);","F.score += e.pts;")
R("if (!F.school) cur().p.downed = (cur().p.downed || 0) + 1;","if (!F.school) { cur().p.downed = (cur().p.downed || 0) + 1; cur().kills++ }")
R("const gainXp = (c, xp) => give(c.p, xp, c);\n","")
import re
s,n=re.subn(r" gainXp\([^;]*?\);","",s); print('gainXp calls removed',n)
# ---- loaded for this mission
R("  if (F.job && c.hp > 0) jobHit();\n","  if (F.job && c.hp > 0) jobHit();\n  if (F.kitR && c.hp > 0 && c.hp <= Math.max(3, c.max * .25)) { F.kitR = 0; c.hp = Math.min(c.max, c.hp + 6 + 2 * gearOf(c.p).fix); if (!sp('ratchet', .7)) sfx.get(); haptic([30, 30, 60]); fx.push({ kitUp: 1, x: F.x, y: F.y, t: 0, life: 1 }) }   // the repair kit he took along: once, when he's nearly down\n")
R("  { const l = portPos(F.cur); if (Math.hypot(p.x - l.x, p.y - l.y) < l.r + 8)","  if (F.call && !F.warm && p.x < 54 && Math.abs(p.y - callY()) < 22) { squadCall(); return }\n  { const l = portPos(F.cur); if (Math.hypot(p.x - l.x, p.y - l.y) < l.r + 8)")
R("  if (code === 'KeyQ' || code === 'KeyC'","  if (code === 'KeyF' || code === 'KeyV') squadCall();\n  if (code === 'KeyQ' || code === 'KeyC'")
R("function bombCount(x, y) {","""// what he loaded before takeoff, under the shells: the repair kit works by itself, the squadron call is tapped
const callY = () => F.kitR ? 122 : 86, squadCall = () => { if (!F || !F.call || state !== 'play' || F.warm) return; if (aliveCount() < 2) return; F.call = 0; F.form = 10; sfx.form(); haptic([30, 30, 60]) };
function loadHud() { const q = (k, y, z) => { const im = SPR.fx[k]; if (!sprOk(im)) return; const n = im.naturalHeight; cx.drawImage(im, (Math.floor(T * 9) % 24) * n, 0, n, n, 10, y - z / 2, z, z) }; if (F.kitR) q('puH', 86, 34); if (F.call) q('puF', callY(), 36) }
function bombCount(x, y) {""")
R("pilotBust(c, true); if (!F.job) bombCount(14, 50);","pilotBust(c, true); if (!F.job) { bombCount(14, 50); loadHud() }")
# ---- the workshop
R("pts = n => `${n} point${n === 1 ? '' : 's'}`;","pts = n => ptTag(n, u1, 12);")
R("""<div style="left:${u1(27)};top:${u1(39)}"><span class="pts ${p.pts ? '' : 'no'}"><b>${p.pts}</b>point${p.pts === 1 ? '' : 's'} to spend</span></div>""","""<div style="right:${u1(27)};top:${u1(15)};font-size:${u1(17)}">${ptTag(S.points, u1, 17)}</div>""")
R("can = nx <= topUp(k) && p.pts >= UPCOST[nx];","can = nx <= topUp(k) && S.points >= UPCOST[nx];")
R("p.pts >= cost ? '' : 'disabled'}","S.points >= cost ? '' : 'disabled'}")
R("p.pts >= cost ? `Install ${I.fit[wsTier]}` : `Needs ${pts(cost)}`","S.points >= cost ? `Install ${I.fit[wsTier]}` : 'Not enough points'")
R("wsTier > own ? `Costs ${pts(cost)}. ${esc(p.name)} has ${p.pts}.` : '';","wsTier > own ? `Costs ${pts(cost)}` : '';")
R("""<div class="t4 rt" style="top:${u1(21)}"><span class="tick">${pts(p.pts)}</span> to spend</div>""","""<div class="t4 rt" style="top:${u1(15)};font-size:${u1(17)}">${ptTag(S.points, u1, 17)}</div>""")
R("wsTier <= topUp(wsK) && q.pts >= c) { q.pts -= c;","wsTier <= topUp(wsK) && S.points >= c) { S.points -= c;")
R("if (!q.kit && q.pts >= KIT_COST) { q.pts -= KIT_COST; q.kit = 1;","if (canKit(q)) { S.points -= KIT_PR[q.kit || 0]; q.kit = (q.kit || 0) + 1;")
R("{ squad().forEach(q => q.pts += 5); save(); hangar(true) }","{ S.points += 100000; save(); hangar(true) }")
R("Test: +5 upgrade points each","Test: +100,000 points")
# ---- the Hangar
R(", pc = p.pts ? `<span class=\"pc\" aria-label=\"${p.pts} upgrade points\">${p.pts}</span>` : '';",";")
R("`Level ${p.lvl}`}</span></button>\n    <button class=\"hc a\"","`${t.kind} pilot`}</span></button>\n    <button class=\"hc a\"")
R('<span class="h2">Upgrades</span>${pc}</button>','<span class="h2${canUp(p) ? \' red\' : \'\'}">${canUp(p) ? \'Upgrade ready\' : \'Upgrades\'}</span></button>')
R("${jobsOn().length > 1 ? 'Jobs' : 'Job'}","${jobsOn().length > 1 ? 'Bounties' : 'Bounty'}")
i=s.index("function xpRow(at, u1, c, y, note)"); j=s.index("function fileUI(keep) {")
s=s[:i]+'''// one pilot on the Mission Clear page: how many this pilot shot down
function pilRow(at, u1, c, y, note) { const p = c.p; return `<img ${at(28, y, 46, `height:${u1(46)};border:${u1(2)} solid #2b1a10;border-radius:${u1(8)};box-sizing:border-box`)} src="${PFP_URL(p.token)}" alt=""><div class="t" ${at(84, y + 4, 0, `font-size:${u1(14.5)}`)}>${esc(p.name)}</div><div class="t" ${at(84, y + 24, 0, `font-size:${u1(12.5)};color:#6b4a2c`)}>${note || `Shot down ${c.kills}`}</div>` }
// what a bounty paid: the coin and the number the first time, plain words after that
const payRow = (at, u1, y, n, no) => n ? `<div class="t" ${at(20, y, 320, `font-size:${u1(30)};text-align:center`)}>${ptTag(n, u1, 30, '+')}</div><div class="t" ${at(20, y + 44, 320, `font-size:${u1(13)};text-align:center;color:#6b4a2c`)}>Bounty paid</div>` : `<div class="t" ${at(20, y + 14, 320, `font-size:${u1(14)};text-align:center;color:#6b4a2c`)}>${no}</div>`;
'''+s[j:]
R("nx = need(p.lvl), all = squad()","all = squad()")
R("v5 = p.lvl >= GEAR_LVL ? 1 : 0, can = p.pts >= KIT_COST, pic","kv = p.kit || 0, can = canKit(p), pic")
R("""gb = ['+5% firepower', `+${2 * (1 + v5)} hits`, p.type === 'cock' ? `+${v5 ? 15 : 5}% speed` : p.type === 'bear' ? `+${1 + v5} artillery shell${v5 ? 's' : ''}` : 'Better repairs'];
  if (v5) gb[0] = '+15% firepower';
  const pts = `<span class="pts ${p.pts ? '' : 'no'}"><b>${p.pts}</b>point${p.pts === 1 ? '' : 's'} to spend</span>`;
""","""gb = p.type === 'cock' ? [['+5% firepower', '+15% firepower'], ['+2 hits', '+4 hits'], ['+5% speed', '+15% speed']] : p.type === 'bear' ? [['+5% firepower', '+15% firepower'], ['+2 hits', '+4 hits'], ['+1 artillery shell', '+2 artillery shells']] : [['+5% firepower', '+15% firepower'], ['+2 hits', '+4 hits'], ['Better repairs', 'Best repairs']];
""")
R("`Level ${q.lvl}${q.id === p.id ? ', flying now' : ''}`","`${upN(q) || 'No'} upgrade${upN(q) === 1 ? '' : 's'}${q.id === p.id ? ', flying now' : ''}`")
i=s.index("    <div class=\"t\" ${at(184, 92, 0, `font-size:${u1(19)}`)}>Level ${p.lvl}</div>"); j=s.index("    ${[['n_ic_fly_' + p.type, p.missions || 0, 'Missions']")
s=s[:i]+'''    <div class="t" ${at(184, 112, 0, `font-size:${u1(13)};color:#6b4a2c`)}>Squadron points</div><div class="t" ${at(182, 134, 0, `font-size:${u1(25)}`)}>${ptTag(S.points, u1, 23)}</div>
'''+s[j:]
R("""<div class="t" ${at(28, 356, 0, `font-size:${u1(16)}`)}>Flight kit</div>""","""<div class="t" ${at(28, 354, 0, `font-size:${u1(16)}`)}>Flight kit</div><div class="t" style="right:${u1(27)};top:${u1(353)};font-size:${u1(14.5)}">${kv > 1 ? 'Fully upgraded' : ptTag(KIT_PR[kv], u1, 14.5)}</div>""")
R("""<span class="k2">${gb[i]}</span></div>`""","""<span class="k2">${gb[i][kv > 1 ? 1 : 0]}</span>${kv === 1 ? `<span class="k3">Next: ${gb[i][1].replace(/ (firepower|hits|speed|artillery shells)$/, '')}</span>` : ''}</div>`""")
R("""<button class="b3 ${can && !p.kit ? 'go' : ''}" ${at(26, 490, 308, `height:${u1(47)};font-size:${u1(16)}`)} data-act="kit" data-id="${p.id}" ${can && !p.kit ? '' : 'disabled'}>""","""<button class="b3 ${can ? 'go' : ''}" ${at(26, 498, 308, `height:${u1(47)};font-size:${u1(16)}`)} data-act="kit" data-id="${p.id}" ${can ? '' : 'disabled'}>""")
R("${at(26 + i * 104, 380, 100, `height:${u1(98)}`)}","${at(26 + i * 104, 380, 100, `height:${u1(kv === 1 ? 110 : 98)}`)}")
R(".kit .k2{color:#6b4a2c}",".kit .k2{color:#6b4a2c}.kit .k3{color:#a32a1e}.ptt{display:inline-flex;align-items:center;white-space:nowrap}.ptt img{position:static!important;object-fit:contain;flex:none}")
R("level ${q.lvl}. ${q.missions || 0} missions","${q.missions || 0} missions")
open(P,'w').write(s)
