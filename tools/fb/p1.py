# Dec 28, 4:08 pm: grease pencil on the map in place of the ring and pin, the 3D hats out, the Squad Leader's ranks (none above a commander)
import base64
P='/home/claude/cockpit-commander/master.html'; s=open(P).read(); A='/home/claude/cockpit-commander/art/'
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
d=lambda f:'data:image/webp;base64,'+base64.b64encode(open(A+f,'rb').read()).decode()
import re
for n in('forest','viking','steam','light','dark'): s,k=re.subn(r"UIK\.hat_%s = '[^']+';\n"%n,'',s); assert k==1
i=s.index("UIK.d_cam = '"); s=s[:i]+''.join(f"UIK.{k} = '{d(f)}';\n" for k,f in [(f'gp_{n}',f'map/gp_{n}.webp') for n in('ring','arrow','check')]+[(f'rank{q}',f'ranks/r{q}.webp') for q in range(5)])+s[i:]
# hats: only finished art hangs on a peg
r("const TROPHY = ['capM', 'hat_forest', 'hat_viking', 'hat_steam', 'hat_light', 'hat_dark'];","const TROPHY = ['capM'];")
r("(tools/hats: the other five, made the way the first one hangs)","(the other five come from GEAUX's prompt, Dec 28; until then their pegs stay empty)")
r("    else gnomeHat(hx, hy, st.c[0], 1.5) });","  });")
# the map: marked by hand in red grease pencil
a=s.index("    if (on) { const q = (Math.sin(T * 4.5) + 1) / 2, r = 74"); b=s.index("\n",a)
s=s[:a]+"""    if (on) { if (gpAt !== i) { gpAt = i; gpT = T } const u = clamp((T - gpT) / .38, 0, 1), im = UI.gp_ring; if (sprOk(im)) { cx.save(); if (u < 1) { cx.beginPath(); cx.moveTo(x, y); cx.arc(x, y, 150, -2.2, -2.2 + u * 6.283); cx.closePath(); cx.clip() } cx.drawImage(im, x - 100, y - 72, 200, 157); cx.restore() } }"""+s[b:]
r("function drawMapMarks() {","let gpAt = -1, gpT = 0;   // which place is circled, and when the pencil went round it\nfunction drawMapMarks() {")
a=s.index("    else if (done) { cx.lineCap = 'round'; cx.lineJoin = 'round'; for (const [c, l] of [['#2b1a10', 24]"); b=s.index("// the squadron's record, pinned on the cork",a)
s=s[:a]+"""    else if (done && sprOk(UI.gp_check)) cx.drawImage(UI.gp_check, x + 22, y - 92, 84, 78);
    if (next && !on && sprOk(UI.gp_arrow)) cx.drawImage(UI.gp_arrow, x - 98, y - 104, 82, 82) }) }
"""+s[b:]
# ranks
r("const gearOf = p => { const g = kitOf(p), l = leadOf(p); if (l) g[l[1]] += l[2]; return g };","""// his rank (GEAUX, Dec 28: none as high as a commander, who gives the orders). Only the Squad Leader has one, and each gives the squadron something
const RANKS = [['Flight Officer', 'Where every Squad Leader starts.'], ['Second Lieutenant', 'Win 2 places.'], ['First Lieutenant', 'Win 4 places.'], ['Captain', 'Win 6 places.'], ['Major', 'Win Prodesta.']];
const rankN = () => !S || S.demo ? 0 : S.loop > 0 || S.cleared[6] ? 4 : Math.min(3, placesWon().length >> 1);
const LEAD2 = { cock: '+10% speed', bear: '+2 hits', rac: 'the best repairs' }, leadTx = t => rankN() >= 3 ? LEAD2[t] : LEADS[t][0];
const gearOf = p => { const g = kitOf(p), l = leadOf(p); if (l) g[l[1]] += l[2] * (rankN() >= 3 ? 2 : 1); return g };""")
r("bombs: 3 + Math.max(0,","bombs: 3 + (!school && !job && rankN() >= 1 ? 1 : 0) + Math.max(0,")
r("  F = { si, st, t: 0, score: 0, downed: 0, spawned: 0, hats: 0, crew, cur: school","  const rk = school || job ? 0 : rankN();\n  F = { si, st, t: 0, score: 0, downed: 0, spawned: 0, hats: 0, crew, cur: school")
r("shield: 0, inv: 2, form: 0, fireT: 0, bombT: 0, swapT: 0, x: W / 2, y: H - 130","shield: rk >= 2 ? 10 : 0, shT: 0, inv: 2, form: rk >= 4 && crew.filter(c => !c.locked).length > 1 ? 10 : 0, fireT: 0, bombT: 0, swapT: 0, x: W / 2, y: H - 130")
r("    S.cleared[si] = true; if (medal)","    const rk0 = rankN(); S.cleared[si] = true; if (rankN() > rk0) prizes.push('rank'); if (medal)")
r("function prizePage(k, next) { const u1","""// the ranks, one under another; after a promotion the same page says so
function rankPage(next) { const u1 = n => `calc(${n}*var(--u))`, n = rankN(), l = pilot(S.leader), up = next !== 'fileOpen', at = (x, y, w, z, m) => `style="left:${u1(x)};top:${u1(y)};width:${u1(w)};font-size:${u1(z)};${m || ''}"`, G = [`Everyone gets ${LEADS[l.type][0]}.`, 'One more artillery shell every mission.', 'Every mission starts with a shield.', `His bonus doubles: ${LEAD2[l.type]}.`, 'Every mission opens with the whole squadron flying together.'];
  if (up) { musSting('win'); haptic([60, 40, 60]) } state = 'ui'; view = '';
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${at(28, 27, 304, 27, 'font-family:Typed,monospace')}>${up ? 'PROMOTED!' : 'RANKS'}</div><div class="t" ${at(28, 63, 304, 14)}>${esc(l.name)}, Squad Leader</div>
    ${RANKS.map(([nm, how], i) => { const y = 92 + i * 92, on = i === n, got = i <= n; return `<div style="position:absolute;left:${u1(22)};top:${u1(y)};width:${u1(316)};height:${u1(84)};background:${on ? '#fbf0cf' : '#f7ebcb'};border:${u1(on ? 3.5 : 2)} solid ${on ? '#d9a02c' : '#2b1a10'};border-radius:${u1(6)};box-sizing:border-box;opacity:${got ? 1 : .55}"></div><img style="left:${u1(28)};top:${u1(y + 9)};width:${u1(66)};height:${u1(66)};object-fit:contain${got ? '' : ';filter:grayscale(1);opacity:.45'}" src="${UI['rank' + i].src}" alt=""><div class="t" ${at(98, y + 9, 232, 15.5, 'font-family:Typed,monospace')}>${nm}</div><div class="t" ${at(98, y + 31, 232, 11.5, `color:${got ? '#5c7a34' : '#a32a1e'}`)}>${on ? 'His rank now' : got ? 'Earned' : how}</div><div class="t" ${at(98, y + 47, 232, 12, 'white-space:normal;line-height:1.25')}>${G[i]}</div>` }).join('')}
    <button class="b3 ${up ? 'go' : ''}" ${at(8, 582, up ? 344 : 112, up ? 17 : 14, `height:${u1(47)}`)} data-act="${next}">${up ? 'Continue' : 'Back'}</button></div>`) }
function prizePage(k, next) { if (k === 'rank') { rankPage(next); return } const u1""")
r("${sl ? `, <span class=\"red\">Squad Leader</span>${leadOf(p) ? `: all get ${leadOf(p)[0]}` : ''}` : ''}</div>","${sl ? `, <span class=\"red\">Squad Leader</span>${leadOf(p) ? `: all get ${leadTx(p.type)}` : ''}` : ''}</div>")
r("""data-act="pickOpen">Change pilot</button>` : ''}</div>`), keep);""","""data-act="pickOpen">Change pilot</button>` : ''}${sl && leadOf(p) ? `<button class="b3" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(14)};display:flex;align-items:center;justify-content:center;gap:${u1(6)}`)} data-act="ranks"><img src="${UI['rank' + rankN()].src}" alt="" style="position:static;width:${u1(32)};height:${u1(32)}">Rank: ${RANKS[rankN()][0]}</button>` : ''}</div>`), keep);""")
r("  else if (a === 'crewIn') {","  else if (a === 'ranks') { sfx.swap(); rankPage('fileOpen') }\n  else if (a === 'crewIn') {")
open(P,'w').write(s); print(len(s)//1000000,'MB')
