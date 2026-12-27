# The Hangar, the pilot's file and the upgrade page (GEAUX, Dec 27, 4:32 pm)
import g_lib as G; from g_lib import rep,cut
# --- camera: closer, so the drawn floor runs off the bottom of the screen by itself. Nothing is stretched any more
rep("let hz = 1, hzWant = 1, autoOrders = false, mcSel = 0;","let mcSel = 0, opsGo = '';")
cut("const hzE = () =>","function drawShowroom() {","""// the Hangar's one view: 1.4 times the drawing, sitting on its bottom edge (the drawing is 539 tall, 539 - 82 = 457 = 640 / 1.4)
const HG = { k: 1.4, x: 86, y: 82 }, HPX = { cock: 226, bear: 216, rac: 226 };
const hgIn = () => { cx.translate(-HG.x * HG.k, -HG.y * HG.k); cx.scale(HG.k, HG.k) };
""")
rep("doorX = (-1 - hv) * W + 109.5, doorY = 274;","doorX = ((-1 - hv) * W + 109.5 - HG.x) * HG.k, doorY = (274 - HG.y) * HG.k;")
rep("    if (view === 'hangar') hzFar(hzE());\n","    if (straight) hgIn();\n")
rep("""c = view === 'hangar' ? .87 : 1, bx = off * W - 14 * k; if (!sprOk(im)) continue; cx.drawImage(im, 0, 0, iw, ih * c, bx, 0, 783 * k, 1152 * k * c); if (c < 1) cx.drawImage(im, 0, ih * c, iw, ih * (1 - c), bx, 1152 * k * c - .3, 783 * k, H - 1152 * k * c + .5) }""","""bx = off * W - 14 * k; if (!sprOk(im)) continue; cx.drawImage(im, 0, 0, iw, ih, bx, 0, 783 * k, 1152 * k) }""")
i=G.s.index("    if (straight) { const ox = (-1 - hv) * W + W / 2; if (view !== 'hangar'"); j=G.s.index("\n",i); G.s=G.s[:i]+G.s[j+1:]
rep("if (Math.abs(off) > 1.2) continue; drawBay(R0[i], W / 2 + off * W, off) }","if (Math.abs(off) > 1.2) continue; if (view === 'hangar') drawBayH(R0[i], off * W, off); else drawBay(R0[i], W / 2 + off * W, off) }")
rep("function drawBay(p, x, off) {","""// one bay: the aircraft whole, further back; its pilot up front, close to us, standing on the same floor
function pilotPic(p) { const t = p.token; if (t == null || !STAND[t]) return null; const im = UI[(p.kit ? 'n_std' : 'n_bare') + t]; return sprOk(im) ? im : null }
function drawBayH(p, x, off) {
  const tilt = clamp(hvV * .04, -.3, .3), pk = parkArt(p); cx.save(); hgIn(); cx.translate(x, 0);
  if (sprOk(pk)) { const w = PARK_W[p.type] * 1.04, h = w * pk.height / pk.width, gx = HPX[p.type], gy = 412; cx.save(); cx.translate(gx, gy); cx.rotate(tilt * .5);
    const sh = cx.createRadialGradient(0, -4, 4, 0, -4, w * .54); sh.addColorStop(0, 'rgba(30,24,18,.42)'); sh.addColorStop(1, 'rgba(30,24,18,0)'); cx.save(); cx.scale(1, .17); cx.fillStyle = sh; cx.beginPath(); cx.arc(0, -25, w * .54, 0, 7); cx.fill(); cx.restore();
    drawPark(p, pk, -w / 2, -h, w, h); cx.restore() }
  const im = pilotPic(p), px = 124, py = 451;
  if (im) { const h = 94 * STAND_H[p.token] / 200, w = h * im.naturalWidth / im.naturalHeight; cx.fillStyle = 'rgba(30,24,18,.34)'; cx.beginPath(); cx.ellipse(px, py - 1, w * .46, 5.4, 0, 0, 7); cx.fill(); cx.drawImage(im, px - w / 2, py - h * .985, w, h) }
  else { cx.save(); cx.translate(px, py); const k = 94 / 470; cx.scale(k, k); drawEasel(p, 0, 0, 0); cx.restore() }
  cx.restore();
}
function drawBay(p, x, off) {""")
rep("  const hE = view === 'hangar' ? hzE() : 0; cx.save(); if (hE) hzFar(hE);\n","  cx.save();\n")
rep("  cx.restore(); if (hE > .02) { cx.fillStyle = `rgba(214,196,160,${.2 * hE})`; cx.fillRect(0, 0, W, H) }   // a little haze keeps the aircraft behind him\n","  cx.restore();\n")
rep("  cx.save(); if (hE) { const k = 1 + 2.35 * hE; cx.translate(x - 92 + 12 * hE, 404 + 88 * hE); cx.scale(k, k); cx.translate(-(x - 92), -404) }\n","  cx.save();\n")
# --- engines stay quiet in the Hangar
rep("drawPark(p, im, -w * wx, -h, w, h); drawRev(p, -w * wx, -h, w, h); cx.restore();","drawPark(p, im, -w * wx, -h, w, h); cx.restore();")
rep("cx.globalAlpha = 1; if (ca <= 0) drawRev(p, x, y, w, h); cx.restore() }","cx.globalAlpha = 1; cx.restore() }")
cut("let rev = { id: null, t: 9, tier: 0 }","const EX_BASE","")
cut("const EX_BASE","function drawPark(p, im,","")
rep("    rev.t += dt;\n",""); rep(" if (wsZ <= 0 && wsRevAfter) { wsRevAfter = false; startRev(pilot(wsP)) } }"," }")
i=G.s.index("    if (view === 'hangar' && sel >= 0 && Math.abs(sel - hv) < .03"); j=G.s.index("\n",i); G.s=G.s[:i]+G.s[j+1:]
rep("wsPend = null; wsDir = -1; wsRevAfter = true }","wsPend = null; wsDir = -1 }"); rep("let wsRevAfter = false, wsP","let wsP")
rep("get rev() { return rev }, startRev: i => startRev(roster()[i]), ","")
# --- the page
cut("  const dep = S.deployed, types = new Set(dep.map(id => pilot(id).type)), next = S.stage","  view = 'hangar'; ui.classList.add('clear'); bindSwipe();\n}\nconst FIRE","""  const n = roster().length, p = roster()[sel];
  if (!p) { showUI('<div class="stage" id="stage" style="height:100%"></div>'); view = 'hangar'; ui.classList.add('clear'); return }   // walking over to the Ops Room
  const t = TYPES[p.type], pc = p.pts ? `<span class="pc" aria-label="${p.pts} upgrade points">${p.pts}</span>` : '';
  showUI(`<div class="stage" id="stage" style="height:calc(522*var(--u))">${sel > 0 ? '<button class="btn nav nm l" data-act="prev" aria-label="Previous aircraft">‹</button>' : ''}${sel < n - 1 ? '<button class="btn nav nm r" data-act="nextp" aria-label="Next aircraft">›</button>' : ''}</div>
    <div class="hb"><button class="hc p" data-act="fileOpen"><img src="${PFP_URL(p.token)}" alt=""><span class="h1">${esc(p.name)}</span><span class="h2">${S.leader === p.id ? 'Squad Leader' : `Level ${p.lvl}`}</span></button>
    <button class="hc a" data-act="workshop" data-id="${p.id}"><span class="h1">${t.kind}</span><span class="h2">Upgrades</span>${pc}</button>
    <button class="b3 go" data-act="ops">Choose a mission</button></div>
    ${TESTING ? '<div class="tst" style="position:absolute;top:0"><button class="btn sm alt" data-act="testPts">Test: +5 upgrade points each</button> <button class="btn sm alt" data-act="wipe">Reset save</button> <button class="btn sm alt" data-act="visitor">Visitor view</button></div>' : ''}`, keep);
""")
rep(".stage .nav.nm{top:calc(440px * var(--s,1));",".stage .nav.nm{top:calc(300px * var(--s,1));")
rep("S.deployed = roster().map(p => p.id); if (!S.deployed.includes(S.lead)) S.lead = S.deployed.includes(S.leader) ? S.leader : S.deployed[0] }","S.deployed = roster().map(p => p.id); S.lead = S.deployed.includes(S.leader) ? S.leader : S.deployed[0] }")
# --- swipes and taps
rep("""    if (Math.abs(d) > 30) goSel(sel + (d < 0 ? 1 : -1)); else if (view === 'hangar' && sel === -1) enterOffice(); else if (view === 'hangar') hzTog() });""","""    if (Math.abs(d) > 30) { if (view === 'hangar' && sel === 0 && d > 0) opsWalk('room'); else goSel(sel + (d < 0 ? 1 : -1)) }
    else if (view === 'hangar' && sel >= 0) { const r = st.getBoundingClientRect(), k = r.width / W, x = (e.clientX - r.left) / k, y = (e.clientY - r.top) / k; if (y < 200) return; if (x < 112 && y > 370) { picking = false; sfx.swap(); fileUI() } else openWs(roster()[sel].id) } });""")
rep("const s0 = sel; sel = clamp(i, -1, n - 1);","const s0 = sel; sel = clamp(i, 0, n - 1);")
rep("else if (a === 'workshop') { wsP = id;","else if (a === 'workshop') openWs(id);\n  else if (a === 'NEVER') { wsP = id;")
rep("function wsSlot(k) {","function openWs(id) { wsP = id; wsK = ''; wsZK = ''; wsPend = null; wsTier = 0; wsZ = 0; wsDir = 0; sfx.swap(); workshopUI() }\nfunction wsSlot(k) {")
i=G.s.index("  else if (a === 'NEVER') {"); j=G.s.index("\n",i); G.s=G.s[:i]+G.s[j+1:]
rep("  else if (a === 'hzT') hzTog();\n","")
rep("  else if (a === 'fileOpen') { picking = false; sfx.paper(); fileUI() }","  else if (a === 'fileOpen') { picking = false; sfx.swap(); fileUI() }\n  else if (a === 'kit') { const q = pilot(id); if (!q.kit && q.pts >= KIT_COST) { q.pts -= KIT_COST; q.kit = 1; if (!sp('equip', .6)) sfx.get(); haptic([30, 30, 60]); save() } fileUI() }")
rep("  else if (a === 'fileClose') { sfx.paper(); hangar() }","  else if (a === 'fileClose') { sfx.swap(); hangar() }")
rep("{ picking = true; sfx.paper(); fileUI() }","{ picking = true; sfx.swap(); fileUI() }"); rep("{ picking = false; sfx.paper(); fileUI() }","{ picking = false; sfx.swap(); fileUI() }")
# --- the pilot's file: who he is, his points, his kit. The aircraft's numbers are on the aircraft's own page
cut("  const p = roster()[sel], t = TYPES[p.type], u = upOf(p), nx = need(p.lvl)","  view = 'hangar'; ui.classList.add('clear');\n}\nfunction enterOffice","""  const p = roster()[sel], t = TYPES[p.type], nx = need(p.lvl), all = squad().filter(q => q.type === p.type), u1 = n => `calc(${n}*var(--u))`, sl = S.leader === p.id, v5 = p.lvl >= GEAR_LVL ? 1 : 0, can = p.pts >= KIT_COST, pic = STAND[p.token] ? UIK[(p.kit ? 'n_std' : 'n_bare') + p.token] : '';
  const at = (x, y, w, s) => `style="left:${u1(x)};top:${u1(y)}${w ? `;width:${u1(w)}` : ''}${s ? ';' + s : ''}"`, gb = ['+5% firepower', `+${2 * (1 + v5)} hits`, p.type === 'cock' ? `+${v5 ? 15 : 5}% speed` : p.type === 'bear' ? `+${1 + v5} artillery shell${v5 ? 's' : ''}` : 'Better repairs'];
  if (v5) gb[0] = '+15% firepower';
  const pts = `<span class="pts ${p.pts ? '' : 'no'}"><b>${p.pts}</b>point${p.pts === 1 ? '' : 's'} to spend</span>`;
  showUI(`<div class="sheet4"><div class="sh" style="top:${u1(8)};height:${u1(566)}"></div>` + (picking ? `<div class="t" ${at(28, 34, 0, `font-size:${u1(21)}`)}>${t.label} pilots</div><div class="t" ${at(28, 62, 0, `font-size:${u1(12.5)}`)}>Who flies the ${t.kind.toLowerCase()}?</div>${all.map((q, i) => `<button class="hc" ${at(26, 92 + i * 64, 308, `height:${u1(56)}`)} data-act="setBay" data-id="${q.id}"><img src="${PFP_URL(q.token)}" alt=""><span class="h1" style="left:${u1(62)}">${esc(q.name)}</span><span class="h2" style="left:${u1(62)}">Level ${q.lvl}${q.id === p.id ? ', flying now' : ''}</span></button>`).join('')}<button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="pickBack">Back</button></div>`
  : `<input class="t" data-ed="pname" data-id="${p.id}" id="pnm" maxlength="18" value="${esc(p.name)}" aria-label="Pilot's name" ${at(28, 28, 212, `height:${u1(30)};border:0;background:none;padding:0;font:${u1(21)}/1.2 Typed,monospace;color:#2b1a10`)}><button class="b3" ${at(246, 28, 86, `height:${u1(32)};font-size:${u1(11)}`)} data-act="rename">Rename</button>
    <div class="t" ${at(28, 62, 0, `font-size:${u1(12.5)}`)}>${t.kind} pilot${sl ? ', <span class="red">Squad Leader</span>' : ''}</div>
    <img ${at(24, 86, 146, `height:${u1(252)};object-fit:contain;object-position:50% 100%`)} src="${pic || PFP_URL(p.token)}" alt="${esc(p.name)}">
    <div class="t" ${at(184, 96, 0, `font-size:${u1(19)}`)}>Level ${p.lvl}</div><span class="tb4 xp" ${at(184, 124, 150)}><i><b style="width:${Math.min(100, p.xp / nx * 100)}%"></b></i></span><div class="t" ${at(184, 146, 0, `font-size:${u1(11)};color:#6b4a2c`)}>${Math.round(p.xp)} of ${nx} XP</div>
    <div ${at(184, 178)}>${pts}</div><div class="t" ${at(184, 210, 150, `font-size:${u1(11)};color:#6b4a2c;white-space:normal`)}>He earns 1 with every level. Spend them on his kit or his ${t.kind.toLowerCase()}.</div>
    <div class="t" ${at(184, 284, 0, `font-size:${u1(12)}`)}>Missions flown: ${p.missions || 0}</div><div class="t" ${at(184, 304, 0, `font-size:${u1(12)}`)}>Shot down: ${p.downed || 0}</div>
    <div class="t" ${at(28, 356, 0, `font-size:${u1(16)}`)}>Flight kit</div>
    ${GEAR[p.type].map((g, i) => `<div class="kit ${i && !p.kit ? 'off' : ''}" ${at(26 + i * 104, 380, 100, `height:${u1(98)}`)}><img src="${GEAR_IM[GEAR_PIC[p.type][i]]}" alt=""><span>${g}</span><span class="k2">${gb[i]}</span></div>`).join('')}
    ${p.kit ? `<div class="t" ${at(28, 500, 304, `font-size:${u1(13)};text-align:center`)}>He has his full kit.</div>` : `<button class="b3 ${can ? 'go' : ''}" ${at(26, 490, 308, `height:${u1(47)};font-size:${u1(14)}`)} data-act="kit" data-id="${p.id}" ${can ? '' : 'disabled'}>${can ? `Get his kit for ${KIT_COST} points` : `His kit costs ${KIT_COST} points`}</button>`}
    <button class="b3" ${at(8, 582, 112, `height:${u1(47)};font-size:${u1(14)}`)} data-act="fileClose">Back</button>${all.length > 1 && !sl ? `<button class="b3" ${at(126, 582, 226, `height:${u1(47)};font-size:${u1(14)}`)} data-act="pickOpen">Change pilot</button>` : ''}</div>`), keep);
""")
rep("document.querySelector('.nm4, .sq4')","document.getElementById('pnm')")
# --- the upgrade page
rep("""<div class="t4 lt" style="top:${u1(42)}"><span class="tick">${pts(p.pts)}</span> to spend. Each level earns 1.</div>""","""<div style="left:${u1(27)};top:${u1(39)}"><span class="pts ${p.pts ? '' : 'no'}"><b>${p.pts}</b>point${p.pts === 1 ? '' : 's'} to spend</span></div>""")
rep("""data-act="wsSlot" data-k="${k}">${can ? 'Upgrade' : 'Look'}</button></div>` }).join('')}""","""data-act="wsSlot" data-k="${k}">${can ? 'Upgrade' : 'Look'}</button></div>` }).join('')}<!-- -->""")
rep("""${bar(f, g)}${nx > 2 ? '<span class="fu">Fully upgraded</span>' : ''}""","""${bar(f, g)}<span class="fu">${nx > 2 ? 'Fully upgraded' : `Next: ${pts(UPCOST[nx])}`}</span>""")
rep("""<button class="b3" style="left:${u1(25)};right:${u1(25)};top:${u1(320)};height:${u1(46)}" data-act="fileOpen">Back to file</button>`;""","""<button class="b3" style="left:${u1(25)};width:${u1(112)};top:${u1(324)};height:${u1(46)};font-size:${u1(14)}" data-act="fileClose">Back</button>`;""")
rep("""<button class="b3" style="left:${u1(25)};right:${u1(25)};top:${u1(320)};height:${u1(46)}" data-act="wsSlot" data-k="">All upgrades</button>`""","""<button class="b3" style="left:${u1(25)};width:${u1(96)};top:${u1(324)};height:${u1(46)};font-size:${u1(14)}" data-act="wsSlot" data-k="">Back</button>`""")
rep("""<button class="b3 red big" style="left:${u1(25)};right:${u1(25)};top:${u1(y)};height:${u1(52)}" data-act="wsInstall\"""","""<button class="b3 red" style="left:${u1(127)};right:${u1(25)};top:${u1(324)};height:${u1(46)};font-size:${u1(13)}" data-act="wsInstall\"""")
rep("""style="left:${u1(25 + n * 105)};width:${u1(100)};top:${u1(48)}""","""style="left:${u1(25 + n * 105)};width:${u1(100)};top:${u1(50)}""")
G.s=G.s.replace("[h - 1, h / HP_TOP","[h, h / HP_TOP").replace("`Survives ${b} hits`","`Takes ${b} hits`")
rep(".w5 .sr .fu{right:0;width:calc(100*var(--u));top:0;",".w5 .sr .fu{right:0;width:calc(100*var(--u));top:calc(-4*var(--u));")
G.save()
