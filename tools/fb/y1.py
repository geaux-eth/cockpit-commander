# Warden titles shared between players, kept by Nibble This (CD, Dec 30; guide: Titles)
P='/home/claude/cockpit-commander/master.html'; s=open(P).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("  else if (d.type === 'nibbles-closing') { if (F && !F.ended && F.patrol) nibbles({ type: 'score', score: Math.round(F.score) }, 'patrol'); if (F) save() }",
"""  else if (d.type === 'nibbles-titles' && Array.isArray(d.titles)) setWard(d.titles);
  else if (d.type === 'nibbles-event-ok' && String(d.id || '').startsWith('title-')) titleBack(d);
  else if (d.type === 'nibbles-closing') { if (F && !F.ended && F.patrol) sendPatrol(F.si, Math.round(F.score)); else if (sendPatrol.late) sendPatrol.late(); if (F) save() }""")
rep("toNT({ type: 'nibbles-nibbles?' });\n","toNT({ type: 'nibbles-nibbles?' });\ntoNT({ type: 'nibbles-titles?' });\n")
i=s.index("let WARD = null;   // who holds"); j=s.index("const heldFor = w =>")
s=s[:i]+"""// Nibble This keeps the titles (its guide: Titles). WARD is null until it sends the list (played outside the machine, or the titles aren't declared there yet): then this game only knows your own patrols
const TITLES = ['agarica', 'timberwatch', 'frozen-daggers', 'crying-sun-canyon', 'aetheris', 'gloomwater', 'prodesta', 'vortex'];   // the ids in prompts/titles.json
let WARD = null, LONG = null, tryT = null;
const wardOf = h => h && { you: !!h.you, name: h.you ? 'You' : h.name || 'A player', face: /^https:/.test(h.face || '') ? h.face : '', score: +h.score || 0, since: Date.parse(h.since) || Date.now(), days: h.days };
function setWard(L) {
  if (!L.some(t => TITLES.includes(t.id))) return;
  WARD = TITLES.map(id => wardOf((L.find(t => t.id === id) || {}).holder)); LONG = null;
  L.forEach(t => { const i = TITLES.indexOf(t.id), g = t.longest; if (i >= 0 && g && g.days > 0 && (!LONG || g.days > LONG.days)) LONG = { i, name: g.name || 'A player', days: g.days } });
  if (state === 'ui' && ui.querySelector('[data-pg=wardens]')) wardenPage();
}
// a patrol's result goes to Nibble This: the title first, then the arcade's score a moment later (it takes one a second)
function sendPatrol(si, pts) { if (WARD && !VISIT) nibbles({ type: 'title', id: TITLES[si], score: pts }, 'title-' + si); const late = () => { if (sendPatrol.late !== late) return; sendPatrol.late = null; nibbles({ type: 'score', score: pts }, 'patrol') }; sendPatrol.late = late; WARD && !VISIT ? setTimeout(late, 1200) : late() }
function titleBack(r) {
  const si = +String(r.id).slice(6), h = wardOf(r.holder); if (h && WARD && !r.error) WARD[si] = { ...(WARD[si] && WARD[si].name === h.name ? WARD[si] : {}), ...h, face: h.face || (WARD[si] && WARD[si].name === h.name ? WARD[si].face : '') , days: r.result === 'took' ? 0 : WARD[si] && WARD[si].days };
  if (!tryT || tryT.si !== si) return; const t = tryT; clearTimeout(t.to); tryT = null;
  if (state === 'ui' && ui.querySelector('[data-pg=patrol]')) { if (r.result === 'took') musSting('win'); patrolPage({ ...t.d, wait: 0, took: r.result === 'took', lost: !!r.error || !r.result }) }
}
const wardAt = i => { if (WARD) return WARD[i]; const o = VISIT ? 0 : (S.pat || {})[i]; return o ? { you: 1, name: 'You', face: PFP_URL((pilot(S.lead) || {}).token), score: o, since: (S.patT || {})[i] || Date.now() } : null };
"""+s[j:]
rep("const heldFor = w => { const d = Math.floor((Date.now() - w.since) / 864e5);","const heldFor = w => { const d = w.days ?? Math.floor((Date.now() - w.since) / 864e5);")
i=s.index("function patrolEnd() { const si"); j=s.index("  showUI(",i)
s=s[:i]+"""function patrolEnd() { const si = F.si, pts = Math.round(F.score), w0 = wardAt(si), beat = !w0 || (!w0.you && pts > w0.score), ask = !!WARD && !VISIT, took = beat && !VISIT && !ask, pb = pts > ((S.pat || {})[si] || 0), d = { si, pts, secs: Math.floor(F.t), down: F.downed, took, pb, beat, wait: ask && (beat || (w0.you && pts > w0.score)) };
  if (pb) { (S.pat = S.pat || {})[si] = pts; if (took) (S.patT = S.patT || {})[si] = Date.now() } S.best = Math.max(S.best || 0, pts); save(); F = null; pickM = si;
  if (ask) { if (tryT) clearTimeout(tryT.to); tryT = { si, d, to: setTimeout(() => titleBack({ id: 'title-' + si, error: 'no answer' }), 6000) } } sendPatrol(si, pts); if (took) musSting('win'); patrolPage(d) }
// wait = Nibble This hasn't said yet whether the title is yours; lost = it never took the score
function patrolPage({ si, pts, secs, down, took, pb, beat, wait, lost }) { const [u1, at] = sheetAt();
"""+"  state = 'ui'; view = ''; const w = wardAt(si), mine"+s[i:j].split("const w = wardAt(si), mine",1)[1]+s[j:]
rep("""  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${mid(28, took ? 34 : 30, 1)}>""","""  const mk = v => v ? `${esc(w.name)}, ${num(w.score)}` : '', L = VISIT ? [beat ? 'That score is good enough to be the Warden.' : `Warden: ${mk(1)}`, 'Get a pilot to hold the title.'] : wait ? ["Checking the Warden's score.", ''] : lost && beat ? ["That score didn't get through to Nibble This.", 'Fly it again to take the title.'] : took ? ['Hold the title as long as you can.', 'Your days start counting now.'] : w ? [mine ? pb && !lost ? 'You raised the score to beat.' : `Your best here: ${num(w.score)}` : `Warden: ${mk(1)}`, `Held ${heldFor(w)}`.replace(/Held (\\d)/, 'Held for $1')] : ['It has no Warden yet.', ''];
  showUI(`<div class="sheet4" data-pg="patrol"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${mid(28, took ? 34 : 30, 1)}>""")
i=s.index("    <div class=\"t\" ${mid(496, 14)}>${VISIT ? (beat"); j=s.index("\n",i)
s=s[:i]+"""    <div class="t" ${mid(496, 14)}>${L[0]}</div><div class="t" ${mid(518, 13, 0, ';color:#6b4a2c')}>${L[1]}</div>"""+s[j:]
# the Wardens page: who holds it, their score and days, and their Nibble
i=s.index("function wardenPage() {"); j=s.index("function boardGo(k)")
s=s[:i]+"""function wardenPage() { const [u1, at] = sheetAt(); view = ''; state = 'ui'; let top = null; if (WARD) top = LONG && [LONG.i, LONG]; else STAGES.forEach((_, i) => { const w = wardAt(i); if (w && (!top || w.since < top[1].since)) top = [i, w] }); const won = i => S.loop > 0 || S.stage > i || !!S.cleared[i];
  showUI(`<div class="sheet4" data-pg="wardens"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div><div class="t" ${at(28, 26, 304, `font-size:${u1(24)};font-family:Typed,monospace`)}>PATROL</div><div class="t" ${at(28, 58, 304, `font-size:${u1(13)};white-space:normal`)}>The best patrol over a place makes you its Warden. Beat it and the title is yours.</div>
    ${STAGES.map((st, i) => { const w = wardAt(i), y = 98 + i * 54, ok = won(i) && !(i === 7 && S.deployed.length < 3); return `${starTag(i, 49, y, 50, u1, won(i) || w ? {} : { still: 1, css: 'filter:grayscale(1) brightness(1.1);opacity:.45' })}<div class="t" ${at(80, y + (w ? 1 : 7), 0, `font-size:${u1(14.5)}`)}>${esc(st.n)}</div>${w ? `<div class="t" ${at(80, y + 19, 128, `font-size:${u1(12.5)};color:#a32a1e;overflow:hidden;text-overflow:ellipsis;line-height:1.25`)}>${esc(w.name)}</div><div class="t" ${at(80, y + 35, 0, `font-size:${u1(12)};color:#6b4a2c`)}>${num(w.score)}, ${heldFor(w)}</div>${w.face ? `<img src="${esc(w.face)}" alt="" onerror="this.remove()" style="position:absolute;left:${u1(214)};top:${u1(y + 4)};width:${u1(42)};height:${u1(42)};box-sizing:border-box;border:${u1(2)} solid #2b1a10;border-radius:${u1(5)};object-fit:cover">` : ''}` : `<div class="t" ${at(80, y + 27, 0, `font-size:${u1(12.5)};color:#6b4a2c`)}>${won(i) ? 'No Warden yet' : 'Win it first'}</div>`}${ok ? `<button class="b3 ${w && w.you ? '' : 'go'}" aria-label="Patrol ${esc(st.n)}" style="right:${u1(28)};top:${u1(y + 6)};width:${u1(68)};height:${u1(38)};font-size:${u1(13)};padding:0" data-act="patrolAt" data-i="${i}">Fly</button>` : ''}` }).join('')}
    <div class="t" ${at(28, 536, 304, `font-size:${u1(13)};text-align:center`)}>${top ? `Held the longest: ${esc(top[1].name)}, ${esc(STAGES[top[0]].n)}${top[1].days > 0 ? `, ${top[1].days} day${top[1].days === 1 ? '' : 's'}` : ''}` : WARD && WARD.some(Boolean) ? '' : 'Every title is open.'}</div>
    <button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="craftBack">Back</button></div>`) }
"""+s[j:]
open(P,'w').write(s)
